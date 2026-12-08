"""Binary fixed-catalog selective reconstruction. Python 3.10+.
Vectors over GF(2) are packed as nonnegative Python integers, bit i = row i.
No recovery-set enumeration in the algorithms. SciPy is optional for the MILP.
"""
from math import inf


def reduce_gf2(x, basis):
    for p in sorted(basis, reverse=True):
        if (x >> p) & 1:
            x ^= basis[p]
    return x


def basis_gf2(vectors):
    basis = {}
    for v in vectors:
        v = reduce_gf2(v, basis)
        if v:
            basis[v.bit_length() - 1] = v
    return basis


class Catalog:
    """y = a*b + B*w, with fixed binary measurements; B given by columns."""
    def __init__(self, n, a, nuisance):
        nuisance = tuple(nuisance)
        if n < 1 or any(not 0 <= v < (1 << n) for v in (a, *nuisance)):
            raise ValueError('invalid dimensions or vector')
        self.n = n
        self.a = a
        self.nuisance = nuisance
        basis = basis_gf2(nuisance)
        self.columns = tuple(reduce_gf2(1 << i, basis) for i in range(n))
        self.h = reduce_gf2(a, basis)
        # Bases for possible future syndromes, without enumerating those spans.
        self.suffix = [{} for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            self.suffix[i] = basis_gf2((*self.suffix[i + 1].values(), self.columns[i]))
        self._trellises = {}

    @property
    def identifiable(self):
        return self.h != 0

    def trellis(self, b):
        """Trimmed affine syndrome trellis: each path labels a word with Hy=b*h."""
        if b not in (0, 1):
            raise ValueError('binary target required')
        if b in self._trellises:
            return self._trellises[b]
        target = self.h if b else 0
        layers = [(0,)]
        arcs = []
        for i, col in enumerate(self.columns):
            step = []
            next_states = set()
            for s in layers[-1]:
                for bit in (0, 1):
                    t = s ^ (col if bit else 0)
                    if reduce_gf2(target ^ t, self.suffix[i+1]) == 0:
                        step.append((s, t, bit))
                        next_states.add(t)
            arcs.append(tuple(step))
            layers.append(tuple(sorted(next_states)))
        assert layers[-1] == (target,)
        result = tuple(layers), tuple(arcs)
        self._trellises[b] = result
        return result

    def shortest(self, b, costs):
        """Return minimum path cost; costs[i] = (cost of bit 0, cost of bit 1)."""
        if len(costs) != self.n:
            raise ValueError('wrong cost length')
        layers, arcs = self.trellis(b)
        dp = {0: 0}
        for i, step in enumerate(arcs):
            nxt = {s: inf for s in layers[i+1]}
            for s, t, bit in step:
                nxt[t] = min(nxt[t], dp[s] + costs[i][bit])
            dp = nxt
        return next(iter(dp.values()))

    def distance(self, m):
        if len(m) != self.n or any(not isinstance(v, int) or v < 0 for v in m):
            raise ValueError('nonnegative integer multiplicities required')
        return self.shortest(1, [(0, v) for v in m])

    def decode(self, counts):
        """counts[i] = (number of observed zeros, number of observed ones).
        Return (unique nearest target or None on tie, pair of exact distances).
        Guarantee holds if distance(m) >= 2e+1 and at most e observations err.
        """
        if len(counts) != self.n or any(len(c) != 2 or any(not isinstance(v, int) or v < 0 for v in c) for c in counts):
            raise ValueError('nonnegative integer observation counts required')
        costs = [(o, z) for z, o in counts]
        v = (self.shortest(0, costs), self.shortest(1, costs))
        return (None if v[0] == v[1] else int(v[1] < v[0])), v

    def optimize(self, costs, e):
        """Exact MILP formulation; solve numerically with SciPy/HiGHS.
        Return integer measurement design and its recomputed cost.
        The solver must report optimal status; independently verify feasibility.
        This is not an independently certified exact-arithmetic optimizer.
        """
        import numpy as np
        from scipy.optimize import milp, Bounds, LinearConstraint
        from scipy.sparse import coo_matrix
        if len(costs) != self.n or any(not isinstance(c, int) or c <= 0 for c in costs):
            raise ValueError('positive integer costs required by this implementation')
        if not isinstance(e, int) or e < 0:
            raise ValueError('nonnegative integer error bound required')
        if not self.identifiable:
            raise ValueError('target not identifiable')
        D = 2*e + 1
        layers, arcs = self.trellis(1)
        idx = {}
        for i, layer in enumerate(layers):
            for s in layer:
                idx[i, s] = self.n + len(idx)
        nv = self.n + len(idx)
        rr, cc, vv = [], [], []
        r = 0
        for i, step in enumerate(arcs):
            for s, t, bit in step:
                rr.extend([r, r]); cc.extend([idx[i+1, t], idx[i, s]]); vv.extend([1, -1])
                if bit:
                    rr.append(r); cc.append(i); vv.append(-1)
                r += 1
        mat = coo_matrix((vv, (rr, cc)), shape=(r, nv)).tocsc()
        lo = np.zeros(nv); hi = np.full(nv, float(D))
        hi[idx[0, 0]] = 0
        lo[idx[self.n, self.h]] = D
        objective = np.array(list(costs) + [0]*len(idx), dtype=float)
        res = milp(objective, integrality=np.array([1]*self.n + [0]*len(idx)),
                   bounds=Bounds(lo, hi), constraints=LinearConstraint(mat, -np.inf, 0),
                   options={'mip_rel_gap': 0.0})
        if not res.success or res.status != 0:
            raise RuntimeError(f'MILP not optimal: {res.message}')
        m = tuple(int(round(x)) for x in res.x[:self.n])
        val = sum(c*v for c,v in zip(costs, m))
        if self.distance(m) < D or not all(0 <= v <= D for v in m) or abs(val-res.fun)>1e-5:
            raise RuntimeError('MILP solution failed independent check')
        return m, val


def paired_parity(r):
    """Two copies of each of r private bits, target = parity of those bits."""
    if r < 1:
        raise ValueError('r >= 1 required')
    pair = [3 << (2*i) for i in range(r)]
    return Catalog(2*r, pair[-1], [v ^ pair[-1] for v in pair[:-1]])
