# Technological contribution and developer starting points

VSL-USR v0.1.2 | Vehicle Systems Lab | 2026-12-08

## A mathematical contribution for engineering

The central question is not how to acquire every available datum faster. It is how to determine, *before acquisition*, the least expensive set of measurements that guarantees recovery of a chosen property under an explicit error budget. For a fixed binary catalog, VSL-USR brings together algebraic contraction of unknown nuisance variables, exact target separation, a selective decoder and an integer measurement-design formulation on a common trellis. The implementation is a research reference, not a production SDK.

This connects functional observability (Montanari et al., 2022, https://doi.org/10.1073/pnas.2113750119), function-correcting codes (Lenz et al., 2023, https://doi.org/10.1109/TIT.2023.3279768), unequal error protection, trellis decoding and combinatorial optimization. See [comparison](COMPARISON.md) and [references](REFERENCES.md) for specific antecedents. The proposed contribution is the fixed-catalog synthesis and exact structural examples, not priority for selective sensing, coding or shortest paths individually.

What engineers can use mathematically today:

- **Design before acquisition:** test whether a target is identifiable; optimize the number and choice of repeated observations with different prices.
- **Recover with a guarantee:** when the exact separation is at least 2e+1, recover the binary target despite at most e individual erroneous observations, without outputting the full nuisance state.
- **Reduce representation size where structure permits:** use an affine trellis instead of listing minimal recovery sets. Width, not just catalog length, determines whether this is practical.
- **Compare on a common basis:** hold target, catalog, prices and error budget fixed. Report measurement cost separately from execution time, memory, communication and energy.

The cost advantage is established for the named synthetic baselines in [COMPARISON.md](COMPARISON.md): 22.22% fewer unit-cost measurements than repeated triangle evaluations at equal target and robustness in the modular K7 family; 380 trellis states instead of explicitly listing 2^64 minimal recovery sets in the paired family. Neither number is a measured improvement in latency, bandwidth, power or deployed reliability.

## Technology opportunities and testable benefits

The following are proposed engineering mappings. They are not field trials or claims that existing technologies lack selective methods. A valid mapping to a static binary linear target and fixed catalog is required for applying the current theorem. If a mapping changes the model, it belongs to the research roadmap.

| Domain | First candidate use | Benefit to measure | Essential qualification |
|---|---|---|---|
| Embedded/IoT sensing | Select repeated digital status or parity observations from fixed readout channels. | Readouts, acquisition energy, recovery guarantee. | Physical state must stay fixed during a measurement batch; persistent sensor failure is not covered. |
| Spacecraft telemetry | Recover a specified binary parity/status relation from available encoded telemetry channels. | Downlinked bits, acquisition cost, target error rate. | Not general orbit estimation, not a flight-ready safety monitor. |
| Distributed systems | Evaluate a global XOR over local states through available relational readings. | Messages/bytes, target latency, total measurement cost. | Need consistent snapshots; XOR is not consensus, OR, majority or fault diagnosis in general. |
| Data/storage and communications | Prioritize a specified linear integrity/parity property when repeated or redundant readouts have different prices. | Reads, redundancy, transfer cost, adversarial error tolerance. | Not a replacement for full integrity validation or authentication; compare with established codes. |
| Industrial monitoring/robotics | Recover a defined binary relationship from a known digital I/O measurement catalog. | Sensor activity, detection errors, time per decision. | Safety-critical decisions require independent validation and fail-safe behavior; dynamic and analog states are beyond this release. |
| AI and complex systems | Test target recovery in explicitly linear binary representations or synthetic graph-based systems. | Number of feature reads, exact recovery, resource usage. | No claim about arbitrary neural representations, semantic inference or continuous dynamics. |

A first real-world pilot should record the cost of each readout, admissible error patterns, synchronization and the target definition before collecting data. Evaluate against an equal-target baseline and measure end-to-end overhead, including preprocessing, solver time, decoder memory and I/O. Report negative results as well as improvements. Privacy or safety guarantees do not follow merely from omitting nuisance reconstruction; other information may remain in the measurements.

## Runnable developer example: three paired digital readouts

Let the unknown state contain three independent bits. The target is their XOR, not the individual bits. Two fixed readouts per bit have different prices. With one adversarial observation error, each pair needs three observations in total. The closed-form optimum is 3*(1+1+1)=9 cost units (THEORY.md section 4). From the repository root, use the standard-library core with Python 3.10+:

```python
import sys
sys.path.insert(0, "src")
from usr import paired_parity

catalog = paired_parity(3)
prices = [1, 2, 2, 1, 1, 3]
m = (3, 0, 0, 3, 3, 0)
assert catalog.identifiable
assert catalog.distance(m) == 3
assert sum(c * n for c, n in zip(prices, m)) == 9

# (number of observed zeros, number of observed ones), one flipped readout
counts = [(1, 2), (0, 0), (0, 0), (3, 0), (0, 3), (0, 0)]
assert catalog.decode(counts) == (0, (1, 2))
# Optional: after installing the pinned requirements on Python 3.11+:
# assert catalog.optimize(prices, 1) == (m, 9)
```

The example recovers target 0 with one erroneous observation; the two class distances are 1 and 2. The closed-form cost is a mathematical result for this simple family. It is not a claim that the decoder is superior to direct per-pair decoding, which is already efficient. This documentation example was run on the unchanged v0.1.1 core, including the optional solver; see [example execution](../evidence/v0.1.2_example.txt). Numerical optimization is subject to the solver caveats in THEORY.md.

## Developer and research opportunities

Use the reference implementation to test alternative catalog orderings, compressed state representations, covering integer programs, domain-specific graph decoders and cost models. A valuable contribution can be a proof, a reproducible counterexample, a benchmark against a stronger baseline, a verified application mapping or a lower-memory implementation. See [roadmap](ROADMAP.md) for acceptance criteria. Cite the version used via CITATION.cff, credit the underlying literature and state exactly which assumptions your results require. No reuse license is granted in this package; obtain permission before redistribution or derivative-code publication until the laboratory confirms licensing.
