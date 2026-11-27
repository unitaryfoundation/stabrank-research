---
id: S0621
aliases: [S0621]
kind: theorem
title: Cor 10.2 at layer k - spans of dimension <= n^(2+eps) containing 1_{Lambda_k} have depth > (2/k)(T+1-a_N)-3 at every T <= n^(1-2/k-eps'), eps' > eps/k
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0041, S0047, S0100, S0620, S4170, S4234]
assumes: []
concludes: []
related: [S0111, S0357, S0065]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, Dicke, general-k]
lean:
statement_sha: 88069519889e3594
---

## Statement

Fix $k\ge3$, $\epsilon\ge0$ and $\epsilon/k<\epsilon'<1-\frac2k$. If $M\le n^{2+\epsilon}$ and $T\le n^{1-2/k-\epsilon'}$ is an integer, then $M\,D_k(T)\le(2k)^kn^{\epsilon-k\epsilon'}\binom nk$. Hence for $n\ge n_0(k,\epsilon,\epsilon')$: every exact decomposition of $\mathbf 1_{\Lambda_k}$ with $M\le n^{2+\epsilon}$ pieces has $|\mathrm{Deep}_T|\ge(1-(2k)^kn^{\epsilon-k\epsilon'})\binom nk$ at every such $T$ (route 10 Cor 10.2), and every stabilizer-spanned $V\ni\mathbf 1_{\Lambda_k}$ with $\dim V\le n^{2+\epsilon}$ has $e^{\min}(V,\mathbf 1_{\Lambda_k})>\frac2k(T+1-a_N)-3$ at every such $T$, in particular $e^{\min}(V,\mathbf 1_{\Lambda_k})\ge\frac1kn^{1-2/k-\epsilon'}$.

## Description

The general-$k$ form of the exact residual [[S0054]] (stated there at $k=5$, range $T\le n^{3/5-\epsilon}$). The only $k=5$ ingredient of route 24's Cor 10.2 was its final count; with $D_k(T)\le(T+1)^k$ and $\binom nk\ge(n/k)^k$ the count is $(2k)^kn^{\epsilon-k\epsilon'}$. The range is empty at $k=2$: the method needs $k\ge3$. Constants: rate $\frac2k$ per dimension (twisted Gauss sums), offset $a_N-1$ (isolating product), additive $-3$. The optional shell $\{|x|\le k-1\}$ costs $D_{k-1}(n)\le(2k)^kN/n=o(N)$.

Referee notes (route 09). (i) $T$ ranges over integers $0\le T\le n^{1-2/k-\epsilon'}$ (a threshold dimension); the count $(2k)^kn^{\epsilon-k\epsilon'}$ holds on that whole range, $T=0$ included, since $k\epsilon'\le k-2$. (ii) The card [[S0054]] states only $k=5$; the deep-points clause uses the proof text of route 10 (`attacks/round24-k5/10-exact.md` §1: Lemma 10.0, Thm 10.1(1), Cor 10.2), which is valid at every $k\ge2$ and is re-derived in `attacks/round29-depth/09-referee-01.md` §2. Only Cor 10.2's inequality $N\le|\mathrm{Deep}_T|+\sum_{\rm low}D_k(d_l)$ is used; it does not depend on the coefficients, so it holds for every exact decomposition. (iii) The depth clause follows from [[S0620]] alone.

## Evidence

`attacks/round29-depth/01-general-k.md` §1 (audit) and §2, Corollary 2.2.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §2, §4; referee notes added to Description). Status set to refereed.
- 2026-10-30 $k\ge3$: threshold of S4170(4); attacks/round36-referee/Y1-report.md.
- 2026-10-31 Takes Cor 10.2 at general $k$, now sealed as S4234 clause 3; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
