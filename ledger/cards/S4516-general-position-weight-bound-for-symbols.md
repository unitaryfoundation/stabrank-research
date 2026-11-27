---
id: S4516
aliases: [S4516]
kind: theorem
title: General-position weight bound - symbols in a coset of a group with independent products up to degree e0 need 2^e0 terms to reach m^(2 e0)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S4515]
assumes: []
concludes: []
related: [S4374, S2107, S4513]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T14.md]
superseded_by:
tags: [full-support, symbol, reed-muller, general-position, round39]
lean:
statement_sha: dcacd482a49ed5cf
---

## Statement

Let $\mathfrak m=(\xi_1,\dots,\xi_n)\subset\mathcal A_n$ (S4515). For an alternating $\omega$ over $\mathbb F_2$ put $E(\omega)=\prod_{k<l}(1+\omega_{kl}\xi_k\xi_l)$, the symbol of the real phase of form $\omega$, and regard $\omega$ also as the element $\sum_{k<l}\omega_{kl}\xi_k\xi_l$ of $\mathcal A_n$. Let $\omega_1,\dots,\omega_d$ be $\mathbb F_2$-independent, $\mathcal H=\langle\omega_c\rangle$, $e_0\ge1$, and suppose for each $1\le e<e_0$ the $\binom de$ products $\prod_{c\in C}\omega_c$, $|C|=e$, are $\mathbb F_2$-independent in $\mathcal A_n$. If $\mathcal S$ is a nonempty subset of a coset of $\mathcal H$ with $\sum_{\omega\in\mathcal S}E(\omega)\in\mathfrak m^{2e_0}$, then $|\mathcal S|\ge2^{e_0}$.

## Description

A word in the group algebra of $\mathcal H$ whose image starts in degree at least $2e_0$ lies in the $e_0$-th power of the augmentation ideal, a Reed-Muller code of minimum weight $2^{e_0}$. It applies to the forms of odd multiplicity in the top coefficient level $J$ of a real decomposition (S4515). Tight on the tensor decomposition ($\omega_c=\xi_{2c-1}\xi_{2c}$, $d=e_0=n/2$). The hypothesis is needed: $\omega_1=\xi_1\xi_2$, $\omega_2=\xi_1\xi_3$ have zero product, and 4 terms give sum $0$.

Heuristic only: products of $d$ forms can stay independent up to degree about $n^2/(4d)$ up to constants, and with $d\approx s$ this reads $s\log_2s\gtrsim n^2$, the uncertainty exponent again. Going past it needs words whose leading form dies in the Pluecker-type relations of $\ker\Theta$.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Theorem 4.3.

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T14.md`): Correct. $z$-basis leading-term argument and Reed-Muller weight induction both hold. The note's extra hypothesis $2e_0\le n$ is never used, so the sealed text without it is proved. $d=0$, $d<e_0$, $e_0=1$ checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
