---
id: S38820
aliases: [S38820]
kind: theorem
title: Linear kernel law (corrected S38604) - dim V >= q h + E dim(V cap ker F) for any distribution of stabilizer-preserving maps; kills, merges, dependences; superadditive over direct sums; averaged-to-pointwise step for delta' > 0 and V nonzero
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S38600]
assumes: []
concludes: []
related: [S38604, S38332, S38252, S38250, S38331, S38605, S38607, S38614, S38601]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md, attacks/round59-bk-star/07-referee-01.md]
referees: [attacks/auto-S38820-referee-linear-kernel-law/referees.md#01-referee-s38820]
superseded_by:
tags: [W-tower, kernel, merge, averaging, gain-law]
lean:
statement_sha: 5a3878db3687d1d8
---

## Statement

Let $V$ be a linear space spanned by stabilizer states, $\Theta\in V$, $h\ge0$, and $\mathcal D$ a probability distribution on a finite set of linear maps each sending every stabilizer state to a stabilizer state or $0$; put $q=\Pr_{F\sim\mathcal D}[\chi(F\Theta)\ge h]$. Then:
(i) $\dim V\ge q\,h+\mathbb E_{F\sim\mathcal D}\dim(V\cap\ker F)$;
(ii) if $T$ is a basis of $V$ consisting of stabilizer states, then for every such $F$, $\dim(V\cap\ker F)=|\{t\in T:Ft=0\}|+(N-\rho)+(\rho-\dim F(V))$, where $N$ is the number of $t\in T$ with $Ft\ne0$ and $\rho$ the number of distinct one-dimensional subspaces containing a nonzero $Ft$, and all three terms are $\ge0$;
(iii) if $U_1,\dots,U_k\subseteq V$ are subspaces whose sum is direct, then $\dim(V\cap\ker F)\ge\sum_l\dim(U_l\cap\ker F)$ for every linear map $F$;
(iv) for every real $\delta'>0$: if $V\ne\{0\}$ and $\mathbb E_{F\sim\mathcal D}\dim(V\cap\ker F)\ge(\delta'+1-q)\dim V$, then some $F$ in the support of $\mathcal D$ with $\chi(F\Theta)\ge h$ has $\dim(V\cap\ker F)\ge\delta'\dim V$.

## Description

Supersedes S38604, whose item (iv) left $\delta'$ unquantified. For $\delta'\le0$ that item is false: take $h=1$, $V\ne\{0\}$, and $\mathcal D$ the point mass at the zero map (which is admissible), so that $q=0$ and the hypothesis holds, but no map in the support is good. For $V=\{0\}$, $\Theta=0$, $h>0$ it is also false. Items (i)-(iii) are unchanged; (iii) needs no admissibility.

Proof.
- (i) Rank-nullity for each $F$, averaged. On the event $\chi(F\Theta)\ge h$, $\dim F(V)\ge\chi(F\Theta)\ge h$ by S38600; elsewhere $\dim F(V)\ge0$.
- (ii) Identify $V$ with $\mathbb C^T$. The kernel contains the killed coordinates, and the quotient is the relation space of the $N$ surviving images, of dimension $N-\dim F(V)$; one representative per ray spans $F(V)$.
- (iii) The $U_l\cap\ker F$ lie in $V\cap\ker F$, and their sum is direct.
- (iv) $\mathbb E[\mathbf 1_{\rm good}\dim(V\cap\ker F)]\ge\mathbb E\dim(V\cap\ker F)-(1-q)\dim V\ge\delta'\dim V>0$. So a good $F$ exists in the support, and $\max_{\rm good}\dim(V\cap\ker F)\ge\mathbb E[\mathbf 1_{\rm good}\dim(V\cap\ker F)]$.

Instances with $\Theta=W_m\otimes\Psi$ and $h=\chi(\Psi)$:
- Uniform stabilizer bras on the block ($q\ge1-\frac{40}m$, S38331(iii)) give Theorem RB (S38332) for independent decompositions, plus a merge term and a dependence term.
- Round 58 line 01's distribution ($q=1$) gives S38252 plus the same two terms.
- Flat bras over the odd-weight strings supported in $I$, with $|I|$ odd and any $\mathbb Z_4$-quadratic phase, have $q=1$.
- Twisted contractions S38250 with $\alpha\in\{\pm1,\pm i\}$ and $Q$ in the Pauli group have $q=1$.

With (iii) applied to arbitrary independent vectors this gives the code-skeleton law S38607. Every use in round 59 line 01 (S38605, S38607, S38609, S38614) has $\delta'=cm^{-\theta}>0$ and $V\ni\Phi\ne0$, so it is covered.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.2; `attacks/round59-bk-star/07-referee-01.md` §1.3 (re-derivation, counterexample to the unquantified S38604(iv), checks that RB and S38252 are the kill part).

## History

- 2026-11-23 created in round 59 by referee 07 (file 07) to supersede S38604.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
- 2026-12-02 refereed by agent E's fresh referee (claim S38820, PR 55): `attacks/auto-S38820-referee-linear-kernel-law/referees.md#01-referee-s38820`, verdict Correct, with wording issues only and no gap. (1) $\chi(0)=0$ (the empty sum, the literal reading of [[S0001]]) is load-bearing for (i) and for the counterexamples above. (2) Read $V$ as a space of vectors on $n$ qubits and each map as going from vectors on those $n$ qubits to vectors on some qubit set, as in [[S38600]]. (3) "Stabilizer state" is up to a nonzero scalar, which the bra instances need. (4) (ii) holds for every linear map and every basis $T$, and only (i) uses admissibility.
