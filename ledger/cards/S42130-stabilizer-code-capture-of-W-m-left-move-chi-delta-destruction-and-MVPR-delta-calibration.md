---
id: S42130
aliases: [S42130]
kind: proposition
title: exact stabilizer-code capture of W_m, left-move chi_delta-destruction (no bounded-cost removal of a stabilizer summand), Z-projection wall, and S39060 MVPR_delta calibration (corrects the second sentence of (b) of S41321; NORM-BASED in d)
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S41321-referee-mvpr-barriers
uses: [S0001, S0004, S0040, S0062, S2305, S39060, S40923]
assumes: []
concludes: []
related: [S41321, S41204, S41205, S41207, S40447, S40680, S41081]
proofs: [attacks/auto-S41321-referee-mvpr-barriers/README.md#03-successor-s42130, attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md, attacks/round62-dicke-beyond-32-25/24-referee-21.md]
referees: [attacks/auto-S41321-referee-mvpr-barriers/referees.md#05-referee-s42130]
superseded_by:
tags: [barrier, W-state, stabilizer-code, capture, approximate-rank, point-rank, NORM-BASED]
lean:
statement_sha: 56cfd1f1cf8693d7
---

## Statement

- (a) (Exact stabilizer-code capture of $W_m$, non-NORM-BASED.) For every integer $m\ge 1$ and every stabilizer code $\mathcal C\subseteq(\mathbb C^2)^{\otimes m}$ of dimension $D=2^{k_0}$ ($0\le k_0\le m$) with orthogonal projector $P_{\mathcal C}$,
  $$\big\|P_{\mathcal C}|\hat W_m\rangle\big\|_2^2\ \le\ \frac{\log_2 D+\frac94}{m}.$$
  This matches $F_S(W_m)=\frac{9}{4m}$ at $k_0=0$ ($m\ge 3$, [[S39060]]) and is sharp up to $+\frac54$ at all $k_0\le m-1$ via computational-flat codes ($\frac{k_0+1}{m}$).
- (b) (Left-move $\chi_\delta$-destruction barrier, non-NORM-BASED.) For every integer $m\ge 3$ and every real $M>1$, $\Psi_M:=|\hat W_m\rangle-M|0^m\rangle$ differs from $|\hat W_m\rangle$ by a single stabilizer state ($|X_u|=1$), yet its normalization $\hat\Psi_M:=\Psi_M/\|\Psi_M\|_2$ satisfies $\chi_{1/M}(\hat\Psi_M)=1$ (with $1/M\in(0,1)$) despite $\chi_{1/2}(\hat W_m)\ge\frac{9}{32}\frac{m}{\log_2 m+3}$ ([[S0062]]). Consequently, for every $\delta\in(0,1)$ there is no constant $A$ such that $\chi_\delta(\widehat{\Phi+c\sigma})\ge\chi_\delta(\hat\Phi)-A$ for every nonzero vector $\Phi$, every normalized stabilizer state $\sigma$ and every scalar $c$ with $\Phi+c\sigma\ne0$ (here $\hat v:=v/\|v\|_2$).
- (c) ($Z$-projection annihilation wall for Subcase 2b, non-NORM-BASED.) For every $m\ge 2$, there exist $b:=\lceil\log_2 m\rceil$ commuting Hermitian $Z$-type Paulis $Z^{z_1},\dots,Z^{z_b}$ on $m$ qubits such that for every $\epsilon\in\{\pm 1\}^b$, $\prod_{j=1}^b\frac{I-\epsilon_j Z^{z_j}}{2}|W_m\rangle$ is $0$ or a single computational basis vector $|e_i\rangle$ (stabilizer rank $\le 1$).
- (d) (Calibration of [[S39060]] + multi-block `MVPR_\delta(\alpha)`, NORM-BASED.) Suppose Conjecture `MVPR_\delta(\alpha)` ([[S41207]]) holds for fixed $\delta\in(0,1)$ and $\alpha\in(\frac43,3]$ with constants $c,C$. Keeping $X_{x_*}$ on the RHS in multi-block Shell-$E_\infty$ ([[S40923]], with threshold $5K/g_\delta$ so $r=|X_{x_*}\cup M_{r^*}|\le 2\lfloor g_\delta/5\rfloor$ obeys $2r+1\le g_\delta$) on $W_m^{\otimes J}\otimes W_m^{\otimes J}$ ($J=\lfloor m/16\rfloor$, $N=2Jm=\Theta(m^2)$):
  1. feeding $\chi_\delta(\widehat{W_m^{\otimes J}})=\Omega_\delta(J^2\log^2 m/\log(Jm))=\Omega_\delta(N\log N)$ ([[S39060]] + [[S2305]], satisfying $g_\delta\gg J^\alpha m^{-\frac{J}{J+1}}=\Theta(m^{\alpha-1})$ for all $\alpha\in(\frac43,3]$) yields $\chi(W_m^{\otimes 2J})\ge\Omega_{\alpha,\delta}\big(N^{\frac{2\alpha}{\alpha+1}}(\log N)^{\frac{\alpha-C}{\alpha+1}}\big)$, which matches [[S40447]]'s polynomial exponent $N^{4/3}$ at $\alpha=2$ and achieves polynomial exponent strictly above $4/3$ if and only if $\alpha>2$;
  2. feeding a general approximate-rank input $\chi_\delta(\widehat{W_m^{\otimes J}})=\Omega_\delta((Jm)^\beta)$ ($\beta>\frac12$, so $g_\delta\gg J^2 m^{-\frac{J}{J+1}}=\Theta(m)$) at $\alpha=2$ yields $\chi(W_m^{\otimes 2J})\ge\Omega_{\beta,\delta}(N^{\frac{2(1+\beta)}{3}}/(\log N)^{C/3})$, which exceeds polynomial exponent $4/3$ if and only if $\beta>1$.

## Description

Corrected replacement for [[S41321]]. Clauses (a), (c), (d) and the first sentence of (b) are word for word. The second sentence of (b) of S41321 said that keeping $X_u$ on the right "forces $r=\Theta(g_\delta)$ and hence $r>d$ whenever $K>\Theta(\sqrt{ag_\delta})$ ..."; the fresh referee `attacks/auto-S41321-referee-mvpr-barriers/referees.md#01-referee-s41321` found that only the upper budget $r\le2\lfloor g_\delta/4\rfloor$ is shown, with undefined symbols. It is replaced by the precise statement the example proves: a stabilizer summand cannot be removed at bounded cost in $\chi_\delta$. The proof of (d), a sketch in round 62, is written out in `03-successor-S42130.md`, Section 3. NORM-BASED in (d) only.

## Evidence

- `attacks/auto-S41321-referee-mvpr-barriers/README.md#03-successor-s42130`.
- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Sections 1.4 and 1.5.
- `attacks/round62-dicke-beyond-32-25/24-referee-21.md`, Section 2.5.

## History

- 2026-12-02 created by agent C (PR 47) as the corrected replacement for S41321, after the fresh referee `attacks/auto-S41321-referee-mvpr-barriers/referees.md#01-referee-s41321` found a gap in the second sentence of its clause (b).
- 2026-12-02 fresh referee (agent C, PR 47; `attacks/auto-S41321-referee-mvpr-barriers/referees.md#05-referee-s42130`): Correct, every clause ((a), (b), (c), (d)(1), (d)(2)). The internal shell steps of [[S40923]] were taken from that refereed card, not re-checked; the change of threshold from 4 to 5 alters constants only, which were re-checked. Cosmetic: "$|X_u|=1$" in (b) is undefined notation; in (c) the surviving vector is a multiple of $|e_i\rangle$ if $W_m$ is normalized. Status set to refereed.
