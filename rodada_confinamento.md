# MCGER — confinamento orbital e sensibilidade angular (12/12/2026)

## Objetivo e escopo
Testar a robustez do confinamento de fótons nas soluções cinéticas já obtidas, sem confundir estabilidade de geodésicas individuais com estabilidade coletiva. A rodada NEBULA recebida é preservada integralmente. Reintegramos 28 casos distintos dentre as 90 camadas finitas anteriores (cinco alvos de compactação em cada uma das seis famílias, com deduplicação); não reexecutamos todos os programas históricos. Nenhum campo magnético, rotação líquida ou colisão real é incluído nesta rodada.

## Método
Unidades G=c=1. Reintegração estática Einstein–Vlasov com os mesmos cortes de população e a mesma distribuição da rodada cinética. Na métrica ds²=−A(r)dt²+dr²/(1−2m/r)+r²dΩ², usamos A=(1−C) exp[2(y_R−y)] dentro da camada, casada ao exterior Schwarzschild. O potencial nulo U=A/r² permite movimento radial quando E²/L²≥U (L aqui é o módulo do momento angular, não seu quadrado). O máximo exterior fica em r=3M, U_max=1/(27M²). Buscamos mínimos internos por mudanças de sinal de d(y+ln r)/dr, cuja raiz é também dU/dr=0. Como a população original tem E²/L²≤U(R), o menor incremento fracionário de E mantendo L fixo para ultrapassar a barreira é sqrt(U_max/U(R))−1 (limiar; a igualdade corresponde ao separador). Para a órbita circular interna o limiar correspondente é sqrt(U_max/U_min)−1. Isso caracteriza perturbações de teste, não perturbações autogravitantes.

Teste angular: isotropização instantânea hipotética, a energia local de cada fóton mantida, no fundo métrico congelado. A condição de escape eventual, inclusive para fótons inicialmente apontados para o interior vazio e regular, é sin²(theta)<U(r)/U_max. A fração de direções nos dois cones radiais é 1−sqrt(1−U/U_max). Integramos a fração com peso da energia de Killing do conteúdo inicial, rho r² sqrt(A/(1−2m/r)), ao longo da camada. Supomos transparência posterior, sem novas colisões, sem reação gravitacional. Não é fluxo instantâneo de uma superfície emissora nem previsão de luminosidade real. A seleção de casos e a perturbação angular são escolhas exploratórias; não são uma distribuição de probabilidades físicas.

## Resultados executados
- 28/28 casos têm um mínimo interno do potencial (órbita circular de teste estável radialmente) e uma barreira exterior em 3M. C superficial entre 0,68015606 e 0,88886442.
- Limiar de energia para a população mais próxima do escape, a L fixo: 0,0623%–29,8931%. Para a órbita circular interna: 26,1048%–29,9025%.
- Na isotropização completa hipotética, 36,17%–43,37% da energia inicial da camada fica em trajetórias de escape eventual, antes de retroação. Não há isotropização nem taxa de colisões calculada; o número é condicional a esse cenário extremo.
- Exemplo C=0,84902005 (espessura relativa 16,18%): limiar mínimo 16,67%, circular 29,00%, escape após isotropização 37,80%.
- Exemplo C=0,88032399 (espessura 4,43%): limiar mínimo 26,39%, circular 29,56%, escape 36,75%.
- Caso máximo C=0,88886442 (espessura 0,01415%): limiar mínimo 29,89%, circular 29,90%, escape 36,17%. Refinamento 100 vezes mais estrito na tolerância e quadratura de 128 em vez de 64 pontos mantém os resultados.

## Veredito
O confinamento orbital em geometria estática é quantitativamente robusto a pequenas alterações de E/L em parte dos casos; a presença de uma população de fótons quase tangenciais não garante sua persistência diante de colisões que alterem o momento angular. O teste angular ilustra uma possível via de perda de confinamento, mas não prova que ocorra fisicamente ou que estabilize o objeto. A órbita estável de teste não prova estabilidade da camada: a métrica não reage às perturbações. A evolução coletiva Einstein–Vlasov, colisões e transporte, rotação axial líquida, formação de jatos e equilíbrio energético continuam pendentes. Próximo passo: resolver a evolução radial autocoerente da distribuição cinética e medir o crescimento de modos coletivos; alternativamente, estimar taxa de colisões em uma distribuição espectral explicitamente especificada, sem impor equilíbrio térmico.

## Referências verificadas
- Andréasson, Fajman e Thaller (2017), Models for Self-Gravitating Photon Shells and Geons, https://doi.org/10.1007/s00023-016-0531-4 — existência de camadas estáticas.
- Cunha, Berti e Herdeiro (2017), Light-Ring Stability for Ultracompact Objects, https://doi.org/10.1103/PhysRevLett.119.251102 — distinção entre anel de luz estável e estabilidade do objeto.
- Cunha et al. (2023), Exotic Compact Objects and the Fate of the Light-Ring Instability, https://doi.org/10.1103/PhysRevLett.130.061401 — instabilidade dinâmica em exemplos de estrelas bosônicas, não prova direta para as camadas aqui modeladas.

## Reprodução
`python codigos/mcger_rodada_confinamento.py` a partir da raiz do projeto, com NumPy e SciPy. CSV e saída textual em `resultados/`. O script usa o CSV cinético anterior para selecionar casos e recalcula suas métricas. Nenhuma afirmação de descoberta inédita.
