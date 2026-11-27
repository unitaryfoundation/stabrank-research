---
id: S36130
aliases: [S36130]
kind: lemma
title: k-block move - in an optimal decomposition of W_a1 (x) ... (x) W_ak every non-diagonal Pauli shared by two terms is block-even and removes two coordinates of one block for two terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S0373, S34250]
assumes: []
concludes: []
related: [S0316, S0363, S33801, S35821, S36131, S36132]
proofs: [attacks/round54-second-layer/11-higher-layers.md]
referees: [attacks/round54-second-layer/13-referee-11.md]
superseded_by:
tags: [W-state, product, Pauli-projection, structure, second-layer, third-layer]
lean:
statement_sha: f4e68bec0caeea3c
---

## Statement

Let $k\ge1$, $a=(a_1,\dots,a_k)$ with $a_j\ge1$, $[n]=B_1\sqcup\dots\sqcup B_k$ with $|B_j|=a_j$, $\Psi_a=W_{a_1}\otimes\cdots\otimes W_{a_k}$ and $\Gamma_k(a)=\chi(\Psi_a)$, with $\Psi_a=0$ and $\Gamma_k(a)=0$ when an entry is $0$. Let $T$ be a finite set of stabilizer states with $\Psi_a\in\operatorname{span}T$, $Q$ a Hermitian Pauli operator with $X$-part $v$, $\lambda\in\{\pm1\}$ and $T_{Q,\lambda}=\{t\in T:Qt=\lambda t\}$. (a) If $|v\cap B_j|$ is odd for some $j$, then $|T|\ge|T_{Q,\lambda}|+\Gamma_k(a)$. (b) If $|v\cap B_j|\ge2$, then $|T|\ge|T_{Q,\lambda}|+\Gamma_k(a-2e_j)$. (c) If $T$ is an optimal decomposition and two terms $t\ne u$ with $A_t\cap A_u\ne\emptyset$ have $\mathrm{Inv}(u/t)\ne0$ on $A_t\cap A_u$, then $\Gamma_k(a)\ge2+\Gamma_k(a-2e_j)$ for some $j$ with $a_j\ge2$.

## Description

(a) Apply $\frac12(I-Z_{B_j})\frac12(I-\lambda Q)$: $Q\Psi_a$ has even weight on $B_j$, so the product returns $\frac12\Psi_a$ and kills $T_{Q,\lambda}$. (b) Apply $\langle0_{S'}|\frac12(I-\lambda Q)$ with $S'\subseteq v\cap B_j$, $|S'|=2$: every string of $Q\Psi_a$ is nonzero on $S'$, and $\Psi_a$ restricts to $\Psi_{a-2e_j}$. (c) By [[S34250]](a) the two terms share a Hermitian $Q$ with nonzero $X$-part $v$; by (a) and optimality $v$ is block-even (the pair form of [[S0316]]), so some block has $|v\cap B_j|\ge2$, and (b) applies with $T_{Q,1}\supseteq\{t,u\}$.

Compared with [[S35821]] (layer 2, round 54 line 02), the partner notion is weaker: any shared non-diagonal Pauli, not only $X$-weight $\ge3$. At $k=1$ it says optimal decompositions of $W_m$ have no two terms sharing a non-diagonal Pauli. (b) at $k=2$ is the drop cap [[S0363]]; (a) is the odd case of [[S33801]] transported to blocks. Used by [[S36132]].

## Evidence

`attacks/round54-second-layer/11-higher-layers.md`, Section 1.1 (Lemma A), tests in Section 1.8 ($W_4^{\otimes3}$ and pairing decompositions, both tight).

## History

- 2026-11-22 created in round 54 by line 11.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/13-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
