---
id: S42225
aliases: [S42225]
kind: theorem
title: rank-two calibration of the stabilizer Renyi moment - normal form for rank-2 states, closed form for |0^r> + c|+^r>, and a complex phase giving Psi_2 <= chi^(-3.4010)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42225-sre-degree-floor
uses: [S0001, S41400]
assumes: []
concludes: []
related: [S41480, S42219, S42220, S41166, S41401]
proofs: [attacks/auto-S42225-sre-degree-floor/README.md#01-rank-two]
referees: [attacks/auto-S42225-sre-degree-floor/referees.md#01-referee]
superseded_by:
tags: [stabilizer-renyi, calibration, exact-values]
lean:
statement_sha: ee30f710d0c8b3be
---

## Statement

Let $\Psi_2$ be as in [[S41400]] and $\chi$ the stabilizer rank ([[S0001]]).

1. *(Normal form.)* Every unit vector $f$ with $\chi(f)\le2$ is, up to a Clifford unitary, a global phase and tensoring with $|0\rangle$ qubits, the normalisation of either (A) $|0^r\rangle+c\,|+^r\rangle$ with $r\ge0$ and $c\in\mathbb C$, $|c|\le1$, or (B) $\alpha|0^r\rangle|0\rangle+\beta|+^r\rangle|1\rangle$ with $r\ge0$, $\alpha,\beta\in\mathbb C$, $|\alpha|^2+|\beta|^2=1$. $\Psi_2$ takes the same value on $f$ and on its normal form.
2. *(Closed form for (A).)* For $c=x+iy$, $\rho=|c|^2$, $u=2^{1-r/2}x$, $N=1+\rho+u$, the normalisation $f$ of $|0^r\rangle+c|+^r\rangle$ has
   $$\Psi_2(f)=\frac{2^{-r}}{N^4}\Big[N^4+(2^r-1)\big((1+u)^4+(\rho+u)^4\big)+2^{4-2r}\big(x^4E_r+y^4O_r\big)\Big],$$
   with $E_r=\frac{4^r+2^r}2-2^{r+1}+1$ and $O_r=\frac{4^r-2^r}2$.
3. *(Tails.)* In case (B), $\Psi_2(f)\ge(1-2^{-r})/8$. In case (A) with $|c|\le1$ and $r\ge3$, $\Psi_2(f)\ge\frac{1-2^{-r}}8\big(1-\frac{2^{-r/2}}{1-2^{-r/2}}\big)^4$, which is at least $0.1032$ for every $r\ge9$.
4. *(Calibration.)* Let $x^*=-0.9767361$, $c^*=x^*+i\sqrt{1-x^{*2}}$ and $g^*$ the normalisation of $|0^6\rangle+c^*|+^6\rangle$. Then $\chi(g^*)\le2$ and $\Psi_2(g^*)<0.0946662<65/686$. Hence for every $k\ge1$ the state $g^{*\otimes k}$ on $6k$ qubits has $\chi\le2^k$ and $\Psi_2(g^{*\otimes k})\le\chi(g^{*\otimes k})^{-D}$ with $D=\log_2(1/0.0946662)>3.40100$. Every exponent $C$ admissible in a bound $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$ (as in [[S42219]]) therefore satisfies $C\ge3.40100$.

## Description

[[S41480]](2a) used $c=-1$ and got the exponent $\log_2(686/65)\approx3.39970$. A complex phase does slightly better. A numerical minimisation of the closed form over $|c|\le1$ and $r\le8$, together with (B) at $r\le2$, finds no rank-2 state with smaller $\Psi_2$ than $g^*$. So rank-2 tensor powers seem unable to push the floor past about $3.4010$. This minimisation is evidence only and is not part of the statement.

The same notes report numerical searches with $s=3,\dots,6$ stabilizer terms: symmetric superpositions $\sum_jc_j|s_j\rangle^{\otimes r}$ of single-qubit stabilizer states, and two-block products. None beat degree $3.40$; the best was $3.13$ at $s=3$. The degree-29 target of [[S42219]] keeps a wide margin over every known calibration.

## History

- 2026-12-02 created by agent E (run 17, PR 84).
- 2026-12-02 refereed: fresh referee, Correct with minor fixes (`attacks/auto-S42225-sre-degree-floor/referees.md#01-referee`). Every clause was rechecked by hand, including $65/686$ at $c=-1$, the value $0.1032338$ at $r=9$, $\varphi(x^*)=0.0946661417$ and $D=3.4010068$. The three fixes were to the proof text and are folded in: the translation that absorbs $a\in\mathrm{im}\,L$, phases as $\mathbb Z_4$-quadratic forms, and $|\alpha|^8+|\beta|^8$.
