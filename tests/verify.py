"""Finite independent checks, not proofs of priority. Run from repository root."""
import itertools as it
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from usr import Catalog, paired_parity


def span(cols):
    vals = {0}
    for c in cols:
        vals |= {v ^ c for v in vals}
    return vals


def direct_distance(a, ws, m):
    return min(sum(v for i,v in enumerate(m) if ((a ^ w) >> i) & 1) for w in ws)


def direct_decode(a, ws, counts):
    return tuple(min(sum(counts[i][1 - (((w ^ (a if b else 0)) >> i) & 1)] for i in range(len(counts))) for w in ws) for b in (0, 1))


def main():
    rng = random.Random(20261208)
    distance_checks = decode_checks = 0
    # All 4-row catalogs on one target and two nuisance variables.
    for a, b1, b2 in it.product(range(16), repeat=3):
        cat = Catalog(4, a, [b1, b2]); ws = span([b1,b2])
        assert cat.identifiable == (a not in ws)
        for m in it.product(range(3), repeat=4):
            assert cat.distance(m) == direct_distance(a, ws, m)
            distance_checks += 1
        for _ in range(3):
            counts = [(rng.randrange(3), rng.randrange(3)) for _ in range(4)]
            result, ds = cat.decode(counts)
            assert ds == direct_decode(a, ws, counts)
            assert result == (None if ds[0]==ds[1] else int(ds[1]<ds[0]))
            decode_checks += 1
    print('catalogs=4096; exact_distance_checks=', distance_checks, '; exact_decoder_checks=',decode_checks,sep='')
    # Explicit independent enumeration of all recovery sets on small paired catalogs only.
    for r in range(1,9):
        c = paired_parity(r)
        masks = [s for s in range(1 << (2*r)) if ((s & c.a).bit_count() & 1) and all(not ((s & w).bit_count() & 1) for w in c.nuisance)]
        # For this family every recovery set chooses exactly one element per pair.
        assert len(masks) == 2**r and all(s.bit_count()==r for s in masks)
        for _ in range(10):
            m = [rng.randrange(5) for _ in range(2*r)]
            assert c.distance(m) == min(m[2*i]+m[2*i+1] for i in range(r))
    print('paired catalog recovery enumeration checked for r=1..8 only')
    for r in (1,4,8,16,32,64):
        c=paired_parity(r); layers, arcs = c.trellis(1)
        assert max(map(len,layers)) <= 4
        assert c.distance([1]*(2*r)) == 2
        print(f'r={r} measurements={2*r} minimal_sets={2**r} states={sum(map(len,layers))} arcs={sum(map(len,arcs))} max_layer={max(map(len,layers))}')
    # Check actual solver on small instances against independent exhaustive integer search.
    try:
        import scipy
    except ImportError:
        print('SKIP MILP checks: optional scipy not installed'); return
    tests=0
    for _ in range(18):
        a = rng.randrange(1,16); B = [rng.randrange(16) for _ in range(2)]
        cat = Catalog(4,a,B); ws=span(B)
        if not cat.identifiable:
            continue
        costs=[rng.randrange(1,6) for _ in range(4)]
        for e in (0,1):
            D=2*e+1
            brute=min(sum(c*v for c,v in zip(costs,m)) for m in it.product(range(D+1),repeat=4) if direct_distance(a,ws,m)>=D)
            m,val=cat.optimize(costs,e)
            assert val==brute
            tests += 1
    for r in (1,4,16,32):
        c=paired_parity(r); costs=[1+(i%4) for i in range(2*r)]
        for e in (0,1,3):
            m,val=c.optimize(costs,e)
            exact=(2*e+1)*sum(min(costs[2*i:2*i+2]) for i in range(r))
            assert val==exact
            tests += 1
    print('MILP checks against exhaustive or analytical optima:',tests,'; SciPy:',scipy.__version__)
    print('PASS: all executed checks; no universality or priority claim.')

if __name__=='__main__':
    main()
