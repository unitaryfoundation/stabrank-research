---
id: S4514
aliases: [S4514]
kind: theorem
title: Cayley Smith-length cap - at depth D the test proves at most 2(D+1)/(D+1-log2 rho), at most 2(n+1) for D >= n
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S4512, S4511]
assumes: []
concludes: []
related: [S4511, S4513, S2107]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T13.md]
superseded_by:
tags: [full-support, flattening, smith-form, barrier, round39]
lean:
statement_sha: ad6ea033bf7019a9
---

## Statement

With $\ell_m$ as in S4511 and $M_f^{A,B}$ as in S4512, let $\rho=\max_\phi\mathrm{rank}\,M_\phi^{A,B}$, let $g$ be $R$-valued, and let $D\ge0$, $\mu\ge1$ be integers with $D+1>\log_2\rho$. Then there is a phase $\phi$ with
$$\frac{\ell_\mu(M_g^{A,B})}{\ell_{D+\mu}(M_\phi^{A,B})}\le\frac{\min(|A|,|B|)}{\rho\,(1-\log_2\rho/(D+1))}<\frac{2(D+1)}{D+1-\log_2\rho}.$$
In particular the right side is at most $2(n+1)$ when $D\ge n$, and at most $4$ when $D\ge n$ and $\rho\le2^{n/2}$.

## Description

Used at the global depth, a Cayley flattening with Smith length cannot prove more than $O(n)$, for any sets $A,B$. Every decomposition of $\delta_0$ has $D\ge n$ by S4510. So this route does not reach $n^2$. The escape is an effective depth below $\log_2\rho$, see S4513.

Proof: a nonzero $\rho$-minor of a $\pm1$ matrix has $\varpi$-valuation at most $\rho\log_2\rho$ by Hadamard, so by Markov at most $\rho\log_2\rho/(D+1)$ exponents exceed $D$, and every other exponent contributes at least $\mu$. On the other side $\ell_\mu(M_g)\le\mu\min(|A|,|B|)$. Then S4512.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Theorem 2.2.

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T13.md`): Correct. Hadamard, Markov, $\ell_\mu\le\mu\min(\lvert A\rvert,\lvert B\rvert)$, and both "in particular" numbers rechecked, including $\rho=1$, $D=0$. Add S4511 to `uses` for $\ell_m$. |
- 2026-10-31 Read with the flag in `attacks/round39-fullsupport/referee-T13.md`: effective depth does not rescue the Cayley test.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
