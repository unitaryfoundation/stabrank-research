---
id: S42781
aliases: [S42781]
kind: computation
title: power states at block length 3 to 7 - m_3 >= 6, m_4 >= 7, m_5 >= 8, m_6 >= 9, m_7 >= 9 for every lambda outside the 5 stabilizer and 12 T-type values; no rate below 1.6415 at block length at most 4
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S42050-code-postselection
uses: [S42780, S42053, S42047]
related: [S42050, S42049, S42051, S42782]
proofs: [attacks/auto-S42050-code-postselection/02-search.md, attacks/auto-S42050-code-postselection/code_spectra.py]
referees: []
superseded_by:
tags: [T-state, T-count, lower-bound, barrier]
lean:
statement_sha: 76c01140571525e4
---

## Statement

With $m_l(\lambda)$ as in [[S42047]] and $\mathcal S_{17}$ the five stabilizer values $0,\pm1,\pm i$ together with the twelve $T$-type values $\omega^{\pm1},\omega^{\pm3},\pm(\sqrt2\pm1),\pm i(\sqrt2\pm1)$ ($\omega=e^{i\pi/4}$), every $\lambda\in\mathbb C\setminus\mathcal S_{17}$ satisfies
$$m_3(\lambda)\ge6,\quad m_4(\lambda)\ge7,\quad m_5(\lambda)\ge8,\quad m_6(\lambda)\ge9,\quad m_7(\lambda)\ge9.$$
In particular, together with $m_1\ge2$ and $m_2\ge4$ ([[S42053]]), $m_l(\lambda)/l\ge1.75>1.6415$ for every $l\le4$, and $m_l(\lambda)/l\ge3/2$ for every $l\le6$.

## Description

What it says. Outside the 17 values already known, no single-qubit state has cheap amortised copies at block length at most 4, measured against the threshold $1.6415$ of [[S42050]]. Up to block length 6 the per-copy cost stays at least $3/2$. No block length tested shows any amortisation at all: every product state found is either $T$-type or consists of copies prepared independently.

How. By [[S42780]], $m_l(\lambda)\le m$ needs a stabilizer code with $k=m-l$ generators whose projection of $T^{\otimes m}$ has the squared Pauli spectrum of a product $\{1,a,b,c\}^{\otimes l}$. `code_spectra.py m k` enumerates every signed code with $k\le2$ generators up to the symmetry of $T^{\otimes m}$ (qubit permutations and $X\leftrightarrow Y$ on each qubit), for $m\le8$, and reports every product class. For $l\ge3$ the only class is $T$-type. Controls at $(m,l)=(2,1),(3,1),(3,2),(4,2)$ reproduce the brute-force census of [[S42053]] exactly (48 and 384 values).

Meaning. This extends the length-2 barrier of [[S42053]] to lengths 3 and 4, and partly to lengths 5 to 7. The rate below 1.6415 that S42050 needs for hundreds of values ([[S42049]]) would have to appear first at block length at least 5, through codes with at least 3 generators. The open case is $k=3$ at $m=8$ (about $2\cdot10^4$ orbits, which needs an orderly enumeration). The evidence is behind question [[S42782]].

Does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S42050-code-postselection/02-search.md` (table of runs, Proposition 2.1, Corollary 2.2) and `attacks/auto-S42050-code-postselection/code_spectra.py`.

## History

- 2026-12-02 created by agent A (claim PR #80, ids S42780-S42819).
