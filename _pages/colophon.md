---
ref: colophon
lang: en
permalink: /en/colophon/
title: About the figures
description: The surfaces on this site are drawn from four gradient Ricci solitons; the level set that lights up belongs to the potential.
math: true
---
Each time a page opens, the surface at the top is drawn at random from four gradient Ricci solitons, that is, manifolds with a function $$f$$ and a constant $$\lambda$$ such that

$$\mathrm{Ric}+\nabla^2 f=\lambda g.$$

The circles, or tori, are level sets $$\Sigma_c=\{f=c\}$$, taken at equal steps of $$f$$ and drawn brighter where the scalar curvature is larger; the lines that cross them all are gradient lines of $$f$$. The one that lights up changes with the section: it moves one step from Research to Writing, Talks and Resources.

## Hamilton’s cigar {#cigar}

{% include figure-surface.html id="cigar" %}

The plane with the metric $$g=ds^2+\tanh^2(s)\,d\theta^2$$ and $$f(s)=-2\log\cosh(s)$$. It is steady, that is, $$\lambda=0$$, and the drawing is isometric.

## Ivey’s soliton {#ivey}

{% include figure-surface.html id="ivey" %}

A steady soliton on $$\mathbb{R}^3\times\mathbb{S}^3$$, with the doubly warped metric

$$g=dt^2+a^2(t)\,g_{\mathbb{S}^2}+b^2(t)\,g_{\mathbb{S}^3}.$$

This is a schematic picture, not an embedding. Each level set $$\mathbb{S}^2\times\mathbb{S}^3$$ appears as a torus whose two radii are in the ratio $$a/b$$, cut open to show the ones inside it; the spokes on the cuts are gradient lines. The circle at the core is the sphere $$\mathbb{S}^3$$ left at $$t=0$$, where $$\mathbb{S}^2$$ collapses.

## The Bryant soliton {#bryant}

{% include figure-surface.html id="bryant" %}

A rotationally symmetric steady soliton, here on $$\mathbb{R}^4$$, with $$g=dt^2+a^2(t)\,g_{\mathbb{S}^3}$$. The drawing is a totally geodesic plane through the origin, embedded isometrically. Since $$a(t)$$ grows like $$\sqrt{t}$$, it opens like a paraboloid, while the cigar approaches a cylinder.

## The Koiso–Cao soliton {#koiso-cao}

{% include figure-surface.html id="koiso-cao" %}

A shrinking Kähler–Ricci soliton, with $$\lambda>0$$, on the compact manifold $$\mathbb{CP}^2\#\overline{\mathbb{CP}}{}^2$$. The drawing is a fiber of its projection onto $$\mathbb{CP}^1,$$ a totally geodesic sphere, embedded isometrically. It is slightly egg-shaped: its two poles are not alike.

## Colophon {#colophon}

The text is set in Latin Modern, by Bogusław Jackowski and Janusz Nowacki, and the formulas use KaTeX. The site is built with Jekyll and hosted on GitHub Pages.
