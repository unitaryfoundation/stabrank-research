---
id: S46864
aliases: [S46864]
kind: theorem
title: rank-three Renyi floor outside a finite residue - every unit vector of stabilizer rank at most 3 has Psi_2 >= 0.00444 > 3^(-5), unless it is Clifford equivalent to f' tensor |0...0> with f' of rank at most 3 on N qubits, 8 <= N <= 11; hence the rank-3 floor is at least min(0.00444, its value on at most 11 qubits)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43108-separated-renyi
uses: [S41400, S44140, S46860, S46863]
related: [S43108, S42225]
proofs: [attacks/auto-S43108-separated-renyi/README.md#01-agent-renyi]
referees: [attacks/auto-S43108-separated-renyi/referees.md#06-referee-s46864]
superseded_by:
tags: [stabilizer-renyi, NORM-BASED]
lean:
statement_sha: 52ff52901ab6b5d3
---

## Statement

Let $\Psi_2$ be as in [[S41400]]. For $N\ge1$ let $\Psi_2^{\min}(3,N)$ be the least value of $\Psi_2$ over unit vectors of stabilizer rank at most 3 on at most $N$ qubits, and $\Psi_2^{\min}(3)$ the infimum over all numbers of qubits. Every unit vector $f$ with $\chi(f)\le3$ satisfies $\Psi_2(f)\ge0.00444$, unless $f$ is Clifford equivalent to $f'\otimes|0\rangle^{\otimes(n-N)}$ for some unit vector $f'$ on $N$ qubits with $\chi(f')\le3$ and $8\le N\le11$. Hence
$$\Psi_2^{\min}(3)\ \ge\ \min\big(0.00444,\ \Psi_2^{\min}(3,11)\big).$$

## Description

$3^{-5}=0.004115<0.00444$. So [[S43108]] holds at rank three with $A=1$, unless a vector on 8 to 11 qubits falls below $3^{-5}$. Outside that residue, tensor powers of a rank-3 state cannot refute it through the count $\chi(f^{\otimes m})\le3^m$; that would need $\chi(f^{\otimes m})\le2^{1.563m}$. Deciding that is a finite computation that this run did not do. The adversary searches recorded on S43108 and [[S42225]] found nothing below about $0.025$ at rank three. Compared with the general qubit reduction of [[S41400]], no loss factor is paid.

**Proof** (`01-agent-renyi.md`, Sections 2.2 and 2.3). Rank at most 2 is [[S46863]]. At rank three, label the terms so that $d_{12}$ is the least Lagrangian distance. Let $R_{12}$ be the hull dimension exponent of $s_1,s_2$ ($d_{12}$, or $d_{12}+1$ if they are orthogonal), and $a$ the pairing rank between that hull and $s_3$. By [[S46860]](1) and a count of the common stabilizer group (Section 2.2), the hull of all three is a code of dimension $2^N$ with $N\le R_{12}+a+1$. The cases:
1. All distances at least 5: the frame inequality of [[S44140]](1) with Gershgorin gives $0.00573$.
2. $d_{12}\le4$ and $a\ge a_0$, with $a_0\in\{5,6,7,8\}$ from a table: [[S46860]](2) with the rank-2 floors gives at least $0.004445$.
3. $N\le7$: the code floor gives $2^{-7}$.
The remaining cases have $8\le N\le11$.

## Evidence

Proof file above, with the table of thresholds and checks against the adversary optima.

## History

- 2026-12-07 proved by agent B (claim S43108, run 99, PR 202, ids S46860-S46899); awaiting a referee.
- 2026-12-07 fresh-context referee `06-referee-S46864`: Correct, no required fixes. It re-derived the hull bound and $a\ge d_{13}-R_{12}$, and case 1 ($0.0057294$). In case 2 it recomputed all five table rows; the rows that matter have minimum $0.0044452$, and the $\psi_{12}$ assignments follow from [[S46863]]. It also checked case 3, the residue $8\le N\le11$ row by row, that the cases are exhaustive, and the final inequality. Optional fixes applied in the Description: define $R_{12}$ and $a$, and credit the hull bound to the count in Section 2.2. Row 5 of the table is off by rounding and is unused. The tensor-power remark was also reworded to the count $\chi(f^{\otimes m})\le3^m$, after the required fix on S46863. Novelty: literature not checked. Status refereed.
