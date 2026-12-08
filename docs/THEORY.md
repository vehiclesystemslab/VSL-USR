# Mathematical note: fixed-catalog selective reconstruction

Version 0.1.2 (documentation update; G09 mathematics unchanged), 2026-12-08. Vehicle Systems Lab. Research candidate; not peer reviewed. Established results are explicitly attributed in REFERENCES.md. Novelty of the combined formulation is unverified.

## 1. Model and exact affine contraction

Let F = GF(2). The state is `(b,w)` with `b in F` the target and `w in F^k` an arbitrary nuisance vector. All states are allowed. The catalog contains n labelled measurements `y = a b + B w`, with `a in F^n`, `B in F^(n x k)`. A nonadaptive design performs measurement i a nonnegative integer `m_i` times, always observing the same noiseless bit; individual observations can be flipped adversarially, at most e in total. Costs `c_i > 0` are additive. This is not a model of persistent sensor failures, adaptive sampling, real noise or general nonlinear measurements.

Write C = im(B). Choose any full-row-rank H with ker(H)=C (a basis of ker(B^T) as rows), and h=Ha. Then:

`{a b + B w : w in F^k} = {v in F^n : Hv=b h}`.

Proof: subtract (equivalently add in F) ab. Membership in ker(H) is equivalent to membership in C. Thus this is an exact description of the two target classes, not merely a necessary condition. Gaussian elimination constructs H and h without enumerating the states. The implementation uses equivalent packed quotient coordinates instead of explicitly writing an H matrix.

If h=0, even the full noiseless catalog cannot distinguish b. With omitted measurements (m_i=0) the following distance criterion is needed, even if h is nonzero.

## 2. F1: robust identifiability

Let `D(m) = min_{Hv=h} sum_i m_i v_i`, with v_i considered as integers 0 or 1 in the sum. The two noiseless classes after repeating measurements have minimum Hamming separation D(m). Indeed, differences of a word in class 0 and one in class 1 run through a+C, and repetition contributes m_i whenever the i-th bit differs. Zero multiplicities are legitimate punctures.

The target is uniquely recoverable with at most e errors if and only if D(m) >= 2e+1. Sufficiency: Hamming balls of radius e from opposite target classes are disjoint by the triangle inequality. Necessity: if two opposite-class repeated words differ in at most 2e positions, split those positions into two groups of at most e to obtain one observation compatible with either class.

## 3. One compact representation for F1, F2 and F3

Let H_i denote column i of H. For a fixed catalog order define P_i=span(H_1,...,H_i) and S_i=span(H_(i+1),...,H_n). For target syndrome z in {0,h}, use a layered DAG (trellis). Its layer i is

`V_i(z) = P_i intersect (z+S_i)`.

Start at 0 in layer 0; end at z in layer n. Between layers i-1 and i insert a labelled arc from s to t if `t=s+ell H_i` for ell in {0,1}. Retain both labels if parallel arcs occur. All paths correspond exactly to binary words with syndrome z: the running state is the partial syndrome, and the terminal state is the prescribed full syndrome. Conversely every such word has exactly one labelled path. Every retained state can be reached and completed. If z is attainable the layer is an affine translate of P_i intersect S_i. Hence

`|V_i(z)| = 2^(dim(P_i intersect S_i))`.

Define width W as the maximum of these dimensions. The trellis contains at most `(n+1) 2^W` states and `2 n 2^W` arcs, independent of the number of minimal recovery sets. W may grow with n and depends on the catalog order. Build suffix span bases by elimination, then expand only extendable prefix states, testing membership in each suffix span. This does not enumerate the full span or all recovery sets. After construction, a weighted shortest-path pass takes O(n 2^W) arithmetic operations; construction and bit arithmetic also have polynomial overhead in matrix dimensions and integer bit lengths. This is not a guarantee of polynomial complexity for unrestricted catalogs. The trellis is a standard coding-theoretic object (Wolf 1978; Forney 2005).

F1 is a shortest path in V(h): assign arc label ell at layer i cost `ell*m_i`. Then D(m) is exactly the path optimum by Section 2.

### F2: recover the target without reconstructing nuisance variables

For each measurement, let counts `(z_i,o_i)` be the numbers of observed zeros and ones. For either b, compute shortest path in V(bh) with label-0 cost o_i and label-1 cost z_i. Call the resulting distances `L_0,L_1`. Return the unique smaller target, or abstain on a tie. These are precisely the minimum distances to the two repeated-word classes. If D(m)>=2e+1 and at most e errors occur, the true class has distance at most e and the opposite class has distance at least D(m)-e>e. No nuisance reconstruction is required. A decoder beyond the guaranteed error bound may be wrong; abstention on ties alone is not an error detector.

### F3: exact extended formulation of optimal cost

Let `D=2e+1`. If h=0 the problem is infeasible. Otherwise solve the following MILP on the trellis V(h):

- minimize `sum_i c_i*m_i`;
- `m_i` integer, `0 <= m_i <= D`;
- one real potential `p_v in [0,D]` per trellis vertex;
- `p_start=0`, `p_end=D`;
- for each arc u->v in layer i labelled ell, `p_v-p_u <= ell*m_i`.

Proof: summing the arc constraints along any complete path gives `D <= path cost`; hence the design is robust. Conversely, for any robust design take p_v to be the shortest distance from start to v truncated at D. These satisfy all inequalities since arc weights are nonnegative, and the terminal potential equals D. Finally an optimal design may be chosen with `m_i<=D`: truncating any larger multiplicity at D does not make any path previously of cost at least D drop below D, and cannot increase cost. This proves equality with the original integer optimization problem for positive costs. It yields an exact extended formulation with n integer variables and O(n 2^W) potentials and inequalities, without enumerating minimal recovery sets or all paths. It does not prove polynomial-time solution of the MILP. Shortest-path potential duality and interdiction formulations are established methods; see REFERENCES.md.

## 4. Explicit compression family and closed-form optimum

Let r>=1 private bits x_1,...,x_r, and target `b = XOR_i x_i`. The fixed catalog consists of two identical observations of each x_i, ordered in adjacent pairs. To express this in the original model, choose x_1,...,x_(r-1) as nuisance bits and x_r=b+sum_(i<r)x_i. A minimal exact recovery set must select exactly one entry from every pair: if one pair is unmeasured, its independent bit can flip the target, whereas one from each pair suffices. Therefore there are exactly `2^r` minimal sets.

Opposite-target difference words are equal within each pair and have odd parity across pairs. A trellis needs only the parity accumulated from completed pairs and, inside a pair, its pending first bit. Thus it has at most four states in each layer. For r>=2, at pair boundaries it has two states except the singleton endpoints; inside the first and last pairs there are two, and inside each other pair four. Total states `6r-4`; for r=1, three states. Total arcs `8r-8` for r>=2, two for r=1. These counts follow by requiring a feasible odd terminal parity. The implementation verifies them at sample sizes. At r=64 the counts are 128 catalog entries, `2^64` minimal sets, 380 states and 504 arcs.

Distance equals `min_i (m_(2i-1)+m_(2i))`: an odd number of pairs must change, and one pair is sufficient. Consequently the exact cost optimum is

`C_e* = (2e+1) sum_i min(c_(2i-1),c_(2i))`.

This control is intentionally simple: the direct per-pair solution is also efficient. It demonstrates exponential compression relative to an explicitly listed family of recovery sets, not superiority to all known algorithms.

## 5. Previously derived structural results (G03 and G05/G06)

### Independent segment chains

Replace measurement y_i with a chain of ell_i segments having sum y_i, with private arbitrary auxiliary variables such that every segment assignment summing to y_i is attainable. For two original states, the minimum difference weight in a chain is zero if y_i is unchanged and `min_j m_ij` otherwise. This is attained by concentrating a nonzero difference in the least-measured segment. Independence of the auxiliaries across chains permits simultaneous attainment. For arbitrary target T, the resulting separation is `min_{T(x)!=T(x')} sum_{i:y_i(x)!=y_i(x')} min_j m_ij`. For nonnegative additive segment costs, equalizing multiplicities within each chain at its minimum never increases cost and preserves this separation. This reduction does not apply directly to arbitrarily shared auxiliaries.

### Modular K7 example with shared auxiliaries

A measurement on each edge ij is `b+w_i+w_j`. Each module is a complete graph K7; r modules share a single reference vertex fixed at zero, and the same target b. Distinct other auxiliary variables are independent. For odd r, require `D=9r=2e+1`, and unit cost. The exact optimal costs over this same repeatable nonadaptive catalog are:

`C_sel=21r`, `C_full=r(63r+1)/2`.

For b-changing differences, the minimum weight is total weight minus the maximum weighted cut (per module); the 35 balanced 3/4 cuts leave each edge uncut in 15 cases, giving `d_b<=3C/7`. Uniform one measurement per edge attains `d_b=9r` and thus C_sel. For full reconstruction, a nonzero auxiliary change confined to a nonreference vertex requires weighted degree >= D. Flipping all nonreference vertices of one module gives the analogous reference-degree requirement. Sum degrees to obtain at least ceil(7D/2) measurements per module. To attain this, put a=(D-3)/6=(3r-1)/2 copies on every edge, add one on each edge of a 7-cycle and one on each edge of the cover {(0,1),(2,3),(4,5),(0,6)}. Every degree is >=D, and at least one is D. Every cut with 2 or 3 vertices on its smaller side has at least 10a base weight, >=D for odd r>=3. At r=1, the cycle adds at least two crossing edges, so those cuts also have weight >=9. For b-changing differences the base contribution is at least 9a per module, >=9 for all r>=1. Therefore both separation requirements hold and the degree bound is attained. All state differences with b unchanged decompose into cuts; all b-changing differences decompose into uncut weights. A fixed-size per-module syndrome lookup decoder compares two distances summed across modules, giving O(r) arithmetic operations after fixed preprocessing. The included G06 script checks the local decoder and the construction for six sample sizes.

The limit `C_sel/C_full=42/(63r+1)->0` compares one target with all relative variables, not two equal tasks. An equal-target baseline using repeated triangle parities costs 27r, so the selective cost saves 22.22% relative to that baseline only. The signed-graph, fractional-cut and coding foundations are known; no novelty claim for them.

## 6. Scientific scope

The paper title expresses a research program, not a claim of universal algorithmic efficiency. The new candidate is the combined fixed-catalog formulation integrating the exact contraction, bounded-width trellis and shared integer measurement-design constraints. Its components have substantial established antecedents. No priority or peer review is claimed. A systematic comparison and independent review remain open. The code and tests are synthetic, not evidence of a cryptographic vulnerability or a deployed sensing system.
