# Universal Selective Reconstruction: Structural Contraction and Optimal Measurement Costs

**VSL-USR | Vehicle Systems Lab | v0.1.4 research candidate | 2026-12-08**

A reproducible mathematical research project about recovering a target property without reconstructing every unknown variable. This release studies fixed catalogs of binary linear measurements, unknown nuisance variables, repeatable measurements with additive costs, and a bounded number of adversarial observation errors. It is not a claim of a universal polynomial-time reconstruction method, a new cryptographic attack, or independently established scientific priority.

## Scientific motivation: from RSA to Universal Selective Reconstruction

Mathematical questions raised by RSA (Rivest-Shamir-Adleman), integer factorization and information recovery motivate the broader research program of Universal Selective Reconstruction. RSA was introduced by Rivest, Shamir and Adleman in 1978 [doi:10.1145/359340.359342](https://doi.org/10.1145/359340.359342). Studying the distinction between identifying recoverable information and solving an entire inverse problem motivated a broader question: **which target properties can be recovered exactly, with what robustness, and at what minimum measurement cost, without reconstructing the complete unknown state?**

RSA is a public-key cryptosystem with a specific cryptographic purpose. VSL-USR pursues a broader research objective: a mathematical framework for recovering target properties across different technological domains, starting with exact results for fixed binary linear measurement catalogs. Its potential applications span sensing, telemetry, distributed systems and communications. The distinction is one of research scope and potential applicability, not mathematical or cryptographic superiority. Connections to nonlinear arithmetic and cryptography remain open questions under G13; no improvement in RSA factorization or cryptographic security is claimed.

**Research keywords:** universal selective reconstruction, RSA (research motivation), integer factorization (research motivation), cryptography, inverse problems, structural contraction, binary linear measurements, nuisance variables, function-correcting codes, syndrome trellises, robust recovery, optimal measurement costs.

## Three research objectives

1. **Identify** what can be recovered exactly, with a specified error guarantee.
2. **Construct** a selective decoder that does not require recovering all nuisance variables.
3. **Minimize** total measurement cost for the same guarantee.

## Results included

- Exact contraction for independent chains of segmented measurements (with additive costs and individual errors).
- A modular signed-graph example with exact optimal selective and full-reconstruction costs, rechecked in G06.
- An affine syndrome-trellis construction for a general fixed binary catalog and one binary target; exact weighted distance, decoding and a mixed-integer formulation of measurement-cost minimization, without enumerating minimal recovery sets.
- An explicit family with `2**64` minimal recovery sets and only 380 trellis states (128 catalog entries); width at most four states. This family illustrates representation compression, not a universal bound.

The last result integrates established syndrome trellises and shortest-path duality. The mathematical statements and finite checks are supplied; novelty of the integration is an open research question. See [prior art and scope](docs/REFERENCES.md) and [audit](docs/AUDIT.md).

## What distinguishes VSL-USR from existing approaches?

The state is unknown, but the measurement catalog and the target are known. VSL-USR addresses **joint robust target recovery and minimum measurement cost under a fixed catalog**. It is not the first approach to selective recovery, error correction, sensor selection or trellis decoding.

| Established approach | Relationship to VSL-USR |
|---|---|
| Functional observability (Montanari et al., 2022) | Targets partial state recovery and sensor/observer design in dynamical systems. VSL-USR specializes in static binary catalogs, repeatable observations, additive costs and bounded individual adversarial errors. |
| Function-correcting codes (Lenz et al., 2023; Ho and Rajput et al., 2026) | Protect a function instead of the entire message. VSL-USR takes the physical measurement rows and target as fixed; it optimizes integer repetitions, not an unrestricted encoding or a freely chosen generator matrix. |
| Unequal error protection and integer programming (2015) | Optimize protection levels through code design and column multiplicities. Our closely related problem uses fixed allowable rows and prices and an exact syndrome-trellis extended formulation. |
| Classical syndrome trellises (Wolf, 1978; Forney, 2005) and shortest-path threshold optimization (2018) | Supply the underlying representation, decoder and optimization machinery. VSL-USR combines them to identify, decode and optimize a target on the same structural representation with shared measurement variables. |

**Quantified results under explicit controls:**

- Equal target, catalog, unit measurement costs and error budget: in the modular K7 family (positive odd r, e=(9r-1)/2), the exact selective optimum is 21r versus 27r for repeated triangle-parity recovery, a **22.22% reduction in measurement cost**. The control is repetition, not the best of every existing code or method.
- Different recovery tasks on the same catalog and error budget: 21r versus r(63r+1)/2 for full relative-state reconstruction. The ratio 42/(63r+1) tends to zero, but full recovery protects more information, so this is not an equal-task speedup.
- Representation size: a specific catalog of 128 entries has 2^64 minimal recovery sets and an affine trellis of 380 vertices and 504 arcs. This avoids explicit minimal-set enumeration; the paired-measurement example also has a direct efficient analytic solution. No speedup over that solution or arbitrary existing algorithms is claimed.

The candidate contribution is the **joint fixed-catalog formulation and its exact structural examples**, with full proofs and reproducible checks. Scientific priority of this synthesis remains open. See [detailed comparison and baseline definitions](docs/COMPARISON.md), [references](docs/REFERENCES.md) and [theory](docs/THEORY.md).

## Why this matters to existing technology

**Optimize information acquisition before acquiring the data.** Given a target and the physically available measurements, VSL-USR provides a mathematical way to choose observations, specify an error guarantee and recover only the requested property. The research can inform developers designing embedded and IoT readouts, binary telemetry, distributed parity monitoring and selective integrity checks. Potential benefits include fewer readouts, lower communication demand and less unnecessary processing; energy, bandwidth and latency savings require application-specific validation. Existing selective sensing and coding methods are credited, not presented as absent.

For example, a catalog with two differently priced readouts of each of three independent bits can recover their XOR under one arbitrary observation error at the exact cost of nine synthetic units. A runnable example using the current implementation, engineering mappings, test metrics and limitations are provided in [Technological contribution](docs/TECHNOLOGY.md). The K7 equal-target result above is a proved measurement-cost improvement over repetition, not an asserted deployed performance gain.

## What we are investigating next

Our long-term program studies when a system can be replaced by a smaller representation that preserves recoverability, robustness and optimal cost. The next step is a fair benchmark of the existing formulation before opening further mathematical extensions.

| Gate | Research direction | Intended outcome |
|---|---|---|
| G10 | Equal-target baselines and resource benchmarks | Identify where trellis formulation has a practical advantage or limitation. |
| G11 | Structural contraction and catalog ordering | Prove conditions for compact representations and cost equivalence. |
| G12 | Multiple targets and priority levels | Extend selective guarantees beyond one bit. |
| G13 | Finite fields, nonlinear and continuous models | Establish which results generalize and where new assumptions are needed. |
| G14 | Adaptive, dynamic and persistent-error models | Study guarantees for more realistic measurement conditions. |
| G15 | Authorized technology pilot | Test actual measurement, communication and computational benefits. |
| G16 | Originality comparison and independent review | Establish the scientific contribution and prepare a reviewed manuscript. |

See the [scientific roadmap](docs/ROADMAP.md) for precise acceptance criteria, status and stop rules. These are open research gates, not results already achieved or prerequisites for publishing the present snapshot.

## Cite and build on the research

Please cite the specific version you use (see [CITATION.cff](CITATION.cff)) and credit the underlying literature in [REFERENCES.md](docs/REFERENCES.md). We invite mathematical scrutiny, reproducible comparisons and new application mappings. Individual author metadata and the license remain subject to laboratory confirmation; no reuse license is granted by this package. Scientific priority and future citations are not guaranteed.

## Reproduce

Python 3.10+ for the standard-library core. Python 3.11+ is required for the pinned optional SciPy 1.17.0 solver. The full suite was tested on Python 3.13.5.

```bash
python -m pip install -r requirements.txt
python tests/verify.py
python tests/verify_g06.py
```

Without SciPy, `verify.py` explicitly skips the optimization checks; all other checks run. The archived G09 evidence was generated with SciPy 1.17.0. The solver uses numerical MILP arithmetic: exactness is proved for the formulation, not independently certified for arbitrary numerical solver outputs. Each returned design is checked for feasibility by integer shortest-path computation. The small test instances are compared with independent enumeration or closed-form optima.

See [mathematical note](docs/THEORY.md), [Spanish overview](docs/RESUMEN_ES.md), [G09 results](evidence/G09_results.txt), and [G06 results](evidence/G06_results.txt).

## Status and rights

Research candidate, not peer reviewed. All tests are synthetic. The release is prepared for author review and repository upload; no publication has been performed by this package. No license is selected or granted here; rights and author metadata must be confirmed by Vehicle Systems Lab before any release under an explicit license.
