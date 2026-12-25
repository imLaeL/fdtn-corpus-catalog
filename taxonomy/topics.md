# Temas do catálogo

Os temas abaixo são o vocabulário usado na coluna `topic_tags` de
`catalogo_fontes.csv`. Uma fonte pode receber vários temas, e a
atribuição procura refletir o assunto central do material, não tudo
o que ele menciona de passagem. A lista nasceu das preocupações
levantadas no questionário de pais e responsáveis e dos referenciais
internacionais de proteção de crianças no ambiente digital; por
isso mistura riscos concretos, como golpes e contato com estranhos,
com temas de desenho do sistema, como segurança desde a concepção.

A versão legível por máquina deste vocabulário, com rótulos e
definições curtas, está em `schema/controlled-vocabularies.json`.
Termos novos só entram quando uma fonte relevante não couber nos
existentes, e a inclusão fica registrada no histórico de versões.
Termo em uso não é renomeado: se o sentido mudar, cria-se um termo
novo e o antigo é aposentado, para não quebrar registros anteriores.

## Riscos e preocupações das famílias

`conteudo-violento-pornografico`, `contato-estranhos`,
`aliciamento`, `cyberbullying`, `desinformacao`, `golpes`,
`privacidade-dados` e `tempo-tela` cobrem preocupações
contempladas no questionário de pais e responsáveis. São temas
de fonte prática: o que os pais encontram em cartilhas, orientações oficiais e diretrizes de
proteção online. `apostas` complementa esse grupo: não corresponde a
uma opção do questionário e entra a partir de evidência nacional e
de orientação pública sobre a exposição de crianças e adolescentes a
jogos de apostas.

## Inteligência artificial

`ia-generativa` marca fontes que tratam do funcionamento e dos
riscos desses sistemas. Ao redor dele ficam temas mais específicos:
`deepfake`, para mídia sintética; `apego-ia`, para vínculo
emocional com assistentes e companheiros de IA;
`ia-tarefas-escolares`, para o uso em atividades escolares; e
`alfabetizacao-ia`, para a compreensão crítica dessas ferramentas
por pais, educadores e adolescentes. O campo `ai_specific` do
catálogo complementa essa marcação, indicando se a fonte trata
explicitamente de IA.

## Família, escola e aprendizagem

`mediacao-parental` reúne estratégias de acompanhamento e diálogo
em casa. `faixa-etaria` indica fontes em que a adequação por idade
é parte central do conteúdo, em diálogo com o campo `age_band`.
`educacao-stem` e `formatos-apoio` tratam, respectivamente, de
atividades de aprendizagem e dos formatos em que a orientação chega
às famílias, como listas práticas, vídeos curtos e oficinas.
`evidencia-pais` marca estudos e levantamentos sobre o que pais e
responsáveis sabem, temem e fazem.

## Direitos, instituições e desenho do sistema

`direitos-digitais`, `denuncia-apoio`, `verificacao-idade`,
`seguranca-desde-concepcao`, `acesso-conhecimento` e `governanca`
cobrem o lado normativo e institucional: legislação, canais
oficiais de proteção, aferição de idade, responsabilidade de
plataformas e a facilidade de encontrar orientação confiável.
`rag-avaliacao`, por fim, é o tema das fontes metodológicas sobre
sistemas de resposta baseados em documentos e sua avaliação; são
referências do desenho da ferramenta, não material de orientação
para famílias.
