# MCGER — rodada "sobra rotativa" (12/12/2026)

**Formulação testada** (autor, registrada em `00_DIRETRIZ_CENTRAL.md`):
o horizonte de eventos pode existir; o ponto é a **sobra de energia
rotacionando fora do buraco**, que interagiria com o horizonte e o
transformaria em luz — horizonte como interface ativa vestida por camada
rotativa externa que converte energia em radiação, em vez de fronteira
passiva. Variante distinta das rodadas anteriores (sem horizonte).

**Natureza do teste:** reduzido e orçamentário/geodésico (Kerr prógrado,
unidades G=c=1). Não simula MHD, transporte de radiação, produção de
pares nem formação espontânea. Hipóteses tocadas: H2 (rotação coletiva /
momento angular líquido), H5 (aparência/luz), H6 (expulsão do excedente),
H7 (permanência). Código:
`codigos/mcger_rodada_sobra_rotativa.py`; saídas em
`resultados/mcger_rodada_sobra_rotativa.{txt,csv}`.

## 1. Orçamento de momento angular — quanto fica fora

ISCO prógrada (Bardeen): energia E e momento angular específico L por
unidade de massa de repouso que a matéria carrega ao cruzar a ISCO;
η = 1 − E é a eficiência radiativa máxima do disco fino.

| a* | r_h/M | r_fótons/M | r_ISCO/M | E_ISCO | η | L_ISCO/M | período orbital ISCO |
|---|---|---|---|---|---|---|---|
| 0 | 2,000 | 3,000 | 6,000 | 0,9428 | 5,7% | 3,464 | 92,3 M |
| 0,9 | 1,436 | 1,558 | 2,321 | 0,8442 | 15,6% | 2,100 | 27,9 M |
| 0,998 | 1,063 | 1,074 | 1,237 | 0,6790 | 32,1% | 1,392 | 14,9 M |

Para a matéria espiralar de r₀ até a ISCO, a fração do momento angular
específico que **precisa ser transportada para fora** (fica na
sobra/disco) é 1 − L_ISCO/L(r₀):

| a* | de 10 M | de 100 M | de 1000 M |
|---|---|---|---|
| 0 | 8,4% fica fora | 65,9% | 89,1% |
| 0,9 | 39,3% | 79,3% | 93,4% |
| 0,998 | 59,4% | 86,3% | 95,6% |

Leitura: a "sobra" não é exceção, é a regra do orçamento. Matéria com
momento angular específico j > L_ISCO (3,46 M sem rotação; 2,10 M com
a*=0,9; 1,39 M com a*=0,998) **não cai direto** — fica fora até algum
transporte (torques magnéticos/viscosos, radiação) remover J. Quanto
mais rápido o buraco gira, menor o J que ele aceita engolir por unidade
de massa e maior a fração que sobra fora. Isso é compatível com a
imagem do autor no nível do orçamento: existe necessariamente uma
população externa rotativa processando o excedente. Não demonstra que
ela se autorregule nem que converta o horizonte em luz — o disco padrão
já é essa sobra, com outro nome.

## 2. Camada entre esfera de fótons e ISCO vs luminosidade

**Objeção geométrica central:** dentro da ISCO não há órbitas circulares
estáveis. A faixa entre esfera de fótons e ISCO tem largura 3,00 M
(a*=0), 0,76 M (a*=0,9) e só 0,16 M (a*=0,998), e nela a matéria
geodésica está em **queda** (plunge), não em camada kepleriana
persistente. Uma camada duradoura exatamente aí exigiria suporte
não-geodésico (pressão, campo magnético, radiação) ou reposição
contínua — é um fluxo que atravessa, não um anel que fica.

**Orçamento de energia (folgado):** com L_obs(Sgr A*) ≈ 10³⁶ erg/s
(M = 4,3×10⁶ M☉, Mc² = 7,7×10⁶⁰ erg, L/L_Edd ≈ 1,8×10⁻⁹):

- Taxa de acreção para sustentar L_obs: 3,1×10⁻¹⁰ M☉/ano (η=5,7%),
  1,1×10⁻¹⁰ (a*=0,9), 5,5×10⁻¹¹ (a*=0,998). Pouquíssima matéria basta.
- Reservatório: uma camada de apenas f = 10⁻⁹ da massa do buraco
  guarda 7,7×10⁵¹ erg — a 10³⁶ erg/s duraria ~2,4×10⁸ anos se 100%
  virasse luz (2,4×10⁶ anos a 1% de conversão). f = 10⁻⁶ M duraria
  ~2,4×10¹¹ anos.
- Convertendo fração ε da camada por período orbital da ISCO,
  basta ε·f ≈ 2,5×10⁻²² (a*=0) para gerar L_obs.

Para M87* (M = 6,5×10⁹ M☉, assumindo L_obs ≈ 10⁴² erg/s,
L/L_Edd ≈ 1,2×10⁻⁶): Ṁ ≈ 3,1×10⁻⁴ M☉/ano (η=5,7%) a
5,5×10⁻⁵ M☉/ano (a*=0,998); camada f = 10⁻⁹ M guarda 1,2×10⁵⁵ erg,
~3,7×10⁵ anos a L_obs com conversão total; ε·f ≈ 2,5×10⁻¹⁶ por
período orbital.

Conclusão da seção: **energia guardada não é o gargalo** — qualquer
sobra minúscula sobra (literalmente) para acender o objeto nos níveis
observados. O gargalo é o acoplamento: que fração é convertida em luz
que escapa, em que espectro, e contra a queda. Note que isso também
significa que a luminosidade observada, sozinha, não distingue a
variante MCGER do disco padrão: ambos têm orçamento de sobra.

## 3. Tempo de vida da sobra sem reposição

- **Drenagem por queda (faixa fótons–ISCO):** tempo próprio de queda de
  0,99·r_ISCO ao horizonte: ~280 M (a*=0), ~66 M (a*=0,9), ~23 M
  (a*=0,998) — para Sgr A* (M = 21,2 s), ~99 min, ~23 min e ~8 min.
  Sensível à perturbação inicial (partir exatamente da ISCO leva tempo
  infinito no modelo geodésico ideal): de 0,95·r_ISCO cai para
  87/20/5,3 M; de 0,90·r_ISCO, 45/9,7/1,4 M. Ordem de grandeza:
  **minutos a poucas horas** — a faixa interna se esvazia rápido sem
  reposição.
- **Reservatório do disco na ISCO (tempo viscoso):**
  t_visc ~ α⁻¹(H/R)⁻²Ω⁻¹ = 1,6×10³–1,5×10⁵ M conforme α e H/R —
  para Sgr A*, ~9,6 h (α=0,1, H/R=0,3) a ~36 dias (α=0,01, H/R=0,1)
  no caso a*=0; ~2,9 h a ~11 dias com a*=0,9. É o relógio de reposição
  da faixa interna pelo disco externo.
- **Drenagem radiativa:** desprezível como limite (seção 2): o
  reservatório duraria milhões a bilhões de anos radiando no nível
  observado, se a conversão fosse o único dreno.

Logo: sem reposição, a sobra interna some por **queda**, em minutos–
horas (Sgr A*), não por ter virado luz. A persistência da "interface
acesa" exige alimentação contínua do disco externo — o que, de novo,
é também a descrição padrão de um disco de acreção com região de
plunge. A variante MCGER precisa de algo a mais que o padrão para ser
distinguível: conversão eficiente na faixa de plunge (pares γγ?),
suporte não-geodésico da camada, ou assinatura espectral/imagem
diferente.

## 4. Veredito

- **Compatível no modelo:** o orçamento de momento angular garante uma
  sobra externa rotativa — a maior parte do J da matéria que vem de
  longe (66–96% vindo de 100–1000 M) fica fora do horizonte, e girar
  mais aumenta a sobra. Energeticamente, converter uma fração ínfima
  dessa sobra em luz basta para Sgr A* e M87* (ε·f ~ 10⁻²²–10⁻¹⁶ por
  órbita). Nada aqui proíbe a imagem do autor.
- **Contrário no modelo:** a camada persistente *entre* esfera de
  fótons e ISCO não existe como estrutura kepleriana — é região de
  plunge, esvaziada em ~10¹–10² M sem reposição. "Vestir o horizonte"
  com um anel estável exatamente aí exige física de suporte
  (magnética/radiativa) ainda não demonstrada; sem ela, a sobra é o
  disco externo + fluxo de queda, indistinguível do modelo padrão.
- **Inconclusivo / não testado:** se a conversão em luz na faixa de
  plunge (incl. pares γγ) é eficiente o bastante para dominar a
  emissão, se há autorregulação (H6), e se a imagem/espectro diferem
  do disco padrão (H5). Próximo teste natural: taxa de conversão γγ
  vs tempo de plunge (~10¹–10² M) nas densidades da faixa interna —
  se o tempo de reação for ≫ tempo de queda, a interface não acende
  por esse canal; se for ≲, a variante ganha um mecanismo concreto.
