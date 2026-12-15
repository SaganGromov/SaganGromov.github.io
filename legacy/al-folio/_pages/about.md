---
layout: about
title: Português
permalink: /pt/
lang: pt-BR
subtitle: <a href='#'>

profile:
  align: right
  image: fotoNova.png
  image_circular: false # crops the image to make it circular
  address:

news: false # includes a list of news items
selected_papers: false # includes a list of papers marked as "selected={true}"
social: true # includes social icons at the bottom of the page
pagination: true
nav: true
nav_order: 5
dropdown: true
children:
  - title: sobre mim
    permalink: /pt/
  - title: pesquisa
    permalink: /pesquisa/
  - title: meus textos
    permalink: /meustextos/
  - title: utilidades
    permalink: /qw/
---

Olá! Seja bem-vindo(a) à minha página pessoal.

Sou bacharel e mestre em matemática pela Universidade de Brasília. Atualmente sou aluno de doutorado, também pela mesma instituição. Sou (um aspirante a) geômetra, e meus principais interesses matemáticos estão intimamente relacionados com o fluxo de Ricci.

Meu currículo está disponível [em português](https://sagangromov.github.io/assets/pdf/CV_Matheus_Horacio.pdf) e [em inglês](https://sagangromov.github.io/assets/pdf/en/CV_Matheus_Horacio.pdf).

<section class="home-section" aria-labelledby="research" markdown="1">
<h2 id="research">pesquisa</h2>

{% include sections/research-pt.html heading="h3" %}

</section>

<section class="home-section" aria-labelledby="writing" markdown="1">
<h2 id="writing">meus textos</h2>

{% include sections/writings-pt.md heading="###" %}

</section>

<section class="home-section forum-section" aria-labelledby="forums">
<h2 id="forums">impressão digital em fóruns de matemática</h2>
<p>Eu gosto muito do StackExchange! <a href="https://math.stackexchange.com/users/508844/matheus-andrade?tab=profile">Minha conta principal é a de matemática.</a></p>
{% include forum_fingerprint.liquid lang="pt" %}
</section>
