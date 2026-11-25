---
id: S41442
aliases: [S41442]
kind: theorem
title: Code-capture quadratic MVPR(2) strictly beyond r = d/log d and entangled R-span collapse barrier (NORM-BASED in a-b)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S41560, S41441]
assumes: []
concludes: []
related: [S40926, S41202, S41207, S41321]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [point-rank, MVPR, quadratic, stabilizer-code, capture, barrier, W-state, W-tower, Dicke, NORM-BASED, round62]
lean:
statement_sha: e74b6d4027a90b50
---

## Statement

Let $F, R$ be disjoint finite qubit sets ($|F| = w \ge d \ge 1$, $|R| = n_R \ge 0$), $r \ge 0$, $|\hat\Psi\rangle \in (\mathbb C^2)^{\otimes n_R}$ a unit vector, and suppose
$$|0^w\rangle_F \otimes |\hat\Psi\rangle_R \ =\ \sum_{j=1}^r a_j |s_j\rangle \ +\ \sum_{t \in S_F} c_t |t\rangle$$
with arbitrarily entangled stabilizer states $s_1, \dots, s_r$ and $t \in S_F$ obeying $\dim \pi_F(\mathrm{supp}\, t) \ge d$ for every $t \in S_F$. Put $K := r + |S_F| \ge 2$ and $\ell := \log_2(2K)$.
- **(a) (Master Code-Capture Contradiction Criterion, NORM-BASED.)** No integer $q_0 \in [2, K]$ can simultaneously satisfy
  $$(4 q_0 - 6)\ell + \frac{2K}{q_0} + 2 \ \le\ d \qquad \text{and} \qquad \left(r = 0 \quad\text{or}\quad \frac{r}{q_0} + \log_2(32 r) \ <\ \log_2\!\left(\frac{1}{\kappa\big(\lfloor(4q_0 - 6)\ell\rfloor,\, \hat\Psi\big)}\right)\right).$$
- **(b) (Quadratic `MVPR(2)` pushed strictly past $r = d/\log d$, NORM-BASED.)** Suppose $d \ge 16\ell$. Then $r + |S_F| \ge \frac{d^2}{128\log_2(2(r + |S_F|))}$ (and hence $r + |S_F| \ge \frac{d^2}{256\log_2(2d)}$) holds unconditionally in each of the following regimes:
  1. $|\hat\Psi\rangle = |\hat W_m\rangle$ ($m \ge 1$) and $r \le \frac{d}{16\ell}\log_2\!\left(\frac{m}{64\max(r, 1)(d/2 + 9/4)}\right)$ (eliminating the $1/\log d$ loss in $r$ once $m \ge 64 d^3$ and reaching $r \gg d$ when $m = d^{\omega(1)}$);
  2. $|\hat\Psi\rangle = |\widehat{W_m^{\otimes J}}\rangle$ ($J \ge 1, m \ge 1$, $d \le \frac{Jm}{2}$) and $r \le \frac{d}{16\ell}\left(J\log_2\!\left(\frac{m}{d/(2J) + 9/4}\right) - \log_2(64\max(r, 1))\right)$ (shattering [[S41202]]'s $r < d/(8\ell)$ ceiling by a polynomial factor $\Theta(J \log(Jm/(d + 5J)))$, reaching $r \gg d^{3/2}$ when $J \gg \sqrt d$);
  3. $|\hat\Psi\rangle = |\hat D^n_k\rangle$ ($n \ge 2, 1 \le k \le n - 1, d \le n/4$) and $r \le \frac{d}{16\ell}\left(k_*\log_2\!\left(\frac{n}{(e/2)d + (3 + 2\sqrt 2)k_*}\right) - \log_2(64\max(r, 1))\right)$.
- **(c) (Entangled $R$-Span Collapse Barrier, non-NORM-BASED.)** For all integers $w \ge m \ge 1$, the single stabilizer state $|s_1\rangle := 2^{-m/2}\sum_{x \in \mathbb F_2^m} |x, 0^{w - m}\rangle_F \otimes |x\rangle_R$ on $F \cup R$ satisfies $V_1 := \mathrm{span}\{s_1(x, \cdot) : x \in \mathbb F_2^w\} = (\mathbb C^2)^{\otimes m}$, so $P_{V_1^\perp}|\hat W_m\rangle = 0$ already at $r = 1$. Thus pure $R$-span orthogonalization ([[S41440]](d)) cannot handle entangled $S_{\mathrm{mid}}$.

## Description

Directly addresses Front 1 (pushing `MVPR(2)` past [[S41202]]'s $r < d/(8\ell)$ barrier and calibrating the remaining obstruction for [[S41207]]/[[S40926]]). Feeding the exact stabilizer-code capture bounds [[S41440]](a)–(b) into the Code-Capture Split Decomposition Engine [[S41441]](b) replaces the generic $L_\Psi - 4 q_0 \ell$ budget (which collapsed completely at $q_0 = \lfloor d/(8\ell) \rfloor$ once $d > 2 L_\Psi$) with the much larger code-capture deficit $\log_2(1/\kappa(d/2, \hat\Psi))$.

- For $\Psi = W_m^{\otimes J}$ and $\Psi = D^n_k$, this shatters [[S41202]]'s $r < d/(8\ell)$ ceiling by a **polynomial factor $\Theta(J\log(Jm/(d+5J)))$** (resp. $\Theta(k_*\log(n/(d+k_*)))$), unlocking $r \gg d^{3/2}$ and powering the unconditional breakthroughs [[S41443]] and [[S41444]].
- For single-block $\Psi = W_m$, it eliminates the $1/\log d$ loss once $m \ge 64 d^3$ and reaches $r \gg d$ when $m = d^{\omega(1)}$.
- Conversely, clause (c) proves a sharp structural barrier explaining why pure $R$-span orthogonalization (via [[S41440]](d)'s multi-code hull residual $|\eta_S\rangle$) cannot settle [[S41207]] in the remaining inverse-polynomial regime ($J = 1$, $m = \Theta(r \log r)$, $d/\log d \lesssim r \ll d^2$): a single Bell-entangled stabilizer state $|s_1\rangle$ already spans the entire $2^m$-dimensional Hilbert space on $R$ across its $F$-slices, killing $P_{V_1^\perp}|\hat W_m\rangle$ at $r = 1$.

**NORM-BASED** in (a)–(b) (via [[S41441]]); clause (c) is purely algebraic (**non-NORM-BASED**).

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.3 (Theorem 1.3).

## History

- 2026-11-25 created in round 62 by line 27 (Wave 5).
