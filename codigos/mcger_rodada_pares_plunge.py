#!/usr/bin/env python3
"""
MCGER - rodada "pares vs plunge" (12/12/2026)
Pergunta (da rodada sobra rotativa): durante a queda (plunge) da sobra
entre ISCO e horizonte, a conversao gama-gama -> e+e- e rapida o bastante
para "vestir o horizonte de luz" de um jeito diferente do disco padrao?

Teste de ordem de grandeza, DELIBERADAMENTE favoravel a hipotese:
- supoe 100% da luminosidade observada em fotons de 511 keV (limiar de
  pares em colisao frontal); na realidade a fracao em MeV de Sgr A*/M87*
  e << 1, e colisoes reais nao sao frontais (limiar efetivo maior).
- sigma_gg efetiva = 0,1 sigma_T (pico da secao de choque gg ~0,2 sigma_T).
Logo t_reacao calculado e um LIMITE INFERIOR (reacao mais rapida possivel
para aquela luminosidade). Se mesmo assim t_reacao >> t_plunge, o canal
nao compete nas condicoes observadas.

Nao simula transporte, espectro real, MHD nem confinamento de fotons.
"""
import csv
import math
import os

G = 6.67430e-8
C = 2.99792458e10
MSUN = 1.98847e33
SIGMA_T = 6.6524587e-25          # cm^2
MEC2 = 8.18710565e-7             # erg (511 keV)
YR = 365.25 * 86400.0

SIGMA_GG = 0.1 * SIGMA_T         # favoravel: perto do pico
E_GAMMA = MEC2                   # favoravel: exatamente no limiar frontal

# tempos de plunge (0,99 r_isco -> horizonte) da rodada sobra rotativa, em M
PLUNGE_M = {0.0: 279.87, 0.9: 66.12, 0.998: 23.34}


def analyse(name, msun, l_obs):
    M = msun * MSUN
    rg = G * M / C**2
    t_g = G * M / C**3
    r = 3.0 * rg                       # faixa interna, ordem de grandeza
    l_edd = 1.26e38 * msun
    lam = l_obs / l_edd
    # densidade de energia / numero de fotons se L escapasse livremente
    u = l_obs / (4 * math.pi * r**2 * C)
    n = u / E_GAMMA
    lam_mfp = 1.0 / (n * SIGMA_GG)
    t_react = lam_mfp / C
    tau_gg = r / lam_mfp               # prob. de conversao ao cruzar a regiao
    compactness = l_obs * SIGMA_T / (r * MEC2 * C)
    rows = []
    out = [f"\n{name}: M={msun:.3g} Msun, r=3Rg={r:.3g} cm, "
           f"L_obs={l_obs:.3g} erg/s, L/L_Edd={lam:.3g}",
           f"  se 100% de L fosse fotons de 511 keV: u={u:.3g} erg/cm3, "
           f"n={n:.3g} /cm3, livre caminho medio gg={lam_mfp:.3g} cm, "
           f"t_reacao={t_react:.3g} s ({t_react/YR:.3g} anos), "
           f"tau_gg(regiao)={tau_gg:.3g}, compactness l={compactness:.3g}"]
    for a, tau_m in PLUNGE_M.items():
        t_pl = tau_m * t_g
        ratio = t_react / t_pl
        frac = 1 - math.exp(-t_pl / t_react)
        out.append(f"  a*={a:.3f}: t_plunge={t_pl:.3g} s; "
                   f"t_reacao/t_plunge={ratio:.3g}; fracao convertida "
                   f"durante a queda (se fotons ficassem) ~{frac:.3g}")
        rows.append(dict(alvo=name, msun=msun, L_obs=l_obs, lam_edd=lam,
                         a=a, t_plunge_s=t_pl, t_reacao_s=t_react,
                         razao=ratio, fracao_convertida=frac, tau_gg=tau_gg,
                         compactness=compactness))
    # o que seria necessario para t_reacao = t_plunge (a*=0,9)
    t_pl = PLUNGE_M[0.9] * t_g
    n_req = 1.0 / (SIGMA_GG * C * t_pl)
    u_req = n_req * E_GAMMA
    l_req = u_req * 4 * math.pi * r**2 * C   # se escapasse livremente
    e_res = u_req * (4 / 3) * math.pi * r**3
    out.append(f"  p/ t_reacao=t_plunge (a*=0,9): n_req={n_req:.3g} /cm3, "
               f"u_req={u_req:.3g} erg/cm3; se escapasse livre, "
               f"L_MeV necessaria={l_req:.3g} erg/s "
               f"({l_req/l_obs:.3g}x L_obs, {l_req/l_edd:.3g} L_Edd); "
               f"energia do reservatorio={e_res:.3g} erg "
               f"({e_res/(M*C**2):.3g} Mc^2)")
    rows.append(dict(alvo=name, msun=msun, L_obs=l_obs, lam_edd=lam,
                     a=0.9, n_req=n_req, u_req=u_req, L_req=l_req,
                     L_req_sobre_Lobs=l_req / l_obs,
                     L_req_sobre_Ledd=l_req / l_edd,
                     E_reservatorio_erg=e_res,
                     E_res_sobre_Mc2=e_res / (M * C**2)))
    return out, rows


def main():
    out = ["MCGER rodada pares vs plunge - conversao gg durante a queda",
           "=" * 62,
           "Suposicoes favoraveis a hipotese: 100% de L_obs em fotons de",
           "511 keV, sigma_gg=0,1 sigma_T, colisoes frontais. t_reacao e",
           "limite inferior; espectro real (fracao MeV << 1) e geometria",
           "real (colisoes nao frontais) so aumentam t_reacao."]
    rows = []
    for name, msun, l_obs in [("Sgr A*", 4.3e6, 1e36),
                              ("M87*", 6.5e9, 1e42),
                              ("BH estelar 10 Msun em Eddington", 10.0, 1.26e39),
                              ("BH estelar 10 Msun a 1e-3 Edd", 10.0, 1.26e36)]:
        o, r = analyse(name, msun, l_obs)
        out += o
        rows += r
    out.append("\nEscala: a razao t_reacao/t_plunge, a fracao de Eddington "
               "fixa, nao depende da massa (L~M, R~M, t_plunge~M, "
               "n~L/R^2~1/M). Ela depende so de lambda_MeV = L_MeV/L_Edd: "
               "t_reacao=t_plunge exige lambda_MeV ~ 8e-4 nas suposicoes "
               "favoraveis acima. Sgr A* tem lambda_total ~2e-9 e M87* "
               "~1e-6, com lambda_MeV muito menor que o total.")
    text = "\n".join(out)
    print(text)
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "resultados")
    os.makedirs(base, exist_ok=True)
    with open(os.path.join(base, "mcger_rodada_pares_plunge.txt"), "w") as fh:
        fh.write(text + "\n")
    keys = sorted({k for r in rows for k in r})
    with open(os.path.join(base, "mcger_rodada_pares_plunge.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
