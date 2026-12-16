---
ref: research
lang: en
permalink: /en/research/
title: Research
description: Matheus Horácio's proof of Huai-Dong Cao's conjecture for Kähler–Ricci solitons in every dimension, and papers on Ricci solitons, harmonic Weyl curvature and quasi-Einstein manifolds.
math: true
---
{: .jump}
[Huai-Dong Cao’s conjecture](#cao-conjecture) [Harmonic Weyl curvature](#harmonic-weyl) [Published](#published) [Preprints](#preprints)

A gradient Ricci soliton is a Riemannian manifold $$(M^n,g)$$ together with a smooth function $$f$$, called the potential, and a constant $$\lambda$$ such that

$$\mathrm{Ric}+\nabla^2 f=\lambda g.$$

It is shrinking if $$\lambda>0$$, steady if $$\lambda=0$$ and expanding if $$\lambda<0$$, and it gives rise to a self-similar solution of the Ricci flow. I study how curvature conditions and the level sets of $$f$$ determine the manifold. My main result is a proof of Huai-Dong Cao’s conjecture for Kähler–Ricci solitons, in every dimension.

## Huai-Dong Cao’s conjecture {#cao-conjecture}

The simplest solitons are products. If $$N$$ is an Einstein manifold with $$\mathrm{Ric}_N=\lambda g_N$$, then $$N\times\mathbb{R}^k$$ is a gradient Ricci soliton with potential $$\frac{\lambda}{2}\lvert x\rvert^2$$, where $$x\in\mathbb{R}^k$$. Following Petersen and Wylie, a soliton is called *rigid* if it is a quotient $$N\times_\Gamma\mathbb{R}^k$$ of such a product, where $$\Gamma$$ acts freely on $$N$$ and by orthogonal transformations on $$\mathbb{R}^k$$. Every rigid soliton has constant scalar curvature. Huai-Dong Cao conjectured that the converse holds for shrinking solitons.

{: .statement}
**Conjecture** (Huai-Dong Cao)**.** *Every complete gradient shrinking Ricci soliton with constant scalar curvature is rigid.*

On a compact manifold this is elementary, since the trace of the soliton equation forces $$f$$ to be constant. The difficulty lies in the noncompact case, where a condition on a single function has to determine the whole metric. Cheng and Zhou proved the conjecture in [dimension four](https://doi.org/10.1515/crelle-2023-0042).

I proved it for Kähler–Ricci solitons, in every dimension and with no further curvature assumption. The result also holds for expanding solitons.

<div class="statement" markdown="1">
**Theorem** ([arXiv:2609.29359](https://arxiv.org/abs/2609.29359))**.** *Every complete gradient Kähler–Ricci soliton with* $$\lambda\neq 0$$ *and constant scalar curvature is rigid. If it has complex dimension* $$m$$*, its universal cover is holomorphically isometric to*

$$N^k\times\mathbb{C}^{m-k},$$

*where* $$N^k$$ *is a Kähler–Einstein manifold of complex dimension* $$k$$ *with Einstein constant* $$\lambda$$*.*
</div>

The proof is short. Constant scalar curvature gives $$\mathrm{Ric}(\nabla f)=0$$, so the contraction of the Ricci form $$\rho$$ with $$\nabla f$$ vanishes. Since $$\rho$$ is closed, Cartan’s formula gives $$\mathcal{L}_{\nabla f}\rho=0$$, and, since $$\nabla f$$ is real holomorphic, we obtain

$$\mathcal{L}_{\nabla f}\mathrm{Ric}=0.$$

I show that this equation characterizes rigidity among all complete gradient Ricci solitons with $$\lambda\neq 0$$ and constant scalar curvature, Kähler or not.

Fernández-López and García-Río had proved the Kähler case in real dimensions four and six, and other authors had obtained it under additional curvature assumptions. Li, Ou, Wu and Zhou also proved the [shrinking case](https://arxiv.org/abs/2609.36418). In [our joint paper](#kahler-ricci-solitons-joint), the five of us strengthen the criterion: it is enough that $$\mathcal{L}_{\nabla f}\mathrm{Ric}$$ be nonnegative everywhere or nonpositive everywhere, and nothing is assumed about the scalar curvature.

### Beyond the Kähler case {#focal-sets}

Without the Kähler assumption, the conjecture remains open in general. The minimum set of the potential of a noncompact shrinking soliton with constant scalar curvature is a compact submanifold, called the focal set, and I proved that it is totally geodesic [whenever it has dimension two or three](#shrinkers-focal-sets). Combined with a theorem of [Li, Li, Ou, Qu, Wu and Zhou](https://arxiv.org/abs/2610.37151), this proves the conjecture, in every dimension, when the scalar curvature is at most $$3\lambda$$. The same preprint contains a proof in dimension five, which Li, Ou, Qu and Wu also treat in two preprints ([I](https://arxiv.org/abs/2411.10712), [II](https://arxiv.org/abs/2506.00887)). The conjecture also holds when a single regular [level hypersurface](#parallel-second-fundamental-form) of $$f$$ has parallel second fundamental form and parallel intrinsic Ricci tensor.

The same question makes sense on compact quasi-Einstein manifolds with boundary, where the critical set of the potential plays the role of the focal set. When the scalar curvature is constant, I proved that the manifold is rigid [whenever this set has dimension two or three](#quasi-einstein-focal-sets).

## Harmonic Weyl curvature {#harmonic-weyl}

With Valter Borges and João Paulo dos Santos, I proved that, in dimension at least four, the Ricci tensor of a nontrivial [gradient almost Ricci soliton](#almost-solitons-harmonic-weyl) with harmonic Weyl tensor has at most three distinct eigenvalues, and that the metric is locally a multiply warped product with a one-dimensional base and at most two fibers. Here $$\lambda$$ is allowed to be a function. In dimension four, the bound on the eigenvalues is due to Kim.

Related papers give equivalent conditions on the [Ricci tensor of a soliton](#ricci-tensor-harmonic-weyl) with harmonic Weyl tensor and describe the [multiply warped products](#warped-products-harmonic-weyl) with harmonic Weyl tensor and zero radial Weyl curvature, which have at most three fibers.

## Published {#published}

{% include papers.html status="published" %}

## Preprints {#preprints}

{% include papers.html status="preprint" %}

<p class="more"><a href="{{ '/assets/bib/matheus-horacio.bib' | relative_url }}" download>BibTeX for all papers</a></p>
