# AITHĒR — Geometric Algebra Research

An open research archive for investigations involving split-signature geometry, Clifford algebras, bridge sectors, condensate geometry, and discrete \(D_5\) dynamics.

**Purpose:** preserve definitions, derivations, computational audits, failed hypotheses, and open questions in a reproducible form. This repository is a research notebook and does **not** claim that the framework is a validated physical theory.

## Research discipline

Every claim should be assigned one of four statuses:

- **ESTABLISHED** — follows from a stated mathematical definition or has been independently reproduced.
- **PROVISIONAL** — supported by a calculation or argument, but not yet independently verified.
- **FALSIFIED** — the stated claim failed a specific test under documented assumptions.
- **OPEN** — unresolved; no conclusion should be inferred.

A result is only as strong as its assumptions, conventions, and reproducible evidence. Numerical output must include code, parameters, tolerances, and environment details whenever available.

## Repository map

```text
AITHER/
├── README.md
├── RESEARCH_STATUS.md
├── CHANGELOG.md
├── 01_FOUNDATIONS/
│   ├── spin_5_3.md
│   ├── clifford_algebra.md
│   └── geometric_conventions.md
├── 02_BRIDGE_GEOMETRY/
│   ├── projector_construction.md
│   ├── signature_audits.md
│   └── ghost_problem.md
├── 03_CONDENSATE/
│   ├── scalar_potential.md
│   ├── normal_bundle.md
│   └── phase_7_audits.md
├── 04_D5_CLIFFORD_DYNAMICS/
│   ├── lattice_construction.md
│   ├── branch_A.md
│   ├── branch_B.md
│   └── spectral_audits.md
├── 05_FAILED_HYPOTHESES/
│   ├── MOOT.md
│   ├── BRST_claim.md
│   └── holonomy_no_go.md
├── 06_OPEN_PROBLEMS/
│   ├── ghost_freedom.md
│   ├── vacuum_stability.md
│   └── next_experiments.md
└── scripts/
    └── README.md
```

## Important scope note

This initial import is a structured carry-forward of the research record available at the time of assembly. It summarizes prior reported audits; it does not include the original source code, raw output files, or independent reruns unless those artifacts are added separately. Numerical values marked as reported should be checked against the original scripts before being treated as independently reproduced.

## Suggested first actions

1. Commit this archive as the initial research baseline.
2. Add original scripts and raw output to `scripts/` and a versioned `results/` directory.
3. Record the Python, NumPy, SciPy, and platform versions used for every computational audit.
4. Keep each new experiment in a separate branch or commit, with a short hypothesis and a falsifiable pass/fail criterion.
