# Geometric and computational conventions

This file is the single place to resolve notation collisions.

## Required declaration for every calculation

1. Metric signature and basis order.
2. Clifford product convention.
3. Basis blade ordering in the 256-component coefficient vector.
4. Left- versus right-multiplication convention.
5. Definition of the dagger/adjoint.
6. Lattice vertex ordering and parity rule.
7. Units and normalization of all parameters.
8. Numerical precision, tolerances, and eigensolver method.

## Symbols currently used

| Symbol | Meaning in the working notes |
|---|---|
| \(\eta\) | Ambient metric on \(\mathbb R^{5,3}\) |
| \(\Omega_\mu{}^{am}\) | Original bridge-field notation |
| \(P\) | Rank-four projector, \(P^2=P\), \(\mathrm{Tr}P=4\) |
| \(K\) | Invariant bilinear/kinetic form; specify sector and normalization |
| \(\chi_0\) | Reference condensate matrix |
| \(I_3\) | \(e_5e_6e_7\) |
| \(J\) | \(e_1e_2\) |
| \(D_{\rm lat}\) | Discrete lattice operator |
| \(L_w\) | Weighted lattice Laplacian |
| \(\Psi_i\) | Clifford-valued field at lattice site \(i\) |

## Naming discipline

Do not use the same symbol for a matrix, bilinear form, and operator without a subscript. Prefer \(K_{\rm bridge}\), \(K_{\rm stab}\), \(G_k\), and \(D_{\rm lat}\).
