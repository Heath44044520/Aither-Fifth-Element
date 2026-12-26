# Condensate scalar potential

## Working reference configuration

The reported reference matrix is
\[
\chi_0=\operatorname{diag}(1,1,-1,-1,1,-1,1,-1).
\]

The candidate potential is
\[
V(\chi)=\frac{\lambda}{4}\left\|\chi^2-v^2I\right\|_F^2,
\]
where \(\|\cdot\|_F\) is the Frobenius norm.

## Interpretation caution

The Frobenius norm is positive definite as a Euclidean matrix norm. That does **not** imply that the parent field theory's kinetic metric is positive definite. Potential boundedness and kinetic ghost freedom are distinct tests.

## Reported audit results

- Orbit dimension: 16.
- Euclidean normal dimension: 48.
- Trace-form inertia in one normal-bundle calculation: \((28,20,0)\).
- A later \(Z_2\)-restricted normal analysis reported a 26-dimensional normal space, Hessian nullity 32, and eight exact modes.
- A quartic minimization audit reported \(V_4^{\min}=1/24\) on the unit sphere.

The different dimensions refer to different stages/restrictions and must not be merged without the exact definitions of the orbit, ambient space, and \(Z_2\) action.

## Required next documentation

Include the explicit group action, tangent map, orthogonal-complement convention, Hessian matrix, and exact sum-of-squares identity. State whether “normal” is defined using the Frobenius metric or the invariant indefinite form.
