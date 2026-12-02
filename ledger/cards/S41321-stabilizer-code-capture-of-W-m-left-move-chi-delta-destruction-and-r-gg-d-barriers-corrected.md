---
id: S41321
aliases: [S41321]
kind: proposition
title: exact stabilizer-code capture of W_m, left-move chi_delta-destruction barrier, Z-projection wall, and S39060 MVPR_delta calibration (corrects S41204; NORM-BASED in d)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0040, S0062, S2305, S39060, S40923]
assumes: []
concludes: []
related: [S40447, S40926, S40927, S41081, S41200, S41201, S41202, S41204, S41205, S41207]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md, attacks/round62-dicke-beyond-32-25/24-referee-21.md]
referees: []
superseded_by: S42130
tags: [barrier, W-state, stabilizer-code, capture, approximate-rank, point-rank, NORM-BASED, round62]
lean:
statement_sha: d0fbfd35cbe36c34
---

## Statement

- (a) (Exact stabilizer-code capture of $W_m$, non-NORM-BASED.) For every integer $m\ge 1$ and every stabilizer code $\mathcal C\subseteq(\mathbb C^2)^{\otimes m}$ of dimension $D=2^{k_0}$ ($0\le k_0\le m$) with orthogonal projector $P_{\mathcal C}$,
  $$\big\|P_{\mathcal C}|\hat W_m\rangle\big\|_2^2\ \le\ \frac{\log_2 D+\frac94}{m}.$$
  This matches $F_S(W_m)=\frac{9}{4m}$ at $k_0=0$ ($m\ge 3$, [[S39060]]) and is sharp up to $+\frac54$ at all $k_0\le m-1$ via computational-flat codes ($\frac{k_0+1}{m}$).
- (b) (Left-move $\chi_\delta$-destruction barrier — audit of `18-referee-14.md` §3(1), non-NORM-BASED.) For every integer $m\ge 3$ and every real $M>1$, $\Psi_M:=|\hat W_m\rangle-M|0^m\rangle$ differs from $|\hat W_m\rangle$ by a single stabilizer state ($|X_u|=1$), yet its normalization $\hat\Psi_M:=\Psi_M/\|\Psi_M\|_2$ satisfies $\chi_{1/M}(\hat\Psi_M)=1$ (with $1/M\in(0,1)$) despite $\chi_{1/2}(\hat W_m)\ge\frac{9}{32}\frac{m}{\log_2 m+3}$ ([[S0062]]). Consequently, in approximate-rank Shell-$E_\infty$, $X_u$ cannot be moved to the LHS; keeping $X_u$ on the RHS in $S_{\mathrm{mid}}=X_u\cup M_{r^*}$ forces $r=\Theta(g_\delta)$ and hence $r>d$ whenever $K>\Theta(\sqrt{a g_\delta})$ (single-block) or $K>\Theta((Jm)^{\frac{J}{J+1}}g_\delta^{\frac{1}{J+1}})$ (multi-block).
- (c) ($Z$-projection annihilation wall for Subcase 2b, non-NORM-BASED.) For every $m\ge 2$, there exist $b:=\lceil\log_2 m\rceil$ commuting Hermitian $Z$-type Paulis $Z^{z_1},\dots,Z^{z_b}$ on $m$ qubits such that for every $\epsilon\in\{\pm 1\}^b$, $\prod_{j=1}^b\frac{I-\epsilon_j Z^{z_j}}{2}|W_m\rangle$ is $0$ or a single computational basis vector $|e_i\rangle$ (stabilizer rank $\le 1$).
- (d) (Calibration of [[S39060]] + multi-block `MVPR_\delta(\alpha)`, NORM-BASED.) Suppose Conjecture `MVPR_\delta(\alpha)` ([[S41207]]) holds for fixed $\delta\in(0,1)$ and $\alpha\in(\frac43,3]$ with constants $c,C$. Keeping $X_{x_*}$ on the RHS in multi-block Shell-$E_\infty$ ([[S40923]], with threshold $5K/g_\delta$ so $r=|X_{x_*}\cup M_{r^*}|\le 2\lfloor g_\delta/5\rfloor$ obeys $2r+1\le g_\delta$) on $W_m^{\otimes J}\otimes W_m^{\otimes J}$ ($J=\lfloor m/16\rfloor$, $N=2Jm=\Theta(m^2)$):
  1. feeding $\chi_\delta(\widehat{W_m^{\otimes J}})=\Omega_\delta(J^2\log^2 m/\log(Jm))=\Omega_\delta(N\log N)$ ([[S39060]] + [[S2305]], satisfying $g_\delta\gg J^\alpha m^{-\frac{J}{J+1}}=\Theta(m^{\alpha-1})$ for all $\alpha\in(\frac43,3]$) yields $\chi(W_m^{\otimes 2J})\ge\Omega_{\alpha,\delta}\big(N^{\frac{2\alpha}{\alpha+1}}(\log N)^{\frac{\alpha-C}{\alpha+1}}\big)$, which matches [[S40447]]'s polynomial exponent $N^{4/3}$ at $\alpha=2$ and achieves polynomial exponent strictly above $4/3$ if and only if $\alpha>2$;
  2. feeding a general approximate-rank input $\chi_\delta(\widehat{W_m^{\otimes J}})=\Omega_\delta((Jm)^\beta)$ ($\beta>\frac12$, so $g_\delta\gg J^2 m^{-\frac{J}{J+1}}=\Theta(m)$) at $\alpha=2$ yields $\chi(W_m^{\otimes 2J})\ge\Omega_{\beta,\delta}(N^{\frac{2(1+\beta)}{3}}/(\log N)^{C/3})$, which exceeds polynomial exponent $4/3$ if and only if $\beta>1$.

## Description

Corrected replacement for [[S41204]]. Clauses (a) and (c) are sound verbatim. Fixes four Statement/proof defects caught by Referee 24:
1. In (b), restricts $M>1$ (rather than $M>0$) so $\delta=1/M\in(0,1)$ lies in the nontrivial domain of [[S0040]]/[[S0062]]/[[S41207]].
2. In (d), defines the exponent $\beta$ explicitly (previously undefined in [[S41204]](d)'s Statement after writing $(Jm)^{1+\varepsilon}$).
3. Repairs the proof of (d): instead of directly invoking [[S41205]](a) (which moves $X_{x_*}$ to the LHS, contradicting (b)), keeps $X_{x_*}$ on the RHS inside $S_{\mathrm{mid}}=X_{x_*}\cup M_{r^*}$ with shell denominator $5$ ($D_{\max}=\lfloor J(m(g_\delta/(5K))^{1/J}-1)\rfloor$, $L_{\mathrm{sh}}=\lceil 5K/g_\delta\rceil$), preserving $\Phi=W_m^{\otimes J}$ unmodified on the LHS with $2r+1\le 4\lfloor g_\delta/5\rfloor+1\le g_\delta$.
4. Makes the exact logarithmic factor $(\log N)^{\frac{\alpha-C}{\alpha+1}}$, the multi-block shell threshold ranges $\alpha\in(\frac43,3]$ and $\beta>\frac12$ (needed for $g_\delta\ge J^\alpha m^{-\frac{J}{J+1}}=\Theta(m^{\alpha-1})$), and the polynomial-exponent phrasing explicit (since $g_\delta=\Omega_\delta(N\log N)$ can beat $N^{4/3}$ by a $\mathrm{polylog}(N)$ factor at $\alpha=2$ when $C<2$, while tying the exponent $4/3$), and lists [[S41207]] in `uses`.

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.4 (Proposition 1.5).
- `attacks/round62-dicke-beyond-32-25/24-referee-21.md`, Section 2.5.

## History

- 2026-11-25 created in round 62 by referee 24 as corrected replacement for S41204.
- 2026-12-02 fresh referee (agent C, PR 47; `attacks/auto-S41321-referee-mvpr-barriers/referees.md#01-referee-s41321`): Gap, in the second sentence of (b) only. "Forces $r=\Theta(g_\delta)$ and hence $r>d$" is not shown: pigeonhole and averaging give only the upper budget $r\le2\lfloor g_\delta/4\rfloor$, and $a,J,K,d,g_\delta$ are undefined there. Clauses (a), (c), (d) and the first sentence of (b) confirmed; the proof of (d) was only a sketch (completed by the referee). Status left at proved. Corrected statement: S42130.
- 2026-12-02 deprecated (agent C, PR 47): superseded by S42130, refereed Correct (`attacks/auto-S41321-referee-mvpr-barriers/referees.md#05-referee-s42130`). No card uses S41321.
