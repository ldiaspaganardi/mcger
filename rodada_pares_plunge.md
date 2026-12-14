# MCGER — rodada "pares vs plunge" (12/12/2026)

**Pergunta** (deixada pela rodada sobra rotativa): durante a queda da
sobra entre a ISCO e o horizonte (~10¹–10² M), a conversão
γ γ → e⁺e⁻ é rápida o bastante para "vestir o horizonte de luz" de um
jeito diferente do disco padrão?

**Natureza do teste:** ordem de grandeza com suposições deliberadamente
favoráveis à hipótese — 100% da luminosidade observada em fótons de
511 keV (limiar de pares em colisão frontal), σ_γγ = 0,1 σ_T (perto do
pico), colisões frontais, região em r = 3 R_g. Na realidade a fração da
luminosidade em MeV de Sgr A* e M87* é ≪ 1 e as colisões não são
frontais (limiar efetivo maior), então o tempo de reação calculado é um
**limite inferior**: a reação real é mais lenta. Código:
`codigos/mcger_rodada_pares_plunge.py`; saídas em
`resultados/mcger_rodada_pares_plunge.{txt,csv}`.

## Resultado principal

| Alvo | L/L_Edd | t_reação γγ (limite inferior) | t_plunge (a*=0,9) | t_reação/t_plunge |
|---|---|---|---|---|
| Sgr A* (L=10³⁶ erg/s) | 1,8×10⁻⁹ | 5,6×10⁸ s (~18 anos) | 1,4×10³ s | **4,0×10⁵** |
| M87* (L=10⁴² erg/s) | 1,2×10⁻⁶ | 1,3×10⁹ s (~41 anos) | 2,1×10⁶ s | **6,1×10²** |
| BH de 10 M☉ a 10⁻³ Eddington | 10⁻³ | 2,4×10⁻³ s | 3,3×10⁻³ s | 0,74 |
| BH de 10 M☉ em Eddington | 1 | 2,4×10⁻⁶ s | 3,3×10⁻³ s | 7,4×10⁻⁴ |

- No Sgr A*, mesmo no cenário mais favorável possível, só ~2,5×10⁻⁶ dos
  fótons de MeV converteriam em pares durante a queda; a profundidade
  óptica γγ da região é ~10⁻⁷ e a compacidade l ≈ 1,4×10⁻⁵ (produção de
  pares importa para l ≳ 1). Com o espectro real, o número cai muitas
  ordens de grandeza abaixo disso.
- No M87* a distância é menor (fator ~600 no cenário favorável), mas
  continua longe — e também só no cenário favorável.
- **Escala limpa:** a razão t_reação/t_plunge, a fração de Eddington
  fixa, **não depende da massa** (L ∝ M, R ∝ M, t_plunge ∝ M,
  n_γ ∝ L/R² ∝ 1/M). Ela depende só de λ_MeV = L_MeV/L_Edd:
  t_reação = t_plunge exige **λ_MeV ≈ 7×10⁻⁴** nas suposições
  favoráveis. Sgr A* tem λ_total ~2×10⁻⁹ e M87* ~10⁻⁶, com λ_MeV muito
  menor que o total. Em fontes compactas perto de Eddington (λ_MeV ≳
  10⁻³), o canal γγ compete de verdade — é o regime conhecido de
  plasmas de pares em coronas de BHs estelares/AGN brilhantes, não o do
  Sgr A* atual.

## A brecha que resta: reservatório confinado

Para a reação competir no Sgr A* seria preciso n_γ ≈ 3,6×10¹¹ cm⁻³ de
fótons ≥511 keV na faixa interna (u ≈ 2,9×10⁵ erg/cm³). Se esse campo
escapasse livremente, brilharia a ~4×10⁴¹ erg/s em MeV — 4×10⁵ vezes a
luminosidade total observada. Ou seja: **não pode estar escapando**.
Mas a energia total do reservatório é minúscula (~8,5×10⁴² erg,
~10⁻¹⁸ Mc²): energia não é o obstáculo, **confinamento** é. A variante
sobrevive neste teste apenas se a sobra mantiver um reservatório de
fótons de MeV aprisionado (orbitando sem escapar nem cair) por tempos
comparáveis ao plunge — dezenas a centenas de M, várias órbitas do anel
de luz, cuja órbita é instável — e se houver fonte que produza esses
fótons de MeV (elétrons aquecidos a ~MeV) sem que a energia escape como
luminosidade observável. Nada disso foi demonstrado; é a mesma pergunta
de confinamento das rodadas anteriores, agora com número.

Observação de direção: γγ converte luz em matéria (pares); "transformar
o horizonte em luz" exigiria o passo seguinte — pares aniquilando/
irradiando antes de cair. Este teste cobre só o primeiro passo, e ele já
não compete nas condições observadas.

## Veredito

- **Contrário no modelo (condições observadas):** nas luminosidades do
  Sgr A* e do M87*, a conversão γγ durante o plunge é lenta demais por
  fatores de ~10⁵–10⁶ e ~10²–10³ respectivamente, mesmo com todas as
  suposições a favor. A interface não acende por esse canal nesses
  objetos, no estado atual deles.
- **Compatível em outro regime:** para λ_MeV ≳ 7×10⁻⁴ (fontes perto de
  Eddington), o mesmo cálculo diz que pares competem com a queda. Se a
  variante MCGER tem um lugar onde o mecanismo funciona, é em acreção
  intensa — não nos dois buracos negros fotografados.
- **Inconclusivo / não testado:** reservatório de fótons de MeV
  confinado sem escapar (confinamento por ~10¹–10² M), produção dos
  fótons de MeV pela sobra, aniquilação/radiação dos pares antes da
  queda, e canais alternativos (γ + matéria, γ + campo magnético —
  este último desprezível com B ≪ 4,4×10¹³ G).
