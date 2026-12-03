---
id: S45583
aliases: [S45583]
kind: theorem
title: reduction - BWX_qp (S45580) implies EXT_gamma (S39565) for every gamma > 0, log2 S_opt(k) <= log2(4k) + A log2^a(36 k^3)
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45580-bwx-quasi-polynomial
uses: [S45582]
assumes: [S45580]
concludes: [S39565]
related: [S45100, S45102, S41800]
proofs: [attacks/auto-S45580-bwx-quasi-polynomial/README.md#02-corollaries]
referees: [attacks/auto-S45580-bwx-quasi-polynomial/referees.md#04-referee-s45583]
superseded_by:
tags: [reduction, rank-extent, lattice]
lean:
statement_sha: 5195bbe8310bed21
---

## Statement

If [[S45580]] (BWX_qp) holds with constants $(A,a)$, then $\log_2\mathcal S_{\rm opt}(k)\le\log_2(4k)+A\log_2^a(36k^3)$ for every $k\ge1$. Hence for every $\gamma>0$ there is $C_\gamma$ with $\log_2\mathcal S_{\rm opt}(k)\le C_\gamma k^\gamma$ for all $k\ge1$, and in particular [[S39565]] (EXT_gamma) holds.

## Description

**Proof** (`02-corollaries.md`, Proposition 3). The transfer lemma [[S45582]] with $\Phi(n,N)=2^{A\log_2^a(2(n+1)N)}$, evaluated at $n=m(k)\le4k^2-1$ and $N=9k/2$, so that $2(n+1)N\le36k^3$. The right side is $O(\log^ak)$.

**Compared with [[S45102]].** S45102 reaches EXT_gamma from BWX ([[S45100]]), a bound polynomial in $\|b\|$ and uniform in $n$. Here the bound may be quasi-polynomial in both $n$ and $\|b\|^2$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45580, PR 170, run 55).
- 2026-12-03 refereed by a fresh-context referee (`04-referee-S45583.md`): Correct. The referee could not open the card of [[S45580]] and checked BWX_qp in the form of `02-corollaries.md`, $\log_2\xi(b)\le A\log_2^a(2(n+1)\|b\|^2)$ with $A,a\ge1$ and $n\ge1$. The prover confirmed that this is the sealed Statement of S45580 word for word (the README's earlier $(1+\|b\|^2)$ variant is not the card). Status refereed.
