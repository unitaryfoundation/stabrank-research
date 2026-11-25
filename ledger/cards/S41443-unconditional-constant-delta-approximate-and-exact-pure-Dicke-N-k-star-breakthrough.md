---
id: S41443
aliases: [S41443]
kind: theorem
title: Unconditional constant-delta approximate and exact pure-Dicke breakthrough chi_delta(D^N_k) >= c N k_* log(2N/k_*)/log(2N) via Gilbert-Varshamov Shell-E_infinity (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0040, S0314, S2305, S2442, S4090, S4300, S37385, S41200, S41560, S41441]
assumes: []
concludes: []
related: [S0046, S0351, S0622, S40447, S41203, S41320, S41444]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [Dicke, lower-bound, approximate-rank, constant-delta, superlinear, polynomial, Gilbert-Varshamov, Shell-E-infinity, NORM-BASED, round62]
lean:
statement_sha: fe2e188265a50793
---

## Statement

Let $N \ge 2$ and $1 \le k \le N - 1$ be integers, and put $k_* := \min(k, N - k) \in [1, \lfloor N/2 \rfloor]$.
- **(a) (Explicit constant-$\delta$ approximate stabilizer rank bound with $\delta$-independent constant.)** For every $\delta \in [0, 1)$ with $\gamma := 1 - \delta^2 \in (0, 1]$, every $N \ge 2$, and every integer $k$ satisfying
  $$64\log_2\!\left(\frac{2048 N}{\gamma^2}\right) \ \le\ k_* \ \le\ \frac{N}{1000},$$
  $$\chi_\delta\big(\hat D^N_k\big) \ \ge\ 2^{-18}\,\frac{N \cdot k_* \log_2(2N/k_*)}{\log_2(2N)}.$$
- **(b) (Universal exact pure-Dicke bound across all $1 \le k \le N - 1$.)** There exists a universal constant $c > 0$ such that for all $N \ge 2$ and $1 \le k \le N - 1$,
  $$\chi\big(D^N_k\big) \ \ge\ c\,\frac{N \cdot k_* \log_2(2N/k_*)}{\log_2(2N)}.$$
  In particular, for every fixed $\beta \in [\frac{1}{3}, 1)$ and $k_* = \lfloor N^\beta \rfloor$, $\chi(D^N_k) = \Omega_\beta(N^{1 + \beta})$ (zero logarithmic loss!), strictly beating [[S40447]](b) ($N^{4/3}2^{-C_1\sqrt{\log_2(2N)}}$), [[S2442]](1) ($\Theta_\beta(N^{2\beta}\log N)$), and [[S41320]] ($\Theta_\beta(N^{\frac{1+3\beta}{2}}\sqrt{\log N})$) across the entire window $\beta \in [\frac{1}{3}, 1)$ — attaining $\Omega(N^{4/3})$ at $\beta = \frac{1}{3}$, $\Omega(N^{3/2})$ at $\beta = \frac{1}{2}$, $\Omega(N^{5/3})$ at $\beta = \frac{2}{3}$, and $\Omega(N^{7/4})$ at $\beta = \frac{3}{4}$.
- **(c) (Constant-$\delta$ approximate pure-Dicke bound across $k_* \in [64\log_2(2048N/\gamma^2),\ (1-\varepsilon)N/2]$.)** For every fixed $\delta \in [0, 1)$ ($\gamma := 1 - \delta^2$) and $\varepsilon \in (0, 1)$, there exists $c_{\varepsilon, \delta} > 0$ such that for all $N \ge 2$ and all $k$ with $64\log_2(2048 N/\gamma^2) \le k_* \le (1 - \varepsilon)N/2$,
  $$\chi_\delta\big(\hat D^N_k\big) \ \ge\ c_{\varepsilon, \delta}\,\frac{N \cdot k_* \log_2(2N/k_*)}{\log_2(2N)},$$
  giving $\chi_\delta(\hat D^N_{\lfloor N^\beta \rfloor}) = \Omega_{\beta, \delta}(N^{1 + \beta})$ for every fixed $\beta \in (0, 1)$ (first unconditional superlinear approximate stabilizer rank of $D^N_k$ for $k_* \ll \sqrt N$, down to $k_* = \Theta_\delta(\log N)$, and beating [[S2442]](2) by $N^{1 - \beta}/\log N$ across all $\beta \in (0, 1)$).

## Description

Major unconditional breakthrough for pure Dicke states $D^N_k$ in **both** exact and constant-$\delta$ approximate stabilizer rank (even down to $\gamma = 1 - \delta^2 = 1/\mathrm{poly}(N)$!). Strictly supersedes [[S41320]] (improving $\frac{1 + 3\beta}{2}$ to $1 + \beta$, widening the breakthrough window below $N^{4/3}$ from $\beta = \frac{5}{9}$ all the way down to $\beta = \frac{1}{3}$, removing all $\log N$ losses at fixed $\beta \in [\frac{1}{3}, 1)$, AND upgrading from exact $\chi$ to arbitrary constant-$\delta$ approximate $\chi_\delta$ across all $\beta \in (0, 1)$).

Proof idea (**Direct Gilbert–Varshamov Shell-$E_\infty$**, bypassing block projection to $W_m^{\otimes J}$ completely):
1. Partition $[N] = C \sqcup R$ equally ($N_1 = \lfloor N/2 \rfloor$, $N_2 = \lceil N/2 \rceil$). Hypergeometric concentration localizes $|x|$ on $C$ inside $J_{\mathrm{good}} = [\frac{k}{4}, \frac{3k}{4}]$ up to error $< \gamma^2/64$.
2. Introduce a shifted shell floor $D_{\min} := \lfloor D_{\max}/2 \rfloor \ge 0.238 N$ and run pigeonhole across $L_{\mathrm{sh}} = \lceil 4K/g \rceil$ shells inside $(D_{\min}, D_{\max}]$, combined with [[S4090]](1) pivot averaging and Cauchy–Schwarz signal-vs-error selection to find $x_*$ with $j = |x_*| \in J_{\mathrm{good}}$, $|X_{x_*}| \le g/4$, $\|\mathcal E_0(x_*)\|_2 \le 5/\gamma$, and signal $Y(x_*) \ge \frac{7}{16}\gamma$.
3. Draw a random $w$-flat $F = x_* + V_F \subseteq H_{x_*}$ of codimension $D_0 + \lceil\log_2(8K)\rceil$. Because $D_0 \ge D_{\min} > 0.238 N \gg k\log_2(eN/k)$, a single union bound ensures $F$ avoids thin terms ($E_1$), avoids the entire Hamming ball $B_{\le k - j}(V_{x_*})$ ($E_2$, **Gilbert–Varshamov**, killing $D^N_k$ off $x_*$ identically!), and suppresses the off-slice error $\|\tilde{\mathcal E}_{\mathrm{off}}\|_2$ by $2^{-D_0/2} \ll 2^{-s}$ ($E_3$, cancelling the $c_s = 2^{s+2}-2$ amplification of [[S41441]]!).
4. Feed the exact Dicke code-capture bound [[S41440]](b) into [[S41441]](b) in two steps: Step A ($g = K$) bootstraps $K \ge 2^{-14} N k / \log_2(2N)$, and Step B ($g = \lfloor \lambda K \rfloor$ with $\lambda = \sqrt{k\log_2(2N/k)/N}$) optimizes $d = \Theta(\lambda N)$ against $\kappa(d/2, \hat D^{N_2}_{k_2})$ to prove (a). Clauses (b) and (c) stitch (a) with [[S0030]], [[S0314]]+[[S37385]], and [[S2442]].

**NORM-BASED** (depends on [[S2305]], [[S2442]], [[S37385]], and [[S41441]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.4 (Theorem 1.4).

## History

- 2026-11-25 created in round 62 by line 27 (Wave 5).
