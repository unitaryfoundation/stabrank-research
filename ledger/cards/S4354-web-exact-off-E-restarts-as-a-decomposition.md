---
id: S4354
aliases: [S4354]
kind: proposition
title: A web exact off E restarts as a decomposition with singletons, and the inequality for a second cutoff step
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S0047, S2342, S3621, S3920, S4342]
assumes: []
concludes: []
related: [S3336, S3337, S3688, S4343]
proofs: [attacks/round38-prove/P04-note.md#s4354]
referees: [attacks/round38-prove/referee-Q07.md]
superseded_by:
tags: [round38, layer-slicing, shifted-cutoff, iteration]
lean:
statement_sha: 799424eee9505d3c
---

## Statement

Let $n \ge k \ge 2$, let $G = \sum_{\alpha \in I} b_\alpha\tau_\alpha\mathbf{1}_{F_\alpha}$ be a finite sum with $b_\alpha \in \mathbb{Q}(i)^\times$, $F_\alpha$ affine flats and $\tau_\alpha$ Clifford phases on $F_\alpha$, and let $E_1 \subseteq \mathbb{F}_2^n$ with $G(x) = \mathbf{1}_{\Lambda_k}(x)$ for $x \notin E_1$. Put $v := \mathbf{1}_{\Lambda_k} - G$ and $E_0 := \{x : v(x) \ne 0\}$.

1. $\mathbf{1}_{\Lambda_k} = G + \sum_{x \in E_0} v(x)\mathbf{1}_{\{x\}}$ is a decomposition as in S3920, with $E_0 \subseteq E_1$. At every cutoff $T' \ge k$ its high pieces are the $\alpha$ with $\dim F_\alpha > T'$, and its low union is $E_0 \cup \bigcup_{\dim F_\alpha \le T'} F_\alpha$.
2. Let $e' \ge 0$, $T' \ge T^\flat(k, e')$, let $d'$ be an admissible shift of this decomposition at $e_{\mathrm{cut}} = e'$, $T_* = T'$, and let $\mathcal{E}_3', \mathcal{E}_4', \mathcal{O}'$ be the sets of S4342 for it. Then, with $h$ the Hilbert function of a subset of $\mathbb{F}_2^n$ (S0047) and $D_k$ as in S0041,
$$\binom{n}{k} \le h_{E_1}(k) + \sum_{\alpha :\, \dim F_\alpha \le T'} D_k(\dim F_\alpha) + h_{\mathcal{E}_3'}(k) + h_{\mathcal{E}_4'}(k) + h_{\mathcal{O}'}(k).$$

## Description

The honest form of the two-stage reduction of S3336 clause 2 and the two-jump cascade of S3337 clause 1. All cards of the S3920 family quantify over exact decompositions, so a web cannot be fed to them as it stands. Adding one singleton at each point of its exceptional set makes it exact, and singletons are low. Their number does not matter: the first exceptional set is charged through $h_{E_1}(k)$, not through $|L|$.

What this shows about the sealed cascades: a second step is available, $k$ does not change, and it has a residual of its own, built from the pieces of the first web, correction flats included. A pruning condition on the first decomposition does not bound $\mathcal{E}_3'$, $\mathcal{E}_4'$, $\mathcal{O}'$. Whether a second step ever beats one step at the lower cutoff is not known.

Proof: 1 is pointwise, and normalization of high deep pieces only moves a root of unity between coefficient and phase (S2342(1)). 2: S4342(1) and S3621(1) for this decomposition give $\binom{n}{k} \le h_{E'}(k)$ with $E' = U' \cup \mathcal{E}_3' \cup \mathcal{E}_4' \cup \mathcal{O}'$; then subadditivity.

## Evidence

`attacks/round38-prove/P04-note.md`, sections 0 and S4354.

## History

- 2026-10-31 created in round 38 by agent P04, true core of S3336 clause 2 and S3337 clause 1.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q07.md`): Correct. Clause 1 is pointwise, singletons have dimension $0 \le T'$, and $T^\flat(k, e') \ge k$ always. Clause 2 is Lemma 0 for that decomposition, then (H1), (H2), $E_0 \subseteq E_1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
