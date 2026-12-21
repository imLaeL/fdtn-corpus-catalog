# Mapa formulário → corpus do FDTN

Este mapa relaciona cada pergunta e opção do questionário de pais e responsáveis às fontes catalogadas em `catalogo_fontes.csv`, segundo o critério de cobertura adotado pelo projeto: cada tema abordado no questionário deve ter ao menos uma fonte correspondente no corpus, de modo que as respostas do sistema tenham lastro documental e citações verificáveis. Temas sem fonte correspondente são registrados como lacunas de curadoria.

O questionário, intitulado "Pesquisa sobre segurança online e inteligência artificial na vida de adolescentes", reúne 10 perguntas numeradas. Os percentuais citados correspondem às 48 respostas registradas até 21 de dezembro de 2026 e são utilizados apenas como critério de priorização temática; nenhum dado individual integra este repositório.

> **Nota metodológica:** a Pergunta 8 é um item de grade com duas linhas, (a) segurança online em geral e (b) uso de IA pelo adolescente, em escala de 1 (muito difícil) a 5 (muito fácil). Trata-se do indicador central de acesso ao conhecimento investigado pela pesquisa.

## P1 — Consentimento e elegibilidade (adulto, responsável por adolescente de 12 a 17)

- Cobertura requerida: definição de adolescente e direitos (ECA, ECA Digital), privacidade e LGPD para explicar limites da ferramenta.
- Fontes: `br-lei-eca`, `br-lei-eca-digital`, `br-lei-lgpd`.
- Observação: o texto de consentimento e o enquadramento ético pertencem ao protocolo da pesquisa, não ao corpus documental.

## P2 — Faixa etária do responsável (18 a 65+)

- Cobertura requerida: linguagem acessível para adultos de idades variadas, baixa conectividade, acessibilidade.
- Fontes: diretrizes COP para pais/educadores, cursos ITU Academy para pais, Cartilha CERT.br, UNICEF parentalidade digital.
- Lacuna: nenhuma fonte catalogada trata especificamente de acessibilidade e leitura fácil para responsáveis mais velhos; trata-se de requisito de interface, e não de corpus.

## P3 — Faixa etária do adolescente (12–13, 14–15, 16–17)

- Cobertura requerida: orientações adaptadas por faixa, com metadado `age_band` em toda fonte aplicável. É também a opção mais pedida na P9 (77% nas 48 respostas).
- Fontes: ECA/ECA Digital (definição legal), treinamentos COP da UIT por faixa, diretrizes COP, UNICEF, TIC Kids 2025 (faixas 9–17, com recortes), IEEE 2089 (adequação etária como processo).
- Lacuna: materiais da UIT adotam faixas distintas (9–12, 13–15, 16–18); o metadado registra a faixa original de cada fonte e sua correspondência com as faixas do projeto.

## P4 — Confiança para orientar (plataformas, redes sociais, jogos, IA)

Agregado: 44% moderadamente confiantes; 23% pouco ou nada confiantes.

- Cobertura requerida: guias práticos de mediação parental, conversa em família, regras e pacto familiar, por tema (redes sociais, jogos, IA).
- Fontes: diretrizes COP pais/educadores, cursos ITU Academy pais (introdutório e intermediário), UNICEF/Oxford parentalidade digital, Cartilha CERT.br, TIC Kids pais (mediação), literatura de mediação parental.
- Lacuna: jogos online constam da pergunta, mas nenhuma fonte catalogada trata especificamente do tema; a cobertura requer a inclusão de fonte oficial ou educativa sobre jogos.

## P5 — Familiaridade com IA generativa (respostas incorretas, imagens/vídeos sintéticos, privacidade, golpes, aprendizagem)

Agregado: 38% conhecem pouco ou nada.

- Cobertura requerida: explicação acessível do que é IA generativa e de cada risco/oportunidade citado nos exemplos da pergunta.
- Fontes: Declaração Conjunta IA e Direitos da Criança, UNICEF Guidance on AI and Children, módulo de IA previsto no desenho do projeto, ainda sem fonte correspondente, IEEE 3462 (metadados), Cartilha CERT.br para golpes/privacidade.
- Lacuna: **nenhuma fonte catalogada em português explica IA generativa para pais e responsáveis**; os cursos da UIT não tratam de IA generativa nem estão disponíveis em português. É a lacuna central a que o FDTN se propõe responder; enquanto persistir, o tratamento do tema depende de tradução própria e revisão humana.

## P6 — Principais preocupações (até 3)

| Opção | % nas 48 respostas | 4Cs | Fontes que cobrem | Lacuna |
|---|---:|---|---|---|
| Exposição a conteúdo violento ou pornográfico | 85% | conteúdo | ECA, ECA Digital, diretrizes COP, curso pais intermediário, ANPD/MJSP | Canal brasileiro de denúncia requer catalogação e verificação humana |
| Contato com estranhos | 65% | contato | ECA, ECA Digital, diretrizes COP, cursos pais, TIC Kids | Idem, encaminhamento oficial |
| Tempo excessivo de tela | 58% | transversal | UNICEF/Oxford, diretrizes COP educadores, TIC Kids | Fonte brasileira oficial específica sobre tempo de tela não consta do catálogo |
| Golpes e uso indevido de dados pessoais | 48% | contrato/consumo | LGPD, Marco Civil, Cartilha CERT.br, Anatel | — |
| Imagens/vídeos falsos com IA | 35% | conduta/conteúdo | Declaração Conjunta, UNICEF IA, IEEE 3462 (metadados) | Sem guia prático em português para pais; lacuna de IA |
| IA fazendo tarefas escolares | 31% | transversal | UNICEF IA, módulo IA proposto | Sem fonte brasileira oficial catalogada sobre integridade acadêmica e IA |
| Apego a assistentes/"amigos virtuais" de IA | 29% | contato/contrato | Declaração Conjunta (rec. 4f), UNICEF IA | Sem fonte prática em português; lacuna de IA |
| Desinformação | 21% | conteúdo | Cartilha CERT.br, diretrizes COP educadores, TIC Kids | — |
| Cyberbullying | 15% | conduta | ECA Digital, diretrizes COP, cursos pais/educadores, TIC Kids | Canal brasileiro de denúncia e apoio requer catalogação |
| Outro (texto livre) | 1 resposta | transversal | — | Relato menciona autoestima, audiência e risco de suicídio por haters: exige política de encaminhamento para saúde mental, com canais oficiais catalogados e verificados por especialistas; **tais canais ainda não constam do conjunto de fontes catalogadas** |

## P7 — Recursos já conhecidos

| Opção | % | Fonte primária correspondente no catálogo |
|---|---:|---|
| ECA Digital | 54% | Lei 15.211/2025 + páginas ANPD e MJSP + Q&A oficial |
| Nenhum destes | 40% | Justifica a ferramenta: descoberta e explicação dos recursos |
| Escola/organização comunitária | 25% | **Lacuna:** nenhum material escolar ou comunitário específico consta do catálogo; a cobertura requer a catalogação de ao menos um recurso brasileiro de escola ou comunidade |
| Campanhas da Anatel | 10% | Página institucional e consulta pública da Anatel catalogadas; a existência de material educativo permanente, além de campanhas, requer verificação |
| UNICEF IA/parentalidade | 6% | Guidance on AI and Children + Parenting for the Digital Age |
| Cartilha CERT.br/NIC.br | 4% | Cartilha e fascículos |
| Materiais/cursos UIT (diretrizes, ITU Academy, Sango) | 2% | Diretrizes COP, seis cursos, treinamentos/Sango (metadados) |

## P8 — Facilidade de encontrar, compreender e aplicar orientação confiável

Grade com duas linhas. Agregados: (a) segurança online geral, 63% difícil ou muito difícil; (b) uso de IA, 65% difícil ou muito difícil.

- Cobertura requerida: ser encontrável, compreensível e aplicável: metadados completos, linguagem simples, citações, listas práticas. É o requisito que justifica o desenho RAG inteiro.
- Fontes: todas as essenciais; em especial Q&A do ECA Digital e Cartilha CERT.br como modelos de linguagem acessível.
- Lacuna: medir facilidade exige avaliação com usuários (Pacote D), não só corpus.

## P9 — Tipos de apoio mais úteis (até 3)

| Opção | % | Implicação para o corpus |
|---|---:|---|
| Orientações por faixa etária | 77% | Metadado `age_band` obrigatório onde aplicável |
| Respostas curtas, linguagem simples | 56% | Fontes com trechos curtos e claros; Q&A e cartilhas priorizados |
| Vídeos curtos/explicações visuais | 52% | **Lacuna:** nenhuma fonte em vídeo consta do catálogo; a cobertura requer a catalogação de vídeos oficiais curtos ou o registro do formato como etapa posterior |
| Atividades com o adolescente | 40% | Atividades de educação STEM previstas no projeto; treinamentos COP/Sango como referência |
| Listas práticas passo a passo | 31% | Cartilha CERT.br e cursos pais como base de checklists |
| Palestras/oficinas em escolas/comunidades | 31% | Formato de divulgação, não corpus; ligado à lacuna escola/comunidade da P7 |
| Links e resumos de leis/diretrizes oficiais | 29% | Núcleo jurídico oficial catalogado com resumos próprios |
| Não preciso de recursos adicionais | 2% | Registrar demanda residual; não orientar corpus |

## P10 — Interesse na ferramenta gratuita com IA, fontes e faixa etária

Agregado: 90% provavelmente ou certamente usariam.

- Cobertura requerida: sustentar os elementos descritos na pergunta, leis brasileiras, orientações oficiais, recursos confiáveis, links das fontes e adaptação por faixa etária. Temas sem fonte correspondente representam risco de respostas sem lastro documental.
- Fontes: núcleo essencial completo.

## Lacunas consolidadas de cobertura

1. IA generativa explicada para pais em português (P5, P6-deepfake, P6-tarefas, P6-apego).
2. Canais brasileiros oficiais de denúncia e apoio, incluindo saúde mental/autolesão (P6, opção Outro).
3. Jogos online (P4).
4. Tempo de tela com fonte brasileira oficial (P6).
5. Material de escola/organização comunitária (P7) e palestras/oficinas (P9).
6. Vídeos curtos oficiais (P9).
7. Integridade acadêmica e uso de IA em tarefas, fonte brasileira (P6).

## Fontes catalogadas sem ligação direta com o questionário

Incluídas por sua relevância para o artigo, para o White Paper ou para o projeto de mestrado, e não por correspondência direta com o questionário: normas e princípios IEEE, literatura de RAG/avaliação, workshop UIT 2027, CWG-COP, Princípios PoP, diretrizes COP para indústria, curso para empresas, página do ISEC. Classificadas em geral como importantes ou complementares no catálogo.
