# Mapa formulário → corpus do FDTN

Princípio orientador: **tudo o que foi mencionado no questionário de pais precisa estar no corpus**, para a IA explorar a base e responder a partir dela, com citações. Este mapa liga cada pergunta/opção do formulário real às fontes catalogadas em `catalogo_fontes.csv` e registra lacunas.

Formulário conferido em 2026-12-21: "Pesquisa sobre segurança online e inteligência artificial na vida de adolescentes", 10 perguntas numeradas, 48 respostas até essa data. Agregados citados aqui são apenas para priorização; nenhum dado individual entra no repositório.

> **Correção importante:** a Pergunta 8 **existe** no formulário real, como grade com duas linhas: (a) segurança online em geral e (b) uso de IA pelo adolescente, escala de 1 (muito difícil) a 5 (muito fácil). Ela não aparece em leituras que só olham perguntas simples, porque é um item de grade. Não é lacuna do formulário; é o indicador central de acesso ao conhecimento.

## P1 — Consentimento e elegibilidade (adulto, responsável por adolescente de 12 a 17)

- Corpus precisa: definição de adolescente e direitos (ECA, ECA Digital), privacidade e LGPD para explicar limites da ferramenta.
- Fontes: `br-lei-eca`, `br-lei-eca-digital`, `br-lei-lgpd`.
- Lacuna: texto de consentimento/ética da pesquisa não é fonte do corpus; é pendência do protocolo (Seção 26, item 1 da proposta).

## P2 — Faixa etária do responsável (18 a 65+)

- Corpus precisa: linguagem acessível para adultos de idades variadas, baixa conectividade, acessibilidade.
- Fontes: diretrizes COP para pais/educadores, cursos ITU Academy para pais, Cartilha CERT.br, UNICEF parentalidade digital.
- Lacuna: nenhuma fonte da lista trata especificamente de acessibilidade/leitura fácil para responsáveis mais velhos; registrar como requisito de interface, não de corpus.

## P3 — Faixa etária do adolescente (12–13, 14–15, 16–17)

- Corpus precisa: orientações adaptadas por faixa, com metadado `age_band` em toda fonte aplicável. É também a opção mais pedida na P9 (77% nas 48 respostas).
- Fontes: ECA/ECA Digital (definição legal), treinamentos COP da UIT por faixa, diretrizes COP, UNICEF, TIC Kids 2025 (faixas 9–17, com recortes), IEEE 2089 (adequação etária como processo).
- Lacuna: materiais da UIT usam faixas diferentes (9–12, 13–15, 16–18); registrar faixa original e correspondência no metadado, conforme decisão v3 da proposta.

## P4 — Confiança para orientar (plataformas, redes sociais, jogos, IA)

Agregado: 44% moderadamente confiantes; 23% pouco ou nada confiantes.

- Corpus precisa: guias práticos de mediação parental, conversa em família, regras e pacto familiar, por tema (redes sociais, jogos, IA).
- Fontes: diretrizes COP pais/educadores, cursos ITU Academy pais (introdutório e intermediário), UNICEF/Oxford parentalidade digital, Cartilha CERT.br, TIC Kids pais (mediação), literatura de mediação parental.
- Lacuna: jogos online aparecem na pergunta, mas nenhuma fonte da lista é específica de jogos; buscar fonte oficial/educativa sobre jogos na próxima rodada de curadoria.

## P5 — Familiaridade com IA generativa (respostas incorretas, imagens/vídeos sintéticos, privacidade, golpes, aprendizagem)

Agregado: 38% conhecem pouco ou nada.

- Corpus precisa: explicação acessível do que é IA generativa e de cada risco/oportunidade citado nos exemplos da pergunta.
- Fontes: Declaração Conjunta IA e Direitos da Criança, UNICEF Guidance on AI and Children, módulo de IA proposto (Seção 24, ainda não existe como fonte), IEEE 3462 (metadados), Cartilha CERT.br para golpes/privacidade.
- Lacuna: **nenhuma fonte em português da lista explica IA generativa para pais**; os cursos da UIT não tratam de IA e não estão em português. É a lacuna central que o FDTN propõe preencher; até lá, marcar respostas sobre IA como dependentes de tradução própria e revisão.

## P6 — Principais preocupações (até 3)

| Opção | % nas 48 respostas | 4Cs | Fontes que cobrem | Lacuna |
|---|---:|---|---|---|
| Exposição a conteúdo violento ou pornográfico | 85% | conteúdo | ECA, ECA Digital, diretrizes COP, curso pais intermediário, ANPD/MJSP | Canal brasileiro de denúncia precisa estar catalogado e verificado por pessoa |
| Contato com estranhos | 65% | contato | ECA, ECA Digital, diretrizes COP, cursos pais, TIC Kids | Idem, encaminhamento oficial |
| Tempo excessivo de tela | 58% | transversal | UNICEF/Oxford, diretrizes COP educadores, TIC Kids | Fonte brasileira oficial específica de tempo de tela não consta da lista |
| Golpes e uso indevido de dados pessoais | 48% | contrato/consumo | LGPD, Marco Civil, Cartilha CERT.br, Anatel | — |
| Imagens/vídeos falsos com IA | 35% | conduta/conteúdo | Declaração Conjunta, UNICEF IA, IEEE 3462 (metadados) | Sem guia prático em português para pais; lacuna de IA |
| IA fazendo tarefas escolares | 31% | transversal | UNICEF IA, módulo IA proposto | Sem fonte brasileira oficial sobre integridade acadêmica e IA na lista |
| Apego a assistentes/"amigos virtuais" de IA | 29% | contato/contrato | Declaração Conjunta (rec. 4f), UNICEF IA | Sem fonte prática em português; lacuna de IA |
| Desinformação | 21% | conteúdo | Cartilha CERT.br, diretrizes COP educadores, TIC Kids | — |
| Cyberbullying | 15% | conduta | ECA Digital, diretrizes COP, cursos pais/educadores, TIC Kids | Canal de denúncia/apoio brasileiro a catalogar |
| Outro (texto livre) | 1 resposta | transversal | — | Relato menciona autoestima, audiência e risco de suicídio por haters: exige política de encaminhamento para saúde mental com canais oficiais catalogados e verificados por especialistas; **não consta da lista de fontes da proposta** |

## P7 — Recursos já conhecidos

| Opção | % | Fonte primária que precisa estar no corpus |
|---|---:|---|
| ECA Digital | 54% | Lei 15.211/2025 + páginas ANPD e MJSP + Q&A oficial |
| Nenhum destes | 40% | Justifica a ferramenta: descoberta e explicação dos recursos |
| Escola/organização comunitária | 25% | **Lacuna:** nenhum material escolar/comunitário específico consta da lista; catalogar ao menos um recurso brasileiro de escola/comunidade na próxima rodada |
| Campanhas da Anatel | 10% | Página/notícia e consulta pública da Anatel catalogadas; verificar se há material educativo permanente além da campanha |
| UNICEF IA/parentalidade | 6% | Guidance on AI and Children + Parenting for the Digital Age |
| Cartilha CERT.br/NIC.br | 4% | Cartilha e fascículos |
| Materiais/cursos UIT (diretrizes, ITU Academy, Sango) | 2% | Diretrizes COP, seis cursos, treinamentos/Sango (metadados) |

## P8 — Facilidade de encontrar, compreender e aplicar orientação confiável

Grade com duas linhas. Agregados: (a) segurança online geral, 63% difícil ou muito difícil; (b) uso de IA, 65% difícil ou muito difícil.

- Corpus precisa: ser encontrável, compreensível e aplicável: metadados completos, linguagem simples, citações, listas práticas. É o requisito que justifica o desenho RAG inteiro.
- Fontes: todas as essenciais; em especial Q&A do ECA Digital e Cartilha CERT.br como modelos de linguagem acessível.
- Lacuna: medir facilidade exige avaliação com usuários (Pacote D), não só corpus.

## P9 — Tipos de apoio mais úteis (até 3)

| Opção | % | Implicação para o corpus |
|---|---:|---|
| Orientações por faixa etária | 77% | Metadado `age_band` obrigatório onde aplicável |
| Respostas curtas, linguagem simples | 56% | Fontes com trechos curtos e claros; Q&A e cartilhas priorizados |
| Vídeos curtos/explicações visuais | 52% | **Lacuna:** nenhuma fonte em vídeo consta da lista; catalogar vídeos oficiais curtos ou registrar como formato futuro |
| Atividades com o adolescente | 40% | Atividades STEM da Seção 10; treinamentos COP/Sango como referência |
| Listas práticas passo a passo | 31% | Cartilha CERT.br e cursos pais como base de checklists |
| Palestras/oficinas em escolas/comunidades | 31% | Formato de divulgação, não corpus; ligado à lacuna escola/comunidade da P7 |
| Links e resumos de leis/diretrizes oficiais | 29% | Núcleo jurídico oficial catalogado com resumos próprios |
| Não preciso de recursos adicionais | 2% | Registrar demanda residual; não orientar corpus |

## P10 — Interesse na ferramenta gratuita com IA, fontes e faixa etária

Agregado: 90% provavelmente ou certamente usariam.

- Corpus precisa: sustentar a promessa da pergunta: leis brasileiras, orientações oficiais, recursos confiáveis, links das fontes e adaptação por faixa etária. Qualquer tema prometido aqui sem fonte vira risco de alucinação.
- Fontes: núcleo essencial completo.

## Lacunas consolidadas (temas do formulário sem fonte suficiente)

1. IA generativa explicada para pais em português (P5, P6-deepfake, P6-tarefas, P6-apego).
2. Canais brasileiros oficiais de denúncia e apoio, incluindo saúde mental/autolesão (P6, opção Outro).
3. Jogos online (P4).
4. Tempo de tela com fonte brasileira oficial (P6).
5. Material de escola/organização comunitária (P7) e palestras/oficinas (P9).
6. Vídeos curtos oficiais (P9).
7. Integridade acadêmica e uso de IA em tarefas, fonte brasileira (P6).

## Fontes da lista sem ligação direta com o formulário

Mantidas por requisito do artigo, do White Paper ou do mestrado, não pelo questionário: normas e princípios IEEE, literatura de RAG/avaliação, workshop UIT 2027, CWG-COP, Princípios PoP, diretrizes COP para indústria, curso para empresas, página do ISEC. Classificadas em geral como importantes ou complementares no catálogo.
