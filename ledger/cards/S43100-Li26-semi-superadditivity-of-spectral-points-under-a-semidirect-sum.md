---
id: S43100
aliases: [S43100]
kind: theorem
title: Li26 semi-superadditivity - phi(U+V)^(1/t) >= phi(U)^(1/t) + phi(V)^(1/t) for a semidirect sum sharing party A, with t the spectral distance d(B,C)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-rectangular-exponent
uses: [S41561]
related: [S43102, S43103]
proofs: [attacks/auto-S41810-rectangular-exponent/README.md#01-proof, "literature: B. Li, Semidirect sums of tensors and the matrix multiplication exponent, arXiv:2611.04175v1 (2026-11-03), Theorem 2.8"]
referees: [attacks/auto-S41810-rectangular-exponent/referees.md#08-referee-s43100]
superseded_by:
tags: [asymptotic-spectrum, tensor, literature, semidirect-sum]
lean:
statement_sha: 5c3fc17bc44872c7
---

## Statement

Let $\phi$ be a spectral point on the party set $\{A,B,C\}$ ([[S41561]]) with $t=d_\phi(B,C)>0$. Let $U\in V_A\otimes V_B\otimes V_C$ and $V\in V_A\otimes W_B\otimes W_C$, and let $U+V$ denote their sum in $V_A\otimes(V_B\oplus W_B)\otimes(V_C\oplus W_C)$. Then
$$\phi(U+V)^{1/t}\ \ge\ \phi(U)^{1/t}+\phi(V)^{1/t}.$$

## Description

The tensor $U+V$ is a semidirect sum: a direct sum at $B$ and $C$, with the space at $A$ shared. If $A$ were split as well, additivity would give $\phi(U+V)=\phi(U)+\phi(V)$; sharing $A$ can only lower the value, and the theorem says by how much at most. The exponent is the price of an EPR pair between the two parties that are not shared. Example: $U=V=$ a product vector gives $E_{BC}$ with $\phi=2^t$, so the inequality is sharp.

Theorem 2.8 of Li, in the paper's notation $\phi(T\boxplus_{\kappa+1}S)^{1/\theta_\kappa}\ge\phi(T)^{1/\theta_\kappa}+\phi(S)^{1/\theta_\kappa}$, where $\phi(\langle E,H,L\rangle)=E^{\theta_1}H^{\theta_2}L^{\theta_3}$; $\theta_\kappa$ is the spectral distance between the two modes that are not shared. It follows from the untwisting lemma (Theorem 2.1 there): a semidirect sum of $q$ isomorphic copies of $T$ asymptotically restricts to $E^{(q)}_{BC}\otimes T$. Li's paper is an exposition of the technique behind the upper bound $\omega\le9/4$ of the OpenAI preprints; this theorem is ordinary tensor mathematics and does not depend on those preprints.

Used in [[S43102]], where it gives the lower bound on the value of one non-stabilizer qubit.

## Evidence

`attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Section 1: the translation of notation and what was read. Lemma 2.3, Theorem 2.1 and Theorem 2.7 (the same inequality for the Coppersmith–Winograd value) were read in full and no gap was found; Theorem 2.8 is stated in the paper with "the proof is almost identical" and the adaptation to a spectral point is sketched in the note.

## History

- 2026-12-02 created while carding Liu–Zhou, arXiv:2612.02236, Appendix A, where it is Theorem B. Searched before stating: no card on `main` mentions semidirect sums or arXiv:2611.04175. Declared proved on a reading of the source; not refereed.
- 2026-12-02 referee (`attacks/auto-S41810-rectangular-exponent/referees.md#08-referee-s43100`, fresh-context subagent, read pages 1 to 11 of the paper): Correct. The translation of notation is confirmed, Lemma 2.3, Theorem 2.1, Lemma 2.6 and Theorem 2.7 were recomputed, and since the paper gives no proof of Theorem 2.8 the report contains a self-contained proof of the Statement from the axioms of [[S41561]] (its Section 4, through a lemma $2q\,\phi(\sum_iT_i)\ge q^t\sum_i\phi(T_i)$ for $q$ summands sharing $A$). That section is the full proof in this repository. Status set to refereed.
