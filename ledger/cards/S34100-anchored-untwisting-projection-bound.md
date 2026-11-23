---
id: S34100
aliases: [S34100]
kind: theorem
title: anchored untwisting - for every Pauli Q of X-weight 2, chi((I + eps Q) D^n_3) >= chi(D^(n-5)_3), so an anchored stabilizer is shared by at most |T| - chi(D^(n-5)_3) terms
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0373, S33801]
assumes: []
concludes: []
related: [S33800, S33802, S33803, S33804, S33950, S34101, S34103]
proofs: [attacks/round52-first-rungs/46-skip-states-and-TD.md]
referees: [attacks/round52-first-rungs/51-referee-46.md]
superseded_by:
tags: [Dicke, third-layer, structure, projection]
lean:
statement_sha: e837584fb9232bec
---

## Statement

Let $n\ge5$, $\delta_{n,3}=\sum_{|x|=3}|x\rangle$, $a\ne b$ in $[n]$, $\omega\ne0$, $z\in\mathbb F_2^n$, and let $Q=\omega X_aX_bZ^z$, so $Q|x\rangle=\omega(-1)^{z\cdot x}|x+e_a+e_b\rangle$. Then for $\epsilon\in\{\pm1\}$,
$$\chi\Big(\tfrac12(I+\epsilon Q)\,\delta_{n,3}\Big)\ \ge\ \chi(D^{n-5}_3),$$
with $\chi(D^k_3)=0$ for $k<3$. Consequently, if $Q$ is Hermitian, $\lambda\in\{\pm1\}$, and $T$ is a finite set of stabilizer states with $\delta_{n,3}\in\operatorname{span}T$, then at most $|T|-\chi(D^{n-5}_3)$ elements $s\in T$ satisfy $Qs=\lambda s$.

## Description

Closes the anchored case ($X$-weight $2$, the column-class twists of [[S33800]]) left open by [[S33801]](iv). Line 39 bounded $\chi(\Pi_Q\delta_{n,3})$ below by the skip state $\langle00|_{ab}\Pi_Q\delta_{n,3}=\frac12(\delta_{n-2,3}+cZ^{z'}\delta_{n-2,1})$ ([[S33950]]) and needed the open statement SK ($\sigma(N)\ge\chi(D^{N-c}_3)$) to continue. This card avoids SK. Keep the whole projected state: $2\langle0|_a\Pi^\epsilon_Q\delta_{n,3}=|0\rangle_b(\delta_{R,3}+c_1Z^{z_R}\delta_{R,1})+|1\rangle_b(\delta_{R,2}+c_2Z^{z_R}\delta_{R,2})$ on $R=[n]\setminus\{a,b\}$, with $c_1=\epsilon\omega(-1)^{z_a+z_b}$, $c_2=\epsilon\omega(-1)^{z_a}$. Both slices carry the same character. The stabilizer bra $\langle00|_{bd}+\mu\langle11|_{bd}$, $d\in R$, $\mu=-(-1)^{z_b+z_d}$, combines $\langle0|_d$ of the first slice with $\langle1|_d$ of the second and cancels the twisted weight-1 part exactly, leaving the symmetric $\delta_{R',3}+\mu\delta_{R',1}$. Then $\langle00|_{ef}-\mu\langle11|_{ef}$ gives $\delta_{n-5,3}$. Bras and restrictions never increase $\chi$, and $\Pi^{-\lambda}_Q$ kills exactly the $\lambda$-eigenvectors (projection lemma, Note 0 Lemma 1). Hand check at $n=8$, $Q=X_1X_2Z_3$ in the route file.

With [[S33801]](i)–(ii) this bounds the sharing of every non-diagonal Pauli ([[S34101]]) and extends [[S33802]] and [[S33804]] to anchored twists ([[S34102]]). The skip state itself (SK) is settled only for light characters ([[S34103]]). The same untwisting works for $X$-weight $2$ at every layer $k$ with an $O(k)$-qubit loss (route file, Section 2 item 7, SKETCH, not part of this card).

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Section 1.1 (Theorem 1, proof, hand check).

## History

- 2026-11-22 created in round 52 by line 46.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/51-referee-46.md (fixes listed there).
