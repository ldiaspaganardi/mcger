# MCGER — rodada cinética Einstein–Vlasov (12/12/2026)

## Objetivo
Substituir a anisotropia imposta nas rodadas anteriores por tensões obtidas de uma distribuição não negativa de fótons em movimento orbital, sem parede física nem termo B. Este é um teste novo, esférico, estático e sem colisões; não é um modelo de rotação coletiva axial. Os resultados das rodadas anteriores são preservados, não reexecutados nesta etapa.

## Método reproduzível
Inspirado em Andréasson, Fajman e Thaller, *Models for Self-Gravitating Photon Shells and Geons*, Ann. Henri Poincaré 18 (2017), 681–705, DOI 10.1007/s00023-016-0531-4, https://link.springer.com/article/10.1007/s00023-016-0531-4 (existência de camadas estáticas, não estabilidade).

Unidades G=c=1; x=r/R0; R0 é a borda interna da camada. Interior vazio e regular. Distribuição f proporcional a (1-E/E0)^k_+ (L-L0)^l_+, restrita ao componente interno de órbitas confinadas; E e L são energia conservada e momento angular ao quadrado. Normalizamos o corte de momento angular e o momento local para p_min=1/x, p_max=exp(y), y=0 na borda interna. O fator alfa positivo incorpora a normalização de f e a escala gravitacional. Varremos 23 valores logarítmicos de alfa entre 0,1 e 10^10, k=0,1,2 e l=0,1. Os cortes e as populações orbitais são condições assumidas; não decorrem de um colapso simulado.

Para a variável angular a²=1−(p_min/p)², a integração angular de f fornece peso proporcional a p³(1−p/p_max)^k(xp)^(2l)(a²)^(l+1/2) B(1/2,l+1)/2. O momento radial recebe fator adicional a²/(2l+3). A pressão tangencial segue p_t=(rho−p_r)/2. A integral radial em momento usa Gauss–Legendre. Integramos dm/dx=alfa x² I_rho e dy/dx=−(m+alfa x³ I_pr)/(x²(1−2m/x)), com parada no primeiro zero descendente de gamma=y+ln(x), ou C=0,999, ou x=100. Na primeira borda externa, quando R<3M, casamos com exterior Schwarzschild no vácuo: o máximo do potencial nulo exterior separa a população interna do componente de órbitas externas, que tomamos vazio. A normalização temporal pode ser ajustada ao exterior. Não estendemos globalmente o ansatz f(E,L) a todas as órbitas externas; isso repovoaria o exterior.

## Resultados efetivamente executados
- 138 configurações; 90 camadas finitas com barreira de potencial exterior; 48 integrações sem borda até x=100 (não se conclui ausência de borda em todo raio). 70 das 90 camadas têm C superficial >=0,85.
- Compactação máxima C=0,88886475; repetição com tolerância 100 vezes menor e quadratura de 96 pontos: C=0,88886443. Espessura relativa ~0,00014154, ou 0,014154% do raio. A proximidade de 8/9 é conhecida na literatura; não é descoberta inédita.
- Nas camadas finitas p_r/rho máximo amostrado <=0,07013; p_t/rho <=0,5 pela construção cinética e p_r+2p_t=rho exatamente. A pressão tangencial domina. Não há momento angular líquido, pois as direções se compensam na simetria esférica.
- Para o caso máximo, uma superfície hipotética emissora isotrópica de intensidade no exterior teria fração de fluxo direto escapando de ~59,27% e fator de frequência ao infinito ~0,33337. Isto não calcula a luminosidade real da camada cinética, que não tem emissão ou colisões neste modelo. Não demonstra compatibilidade com EHT.

## Veredito
A anisotropia agora tem origem cinética explícita em uma população de órbitas escolhida, e um equilíbrio estático compacto sem B é possível. Isso supera uma limitação do modelo térmico isotrópico, não prova que a população orbital se forme naturalmente nem que sobreviva a perturbações. Não usamos o limite causal da camada fina barotrópica como prova direta de estabilidade/instabilidade desta camada cinética: são modelos diferentes. Ainda faltam evolução Einstein–Vlasov dependente do tempo (radial e não radial), rotação coletiva axial, colisões gamma-gamma, campos magnéticos, formação por acreção, jatos, autorregulação e transporte observacional. Não foi realizada simulação tridimensional ou comprovação de uma alternativa astrofísica ao buraco negro.

## Arquivos
`codigos/mcger_rodada_cinetica.py`, `resultados/mcger_rodada_cinetica.csv`, `resultados/mcger_rodada_cinetica.txt`. Executar `python codigos/mcger_rodada_cinetica.py` com NumPy e SciPy. CSV completo e saída de refinamento incluídos.
