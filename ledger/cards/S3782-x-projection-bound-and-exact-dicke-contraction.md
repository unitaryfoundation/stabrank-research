---
id: S3782
aliases: [S3782]
kind: theorem
title: X-projection bound for a code holding pieces, and the exact (k+1)-qubit Dicke contraction
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S0100, S3781]
assumes: []
concludes: []
related: [S2362, S2764, S0023]
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md#thm-31, attacks/round35-repair/W2-A-note.md#sec-2]
referees: [attacks/round36-referee/referee-N30.md]
superseded_by:
tags: [round35, dicke-states, pauli-annihilation, contraction]
lean:
statement_sha: caacccd32ba1e025
---

## Statement

Let $n>k\ge1$ and $\mathbf 1_{\Lambda_k(\mathbb F_2^n)}=\sum_{l=1}^Mc_l\phi_l$, $\phi_l=\tau_l\mathbf 1_{A_l}$ with $\mu_4$-valued $\tau_l$ and $c_l\in\mathbb Q(i)$. Let $\mathcal C$ be a stabilizer code of dimension $2^\ell$ containing $\phi_{l_1},\dots,\phi_{l_r}$ ($r\ge1$), with group $H_{\mathcal C}$, and $V_X(\mathcal C)=\{a:\exists u,\ \pm i^{a\cdot u}X^aZ^u\in H_{\mathcal C}\}$. Then
$$\dim V_X(\mathcal C)\ge\dim\mathrm{aff}(A_{l_1}\cup\dots\cup A_{l_r})-\ell.$$
If $g=\pm i^{a\cdot u}X^aZ^u\in H_{\mathcal C}$ has $\mathrm{wt}(a)\ge k+1$ and $J\subseteq\mathrm{supp}(a)$, $|J|=k+1$, then $\langle0_J|(I-g)\mathbf 1_{\Lambda_k(\mathbb F_2^n)}=\mathbf 1_{\Lambda_k(\mathbb F_2^{n-k-1})}$ identically, $(I-g)\phi_{l_i}=0$ for all $i$, and this yields a decomposition $\mathbf 1_{\Lambda_k(\mathbb F_2^{n-k-1})}=\sum_{l\notin\{l_1,\dots,l_r\}}\tilde c_l\tilde\tau_l\mathbf 1_{\tilde A_l}$ with $v(\tilde c_l)\ge v(c_l)$ and $\dim\tilde A_l\le\min(\dim A_l,n-k-1)$. In particular such a $g$ exists whenever $\dim\mathrm{aff}(A_{l_1}\cup\dots\cup A_{l_r})\ge\ell+k+1$.

## Description

Successor of S2362 Parts 2 and 3, which R01 found correct as sealed. They are re-carded because the sealed card falls with its Part 1, and because their last clause rests on the Pauli image, now S3781.

Route 04 Theorem 3.1(2). The proof: a diagonal element $\pm Z^u$ of $H_{\mathcal C}$ fixes every $\phi_{l_i}$ only if $u\cdot x$ is constant on the affine hull, which bounds the pure-$Z$ subgroup; the $X$-projection takes the rest. A word of weight $\ge k+1$ exists in a code of dimension $\ge k+1$. On $x_J=0$ the shift $x\mapsto x+a$ lands at weight $\ge k+1$, so $g$ kills the layer there.

The route writes an equality for $\dim V_X$ but proves $\ge$. Only $\ge$ is sealed here.

## Evidence

- `attacks/round31-argon/04-telescoping-block-elimination-dicke.md`, Theorem 3.1(2).
- `attacks/round35-repair/referee-R01.md`, S2362.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2362(2), (3).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N30.md`): Minor. Rank count, contraction and S3781 give every clause. Slip: the hypothesis says only "$\mu_4$-valued $\tau_l$"; the last decomposition needs Clifford phases, the convention of S0041 and route 04. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
