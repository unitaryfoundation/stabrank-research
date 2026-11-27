---
id: S37973
aliases: [S37973]
kind: proposition
title: narrow versus wide - CZ twists living off block C never break block-C sharing or kills and are never merged by block-C moves; pair-contraction kills need narrow terms; if chi(W_m^(x)3) <= m^(2+eps) every optimal decomposition has mean slice multiplicity at least m^(1/5-eps-o(1)) in every block
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37385, S0318]
assumes: []
concludes: []
related: [S0321, S37940, S37942, S37881, S37700, S37972]
proofs: [attacks/round57-layer-three/10-exchange-sharing.md]
referees: [attacks/round57-layer-three/14-referee-10.md]
superseded_by:
tags: [third-layer, W-state, structure, twist, slice-count, barrier]
lean:
statement_sha: 1c977b8aa8046203
---

## Statement

Let $\phi_c=W_m\otimes W_m\otimes W_c$ on blocks $A,B,C$, $\gamma=\chi(W_m\otimes W_m)$, and $J_t=\{k\in C:\langle e_k|_Ct\ne0\}$.
(a) Let $g=g_A\otimes g_B$ be a product of $CZ$ gates inside $A$ and inside $B$ (a symmetry of $\phi_c$), $s$ a stabilizer state, $Q$ a Pauli operator on $C$ and $M$ a composition of Pauli projectors and contractions on $C$. Then $Qs=s\Leftrightarrow Q(gs)=gs$, $Ms=0\Leftrightarrow M(gs)=0$, and $M(gs)\parallel Ms$ iff $gMs\parallel Ms$.
(b) If $g_C$ is a product of $CZ$ gates inside $C$ each meeting $R\subseteq C$, then $\langle0^R|g_C=\langle0^R|$, so $\langle0^R|$ merges $s$ and $g_Cs$; and $g_CX_ig_C^{-1}=X_iZ_{N(i)}$ ($N(i)$ the $CZ$-neighbours of $i$).
(c) A stabilizer state $t$ with $\langle00|_{ij}t=0$ has $J_t\subseteq\{i,j\}$; terms with $|J_t|\ge3$ are killed by no pair contraction $\langle00|_{ij}$.
(d) Every decomposition $T$ of $\phi_c$ has $\sum_{t\in T}|J_t|\ge c\gamma$. If $|T|\le\frac c2\gamma-\Delta$ then $\sum_{t:|J_t|\ge3}(|J_t|-2)\ge2\Delta$. If $\chi(W_m^{\otimes3})\le m^{2+\epsilon}$, every optimal decomposition of $W_m^{\otimes3}$ has $\frac1{|T|}\sum_t|J^X_t|\ge m^{1/5-\epsilon-o(1)}$ for each block $X$.

## Description

Proof (`10-exchange-sharing.md` Section 1.4). (a) $g$ commutes with every operator on $C$. (b) the phase $(-1)^{x_kx_l}$ is $1$ on $x_k=0$; conjugation of $X_i$ by $CZ_{il}$ gives $X_iZ_l$. (c) a term meeting slice $e_k$, $k\notin\{i,j\}$, has a support point with $x_i=x_j=0$. (d) slice count: $\langle e_k|_C\phi_c=\Phi$ needs $\gamma$ terms meeting slice $k$; then arithmetic; the last clause uses $\gamma(m,m)\ge m^{6/5-o(1)}$ ([[S37385]]).

Model: the $(3,3)$ block identity ([[S0318]]) $W_3\otimes W_3=\frac12(u\otimes u+(g\otimes g)(u\otimes u))-|111\rangle|111\rangle$ with $u=W_3+|111\rangle$, $g=CZ_{12}$: two wide padded squares related by a twist, plus one junk-only term; no pair Pauli fixes two of the three terms. Consequence for the round-57 targets: for block-$C$ kills only narrow terms count, and twists off $C$ are irrelevant; the decisive dichotomy is narrow versus wide, not twisted versus untwisted. In the regime where the goal fails, wide terms are universal, so ESM ([[S37942]]) would have to come from merges among wide terms or from a minority of narrow terms.

## Evidence

`attacks/round57-layer-three/10-exchange-sharing.md`, Section 1.4 and 2.2.

## History

- 2026-11-23 created in round 57 by line 10 (exchange and sharing).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
