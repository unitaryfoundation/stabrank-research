---
id: S34103
aliases: [S34103]
kind: proposition
title: skip states with light characters - chi(D^N_3 + c Z^J D^N_1) >= chi(D^(N-2-k)_3) and >= chi(D^(N-2)_3) - ceil(k/2), k = min(|J|, N-|J|); no bra untwists a heavy character
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0030, S33950]
assumes: []
concludes: []
related: [S33801, S34100]
proofs: [attacks/round52-first-rungs/46-skip-states-and-TD.md]
referees: [attacks/round52-first-rungs/51-referee-46.md]
superseded_by:
tags: [Dicke, third-layer, structure, barrier]
lean:
statement_sha: 301aba0dd3f18098
---

## Statement

Let $N\ge3$, $c\in\{\pm1,\pm i\}$, $J\subseteq[N]$ with $|J|=j$, $K=[N]\setminus J$, $k=\min(j,N-j)$, and $\psi_{c,J}=\delta_{N,3}+c\sum_{a\in K}e_a-c\sum_{a\in J}e_a$ (that is, $\delta_{N,3}+c\,Z^{\mathbf 1_J}\delta_{N,1}$). Then
(a) $\chi(\psi_{c,J})\ge\chi(D^{N-2-k}_3)$;
(b) if $j\le N-2$: $\chi(\psi_{c,J})\ge\chi\big(\delta_{N-2,3}-2c\sum_{a\in J}e_a\big)\ge\chi(D^{N-2}_3)-\lceil j/2\rceil$;
(c) if $j\ge2$ and $J'\subseteq J$ with $|J'|=j-2$: $\chi\big(\delta_{N,3}-2c\sum_{a\in J}e_a\big)\ge\chi(\psi_{c,J'})$, the right side on $N-2$ qubits;
(d) for every $\gamma\in\mathbb C^N$, every stabilizer state $\beta$ on a set $B\subseteq[N]$ of qubits with $\langle0_B|\beta\rangle\ne0$, and $R=[N]\setminus B$: the weight-$1$ part of $\langle\beta|_B(\delta_{N,3}+\sum_a\gamma_ae_a)$ is $\sum_{d\in R}(\beta_2+\overline{\beta(0)}\gamma_d)e_d$ with $\beta_2=\sum_{y\subseteq B,|y|=2}\overline{\beta(y)}$, and its weight-$3$ part is $\overline{\beta(0)}\delta_{R,3}$.

## Description

The skip states of [[S33950]] (which by that card reduce to these, $c\in\{1,i\}$, $j\le N/2$). Line 39's open statement SK asks $\chi(\psi_{c,J})\ge\chi(D^{N-c'}_3)$ for an absolute $c'$. (a) proves it, with $c'=k+2$, whenever the character has bounded weight or co-weight: restrict $x_J=0$, then apply $\langle00|-c\langle11|$ to two qubits of $K$. In particular it holds for $\delta_{N,3}+c\,\delta_{N,1}$ with $c'=2$, which covers the tile twists $X_aX_b$, $Y_aY_b$. (b) improves line 39's loss $\lceil N/2\rceil$ to $\lceil\lfloor N/2\rfloor/2\rceil$ (same bra without restricting $J$, then $\chi(W_j)=\lceil j/2\rceil$, [[S0030]]). (c) shows the skip states and the one-sided states $\delta_{M,3}+2c\,\delta_{J,1}$ are equivalent up to two qubits. (d) is a barrier for this method: a bra on a sub-register leaves the weight-1 vector $\gamma|_R$ up to an additive constant, so the image is a multiple of $\delta_{R,3}$ plus a weight-0 term only if $\gamma$ is constant on $R$. For a character with $k\to\infty$ no single restriction untwists it. SK for $k\to\infty$ is open (uncarded). It is no longer needed: [[S34100]] bounds the projected state directly, using its second slice.

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Section 1.3 (Proposition 4).

## History

- 2026-11-22 created in round 52 by line 46.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/51-referee-46.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
