---
id: S1665
aliases: [S1665]
kind: lemma
title: a stabilizer ray with S_n-orbit below C(n, c+1) has defect at most c (n >= 9); defect delta gives orbit at most n^delta
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S1663, S1664]
related: [S1660, S1666, S1670]
proofs: [attacks/round30-structure/03-symmetry-classes.md, "literature: Dixon and Mortimer, Permutation Groups (GTM 163, 1996), Section 5.2, the theorem on subgroups of Alt(n) of index < binom(n,r) (Thm 5.2A as quoted in Baumeister, Kielak, Pierro, Proc. LMS 118 (2019), arXiv:1705.02885, Thm 3.8)"]
referees: [attacks/round36-referee/referee-N45.md]
superseded_by:
tags: [symmetry, structure, literature-dependent]
statement_sha: ba048504a87497cd
---

## Statement

Let $s$ be a stabilizer state on $n$ qubits. (a) $|S_n\cdot[s]|\le n!/(n-\delta(s))!\le n^{\delta(s)}$. (b) If $n\ge9$, $c+1\le n/2$, $\binom n{c+1}\le\frac12\binom n{\lfloor n/2\rfloor}$ and $|S_n\cdot[s]|<\binom n{c+1}$, then $\delta(s)\le c$; that is, $s$ is $\Omega$-symmetric for some $|\Omega|\ge n-c$, and by [[S1664]] it is local (support of dimension $\le c+1$) or global (dimension $\ge n-c-1$).

## Description

(a) $\mathrm{Sym}(\Omega(s))$ fixes the ray. (b) Uses the classical bound on subgroups of small index in alternating groups (Dixon and Mortimer, Permutation Groups, Section 5.2; quoted as Theorem 5.2A by Baumeister-Kielak-Pierro, Thm 3.8): for $n\ge5$, $r\le n/2$ and $H<A_n$ of index $<\binom nr$, either (1) $H$ contains the $A_{n-r+1}$ fixing some $r-1$ points, or (2) $n=2m$, $|A_n:H|=\frac12\binom nm$ and $H\ge A_m\times A_m$, or (3) $(n,|A_n:H|)$ is one of the six exceptions $(5,6),(6,6),(6,15),(7,15),(8,15),(9,120)$. Apply it to $H=G_{[s]}\cap A_n$ (index $\le|S_n:G_{[s]}|$), $r=c+1$: (2) contradicts $\binom n{c+1}\le\frac12\binom n{\lfloor n/2\rfloor}$, the exceptions with $n\le8$ are excluded by $n\ge9$, and $(9,120)$ would need $c+1=4$, which the binomial hypothesis excludes at $n=9$ ($126>63$); so (1) holds. $A_{(\Delta)}\cong\mathrm{Alt}(\Omega)$ with $|\Omega|\ge5$ is perfect, so it fixes $s$ as a function, and each slice over $x_\Delta$ is a function of $|x_\Omega|$ since $\mathrm{Alt}(\Omega)$ is transitive on weight classes; hence $\mathrm{Sym}(\Omega)$ fixes $s$. **The Proved status of (b) rests on that literature theorem.** Its statement was checked by the referee (route 12) against the published quotation above, not against the book; the derivation from it is correct. Part (a) and everything else of route 03 except [[S1666]]'s orbit clause and [[S1670]]'s reading are independent of it ([[S1660]](c) uses only the elementary index-$<n$ fact). Reading: "polynomial orbit" means "defect $O(1)$", and a defect-$O(1)$ piece is a small flat moving $O(1)$ coordinates or a near-full flat whose layer restriction is an $O(1)$-junta.

## Evidence

Route file Lemma 2.3.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 reviewed by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 4): (a) Correct; (b) Correct given the literature theorem, whose exact form I could check only through Baumeister-Kielak-Pierro's quotation (Thm 3.8 there, citing Dixon-Mortimer 5.2A, not 5.2B). Description corrected: the six exceptions include $(9,120)$ (not "all with $n\le8$"); the lemma's binomial hypothesis excludes it. `literature:` entry added to `proofs`. Status stays proved (literature-dependent; not refereed).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N45.md`): Minor. (a) and (b) check against BKP Thm 3.8 (read in the PDF). Route misquotes the exceptions as all $n\le8$; $(9,120)$ needs $r=4$, which the binomial hypothesis excludes, as the Description says. |
- 2026-10-30 Round 36 referee N45: S0373 enters only through S1664, removed. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
