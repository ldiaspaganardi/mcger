# MCGER — Modelo de Confinamento Gravitacional de Energia Rotacional

**Autor da hipótese:** Lucas Dias Paganardi
**Data do registro:** 12 de dezembro de 2026
**Natureza:** projeto de pesquisa exploratório, preliminar, sem revisão por pares.

## A ideia

Investigar se a compressão gravitacional extrema da matéria pode produzir uma
região de energia concentrada, em rotação coletiva e transformação contínua,
cuja própria massa-energia deforme o espaço-tempo e disperse radiação em
múltiplas direções, reproduzindo propriedades atribuídas aos buracos negros
sem necessariamente formar um horizonte de eventos permanente. A motivação
original é distinguir ausência de luz na direção do observador de captura
definitiva de fótons.

## O que foi testado

Rodadas computacionais reproduzíveis (código e resultados neste pacote):
equilíbrios TOV, camada fina causal (estável só até C=0,8437), volume de
fótons+pares sem confinamento (não fecha), anisotropia prescrita,
camadas cinéticas Einstein–Vlasov sem termo de confinamento (90 camadas
finitas, 70 com C>=0,85, máximo 0,88886), anéis de luz, confinamento
orbital, luminosidade de superfície e triagem de colapso.

## O que falta

Formação espontânea a partir de colapso com momento angular, estabilidade
coletiva, colisões gama-gama, rotação líquida, autorregulação emergente e
compatibilidade observacional completa. Ver `00_DIRETRIZ_CENTRAL.md`
(hipóteses H1–H7 e agenda de investigação).

## Como reproduzir

Python 3 com NumPy e SciPy; scripts em `codigos/`, saídas em `resultados/`,
registro de rodadas em `rodadas.md`.
