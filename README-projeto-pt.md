# MCGER — Modelo de Confinamento Gravitacional de Energia Rotacional

**Proponente da hipótese:** Lucas Dias Paganardi
**Elaboração e apoio computacional:** ChatGPT (documento original) e NEBULA (reexecução, exploração e testes complementares)
**Versão consolidada:** 11/12/2026 — projeto preliminar, não publicado, sem revisão por pares.

## Hipótese

Uma concentração de radiação e partículas em rotação pode gerar a própria gravidade,
manter-se estável e dispersar ou emitir energia sem formar um horizonte de eventos
permanente, reproduzindo propriedades observadas de buracos negros?

## Estrutura deste pacote

- `documentos/` — PDF original do projeto (v1.0) e LEIA-ME original.
- `codigos/` — todos os scripts Python:
  - `modelo_gravitacional.py` — TOV e desvio de raios no núcleo transparente.
  - `testes_gravidade_rotacao.py` — camada de fótons, escape, Kerr, Hayward, Hawking, balanço energético.
  - `mcger_teste_integrado.py` — gás térmico com pares, estabilidade da camada, feedback.
  - `mcger_teste_emissao_fisica.py` — emissão, inclinação da luminosidade, profundidade óptica de pares.
  - `mcger_teste_magnetico.py` — métrica regular com rotação, benchmark Blandford–Znajek, varredura acoplada.
  - `teste_nebula_mcger.py` — sombra aparente, campo magnético de equipartição, tempo de instabilidade, rigidez crítica.
- `resultados/` — saídas originais preservadas e reexecuções de 11/12/2026 (arquivos `_nova`).
- `exploracoes-nebula/` — ordem de grandeza (temperatura, limiar de pares) e luminosidade de superfície vs. limites observacionais.

## Reprodução

```bash
python -m pip install numpy scipy
python codigos/modelo_gravitacional.py
python codigos/testes_gravidade_rotacao.py
python codigos/mcger_teste_integrado.py
python codigos/mcger_teste_emissao_fisica.py
python codigos/mcger_teste_magnetico.py
python codigos/teste_nebula_mcger.py
```

Todos os scripts foram reexecutados em 11/12/2026 e reproduziram os resultados
registrados (diferenças apenas de formatação e casas decimais distantes).

## Estado da hipótese (síntese honesta)

**Sustentado pelos modelos reduzidos:**
- Autogravidade da radiação e desvio forte da luz (C máximo 0,541 no modelo TOV;
  desvio de até ~175° para raios que atravessariam o núcleo transparente).
- Energia rotacional extraível (Kerr, até ~29% no limite extremo) e jatos tipo
  Blandford–Znajek eficientes em spin alto — resultados conhecidos, não novos.
- O limiar de produção de pares γγ (511 keV) aparece naturalmente na faixa de
  milhões de massas solares se a energia estiver termalizada na densidade média
  (Sgr A*: fóton médio ~485 keV). Para massa estelar, o meio seria plasma de pares
  opaco; para M87*, os fótons ficam muito abaixo do limiar.
- Sombra indistinguível da de um buraco negro se C ≳ 0,85 (superfície dentro da
  esfera de fótons); com C = 0,541, sombra ~5% maior.

**Problemas abertos (gargalos, nesta ordem):**
1. **Estabilidade radial.** A camada de fótons é instável sem força restauradora
   artificial (κ crítico = F″, de 1,40 com pares a 2,00 com fótons puros).
   Tempo de crescimento ~0,71 R/c (78 µs para 10 M☉; ~34 s para Sgr A*).
   Pares reduzem a instabilidade em ~30%, não eliminam.
2. **Autorregulação térmica tem o sinal errado.** No regime ultracompacto,
   comprimir diminui a luminosidade que escapa (redshift + cone de escape):
   feedback positivo. Sem resposta de entrada imposta, a varredura acoplada
   magnética não encontrou casos estáveis em faixas moderadas.
3. **Isolamento térmico e acreção.** Superfície à temperatura do núcleo é
   excluída por ~22 ordens de magnitude. Para caber no Sgr A* observado:
   superfície abaixo de ~1.200–4.900 K, gradiente térmico ~10⁵, e supressão
   da reirradiação da acreção por fator ≥20–1000.
4. **Matéria vs. métrica.** As geometrias regulares usadas (Hayward) têm
   pressões negativas no centro (p_r/ρ = -1): comportamento de vácuo, não do
   plasma térmico proposto. Falta derivar a geometria do tensor energia-momento
   da matéria do modelo (Einstein–Vlasov/Boltzmann rotativo acoplado).
5. **Campo magnético.** Equipartição com a pressão de radiação exigiria
   ~10¹² G (Sgr A*) a ~10¹⁷ G (10 M☉). Magnetismo externo não estabiliza;
   restaria campo interno confinado, ainda não modelado.

**Critério de refutação (do documento original):** a versão sem horizonte perde
sustentação se nenhuma solução fisicamente admissível permanecer estável, se
formar horizonte persistente, se depender de violação não justificada das leis
de conservação ou se produzir emissões incompatíveis com observações.

## Próximos passos sugeridos

- Espectro não térmico e distribuição angular na taxa γγ (rotação alinhada
  reduz colisões frontais).
- Pressão de pares vs. pressão de radiação na faixa 10⁶–10⁷ M☉ com transporte.
- Mecanismo explícito de isolamento da camada superficial e destino da energia
  de acreção.
- Solver acoplado Einstein–Vlasov axial (sem colisões primeiro), depois termos
  cinéticos de colisão.

## Rodada de sustentação interna (11/12/2026, reexecutada pela NEBULA)

Ver `rodada_sustentacao_interna.md`, script `codigos/mcger_sustentacao_interna.py`
e saída `resultados/mcger_sustentacao_interna.txt`. Reproduziu os resultados
(diferença apenas em casas decimais distantes do campo de equipartição).

Resultado central: para camada fina esférica barotrópica causal (eta = dp/dsigma <= 1),
a compactação máxima radialmente estável é **C = 0,8437**. Acima disso, estabilizar
exigiria rigidez superluminal: eta_crit = 1,06 em C = 0,851 e 1,50 em C = 8/9.
Na varredura, nenhum dos 200.200 pontos com C >= 0,85 foi radialmente estável.
Campo magnético isotrópico congelado tem a mesma equação de estado da radiação
(p = u/3, u ~ R^-4) e não aumenta a rigidez. Isto é um limite para a versão de
camada fina esférica; não prova impossibilidade para objeto de volume finito,
rotação coletiva ou tensões anisotrópicas — mas desloca o ônus: quem defender
C >= 0,85 precisa mostrar qual desses ingredientes muda o resultado.

## Rodada NEBULA: volume finito sem confinamento (11/12/2026)

Script `codigos/mcger_rodada_nebula_volume.py`, saída
`resultados/mcger_rodada_nebula_volume.txt`. TOV esférico com EOS 3D de
fótons + pares em equilíbrio químico, sem o termo tipo vácuo B.
Resultado: a pressão não chega a zero em raio finito no intervalo integrado
(r_hat até 60); a massa continua crescendo com r e C(r)=2m(r)/r atinge máximo
de apenas ~0,47–0,49 conforme a temperatura central (mínimo perto de
theta_c=0,5, onde o amolecimento por pares é maior, w=p/eps~0,284).
Ou seja: a matéria proposta, sozinha e em simetria esférica, forma um perfil
estendido tipo atmosfera, não um objeto finito ultracompacto. O termo de
confinamento do modelo original, uma camada superficial, anisotropia ou
rotação não são refinamentos — são o que falta para existir objeto.
Não é prova sobre casos rotativos ou anisotrópicos.

## Rodada anisotropia + extensão NEBULA (12/12/2026)

Ver `rodada_anisotropia.md`. Reproduzida pela NEBULA: sem B, nenhum dos 30
perfis teve superfície finita; com B, C superficial máximo 0,77284 (A=0,99).
Extensão NEBULA (`codigos/mcger_rodada_nebula_anisotropia_ext.py`): varrendo
A até 1,3, C>=0,85 aparece só com A>=1,2 (8 de 50 casos), e o custo é
encostar nos limites cinéticos: max|p|/rho ~0,49–0,51 (o teto para fótons
puramente tangenciais é p_t/rho=0,5) e (p_r+2p_t)/rho encostando ou violando
1, condição do limite de Andreasson. Ou seja, anisotropia prescrita extrema
compra compactação, mas exige distribuição quase totalmente tangencial e
continua sem origem física, sem estabilidade e sem B derivado.

## Rodada cinética + análise NEBULA (12/12/2026)

Ver `rodada_cinetica.md`. Reproduzida: 90 camadas finitas sem B, 70 com
C>=0,85, máximo C=0,88886 com espessura de 0,014% do raio. A anisotropia
agora vem de distribuição orbital explícita (p_t/rho<=0,5, traço=rho),
não de prescrição. Análise NEBULA do CSV
(`resultados/mcger_rodada_nebula_cinetica_analise.txt`): C>=0,85 já aparece
com alpha>=316 e espessura até 16% do raio; o ajuste fino extremo é só para
encostar em 8/9. Continuam assumidos: cortes da população orbital, exterior
vazio, sem colisões, sem momento angular líquido. Estabilidade radial e
não radial segue sendo o teste decisivo não executado.

## Rodada NEBULA: anéis de luz (12/12/2026)

Ver `rodada_nebula_lightrings.md`. Nas 90 camadas cinéticas finitas, 90/90
têm anel de luz estável interior, como exige o teorema de
Cunha–Berti–Herdeiro (2017) para objetos ultracompactos suaves sem horizonte
com condição de energia nula. Nas ultracompactas (C>=0,85): anel a 62–69%
da espessura, r≈2,21–2,25M, poço de potencial Δh=0,251–0,262
(b_estável/b_crítico≈1,29), período orbital ≈42M. O aprisionamento que
sustenta a camada é também o foco suspeito de instabilidade não linear
(Cardoso et al. 2014). Próximo teste decisivo: comparar a taxa de
acúmulo/crescimento no anel com a taxa de dissipação γγ/pares do próprio
MCGER, que pode amortecer o acúmulo ou isotropizar a distribuição orbital.

## Diretriz central (12/12/2026)

Ver `00_DIRETRIZ_CENTRAL.md` — orientação vigente. Hipóteses H1–H7 em aberto,
começar pela formação (colapso com momento angular), não pela configuração
final. Rodada de confinamento orbital reproduzida pela NEBULA.
Rodada NEBULA de triagem de colapso em zona única
(`codigos/mcger_rodada_nebula_colapso_zonas.py`): escalas de pares aparecem
antes do aprisionamento na estimativa virial; não é simulação de colapso.
