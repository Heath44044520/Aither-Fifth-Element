# Branch A — linear vacuum stability audit

## Intended operator structure

The reported Branch A construction uses
\[
G_k=H_kR_J,
\]
where \(H_k\) is built from a pure-imaginary spatial vector contribution \(V_k\) and a mass/internal term reported as
\[
m_0^2(I+\beta I_3).
\]
The working elements are \(I_3=e_5e_6e_7\) and \(J=e_1e_2\). The exact order of left/right multiplication and the full definition of \(H_k\) must be taken from the master-action source, not reconstructed from this summary.

## Reported representative

For \(\|v\|^2=0.09\), a reported direct 256-dimensional spectral calculation gave:
- maximum real part \(\gamma_{\max}=+0.1430908802\);
- nonzero real parts for all 256 eigenvalues;
- real parts of both signs;
- imaginary parts approximately in \([-0.09,+0.09]\).

## Verdict

**FALSIFIED:** the Branch A linear vacuum-stability claim fails for this stated representative, assuming the reported generator and numerical calculation are correct.

A nonlinear quartic term whose first contribution to the equations is higher order at \(\Psi=0\) cannot change the eigenvalues of the linearization at the origin. It may affect finite-amplitude evolution, but it does not retroactively make the origin linearly stable.

## What this verdict does not say

- It does not falsify all possible Branch A parameter choices.
- It does not prove Branch B unstable.
- It does not establish nonlinear boundedness or unboundedness.
- It does not settle ghost freedom.

## Required artifact

Add the exact Branch A generator definition, full parameter file, eigensolver script, raw eigenvalue output, residual checks, and software versions.
