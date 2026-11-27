---
id: S4512
aliases: [S4512]
kind: theorem
title: Cayley flattening rank cap - on any A x B some phase has rank at least |A||B|/(|A|+|B|-1), so rank subadditivity proves at most fs >= 2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S4511, S4514, S2303]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T13.md]
superseded_by:
tags: [full-support, flattening, barrier, johnson-scheme, round39]
lean:
statement_sha: 22213c177a258c2d
---

## Statement

For nonempty $A,B\subseteq\mathbb F_2^n$ and $f:\mathbb F_2^n\to\mathbb C$ let $M_f^{A,B}=[f(a\oplus b)]_{a\in A,b\in B}$. There is a phase $\phi=i^{x^TSx}$ with
$$\mathrm{rank}\,M_\phi^{A,B}\ge\frac{|A||B|}{|A|+|B|-1}>\frac12\min(|A|,|B|).$$
Consequently $\mathrm{rank}\,M_f^{A,B}<2\max_\phi\mathrm{rank}\,M_\phi^{A,B}$ for every $f$.

## Description

So the inequality $\mathrm{rank}\,M_t\le\mathrm{fs}(t)\max_\phi\mathrm{rank}\,M_\phi$ never gives more than $\mathrm{fs}(t)\ge2$, on any pair of sets. The large rank of Johnson-scheme matrices $M_t$ on low-weight layers is matched by phases.

Proof: for $\bar S$ uniform symmetric, $M_\phi$ is a unit-diagonal conjugate of $H(a,b)=(-1)^{a^T\bar Sb}$. Since $\mathbb E(-1)^{u^T\bar Sv}=\mathbf 1[u=0\text{ or }v=0]$, $\mathbb E\|HH^T\|_F^2=|A||B|(|A|+|B|-1)$. Then use $\mathrm{rank}\,H\ge(\mathrm{tr}\,HH^T)^2/\|HH^T\|_F^2$.

Check: $A=B=\{0,u\}$ gives rank 2, realised by $\phi(u)=i$.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Theorem 2.1.

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T13.md`): Correct. $\mathbb E(-1)^{u^T\bar Sv}=\mathbf 1[u=0\text{ or }v=0]$, second moment $\lvert A\rvert\lvert B\rvert(\lvert A\rvert+\lvert B\rvert-1)$, Cauchy-Schwarz on eigenvalues, strict $>\frac12\min$: all rechecked, including $\l
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
