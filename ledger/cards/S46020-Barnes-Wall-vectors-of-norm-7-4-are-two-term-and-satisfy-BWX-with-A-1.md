---
id: S46020
aliases: [S46020]
kind: theorem
title: every Barnes-Wall vector of squared norm 7/4 is two-term, for every n; so the 7/4 shell is |0^5>+e^{+-3 pi i/4}|+^5> or |0^6>-|+^6> up to Cliffords and phases, extent at most 4, and BWX holds with A = 1 and C = log4/log(3/2) on products of lattice vectors of norm at most 7/4
status: refereed
priority: high
date: 2026-12-04
round: attacks/auto-S45100-seven-quarters
uses: [S45900, S45901, S45101, S45740, S45741, S2301]
related: [S45100, S45743, S45660]
proofs: [attacks/auto-S45100-seven-quarters/README.md#05-the-74-shell]
referees: [attacks/auto-S45100-seven-quarters/referees.md#05-referee-s46020]
superseded_by:
tags: [extent, lattice]
lean:
statement_sha: 2fc9bc9e57145fb3
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]], $\xi$ the stabilizer extent of [[S2301]], and use "stabilizer vector" and "two-term vector" as in [[S45740]]. For every $n\ge0$ and every $b\in L_n$ with $\|b\|^2=7/4$:
1. $b=p+r$ with $p,r\in L_n$ stabilizer vectors;
2. there are a Clifford $U$ and $|\theta|=1$ with $Ub=\theta(|0^k\rangle+\mu|{+}^k\rangle)\otimes|0^{n-k}\rangle$ and $(k,\mu)\in\{(5,e^{3\pi i/4}),(5,e^{-3\pi i/4}),(6,-1)\}$;
3. $\xi(b)\le4$;
4. if $b=b_1\otimes\cdots\otimes b_r\ne0$ with each $b_j\in L_{n_j}$ of squared norm at most $7/4$, then $\xi(b)\le\|b\|^{2C_2}$ with $C_2=\log4/\log(3/2)$.

Parts 1–3 rest on Nebe's theorem (arXiv:2603.23133, Thm 3.3: no squared norm in $(1,3/2)$) and on Cao–Hu–Huang–Yang (arXiv:2610.15288, Thm 1.1: the squared norms of $L_n$ in $(1,2)$ are exactly $2-2^{-k}$). Part 4 rests on both as well.

## Description

**Proof** (`README.md`, sections 01, 03, 04, 05), with $t_\pm$, $q_Q$ and the descent $p$ as in [[S45900]].
- *Splits (01).* By the two external gaps, $t_++t_-=7/2$ splits as $(0,7/2),(1,5/2),(3/2,2),(7/4,7/4)$ or reverses, so $|q_Q|\in\{0,1/4,3/4,7/4\}$.
- *Lemma A (03).* Some $Q\ne\pm I$ has $|q_Q|\in\{3/4,7/4\}$. If not, all nonzero $|q_Q|$ are $1/4$ and Parseval ([[S45900]](4)) needs $49(2^n-1)$ of them, impossible for $n\le5$; for $n\ge6$ a $Q$ with split $(3/2,2)$ has a half that is, after a Clifford, $\theta v\otimes|0\rangle$ by [[S45901]](2), and a Pauli $P$ on an idle qubit gives $q_{I\otimes P}+q_{Z\otimes P}=3/2$ with both terms at most $1/4$.
- *Eigen case.* $|q_Q|=7/4$ makes $b$, after a Clifford and an $\omega$-phase, $|0\rangle\otimes\omega C$ with $C\in L_{n-1}$ of squared norm $7/4$: induction on $n$, base $L_0=\mathbb Z[i]$.
- *Frame and Lemma 1.1 (01).* For $|q_Q|=3/4$, after a Clifford, $Q=Z_1$, $t_-=1$ and $b=(a,\theta|0^m\rangle)/\sqrt2$. The descents give $\|b-p\|^2=7/4-\mathrm{Re}(i^{-j}\bar\theta a(x))$, so $b$ is two-term iff some $\mathrm{Re}$ or $\mathrm{Im}$ of $\bar\theta a(x)$ is $\pm3/4$ (then $\|p\|^2=\|b-p\|^2=1$ and [[S45901]](1) applies).
- *Lemma B (04).* Such an entry exists. Otherwise, with $f=|a|^2$, $\hat f(z)\in\{\pm1/2,\pm5/2\}$ for $z\ne0$, Parseval forces the support to have $u\in\{4,10\}$ entries of unit type, and the depth lemma puts their indicator in $\mathrm{RM}(m-4,m)$, whose minimum weight is $16$.
- *Parts 2–4 (05).* Part 2 is the normal form of [[S45740]] with $\mathrm{Re}\,z=-1/8$ for $z=\langle p,r\rangle$, $|z|^2=2^{-k}$. Part 3 is [[S45740]](4). Part 4: each nonzero factor has squared norm in $\{1,3/2,7/4\}$ by [[S45101]](1) and the two gaps, so it is a stabilizer or two-term vector by [[S45901]] and part 1, and [[S45741]] applies.

**For BWX ([[S45100]]).** Part 4 proves BWX with $A=1$ on products of lattice vectors of squared norm at most $7/4$, for every $n$, extending [[S45901]](3) by one shell; [[S45743]] keeps $C_2$ sharp there. A lattice vector that forces $C^*>C_2$ in [[S45660]] needs, in every factorization into lattice tensor factors, a factor of squared norm at least $15/8$.

**Novelty.** Unchecked. As far as checked, Cao–Hu–Huang–Yang list the norms but do not classify the vectors of norm $7/4$.

## Evidence

Proof file above. Random Clifford walks and lattice lifts at $n=6$ (147 vectors, `bw6_seven_quarters.py`), $n=6,7$ (514 and 953 vectors with a Pauli half of norm 1, `bw7_lift.py`) and balanced lifts at $n=6,7$ (90 and 242 vectors, `bw_balanced.py`), all in `attacks/auto-S45100-seven-quarters/`, found only two-term vectors, each certified by the descent of Lemma 1.1. These computations are not part of the proof.

## History

- 2026-12-04 proved by agent B (claim S45100, run 83).
- 2026-12-04 refereed by a fresh-context referee (`05-referee-S46020.md`): Correct, no required fixes. Optional fixes applied in the proof file: the generator check of the Clifford convention, $b\ne p$ in Lemma 1.1, $z\ne0$ in part 2, and a note that Lemma 1.2 is not used. Status refereed.
