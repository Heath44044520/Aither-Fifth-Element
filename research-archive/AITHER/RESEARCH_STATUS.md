# AITHĒR research status ledger

**Snapshot:** 2026-12-03  
**Purpose:** distinguish verified algebraic facts from reported computational results, failed claims, and unresolved physical questions.

## Executive status

| Area | Status | Current conclusion |
|---|---|---|
| \(\mathfrak{so}(5,3)\) dimension and metric signature | ESTABLISHED, subject to convention check | 28 generators; chosen metric has signature (5,3). |
| Cartan/Killing inertia | PROVISIONAL | Reported as (13,15); preserve convention and normalization with the derivation. |
| Stabilizer and mixed bridge split | PROVISIONAL | Reported 12 stabilizer + 16 mixed generators. |
| Bridge kinetic signature | PROVISIONAL | Reported inertia (8,8); no positive-definite rescue by basis rescaling. |
| Projector construction | PROVISIONAL | \(P^2=P\), \(\mathrm{Tr}P=4\) used as preferred rank-four construction. |
| Scalar potential and condensate audits | PROVISIONAL | Several exact algebraic identities reported; source derivations/scripts should be attached. |
| D5 lattice mode count and spectra | PROVISIONAL | Reported exact finite-lattice counts; audit source files needed. |
| Branch A linear vacuum stability | FALSIFIED for stated representative | Reported positive real spectral part at \(\|v\|^2=0.09\). |
| Branch B stability | OPEN | Must be specified and tested without changing the common baseline. |
| Ghost-free physical theory | OPEN | No accepted resolution for the noncompact stabilizer / mixed-sector signature issue. |
| Cosmological interpretation | OPEN | Deprioritized until bridge, vacuum, and ghost questions are resolved. |

## Core conventions and reported baseline

- Ambient real vector space: \(\mathbb{R}^{5,3}\).
- One interleaved metric convention used in the working notes:
  \[
  \eta=\operatorname{diag}(+1,-1,+1,-1,+1,-1,+1,+1).
  \]
- Equivalent canonical signature notation after a basis transport:
  \((+,+,+,+,+,-,-,-)\).
- Clifford algebra: \(\mathrm{Cl}(5,3)\), real algebra dimension \(2^8=256\).
- Lie algebra dimension: \(\dim\mathfrak{so}(5,3)=8\cdot7/2=28\).

Do not silently mix the interleaved and canonical basis orderings. Record the explicit permutation whenever changing between them.

## Carry-forward numerical ledger

### Bridge sector

Reported:
- Stabilizer dimension: 12, described as \(\mathfrak{so}(2,2)\oplus\mathfrak{so}(3,1)\).
- Mixed bridge dimension: 16.
- Mixed-sector invariant kinetic inertia: \((8,8)\).
- Projector rank: 4, with \(P^2=P\) and \(\operatorname{Tr}P=4\).
- In a reported normalization, bridge mass coefficient \(m^2=2\), stabilizer mass coefficient zero, and a relation \(M_P-2K_{\rm bridge}=0\).

These values require their original normalization and derivation to be included before downstream use.

### Condensate

Reported:
- \(\chi_0=\operatorname{diag}(1,1,-1,-1,1,-1,1,-1)\).
- \(V(\chi)=\frac{\lambda}{4}\|\chi^2-v^2I\|_F^2\).
- Orbit dimension 16 and Euclidean normal dimension 48 in one audit.
- Trace-form inertia on the normal construction: \((28,20,0)\).
- A later \(Z_2\)-restricted normal-space analysis reported dimension 26, Hessian nullity 32, and eight exact modes.
- A quartic minimum value \(1/24\) on the unit sphere, with equality set reported as \(SO(3)\times S^1\).

These are separate audit layers. Do not conflate the Euclidean Frobenius norm used in the potential with positivity of the parent Lorentzian or split-signature kinetic form.

### D5 lattice and Clifford fibre

Reported baseline:
- 512 lattice sites.
- \(h=2,\ S=4\), even-sum parity selection.
- 40 minimal roots.
- 256-dimensional \(\mathrm{Cl}(5,3)\) fibre.
- \(m_0^2=0.09,\ \kappa=1.0,\ \beta=0.5\).
- \(I_3=e_5e_6e_7\), reported \(I_3^2=+1\) and central in the chosen algebra convention.
- \(J=e_1e_2\), reported \(J^2=-1\).

Reported lattice spectrum:
\[
(0,1),(0.4,10),(0.7,40),(0.8,5),(0.9,80),(1.0,136),(1.1,200),(1.2,40).
\]
Reported \(D_{\rm lat}^2\) spectrum:
\[
(0,142),(0.01,120),(0.02,120),(0.06,80),(0.08,10),(0.09,40).
\]
Reported: 32 self-conjugate modes and 240 modes in conjugate pairs; 142-dimensional kernel of \(D_{\rm lat}^2\). The earlier identity \(D_{\rm lat}^2=-L_w\) did not pass; reported residual \(0.975\).

### Branch A

For the stated representative \(\|v\|^2=0.09\), reported:
- \(\gamma_{\max}=+0.1430908802\).
- All 256 eigenvalues had nonzero real parts.
- Real parts occurred with both signs; imaginary parts ranged approximately from \(-0.09\) to \(+0.09\).

**Conclusion:** the claimed linearly stable vacuum fails for this Branch A representative. A quartic term that vanishes to higher order at \(\Psi=0\) cannot remove a positive-real-part eigenvalue of the linearization at the origin.

### Branch B

Branch B is intended as a fair independent test of whether the same \(\mathrm{Cl}(5,3)+D_5\) baseline admits linearly stable, bounded/purely oscillatory dynamics. Its operator and adjoint conventions must be specified explicitly before a comparison is valid. No stability conclusion is recorded here.

## What is not established

- A ghost-free physical Hilbert space or positive-energy interpretation.
- Resolution of the noncompact stabilizer gauge-sector problem.
- A globally consistent action-level cure for the bridge \((8,8)\) kinetic form.
- Linear stability of Branch B.
- A continuum limit, phenomenological match, or cosmological prediction.

## Evidence policy

For every status upgrade, attach:
1. precise claim;
2. assumptions and conventions;
3. derivation or complete script;
4. raw output;
5. independent reproduction or a clearly stated reason it is not available;
6. limitations and counterexamples tested.
