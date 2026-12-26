# Computational artifacts

This directory is reserved for source scripts and reproducible computational experiments.

## Recommended structure

```text
scripts/
├── environment/
│   ├── requirements.txt
│   └── versions.txt
├── bridge/
├── condensate/
├── d5/
│   ├── lattice_build.py
│   ├── branch_a.py
│   └── branch_b.py
└── tests/
```

## Every script should include

- purpose and exact claim tested;
- input parameters and defaults;
- metric, basis, and blade-order conventions;
- deterministic random seed where applicable;
- solver and tolerance information;
- assertions and pass/fail conditions;
- output path and a short machine-readable summary.

Do not commit only screenshots of output. Preserve raw text/CSV data and the exact script that produced it. Avoid committing large generated binaries unless they are essential; use Git LFS if appropriate.
