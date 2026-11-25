---
id: S41204
aliases: [S41204]
kind: proposition
title: exact stabilizer-code capture of W_m, left-move chi_delta-destruction barrier, Z-projection wall, and S39060 MVPR_delta calibration (NORM-BASED in d)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0040, S0062, S2305, S39060, S40923, S41205]
assumes: []
concludes: []
related: [S40926, S40927, S41081, S41200, S41201, S41202, S41207]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md]
referees: []
superseded_by: S41321
tags: [barrier, W-state, stabilizer-code, capture, approximate-rank, point-rank, NORM-BASED, round62]
lean:
statement_sha: 2b6438a513937a19
---

## Statement

- (a) (Exact stabilizer-code capture of $W_m$, non-NORM-BASED.) For every integer $m\ge 1$ and every stabilizer code $\mathcal C\subseteq(\mathbb C^2)^{\otimes m}$ of dimension $D=2^{k_0}$ ($0\le k_0\le m$) with orthogonal projector $P_{\mathcal C}$,
  $$\big\|P_{\mathcal C}|\hat W_m\rangle\big\|_2^2\ \le\ \frac{\log_2 D+\frac94}{m}.$$
  This matches $F_S(W_m)=\frac{9}{4m}$ at $k_0=0$ ($m\ge 3$, [[S39060]]) and is sharp up to $+\frac54$ at all $k_0\le m-1$ via computational-flat codes ($\frac{k_0+1}{m}$).
- (b) (Left-move $\chi_\delta$-destruction barrier — audit of `18-referee-14.md` §3(1), non-NORM-BASED.) For every $m\ge 3$ and $M>0$, $\Psi_M:=|\hat W_m\rangle-M|0^m\rangle$ differs from $|\hat W_m\rangle$ by a single stabilizer state ($|X_u|=1$), yet its normalization $\hat\Psi_M:=\Psi_M/\|\Psi_M\|_2$ satisfies $\chi_{1/M}(\hat\Psi_M)=1$ despite $\chi_{1/2}(\hat W_m)\ge\frac{9}{32}\frac{m}{\log_2 m+3}$ ([[S0062]]). Consequently, in approximate-rank Shell-$E_\infty$, $X_u$ cannot be moved to the LHS; keeping $X_u$ on the RHS in $S_{\mathrm{mid}}=X_u\cup M_{r^*}$ forces $r=\Theta(g_\delta)$ and hence $r>d$ whenever $K>\Theta(\sqrt{a g_\delta})$ (single-block) or $K>\Theta((Jm)^{\frac{J}{J+1}}g_\delta^{\frac{1}{J+1}})$ (multi-block).
- (c) ($Z$-projection annihilation wall for Subcase 2b, non-NORM-BASED.) For every $m\ge 2$, there exist $b:=\lceil\log_2 m\rceil$ commuting Hermitian $Z$-type Paulis $Z^{z_1},\dots,Z^{z_b}$ on $m$ qubits such that for every $\epsilon\in\{\pm 1\}^b$, $\prod_{j=1}^b\frac{I-\epsilon_j Z^{z_j}}{2}|W_m\rangle$ is $0$ or a single computational basis vector $|e_i\rangle$ (stabilizer rank $\le 1$).
- (d) (Calibration of [[S39060]] + multi-block `MVPR_\delta(\alpha)`, NORM-BASED.) Feeding $\chi_\delta(W_m^{\otimes J})=\Omega_\delta(J^2\log^2 m/\log(Jm))$ ([[S39060]] + [[S2305]]) into multi-block Shell-$E_\infty$ ([[S40923]]/[[S41205]]) under `MVPR_\delta(\alpha)` on $W_m^{\otimes J}\otimes W_m^{\otimes J}$ ($J=\lfloor m/16\rfloor$, $N=2Jm=\Theta(m^2)$) yields $\chi(W_m^{\otimes 2J})\ge N^{\frac{2\alpha}{\alpha+1}}/\mathrm{polylog}(N)$, which ties [[S40447]]'s $N^{4/3-o(1)}$ at $\alpha=2$ and beats $N^{4/3}$ iff either $\alpha>2$ or one supplies a superlinear approximate-rank bound $\chi_\delta(W_m^{\otimes J})\ge(Jm)^{1+\varepsilon}$ (yielding $N^{\frac{2(1+\beta)}{3}}>N^{4/3}$ at $\alpha=2$ whenever $\beta>1$).

## Description

Sharp structural characterization of both the power and the exact walls of approximate-rank / stabilizer-code methods on `MVPR_\delta(\alpha)`:
- Clause (a) proves that unlike general extent/fidelity bounds (exponential in $\log_2 D$), a stabilizer code of dimension $D$ captures only $O(\frac{\log_2 D}{m})$ of $|\hat W_m\rangle$'s squared norm (expanding $P_{\mathcal C}=2^{-u}\sum_{a\in U}g_a P_A$ and bounding weight-$2$ vectors in $U$ by a disjoint union of cliques with $\sum(s_r-1)=T\le u$, giving $(k_0+u+1+T(T+1))/2^u\le k_0+9/4$).
- Clause (b) catches and repairs a subtle flaw in Referee 18 §3(1) (`18-referee-14.md`): subtracting arbitrary-norm stabilizer vectors from $\Phi$ resurrects [[S41081]](a), so $X_u$ must stay on the RHS inside $S_{\mathrm{mid}}$, locking Shell-$E_\infty$ into the $r\gg d$ regime (just past [[S41202]]'s $r<d/(8\log_2(2K))$ reach).
- Clause (c) explains why Subcase 2b of [[S41200]] hits the exact $r/q_0\lesssim L_\Psi$ wall: $\lceil\log_2 m\rceil$ commuting $Z$-projectors kill $W_m$ down to rank $\le 1$ on every branch.
- Clause (d) calibrates the exact payoff of [[S39060]]+`MVPR_\delta(\alpha)`. Clauses (a)–(c) are non-NORM-BASED; clause (d) is NORM-BASED via [[S2305]]/[[S39060]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.4 (Proposition 1.5).

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
