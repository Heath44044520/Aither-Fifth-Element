# Spectral audit protocol

## Minimum reporting standard

For every operator spectrum:
- define the operator exactly;
- state dimension and basis ordering;
- state parameter values and units;
- report solver, precision, tolerances, and convergence checks;
- report eigenvalue residuals \(\|Gv-\lambda v\|\);
- report maximum and minimum real parts;
- inspect multiplicities and spectral symmetries;
- test eigenvector conditioning or nonnormality;
- distinguish eigenvalue stability from bounded time evolution.

## Stability distinctions

For \(\dot x=Gx\), eigenvalues with positive real part imply linear instability. If all eigenvalues have negative real parts, the origin is asymptotically stable. If eigenvalues lie on the imaginary axis, boundedness additionally requires that the corresponding Jordan blocks be semisimple and that the full evolution operator be bounded.

A nonnormal matrix can exhibit substantial transient growth even when its eigenvalues are not in the right half-plane.

## Conservation claims

A proposed quadratic invariant \(Q(x)=x^\dagger Hx\) is conserved when
\[
G^\dagger H+HG=0
\]
under the stated adjoint and evolution convention. If \(H\) is indefinite, conservation alone does not establish a positive norm or ghost freedom.

A reported earlier conservation claim failed generically except under special restrictions (including a special internal choice and \(\beta=0\)). Preserve the exact original claim and counterexample when adding source files.
