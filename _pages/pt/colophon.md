---
ref: colophon
lang: pt
permalink: /sobre-a-figura/
title: Sobre as figuras
description: As superfícies deste site vêm de sólitons de Ricci gradientes; o conjunto em destaque é um nível do potencial.
math: true
---
Na primeira página de uma visita, a superfície do topo é sorteada entre oito exemplos, e ela permanece até o fim da visita. Todos, menos um, são sólitons de Ricci gradientes, isto é, variedades Riemannianas com uma função $$f$$ e uma constante $$\lambda$$ tais que

$$\mathrm{Ric}+\nabla^2 f=\lambda g.$$

Os círculos, ou toros, são conjuntos de nível $$\Sigma_c=\{f=c\}$$, tomados a passos iguais de $$f$$ e mais claros onde a curvatura escalar é maior; as linhas que cruzam todos eles são linhas de gradiente de $$f$$. O que está em destaque muda com a seção: ele avança um passo de Pesquisa para Textos, Palestras e Recursos.

## O charuto de Hamilton {#cigar}

{% include figure-surface.html id="cigar" %}

O plano com a métrica

$$g=\mathrm{d}s^2+\tanh^2(s)\,\mathrm{d}\theta^2$$

e o potencial

$$f(s)=-2\log(\cosh(s)).$$

É um sóliton *steady* (estacionário), isto é, $$\lambda=0$$, e o desenho é isométrico.

## O sóliton de Ivey {#ivey}

{% include figure-surface.html id="ivey" %}

Um sóliton *steady* em $$\mathbb{R}^3\times\mathbb{S}^3$$, com a métrica duplamente *warped*

$$g=\mathrm{d}t^2+a^2(t)\,g_{\mathbb{S}^2}+b^2(t)\,g_{\mathbb{S}^3}.$$

O desenho é esquemático, não um mergulho. Cada conjunto de nível $$\mathbb{S}^2\times\mathbb{S}^3$$ aparece como um toro cujos raios estão na razão $$a/b$$, cortado para mostrar os que estão dentro dele; os raios nos cortes são linhas de gradiente. O círculo central é a esfera $$\mathbb{S}^3$$ que resta em $$t=0$$, onde $$\mathbb{S}^2$$ colapsa.

## O sóliton de Bryant {#bryant}

{% include figure-surface.html id="bryant" %}

Um sóliton *steady* rotacionalmente simétrico, aqui em $$\mathbb{R}^4$$, com a métrica

$$g=\mathrm{d}t^2+a^2(t)\,g_{\mathbb{S}^3}.$$

O desenho é um plano totalmente geodésico pela origem, mergulhado isometricamente. Como $$a(t)$$ cresce como $$\sqrt{t}$$, ele se abre como um paraboloide, enquanto o charuto se aproxima de um cilindro.

## O sóliton de Koiso–Cao {#koiso-cao}

{% include figure-surface.html id="koiso-cao" %}

Um sóliton de Kähler–Ricci encolhedor, com $$\lambda>0$$, na variedade compacta $$\mathbb{CP}^2\#\overline{\mathbb{CP}}{}^2$$. O desenho é uma fibra da sua projeção sobre $$\mathbb{CP}^1,$$ uma esfera totalmente geodésica, mergulhada isometricamente. Ela tem uma leve forma de ovo: os dois polos não são iguais.

## O sóliton de Feldman–Ilmanen–Knopf {#fik}

{% include figure-surface.html id="fik" %}

Um sóliton de Kähler–Ricci encolhedor e completo no *blow-up* de $$\mathbb{C}^2$$ na origem, isto é, com a origem trocada por uma cópia de $$\mathbb{CP}^1$$. A menos de escala, o desenho é uma fibra da sua projeção sobre $$\mathbb{CP}^1$$, mergulhada isometricamente. Ela é o plano com a métrica

$$\frac{1}{4\varphi(x)}\,\mathrm{d}x^2+\varphi(x)\,\mathrm{d}\theta^2,$$

em que

$$\varphi(x)=\frac{(x-1)\left(x+\sqrt{2}-1\right)}{\sqrt{2}\,x}$$

e $$x\geq 1$$. O potencial é

$$f(x)=\sqrt{2}\,x.$$

A ponta, em $$x=1$$, está sobre esse $$\mathbb{CP}^1$$. Longe dela, a fibra se aproxima de um cone cujas retas fazem um ângulo de 45° com o eixo.

## A esfera redonda {#sphere}

{% include figure-surface.html id="sphere" %}

A exceção. A esfera redonda é Einstein, logo é um sóliton com $$f$$ constante, e nesse caso não há conjuntos de nível para desenhar. Aqui $$f$$ é a altura, e a esfera unitária $$\mathbb{S}^n$$ é um *quase* sóliton de Ricci gradiente, pois

$$\mathrm{Ric}+\nabla^2 f=(n-1-f)g,$$

isto é, vale a mesma equação com a função $$\lambda=n-1-f$$ no lugar de uma constante.

## O cilindro redondo {#cylinder}

{% include figure-surface.html id="cylinder" %}

O produto $$\mathbb{S}^{n-1}\times\mathbb{R}$$, um sóliton encolhedor com o potencial

$$f(t)=\frac{\lambda}{2}t^2,$$

em que $$t$$ é a coordenada da reta. É o sóliton rígido mais simples que não é compacto nem plano. Cada conjunto de nível tem duas componentes, que aparecem em destaque juntas. O desenho é um círculo máximo vezes a reta.

## O sóliton gaussiano {#gaussian}

{% include figure-surface.html id="gaussian" %}

O espaço euclidiano, aqui um plano visto em perspectiva, com o potencial

$$f(x)=\frac{\lambda}{2}\lvert x\rvert^2.$$

Os conjuntos de nível são esferas concêntricas.

## Colofão {#colophon}

O texto é composto em Latin Modern, de Bogusław Jackowski e Janusz Nowacki, e as fórmulas usam KaTeX. O site é feito com Jekyll e hospedado no GitHub Pages.
