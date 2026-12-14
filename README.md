# MCGER — Gravitational Confinement Model of Rotational Energy

**Author:** Lucas Dias Paganardi ([ORCID 0009-0006-1314-809X](https://orcid.org/0009-0006-1314-809X))
**Archived record (Zenodo):** https://zenodo.org/records/25111397 — DOI [10.5281/zenodo.25111397](https://doi.org/10.5281/zenodo.25111397)
**Status:** exploratory research program, preliminary, **not peer-reviewed**.

> MCGER = *Modelo de Confinamento Gravitacional de Energia Rotacional*
> (Portuguese). The original documents and round reports in this repository
> are in Portuguese; this README summarizes them in English.

## The question

Can an ultracompact, self-gravitating concentration of radiation and
particles, in collective rotation, reproduce properties attributed to black
holes **without a permanent event horizon** — or, in the author's later
formulation, with a horizon "dressed" by a rotating leftover layer outside
it that converts infalling energy into light?

The central question of the program is not whether equilibrium
configurations can be constructed, but whether collapsing matter with
angular momentum **spontaneously forms** such a rotating, self-regulated
configuration (hypotheses H1–H7 in `00_DIRETRIZ_CENTRAL.md`).

This repository contains reproducible numerical simulations and
computational tests (`codigos/`), their outputs (`resultados/`), and the
round-by-round reports. Negative results are reported as prominently as
positive ones.

## Main results so far

**What the reduced models support**

- Self-gravity of radiation and strong light bending: maximum compactness
  C = 2M/R = 0.541 in the TOV model; deflection up to ~175° for rays through
  the transparent core. The shadow is ~5% larger than a black hole's at
  C = 0.541, and indistinguishable from one if C ≳ 0.85 (surface inside the
  photon sphere).
- The γγ pair-production threshold (511 keV mean photon energy) appears
  naturally at the ~10⁶ M☉ mass scale if the energy is thermalized at the
  mean density (Sgr A*: mean photon ~485 keV at C = 0.541). At stellar mass
  the medium would be an opaque pair plasma; for M87* photons are far below
  threshold.
- Kinetic (Einstein–Vlasov) photon shells **without any confinement term**:
  90 finite shells found, 70 of them with C ≥ 0.85, maximum C = 0.88886
  (shell thickness 0.014% of the radius at the extreme; C ≥ 0.85 already
  occurs with thickness up to 16% of the radius). Anisotropy comes from an
  explicit orbital distribution, respecting p_t/ρ ≤ 0.5 and trace = ρ.
- All 90 finite kinetic shells have a **stable interior light ring**,
  including all 70 ultracompact ones (ring at 62–69% of shell thickness,
  r ≈ 2.21–2.25 M), as required by the Cunha–Berti–Herdeiro theorem for
  smooth horizonless ultracompact objects.

**What counts against it, or remains open**

- **Radial stability is unproven and is the decisive test.** A causal
  spherical thin shell is radially stable only up to C = 0.8437; above that,
  stabilization would require superluminal stiffness (η_crit = 1.06 at
  C = 0.851, 1.50 at C = 8/9; 0 of 200,200 grid points with C ≥ 0.85 were
  stable). The photon layer's instability e-folding time is ~0.71 R/c
  (78 µs at 10 M☉, ~34 s for Sgr A*).
- **Thermal self-regulation has the wrong sign** in the ultracompact
  regime: compression *lowers* the escaping luminosity (gravitational
  redshift + escape cone), a positive feedback. In the coupled magnetic
  scan with no imposed input feedback, no stable cases were found in
  moderate ranges.
- **A photon+pair volume gas without confinement does not close:**
  spherical TOV integration shows pressure never reaching zero at finite
  radius; C(r) peaks at only ~0.47–0.49. Confinement, a surface layer,
  anisotropy, or rotation is indispensable, not optional.
- **Prescribed anisotropy** buys compactness only at extreme values
  (C ≥ 0.85 requires A ≥ 1.2), pushing against kinetic limits
  (max |p|/ρ ~ 0.49–0.51) and the Andréasson trace condition.
- **Surface luminosity:** a surface at core temperature is excluded by
  ~22 orders of magnitude. Matching Sgr A* requires a surface below
  ~1,200–4,900 K, a thermal gradient of ~10⁵, and suppression of accretion
  re-radiation by a factor of at least 20–1000.
- **Magnetic stabilization** would need equipartition fields of
  ~10¹² G (Sgr A*) to ~10¹⁷ G (10 M☉); an external field cannot stabilize
  the configuration.
- **Rotating leftover layer:** the angular-momentum budget guarantees most
  of the infalling matter's angular momentum stays outside (66–96% from
  100–1000 M), and a tiny conversion fraction would light up Sgr A*/M87*.
  But a persistent Keplerian layer between the photon sphere and the ISCO
  does not exist — that is the plunge region, emptied in ~10¹–10² M without
  replenishment. Without demonstrated non-geodesic support, the leftover is
  just the outer disk plus inflow, indistinguishable from the standard
  model.
- **γ γ pair conversion vs. plunge time:** at the observed luminosities of
  Sgr A* and M87*, γγ conversion during plunge is too slow by factors of
  ~10⁵–10⁶ and ~10²–10³ respectively, even under the most favorable
  assumptions. Pairs compete only near Eddington (MeV Eddington fraction
  λ_MeV ≳ 7×10⁻⁴). A confined MeV photon reservoir remains a loophole;
  the obstacle is confinement, not energy.

**Open problems, in order:** spontaneous formation from collapse with
angular momentum; collective (radial and non-radial) stability, including
whether γγ/pair dissipation damps stable-light-ring accumulation or
isotropizes and destroys the shell; net rotation in the kinetic models
(currently assumed away); γγ collisions; emergent self-regulation; and
full observational compatibility.

**Refutation criterion:** the horizonless version loses support if no
physically admissible solution remains stable, if a persistent horizon
forms, if it requires unjustified violation of conservation laws, or if it
produces emissions incompatible with observations.

## Repository layout

- `documentos/` — original project PDF (v1.0) and original readme.
- `codigos/` — all Python scripts (TOV equilibria, thin shells, anisotropy,
  kinetic Einstein–Vlasov shells, light rings, orbital confinement,
  rotating leftover, pairs vs. plunge, collapse triage, and complementary
  tests).
- `resultados/` — preserved outputs and re-runs (files ending in `_nova`
  are re-executions; all scripts reproduced the recorded results).
- `exploracoes-nebula/` — order-of-magnitude explorations (pair threshold,
  surface luminosity vs. observational limits).
- `rodada_*.md` — report of each test round.
- `rodadas.md` — log of all rounds.
- `00_DIRETRIZ_CENTRAL.md` — current research directive (H1–H7).
- `APRESENTACAO.md`, `CITACAO.md`, `README-projeto-pt.md` — presentation,
  citation info, and the full Portuguese project README.

## Reproducing

```bash
python -m pip install numpy scipy
python codigos/modelo_gravitacional.py
python codigos/testes_gravidade_rotacao.py
python codigos/mcger_teste_integrado.py
python codigos/mcger_teste_emissao_fisica.py
python codigos/mcger_teste_magnetico.py
python codigos/teste_nebula_mcger.py
```

The remaining scripts in `codigos/` follow the same pattern and write or
print the outputs preserved in `resultados/`.

## How to cite

> Dias Paganardi, Lucas (2026). *MCGER — Modelo de Confinamento
> Gravitacional de Energia Rotacional*. Zenodo.
> https://doi.org/10.5281/zenodo.25111397

```bibtex
@dataset{dias_paganardi_2026_mcger,
  author    = {Dias Paganardi, Lucas},
  title     = {MCGER — Modelo de Confinamento Gravitacional de Energia Rotacional},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25111397},
  url       = {https://doi.org/10.5281/zenodo.25111397}
}
```

## License

Creative Commons Attribution 4.0 (CC BY 4.0), as in the Zenodo record.

## A note on status

This is an independent exploratory project. Equilibrium ultracompact
shells exist in the model classes tested; formation, stability, and
observational compatibility are open. Nothing here should be read as a
claim that black holes do not exist, and the known results used as
benchmarks (Kerr rotational energy extraction, Blandford–Znajek jets,
Einstein–Vlasov shell existence, light-ring theorems) are credited to the
literature in the round reports.
