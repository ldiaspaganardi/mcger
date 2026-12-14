#!/usr/bin/env python3
"""
MCGER - rodada "sobra rotativa" (formulacao do autor, 12/12/2026)
Horizonte existe + sobra de energia rotacionando fora do buraco que veste
o horizonte e o transforma em luz (interface ativa).

Teste reduzido, geodesico/orcamentario. Unidades G=c=1 salvo conversoes.
Nao simula MHD, transporte de radiacao nem formacao espontanea.
"""
import csv
import math
import os

import numpy as np
from scipy.integrate import quad

# constantes cgs
G = 6.67430e-8
C = 2.99792458e10
MSUN = 1.98847e33
YR = 365.25 * 86400.0


def r_isco(a):
    """ISCO prograde de Kerr (Bardeen et al.). a em [0,1)."""
    z1 = 1 + (1 - a**2) ** (1 / 3) * ((1 + a) ** (1 / 3) + (1 - a) ** (1 / 3))
    z2 = math.sqrt(3 * a**2 + z1**2)
    return 3 + z2 - math.sqrt((3 - z1) * (3 + z1 + 2 * z2))


def r_photon(a):
    """Esfera de fotons prograde de Kerr."""
    return 2 * (1 + math.cos((2 / 3) * math.acos(-a)))


def r_horizon(a):
    return 1 + math.sqrt(1 - a**2)


def circ_EL(a, r):
    """Energia e momento angular especificos de orbita circular equatorial
    prograde (por unidade de massa de repouso), unidades M=1."""
    sq = math.sqrt(r)
    den = r**0.75 * math.sqrt(r**1.5 - 3 * sq + 2 * a)
    E = (r**1.5 - 2 * sq + a) / (r**0.75 * math.sqrt(r**1.5 - 3 * sq + 2 * a))
    L = (r**2 - 2 * a * sq + a**2) / den
    return E, L


def omega(a, r):
    return 1.0 / (r**1.5 + a)


def plunge_proper_time(a):
    """Tempo proprio de queda da ISCO ate o horizonte, partindo da orbita
    circular da ISCO (E,L da ISCO), integrando dr/dtau da geodesica
    equatorial. Retorna em unidades de M."""
    ri = r_isco(a)
    rh = r_horizon(a)
    E, L = circ_EL(a, ri)

    def drdtau_sq(r):
        # potencial radial equatorial Kerr / r^4 simplificado via R(r)/r^4
        # R = [E(r^2+a^2)-aL]^2 - Delta [r^2 + (L-aE)^2]
        Delta = r**2 - 2 * r + a**2
        R = (E * (r**2 + a**2) - a * L) ** 2 - Delta * (r**2 + (L - a * E) ** 2)
        return R / r**4

    # Partir exatamente da ISCO leva tempo proprio infinito (raiz tripla do
    # potencial: equilibrio instavel assintotico). Tempo caracteristico de
    # queda = de 0,99*r_isco (perturbacao de 1%) ate o horizonte.
    r_start = 0.99 * ri
    val, _ = quad(lambda r: 1.0 / math.sqrt(max(drdtau_sq(r), 1e-300)),
                  rh + 1e-9, r_start, limit=400)
    return val


def main():
    out = []
    rows = []
    out.append("MCGER rodada sobra rotativa - horizonte + camada externa")
    out.append("=" * 62)

    # ---------- 1) Orcamento de momento angular / eficiencia ----------
    out.append("\n[1] ISCO prograde: energia e momento angular engolidos")
    out.append(f"{'a*':>6} {'r_h/M':>7} {'r_ph/M':>7} {'r_isco/M':>9} "
               f"{'E_isco':>8} {'eta=1-E':>8} {'L_isco/M':>9} {'T_orb_isco/M':>13}")
    isco = {}
    for a in (0.0, 0.9, 0.998):
        ri, rp, rh = r_isco(a), r_photon(a), r_horizon(a)
        E, L = circ_EL(a, ri)
        T = 2 * math.pi / omega(a, ri)
        isco[a] = dict(ri=ri, rp=rp, rh=rh, E=E, L=L, eta=1 - E, T=T)
        out.append(f"{a:6.3f} {rh:7.3f} {rp:7.3f} {ri:9.4f} {E:8.4f} "
                   f"{1-E:8.4f} {L:9.4f} {T:13.2f}")
        rows.append(dict(secao="isco", a=a, r_h=rh, r_ph=rp, r_isco=ri,
                         E_isco=E, eta=1 - E, L_isco=L, T_orb_M=T))

    out.append("\nFracao do momento angular especifico que precisa ser "
               "transportada para fora (fica na sobra/disco) para a materia "
               "espiralar de r0 ate a ISCO: 1 - L_isco/L(r0)")
    for a in (0.0, 0.9, 0.998):
        for r0 in (10.0, 100.0, 1000.0):
            _, L0 = circ_EL(a, r0)
            frac = 1 - isco[a]["L"] / L0
            out.append(f"  a*={a:.3f} r0={r0:7.0f}M  L(r0)={L0:8.3f}M  "
                       f"fica fora={frac*100:6.2f}%  engolido={100-frac*100:6.2f}%")
            rows.append(dict(secao="fracao_J_fora", a=a, r0=r0, L_r0=L0,
                             frac_fora=frac))

    out.append("\nLimiar de queda direta: materia com momento angular "
               "especifico j > L_isco nao cai direto; fica fora (disco/sobra) "
               "ate transporte remover J. j_crit = L_isco acima.")
    out.append("Eficiencia radiativa maxima do disco fino = eta acima "
               "(5,7% Schwarzschild; ~15,6% a*=0,9; ~32% a*=0,998). "
               "Spin de equilibrio por captura de fotons ~0,998 (Thorne).")

    # ---------- 2) Camada entre esfera de fotons e ISCO ----------
    out.append("\n[2] Camada rotativa entre esfera de fotons e ISCO")
    out.append("ATENCAO geometrica: dentro da ISCO nao ha orbitas circulares "
               "estaveis; entre r_ph e r_isco a materia geodesica esta em "
               "queda (plunge), nao em camada kepleriana persistente.")
    for a in (0.0, 0.9, 0.998):
        d = isco[a]
        out.append(f"  a*={a:.3f}: largura da faixa r_isco-r_ph = "
                   f"{d['ri']-d['rp']:.3f}M  (r_ph={d['rp']:.3f}M, "
                   f"r_isco={d['ri']:.3f}M, r_h={d['rh']:.3f}M)")

    targets = [("Sgr A*", 4.3e6, 1e36), ("M87*", 6.5e9, 1e42)]
    for name, msun, Lobs in targets:
        M = msun * MSUN
        tg = G * M / C**3                     # unidade de tempo M, s
        Etot = M * C**2                       # erg
        Ledd = 1.26e38 * msun
        out.append(f"\n{name}: M={msun:.3g} Msun, M_tempo={tg:.4g} s, "
                   f"Mc^2={Etot:.4g} erg, L_Edd={Ledd:.4g} erg/s, "
                   f"L_obs assumida={Lobs:.3g} erg/s "
                   f"(L/L_Edd={Lobs/Ledd:.3g})")
        # taxa de acrecao necessaria se eta do disco
        for a in (0.0, 0.9, 0.998):
            eta = isco[a]["eta"]
            mdot = Lobs / (eta * C**2)        # g/s
            out.append(f"  a*={a:.3f} eta={eta:.3f}: Mdot p/ sustentar L_obs "
                       f"= {mdot:.4g} g/s = {mdot*YR/MSUN:.4g} Msun/ano")
            rows.append(dict(secao="mdot", alvo=name, a=a, eta=eta,
                             mdot_g_s=mdot, mdot_msun_yr=mdot * YR / MSUN))
        # reservatorio da camada
        for f in (1e-9, 1e-6, 1e-4, 1e-2):
            Elayer = f * Etot
            t_years = Elayer / Lobs / YR      # se 100% virasse luz
            out.append(f"  camada f={f:.0e} M: E={Elayer:.4g} erg; "
                       f"a L_obs duraria {t_years:.4g} anos se 100% "
                       f"convertida em luz (1% -> {t_years/100:.4g} anos)")
            rows.append(dict(secao="camada", alvo=name, f=f, E_erg=Elayer,
                             t_anos_100pct=t_years))
        # fracao necessaria convertida por tempo dinamico na ISCO
        for a in (0.0, 0.9):
            tdyn = isco[a]["T"] * tg          # periodo orbital ISCO, s
            # L = eps * f * Mc^2 / tdyn  -> eps*f necessario
            epsf = Lobs * tdyn / Etot
            out.append(f"  a*={a:.3f}: p/ gerar L_obs convertendo fracao "
                       f"eps da camada por periodo orbital da ISCO "
                       f"({tdyn:.4g} s): eps*f = {epsf:.4g}")
            rows.append(dict(secao="eps_f", alvo=name, a=a, eps_f=epsf))

    # ---------- 3) Tempo de vida sem reposicao ----------
    out.append("\n[3] Tempo de vida da sobra sem reposicao")
    tg_sgr = G * 4.3e6 * MSUN / C**3
    for a in (0.0, 0.9, 0.998):
        tau = plunge_proper_time(a)
        out.append(f"  a*={a:.3f}: queda 0,99*r_isco->horizonte tempo proprio "
                   f"~{tau:.2f}M = {tau*tg_sgr:.4g} s p/ Sgr A* "
                   f"(tempo coordenado diverge no horizonte)")
        rows.append(dict(secao="plunge", a=a, tau_M=tau, tau_s_sgr=tau * tg_sgr))
    out.append("Tempo viscoso na ISCO (reservatorio do disco, nao da faixa "
               "de plunge): t_visc ~ alpha^-1 (H/R)^-2 Omega^-1")
    for a in (0.0, 0.9):
        om_inv_M = 1.0 / omega(a, isco[a]["ri"])
        for alpha, hr in ((0.1, 0.3), (0.1, 0.1), (0.01, 0.1)):
            tM = om_inv_M / (alpha * hr**2)
            out.append(f"  a*={a:.3f} alpha={alpha} H/R={hr}: "
                       f"t_visc={tM:.4g}M = {tM*tg_sgr/3600:.4g} h p/ Sgr A*")
            rows.append(dict(secao="t_visc", a=a, alpha=alpha, H_R=hr,
                             t_M=tM, t_h_sgr=tM * tg_sgr / 3600))
    out.append("Drenagem radiativa do reservatorio: ver [2] - mesmo f=1e-9 M "
               "sustentaria L_obs do Sgr A* por ~1e8 anos a 100% de "
               "conversao. Logo o gargalo NAO e energia guardada; e "
               "acoplamento/conversao e reposicao contra a queda.")

    text = "\n".join(out)
    print(text)

    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "resultados")
    os.makedirs(base, exist_ok=True)
    with open(os.path.join(base, "mcger_rodada_sobra_rotativa.txt"), "w") as fh:
        fh.write(text + "\n")
    keys = sorted({k for r in rows for k in r})
    with open(os.path.join(base, "mcger_rodada_sobra_rotativa.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
