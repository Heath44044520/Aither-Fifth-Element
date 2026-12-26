# Branch B — independent stability test

## Scientific objective

Branch B is intended to answer a clean question:

> With the same fixed \(D_5\) lattice and \(\mathrm{Cl}(5,3)\) fibre, does a separately specified operator support linearly stable, bounded or purely oscillatory dynamics without changing the geometry or tuning parameters to rescue Branch A?

This is an independent comparison, not an ad hoc repair of Branch A.

## Fixed baseline to preserve

- 512-site \(D_5\) torus;
- \(h=2,\ S=4\), even-sum parity;
- 40 minimal roots;
- 256-dimensional \(\mathrm{Cl}(5,3)\) fibre;
- canonical signature \((+,+,+,+,+,-,-,-)\), with explicit transport from the interleaved basis;
- \(m_0^2=0.09,\ \kappa=1.0,\ \beta=0.5\).

## Branch A distinction

The latest Branch A description uses a pure-imaginary spatial \(V_k\), a left-acting \(H_k\), and right multiplication by \(R_J\). Branch B must state precisely which of these structural choices it changes and why that change is mathematically motivated.

## Required specification before running

1. Full operator formula \(G^{(B)}_k\).
2. Left/right multiplication order.
3. Definition of \(V_k\), internal terms, and adjoint.
4. Exact relation to the common lattice operator.
5. Proof or test of any claimed conservation law.
6. Linearization point and time-evolution convention.
7. Predicted spectral symmetry, if any.

## Pass/fail criteria

For a finite-dimensional linear evolution \(\dot\Psi=G\Psi\):
- asymptotic linear stability requires \(\Re\lambda\le0\) for all eigenvalues, with care for Jordan blocks on the imaginary axis;
- bounded purely oscillatory evolution requires an appropriate diagonalizability/boundedness condition, not merely zero real parts;
- any conserved positive-definite norm must be explicitly constructed and shown to be conserved by the generator.

Do not label Branch B a pass solely because a numerical plot looks oscillatory. Check eigenvalue residuals, conditioning, Jordan/near-defective behavior, and the proposed conserved form.

## Status

**OPEN.** No Branch B stability result is asserted in this import.
