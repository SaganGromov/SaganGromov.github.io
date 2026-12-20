---
ref: colophon
lang: en
permalink: /en/colophon/
title: About the figures
description: The surfaces on this site are drawn from gradient Ricci solitons; the level set that lights up belongs to the potential.
math: true
---
On the first page of a visit, the surface at the top is drawn at random from eight examples, and it stays for the rest of the visit. All but one are gradient Ricci solitons, that is, Riemannian manifolds with a function $$f$$ and a constant $$\lambda$$ such that

$$\mathrm{Ric}+\nabla^2 f=\lambda g.$$

The circles, or tori, are level sets $$\Sigma_c=\{f=c\}$$, taken at equal steps of $$f$$ and drawn brighter where the scalar curvature is larger; the lines that cross them all are gradient lines of $$f$$. The one that lights up changes with the section: it moves one step from Research to Writing, Talks and Resources.

## Hamilton’s cigar {#cigar}

{% include figure-surface.html id="cigar" %}

The plane with the metric

$$g=\mathrm{d}s^2+\tanh^2(s)\,\mathrm{d}\theta^2$$

and the potential

$$f(s)=-2\log(\cosh(s)).$$

It is steady, that is, $$\lambda=0$$, and the drawing is isometric.

## Ivey’s soliton {#ivey}

{% include figure-surface.html id="ivey" %}

A steady soliton on $$\mathbb{R}^3\times\mathbb{S}^3$$, with the doubly warped metric

$$g=\mathrm{d}t^2+a^2(t)\,g_{\mathbb{S}^2}+b^2(t)\,g_{\mathbb{S}^3}.$$

This is a schematic picture, not an embedding. Each level set $$\mathbb{S}^2\times\mathbb{S}^3$$ appears as a torus whose two radii are in the ratio $$a/b$$, cut open to show the ones inside it; the spokes on the cuts are gradient lines. The circle at the core is the sphere $$\mathbb{S}^3$$ left at $$t=0$$, where $$\mathbb{S}^2$$ collapses.

## The Bryant soliton {#bryant}

{% include figure-surface.html id="bryant" %}

A rotationally symmetric steady soliton, here on $$\mathbb{R}^4$$, with the metric

$$g=\mathrm{d}t^2+a^2(t)\,g_{\mathbb{S}^3}.$$

The drawing is a totally geodesic plane through the origin, embedded isometrically. Since $$a(t)$$ grows like $$\sqrt{t}$$, it opens like a paraboloid, while the cigar approaches a cylinder.

## The Koiso–Cao soliton {#koiso-cao}

{% include figure-surface.html id="koiso-cao" %}

A shrinking Kähler–Ricci soliton, with $$\lambda>0$$, on the compact manifold $$\mathbb{CP}^2\#\overline{\mathbb{CP}}{}^2$$. The drawing is a fiber of its projection onto $$\mathbb{CP}^1,$$ a totally geodesic sphere, embedded isometrically. It is slightly egg-shaped: its two poles are not alike.

## The Feldman–Ilmanen–Knopf soliton {#fik}

{% include figure-surface.html id="fik" %}

A complete shrinking Kähler–Ricci soliton on $$\mathbb{C}^2$$ blown up at the origin, that is, with the origin replaced by a copy of $$\mathbb{CP}^1$$. Up to scale, the drawing is a fiber of its projection onto $$\mathbb{CP}^1$$, embedded isometrically. It is the plane with the metric

$$\frac{1}{4\varphi(x)}\,\mathrm{d}x^2+\varphi(x)\,\mathrm{d}\theta^2,$$

where

$$\varphi(x)=\frac{(x-1)\left(x+\sqrt{2}-1\right)}{\sqrt{2}\,x}$$

and $$x\geq 1$$. The potential is

$$f(x)=\sqrt{2}\,x.$$

The tip, at $$x=1$$, lies on that $$\mathbb{CP}^1$$. Far away the fiber approaches a cone, whose lines make an angle of 45° with the axis.

## The round sphere {#sphere}

{% include figure-surface.html id="sphere" %}

The exception. The round sphere is Einstein, so it is a soliton with $$f$$ constant, and then there are no level sets to draw. Here $$f$$ is the height, and the unit sphere $$\mathbb{S}^n$$ is a gradient *almost* Ricci soliton, since

$$\mathrm{Ric}+\nabla^2 f=(n-1-f)g,$$

that is, the same equation holds with the function $$\lambda=n-1-f$$ in place of a constant.

## The round cylinder {#cylinder}

{% include figure-surface.html id="cylinder" %}

The product $$\mathbb{S}^{n-1}\times\mathbb{R}$$, a shrinking soliton with the potential

$$f(t)=\frac{\lambda}{2}t^2,$$

where $$t$$ is the coordinate of the line. It is the simplest rigid soliton that is neither compact nor flat. Each level set has two components, which light up together. The drawing is a great circle times the line.

## The Gaussian soliton {#gaussian}

{% include figure-surface.html id="gaussian" %}

Euclidean space, here a plane seen at an angle, with the potential

$$f(x)=\frac{\lambda}{2}\lvert x\rvert^2.$$

The level sets are concentric spheres.

## Colophon {#colophon}

The text is set in Latin Modern, by Bogusław Jackowski and Janusz Nowacki, and the formulas use KaTeX. The site is built with Jekyll and hosted on GitHub Pages.
