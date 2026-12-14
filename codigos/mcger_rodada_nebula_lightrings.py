"""NEBULA compensating round: light rings of the kinetic photon shells.

For each finite shell in resultados/mcger_rodada_cinetica.csv we rebuild the
static profile (same ansatz/equations as mcger_rodada_cinetica.py) and locate
the extrema of h(x) = mu(x) - ln(x), where ds^2 = -e^{2mu} dt^2 + ... and
x = r/R0. Null circular geodesics (light rings) satisfy h'(x)=0, i.e.
mu'(x) = 1/x. A minimum of h is a stable light ring; the exterior
Schwarzschild maximum at r = 3M is the usual unstable light ring.

This tests geodesic trapping structure only. It is NOT a radial-stability
analysis of the Einstein-Vlasov equilibrium, and it does not evolve
perturbations. Its relevance: Cunha, Berti & Herdeiro (PRL 119, 251102,
2017) prove smooth ultracompact horizonless objects obeying the null energy
condition must have a stable light ring, and stable light rings have been
argued to seed long-lived trapped modes / nonlinear instability
(Cardoso et al., PRD 90, 044069, 2014). We quantify where the stable ring
sits inside the shell and how deep the potential well is.
"""
import csv
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import beta

ROOT = Path(__file__).resolve().parent.parent


def profile(alpha, k, l, tol=1e-9, nq=64):
    z, w = leggauss(nq)
    z = (z + 1) / 2
    w = w / 2

    def moments(x, y):
        pmax = np.exp(y)
        pmin = 1 / x
        d = pmax - pmin
        if d <= 0:
            return 0.0, 0.0
        p = pmin + d * z
        a2 = np.maximum(0, 1 - (pmin / p) ** 2)
        v = p**3 * (np.maximum(0, 1 - p / pmax)) ** k * (x * p) ** (2 * l) * a2 ** (l + 0.5)
        v *= w * d * beta(0.5, l + 1) / 2
        return np.sum(v), np.sum(v * a2) / (2 * l + 3)

    def rhs(x, q):
        m, y = q
        rho, pr = moments(x, y)
        return [alpha * x * x * rho,
                -(m + alpha * x**3 * pr) / (x * x * max(1 - 2 * m / x, 1e-12))]

    def edge(x, q):
        return q[1] + np.log(x)
    edge.terminal = True
    edge.direction = -1

    s = solve_ivp(rhs, (1 + 1e-9, 100), [0.0, 0.0], rtol=tol, atol=tol * 1e-3,
                  events=[edge], dense_output=True, max_step=0.02)
    if not len(s.t_events[0]):
        return None
    R = s.t[-1]
    M, yR = s.y[:, -1]
    C = 2 * M / R
    const = 0.5 * np.log(1 - C) + yR  # mu = -y + const, matched to Schwarzschild at R

    def h_and_hp(x):
        m, y = s.sol(x)
        _, pr = moments(x, y)
        mu = -y + const
        mu_p = (m + alpha * x**3 * pr) / (x * x * max(1 - 2 * m / x, 1e-12))
        return mu - np.log(x), mu_p - 1 / x

    # scan h' for the interior sign change (- to +) = stable light ring
    xs = np.linspace(1 + 1e-7, R, 4000)
    hp = np.array([h_and_hp(x)[1] for x in xs])
    roots = []
    for i in range(len(xs) - 1):
        if hp[i] == 0 or hp[i] * hp[i + 1] < 0:
            r = brentq(lambda t: h_and_hp(t)[1], xs[i], xs[i + 1], xtol=1e-12)
            roots.append(r)
    if not roots:
        return dict(alpha=alpha, k=k, l=l, R=R, M=M, C=C, n_lr_interior=0)
    x_s = roots[0]
    h_min, _ = h_and_hp(x_s)
    h_unstable = 0.5 * np.log(1 - 2 / 3) - np.log(3 * M)  # exterior max at 3M
    return dict(
        alpha=alpha, k=k, l=l, R=R, M=M, C=C,
        thickness_fraction=(R - 1) / R,
        n_lr_interior=len(roots),
        x_stable=x_s,
        frac_in_shell=(x_s - 1) / (R - 1),
        x_stable_over_M=x_s / M,
        h_min=h_min, h_unstable=h_unstable,
        well_depth=h_unstable - h_min,
        b_stable_over_b_crit=np.exp(h_unstable - h_min),
        omega_stable_M=np.exp(h_min) * M,
        period_stable_over_M=2 * np.pi / (np.exp(h_min) * M),
    )


if __name__ == "__main__":
    rows_in = list(csv.DictReader(open(ROOT / "resultados" / "mcger_rodada_cinetica.csv")))
    shells = [r for r in rows_in if r["status"] == "shell"]
    out = []
    for r in shells:
        res = profile(float(r["alpha"]), int(r["k"]), int(r["l"]))
        if res:
            out.append(res)
    with open(ROOT / "resultados" / "mcger_rodada_nebula_lightrings.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0]))
        wr.writeheader()
        wr.writerows(out)

    with_lr = [r for r in out if r["n_lr_interior"] >= 1]
    ultra = [r for r in with_lr if r["C"] >= 0.85]
    print(f"finite shells analysed: {len(out)}")
    print(f"with interior (stable) light ring: {len(with_lr)}")
    print(f"ultracompact C>=0.85: {len(ultra)}, all with stable LR: "
          f"{all(r['n_lr_interior'] >= 1 for r in ultra)}")
    for name, subset in [("all shells", with_lr), ("C>=0.85", ultra)]:
        if not subset:
            continue
        frac = [r["frac_in_shell"] for r in subset]
        well = [r["well_depth"] for r in subset]
        print(f"{name}: stable-LR position in shell "
              f"{min(frac):.3f}-{max(frac):.3f} of thickness; "
              f"well depth dh {min(well):.4f}-{max(well):.4f}; "
              f"b_stable/b_crit {np.exp(min(well)):.3f}-{np.exp(max(well)):.3f}")
    rep = min(ultra, key=lambda r: abs(r["C"] - 0.85))
    print("representative C~0.85:", {k: (round(v, 6) if isinstance(v, float) else v)
                                     for k, v in rep.items()})
    best = max(with_lr, key=lambda r: r["C"])
    print("max C:", {k: (round(v, 6) if isinstance(v, float) else v)
                     for k, v in best.items()})
    print("Geodesic trapping only: no radial Vlasov stability, no time evolution, "
          "no collisions, no rotation.")
