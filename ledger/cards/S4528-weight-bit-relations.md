---
id: S4528
aliases: [S4528]
kind: proposition
title: weight-digit relations - fs of (-1)^e_4 and zeta_8^|x| agree within a factor 4, and Q(n) <= 4 prod (1 + fs of (-1)^e_(2^j))
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S4481, S4527, S4529]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T16.md]
superseded_by:
tags: [weight-bits, T-state, round39]
lean:
statement_sha: d2bfadcf8954db93
---

## Statement

Let $Q(n)=\mathrm{fs}(|0^n\rangle)$ with $\mathbb Z_4$ phases. Let $E_j(n)$ be the full-support rank of $(-1)^{e_{2^j}}$ on $\mathbb F_2^n$. (a) The full-support rank of $\zeta_8^{|x|}$ lies between $\frac14E_2(n)$ and $4E_2(n)$. (b) For $m\ge3$ and $n<2^m$, $Q(n)\le4\prod_{j=2}^{m-1}(1+E_j(n))$. (c) For $2^j\le n$, $E_j(n)\ge Q(2^j)-1$.

## Description

Lucas: the digits of $|x|$ are $e_{2^j}(x)$ mod 2. (a) $\zeta_8^{|x|}=\zeta_8^{e_1}i^{e_2}(-1)^{e_4}$. (b) is a product of digit sieves. (c) is pinning to $\mathrm{AND}_{2^j}$. With (c), the bound in (b) is at least $4\prod_jQ(2^j)$, so it cannot beat the tower, and it reaches it only if $E_j(n)$ does not grow with $n$. The digits should be treated jointly, as in S4481.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Proposition 4.1.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T16.md`): Minor. Lucas digits, the three-factor identity, the sieve and the pinning to AND all check. Defect: sealed text leaves $Q$ undefined; it must be $\mathrm{fs}(\lvert0^n\rangle)$, not the real $Q$ of S2303. |
- 2026-10-31 S4532 shows $Q(n)\ne2^{\lceil n/2\rceil}$, so the conditional remark in the Description has a false hypothesis.
