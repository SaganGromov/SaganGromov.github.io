---
ref: colophon
lang: pt
permalink: /sobre-a-figura/
title: Sobre as figuras
description: As superfícies deste site vêm de quatro sólitons de Ricci gradientes; o conjunto em destaque é um nível do potencial.
math: true
---
Cada vez que uma página é aberta, a superfície do topo é sorteada entre quatro sólitons de Ricci gradientes, isto é, variedades com uma função $$f$$ e uma constante $$\lambda$$ tais que

$$\mathrm{Ric}+\nabla^2 f=\lambda g.$$

Os círculos, ou toros, são conjuntos de nível $$\Sigma_c=\{f=c\}$$, tomados a passos iguais de $$f$$ e mais claros onde a curvatura escalar é maior; as linhas que cruzam todos eles são linhas de gradiente de $$f$$. O que está em destaque muda com a seção: ele avança um passo de Pesquisa para Textos, Palestras e Recursos.

## O charuto de Hamilton {#cigar}

{% include figure-surface.html id="cigar" %}

O plano com a métrica $$g=ds^2+\tanh^2(s)\,d\theta^2$$ e $$f(s)=-2\log\cosh(s)$$. É um sóliton *steady* (estacionário), isto é, $$\lambda=0$$, e o desenho é isométrico.

## O sóliton de Ivey {#ivey}

{% include figure-surface.html id="ivey" %}

Um sóliton *steady* em $$\mathbb{R}^3\times\mathbb{S}^3$$, com a métrica duplamente *warped*

$$g=dt^2+a^2(t)\,g_{\mathbb{S}^2}+b^2(t)\,g_{\mathbb{S}^3}.$$

O desenho é esquemático, não um mergulho. Cada conjunto de nível $$\mathbb{S}^2\times\mathbb{S}^3$$ aparece como um toro cujos raios estão na razão $$a/b$$, cortado para mostrar os que estão dentro dele; os raios nos cortes são linhas de gradiente. O círculo central é a esfera $$\mathbb{S}^3$$ que resta em $$t=0$$, onde $$\mathbb{S}^2$$ colapsa.

## O sóliton de Bryant {#bryant}

{% include figure-surface.html id="bryant" %}

Um sóliton *steady* rotacionalmente simétrico, aqui em $$\mathbb{R}^4$$, com $$g=dt^2+a^2(t)\,g_{\mathbb{S}^3}$$. O desenho é um plano totalmente geodésico pela origem, mergulhado isometricamente. Como $$a(t)$$ cresce como $$\sqrt{t}$$, ele se abre como um paraboloide, enquanto o charuto se aproxima de um cilindro.

## O sóliton de Koiso–Cao {#koiso-cao}

{% include figure-surface.html id="koiso-cao" %}

Um sóliton de Kähler–Ricci encolhedor, com $$\lambda>0$$, na variedade compacta $$\mathbb{CP}^2\#\overline{\mathbb{CP}}{}^2$$. O desenho é uma fibra da sua projeção sobre $$\mathbb{CP}^1,$$ uma esfera totalmente geodésica, mergulhada isometricamente. Ela tem uma leve forma de ovo: os dois polos não são iguais.

## Colofão {#colophon}

O texto é composto em Latin Modern, de Bogusław Jackowski e Janusz Nowacki, e as fórmulas usam KaTeX. O site é feito com Jekyll e hospedado no GitHub Pages.
