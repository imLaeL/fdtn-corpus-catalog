# fdtn-corpus-catalog

Catálogo de fontes do corpus do **Família Digital / Family Digital Trust Navigator (FDTN)**, recurso educacional com IA (RAG) para apoiar pais e responsáveis por adolescentes de 12 a 17 anos na proteção no ambiente digital e no uso responsável de inteligência artificial, no contexto brasileiro.

Este repositório **não** é o corpus em si nem a ferramenta. Ele guarda o inventário auditável das fontes candidatas ao corpus: o que cada fonte é, de onde vem, qual a licença, para quais perguntas do questionário de necessidades dos pais ela serve e por que foi incluída. É a base para a curadoria, para a avaliação de cobertura (Pacote A) e para a fundamentação do artigo Work-in-Progress do ISEC 2027 e do projeto de mestrado.

## Conteúdo

| Arquivo | O que é |
|---|---|
| `catalogo_fontes.csv` | Uma linha por fonte, com metadados, importância (essencial, importante ou complementar), perguntas do formulário relacionadas e justificativa de inclusão. |
| `schema_metadados.md` | Definição dos campos do catálogo e vocabulário controlado de temas. |
| `mapa_formulario_corpus.md` | Relação entre cada pergunta e opção do questionário de pais e responsáveis e os temas e fontes de cobertura do corpus, com as lacunas identificadas. |
| `tic_kids_online_brasil_2025_criancas_tabelas_xlsx_v1.0/` | Tabelas de resultados da TIC Kids Online Brasil 2025, unidade crianças e adolescentes (Cetic.br/NIC.br, CC BY 4.0). |
| `tic_kids_online_brasil_2025_pais_tabelas_xlsx_v1.0/` | Tabelas de resultados da TIC Kids Online Brasil 2025, unidade pais e responsáveis (Cetic.br/NIC.br, CC BY 4.0). |

## Princípio de seleção

O catálogo adota como critério de cobertura que cada tema abordado no questionário de pais e responsáveis tenha ao menos uma fonte correspondente no corpus, de modo que a base documental sustente respostas sobre todos os tópicos levantados, com citações verificáveis. Cada fonte catalogada indica as perguntas e opções do questionário às quais se relaciona. Temas sem fonte correspondente são registrados como lacunas em `mapa_formulario_corpus.md`, a serem supridas pela curadoria, e não por conhecimento geral do modelo de linguagem.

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

## Escopo deste repositório

Este repositório reúne o catálogo de fontes: esquema de metadados, inventário em CSV, mapa de cobertura do questionário e as tabelas da TIC Kids Online Brasil 2025. O conteúdo integral das fontes catalogadas não integra este repositório; sua eventual incorporação ao corpus depende de verificação de licença e de revisão humana, fonte a fonte.

A coluna `status_no_corpus` de `catalogo_fontes.csv` indica a situação de cada fonte em relação ao corpus: candidata a texto integral, restrita a metadados e resumo, representada pelas tabelas aqui arquivadas ou apenas catalogada, sem incorporação. Nada neste repositório afirma que a ferramenta esteja implementada, validada ou disponível ao público.
