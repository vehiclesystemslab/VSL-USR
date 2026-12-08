# Comparative scientific positioning

VSL-USR v0.1.2 | Vehicle Systems Lab | 2026-12-08

## Model and fair comparison

The input is a known fixed binary measurement catalog (a,B), a binary target b, arbitrary unknown nuisance variables w, positive additive prices c, and an error budget e. Measurements are repeatable, the state is constant, the design is nonadaptive, and at most e individual observations may be flipped. A method is compared fairly when its target, catalog, prices and error guarantee are held fixed. Measurement cost, representation size and running time are separate quantities.

## Closest related work

| Reference | Established contribution | Distinction / overlap |
|---|---|---|
| [Montanari et al. (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8740740/) | Functional observability, minimum sensor selection and low-order target observers for dynamical networks. | Selective recovery and sensing optimization are not new. Our static binary problem uses an exact Hamming separation requirement and repeatable measurements with prices. |
| [Lenz et al. (2023)](https://doi.org/10.1109/TIT.2023.3279768), [Ho (2026)](https://arxiv.org/abs/2608.29389), [Rajput et al. (2026)](https://arxiv.org/abs/2610.09011) | Function-specific protection, separation distance, redundancy and encoding optimization, including a fixed linear code with variable generator matrix. | Our target and physical rows remain fixed; multiplicities are the design variables. The separation criterion is shared. |
| [UEP integer programming (2015)](https://doi.org/10.1049/iet-com.2014.0375) | Optimize column multiplicities to meet unequal protection requirements. | This is a close mathematical antecedent. Restricting column types or adding prices does not by itself establish novelty; our candidate formulation uses a shared trellis with local potential constraints. |
| [Wolf (1978)](https://doi.org/10.1109/TIT.1978.1055821), [Forney (2005)](https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/resources/chap10/) | Trellis-based maximum likelihood decoding and minimal state spaces. | Our trellis is classical. Its use as a common representation of distance, decoding and measurement-cost constraints is the proposed integration, not a new trellis theorem. |
| [Shortest path threshold optimization (2018)](https://doi.org/10.1109/ACCESS.2018.2838570) | Minimize resources subject to a shortest-path threshold using potential variables. | The potential formulation is established. Our arcs with the same measurement label share an integer repetition variable and its price. |
| [Sole and Zaslavsky (1994)](https://people.math.binghamton.edu/zaslav/Tpapers/cas.sidma1994.pdf), [Samal (2015)](https://doi.org/10.46298/dmtcs.2134) | Signed-graph codes, frustration and fractional cut coverage. | These directly support the K7 distance and its cost lower bound. We do not claim those graph invariants as new. |

These are scoped distinctions, not assertions that established frameworks cannot express our model. In particular a standard covering integer program can also express the exact separation constraints. The candidate contribution is the documented synthesis with structural reductions and exact examples; independent priority review is outstanding.

## Baseline A: equal target and equal robustness

The K7 modular family in THEORY.md has r positive odd modules, sharing a reference fixed to zero and a common target b. Unit prices and e=(9r-1)/2 imply D=9r. Each triangle parity recovers b. A repetition baseline measures three edges per independent triangle evaluation; repeating D times and taking the majority tolerates e individual observation errors, at cost 3D=27r. The optimum on the same catalog is 21r by the balanced-cut lower bound and uniform measurements.

| r | e | Repeated triangle evaluations: cost | Exact selective optimum | Reduction |
|---:|---:|---:|---:|---:|
| 1 | 4 | 27 | 21 | 22.22% |
| 11 | 49 | 297 | 231 | 22.22% |
| 101 | 454 | 2727 | 2121 | 22.22% |

This is a proved comparison with the named repetition baseline, not a runtime benchmark or a claim of superiority over all existing coding methods. Any solver that obtains the optimum of this same model achieves the same cost.

## Baseline B: full relative-state recovery

Under the same catalog and absolute error budget, the full-reconstruction optimum is r(63r+1)/2. The ratio of selective to full cost is 42/(63r+1), which tends to zero. At r=101 the costs are 2,121 and 321,382, a reduction of about 99.34%. The full-recovery task protects 6r+1 independent bits, whereas selective recovery protects one; the comparison is between different tasks, not an equal-output algorithmic performance claim.

## Baseline C: explicit representation versus compact representation

In the paired-measurement control family (THEORY.md section 4), 128 entries admit 2^64 minimal recovery sets. The target-syndrome trellis has 380 vertices and 504 labelled arcs; max layer size is four. The minimal-set count follows analytically, not from enumeration at r=64. For the same family the direct per-pair optimum is also available in linear time, so the comparison concerns representation size relative to explicit listing, not elapsed time or a lower bound on all alternative formulations. For a general catalog, trellis width may grow and the MILP may be computationally hard.

## Reproducibility and status

The G09 code, proof and evidence remain unchanged in this documentation update. See THEORY.md and evidence/G09_results.txt; the numerical MILP checks are finite and are not general exact-arithmetic solver certificates. No new experiments are asserted here. The model is not a claim of a cryptographic attack, a deployed sensor system or universal polynomial-time efficiency. Scientific novelty of the combined formulation remains a candidate, not established priority. Public repository and licensing status remain unchanged.
