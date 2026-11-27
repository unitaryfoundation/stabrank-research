---
id: S38373
aliases: [S38373]
kind: question
title: Q - sum-free Z_q-gons of W_m - is W_m = (1/q) sum_alpha X^(alpha) with X^(alpha) = 0 off a set A free of solutions to s1+s2+s3 = 0 and sum over nontrivial characters of chi(eta^(chi))^3 <= m^(2+eps), infinitely often for every eps?
status: stated
priority: parked
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0030, S38370]
assumes: []
concludes: []
related: [S38371, S38372, S38190, S38192, S38090, S0338, S37700]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, junk, code, upper-bound, open, adversary]
lean:
statement_sha: 1805f8451168c151
---

## Statement

For a prime $q$ and vectors $X^{(\alpha)}$ ($\alpha\in\mathbb Z_q$) on $m$ qubits put $\eta^{(\chi)}=\frac1q\sum_\alpha\overline{\chi(\alpha)}X^{(\alpha)}$ for characters $\chi$ of $\mathbb Z_q$. Is it true that for every $\epsilon>0$ there are infinitely many $m$, a prime $q$, a set $A\subseteq\mathbb Z_q$ containing no $s_1,s_2,s_3$ with $s_1+s_2+s_3\equiv0\pmod q$, and vectors $X^{(\alpha)}$ with $X^{(\alpha)}=0$ for $\alpha\notin A$, such that $W_m=\frac1q\sum_\alpha X^{(\alpha)}$ and
$$\sum_{\chi\ne1}\chi\big(\eta^{(\chi)}\big)^3\ <\ m^{2+\epsilon}\ ?$$

## Description

The junk-code family that the counting barrier [[S38370]] does not cover. By the $\mathbb Z_q$ version of the junk-code identity of [[S38090]] (file Section 1.4), the parity-check code $\{s_1+s_2+s_3=0\}$ has dual $\{(\chi,\chi,\chi)\}$ and, when $A$ is sum-free, no product pieces at all: $W_m^{\otimes3}=-\sum_{\chi\ne1}(\eta^{(\chi)})^{\otimes3}$. A positive answer therefore gives $\chi(W_m^{\otimes3})<m^{2+\epsilon}$ infinitely often for every $\epsilon$, which is the necessary condition for any refutation of TG$'$ ([[S38190]]; a violation needs height $\ge2$ by [[S37700]] and then $\chi(W_m^{\otimes3})<m^{2+\epsilon}$) and refutes the hypothesis of [[S38192]]. If moreover $-2A\cap A=\emptyset$ (true for the middle third $q/3<\alpha<2q/3$), the code $\{(s,-2s)\}$ gives $W_m^{\otimes2}=-\sum_{\chi\ne1}\eta^{(\chi^2)}\otimes\eta^{(\chi)}$, so $\chi(W_m^{\otimes2})\le\sum_{\chi\ne1}\chi(\eta^{(\chi)})^2$: with stabilizer junks both heights get the same upper bound $q-1$, the exact shape of a stagnating step.

Restatement check. (1) A positive answer does not by itself refute TG$'$: that needs a lower bound on $\chi(W_m^{\otimes j})$ within $1+\delta$ of the upper bound. (2) Not excluded by the second-layer conjecture [[S0338]]: for gons with all vertices nonzero and uniformly bounded vertex and junk ranks, S0338 does exclude it for $\epsilon<\frac25$ (file Section 1.4), but sum-free supports only force $\sum_{\chi\ne1}\chi(\eta^{(\chi)})^2\ge\chi(W_m^{\otimes2})$, compatible with S0338 when most junks have rank $O(1)$ and $q\approx m^2$. (3) Necessary conditions: $\sum_{\chi\ne1}\chi(\eta^{(\chi)})\ge\lceil m/2\rceil$ (a vanishing vertex expresses $W_m$ through the junks), $q-1\ge\chi(W_m^{\otimes3})\ge m^{32/25-o(1)}$ when all junks are stabilizer states ([[S37700]] twice), and by the uncertainty principle on $\mathbb Z_q$ every $e_i$ lies in the support of at least $q-|A|$ junks, so junks are near-full on the block, as [[S38372]] requires of any stagnating decomposition. (4) Over $G=\mathbb F_2^r$ the analogous sum-free choice (an affine hyperplane) makes the identity vacuous (junks cancel in pairs), which is why the question is posed for prime $q$. (5) Small $q$ is useless: at $q=2$ the only nonempty sum-free set is $\{1\}$, giving $\eta^{(\chi)}=-W_m$ and cost $\lceil m/2\rceil^3$; useful gons need $q\ge m^{32/25-o(1)}/\max_\chi\chi(\eta^{(\chi)})^3$.

## Evidence

`attacks/round58-tower-growth/04-tower-adversary.md`, Section 1.4.

## History

- 2026-11-23 created in round 58 by line 04 (tower adversary).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
