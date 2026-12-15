---
id: S47920
aliases: [S47920]
kind: lemma
title: "Clifford averaging on tensor powers - a vector v of fidelity F with T^m or CCZ^m gives chi_(1/2) of the mj-th power at most ceil(4 F^(-j)) chi(v)^j"
status: refereed
priority: normal
date: 2026-12-15
round: attacks/auto-S47913-arxiv-rates
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S47911, S47919, S47921, S2305, S41577]
proofs: [attacks/auto-S47913-arxiv-rates/README.md, attacks/auto-S47913-arxiv-rates/manuscript-2026-12-14.tex]
referees: [attacks/auto-S47913-arxiv-rates/referees.md#03-referee-s47920, attacks/auto-S47913-arxiv-rates/referees.md#04-referee-s47920]
superseded_by:
tags: [approximate-rank, fidelity, T-state, CCZ, transfer, norm-based]
statement_sha: bc36239b272fdd22
---

## Statement

Let $\psi_n$ denote either $T^{\otimes n}$, with $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, for all $n$, or $c_n=(CCZ|{+}{+}{+}\rangle)^{\otimes n}$ for all $n$. Let $m,j,\Lambda\ge1$ be integers and let $v$ be a nonzero vector on the qubits of $\psi_m$ with
$$F=\frac{|\langle\psi_m,v\rangle|^2}{\|v\|_2^2}>0 .$$
Then there is a vector $g$ on the qubits of $\psi_{mj}$ with stabilizer rank ([[S0001]]) at most $\Lambda\,\chi(v)^j$ and
$$\|g-\psi_{mj}\|_2^2\ \le\ \frac{1-F^j}{\Lambda\,F^j}.$$
In particular $\chi_{1/2}(\psi_{mj})\le\lceil4F^{-j}\rceil\,\chi(v)^j$ ([[S0040]]).

## Description

NORM-BASED. It turns a rank bound at the single error $\frac12$ into a bound that is linear in the squared fidelity and holds at every length, which is how [[S47921]] gets from [[S47919]] to all $m\ge1$ and all $\delta<1$. It replaces the fidelity bootstrap of [[S47911]].

Proof. There is a random Clifford unitary $A$ on the qubits of $\psi_n$ with $\mathbb EA=|\psi_n\rangle\langle\psi_n|$: on each $T$ factor take $I$ or $D=(X+Y)/\sqrt2$ with probability $\frac12$ ($D$ is a Clifford unitary with $(I+D)/2=|T\rangle\langle T|$); on each CCZ triple take $CCZ\,X^\xi\,CCZ$ with $\xi\in\mathbb F_2^3$ uniform. With $w=(v/\|v\|)^{\otimes j}$, $\alpha=\langle\psi_{mj},w\rangle$ and independent copies $A_1,\dots,A_\Lambda$, the vectors $A_iw-\alpha\psi_{mj}$ have mean zero and expected squared norm $1-F^j$, so $g=\frac1{\Lambda\alpha}\sum_iA_iw$ has expected squared distance $(1-F^j)/(\Lambda F^j)$ from $\psi_{mj}$, and rank at most $\Lambda\chi(v)^j$.

Attribution. The averaging is due to Kalra and Sinha (arXiv:2503.04101, Section 5). The manuscript applies it to tensor powers as Lu and Ding (Hexagon 2612.01599v1, Section 6.2) and Liu and Zhou (Hexagon 2612.01733v1, Section 2.2) do for $T$ states; those two preprints were not read here.

## Evidence

`attacks/auto-S47913-arxiv-rates/README.md`, Section 7. Manuscript, Section 5.3, equation (11). `attacks/auto-S47913-arxiv-rates/verify_rates.py`, part 6, checks $(I+D)/2=|T\rangle\langle T|$, the conjugation action of $D$ on the Pauli matrices, and the mean of $CCZ\,X^\xi\,CCZ$ (log: `attacks/auto-S47913-arxiv-rates/verify_rates.log`).

## History

- 2026-12-15 carded from the arXiv version (arXiv:2612.22763), with a general number $\Lambda$ of samples. Searched the cards for Clifford averaging and for Kalra and Sinha: [[S2305]] cites their paper for a different bound, and no card states the averaging.
- 2026-12-15 refereed twice by fresh-context referees, both Correct (`attacks/auto-S47913-arxiv-rates/referees.md#03-referee-s47920`, `attacks/auto-S47913-arxiv-rates/referees.md#04-referee-s47920`). Both verified the two Clifford constructions by explicit matrices and the variance identity by complete enumeration over all realizations in small cases ($10$ and $58$ cases), including $F=1$, $j=1$, $\Lambda=1$ and a stabilizer $v$.
