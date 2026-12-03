---
id: S45740
aliases: [S45740]
kind: theorem
title: two-term Barnes-Wall vectors - a sum of two stabilizer vectors of L_n has squared norm 0, 1 or at least 3/2, extent at most 4, and at norm 3/2 is v_*, its conjugate or |0000>-|++++> up to Cliffords (extent 18/5 or 4)
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45660-second-shell
uses: [S45101, S45661, S42214, S2301]
related: [S45660, S45100, S45741]
proofs: [attacks/auto-S45660-second-shell/README.md#01-two-term-vectors, attacks/auto-S45660-second-shell/README.md#02-the-vector-b0-and-the-cap-for-two-term-products]
referees: [attacks/auto-S45660-second-shell/referees.md#03-referee-s45740]
superseded_by:
tags: [extent, lattice]
lean:
statement_sha: 16d44c6cd9acf645
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]] and $\xi$ the stabilizer extent of [[S2301]]. Call $p\in L_n$ a stabilizer vector if $p=\theta s$ with $|\theta|=1$ and $s$ a unit stabilizer state, and call $b=p+q$ a two-term vector if $p,q$ are stabilizer vectors of $L_n$. Let $N=\|b\|^2$. Then:
1. $N\in\{0,1\}\cup[3/2,\infty)$;
2. if $N=1$, $b$ is a stabilizer vector;
3. if $N=3/2$, there are a Clifford unitary $U$, $|\theta|=1$ and $k\in\{3,4\}$ with $Ub=\theta\,v\otimes|0^{n-k}\rangle$, where $v$ is $v_*=|000\rangle+e^{3\pi i/4}|{+}{+}{+}\rangle$, $\overline{v_*}$, or $b_0=|0000\rangle-|{+}{+}{+}{+}\rangle$;
4. $\xi(b)\le4$; moreover $b_0\in L_4$, $\|b_0\|^2=3/2$, the stabilizer fidelity of $b_0/\|b_0\|$ is $3/8$, and $\xi(b_0)=4$, while $\xi(v_*)=\xi(\overline{v_*})=18/5$.

## Description

**Proof** (`README.md#01-two-term-vectors`, `#02-the-vector-b0-and-the-cap-for-two-term-products`).
- The overlap $z=\langle p,q\rangle$ lies in $2^{-n}\mathbb Z[i]$ and has $|z|^2=2^{-k}$, so $z=u(1+i)^{-k}$ with a unit $u$, and $\operatorname{Re}z\in\{0,\pm2^{-\lceil k/2\rceil}\}$. Then $N=2+2\operatorname{Re}z$ gives part 1.
- A Clifford normal form maps $(p,q)$ to $\theta(|0^n\rangle,\ \mu|{+}^k\rangle|0^{n-k}\rangle)$ with $\mu=2^{k/2}z$. The norm fixes $\mu$: this gives parts 2 and 3 ($k=3$ for $v_*$ and $\overline{v_*}$, $k=4$ for $b_0$).
- For $b_0$, $|\langle P\rangle|\in\{0,1/3\}$ for every non-identity Pauli $P$, so every stabilizer state has fidelity at most $2^{-4}(1+15/3)=3/8$ with $b_0/\|b_0\|$. The dual bound then gives $\xi(b_0)\ge4$.
- The value $18/5$ is [[S45661]] (from [[S42214]]).

**Prior work.** The value $\xi(b_0/\|b_0\|)=8/3$ is already in the round of [[S42214]] (its `02`, Prop. B10, quoted in that card's Description), along with the remark that extent multiplicativity is unknown on four qubits. What is new here: the lattice restriction (parts 1 to 3, the norm table and the classification at norm $3/2$), and the Pauli-spectrum proof of $F=3/8$.

**Use.** Part 4 caps what two-term vectors can contribute to the floor of [[S45660]] (see [[S45741]]). $b_0$ is a second norm-$3/2$ vector, of larger extent than $b_*$ of S45661; it would raise the floor to $3.419$ if its stabilizer fidelity were multiplicative under tensor powers, which is open (`README.md#04`).

## Evidence

Proof file above. In a sample of 6771 vectors of the $3/2$ shell of $L_4$, every vector is two-term, and there are exactly two fidelity classes, $5/12$ and $3/8$ (`attacks/auto-S45660-second-shell/bw_l4_shell.py`).

## History

- 2026-12-03 proved by agent B (claim S45100, run 58).
- 2026-12-03 refereed by a fresh-context referee (`03-referee-S45740.md`): Correct, no required fixes. Lemmas 1.1 and 1.2, the case table, both norm-1 identities, membership of $b_0$, its Pauli count 135/120, $F=3/8$ and $\xi(b_0)=4$ were all redone by hand. The referee also checked independently that $F(\hat v_*)=5/12$. Optional fixes applied: the section 02 proof pointer added, and $k$ matched to each $v$. Status refereed.
