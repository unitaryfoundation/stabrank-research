---
id: S3690
aliases: [S3690]
kind: lemma
title: Volume bound for flats inside one quadric slice of a subflat of A_12
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2860]
assumes: []
concludes: []
related: [S3343, S3683, S3684]
proofs: [attacks/round35-repair/succ-05b-note.md]
referees: [attacks/round36-referee/referee-N87.md]
superseded_by:
tags: [symplectic-rank, quadric-atom, cover-bound, round35]
lean:
statement_sha: ed8775f5af71f27c
---

## Statement

In the setting of [[S2860]], let $B \subseteq A_{12}$ be a non-empty affine subflat of codimension $c$. Let $\mathcal{F}$ be a family of affine flats $F \subseteq B$ such that each $F$ lies in a set $\{x \in A_{12} : \ell_{12}(x) = a_F,\ \beta_{12}(x) \oplus \ell'_F(x) = b_F\}$ with $a_F, b_F \in \mathbb{F}_2$ and $\ell'_F : A_{12} \to \mathbb{F}_2$ affine-linear. Then $|F| \le 2^{c - r_{12}} |B|$ for every $F \in \mathcal{F}$, and hence
$$
|\mathcal{F}| \ge 2^{r_{12} - c}\, \frac{|S|}{|B|} \qquad \text{for every } S \subseteq \bigcup_{F \in \mathcal{F}} F.
$$

## Description

Successor of part 2 of refuted S3343, which claimed $|\mathcal{F}_T| \ge 2^{r_{12} - d_{34}}$ for every cover of $\Omega_T^\circ$ by flats inside the active slice, together with $\mathrm{codim}_{A_{1234}}(F) \ge r_{12} - d_{34} + 1$. Three things were wrong.

1. The count cannot hold without the factor $|S|/|B|$: if $\Omega_T^\circ$ is a point, one flat covers it (the review's reason).
2. It fails even for the whole slice: on $\mathbb{F}_2^4$ with $\beta_{12} = x_1 x_2 + x_3 x_4$ ($r_{12} = 2$, $c = 0$) the level set $\{\beta_{12} = 0\}$ is a union of three planes, and $3 < 4$. This lemma gives $\ge 10/4$, so it is tight there.
3. The "$+1$" is false when $\ell_{12}$ is constant on $A_{12}$: for $\beta_{12} = x_1 x_2$ on $\mathbb{F}_2^2$, $\{x_1 = 0\}$ has codimension $1$. The correct gain is $\mathrm{codim}_{W_{12}}(W_{12}^0)$.

Proof: [[S2860]](4) gives $|F| \le 2^{d_{12} - r_{12}} = 2^{c - r_{12}} |B|$; count.

Parts 1 and 3 of S3343 have no card here: part 1 is [[S3683]] at $m = 4$, and the density form of part 3 is [[S3684]] at $m = 4$.

## Evidence

`attacks/round35-repair/succ-05b-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent succ-05b, as successor of S3343 part 2.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N87.md`): Correct. S2860(4) applied to $F$ gives $|F|\le2^{d_{12}-r_{12}}=2^{c-r_{12}}|B|$; then count. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
