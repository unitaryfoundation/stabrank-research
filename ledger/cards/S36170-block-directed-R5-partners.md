---
id: S36170
aliases: [S36170]
kind: theorem
title: block-directed partners (NORM-BASED) - a term with large projection on a coordinate set J has a partner sharing a signed Pauli with two X-ones in J
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0373, S2303, S34250, S35820]
assumes: []
concludes: []
related: [S35822, S35821, S35970, S36171, S36173]
proofs: [attacks/round54-second-layer/12-past-three-quarters.md]
referees: [attacks/round54-second-layer/14-referee-12.md, attacks/round54-second-layer/15-referee-12b.md]
superseded_by:
tags: [cancellation, alignment, uncertainty, NORM-BASED, second-layer, W-state]
lean:
statement_sha: 5ae8bf649550d1d9
---

## Statement

Let $\phi=\sum_{u\in T}c_uu$ with $T$ a set of $K$ pairwise non-proportional stabilizer states on $n$ qubits and all $c_u\ne0$; let $t\in T$ have support $A_t$ (an affine flat), let $J\subseteq[n]$, let $\pi_J:\mathbb F_2^n\to\mathbb F_2^J$ be the coordinate projection, and let $W\subseteq A_t$ be a nonempty affine subflat of codimension $c$ in $A_t$ with $\phi(x)=0$ for all $x\in W$. Suppose no $u\in T\setminus\{t\}$ admits a Hermitian Pauli operator $Q$ with $Qt=t$, $Qu=u$ and $|v\cap J|\ge2$, $v$ the $X$-part of $Q$. Then
$$\dim\pi_J(W)\ \le\ 12\sqrt{s\log_2(2s)},\qquad s=2^{c+2}(K-1).$$
In particular, if $\phi=W_a\otimes W_b$ on blocks $B_1\sqcup B_2$, $J\subseteq B_1$ and $\dim\pi_J(A_t)>2+12\sqrt{16K\log_2(32K)}$, then some $u\in T\setminus\{t\}$ and some Hermitian Pauli $Q$ with $Qt=t$, $Qu=u$ have $|v\cap J|\ge2$.

## Description

NORM-BASED, through [[S2303]](2). Sharpens line 02's lonely-term bound ([[S35822]]) by fixing *where* the shared Pauli lives. Proof: divide the vanishing of $\phi$ on $W$ by $t$ (face identity $c_t+\sum_uc_u\psi_{tu}\mathbf 1_{A_u\cap W}=0$), take Walsh transforms on $W$, and restrict the transformed identity to the characters vanishing on $N=V_W\cap\ker\pi_J$ (equivalently, push the identity forward along the fibres of $\pi_J$). By [[S35820]] each piece transforms to a stabilizer function on a coset of $\mathrm{rad}^\perp$; on $N^\perp$ its support has codimension $\dim\mathrm{rad}-\dim(\mathrm{rad}\cap N)$, which is at most $c+2$ for a piece not aligned in $J$: the invariance group of the piece contains, up to codimension $c$, a subgroup of $\mathrm{Inv}\,\psi_{tu}$ ([[S34250]](a): the $X$-parts of common stabilizers), and a subspace whose $J$-projections have weight $\le1$ has $J$-projection of dimension $\le1$. So $\delta_0$ on $\mathbb F_2^{\dim\pi_J(W)}$ is a combination of $\le2^{c+2}(K-1)$ full-support $\mathbb Z_4$-quadratic phases. For the W product take $W=A_t\cap\{x_{c_1}=x_{c_2}=1\}$ with $c_1,c_2\in J$ in an information set of $\pi_J(A_t)$ ($c=2$, $\dim\pi_J(W)=\dim\pi_J(A_t)-2$). Pieces aligned with $t$ only along directions outside $J$ become harmless. With $J$ the larger block this removes the worst case of [[S35823]] and gives [[S36171]].

## Evidence

`attacks/round54-second-layer/12-past-three-quarters.md`, Sections 1.1-1.2 (Lemma 0, Theorem 1).

## History

- 2026-11-22 created in round 54 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/14-referee-12.md, attacks/round54-second-layer/15-referee-12b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
