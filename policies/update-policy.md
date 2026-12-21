# Política de atualização

Fonte catalogada envelhece. Lei é regulamentada, página oficial muda
de endereço, curso sai do ar, diretriz ganha versão nova. O campo
`last_checked` existe para que ninguém precise adivinhar há quanto
tempo um registro foi conferido: toda verificação de endereço,
versão e vigência atualiza essa data, mesmo quando nada mudou.

A conferência acontece antes de cada versão pública do catálogo e
sempre que uma alteração relevante vem a conhecimento da curadoria,
como entrada em vigor de norma, publicação de nova edição de
levantamento ou mudança anunciada pelo emissor. Registros com
licença, data ou vigência marcados como "a verificar" são
prioritários nessas passadas, porque são os pontos em que o
catálogo declara abertamente não ter certeza.

Fonte substituída ou revogada não é apagada. A situação muda em
`version_or_status`, a versão nova entra como registro próprio
quando for o caso, e a relação entre as duas fica anotada. Apagar
apagaria também a trilha de como a cobertura foi construída, que
faz parte do valor científico do catálogo.

Mudanças que afetam quem usa o repositório, como entrada ou saída
de fontes essenciais, alteração de vocabulário controlado ou de
política de curadoria, são registradas no `CHANGELOG.md`.
Atualizações rotineiras de metadados não precisam desse registro,
mas continuam visíveis no histórico do repositório e na coluna
`last_checked`.
