---
id: S38941
aliases: [S38941]
kind: theorem
title: imitation rank is nondecreasing in r and m, subadditive in m, equals 1 for r at most 2, equals ceil(m/2) for m at most r, and is at least ceil(min(r,m)/2)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0030, S38940]
assumes: []
concludes: []
related: [S38645, S38646, S38942, S38945]
proofs: [attacks/round59-bk-star/09-imitation-rank.md]
referees: [attacks/round59-bk-star/16-referee-09.md]
superseded_by:
tags: [W-state, imitation-rank, weight, exact-values]
lean:
statement_sha: f0c423c54194ef81
---

## Statement

For all $r,m,m_1,m_2\ge1$:
(a) $\iota_r(m)\le\iota_{r+1}(m)$ and $\iota_r(m')\le\iota_r(m)$ for $m'\le m$;
(b) $\iota_r(m_1+m_2)\le\iota_r(m_1)+\iota_r(m_2)$;
(c) $\iota_1(m)=\iota_2(m)=1$;
(d) $\iota_r(m)=\lceil m/2\rceil$ for $m\le r$, and $\iota_r(m)\ge\lceil\min(r,m)/2\rceil$ for all $m$.

## Description

Proof. (a) More constraints; $\langle0|$ on the coordinates outside $I$ maps an $r$-imitator of $W_m$ to one of $W_I$. (b) $\varphi_1\otimes|0^{m_2}\rangle+|0^{m_1}\rangle\otimes\varphi_2$, using $\varphi_i(0)=W(0)=0$. (c) The odd-coset state $\sum_{|x|\ \mathrm{odd}}|x\rangle$ is a stabilizer state, zero at weights $0,2$ and one at weight $1$. (d) For $m\le r$ the constraint is $\varphi=W_m$ (S0030); the general bound follows by (a). Together with referee 08 (round 59, R2-R3: $\chi(f_4)=2$, $\iota_3=\iota_4=2$ for $m\ge4$) this gives all values for $r\le4$. By (b), any $n$ with $\iota_r(n)<\lceil n/2\rceil$ would give $\iota_r(m)\le cm+n$ with $c=\iota_r(n)/n<\frac12$; no such $n$ is known for $r\ge5$.

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.1, Proposition 1.

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/16-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
