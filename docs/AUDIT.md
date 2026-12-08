# Release audit / Objective Lock

PRIMARY OBJECTIVE: original, verifiable selective reconstruction.
CURRENT GATE: G09 compact representation, fixed binary catalog and one binary target.
DEFINITION OF DONE: exact structural contraction; robust distance and decoder; exact cost formulation; finite checks and scoped literature.
NON-GOALS: universal polynomial-time claim, cryptographic attacks, GPU/cloud, exhaustive scientific priority claim.

## PASS (scoped)

- Algebraic contraction and robust-distance criterion: proof in THEORY.md.
- Trellis representation, decoder and shortest-path extended optimization: proof in THEORY.md.
- Explicit exponential minimal-set family with bounded-width trellis: proof and tests.
- G09 finite checks: evidence/G09_results.txt. Independent brute-force checks are validation only; no minimal-set enumeration is used by the core algorithms.
- G06 local decoder and K7 construction: unchanged script copied and independently rerun; evidence matches archived output.

## HOLD / open

- Scientific priority and independent peer review: not established.
- General polynomial-time integer optimization or bounded trellis width: not established.
- General nonlinear/continuous, multi-target, adaptive and persistent-failure settings: outside this release.
- Numerical MILP solver: optimum status plus feasibility checked; not a formal exact-arithmetic certificate for arbitrary instances.
- Public repository creation and license/individual authorship confirmation: pending owner action. GitHub lookup returned 404 (nonexistent or inaccessible); the available connector has no create-repository action. No repository, publication or release has been created or altered.

## Release preparation decisions

The proposed tag is v0.1.0, with institutional attribution in CITATION.cff pending confirmation. The original research title is retained as a program title with a scoped subtitle in the mathematical note. No license has been chosen. Prior G06 files were read and copied, not changed. Earlier numeric figure for r=51: correct full cost is 81957; the formula is unchanged.

## v0.1.1 documentation update

Added README comparison, COMPARISON.md, references, Spanish overview and change log. No new experiment or performance claim. Prior v0.1.0 ZIP SHA-256: `a6d1ae35666036571f35288bb825338302cef00850cd4b73c66d7e1743c83b16`. Source code, tests and evidence are byte-identical to the prior package; mathematical formulas are unchanged.


## v0.1.2 documentation update / publication preparation

Required additions requested by the laboratory: technological contribution with explicitly prospective use cases, developer example, citation guidance and a scientific roadmap with acceptance criteria. The previous v0.1.1 release is preserved as LAST_KNOWN_GOOD; its ZIP SHA-256 is `b3e09220611c52649df48d32b1004c70ae83dfbdc87845d3cfd3dacc0402b5f2`. Mathematical claims, core code, tests and prior evidence remain unchanged. A new documentation example was executed with the unchanged core, including the optional numerical solver (evidence/v0.1.2_example.txt). No field performance, new theorem, or benchmark is claimed. Future gates are open and do not block publication of a research snapshot. Public repository creation and individual authorship/license decisions remain pending; the repository lookup again returned 404, which does not distinguish an absent repository from an inaccessible one. The historical release preparation tag above was for v0.1.0; the current candidate tag is v0.1.2.


## v0.1.3 documentation update / scientific motivation

Added RSA and integer factorization as scientific motivations in README, Spanish overview, roadmap, references and citation metadata. The RSA reference metadata was checked against MIT and DBLP. No new theorem, experiment, cryptographic application, or performance claim; no new gate. Theory, source code, tests and evidence remain byte-identical to v0.1.2. LAST_KNOWN_GOOD v0.1.2 ZIP SHA-256: `7a14113109f8bdda7c92bd7dba677e1bef9c89703607f643fc6979f940c415c7`. Publication, licensing and individual authorship remain pending.


## v0.1.4 editorial clarification

The research motivation now distinguishes scope and potential applicability from mathematical or cryptographic superiority. Mathematical theory, quantitative comparisons, technological contribution, code, tests and evidence remain byte-identical to v0.1.3. No new mathematical result or experiment is claimed. The scientific roadmap remains open and unchanged in substance. Publication and individual authorship/license decisions remain pending.
