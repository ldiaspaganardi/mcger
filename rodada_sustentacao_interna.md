# MCGER — rodada de sustentação magnética interna

Novo teste executado: `python codigos/mcger_sustentacao_interna.py`. Saída preservada em `resultados/mcger_sustentacao_interna.txt`.

## Resultados
- Campo magnético isotrópico, congelado no plasma sob compressão isotrópica: u_B ∝ R^-4, p_B=u_B/3. Substituir radiação por este campo a energia total fixa não aumenta a rigidez conformal. Não é um teste de campos ordenados ou de plasma de pares não ultrarrelativístico.
- Camada esférica fina, interior Minkowski e exterior Schwarzschild, massa externa fixa. A condição de Israel fornece dotR²=(M/m+m/(2R))²-1, com m=4πR²σ, G=c=1. Conservação local dm/dR=-8πRp. Para C=2M/R, s=sqrt(1-C), eta=dp/dσ, o limiar de estabilidade radial é eta_crit=(-3s³+s²+s+1)/(4s²(3s+1)). A causalidade do fluido barotrópico exige eta<=1. Compactação marginal 0.8437418926. A 8/9, eta_crit=1.5. A 0.85136802, eta_crit=1.062477. Não constitui uma prova para objetos de volume finito, rotação coletiva ou tensões anisotrópicas.
- Varredura 901901 pontos de C e eta; 387325 radialmente estáveis; nenhum dos 200200 pontos com C>=0.85. Não é probabilidade da hipótese. A estabilidade radial não garante estabilidade não radial.
- Campo rms para u_B igual a metade da densidade média de energia (estimativa euclidiana em C=8/9): 1.21e18 G (10 massas solares), 2.81e12 G (Sgr A*), 1.86e9 G (M87*). Não é campo previsto nem solução de equilíbrio.
- Próximo passo: equilíbrio axisimétrico com campo ordenado poloidal e toroidal, correntes do plasma, tensor eletromagnético incluído na gravidade, transporte de radiação, modos não radiais. Nenhum solver GRMHD foi executado nesta rodada. Os códigos e resultados antigos foram preservados, não reexecutados nesta rodada.

Referências de comparação: https://arxiv.org/abs/2610.17629 e https://journals.aps.org/prd/abstract/10.1103/ccxt-5ljs .
