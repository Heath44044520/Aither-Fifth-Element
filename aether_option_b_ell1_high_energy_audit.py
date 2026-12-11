import numpy as np
from scipy.linalg import null_space, orth, eigh


def build_exact_tensors(lam=1.0, v=1.0):
    eta = np.diag([1.0, -1.0, 1.0, -1.0, 1.0, -1.0, 1.0, 1.0])
    chi_0 = np.diag([1.0, 1.0, -1.0, -1.0, 1.0, -1.0, 1.0, -1.0])

    generators = []
    for A in range(8):
        for B in range(A + 1, 8):
            T = np.zeros((8, 8))
            T[A, B] = eta[B, B]
            T[B, A] = -eta[A, A]
            generators.append(T)

    tangent_matrix = np.array([(T @ chi_0 - chi_0 @ T).flatten() for T in generators])
    N_flat = null_space(tangent_matrix)
    N_all = [N_flat[:, i].reshape(8, 8) for i in range(N_flat.shape[1])]

    N_projected = []
    for Na in N_all:
        proj = 0.5 * (Na + eta @ Na @ eta)
        if not np.allclose(proj, 0.0, atol=1e-9):
            N_projected.append(proj)

    proj_flat = np.array([Na.flatten() for Na in N_projected])
    U_proj = orth(proj_flat.T)
    N_basis = [U_proj[:, i].reshape(8, 8) for i in range(U_proj.shape[1])]
    n = len(N_basis)

    A_b = [chi_0 @ N + N @ chi_0 for N in N_basis]
    H = np.array([[0.5 * lam * np.trace(A_b[a].T @ A_b[b]) for b in range(n)] for a in range(n)])
    evals, evecs = eigh(H)

    N_mass = [sum(evecs[a, i] * N_basis[a] for a in range(n)) for i in range(n)]
    A_mass = [chi_0 @ N + N @ chi_0 for N in N_mass]
    NN = [[N_mass[a] @ N_mass[b] for b in range(n)] for a in range(n)]

    Gamma = np.zeros((n, n, n))
    for a in range(n):
        for b in range(n):
            for c in range(n):
                val = (
                    np.trace(A_mass[a].T @ (NN[b][c] + NN[c][b]))
                    + np.trace(A_mass[b].T @ (NN[a][c] + NN[c][a]))
                    + np.trace(A_mass[c].T @ (NN[a][b] + NN[b][a]))
                )
                Gamma[a, b, c] = 0.5 * lam * val

    Lam = np.zeros((n, n, n, n))
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    Lam[a, b, c, d] = 2.0 * lam * (
                        np.trace(NN[a][b].T @ NN[c][d])
                        + np.trace(NN[a][c].T @ NN[b][d])
                        + np.trace(NN[a][d].T @ NN[b][c])
                    )

    T_46 = np.zeros((8, 8))
    T_46[4, 6] = 1.0
    T_46[6, 4] = -1.0
    C_ab = np.array(
        [[np.trace(N_mass[a].T @ (T_46 @ N_mass[b] - N_mass[b] @ T_46)) for b in range(n)]
         for a in range(n)]
    )

    return dict(evals=evals, Gamma=Gamma, Lam=Lam, C=C_ab)


def amp_coupled_aabb(s, t, a, b, T, m2):
    """aa -> bb scalar amplitude (equal mass m2)."""
    ev, Gm, Lm = T["evals"], T["Gamma"], T["Lam"]
    t = np.atleast_1d(np.asarray(t, float))
    u = 4.0 * m2 - s - t
    M = -Lm[a, a, b, b] * np.ones_like(t)
    M -= np.sum(Gm[a, a, :] * Gm[b, b, :] / (s - ev))
    g_tu = Gm[a, b, :] ** 2
    dt = t[None, :] - ev[:, None]
    du = u[None, :] - ev[:, None]
    ok_t = np.abs(dt) > 1e-12
    ok_u = np.abs(du) > 1e-12
    M -= np.sum(np.where(ok_t, g_tu[:, None] / np.where(ok_t, dt, 1.0), 0.0), axis=0)
    M -= np.sum(np.where(ok_u, g_tu[:, None] / np.where(ok_u, du, 1.0), 0.0), axis=0)
    return M


def amp_elastic_abab(s, t, a, b, T, m2):
    """ab -> ab elastic amplitude (including U(1) T_46 exchange)."""
    ev, Gm, Lm, C = T["evals"], T["Gamma"], T["Lam"], T["C"]
    t = np.atleast_1d(np.asarray(t, float))
    u = 4.0 * m2 - s - t
    M = -Lm[a, b, a, b] * np.ones_like(t)
    gs = Gm[a, b, :] ** 2
    gt = Gm[a, a, :] * Gm[b, b, :]
    M -= np.sum(gs / (s - ev))
    M -= np.sum(gs[:, None] / (u[None, :] - ev[:, None]), axis=0)
    dt = t[None, :] - ev[:, None]
    ok_t = np.abs(dt) > 1e-12
    M -= np.sum(np.where(ok_t, gt[:, None] / np.where(ok_t, dt, 1.0), 0.0), axis=0)
    if abs(C[a, b]) > 1e-8:
        M += C[a, b] ** 2 * ((t - u) / s + (t - s) / u)
    return M


def partial_wave_1(Mfun, s, m2, ident_factor, n_ang=2560):
    x, w = np.polynomial.legendre.leggauss(n_ang)
    p2 = s / 4.0 - m2
    t = -2.0 * p2 * (1.0 - x)
    # P_1(x) = x
    return ident_factor * np.sum(w * x * Mfun(s, t)) / (32.0 * np.pi)


def run_ell1_high_energy_audit():
    T = build_exact_tensors()
    ev = T["evals"]
    gapped = np.where(np.isclose(ev, 2.0, atol=1e-6))[0]
    m2 = 2.0
    energies = [1000.0, 2000.0, 5000.0, 10000.0, 20000.0, 50000.0]

    print("=" * 78)
    print("AITHĒR OPTION B — HIGH-ENERGY ELL=1 AUDIT & ELL=0 COMPARISON")
    print("=" * 78)
    print(f"{'s':>9} | {'||T1(aa->bb)||_2':>18} | {'max|a1(ab->ab)|':>17} | {'s * max|a1| / ln(s)':>20}")
    print("-" * 78)

    s_vals = []
    max_abab_vals = []

    for s in energies:
        # 1. Coupled-channel matrix T1(aa -> bb)
        T1 = np.zeros((18, 18))
        for I, a in enumerate(gapped):
            for J, b in enumerate(gapped):
                mf = lambda ss, tt, a=a, b=b: amp_coupled_aabb(ss, tt, a, b, T, m2)
                T1[I, J] = partial_wave_1(mf, s, m2, 0.5, n_ang=2560).real
        norm_T1 = np.linalg.norm(0.5 * (T1 + T1.T), 2)

        # 2. All 324 elastic channels ab -> ab (non-zero for a != b)
        max_el = 0.0
        for a in gapped:
            for b in gapped:
                idf = 1.0 / np.sqrt(2.0) if a == b else 1.0
                mf = lambda ss, tt, a=a, b=b: amp_elastic_abab(ss, tt, a, b, T, m2)
                val = abs(partial_wave_1(mf, s, m2, idf, n_ang=2560).real)
                if val > max_el:
                    max_el = val

        s_vals.append(s)
        max_abab_vals.append(max_el)
        ratio = s * max_el / np.log(s)
        print(f"{s:9.1f} | {norm_T1:18.6e} | {max_el:17.9f} | {ratio:20.6f}")

    # Asymptotic fit for max|a1(ab->ab)|: c_ln * ln(s)/s + c_1 / s
    s_arr = np.array(s_vals)
    y_arr = np.array(max_abab_vals)
    X = np.column_stack([np.log(s_arr) / s_arr, 1.0 / s_arr])
    coef, _, _, _ = np.linalg.lstsq(X, y_arr, rcond=None)
    res = np.max(np.abs(y_arr - X @ coef))

    print("-" * 78)
    print(f"Asymptotic fit for max |Re a_1(ab->ab)| (s -> inf):")
    print(f"  a_1(s) ~ {coef[0]:.6f} * (ln(s)/s) + ({coef[1]:.6f}) * (1/s)")
    print(f"  Large-s limit a_1(inf) : 0.000000000 (vs ell=0 limit: -0.059683104)")
    print(f"  Max fit residual       : {res:.3e}")
    print("=" * 78)


if __name__ == "__main__":
    run_ell1_high_energy_audit()
