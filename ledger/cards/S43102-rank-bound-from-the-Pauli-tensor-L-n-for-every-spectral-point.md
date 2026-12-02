---
id: S43102
aliases: [S43102]
kind: theorem
title: Rank bound from the Pauli tensor L_n - log chi of a product of n non-stabilizer qubits is at least n (a d(B,C) + (d(A,B) + d(A,C))/2 - 1) with a = log2(4/3), for every spectral point
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-rectangular-exponent
uses: [S0001, S41561, S43100]
related: [S43103, S43104, S41568, S41818]
proofs: [attacks/auto-S41810-rectangular-exponent/README.md#01-proof, "literature: Y. Liu, H. Zhou, Exponential lower bounds on exact stabilizer rank of magic states, arXiv:2612.02236v1 (2026-12-01), Proposition A.1"]
referees: [attacks/auto-S41810-rectangular-exponent/referees.md#02-referee-s43102, attacks/auto-S41810-rectangular-exponent/referees.md#05-referee-s43102-second]
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor]
lean:
statement_sha: 8151d0a5282a3056
---

## Statement

Let $a=\log_2(4/3)$ and let $\phi$ be a spectral point on the party set $\{A,B,C\}$ ([[S41561]]). Let $\psi_1,\dots,\psi_n$ be single-qubit vectors, none of them a multiple of a stabilizer state. Then
$$\log_2\chi(\psi_1\otimes\dots\otimes\psi_n)\ \ge\ n\Big(a\,d_\phi(B,C)+\frac{d_\phi(A,B)+d_\phi(A,C)}2-1\Big).$$

## Description

The part of Proposition A.1 of Liu and Zhou (arXiv:2612.02236) that does not depend on [[S43101]]; it depends only on Li's inequality [[S43100]]. It turns any spectral point with $a\,d_\phi(B,C)+\frac12(d_\phi(A,B)+d_\phi(A,C))>1$ into an exponential lower bound on exact stabilizer rank, for products of arbitrary, possibly different, non-stabilizer qubits. [[S43103]] inserts the point of [[S43101]].

Proof in outline (`attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Sections 3 to 5). Write $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$. The tensor is
$$\mathcal L_n(\psi)=\sum_{g\in\{0,1,2\}^n}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C,\qquad P_g=\bigotimes_jP_{g_j},\quad(P_0,P_1,P_2)=(I,X,Z).$$
It is linear in $\psi$ and multiplicative on product states.

- On a stabilizer state $s$ the $3^n$ vectors $P_gs$ fall into at most $2^n$ orthogonal classes, so $\mathcal L_n(s)$ is a direct sum of EPR-type tensors on $B,C$ and $\phi(\mathcal L_n(s))=\sum_xm_x^{t_A}\le2^{n(1-t_A)}3^{nt_A}$.
- On one non-stabilizer qubit, $\psi$, $X\psi$ and $Z\psi$ are pairwise independent, and $\mathcal L_1(\psi)$ degenerates to the semidirect sum of $E_{AB}$ and $E_{AC}$ sharing $A$. By [[S43100]], $\phi(\mathcal L_1(\psi))\ge2^{t_A+(t_B+t_C)/2}$.
- A decomposition into $r$ stabilizer states gives $2^{n(t_A+(t_B+t_C)/2)}\le r\,2^{n(1-t_A)}3^{nt_A}$.

How it differs from [[S41568]]. That bound reads the state itself as a tripartite tensor and pays $2^{n/3}$; it needs a witness state prepared from many $T$ states, which is where the factor in $c_T$ is lost ([[S41809]]: $0.0134$). Here the tensor is built from the Pauli orbit of the state, each qubit contributes on its own, and no preparation circuit is needed.

The import [[S43100]] carries real weight: without it the degeneration of $\mathcal L_1(\psi)$ gives only $\max(2^{t_B},2^{t_C})$ and no positive rate. Both referees point out that it is itself a strong statement about matrix multiplication; applied to Strassen's tensor it gives $\omega\le3\log(q+1)/\log(2q)=2.3211$ at $q=3$ (Li, Example 2.2).

Limits. By [[S43104]] the rate, the bracket on the right side, is at most $\frac12(\omega_{\mathbb C}-2)$ and is positive only for a spectral point whose three distances sum to more than $2$. Nothing follows for approximate rank: the stabilizer bound uses exact stabilizer states and $\phi$ is not continuous. The paper states the result for factors on any number of qubits, through Reichardt's reduction to one qubit (arXiv:quant-ph/0411036, Appendix B), which was not read; for $d$-qubit states the ledger's own transfer is [[S0307]].

## Evidence

`attacks/auto-S41810-rectangular-exponent/README.md#01-proof`. The paper's displayed inequalities were read through a fetch agent; the proof in the note was written out independently, with an explicit degeneration in place of the paper's.

## History

- 2026-12-02 created from Liu–Zhou, arXiv:2612.02236v1, Appendix A. Searched before stating: the `t-state` and `exponent` cards around [[S41810]] and the cards citing [[S41561]] hold no bound of this form. Proof written by the carding session; not yet refereed.
- 2026-12-02 two referees, fresh-context subagents working independently (`attacks/auto-S41810-rectangular-exponent/referees.md#02-referee-s43102` and `attacks/auto-S41810-rectangular-exponent/referees.md#05-referee-s43102-second`): both Correct, given [[S43100]]. F1 to F4 were re-derived from the definition in [[S41561]], Lemma 1 was checked by hand on the six single-qubit stabilizer states and on a Bell state, and the degeneration of Lemma 2 was expanded term by term. Neither could test the bound where it has content: on every spectral point they could compute the right side is at most $0$. Status set to refereed. Description corrected after their remarks ("unconditional" replaced by the dependence on S43100; "rate" in Limits).
