---
id: S4315
aliases: [S4315]
kind: theorem
title: Bevins 2026 - word-rank recursion R_(k+4) <= 8 R_k for the face-centre dictionary, hence c_F <= 3/8
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round37-referee
uses: [S3600, S3611, S3613]
assumes: []
concludes: []
related: [S3612, S0006, S3610, S3608]
proofs: [attacks/round37-referee/referee-R27.md, "literature: S. Bevins, arXiv 2610.17500 (2026)", attacks/round33-xenon/data/wiki-page-2026-10-16.md]
referees: [attacks/round37-referee/referee-R37.md]
superseded_by:
tags: [literature, face-centre, upper-bound, word-dictionary, substitution, successor, round37]
lean:
statement_sha: 5fff38f34dc81eca
---

## Statement

In the basis $|00\rangle,|01\rangle,|10\rangle,|11\rangle$ let $a=(i,i,i,-i)$, $b=(1-i,0,0,1+i)$, $c=a+b=(1,i,i,1)$, $z=e^{i\pi/3}$, $V=\mathrm{span}(a,b)$ and $v=a+zb$, so that $v$ is a nonzero multiple of $F^{\otimes2}$, and let $R_k=R_k(V,v)$ be the word rank of [[S3600]]. Then $R_{k+4l}\le8^lR_k$ for all $k\ge1$, $l\ge0$, hence $\chi(F^{\otimes2k+8l})\le8^lR_k$. In particular $\chi(F^{\otimes2+8l})\le2\cdot8^l$, $\chi(F^{\otimes4})\le3$ and $\chi(F^{\otimes4+8l})\le3\cdot8^l$; hence $c_F\le\log_2(8)/8=3/8$.

## Description

Corrected form of [[S3612]], Overclaimed in `attacks/round37-referee/referee-R27.md`.

What was wrong. S3612 sealed $\chi(F^{\otimes8l+r})\le8^l\chi(F^{\otimes r})$ for all $r\ge2$. The pointer proves it for word rank only. The substitution $E$ acts on $V$, an arbitrary stabilizer term has no letter in any slot, and $V$ is not a stabilizer code, so projecting into $V$ does not keep terms stabilizer. The clause would follow from $\chi(F^{\otimes8})\le8$, but only $\chi(F^{\otimes8})\le R_2^2=9$ is proved. No counterexample is known: one would need a lower bound on $\chi$.

What changed. The first clause is stated for $R_k$. At $k=1$ it is the sealed clause at $r=2$. The "in particular" clauses and $c_F\le3/8$ are unchanged. [[S3613]] enters `uses`, as the proof needs its explicit 15-word identity. The letters are now written out, so the Statement does not lean on the Description. The identities were verified by hand in R27, so "not independently re-verified" no longer applies.

Proof (R27 notes). $a,b,c$ are stabilizer states, and $v=\frac{i}{(1+\sqrt3)(1+i)}F^{\otimes2}$ entrywise. $(1-z)aa-bb+zcc=v^{\otimes2}$ by $z^2=z-1$, so $R_1\le2$, $R_2\le3$. Let $\tau:a\mapsto b$, $b\mapsto-c$, $c\mapsto-a$, so $\tau v=-zv$. The 15-word identity for $v^{\otimes5}$ and its image under $\tau^{\otimes4}\otimes\tau^2$ share six words with proportional coefficients. Appending $a$ and $zb$ merges them into 24 words for $v^{\otimes6}$, grouped as $a\otimes A+b\otimes B+c\otimes C$ with 8 words each, $A+C=v^{\otimes5}$ and $B+C=zv^{\otimes5}$. Then $E(a)=C$, $E(b)=(1-z)A$, $E(c)=-zB$ is a well-defined linear map on $V$ with $E(v)=v^{\otimes5}$. Substituting $E$ in slot 1 gives $R_{k+4}\le8R_k$. Words are stabilizer states, so $\chi(F^{\otimes2k})\le R_k$. The exponent follows from $\chi(F^{\otimes4+8l})\le3\cdot8^l$.

## Evidence

- `attacks/round37-referee/referee-R27.md`, notes on S3612 and S3613: every identity hand-checked.
- `attacks/round33-xenon/data/wiki-page-2026-10-16.md`, Section 1; `attacks/round33-xenon/01-hword-dictionaries.md`, Section 8.

## History

- 2026-10-31 created in round 37 by agent Y15 as the corrected form of S3612.
- 2026-10-31 Created as corrected form of S3612: word-rank recursion, $c_F\le3/8$, S3613 now in uses; attacks/round37-referee/Y15-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R37.md`): Minor. Every identity rechecked by hand, including all 32 monomials. The substitution step needs $L(V)=\{a,b,c\}$, which no pointer shows; three-line proof in the notes. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
