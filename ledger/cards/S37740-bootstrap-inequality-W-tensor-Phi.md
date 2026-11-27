---
id: S37740
aliases: [S37740]
kind: theorem
title: bootstrap inequality - chi(W_a (x) Phi)^2 times (Lambda(chi) + log a) log a is at least a^2 chi(Phi)/44, from block reach fed by chi(Phi) and cheap clusters (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S35821, S36372, S36660, S37384]
assumes: []
concludes: []
related: [S37385, S37741, S33303, S35504]
proofs: [attacks/round57-layer-three/03-local-uncertainty.md]
referees: [attacks/round57-layer-three/07-referee-03.md]
superseded_by:
tags: [W-state, product, third-layer, closure, NORM-BASED]
lean:
statement_sha: da06aa536431a03e
---

## Statement

Let $\Phi\ne0$ be a vector on a qubit set $R$, $a\ge4$, $K=\chi(W_a\otimes\Phi)$ ($W_a$ on a block $A$ disjoint from $R$), $L=\lfloor a/4\rfloor$, $\pi=\frac{a\chi(\Phi)}{2K}-1$, and $\Lambda$ the function of [[S36660]]. If an integer $k\ge1$ satisfies $2kH^*_k(2+\ln k)+k+1\le\pi$ with $H^*_k=\lfloor\Lambda(K)+\log_2k\rfloor+1$, then $K\ge L(k+1)$. Unconditionally
$$44\,K^2\,(\Lambda(K)+\log_2a+4)(3+\ln a)\ \ge\ a^2\,\chi(\Phi).$$

## Description

Theorem E of round 56 (S37385) with $W_b$ replaced by an arbitrary $\Phi$. Descent $a_i=a-2i$, $i<L$, optimal decompositions $T_i$ of $W_{a_i}\otimes\Phi$ (zero-sum free, vanishing on $Y_A$). Block reach on $A$: $\sum_u(\pi^A_u+1)\ge a_i\chi(\Phi)$ (because $\langle e_i|_A(W_{a_i}\otimes\Phi)=\Phi$), so some term has $\pi^A_u\ge\pi$. Theorem CC ([[S37384]]) gives a block Pauli for $A$ fixing $k+1$ terms, and the R5 move ([[S35821]], whose proof only uses vanishing on $Y_A$) gives $K_i\ge k+1+K_{i+1}$. The unconditional form follows by taking the largest admissible $k$ and using $\chi(W_a\otimes\Phi)\ge\lceil a/2\rceil$ ([[S0030]]). At $\Phi=W_b$ it is Theorem E; with $\Phi$ of superlinear rank it raises the next layer (S37741). With $\Lambda(N)=N^{1/2+o(1)}$ it reads $K^{5/2+o(1)}\ge a^2\chi(\Phi)$; it beats the trivial $\chi(W_a\otimes\Phi)\ge\chi(\Phi)$ only while $\chi(\Phi)\le a^{4/3}$.

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.1 (Lemma B0, Theorem B).

## History

- 2026-11-23 created in round 57 by line 03.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
