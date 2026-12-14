# MCGER — registro de rodadas de testes

Fluxo combinado em 11/12/2026: Lucas envia uma rodada (gerada com outra IA),
NEBULA reexecuta os scripts, confere contra os resultados registrados, integra
ao projeto consolidado, atualiza o README e devolve o pacote com um veredito
honesto — inclusive quando o resultado enfraquece a hipótese.

| Rodada | Data | Conteúdo | Veredito |
|---|---|---|---|
| 1.0 original | 11/12/2026 | TOV, desvio de raios, camada de fótons, escape, Kerr, Hayward, Hawking, balanço energético | Reproduziu; C máximo 0,541; camada instável sem força artificial |
| Magnética | 11/12/2026 | Métrica regular com rotação, Blandford–Znajek, varredura acoplada, emissão, integrado com pares | Reproduziu; emissão tem sinal anti-estabilizador; sem feedback imposto, zero casos estáveis em faixas moderadas |
| NEBULA complementar | 11/12/2026 | Sombra aparente, campo de equipartição, tempo de instabilidade, rigidez crítica, luminosidade de superfície | Sombra igual à de BH se C ≳ 0,85; campo externo não estabiliza; superfície exige isolamento extremo |
| Sustentação interna | 11/12/2026 | Camada fina causal exata, campo isotrópico congelado | Reproduziu; limite causal C = 0,8437 para camada fina; campo isotrópico não aumenta rigidez |
| NEBULA volume finito | 11/12/2026 | TOV esférico com EOS 3D fótons+pares, sem termo de confinamento B | Gás puro não forma objeto de raio finito: pressão não zera, massa cresce com r, C(r) satura abaixo de ~0,49. Confinamento/camada/anisotropia/rotação são indispensáveis, não opcionais |
| Anisotropia efetiva | 12/12/2026 | TOV anisotrópico, 240 configurações com/sem B | Reproduziu; sem B nenhum raio finito; com B C máximo 0,77284; anisotropia imposta, estabilidade não demonstrada |
| NEBULA anisotropia estendida | 12/12/2026 | Varredura A=0,99–1,3, B fino | C>=0,85 só com A>=1,2; custo: p_t/rho encosta no limite cinético 0,5 e traço/rho encosta ou viola 1. Equilíbrio prescrito, não mecanismo |
| Cinética Einstein–Vlasov | 12/12/2026 | Distribuição orbital de fótons, sem B, 138 configurações | Reproduziu; 90 camadas finitas, 70 com C>=0,85, máximo 0,88886 (espessura 0,014%); população assumida, estabilidade não testada |
| NEBULA análise cinética | 12/12/2026 | Sensibilidade em alpha/espessura a partir do CSV | C>=0,85 já com alpha>=316 e espessura até 16%; ajuste fino extremo só perto de 8/9 |
| NEBULA anéis de luz | 12/12/2026 | Extremos de h=mu-ln x nas 90 camadas cinéticas | 90/90 com anel de luz estável interior (C>=0,85: a 62–69% da espessura, poço Δh≈0,25–0,26, período ≈42M); aprisionamento que sustenta a camada é o foco clássico de instabilidade não linear — próximo teste: taxas γγ vs acúmulo |
| Diretriz central + confinamento orbital | 12/12/2026 | Reenquadramento H1–H7, começar pela formação; confinamento em 28 camadas | Reproduziu; 28/28 mínimo interno, escape após isotropização hipotética 36–43%; diretriz vigente: não maximizar compactação de estrutura preformada |
| NEBULA colapso zona única | 12/12/2026 | Triagem de escalas H1/H4/H7 ao longo de compressão prescrita | Energias de pares surgem muito antes do aprisionamento na estimativa virial; temperatura de radiação cruza limiar conforme massa. Triagem, não simulação |
| Registro público Zenodo | 12/12/2026 | Publicação v1 do pacote consolidado | DOI 10.5281/zenodo.25111397; registro https://zenodo.org/records/25111397; DOI de todas as versões 10.5281/zenodo.25111396 |
| ORCID | 12/12/2026 | Conta criada e obra Zenodo vinculada | ORCID iD 0009-0006-1314-809X, Works (1) público |
| NEBULA sobra rotativa | 12/12/2026 | Nova formulação do autor: horizonte + sobra externa que o veste e transforma em luz; orçamento de J no ISCO (a*=0/0,9/0,998), energia da camada fótons–ISCO vs L de Sgr A*/M87*, tempo de vida sem reposição | Compatível no orçamento (66–96% do J de longe fica fora; ε·f~10⁻²² basta p/ Sgr A*); contrário p/ camada kepleriana persistente entre fótons e ISCO (é plunge, esvazia em ~10¹–10² M); conversão γγ vs tempo de queda é o próximo teste |
| NEBULA pares vs plunge | 12/12/2026 | Taxa γγ→e⁺e⁻ durante a queda da sobra, suposições favoráveis à hipótese (100% de L em 511 keV, σ=0,1σ_T, frontal); Sgr A*, M87*, BH estelar | Contrário nas condições observadas: t_reação/t_plunge ~4×10⁵ (Sgr A*) e ~6×10² (M87*) mesmo no limite favorável; razão independe da massa, exige λ_MeV≈7×10⁻⁴ p/ competir — canal só funciona perto de Eddington; brecha restante é reservatório MeV confinado sem escapar (~10⁻¹⁸ Mc², confinamento não demonstrado) |
