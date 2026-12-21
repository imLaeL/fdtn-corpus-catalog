# Schema de metadados do catálogo de fontes do FDTN

Baseado na Seção 8 da proposta de pesquisa (modelo mínimo de metadados + campos adicionais v2). Cada linha de `catalogo_fontes.csv` é uma fonte candidata ao corpus.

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
| `perguntas_formulario_relacionadas` | lista separada por `;` | Perguntas/opções do questionário de pais que a fonte cobre (ex.: `P6-conteudo`, `P7-eca-digital`, `P9-faixa-etaria`). |
| `justificativa` | texto curto | Por que a fonte entra, ligada a pergunta do formulário ou requisito do artigo/mestrado. |
| `reviewer` | texto | Responsável pela revisão; vazio até revisão humana. |
| `review_date` | data | Data da revisão; vazio até revisão humana. |
| `content_hash` | texto | Hash do conteúdo quando tecnicamente adequado; vazio nesta fase de catálogo. |
| `extraction_quality` | texto | Qualidade de extração e observações; `nao_extraido` nesta fase. |

## Critério de importância

- **Essencial**: sem ela, alguma pergunta/opção do questionário fica sem fonte, ou é a fonte primária de um recurso citado nominalmente na Pergunta 7, ou é fundamento jurídico/institucional brasileiro indispensável.
- **Importante**: cobre tema do questionário com profundidade ou é referência internacional/técnica central do artigo, mas há outra fonte que cobre o básico.
- **Complementar**: contexto, evidência acadêmica, divulgação ou apoio ao White Paper/mestrado, sem ligação direta e indispensável com o questionário.

## Vocabulário controlado de temas (`topic_tags`)

Derivado dos 4Cs e dos temas da Declaração Conjunta sobre IA e Direitos da Criança:

`conteudo-violento-pornografico`, `contato-estranhos`, `aliciamento`, `cyberbullying`, `desinformacao`, `golpes`, `privacidade-dados`, `deepfake`, `apego-ia`, `ia-tarefas-escolares`, `tempo-tela`, `ia-generativa`, `alfabetizacao-ia`, `mediacao-parental`, `faixa-etaria`, `direitos-digitais`, `denuncia-apoio`, `verificacao-idade`, `seguranca-desde-concepcao`, `rag-avaliacao`, `educacao-stem`, `acesso-conhecimento`, `formatos-apoio`, `evidencia-pais`, `governanca`.

## Regras

- Fonte sem licença de redistribuição: guardar só metadados, link e resumo próprio.
- Tradução própria sempre marcada `traducao_propria` e como não oficial.
- Não inventar data, licença ou vigência: usar `a verificar` e registrar em pendências.
- Nenhum dado pessoal nem resposta individual do questionário entra neste repositório; só agregados, quando necessário.
