# MCGER — rodada NEBULA: anéis de luz das camadas cinéticas (12/12/2026)

## Pergunta
A rodada cinética fechou equilíbrio ultracompacto sem B, mas deixou a
estabilidade como gargalo nº 1. Antes de uma análise radial completa de
Einstein–Vlasov, um teste compensatório mais simples e decisivo para a
estrutura: onde estão os anéis de luz (órbitas circulares de fótons) dessas
camadas, e quão fundo é o poço de potencial que aprisiona radiação?

## Método
Para cada uma das 90 camadas finitas do CSV cinético, reconstruímos o perfil
estático com o mesmo ansatz/equações de `mcger_rodada_cinetica.py` e
localizamos os extremos de h(x) = mu(x) − ln(x), x = r/R0. Anel de luz:
h'(x) = 0. Mínimo de h = anel de luz estável; o máximo exterior em r = 3M é
o anel instável usual tipo Schwarzschild. Script:
`codigos/mcger_rodada_nebula_lightrings.py`; saídas em
`resultados/mcger_rodada_nebula_lightrings.{txt,csv}`.

## Resultados executados
- **90/90 camadas finitas têm um anel de luz estável interior**, incluindo
  todas as 70 ultracompactas (C >= 0,85). Não é acidente numérico: é o par
  de anéis que Cunha, Berti & Herdeiro (Phys. Rev. Lett. 119, 251102, 2017)
  provam ser obrigatório para objetos ultracompactos suaves, sem horizonte,
  obedecendo à condição de energia nula — que a matéria de fótons obedece.
- Nas ultracompactas, o anel estável fica a **62–69% da espessura** da
  camada (medido da borda interna), em r ≈ 2,21–2,25 M.
- O poço de potencial é fundo e quase universal: profundidade
  Δh = 0,251–0,262 nas ultracompactas, ou seja, o parâmetro de impacto do
  anel estável é **1,29–1,30×** o parâmetro crítico de captura. Não é um
  aprisionamento marginal que um pequeno efeito apague.
- Período orbital no anel estável ≈ **42 M** (em unidades G=c=1), contra
  ≈32,6 M do anel de luz de Schwarzschild: perturbações presas ali orbitam
  dezenas de vezes por tempo de travessia gravitacional típico.

## Veredito honesto (faca de dois gumes)
O mesmo aprisionamento que sustenta a camada é o suspeito clássico de
instabilidade: Cardoso e colaboradores (Phys. Rev. D 90, 044069, 2014)
argumentam que modos presos no anel estável são extremamente longevos e
podem crescer no regime não linear, e Cunha–Berti–Herdeiro concluem que,
se essa instabilidade agir em escala astrofísica curta, objetos assim não
servem como alternativa observacional a buracos negros. Ou seja: a rodada
cinética não apenas "não testou estabilidade" — ela construiu exatamente a
estrutura que a literatura aponta como foco de instabilidade.

Isso não condena o MCGER por si só, por duas razões que viram o próximo
teste: (1) a escala de tempo do crescimento não linear não está calculada
para esta matéria; (2) o MCGER tem um canal de dissipação que os modelos
de anel estável usuais não têm — colisões γγ e emissão de pares. Dissipação
pode amortecer o acúmulo no anel, mas também pode isotropizar a distribuição
orbital que sustenta a camada. O teste decisivo passa a ser uma comparação
de taxas: crescimento/acúmulo no anel estável vs. taxa γγ na densidade da
camada, para massa tipo Sgr A*.

Limites: isto é estrutura geodésica do fundo estático. Não é análise de
estabilidade radial de Einstein–Vlasov, não evolui perturbações, não inclui
colisões, rotação coletiva nem acreção.
