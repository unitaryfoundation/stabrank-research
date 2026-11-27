---
id: S0688
aliases: [S0688]
kind: lemma
title: restriction to a flat meeting every atom is a lattice isomorphism on L_V and can only lower a_max
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0373, S0541]
assumes: []
concludes: []
related: [S0680, S0689, S0586, S0422]
proofs: [attacks/round29-depth/04-depth-vs-qubits.md]
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [exact, 2-adic, qubits, atoms]
lean:
statement_sha: 99214e12bfc8ef45
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned and $F\subseteq\mathbb F_2^n$ an affine flat meeting every atom of $V$ (the atoms of [[S0541]]). Then the restriction $\pi_F:V\to\pi_FV$ is injective, $\pi_F(L_V)=L_{\pi_FV}$, $\pi_F(L_S(V))\subseteq L_S(\pi_FV)$, and $a_{\max}(\pi_FV)\le a_{\max}(V)$.

## Description

Elements of $V$ are atom-constant and every atom value is taken on $F$, so $\pi_F$ is injective and detects integrality; rays restrict to stabilizer states (nonzero, since supports are unions of atoms). So compressing a span onto fewer qubits by restriction can only destroy depth: a compression theorem "every span of dimension $M$ is lattice-equivalent to one on few qubits" cannot come from restriction (e.g. the sieve pair $V_2$ keeps $a_{\max}=2$ from $5$ to $4$ qubits and loses it at $3$).

Referee notes (route 14). Restriction of a ray to a general flat is a ray or $0$ by a monomial change of coordinates and iterated S0373(1) (as in S0422). With S0541's atoms, which include the zero atom, "meets every atom" asks slightly more than needed: only the atoms inside $\bigcup\mathrm{supp}$ matter, and the Statement holds either way. Compared with S0586: S0586 assumes $\chi(t|_F)=\chi(t)$ and controls one target. This lemma assumes atom-transversality and controls the whole lattice. Atom-transversality gives the injectivity that S0586 extracts from the rank equality.

## Evidence

`attacks/round29-depth/04-depth-vs-qubits.md` Lemma 6.3.

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 refereed Correct by round 29 route 14 (`attacks/round29-depth/14-referee-04.md` S0688: injectivity, $\pi_F(L_V)=L_{\pi_FV}$, rays to rays, exponent of the quotient re-derived; compared with S0586). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
