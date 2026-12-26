# D5 lattice construction

## Working baseline

The fixed comparison baseline carried forward from the research notes is:
- 512 lattice sites;
- \(h=2,\ S=4\);
- even-sum parity selection;
- 40 minimal roots;
- 256-dimensional \(\mathrm{Cl}(5,3)\) fibre;
- \(m_0^2=0.09,\ \kappa=1.0,\ \beta=0.5\).

The full state space for a sitewise Clifford-valued field has dimension
\[
512\times256=131{,}072.
\]
This does not mean a dense \(131{,}072\)-square matrix should be formed. Use matrix-free application, block structure, sparse methods, or Krylov methods where appropriate.

## Reported mode counts

- 512 lattice modes total.
- 32 self-conjugate modes.
- 240 conjugate pairs.

These counts sum to \(32+2(240)=512\).

## Reported weighted Laplacian spectrum

Multiplicity notation \((\lambda,\text{multiplicity})\):
\[
(0,1),(0.4,10),(0.7,40),(0.8,5),(0.9,80),(1.0,136),(1.1,200),(1.2,40).
\]
Multiplicities sum to 512.

## Reported \(D_{\rm lat}^2\) spectrum

\[
(0,142),(0.01,120),(0.02,120),(0.06,80),(0.08,10),(0.09,40).
\]
Multiplicities sum to 512. The reported kernel dimension is 142.

## Failed identity

The proposed identity \(D_{\rm lat}^2=-L_w\) did not pass in the reported audit; residual was approximately \(0.975\). Preserve the residual definition and norm used in the original script when adding its output.

## Reproducibility requirements

Commit vertex list, edge/root list, adjacency/weight construction, parity selection, Fourier convention, operator matrix-free action, and a deterministic test suite.
