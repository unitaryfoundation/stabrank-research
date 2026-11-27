---
id: S1044
aliases: [S1044]
kind: lemma
title: mod-p ranks of at most k vectors with entries of modulus <= 1 are exact when k^k < p (p = 65537 handles k <= 6)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: []
assumes: []
concludes: []
related: [S1042]
proofs: [attacks/round29-depth/22-A01-four.md]
referees: [attacks/round29-depth/49-referee-22.md]
superseded_by:
tags: [exact, computation, lemma, round29]
lean:
statement_sha: 3a8f9d14efebc180
---

## Statement

Let $p\equiv1\pmod 4$ be prime and $\mathfrak p\subset\mathbb Z[i]$ a prime above $p$ (so $\mathbb Z[i]/\mathfrak p=\mathbb F_p$). If $v_1,\dots,v_m\in\mathbb Z[i]^N$ have all entries of modulus $\le1$ and $k^k<p$, then $\min(\mathrm{rank}_{\mathbb F_p}(\bar v_1,\dots,\bar v_m),k)=\min(\mathrm{rank}_{\mathbb Q(i)}(v_1,\dots,v_m),k)$, where $\bar v$ is the reduction mod $\mathfrak p$; in particular the two ranks agree when $m\le k$. For $p=65537$ this holds with $k=6$.

## Description

Reduction never raises rank (a minor vanishing over $\mathbb Z[i]$ vanishes mod $\mathfrak p$). If the rank over $\mathbb Q(i)$ is $\ge r$ with $r\le k$, some $r\times r$ minor $\Delta$ is nonzero, and by Hadamard's inequality $|\Delta|\le r^{r/2}$, so its norm satisfies $0<N(\Delta)\le r^r\le k^k<p=N(\mathfrak p)$, hence $\mathfrak p\nmid\Delta$ and the minor survives reduction. Stabilizer rays (entries in $\{0\}\cup\mu_4$) and $0/1$ targets satisfy the hypothesis, so all "is this ray in the span of these few rays" tests of a stabilizer-span enumeration can be done modulo one 17-bit prime with table inverses and no exactness loss; used in [[S1042]] (all tests involve at most 5 vectors).

## Evidence

- `attacks/round29-depth/22-A01-four.md` Lemma 2.1; `scripts/r29_22_u4.c`.

## History

- 2026-10-10 created in round 29 by route 22.
- 2026-10-10 refereed Correct by round 29 route 49 (`attacks/round29-depth/49-referee-22.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
