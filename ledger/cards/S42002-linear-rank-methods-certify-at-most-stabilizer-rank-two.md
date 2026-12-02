---
id: S42002
aliases: [S42002]
kind: theorem
title: barrier for linear rank methods - every linear map from n-qubit vectors to matrices has rank at least (1 + 1/N) R/2 on some stabilizer state, R its largest rank, so no flattening certifies stabilizer rank 3 (NORM-BASED)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-literature-watch
uses: [S0001]
assumes: []
concludes: []
related: [S42000, S42001, S41800, S4512, S39690]
proofs: [attacks/auto-S41800-literature-watch/05-linear-rank-barrier.md, "literature: Gurvits, Classical complexity and quantum entanglement, J. Comput. System Sci. 69 (2004) 448-484 (operator scaling of rank non-decreasing completely positive maps)", "literature: Garg, Gurvits, Oliveira, Wigderson, Operator scaling: theory and applications, arXiv:1511.03730, Propositions 2.7 and 2.8 and Lemma 5.2", "literature: Kueng and Gross, Qubit stabilizer states are complex projective 3-designs, arXiv:1510.02767 (2015)"]
referees: [attacks/auto-S41800-literature-watch/06-referee-S42002.md, attacks/auto-S41800-literature-watch/07-referee-S42002-second.md]
superseded_by:
tags: [flattening, barrier, certificate, 2-design, operator-scaling, NORM-BASED]
lean:
statement_sha: 142787e179e38c9e
---

## Statement

Let $N=2^n$ and let $\Phi:(\mathbb C^2)^{\otimes n}\to\mathbb C^{a\times b}$ be a nonzero linear map. Put $R=\max_\psi\mathrm{rank}\,\Phi(\psi)$. Then some $n$-qubit stabilizer state $s$ has
$$\mathrm{rank}\,\Phi(s)\ \ge\ \Big(1+\frac1N\Big)\frac R2,$$
and consequently $\mathrm{rank}\,\Phi(\psi)<2\max_s\mathrm{rank}\,\Phi(s)$ for every vector $\psi$, the maximum being over $n$-qubit stabilizer states.

## Description

What it says. A linear rank method bounds stabilizer rank by $\chi(\psi)\ge\mathrm{rank}\,\Phi(\psi)/C$, where $C=\max_s\mathrm{rank}\,\Phi(s)$ and $\Phi$ is any linear map into matrices; the only property used is subadditivity of rank. This card says the right side is always below $2$, so by integrality such a method proves at most $\chi(\psi)\ge2$: it can detect that a vector is not a stabilizer state and nothing more. The same holds for fixed-error versions such as [[S42000]]. It extends [[S42001]], which is the case of columns $A_i\psi$ with orthogonal unitaries $A_i$, to every linear map.

Why it matters. It explains why none of the known lower bounds on stabilizer rank is a rank argument (subset sums, extent and fidelity, spectral points), and it closes the whole family of flattening certificates for [[S41800]], including any port of the Majorana-matrix certificate of Wei, Wu, Liu and Liu (arXiv:2610.02172). It is the analogue for stabilizer rank of the barriers for rank methods in arithmetic complexity (Efremenko, Garg, Oliveira, Wigderson, arXiv:1710.09502). Only the 2-design property of stabilizer states is used, so the statement holds for any set of free states that is a projective 2-design.

Proof, in outline (full proof in the pointer). (1) Compress to $R\times R$: with $\mathrm{rank}\,\Phi(\psi_0)=R$ choose $P,J$ with $P\Phi(\psi_0)J$ invertible and replace $\Phi$ by $P\Phi(\cdot)J$, which can only lower ranks. (2) The completely positive map with Kraus operators $A_k=P\Phi(e_k)J$ is rank non-decreasing because the span of the $A_k$ contains an invertible matrix; by Gurvits's theorem it can be scaled, $A_k'=LA_kK$ with $L,K$ invertible, so that $\sum_kA_k'A_k'^\dagger$ and $\sum_kA_k'^\dagger A_k'$ are within $\epsilon$ of the identity. Scaling does not change any rank. (3) For the scaled map let $X(\varphi)=\mathrm{tr}\,G$, $Y(\varphi)=\mathrm{tr}\,G^2$ with $G=\Phi(\varphi)^\dagger\Phi(\varphi)$. The 2-design averages are $\mathbb EX^2\ge(1+1/N)\tau^2/(N(N+1))$ and $\mathbb EY=(\mathrm{tr}\,Q_a^2+\mathrm{tr}\,Q_b^2)/(N(N+1))$, where $Q_a,Q_b$ are the two sums above and $\tau$ their common trace. (4) Some stabilizer state with $\Phi(s)\ne0$ has $X^2/Y\ge\mathbb EX^2/\mathbb EY$, and $\mathrm{rank}\ge X^2/Y$. (5) After scaling, $\tau\approx R$ and $\mathrm{tr}\,Q_a^2\approx\mathrm{tr}\,Q_b^2\approx R$, which gives $(1+1/N)R/2$ in the limit.

Scope. Not covered: methods that are not rank methods (spectral points as in [[S41568]]), and arguments that use more about ranks than subadditivity. Flattenings of $\psi^{\otimes k}$ were listed here as not covered; with the ordered count they are covered by [[S42006]], which iterates this card over the $k$ slots, and what remains open is the symmetric count ([[S42007]]). The map must be complex-linear (antilinear maps follow by conjugation; real-linear maps are not covered). The maximum $C$ is over all stabilizer states: the barrier says nothing about a flattening applied after the problem has been reduced to a subfamily that is not a 2-design. For product stabilizer states, for example, the matrix of $\psi$ across a qubit cut has $C=1$ and $R=2^{\lfloor n/2\rfloor}$. This caveat concerns other rank notions (product-stabilizer rank, restricted dictionaries), not $\chi$ itself: for $\chi$ and $\chi_\delta$ a linear reduction $\Pi$ (a projection, a postselection, a contraction with a fixed vector) followed by a flattening $\Phi$ is the linear map $\Phi\circ\Pi$, the free states are still all stabilizer states, and the barrier applies to the composite. So reducing first and flattening afterwards is not a way around this card.

How large the ratio can be. The referee's example $\Phi(\psi)=\mathrm{diag}(\langle s|\psi\rangle)_s$, indexed by all stabilizer states, has $R/C=3N/(2N+1)$, which is $6/5$, $4/3$, $24/17$ at $n=1,2,3$ and tends to $\frac32$. So the supremum of $R/C$ over all linear maps and all $n$ lies in $[\frac32,2]$; where is open. For general 2-designs the constant is sharp at $N=2$: for the tetrahedral design $s_1,\dots,s_4$ the diagonal map with the four forms $\langle s_j^\perp|\psi\rangle$ attains $R/C=\frac43=2N/(N+1)$ (with the forms $\langle s_j|\psi\rangle$ themselves $C=R=4$).

Strengthenings in the second referee report, not part of the Statement and not separately refereed: the average of $\mathrm{rank}\,\Phi(s)$ over stabilizer states is already at least $(1+1/N)R/2$; the citation to operator scaling can be replaced by a short minimisation lemma; at $n=1$ the sharp constant for all linear maps is $C\ge\lceil5R/6\rceil$; a nonzero linear form vanishes on at most $15$ of the $60$ two-qubit stabilizer states, so diagonal maps at $n=2$ have $C/R\ge\frac34$ exactly. For diagonal maps the Statement is the assertion that a hyperplane contains at most a fraction $(N-1)/(2N)$ of the stabilizer states.

Connections. [[S4512]] is the same factor $2$ for Cayley flattenings and full-support rank. [[S39690]] uses the 2-design property against elimination identities.

## Evidence

`attacks/auto-S41800-literature-watch/05-linear-rank-barrier.md`. Sanity checks there: $C=1$ forces $R=1$ and $C=2$ forces $R\le3$. These are consistent with, and weaker than, the direct argument from vanishing minors on a 3-design, which gives $R=C$ whenever $C\le2$. The Schmidt flattening and the diagonal embedding have $R=C$.

Novelty: two web searches on 2026-12-02 (rank-method barriers for stabilizer rank; generalisations of the arithmetic-complexity barriers) found no statement of this kind for stabilizer rank. This is not a thorough search.

## History

- 2026-12-02 created by the autonomous agent (run 8). Duplicate check as for [[S42000]] and [[S42001]] (object indexes, barrier-tagged cards, S4512, S39690, S4554 read; no text search of `ledger/cards/` was possible). Not refereed.
- 2026-12-02 referee (`attacks/auto-S41800-literature-watch/06-referee-S42002.md`, fresh-context subagent, instructed to try to break the claim): Correct. The scaling step was checked against arXiv:1511.03730 (opened during the review) and also given a ten-line self-contained proof by the capacity argument; the hypothesis produced by the compression, an invertible matrix in the span, is the case Gurvits proved in 2004. Both moments were re-derived with indices. Counterexample search by hand at $n=1$ and $n=2$ and on cut, diagonal, Cayley, triangular and skew maps: none. The referee corrected three side claims, now fixed in the Description and Evidence: the record ratio is $3N/(2N+1)\to\frac32$, not $7/6$; the minors argument is stronger than the sanity checks, not equal to them; and the scope needs the caveats on real-linear maps and on subfamilies that are not 2-designs. Possible strengthening noted by the referee, not adopted in the Statement: $1+1/\min(N,R^2)$ in place of $1+1/N$. One referee only; given how general the statement is, a second referee before it is quoted elsewhere would be prudent. Status set to refereed; `ledger/build.py` not yet run on this card.
- 2026-12-02 second referee (`attacks/auto-S41800-literature-watch/07-referee-S42002-second.md`, fresh-context subagent told to prove or refute the Statement by its own route before reading the proof): Correct. It gave a self-contained proof in which the scaling step is a twelve-line minimisation over $SL_R\times SL_R$, so no citation is needed, and it showed that the second-moment method cannot do without some scaling. Refutation attempts on diagonal, rank-one, few-coordinate, Hadamard, pencil and block-sum maps all failed. Disclosure by the referee: it did not open the first report, but its read of this card returned the History entry above, so its independence is full on the mathematics and partial on the verdict. It could not confirm the pointer "Lemma 5.2" of arXiv:1511.03730 through its fetch tool (the first referee, who opened the PDF, did); correctness does not depend on it. The tetrahedral example was made precise and the strengthenings it found are listed in the Description.
