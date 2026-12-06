# SVG de terminal no README do GitHub

Fiz um banner em forma de janela de terminal para o README do meu perfil. Três coisas que não funcionaram de primeira.

## 1. Espaços somem

SVG junta espaços em branco, como o HTML. `operacao/  frota/` vira `operacao/ frota/`. Para alinhar como num terminal de verdade:

```xml
<text class="m" xml:space="preserve">operacao/  frota/  dp/</text>
```

```css
.m { white-space: pre; }
```

## 2. Animação que esconde o conteúdo

Fiz as linhas aparecerem uma a uma com `animation: aparece .25s 1s both`. O `both` deixa a linha invisível até a animação começar. Onde a animação não roda (alguns visualizadores, capturas de tela, quem pede menos movimento), o terminal aparece vazio.

O que resolveu:

```css
@keyframes aparece { from { opacity: 0 } to { opacity: 1 } }
.linha { animation: aparece .25s ease-out 1s backwards; }

@media (prefers-reduced-motion: reduce) {
  .linha { animation: none !important; }
}
```

`backwards` só aplica o estado inicial durante o atraso; sem animação, a linha fica visível.

## 3. Tema claro e escuro

O GitHub serve o mesmo README para os dois temas. Duas versões do SVG e um `<picture>`:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg">
  <img alt="Descrição do conteúdo do terminal" src="assets/terminal-light.svg" width="100%">
</picture>
```

O `alt` precisa dizer o que está escrito no terminal: é texto dentro de uma imagem, e leitor de tela e busca não enxergam.

## Bônus

Fonte: use uma pilha de fontes monoespaçadas do sistema (`ui-monospace, SFMono-Regular, Consolas, monospace`). O GitHub não carrega fonte externa dentro de SVG servido como imagem.
