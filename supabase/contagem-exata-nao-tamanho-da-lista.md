# Número na tela vem de contagem, não do tamanho da lista

Um painel mostrava "nenhum veículo bloqueado" num dia em que havia veículos bloqueados. Outro mostrava um total redondo, sempre o mesmo, por semanas. Os dois tinham a mesma causa.

## O erro

A consulta tinha um limite, como qualquer listagem deve ter:

```ts
const { data } = await supabase
  .from('vistorias')
  .select('id, placa, situacao')
  .eq('situacao', 'BLOQUEADO')
  .limit(200)

cartao.total = data.length // errado
```

`data.length` é o tamanho do que voltou, não o tamanho do que existe. Com o `.limit(200)`, o cartão nunca passa de 200. E se o filtro da consulta estiver no lugar errado (por exemplo, olhando só a programação do dia e não o que o pátio de fato registrou), a lista volta vazia e o cartão diz zero com toda a confiança.

O teto da consulta passou a se fingir de medição.

## O certo

Quando a tela publica um número, ele sai de uma contagem própria:

```ts
const { count } = await supabase
  .from('vistorias')
  .select('id', { count: 'exact', head: true })
  .eq('situacao', 'BLOQUEADO')

cartao.total = count ?? 0
```

- `count: 'exact'` pede ao Postgres o `count(*)` real.
- `head: true` não traz linhas, só o número. É barato.
- A listagem continua existindo, com limite e paginação, mas para mostrar itens, não para contar.

## A regra que ficou

> Número que a tela publica sai de contagem, nunca de `array.length`.

E vale conferir de onde a consulta lê: se a tela fala do que aconteceu, ela precisa ler o registro do que aconteceu, não o planejamento.
