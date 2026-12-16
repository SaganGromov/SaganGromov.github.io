---
ref: research
lang: pt
permalink: /pesquisa/
title: Pesquisa
description: A prova de Matheus Horácio da conjectura de Huai-Dong Cao para sólitons de Kähler–Ricci em todas as dimensões e trabalhos sobre sólitons de Ricci, curvatura de Weyl harmônica e variedades quasi-Einstein.
math: true
---
{: .jump}
[Conjectura de Huai-Dong Cao](#cao-conjecture) [Curvatura de Weyl harmônica](#harmonic-weyl) [Artigos publicados](#published) [Preprints](#preprints)

Um sóliton de Ricci gradiente é uma variedade Riemanniana $$(M^n,g)$$ munida de uma função suave $$f$$, chamada de potencial, e de uma constante $$\lambda$$ tais que

$$\mathrm{Ric}+\nabla^2 f=\lambda g.$$

Ele é encolhedor se $$\lambda>0$$, estacionário se $$\lambda=0$$ e expansor se $$\lambda<0$$, e dá origem a uma solução autossimilar do fluxo de Ricci. Estudo como condições de curvatura e os conjuntos de nível de $$f$$ determinam a variedade. Meu principal resultado é uma prova da conjectura de Huai-Dong Cao para sólitons de Kähler–Ricci, em todas as dimensões.

## A conjectura de Huai-Dong Cao {#cao-conjecture}

Os sólitons mais simples são produtos. Se $$N$$ é uma variedade de Einstein com $$\mathrm{Ric}_N=\lambda g_N$$, então $$N\times\mathbb{R}^k$$ é um sóliton de Ricci gradiente com potencial $$\frac{\lambda}{2}\lvert x\rvert^2$$, em que $$x\in\mathbb{R}^k$$. Seguindo Petersen e Wylie, um sóliton é chamado de *rígido* se é um quociente $$N\times_\Gamma\mathbb{R}^k$$ de um produto desse tipo, em que $$\Gamma$$ age livremente em $$N$$ e por transformações ortogonais em $$\mathbb{R}^k$$. Todo sóliton rígido tem curvatura escalar constante. Huai-Dong Cao conjecturou que a recíproca vale para sólitons encolhedores.

{: .statement}
**Conjectura** (Huai-Dong Cao)**.** *Todo sóliton de Ricci gradiente completo e encolhedor com curvatura escalar constante é rígido.*

Em uma variedade compacta, isso é elementar, pois o traço da equação do sóliton obriga $$f$$ a ser constante. A dificuldade está no caso não compacto, em que uma condição sobre uma única função precisa determinar toda a métrica. Cheng e Zhou provaram a conjectura em [dimensão quatro](https://doi.org/10.1515/crelle-2023-0042).

Eu a provei para sólitons de Kähler–Ricci, em todas as dimensões e sem nenhuma outra hipótese de curvatura. O resultado também vale para sólitons expansores.

<div class="statement" markdown="1">
**Teorema** ([arXiv:2609.29359](https://arxiv.org/abs/2609.29359))**.** *Todo sóliton de Kähler–Ricci gradiente completo com* $$\lambda\neq 0$$ *e curvatura escalar constante é rígido. Se sua dimensão complexa é* $$m$$*, seu recobrimento universal é holomorficamente isométrico a*

$$N^k\times\mathbb{C}^{m-k},$$

*em que* $$N^k$$ *é uma variedade de Kähler–Einstein de dimensão complexa* $$k$$ *com constante de Einstein* $$\lambda$$*.*
</div>

A prova é curta. A curvatura escalar constante fornece $$\mathrm{Ric}(\nabla f)=0$$, de modo que a contração da forma de Ricci $$\rho$$ com $$\nabla f$$ se anula. Como $$\rho$$ é fechada, a fórmula de Cartan fornece $$\mathcal{L}_{\nabla f}\rho=0$$ e, como $$\nabla f$$ é um campo holomorfo real, obtemos

$$\mathcal{L}_{\nabla f}\mathrm{Ric}=0.$$

Mostro que essa equação caracteriza a rigidez entre todos os sólitons de Ricci gradiente completos com $$\lambda\neq 0$$ e curvatura escalar constante, sejam eles de Kähler ou não.

Fernández-López e García-Río haviam provado o caso Kähler em dimensões reais quatro e seis, e outros autores o haviam obtido sob hipóteses adicionais de curvatura. Li, Ou, Wu e Zhou também provaram o [caso encolhedor](https://arxiv.org/abs/2609.36418). Em [nosso artigo em colaboração](#kahler-ricci-solitons-joint), nós cinco fortalecemos o critério: basta que $$\mathcal{L}_{\nabla f}\mathrm{Ric}$$ seja não negativo em toda parte ou não positivo em toda parte, e nada se supõe sobre a curvatura escalar.

### Além do caso Kähler {#focal-sets}

Sem a hipótese de Kähler, a conjectura continua em aberto em geral. O conjunto de mínimo do potencial de um sóliton encolhedor não compacto com curvatura escalar constante é uma subvariedade compacta, chamada de conjunto focal, e provei que ele é totalmente geodésico [sempre que tem dimensão dois ou três](#shrinkers-focal-sets). Combinado com um teorema de [Li, Li, Ou, Qu, Wu e Zhou](https://arxiv.org/abs/2610.37151), esse resultado prova a conjectura, em todas as dimensões, quando a curvatura escalar é no máximo $$3\lambda$$. O mesmo preprint contém uma prova em dimensão cinco, caso que Li, Ou, Qu e Wu também tratam em dois preprints ([I](https://arxiv.org/abs/2411.10712), [II](https://arxiv.org/abs/2506.00887)). A conjectura também vale quando uma única [hipersuperfície de nível](#parallel-second-fundamental-form) regular de $$f$$ tem segunda forma fundamental paralela e tensor de Ricci intrínseco paralelo.

A mesma pergunta faz sentido em variedades quasi-Einstein compactas com bordo, nas quais o conjunto crítico do potencial faz o papel do conjunto focal. Quando a curvatura escalar é constante, provei que a variedade é rígida [sempre que esse conjunto tem dimensão dois ou três](#quasi-einstein-focal-sets).

## Curvatura de Weyl harmônica {#harmonic-weyl}

Com Valter Borges e João Paulo dos Santos, provei que, em dimensão maior ou igual a quatro, o tensor de Ricci de um [quase sóliton de Ricci gradiente](#almost-solitons-harmonic-weyl) não trivial com tensor de Weyl harmônico tem no máximo três autovalores distintos e que a métrica é localmente um produto warped múltiplo com base unidimensional e no máximo duas fibras. Aqui, $$\lambda$$ pode ser uma função. Em dimensão quatro, a cota para os autovalores é devida a Kim.

Outros trabalhos dão condições equivalentes sobre o [tensor de Ricci de um sóliton](#ricci-tensor-harmonic-weyl) com tensor de Weyl harmônico e descrevem os [produtos warped múltiplos](#warped-products-harmonic-weyl) com tensor de Weyl harmônico e curvatura de Weyl radial nula, que têm no máximo três fibras.

## Artigos publicados {#published}

{% include papers.html status="published" %}

## Preprints {#preprints}

{% include papers.html status="preprint" %}

<p class="more"><a href="{{ '/assets/bib/matheus-horacio.bib' | relative_url }}" download>BibTeX de todos os trabalhos</a></p>
