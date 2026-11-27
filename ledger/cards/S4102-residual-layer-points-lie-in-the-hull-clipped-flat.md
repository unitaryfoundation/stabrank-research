---
id: S4102
aliases: [S4102]
kind: lemma
title: Residual layer points lie in the hull-clipped flat (what stands of S2543)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S4101]
assumes: []
concludes: []
related: [S2543, S1120, S1121, S1142, S3832]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round36-referee/referee-N03.md]
referees: [attacks/round36-referee/referee-N23.md]
superseded_by:
tags: [Dicke, second-layer, layer-hull, S1142-compression]
lean:
statement_sha: 864c20b951b8c675
---

## Statement

Let $A_l\subseteq\mathbb{F}_2^n$ be an affine flat with $k$-th layer hull $A_l^{(k)}=\mathrm{aff}(A_l\cap\Lambda_k)$ of dimension $d_l^{(k)}$ (with $d_l^{(k)}=-1$ and $D_k(-1)=0$ when $A_l\cap\Lambda_k=\emptyset$), and let $U\subseteq\mathbb{F}_2^n$ be any set. Put $B_l^{(k)}:=\mathrm{aff}(A_l\setminus U)\cap A_l^{(k)}$.
1. $(A_l\setminus U)\cap\Lambda_k\subseteq B_l^{(k)}\subseteq A_l^{(k)}$, so $\dim B_l^{(k)}\le d_l^{(k)}$ whenever $B_l^{(k)}\ne\emptyset$.
2. For a family $(A_l)_{l\le M}$, any integer $a$ and any reals $\delta_l\ge0$, with $L_{\mathrm{hull}}:=\{l:d_l^{(2)}\le a+2\}$ and $H_{\mathrm{hull}}:=\{l:d_l^{(2)}>a+2\}$,
   $$\sum_{l=1}^MD_2\bigl(\min(d_l^{(2)},a+2+\delta_l)\bigr)=\sum_{l\in L_{\mathrm{hull}}}D_2\bigl(d_l^{(2)}\bigr)+\sum_{l\in H_{\mathrm{hull}}}D_2\bigl(\min(d_l^{(2)},a+2+\delta_l)\bigr).$$
No inequality between $\binom n2$ and this sum is claimed.

## Description

Successor of [[S2543]], kept narrow on purpose: only these trivial parts stand. Clause 1 holds because a point of $(A_l\setminus U)\cap\Lambda_k$ lies in both $\mathrm{aff}(A_l\setminus U)$ and $A_l\cap\Lambda_k\subseteq A_l^{(k)}$. Clause 2 holds because the minimum equals $d_l^{(2)}$ on $L_{\mathrm{hull}}$.

What was wrong: both sealed inequalities of S2543 fail. The per-piece closure bound $h_{A_l}(k)\le D_k(\min(d_l^{(k)},a+k+\delta_l))$ and the sum bound $\binom n2\le\sum_lD_2(\min(d_l^{(2)},a+2+\delta_l))$ are false at $n=6$, $k=2$, $a=1$: the decomposition $\frac12\mathbf 1_{E_6}-\frac12i^{|x|}\mathbf 1_{E_6}-\mathbf 1_{\{1^6\}}$ gives $15\le14$ and $\dim B>4$. The cause: the sealed $\delta_l$ is a codimension, not the depth of [[S1120]], and [[S1120]] is a pairing, not the adaptive hyperplane process the card quoted. Replacing $\delta_l$ by true depth does not rescue it, since exempt pieces must vanish under $p_1$, so [[S1120]] gives $D_k(d_l)$ and not $D_k(d_l^{(k)})$. Also $h_{A_l}(k)=h_{A_l^{(k)}}(k)$ is false; the true identity is the in-layer count, [[S4101]](1).

So the claim that [[S1142]]-type phantom pieces contribute at most $D_2(2)$ to a closure sum has no proof. For pair-web slicing use [[S3832]] at the layer-size threshold.

## Evidence

Referee: `attacks/round36-referee/referee-N03.md`, Sections 1, 2 and 4 (S2543), with the counterexamples. Route: `attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md`, Theorem 4.1.

## History

- 2026-10-30 created in round 36 by agent Z3 as successor of S2543.
- 2026-10-30 Successor of S2543, trivial parts only, no inequality; attacks/round36-referee/Z3-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N23.md`): Correct. Clause 1 is immediate from $A_l\cap\Lambda_k\subseteq A_l^{(k)}$; clause 2 is a termwise tautology since $\delta_l\ge0$. No inequality is claimed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
