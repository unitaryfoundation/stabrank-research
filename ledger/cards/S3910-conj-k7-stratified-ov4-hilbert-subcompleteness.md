---
id: S3910
aliases: [S3910]
kind: conjecture
title: Fixed k = 7 stratified 4-overlap subcompleteness in Hilbert form
status: stated
priority: parked
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S0047, S2240, S3907, S3908]
assumes: []
concludes: []
related: [S3103, S3104, S3911, S3909, S3569, S3642, S3627, S0622, S0023]
proofs: []
referees: []
superseded_by:
tags: [conjecture, dicke-layer, k7, 4-overlap, super-quadratic, hilbert-function]
lean:
statement_sha: dcf4584eed05b975
---

## Statement

There are absolute constants $\delta\in(0,1)$, $C>0$ and $n_0\ge14$ such that for all $n\ge n_0$, every exact stabilizer decomposition of $\mathbf 1_{\Lambda_7}$ on $\mathbb F_2^n$ with coefficients in $\mathbb Q(i)$ and rank $\chi(D^n_7)$ can be turned, by adding or replacing at most $Cn^2$ stabilizer pieces, into an exact decomposition with coefficients in $\mathbb Q(i)$ satisfying one of:

(a) with $L,H,U_{\le T_*}$ at $T_*=\lceil\log_2\binom n7\rceil+17$ and $\mathcal E_4^{\mathrm{strat}}(H)$ as in S3907,
$$h_{(\mathcal E_4^{\mathrm{strat}}(H))^{\ge7}}(7)\le(1-\delta)\binom n7;$$

(b) with $L,H,U_{\le T_*^{(2)}}$ at $T_*^{(2)}=\lceil\log_2\binom n7\rceil+24$ and $\mathcal E_4^{\mathrm{cut}}(H):=\big(\mathrm{Ov}_3(H_{\ge3})\cap\mathrm{Ov}_4(H_{\ge1})\big)\setminus U_{\le T_*^{(2)}}$,
$$h_{(\mathcal E_4^{\mathrm{cut}}(H))^{\ge7}}(7)\le(1-\delta)\binom n7.$$
Here $S^{\ge7}=\{x\in S:|x|\ge7\}$ and $h$ is the Hilbert function of S0047 on subsets of $\mathbb F_2^n$.

## Description

Successor of S3103, restated with the Hilbert function. S3103 defines $h_{\mathcal E}(7):=|\mathcal E\cap\Lambda_7|$, which is not what the closure pairing delivers, so it does not reach S0622 (R16). With $\mathcal E$ for the locus of (a) or (b):
- This card implies S3103: $|\mathcal E\cap\Lambda_7|\le h_{\mathcal E^{\ge7}}(7)$, the layer points being independent.
- A bound $h_{\mathcal E}(7)\le(1-\delta)\binom n7$ on the whole locus implies this card.
- S3103 with constant $\delta$ plus $h_{\mathcal E^{>7}}(7)\le\frac\delta2\binom n7$ implies this card. That second bound, on the part of the locus strictly above the layer, is exactly what S3103 lacks. Points of weight $<7$ cost nothing, by S3621(2).
- It implies S0622 at $k=7$ and S0023 (S3911).

It is a real restriction, not a rephrasing of S3103. S3909 has layer count $0$ and Hilbert count at least $\binom n7$ on the same locus, for a non-minimal decomposition.

Not vacuous, and not equivalent to S0622. Rank-attaining decompositions always exist, so this asks a structural question about them even if $\chi(D^n_7)$ is large. S3642 and S3627 are vacuous when no cheap decomposition exists and are equivalent to S0622 at $k=7$. So S3910 implies S0622, which makes S3642, S3627 vacuous for $\epsilon<\frac13$, and the converse is not claimed. As a target S3642 is the weaker, and it sits one overlap higher.

What is known against a cheap proof. By S3569, $O(n^2\log n)$ coordinate subcubes form jump 4-cells whose cores exhaust $\Lambda_7$, so a support count cannot prove either form: any proof must charge the fourth piece arithmetically (note carried over from S3103). A proof must in addition control overlap points of weight $>7$.

The sealed thresholds of S3103 are kept so that the implication to S3103 is literal. S3907, S3908 hold at $T=24$, $T=31$, so a constant-threshold version would serve the reduction equally and lose the logarithm.

## Evidence

Stated in `attacks/round35-repair/W2-G-note.md`, section 5. No evidence in either direction.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3103.
- 2026-10-30 carried over from S3103: S3569 bounds the jump 4-cell covering number from above, so counting flats alone cannot close the combinatorial part of this conjecture.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
