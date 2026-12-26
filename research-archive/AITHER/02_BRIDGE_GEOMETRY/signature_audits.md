# Bridge-sector signature audits

## Invariant form

The reported mixed-sector bilinear is
\[
K(X,Y)=\operatorname{Tr}\!\left(\eta_-^{-1}X^T\eta_+Y\right),
\]
where \(X,Y\in\operatorname{Hom}(V_-,V_+)\), and \(\eta_\pm\) are the restricted metric matrices.

For the stated split, the reported inertia is
\[
\operatorname{Inertia}(K|_{\mathfrak m})=(8,8).
\]

## Consequence of Sylvester's law

For any real nonsingular change of basis \(S\),
\[
K\mapsto S^TKS
\]
has the same inertia. Therefore, a real invertible rescaling or basis change cannot turn an \((8,8)\) form into a positive-definite form.

This is a mathematical obstruction to a simple “rescale the ghosts away” proposal. It does not, by itself, prove that every possible constrained or gauge-quotiented theory is inconsistent; that requires a full constraint and physical-state analysis.

## Stabilizer caveat

The stabilizer is noncompact. Its gauge-sector kinetic form and the treatment of its constraints remain unresolved. The mixed-sector calculation does not settle the stabilizer problem.

## Reproduction checklist

- Publish \(\eta_+\), \(\eta_-\), and the ordered basis of \(X\).
- Construct the 16-by-16 Gram matrix.
- Compute exact inertia (prefer rational/exact arithmetic where possible).
- Check symmetry and nondegeneracy.
- Verify invariance under the stated stabilizer action.
