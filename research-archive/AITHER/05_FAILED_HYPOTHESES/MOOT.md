# MOOT — Minimum/Minimal Odd Obstruction Theory

## Record

MOOT was explored as a possible mechanism in the bridge/ghost investigation. The working research record marks it **FALSIFIED / KILLED** in its proposed form.

## Archival rule

Do not revive the label as though it were an accepted mechanism. If a future construction shares some ingredients, state the differences and formulate a new falsifiable claim.

Executive Summary
After extensive numerical exploration (ER graphs, RGGs, cubic lattices, constrained channels, Verlet + quartic, bias actuators, multi-seed tests, etc.), the core claim of the Minimal Odd Obstruction Theorem (MOOT) — that odd-length cycles in a discrete pregeometric graph with SU(2) connections create unavoidable triple obstructions that seed persistent roots, stable proto-solitons, a condensation ladder, and ultimately emergent spacetime — does not hold in the minimal models tested.
The pipeline breaks at multiple independent points. The following are the kill shots, listed in order of severity.

Kill Shot 1: No Extensive Soft Kernel from Odd Cycles (Ch0 falsified)
In ER graphs at c ≈ 2.0–2.05 (the critical regime), the algebraic kernel of the Laplacian near λ=0 is trivial or dimension-1.
Odd-cycle detection (triangles or higher) did not produce the predicted 4–8 (or even extensive) near-zero modes.
The soft spectral ridge (λ ≈ 0.013–0.05) exists empirically but is not anchored by topological obstructions in the way claimed.
Tested ensembles: ER, 3-regular random, various seeds. Result consistent.
Implication: The microscopic “algebraic obstruction” that was supposed to generate the entire soft ridge does not appear.

Kill Shot 2: Single Proto-Solitons Are Not Robust (Ch4 falsified / conditional)
In clean conservative Verlet + quartic nonlinearity (no hidden bias), Gaussian initial packets decay rapidly.
Late PR/N drops to ~0.27, center count → 0, quartic strain → 0.
The “strengthened obstruction actuator” in the original moot_sim.py (sin(5πθ) frustration, global amplification, noise, first-order update) was required to maintain strain plateau and high soliton_PR.
When the hidden terms are removed, solitons do not self-focus or persist.
Implication: Proto-solitons are not a spontaneous, minimal outcome of MOOT roots + quartic. They require extra engineering.

Kill Shot 3: No Dimer Binding or Condensation Ladder (Ch6–8 falsified)
Two-soliton binding test (both random Gaussians and stable-seed superposition) gave ΔE ≈ 0.
No measurable attractive interaction, no equilibrium separation, no strain release.
Even when single objects could be forced to exist, they did not form dimers, chains, helices, or sheets.
The predicted ΔE ≈ –0.14 m was never observed (best case was ~0.25 % of target).
Implication: The entire cosmological flattening mechanism (roots → solitons → binding → ladder → flat spacetime) has no numerical support in the tested models.

Kill Shot 4: Path-Based Parity / Interference Is Fragile (channel tests)
In unconstrained lattices, parity flips were path-dependent and disappeared at larger N.
Even in heavily constrained dual-channel geometries, reliable topological control of interference (bright ↔ dark) required extreme tuning and still failed consistently in clean dynamics.
Implication: The Z₂ Berry-phase / Möbius-like flip does not provide robust, scalable logic or transport control as originally hoped.

Kill Shot 5: Representation Issue with the Möbius Flip
The original assumption that a single odd cycle produces a clean, local π-phase obstruction (simple Z₂ flip) appears to have been a misrepresentation from the beginning.

In practice, the numerics suggest any useful obstruction may require composite/multi-defect objects (ternary, quaternary, or higher-order clusters) whose combined holonomy produces large effective windings (>720°). Single-cycle roots were too weak to anchor anything persistent.
Positive Survivors (what still stands)
Percolation and giant-component formation at c ≈ 2.
Existence of a soft spectral ridge and coherent wave propagation on critical graphs.
The general idea that frustration + nonlinearity can produce localized strain storage is real, but it is not automatically tied to odd cycles in the minimal way claimed.
Recommendation for Restart
You said it best: “I had the scale of the obstruction wrong the entire time.”
Suggested clean restart (non-biased by small-degree assumption):
Drop the c≈2 ER/RGG bias. Start with regular or near-regular graphs (3-regular, 4-regular, or small Möbius-strip / twisted lattices) where you can plant controlled multi-defect clusters.
Define obstructions via explicit SU(2) holonomy around small plaquettes instead of simple triangle counting.
Use second-order conservative dynamics from the beginning (Verlet, no first-order hacks).
Test for composite defects (e.g., forced 3- or 4-cycle clusters) and measure whether they produce stable zero modes or localized strain without extra actuators.
Only after that, re-introduce quartic or other nonlinearity.
