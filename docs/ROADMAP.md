# Research roadmap: from the binary foundation to a broader theory

VSL-USR v0.1.4 | Vehicle Systems Lab | 2026-12-08

**Primary objective:** develop and establish a scientifically useful, original and verifiable theory of selective reconstruction: identify what can be recovered, construct its recovery, and minimize its cost. The current release covers one binary linear target under a fixed catalog, static states, nonadaptive repeatable observations, positive additive prices and bounded individual observation errors.

## Completed foundation (scoped)

G00-G03 developed the problem and independent-chain contraction. G04-G08 investigated antecedents, shared nuisance variables, exact modular K7 costs, mathematical audit and recovery-set equivalence. G09 established the exact affine syndrome-trellis representation, distance/decoding and cost formulation without listing minimal recovery sets. The release retains verified G06/G09 evidence rather than asserting all historical experiments as reproducible. Mathematical claims are scoped in THEORY.md. Independent novelty and broader applicability remain open.

**Release gate:** publish the documented research snapshot after repository/rights decisions. Future gates are not prerequisites for this snapshot, and no passed mathematical gate is silently reopened. Only evidence that invalidates a prior claim triggers a correction with version history preserved.

## Continuing research gates (proposed; no deadlines or results implied)

| Gate | Research question and purpose | Minimum evidence to close | Status |
|---|---|---|---|
| USR-G10 | Equal-target benchmarking: when is the common trellis preferable to direct elimination, covering ILP and domain-specific methods? | Predefined same-catalog, same-target, same-price, same-error experiments; report optimum or certified bounds, preprocessing, time, memory and counterexamples. A reproducible negative result also closes the comparison. | OPEN / REQUIRED for stronger performance claims |
| USR-G11 | Structural compactness: which catalog structures and orderings guarantee bounded or slowly growing trellis width? Can exact cost-preserving contraction be improved? | Explicit structural criterion with proof or counterexample; compare state and arc counts and cost/decoder equivalence. Distinguish representation size from MILP solve complexity. | OPEN / EXPERIMENTAL |
| USR-G12 | Multiple targets and priority levels: recover a selected vector or hierarchy instead of one bit. | Specify target classes and error guarantees, prove a characterization and decoder/cost formulation or a limiting result; independently check synthetic cases. | OPEN / EXPERIMENTAL |
| USR-G13 | Beyond binary linear systems: finite fields, nonlinear targets, then continuous/noisy inverse problems where appropriate. | State each new model explicitly, including noise and stability; prove a scoped reconstruction result or a counterexample. Do not extrapolate binary Hamming guarantees. | OPEN / EXPERIMENTAL |
| USR-G14 | Operational robustness: adaptive readings, time-varying states, erasures and persistent/correlated sensor errors. | A precisely specified alternative error model, guarantee or impossibility result, and fair cost comparison. | OPEN / EXPERIMENTAL |
| USR-G15 | Technology pilot: an authorized digital sensing, telemetry or distributed-monitoring use case. | Verify the mapping from actual measurements to the mathematical model; publish permission-safe data/protocol, baselines and end-to-end resource/reliability results. No safety-critical deployment is implied. | OPEN / OPTIONAL until a technology claim is made |
| USR-G16 | Originality and scientific dissemination: establish what the joint formulation adds to the literature. | Theorem-by-theorem comparison with fixed-catalog/UEP, functional observability, codes, trellises and optimization; independent review, resolved objections, citation and versioned manuscript. Scientific priority is not assumed. | OPEN / REQUIRED for an independent novelty claim |

G16 literature and independent review may proceed alongside other research, without blocking the initial public research snapshot. Gates can close with a demonstrated limitation; success is evidence, not a mandatory positive result. G10 is the shortest next technical gate: benchmark the existing construction before expanding it. G11-G15 are prospective extensions, not promised deliverables or established applications.

## Long-term scientific ambition

We aim to connect target identifiability, robust selective reconstruction, structural equivalence and cost minimization across mathematical models. A useful outcome may be a new theorem, a provably optimal construction, an efficient special-case algorithm, a reusable benchmark or a rigorous boundary of applicability. The word Universal denotes this research direction, not a proof of general algorithmic efficiency. RSA and integer factorization motivate the broader research question. A possible theoretical connection to nonlinear arithmetic models belongs to the existing exploratory G13; it would require a precise model and proof before any claim. No extension to RSA or other cryptographic inversion is claimed. No new mandatory gate is created.

## Reproducibility and community review

Every new claim should specify assumptions, proof, baseline, input distribution or dataset, error model, metrics, software version and stopping rule. Separate measured performance from analytic projections. Preserve the last known good release, publish corrections and record both failures and successes. The versioned CITATION.cff provides institutional attribution; individual authorship and the reuse license are to be confirmed by Vehicle Systems Lab. The laboratory welcomes technical scrutiny, and will not guarantee future citations or imply priority before review.
