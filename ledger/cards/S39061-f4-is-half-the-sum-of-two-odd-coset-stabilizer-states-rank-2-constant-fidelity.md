---
id: S39061
aliases: [S39061]
kind: proposition
title: f_4 = 1{|x| = 1 mod 4} is half the sum of two odd-coset stabilizer states; rank 2, fidelity at least 1/2 - 2^(-m/2), extent at most 2^(m-1)/N_1
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38645, S0134, S0109, S0182, S39060, S38331]
proofs: [attacks/round59-bk-star/12-large-m-scalars.md]
referees: [attacks/round59-bk-star/15-referee-12.md]
superseded_by:
tags: [mod-4-sieve, fidelity, extent, calibration, norm-based]
lean:
statement_sha: d016c3336d8c99f1
---

## Statement

On $m\ge1$ qubits let $f_4=\sum_{|x|\equiv1\,(4)}|x\rangle$, $s_1=\sum_{|x|\,\mathrm{odd}}|x\rangle$ and $s_2=\sum_{|x|\,\mathrm{odd}}i^{|x|-1}|x\rangle$; $s_1,s_2$ are stabilizer states. Then:
- (a) $f_4=\frac12(s_1+s_2)$, so $\chi(f_4)\le2$, with equality for $m\ge3$;
- (b) $N_1=\|f_4\|^2=2^{m-2}+2^{m/2-1}\sin\frac{m\pi}4$;
- (c) $F(f_4)\ge\frac{N_1}{2^{m-1}}=\frac12+2^{-m/2}\sin\frac{m\pi}4$, and $\xi(f_4)\le\frac{2^{m-1}}{N_1}$;
- (d) for a uniformly random stabilizer state $\sigma$ with Lagrangian $S$, $\Pr[\langle\sigma|f_4\rangle=0\mid S]\ge1-2^{-\dim(S\cap L_1)}-2^{-\dim(S\cap L_2)}$, where $L_b$ is the Lagrangian of $s_b$.

## Description

The identity in (a) is $1+i^{|x|-1}\in\{2,0\}$ according as $|x|\equiv1$ or $3\pmod4$. Here $s_2=-iS^{\otimes m}s_1$, and $s_1$ is the uniform state on the odd coset. Equality $\chi=2$ for $m\ge3$: restricting $m-3$ qubits to $\langle0|$ gives $W_3$. Referee 08 of round 59 (`08-referee-02.md`) found $\chi(f_4)=2$ independently.

(b) is the roots-of-unity filter $\frac14\sum_ki^{-k}(1+i^k)^m$. Checks: $m=1,3,5$ give $1,3,6$.

(d) holds because, for fixed $S$, the $2^m$ stabilizer states with Lagrangian $S$ are an orthogonal basis, and $s_b$ overlaps exactly $2^{m-\dim(S\cap L_b)}$ of them (S38331(i)).

Meaning. $f_4$ (the mod-4 sieve vector of S0134, S0109, S0182) agrees with $W_m$ on weights $\le4$ (S38645), but its fidelity and extent are constant while $W_m$ has $F=\frac9{4m}$ (S39060). So every fidelity or extent scalar separates $W_m$ from $f_4$. The bound $\nu(W_m)^2=\frac9{4m}$ is the norm shadow of the vanishing at all weights, which $f_4$ violates at weights $5,9,\dots$.

After referee 08, $f_4$-growth follows from $W_3$-growth. A scalar law triggered by fidelity $O(1/m)$ is never asked to prove it.

An unconditional constant lower bound on $\Pr[\sigma\perp f_4]$ is not proved.

## Evidence

`attacks/round59-bk-star/12-large-m-scalars.md` §1.2 (Lemma E) and §1.6.

## History

- 2026-11-23 created in round 59 (wave 2, line 12).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/15-referee-12.md (fixes listed there).
