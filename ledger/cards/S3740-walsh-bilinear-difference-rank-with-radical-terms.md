---
id: S3740
aliases: [S3740]
kind: proposition
title: Rank of the difference of Walsh bilinear forms with the radical terms t_1(B) + t_2(B)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3507, S3510]
assumes: []
concludes: []
related: [S3511, S2322, S3508, S3741, S3742]
proofs: [attacks/round35-repair/succ-13-15-note.md#s3740]
referees: [attacks/round37-referee/referee-R04.md]
superseded_by:
tags: [stabilizer-rank, symplectic, walsh-hadamard, qup]
lean:
statement_sha: 840f23e8c3bdc994
---

## Statement

Let $s_1,s_2$ be computational-basis stabilizer states with directions $U_1,U_2\le\mathbb F_2^n$ of codimensions $t_{0,1},t_{0,2}$ and forms $Q_1,Q_2$ as in [[S3507]], let $B\in\mathrm{Sym}_n(\mathbb F_2)$, let $t_l(B)=\dim\ker((Q_l+B)|_{U_l})$, and put $r_{12}:=\mathrm{rk}_{\mathbb F_2}((Q_1-Q_2)|_{U_1\cap U_2})$. For every choice of complements of the radicals in $U_1,U_2$, the Walsh bilinear forms $M^{(1)},M^{(2)}$ of [[S3507]](3) along those complements satisfy
$$\mathrm{rk}_{\mathbb F_2}\big(M^{(1)}-M^{(2)}\big)\le 2(t_{0,1}+t_{0,2})+2\big(t_1(B)+t_2(B)\big)+r_{12}.$$

## Description

Corrected form of the rank clause of the refuted [[S3511]]. The root claimed $\le 4c+r_0$ with no dependence on $B$: its proof applied [[S3510]] to $W=\widetilde U_1\cap\widetilde U_2$ and then lost the codimension of $\widetilde U_l$ in $U_l$. Here $\widetilde U_l$ has codimension $t_{0,l}+t_l(B)$ in $\mathbb F_2^n$, so both terms of [[S3510]] are bounded by these sums, and $(Q_1-Q_2)|_W$ is a restriction of $(Q_1-Q_2)|_{U_1\cap U_2}$. The hypothesis that the pieces come from a Dicke decomposition is not needed and is dropped, as is the citation of `S2303`, which contains nothing on outside protrusion.

The term $t_1(B)+t_2(B)$ cannot be dropped when complements are arbitrary: at $n=2$, $Q_1=\mathrm{diag}(1,0)$, $Q_2=0$, $B=\mathrm{diag}(0,1)$, $\widetilde U_2=\langle e_1+e_2\rangle$ the rank is 2 while $4c+r_0=1$. The complement matters: $\widetilde U_2=\langle e_2\rangle$ gives rank 1 (note, remark 1).

For the $B$ of [[S2322]](2), $\sum_l(2^{t_l(B)}-1)\le M-1$, so at most $(M-1)/(2^a-1)$ pieces have $t_l(B)\ge a$. So the bound is $O(1)$ for most pieces of such a $B$, not for every $B$.

## Evidence

Proof in `attacks/round35-repair/succ-13-15-note.md`, section S3740.

## History

- 2026-10-30 created in round 35 by agent succ-13-15 as a successor of S3511.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R04.md`): Correct. Dimension count gives $\tilde d_1-d_{12}\le t_{0,2}+t_2(B)$ and its mirror; S3510 rederived by hand for $W=\widetilde U_1\cap\widetilde U_2$; restriction cannot raise rank; every complement is non-degenerate. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
