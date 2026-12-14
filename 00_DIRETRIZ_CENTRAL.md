# MCGER — Diretriz central e agenda de investigação

**Proponente:** Lucas Dias Paganardi  
**Data:** 12 de dezembro de 2026  
**Natureza:** revisão de direcionamento do projeto preliminar, não publicado e sem revisão por pares.

Este documento complementa o projeto original (v1.0) e todas as rodadas posteriores. Nenhum resultado anterior é descartado, alterado ou elevado a evidência de algo que não foi testado. Esta revisão não executa novas simulações. Ela redefine o objetivo principal e o papel das hipóteses auxiliares.

## 1. Conceito central do proponente

Investigar se a compressão gravitacional extrema da matéria pode produzir uma região de energia concentrada, em movimento de rotação coletiva e em transformação contínua, cuja própria massa-energia deforme o espaço-tempo e altere as trajetórias da luz. Investigar, em particular, se a retenção de parte da energia e a dispersão ou expulsão do excedente em outras direções podem gerar autorregulação dinâmica e reproduzir propriedades atribuídas aos buracos negros.

A motivação original é distinguir a ausência de luz na direção de um observador da captura definitiva de fótons. A proposta não exige, de partida, que a gravidade retire energia de cada fóton, nem que toda luz seja refletida para a origem. O desvio pode resultar da geometria do espaço-tempo. A ideia de “fusão da própria energia” será tratada como hipótese de interações entre campos e partículas, criação e aniquilação de pares e outras reações permitidas pela física, não como uma reação de fusão nuclear já definida.

**Questão principal:** partindo de matéria em colapso e com momento angular, as equações físicas produzem espontaneamente uma configuração de energia concentrada, rotativa e autorregulada, capaz de dispersar radiação e explicar a aparência e a evolução de um objeto ultracompacto?

**Questão causal:** caso se forme um horizonte de eventos verdadeiro, sinais futuros de seu interior não escapam na relatividade geral. A versão alternativa do MCGER precisa demonstrar que o horizonte permanente não se forma, ou propor e testar uma alteração física explícita. O anel luminoso observado não deve ser identificado automaticamente com o horizonte.

## 2. Hipóteses a manter em aberto

| ID | Hipótese a investigar | Teste decisivo / resultado que a enfraquece |
|---|---|---|
| H1 | A compressão transforma significativamente a composição da matéria e aumenta a fração de energia em radiação e partículas relativísticas. | Evolução termodinâmica e reações com conservação das cargas relevantes. Formação de horizonte antes da transformação, ou transformação insuficiente, enfraquece a versão proposta. |
| H2 | A energia adquire ou conserva rotação coletiva com momento angular líquido. | Evolução de J e do perfil de rotação; não basta uma população de órbitas que se compensam. |
| H3 | A própria distribuição de matéria, radiação e campos produz a geometria de confinamento. | Resolver as equações de Einstein com fontes consistentes, sem impor a métrica final nem uma superfície artificial. |
| H4 | A energia interage consigo mesma e a composição se modifica continuamente. | Calcular taxas de colisão, criação e aniquilação de pares com espectros, ângulos e tempos de reação explícitos. |
| H5 | A geometria dispersa radiação em múltiplas direções e pode produzir uma aparência escura. | Transporte de radiação e geodésicas em geometria calculada; comparar energia capturada, escapada e atrasada com observações. |
| H6 | A expulsão de excedentes, inclusive pelos polos, responde ao acúmulo de energia e regula a estrutura. | A emissão e a perda de J devem emergir do modelo; não impor feedback estabilizador ou jatos por construção. |
| H7 | A estrutura pode crescer, permanecer estável ou metaestável e posteriormente dissipar-se. | Evolução prolongada, perturbações, acreção variável e fase de perda de energia. Colapso, dispersão rápida ou instabilidade persistente são resultados válidos. |

Nenhuma hipótese acima é requisito que o código deva satisfazer. Todas podem ser enfraquecidas ou refutadas separadamente. A radiação também gravita; não existe uma conversão genérica de matéria em “energia pura” sem especificar seus portadores e as interações físicas. A evaporação Hawking é um efeito quântico distinto, não prova de expulsão do núcleo.

## 3. Preservação dos modelos já executados

Os arquivos históricos permanecem no pacote. Cada família de testes passa a ser um controle, diagnóstico ou aproximação de uma parte do mecanismo central.

| Família de testes | Contribuição que permanece | Limite registrado nos relatórios |
|---|---|---|
| TOV, radiação confinada e volume finito | Equilíbrio, pressão, compactação e ausência de superfície finita em determinadas integrações | O termo B não foi derivado do colapso; o gás sem B permaneceu estendido no domínio estudado. |
| Camada fina e sustentação magnética interna | Limite causal de compactação radial C≈0,8437 para a camada barotrópica específica | Não é um limite universal de objetos rotativos ou cinéticos. Campo isotrópico não aumentou a rigidez. |
| Anisotropia efetiva e extensão NEBULA | Sensibilidade da compactação às tensões direcionais | Tensões prescritas e, em alguns casos, próximas ou além de limites cinéticos. |
| Einstein–Vlasov estático | 90 camadas finitas em 138 configurações; compactação máxima refinada ≈0,88886 | Interior vazio, população orbital escolhida, ausência de colisões e de rotação líquida. Não descreve formação nem estabilidade coletiva. |
| Confinamento orbital | 28 soluções reintegradas com mínimo interno do potencial nulo; 36,17–43,37% de escape eventual após isotropização hipotética | Métrica congelada; perturbações de teste não equivalem a evolução autogravitante. |
| Kerr e Hayward | Referências para rotação, órbitas e geometrias regulares | Métricas preexistentes; Hayward não foi derivada da composição energética proposta. |
| Plasma térmico de fótons e pares | Relações entre temperatura, pressão e composição | Equilíbrio químico assumido; não calcula a conversão completa da matéria original. |
| Emissão e feedback | Identifica condições matemáticas de autorregulação e o sinal desfavorável da emissão passiva | Estabilidade obtida com regulação prescrita não demonstra um mecanismo natural. |
| Blandford–Znajek e magnetismo | Referência para extração de energia e de momento angular | Não demonstra jatos gerados por um núcleo alternativo. |
| Sombra e luminosidade | Critérios observacionais e restrições à reemissão de superfícies | Semelhança de raio crítico não demonstra equivalência das imagens nem da luminosidade. |

Valores acima transcritos das rodadas e README consolidados; não foram recalculados nesta revisão. Os resultados negativos continuam tão importantes quanto os positivos. As camadas de fótons não serão tratadas como o núcleo definitivo do MCGER.

## 4. Novo eixo de execução: começar pela formação, não pela configuração final

**Etapa A — Matéria inicial e colapso.** Definir condições iniciais de uma região de matéria bariônica autogravitante, com massa, entropia, composição e distribuição de momento angular. Usar uma equação de estado apropriada à faixa de densidade e temperatura e declarar suas limitações. Modelar primeiro o colapso esférico como controle, sem rotação; acompanhar a composição, a compactação local e superfícies aprisionadas. Não iniciar dentro de uma camada de fótons já formada.

**Etapa B — Rotação e transformação.** Introduzir rotação coletiva e comparar com o controle sem rotação. Calcular compressão, aquecimento, interações de partículas, transporte de fótons e, quando relevantes, neutrinos. A produção de pares será calculada a partir da distribuição local de fótons, e não apenas de uma temperatura escolhida. Avaliar se o momento angular se conserva, se é redistribuído ou se sai do sistema.

**Etapa C — Geometria e campos autocoerentes.** Acoplar a energia-momento do meio à geometria. Começar com modelos reduzidos bem identificados e avançar para relatividade numérica axial com transporte de radiação e magnetohidrodinâmica, quando necessário. Não assumir Kerr, Hayward, um centro vazio ou uma camada refletora como resposta final. Campos magnéticos iniciais podem ser condições físicas de entrada; sua amplificação, tensão e dissipação precisam ser evoluídas.

**Etapa D — Dispersão, retenção e excedente.** Medir quanto da energia incidente é retido, redirecionado, reemitido ou transportado para fora; separar fluxo polar e equatorial. Não impor que todo excedente saia pelos polos. Verificar se as perdas realmente aliviam a compressão e se a perda simultânea de momento angular prejudica a sustentação.

**Etapa E — Estabilidade, comparação e ciclo de vida.** Perturbar as configurações que emergirem, variar a acreção e medir a resposta; comparar com colapso convencional e modelos auxiliares anteriores. Testar imagem, espectro, luminosidade, jatos e eventual dissipação, dentro do domínio de validade das equações. Se houver horizonte, distinguir emissão externa de qualquer hipótese de escape interno.

### Equações estruturantes e controles

- Relatividade geral: Gμν = 8πG Tμν/c⁴, com Tμν somando as fontes físicas incluídas; conservação local ∇μTμν = 0. Trocas entre componentes devem se cancelar no total.
- Balanço global de energia e momento angular, usando fluxos e grandezas definidos consistentemente no referencial adotado; incluir perdas radiativas e magnéticas quando presentes.
- Produção de pares: γ + γ ↔ e⁻ + e⁺; para fótons de energias E₁ e E₂, o limiar é E₁E₂(1−cos θ) ≥ 2mₑ²c⁴. Limiar não equivale a taxa de reação.
- Compactação esférica C(r)=2Gm(r)/(rc²) como diagnóstico apenas onde a simetria permite. Em rotação, usar diagnósticos geométricos de superfícies aprisionadas e horizonte aparente; este último não é, por si só, a localização global de um horizonte de eventos.
- Controles: sem rotação; sem campos; sem reações de pares; com transporte; com diferentes condições de alimentação. Verificar convergência numérica e conservação antes de interpretar os resultados.

## 5. Critérios para futuras rodadas

1. Cada teste deve declarar qual hipótese H1–H7 investiga, quais variáveis são evoluídas, quais são impostas e qual controle usa.
2. Priorizar o que liga a formação do objeto ao estado energético; não gastar rodadas inteiras maximizando compactação de estruturas preformadas sem ligação explícita com a pergunta central.
3. Diferenciar solução de equilíbrio, estabilidade de órbitas, estabilidade coletiva, formação espontânea e compatibilidade observacional.
4. Classificar resultados em: compatível no modelo, contrário no modelo, inconclusivo, ou não testado. Não converter proporções de varreduras em probabilidades de a teoria estar correta.
5. Preservar códigos, condições iniciais, resultados brutos, versões, referências e limitações. Quando possível, comparar com solução conhecida e repetir com resolução maior. Não editar retroativamente resultados históricos.
6. Não introduzir pressão negativa, força restauradora, isolamento perfeito, conversão integral, feedback ou transparência sem declarar a hipótese e testar seu efeito separadamente.
7. Caso a física conhecida produza horizonte persistente, colapso ou emissão incompatível com observações, registrar o resultado mesmo que contrarie o conceito. Uma teoria adicional só entra com equações, justificativa e previsões falsificáveis.

## 6. Próximo teste prioritário

Construir um modelo dinâmico de colapso de matéria com evolução da composição, balanço de energia e diagnóstico de aprisionamento, começando com controle esférico e preparando uma extensão rotativa. Comparar escalas de reação, compressão e escape para avaliar se a transformação proposta ocorre antes de formar superfícies aprisionadas. A etapa seguinte deve acompanhar o momento angular e, posteriormente, os campos e o transporte. Um modelo de zona única pode servir como triagem, desde que não seja apresentado como solução relativística autocoerente.

A implementação completa exigirá métodos de relatividade numérica e transporte de radiação; não foi executada nesta revisão. O objetivo permanece testar o MCGER, não fabricar uma configuração que o confirme.

## 7. Fontes internas do projeto

- `documentos/projeto_confinamento_energia_rotacional.pdf`, versão 1.0, sobretudo páginas 1–3 (origem, fundamentos e questão central).
- `README.md`, `rodadas.md` e relatórios `rodada_sustentacao_interna.md`, `rodada_anisotropia.md`, `rodada_cinetica.md`, `rodada_confinamento.md`.
- `codigos/`, `resultados/` e `exploracoes-nebula/`, preservados integralmente nesta revisão.

Este documento é a orientação de trabalho vigente; o README histórico continua válido como registro dos testes executados.

## Formulação do autor (12/12/2026)

Lucas esclareceu a imagem central: o horizonte de eventos pode existir; o
ponto é a **sobra de energia rotacionando fora do buraco**, que interagiria
com o horizonte e o transformaria em luz — o horizonte como interface ativa
vestida por uma camada rotativa externa que converte energia em radiação,
em vez de fronteira passiva. Variante a testar: horizonte + sobra rotativa
externa estável capaz de transformar a interface em fonte de luz, distinta
da variante sem horizonte testada nas rodadas anteriores.
