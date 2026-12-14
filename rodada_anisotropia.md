# MCGER — rodada: anisotropia direcional em volume finito

## Objetivo
Prosseguir a partir da rodada NEBULA de volume finito. Verificar se a redistribuição direcional da pressão de um gás de fótons e pares permite um objeto mais compacto, sem assumir uma métrica de Hayward. É um teste de equilíbrio esférico efetivo, não uma simulação de toro, rotação coletiva ou magnetohidrodinâmica.

## Método
Unidades G=c=1, escaladas pela densidade térmica central. Integramos TOV anisotrópico: m'=4πr²ρ; p_r'=−(ρ+p_r)(m+4πr³p_r)/[r(r−2m)]+2(p_t−p_r)/r. EOS térmica de fótons e pares elétron–pósitron em equilíbrio químico, tridimensional, recalculada por quadratura de Fermi–Dirac. C=2m/r. Definimos p_r=(1−A C)p_0−B, p_t=(1+A C/2)p_0−B, ρ=ε_térmica+B. A é uma anisotropia fenomenológica escolhida; B é uma energia de confinamento constante, também escolhida, expressa como fração da pressão térmica central. A anisotropia redistribui a pressão sem alterar seu traço. Não foi derivada de um campo magnético, nem demonstra que partículas de fato seguem a distribuição proposta.

Varredura: 5 temperaturas centrais (kT/m_ec² = 0,05; 0,2; 0,5; 1; 3), 6 valores de A de 0 a 0,99, 8 valores de B/p_0,c de 0 a 0,9; total 240. Superfície definida por p_r=0, com exterior Schwarzschild idealizado quando há superfície. Integrações até r_hat=60 ou superfície; refinamos três máximos com tolerância 100 vezes menor e, sem B, raio limite 120. Código e CSV completos anexos.

## Resultados
- Sem confinamento B: 30/30 perfis estendidos, nenhum raio finito encontrado no intervalo. C máximo local 0,74058 (refinamento 0,74047; não é compactação de superfície). Pressão ainda positiva e massa crescente em r_hat=120 no caso refinado.
- Com B: 210/210 superfícies finitas. 50 têm superfície dentro da esfera de fótons externa (C>2/3), mas nenhuma alcança C>=0,85. Maior C superficial: 0,7728397, com A=0,99, B/p_0,c=0,1, theta_c=0,05. Reproduzido com tolerância menor.
- Referência isotrópica com B: maior C superficial 0,5585780 (equilíbrio, não limite de estabilidade). Nenhum dos 35 casos tem C>2/3.
- As tensões amostradas satisfazem |p_i|<=ρ e p_r+2p_t<=ρ (até arredondamento). Isso não demonstra causalidade das perturbações, estabilidade radial ou não radial, ou viabilidade microscópica.
- Para a superfície mais compacta, em exterior Schwarzschild e emissão local isotrópica de intensidade, fração do fluxo hemisférico que escapa diretamente = (27/4) C²(1−C) ≈ 91,58%; fator de frequência para o infinito sqrt(1−C) ≈ 0,477. Uma esfera de fótons externa não é suficiente para ocultar uma superfície luminosa. Não é cálculo de transporte ou de brilho do EHT; não inclui reabsorção, opacidade ou emissão não térmica.

## Veredito
A anisotropia prescrita aumenta a compactação, inclusive produz equilíbrios estáticos com esfera de fótons externa quando B é introduzido. Entretanto, não se demonstrou estabilidade ou a formação natural da anisotropia e do confinamento. Sem B não encontramos objeto finito. O resultado não comprova sustentação magnética direcional, isolamento térmico, autorregulação natural ou estabilidade integral. Nenhum modelo novo de jato ou rotação foi executado nesta rodada; os resultados anteriores foram preservados. A rodada NEBULA de volume finito foi reexecutada e sua saída foi arquivada separadamente.

## Referência externa e próximo passo
H. Andréasson, *Sharp bounds on 2m/r of general spherically symmetric static objects*, JDE 245 (2008), DOI 10.1016/j.jde.2008.05.010, https://arxiv.org/abs/gr-qc/0702137. O limite 8/9 vale nas condições estáticas esféricas do teorema com p_r>=0 e p_r+2p_t<=ρ, não constitui garantia de estabilidade. Próximo teste: derivar a anisotropia a partir de distribuição cinética ou de Maxwell e resolver perturbações com fechamento causal; para rotação coletiva é necessária geometria axial.
