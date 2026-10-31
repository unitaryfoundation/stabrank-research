---
id: S3612
aliases: [S3612]
kind: theorem
title: Bevins 2026 - c_F <= 3/8 for the face-centre state via a 3-letter two-qubit dictionary and an order-5 substitution of cost 8
status: deprecated
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3611, S3600]
assumes: []
concludes: []
related: [S0006, S3613, S3610, S3608]
proofs: ["literature: S. Bevins, arXiv 2610.17500 (2026)", attacks/round33-xenon/data/wiki-page-2026-10-16.md]
referees: []
superseded_by: S4315
tags: [literature, face-centre, upper-bound, word-dictionary, substitution, round33, xenon]
statement_sha: fb8c38df27dc18d0
---

## Statement

$\chi(F^{\otimes 8l+r})\le8^l\chi(F^{\otimes r})$ for all $l\ge0$ and $r\ge2$, in particular $\chi(F^{\otimes4})\le3$ and $\chi(F^{\otimes 4+8l})\le3\cdot8^l$; hence $c_F\le\log_2(8)/8=3/8=0.375$.

## Description

Bevins's construction, as summarised in the sibling repository. Two copies of $F$ lie in a plane $V$ spanned by three two-qubit stabilizer states $a$ (stabilized by $ZX,XZ$), $b$ ($ZZ,XY$) and $c=a+b$ ($XX,ZY$), with $F^{\otimes2}\propto v=a+zb$, $z=e^{i\pi/3}$ ($z^2=z-1$, $z^3=-1$). Words over $\{a,b,c\}$ are stabilizer states. $v^{\otimes2}=(1-z)\,aa-bb+z\,cc$ gives $\chi(F^{\otimes4})\le3$. A 15-word identity for $v^{\otimes5}$ and its image under $\tau^{\otimes4}\otimes\tau^2$ ($\tau:a\mapsto b\mapsto-c\mapsto-a$, $\tau v=-zv$) share 6 words with proportional coefficients, and appending $a$ to one and $zb$ to the other merges them into a 24-word identity for $v^{\otimes6}$. Grouping that identity by its first letter, $v^{\otimes6}=a\otimes A+b\otimes B+c\otimes C$ with $|A|=|B|=|C|=8$, and comparing with $(a+zb)\otimes v^{\otimes5}$ gives $A+C=v^{\otimes5}$, $B+C=zv^{\otimes5}$; the linear map $E(a)=C$, $E(b)=(1-z)A$, $E(c)=-zB$ satisfies $E(a)+E(b)=E(c)$ and $E(v)=v^{\otimes5}$, so substituting it into one slot multiplies the word count by 8 and adds 8 qubits: $R_{k+4}\le8R_k$ in the dictionary, i.e. the exponent $\log_2(8)/8$. In the terminology of S3606 this is an order-5 substitution of cost 8 on a two-qubit block. The same mechanism does not exist for $T$ (S3608, S3610). Not independently re-verified in this repository; the paper's identities are reproduced in the sibling repository's wiki page.

## Evidence

attacks/round33-xenon/data/wiki-page-2026-10-16.md, Section 1 (the three letters, both tricks); attacks/round33-xenon/01-hword-dictionaries.md, Section 8.

## History

- 2026-10-27 created in round 33 (xenon) as a literature card.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R27.md`): Overclaimed. Pointer proves $R_{k+4}\le8R_k$ for word rank, not $\chi(F^{\otimes8l+r})\le8^l\chi(F^{\otimes r})$: an arbitrary stabilizer term has no letter slot. In-particular clauses and $c_F\le3/8$ stand, re-proved by hand. |
- 2026-10-31 Overclaimed (referee R27): first clause proved for word rank only. S4315 states $R_{k+4l}\le8^lR_k$; $c_F\le3/8$ stands; see attacks/round37-referee/Y15-report.md.
