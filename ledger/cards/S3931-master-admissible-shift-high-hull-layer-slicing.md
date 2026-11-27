---
id: S3931
aliases: [S3931]
kind: theorem
title: Master layer-slicing inequality for an admissible shift with high-hull 3-cell branches corrected at zero cost
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3621, S3920, S3921, S3927, S3929, S3930, S4080]
assumes: []
concludes: []
related: [S3090, S3087, S2802, S2805, S3085, S3086, S3624, S3625, S3667]
proofs: [attacks/round35-repair/W2-H-note.md#sec-5]
referees: [attacks/round36-referee/referee-N32.md]
superseded_by:
tags: [shifted-cutoff, layer-slicing, zero-crosstalk, 2-3-forest, successor]
lean:
statement_sha: f86dd4f7f0df2e8d
---

## Statement

In the setting of S3920 with $T_*\ge T^\flat(k,e_{\mathrm{cut}})$, let $d$ be an admissible shift, with $\gamma_{T,\zeta}(d)$ as in S3929. Put
$$\mathcal B^*:=\{(T,\zeta)\in\mathcal B:\gamma_{T,\zeta}(d)\ne0\},\quad\mathcal B^{\mathrm{hi}}:=\{(T,\zeta)\in\mathcal B^*:\dim F(T,\zeta)>T_*\},\quad\mathcal B^{\mathrm{lo}}:=\mathcal B^*\setminus\mathcal B^{\mathrm{hi}},$$
$$\mathcal E^{\mathrm{lo}}(d):=\bigcup_{(T,\zeta)\in\mathcal B^{\mathrm{lo}}}\Omega_{T,\zeta},\qquad\mathcal O(d):=\Big\{x\in\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}:\Delta_d(x)\ne0\ \text{ or }\ x\in\bigcup_{(T,\zeta)\in\mathcal B^{\mathrm{hi}}}F(T,\zeta)\Big\}.$$
Then, with $D_k$ as in S0041 and $h$ the Hilbert function of a subset of $\mathbb F_2^n$ (S0047),
$$\binom nk\le|L|\,D_k(T_*)+h_{\mathcal E^{\mathrm{lo}}(d)}(k)+h_{\mathcal O(d)}(k),\qquad h_{\mathcal E^{\mathrm{lo}}(d)}(k)\le|\mathcal B^{\mathrm{lo}}|\,D_k(T_*)\le2\binom{|H_{\mathrm{deep}}|}3D_k(T_*),$$
and $\mathcal O(d)\subseteq\mathrm{Ov}_2(H_{\mathrm{top}})$.

## Description

Successor of S3090, the corrected form of route 40 Theorem 11.1 and of Theorem 8.1(3). This is the threshold decision of round 35 for route 40.

What was wrong with S3090. Its $T_*$ is the hull parameter of S3080 and $L$ the whole index set; CE-A of `attacks/round35-repair/referee-R15.md` gives $\binom nk\le\binom nk-1$. Its list of residual 4-cells drops cells on the strength of S3089's false claims. "$e_{\mathrm{cut}}=0$ for $k=3$" is not an instance of its degree hypothesis.

What changed. A dimension cutoff $T_*\ge T^\flat$ with $L$ the low pieces, the $D_k$ of S0041, no degree hypothesis, and any admissible shift (S3921(1) gives one). A hull enters only through $\dim F(T,\zeta)>T_*$, which decides whether a branch is corrected or paid for.

A correction is added on the hull, while the identity it repairs holds only on $\Omega_{T,\zeta}$. So it changes the web on $F(T,\zeta)\setminus\Omega_{T,\zeta}$. Off $U_{\le T_*}$ this set lies in $\mathrm{Ov}_4(H_{\mathrm{deep}})$, using S3930 for the other branch of $T$. The route omits this: its Theorem 8.1(3) and the exclusions of Theorem 11.1(2) are stated as if only points with $\Delta\ne0$ mattered. Route 26 Theorem 3.1 keeps all of $\mathrm{Ov}_4$. Here $\mathcal O(d)$ keeps the points with $\Delta_d\ne0$, which S3667 and S3928 prune, and the points on a corrected hull, which nothing prunes.

Dropped from the route: the claim $\Omega_{T,b}^\circ\cap\Lambda_k=\emptyset$ for high hulls, which rests on sealed S2802(2) (`attacks/round35-repair/referee-R11.md`).

$\mathcal E^{\mathrm{lo}}(d),\mathcal O(d)$ are subsets of $\mathbb F_2^n$. They contain off-layer points, and a cover must too. With the shifts of S3085, S3086 (sign reversed), tree-pivoted branches have $\gamma=0$ and leave $\mathcal B^*$. This card proves no lower bound by itself: it says what must be bounded.

Proof. $G^+=\sum_{l\in H}\tilde c_l\tau_l\mathbf 1_{A_l}+\sum_{\mathcal B^{\mathrm{hi}}}\gamma_{T,\zeta}(d)\sigma_{T,\zeta}\mathbf 1_{F(T,\zeta)}$ has depth $\le e_{\mathrm{cut}}+2$ on flats of dimension $>T_*$. A case split on $|J(x)|$ gives $G^+=\mathbf 1_{\Lambda_k}$ off $U_{\le T_*}\cup\mathcal E^{\mathrm{lo}}(d)\cup\mathcal O(d)$. Apply S3621 with $a=a_\#$.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 5.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3090 and of S3087 clause 3 (route Theorem 8.1(3)).
- 2026-10-30 attacks/round36-referee/Z1-report.md: hierarchy in the case split, S4080(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N32.md`): Correct. Case split on $|J(x)|$ is complete, $G^+=\mathbf 1_{\Lambda_k}$ off $E$, S3621 applies at $a_\#$, branch and hull bounds check. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
