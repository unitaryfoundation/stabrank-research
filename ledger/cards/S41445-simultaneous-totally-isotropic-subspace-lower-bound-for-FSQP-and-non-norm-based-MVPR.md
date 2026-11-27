---
id: S41445
aliases: [S41445]
kind: theorem
title: Simultaneous totally-isotropic subspace lower bound for non-NORM-BASED FSQP and low-Schmidt MVPR
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0039, S41322]
assumes: []
concludes: []
related: [S0068, S0069, S40921, S41208, S41446]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [FSQP, quadratic-phase, Fourier-sparsity, symplectic, totally-isotropic, point-rank, MVPR, non-NORM-BASED, round62]
lean:
statement_sha: 2c95e82359900322
---

## Statement

- **(a) (Linear-up-to-log `FSQP` lower bound, 100% non-NORM-BASED.)** For all integers $w \ge 1$, $M \ge 1$, $s \ge 1$, if $\delta_{0^w}(x) = \sum_{t=1}^M i^{q_t(x)} f_t(x)$ for all $x \in \mathbb F_2^w$ where $q_1, \dots, q_M$ are $\mathbb Z_4$-quadratic forms on $\mathbb F_2^w$ and $|\mathrm{supp}(\hat f_t)| \le s$ for all $t \in [M]$, then
  $$2^{\lceil w / M \rceil} \ \le\ (2M - 1) s,$$
  so $(2M - 1) s \ge 2$ and
  $$M \ \ge\ \frac{w}{\lfloor \log_2((2M - 1) s) \rfloor}.$$
  If moreover every $q_t$ is a real $\mathbb F_2$-quadratic form ($q_t \in 2\mathbb Z_4$), then $2^{\lceil w / M \rceil} \le M s$ and $M \ge \frac{w}{\lfloor \log_2(M s) \rfloor}$. In particular:
  1. for all $s = \mathrm{poly}(w)$, $M = \Omega(w / \log w)$ (exponentially upgrading [[S41322]](c)'s $1 + \log_3(w/\log_2(2Ms))$ and matching [[S0068]] up to $\log w$ at $s = 1$);
  2. at $M = 2$, $s \ge \frac{1}{3}\, 2^{\lceil w / 2 \rceil}$ (and $s \ge \frac{1}{2}\, 2^{\lceil w / 2 \rceil}$ for real forms), strictly sharpening [[S41322]](b)'s $s > \frac{1}{2}\, 2^{w/3}$ to exponent $w / 2$.
- **(b) (Non-NORM-BASED low-Schmidt-rank `MVPR` corollary.)** If $|0^w\rangle_F \otimes |\Psi\rangle_R = \sum_{j=1}^r a_j |s_j\rangle + \sum_{t \in S_F} c_t |t\rangle$ on $F \cup R$ ($|F| = w \ge 1$, $|S_F| = M \ge 1$) satisfies $R_{\mathrm{mid}} := \sum_{j=1}^r \mathrm{SR}_{F|R}(s_j) < \chi(\Psi)$ and every $t \in S_F$ has full support on $F \times R$, then
  $$M \ \ge\ \frac{w}{\lfloor \log_2((2M - 1)(R_{\mathrm{mid}} + 1)) \rfloor}.$$

## Description

**100% non-NORM-BASED** breakthrough on Front 4 (`FSQP`, [[S41208]]/[[S41322]]): jumps exponentially from [[S41322]](c)'s logarithmic bound $M \ge 1 + \log_3(w/\log_2(2Ms))$ all the way to the linear-up-to-log threshold $M \ge w / \lfloor\log_2((2M - 1)s)\rfloor = \Omega(w/\log(ws))$, and simultaneously sharpens $M = 2$ from $s > \frac{1}{2} 2^{w/3}$ to $s \ge \frac{1}{3} 2^{\lceil w/2 \rceil}$ ($\frac{1}{2} 2^{\lceil w/2 \rceil}$ for real forms).

Proof idea (10 lines, pure $\mathbb F_2$-symplectic algebra — zero extent, zero fidelity, zero [[S2300]]/[[S2303]]/Lemma Q):
1. Normalize $q_1 \equiv 0$ by multiplying by $i^{-q_1(x) + q_1(0^w)}$. Using the exact $\bmod 4$ congruence $k \equiv (k \bmod 2) + 2(\binom{k}{2} \bmod 2) \pmod 4$, decompose every remaining $\mathbb Z_4$-quadratic form $q'_t$ ($2 \le t \le M$) as $q'_t(x) \equiv c_t + L_t(x) + 2 Q_t(x) \pmod 4$ with $\mathbb F_2$-linear $L_t$ and $\mathbb F_2$-quadratic $Q_t$, giving $i^{q'_t(x)} = i^{c_t}(-1)^{Q_t(x)}(\frac{1+i}{2} + \frac{1-i}{2}(-1)^{L_t(x)})$ (a linear combination of at most $2$ terms of the form $(-1)^{\text{quadratic}}$, or $1$ term for real forms).
2. Let $B_2, \dots, B_M \in \mathbb F_2^{w \times w}$ be the alternating polar matrices of $Q_2, \dots, Q_M$. Greedily build a simultaneous totally-isotropic subspace $V = \mathrm{span}\{v_1, \dots, v_d\} \le \mathbb F_2^w$ of dimension $d = \lceil w/M \rceil$: at step $j \le d$, $W_{j-1} := \bigcap_{t=2}^M \bigcap_{r=1}^{j-1} (B_t v_r)^\perp$ automatically contains $\mathrm{span}\{v_1, \dots, v_{j-1}\}$ (by alternatingness of $B_t$) and has $\dim W_{j-1} \ge w - (M - 1)(j - 1) \ge j$, supplying $v_j \in W_{j-1} \setminus \mathrm{span}\{v_1, \dots, v_{j-1}\}$.
3. On $V \cong \mathbb F_2^d$, every $Q_t|_V$ and $(Q_t + L_t)|_V$ becomes $\mathbb F_2$-linear, so $\delta_{0^d} = \delta_{0^w}|_V$ (Fourier sparsity $2^d$) is expressed as a sum of functions of total Fourier sparsity $\le s + 2(M - 1)s = (2M - 1)s$ (resp. $\le Ms$ for real forms).

Clause (b) applies (a) directly to [[S41322]](a)'s `FSQP` reduction with $s = R_{\mathrm{mid}} + 1$. Note that any further non-NORM-BASED push above $w/\log w$ at $s = 1$ already implies the first non-NORM-BASED superlinear lower bound on $E(w)$ ([[S0069]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.7 (Theorem 1.7).

## History

- 2026-11-25 created in round 62 by line 27 (Wave 5).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
