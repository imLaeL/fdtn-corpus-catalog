# fdtn-corpus-catalog

Catálogo de fontes do corpus do **Família Digital / Family Digital
Trust Navigator (FDTN)**, recurso educacional com IA (RAG) para
apoiar pais e responsáveis por adolescentes de 12 a 17 anos na
proteção no ambiente digital e no uso responsável de inteligência
artificial, no contexto brasileiro.

Este repositório não é o corpus em si nem a ferramenta. Ele guarda o
inventário auditável das fontes candidatas ao corpus: o que cada
fonte é, de onde vem, qual a licença, para quais temas do
questionário de necessidades das famílias ela serve e por que foi
incluída. É a base para a curadoria, para a avaliação de cobertura
do corpus e para a fundamentação científica do projeto.

## O que há aqui

O coração do repositório é `catalogo_fontes.csv`, com uma linha por
fonte e os metadados descritos em
[`schema_metadados.md`](schema_metadados.md). A mesma estrutura
existe em formato legível por máquina em
[`schema/document.schema.json`](schema/document.schema.json),
acompanhada dos vocabulários controlados em
[`schema/controlled-vocabularies.json`](schema/controlled-vocabularies.json).

Ao redor do catálogo ficam os documentos que explicam como ele é
organizado. A pasta [`taxonomy/`](taxonomy/topics.md) descreve os
temas, as categorias de risco dos 4Cs e as faixas etárias adotadas.
A pasta [`policies/`](policies/source-inclusion-policy.md) reúne os
critérios de inclusão e exclusão de fontes e as regras de
licenciamento, revisão e atualização. Mudanças entre versões ficam
no [`CHANGELOG.md`](CHANGELOG.md).

As tabelas da TIC Kids Online Brasil 2025, unidades de crianças e
adolescentes e de pais e responsáveis (Cetic.br/NIC.br), estão
arquivadas nas pastas
`tic_kids_online_brasil_2025_criancas_tabelas_xlsx_v1.0/` e
`tic_kids_online_brasil_2025_pais_tabelas_xlsx_v1.0/`, como linha de
base nacional para a pesquisa.

## Critério de cobertura

O catálogo adota como critério que cada tema abordado no
questionário de pais e responsáveis tenha ao menos uma fonte
correspondente no corpus, de modo que a base documental sustente
respostas sobre todos os tópicos levantados, com citações
verificáveis. Cada fonte indica as perguntas e opções às quais se
relaciona e a sua finalidade no projeto: o campo `finalidade`
separa as fontes destinadas a sustentar respostas às famílias
(`corpus_usuario`) das fontes de embasamento do desenho, da
curadoria e da avaliação (`fundamentacao`). Tema sem fonte
correspondente é registrado como lacuna de cobertura, a ser
suprida pela curadoria, e não por conhecimento geral do modelo
de linguagem.

## Direitos autorais

Este catálogo guarda metadados, links e resumos próprios. Textos
integrais de terceiros não são redistribuídos quando a licença não
permite; das normas IEEE, por exemplo, constam apenas metadados e
resumos, nunca o texto normativo. Material sob licença Creative
Commons é tratado conforme os termos de cada variante, com
atribuição e, no caso de tradução própria, identificação como não
oficial. Legislação brasileira é citada a partir da fonte oficial,
com data de verificação e situação de vigência registradas por
linha. Os detalhes estão na
[política de licenciamento](policies/licensing-policy.md).

Os dados e documentos originais deste repositório são
disponibilizados sob CC BY 4.0, nos termos do arquivo
[`LICENSE`](LICENSE), que também delimita o que essa licença não
cobre: as fontes catalogadas mantêm as licenças próprias.

## Atualização do catálogo

Fonte nova entra como linha nova em `catalogo_fontes.csv`, com
justificativa ligada a um tema do questionário ou a um requisito
científico do projeto, e passa pelos critérios das políticas de
inclusão e revisão. A data da coluna `last_checked` é atualizada a
cada verificação de endereço, versão e vigência. Fonte substituída
ou revogada não é apagada: a situação muda em `version_or_status`,
para manter a rastreabilidade da curadoria. Conteúdo jurídico ou
sensível só é incorporado ao corpus após revisão humana
qualificada.

## Escopo e aviso

Este repositório reúne o catálogo de fontes e sua documentação de
curadoria. O conteúdo integral das fontes catalogadas não integra
este repositório; sua eventual incorporação ao corpus depende de
verificação de licença e de revisão humana, fonte a fonte. A
coluna `status_no_corpus` indica a situação de cada fonte nesse
percurso. Nada aqui afirma que a ferramenta esteja implementada,
validada ou disponível ao público.

Recurso educacional e de pesquisa. Não é aconselhamento jurídico,
clínico ou emergencial, nem substitui pais, escolas, instituições
públicas ou especialistas. Em situações de risco, os canais
oficiais de denúncia e apoio devem ser os indicados pelas fontes
oficiais catalogadas e verificados por pessoas qualificadas.
