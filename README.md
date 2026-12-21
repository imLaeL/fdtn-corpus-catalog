# fdtn-corpus-catalog

Catálogo de fontes do corpus do **Família Digital / Family Digital Trust Navigator (FDTN)**, recurso educacional com IA (RAG) para apoiar pais e responsáveis por adolescentes de 12 a 17 anos na proteção no ambiente digital e no uso responsável de inteligência artificial, no contexto brasileiro.

Este repositório **não** é o corpus em si nem a ferramenta. Ele guarda o inventário auditável das fontes candidatas ao corpus: o que cada fonte é, de onde vem, qual a licença, para quais perguntas do questionário de necessidades dos pais ela serve e por que foi incluída. É a base para a curadoria, para a avaliação de cobertura (Pacote A) e para a fundamentação do artigo Work-in-Progress do ISEC 2027 e do projeto de mestrado.

## Conteúdo

| Arquivo | O que é |
|---|---|
| `catalogo_fontes.csv` | Uma linha por fonte, com metadados, importância (essencial, importante ou complementar), perguntas do formulário relacionadas e justificativa de inclusão. |
| `schema_metadados.md` | Definição dos campos do catálogo e vocabulário controlado de temas. |
| `mapa_formulario_corpus.md` | Ligação entre cada pergunta/opção do questionário de pais e os temas/fontes que o corpus precisa cobrir, com lacunas identificadas. |
| `tic_kids_online_brasil_2025_criancas_tabelas_xlsx_v1.0/` | Tabelas de resultados da TIC Kids Online Brasil 2025, unidade crianças e adolescentes (Cetic.br/NIC.br, CC BY 4.0). |
| `tic_kids_online_brasil_2025_pais_tabelas_xlsx_v1.0/` | Tabelas de resultados da TIC Kids Online Brasil 2025, unidade pais e responsáveis (Cetic.br/NIC.br, CC BY 4.0). |

## Princípio de seleção

Seguindo a orientação da pesquisa: **tudo o que foi mencionado no questionário de pais precisa estar no corpus**, para a IA conseguir explorar a base e responder a partir dela. Cada fonte do catálogo indica quais perguntas/opções do formulário ela cobre. Temas do questionário sem fonte correspondente são registrados como lacunas em `mapa_formulario_corpus.md`, não preenchidos com conhecimento geral do modelo.

## Direitos autorais e redistribuição

- Este catálogo guarda **metadados, links e resumos próprios**. PDFs e textos integrais de terceiros **não** são redistribuídos aqui quando a licença não permite.
- Normas IEEE (família 2089, 3462): apenas metadados e resumos próprios, nunca o texto integral.
- Materiais sob CC BY 4.0 (por exemplo, cursos da ITU Academy e tabelas da TIC Kids) podem ser reutilizados com atribuição e indicação das alterações; traduções próprias são identificadas como não oficiais.
- Legislação brasileira é citada a partir da fonte oficial (Planalto), com data de verificação e situação de vigência registradas por linha.

## Licença

Os dados e documentos originais deste repositório (catálogo, schema e mapa) são disponibilizados sob **CC BY 4.0**, salvo indicação contrária em cada fonte catalogada, cuja licença própria prevalece.

## Como contribuir / atualizar

1. Nova fonte entra como linha nova em `catalogo_fontes.csv`, com justificativa ligada a uma pergunta do formulário ou a um requisito do artigo/mestrado.
2. Atualizar `last_checked` a cada verificação de URL, versão e vigência.
3. Fonte substituída ou revogada não é apagada: muda `version_or_status`, para manter rastreabilidade.
4. Conteúdo jurídico ou sensível só entra no corpus após revisão humana qualificada.

## Aviso

Recurso educacional e de pesquisa. Não é aconselhamento jurídico, clínico ou emergencial, nem substitui pais, escolas, instituições públicas ou especialistas. Em situações de risco, os canais oficiais de denúncia e apoio devem ser os indicados pelas fontes oficiais catalogadas e verificados por pessoas.

## Etapa futura: conteúdo das fontes

Conforme a Seção 25 da proposta de pesquisa, este repositório publica nesta fase apenas o catálogo: esquema de metadados, inventário CSV e mapa formulário-corpus, além das tabelas da TIC Kids já presentes. O conteúdo integral das fontes (corpus em si) é etapa posterior do projeto, ainda não publicada aqui.

A coluna `arquivo_local` de `catalogo_fontes.csv` registra apenas a referência da preparação local de revisão das fontes essenciais; ela não indica arquivos presentes neste repositório. A publicação de qualquer documento integral depende de decisão dos responsáveis pela pesquisa e de verificação de licença e revisão humana, fonte a fonte. Nada neste repositório afirma que a ferramenta esteja implementada, validada ou disponível ao público.
