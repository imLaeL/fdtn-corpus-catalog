# Schema de metadados do catálogo de fontes do FDTN

Modelo de metadados adotado pelo projeto para a descrição das fontes candidatas ao corpus. Cada linha de `catalogo_fontes.csv` corresponde a uma fonte.

## Campos

| Campo | Tipo | Descrição |
|---|---|---|
| `document_id` | texto estável | Identificador único e estável, prefixo por coleção (ex.: `br-lei-`, `uit-`, `unicef-`, `ieee-`, `acad-`, `cetic-`). Nunca reutilizar após remoção. |
| `title` | texto | Título oficial do documento ou página. |
| `issuing_organization` | texto | Instituição emissora. |
| `source_url` | URL | Endereço original verificado. |
| `source_type` | vocabulário | `lei`, `decreto`, `regulamento`, `orientacao_oficial`, `diretriz`, `policy_brief`, `declaracao`, `curso`, `material_educativo`, `pesquisa`, `base_de_dados`, `norma_tecnica`, `artigo_academico`, `pagina_institucional`, `evento`. |
| `jurisdiction` | vocabulário | `Brasil`, `internacional`, ou outra quando pertinente. |
| `topic_tags` | lista separada por `;` | Temas do vocabulário controlado abaixo. |
| `audience` | lista separada por `;` | `pais`, `educadores`, `adolescentes`, `publico_geral`, `profissionais`, `formuladores`, `industria`. |
| `age_band` | texto | Faixa etária indicada pelo próprio material, quando houver (ex.: `12-13;14-15;16-17`, `9-17`). Vazio se não indicar. |
| `publication_date` | data ou ano | Data de publicação conhecida; `a verificar` se não confirmada. |
| `last_checked` | data | Última verificação de URL/versão/vigência (AAAA-MM-DD). |
| `version_or_status` | vocabulário | `vigente`, `ativo`, `publicado`, `em_desenvolvimento`, `substituido`, `revogado`, `desconhecido`, com nota quando necessário. |
| `language` | lista separada por `;` | Idiomas disponíveis na fonte (`pt`, `en`, `es`, `fr`). |
| `license_or_reuse_terms` | texto | Licença ou condições de reutilização; registrar explicitamente quando só metadados/links podem ser guardados. |
| `risk_4c` | vocabulário | Categoria de risco 4Cs: `conteudo`, `contato`, `conduta`, `contrato_consumo`, `transversal`. |
| `ai_specific` | `sim`/`nao` | Se o documento trata explicitamente de IA. |
| `crc_reference` | texto | Dispositivo da Convenção sobre os Direitos da Criança ou do Comentário Geral nº 25 relacionado, quando houver. |
| `translation_status` | vocabulário | `original`, `traducao_oficial`, `traducao_propria`. |
| `attribution_note` | texto | Atribuição exigida pela licença e descrição de alterações, quando aplicável. |
| `importancia` | vocabulário | `essencial`, `importante` ou `complementar`, segundo o critério abaixo. |
| `finalidade` | vocabulário | `corpus_usuario` ou `fundamentacao`, segundo o critério abaixo. |
| `perguntas_formulario_relacionadas` | lista separada por `;` | Perguntas/opções do questionário de pais que a fonte cobre (ex.: `P6-conteudo`, `P7-eca-digital`, `P9-faixa-etaria`). |
| `justificativa` | texto curto | Por que a fonte entra, ligada a pergunta do formulário ou requisito do artigo/mestrado. |
| `reviewer` | texto | Responsável pela revisão humana da fonte; preenchido após a revisão. |
| `review_date` | data | Data da revisão humana; preenchida após a revisão. |
| `content_hash` | texto | Hash do conteúdo, quando tecnicamente adequado e após a incorporação ao corpus. |
| `extraction_quality` | texto | Qualidade de extração e observações; `nao_extraido` enquanto o texto não for incorporado ao corpus. |
| `status_no_corpus` | vocabulário | Situação da fonte em relação ao corpus: `candidato_texto_integral`, `somente_metadados_e_resumo`, `tabelas_no_repositorio` ou `catalogado_sem_incorporacao`. |

## Critério de finalidade

- **Corpus do usuário** (`corpus_usuario`): fonte dirigida a pais e responsáveis, ou de orientação prática e jurídica aplicável às famílias, destinada a sustentar respostas ao usuário final. A incorporação efetiva continua dependendo de verificação de licença e de revisão humana, registradas em `status_no_corpus`.
- **Fundamentação** (`fundamentacao`): norma, literatura, evidência, marco institucional ou referência metodológica que embasa o desenho, a curadoria, a avaliação ou a escrita científica do projeto, sem destinação direta a respostas às famílias. Fontes dirigidas primariamente a formuladores, indústria, profissionais ou educadores entram nesta categoria, ainda que tratem de temas relevantes para as famílias.

## Critério de importância

- **Essencial**: sem ela, alguma pergunta/opção do questionário fica sem fonte, ou é a fonte primária de um recurso citado nominalmente na Pergunta 7, ou é fundamento jurídico/institucional brasileiro indispensável.
- **Importante**: cobre tema do questionário com profundidade ou é referência internacional/técnica central do artigo, mas há outra fonte que cobre o básico.
- **Complementar**: contexto, evidência acadêmica, divulgação ou apoio ao White Paper/mestrado, sem ligação direta e indispensável com o questionário.

## Vocabulário controlado de temas (`topic_tags`)

Derivado dos 4Cs e dos temas da Declaração Conjunta sobre IA e Direitos da Criança:

`conteudo-violento-pornografico`, `contato-estranhos`, `aliciamento`, `cyberbullying`, `desinformacao`, `golpes`, `privacidade-dados`, `deepfake`, `apego-ia`, `ia-tarefas-escolares`, `tempo-tela`, `apostas`, `ia-generativa`, `alfabetizacao-ia`, `mediacao-parental`, `faixa-etaria`, `direitos-digitais`, `denuncia-apoio`, `verificacao-idade`, `seguranca-desde-concepcao`, `rag-avaliacao`, `educacao-stem`, `acesso-conhecimento`, `formatos-apoio`, `evidencia-pais`, `governanca`.

## Regras

- Fonte sem licença de redistribuição: guardar só metadados, link e resumo próprio.
- Tradução própria sempre marcada `traducao_propria` e como não oficial.
- Datas, licenças e vigência não confirmadas são registradas como `a verificar`, sem preenchimento por inferência.
- Nenhum dado pessoal, resposta individual ou resultado do questionário entra neste repositório antes da submissão do artigo.
