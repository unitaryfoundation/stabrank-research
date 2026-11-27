---
id: S33440
aliases: [S33440]
kind: proposition
title: L-side counting fakes - every stabilizer bra kills the same fraction of all 2^j-codes, and every hyperplane misses more than half of the stabilizer states of the odd space
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0326, S33371]
related: [S33373, S33375, S33372, S32800, S0339]
proofs: [attacks/round52-first-rungs/26-referee-18.md]
referees: []
superseded_by:
tags: [W-state, barrier, counting, stabilizer]
lean:
statement_sha: 59f60fef77cbc6b6
---

## Statement

Let $a\ge2$, $n=a-1$, $\mathcal O_a$ the $(-1)$-eigenspace of $Z_L=\prod_{i\le a}Z_i$ on $a$ qubits, $N_n=2^n\prod_{i=1}^n(2^i+1)$, and $P^{(j)}_n=\frac{2^{n-j}-1}{2^{n-j}(2^{j+1}+1)}$. (1) For $0\le j\le n$, every stabilizer state $\beta\in\mathcal O_a$ is orthogonal to exactly the fraction $P^{(j)}_n$ of the stabilizer codes $V\subseteq\mathcal O_a$ of dimension $2^j$. (2) For every nonzero $\beta\in\mathcal O_a$, at least $\frac{(2^n+1)N_n}{2^{n+1}}$ of the $N_n$ stabilizer states of $\mathcal O_a$ (up to phase) are not orthogonal to $\beta$; consequently, for every integer $\chi\ge1$ there is a multiset $\Lambda$ of stabilizer states of $\mathcal O_a$ with $|\Lambda|<2\chi+N_n$ such that every hyperplane of $\mathcal O_a$ contains at most $|\Lambda|-\chi$ members of $\Lambda$.

## Description

Referee observation on line 18 (round 52, referee line 26). It supplies the correct reason for the method caps in [[S33373]] and [[S33375]].

(1) follows by double counting from the orthogonality count of [[S33371]] (a) and Clifford transitivity. It extends the cap [[S33373]] from fixed weightings of bras to bras chosen after seeing the decomposition. The uniform multiset of all $2^j$-dimensional codes satisfies every constraint "at most $e$ terms are killed by $\beta$" with $e=P^{(j)}_n|T|$. So single $L$-bra counting through $L$-ranges never certifies more than that, in the Schmidt-rank class $\le2^j$.

(2) is a second-moment bound. In the compressed picture of [[S0326]], $\sum_\lambda(|\lambda\rangle\langle\lambda|)^{\otimes2}$ commutes with $P\otimes P$ for every Pauli $P$ and with $C\otimes C$ for every Clifford $C$. That forces it into the span of $\mathbb 1$ and $\mathrm{SWAP}$, hence $\frac{2N_n}{2^n(2^n+1)}\Pi_{\rm sym}$. Cauchy–Schwarz against the frame identity of [[S33371]] (b) then gives the count. (This is the $2$-design property, proved here from Clifford invariance alone.)

In the product class, contracting $L$ with arbitrary bras yields only "at least $\chi(\phi)$ terms have $L$-part outside every hyperplane avoiding $W_a$", and the multiset of (2) satisfies that with fewer than $2\chi(\phi)+N_{a-1}$ members. So one-sided counting certifies at most slope $1$ for $\psi_{a,b}$ at fixed $a$ and never order $ab$; a bound towards [[S0339]] in that class must use the $R$-side structure or the coefficients. Tightness of the one-sided constraint on the pair product, the reason given in the route file of line 18, does not show this.

## Evidence

`attacks/round52-first-rungs/26-referee-18.md`, Sections 1.4 and 2.1 (proofs; checks at $n=1,2$).

## History

- 2026-11-21 created in round 52 by referee line 26 (fix for the justification in S33373/S33375); unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
