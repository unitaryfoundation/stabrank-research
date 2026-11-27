---
id: S40840
aliases: [S40840]
kind: proposition
title: realizable stabilizer-Lagrangian disjoint-cycles barrier against dense forcing (corrects S40725) - K stabilizer states on N qubits satisfy all annulus and excess-distance telescoping-cutoff laws yet have min pairwise distance >= H0 and max MST<=N cluster size O(N/Lambda(K))
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S36780, S40603]
assumes: []
concludes: []
related: [S37881, S37911, S37942, S38297, S40401, S40407, S40604, S40722, S40724, S40725]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md, attacks/round62-dicke-beyond-32-25/12-referee-09.md]
referees: []
superseded_by:
tags: [barrier, closure, Lagrangian-distance, dense-forcing, construction, ceiling]
lean:
statement_sha: f6bdaaf6d953a33d
---

## Statement

(a) *(Abstract metric barrier)* Let $N \ge 2$, $K \ge 8$, $H : \{1, \dots, K\} \to \mathbb N_{\ge 1}$ nondecreasing with $H_0 = H(\lfloor K/2 \rfloor) \le N$, and $r = \lceil N / H_0 \rceil$. Whenever $K \ge 4 r$, there exists a finite metric space $(X, d)$ of size $|X| = K$ and diameter $N$ such that:
(1) for every $u \in X$ and every integer $0 \le \rho \le N - 1$, some $v \in X$ satisfies $\rho < d(u, v) \le \rho + H_0$;
(2) for every $u \in X$ and every integer $0 \le \rho \le N - 1$, ordering $X \setminus B(u, \rho) = \{w_1, \dots, w_M\}$ by nondecreasing excess distance $d_j = d(u, w_j) - \rho$ ($d_0 = 0 < d_1 \le \dots \le d_M$), we have $d_{k+1} - d_k \le H(M - k)$ for all $0 \le k \le M - 1$ and $\rho + d_M = N$;
(3) yet $d(x, y) \ge H_0$ for all $x \ne y \in X$, so every nonempty $S \subseteq X$ with $\mathrm{MST}_d(S) \le N$ satisfies $|S| \le \lfloor N / H_0 \rfloor + 1$.
(b) *(Realizable $N$-qubit stabilizer-Lagrangian barrier)* Let $N \ge 100$ and $K \ge 8$ be integers, $H(m) = \lfloor \Lambda(m) + \log_2 K \rfloor + 2$ ($\Lambda$ of [[S36660]]), $H_0 = H(\lfloor K/2 \rfloor)$, $r = \lfloor N / H_0 \rfloor$, and $t = \lceil \sqrt{2\log_2(2 K^2)} \rceil + 1$. Assume $N \ge 2 H_0$ (so $r \ge 2$) and $K = 2 r m$ for an integer $m \ge 2$. Then there exists a set $X$ of $K$ stabilizer states on $N$ qubits (with the exact Lagrangian metric $\delta$ of [[S36780]]) such that:
(1) every $x \in X$ has support dimension $d_x = \dim V_x \ge N - t + 1$;
(2) for every $x \in X$ and every integer $0 \le \rho \le N - t$, some $v \in X$ satisfies $\rho < \delta(x, v) \le \rho + H_0$ (and in fact for every integer $\rho \ge 0$ with $\rho \le d_x - 3 - \lfloor \log_2 |B(x, \rho)| \rfloor$, some $v \in X$ satisfies $\rho < \delta(x, v) \le \rho + H_0$);
(3) for every $x \in X$ and every integer $0 \le \rho \le N - t$, ordering $X \setminus B(x, \rho) = \{w_1, \dots, w_M\}$ by nondecreasing excess distance $d_j = \delta(x, w_j) - \rho$ ($d_0 = 0 < d_1 \le \dots \le d_M$), we have $d_{k+1} - d_k \le H(M - k)$ for all $0 \le k \le M - 1$ and $\rho + d_M \ge N - t + 1$;
(4) yet $\delta(x, y) \ge H_0$ for all $x \ne y \in X$, so every nonempty $S \subseteq X$ with $\mathrm{MST}_\delta(S) \le N$ has $|S| \le r + 1 = \lfloor N / H_0 \rfloor + 1 = O(N / \Lambda(K))$.

## Description

Corrected replacement for [[S40725]]. Fixes two issues: (i) in [[S40725]](a)(2) and (b)(3), $d_j$ was phrased as "the sorted positive distances ... from $u$" without subtracting $\rho$, which literally makes $\rho + d_M = N$ and $d_1 - d_0 \le H(M)$ false whenever $\rho \ge H_0$; defining $d_j = d(u, w_j) - \rho$ (resp. $\delta(x, w_j) - \rho$) matches [[S40724]] and restores full validity; (ii) completes the missing subcase $N' = r H_0 \ge N - t + 1$ (e.g. $H_0 \mid N$) in the proof of (b)(3), where the antipodal cycle vertex $x_{\mathrm{opp}} \in C_a$ at distance $N'$ lies inside $[N - t + 1, N]$ rather than before it — the step from $(r - 1) H_0$ (or $\rho$) into $[N - t + 1, N]$ still has jump at most $N' - (r - 1) H_0 = H_0$ with $M - k \ge K - 2r + 1 > \lfloor K/2 \rfloor$, and all remaining elements lie in $[N - t + 1, N]$ of width $t - 1 < H(1)$. Also records in (b)(2) that since $t \le \lfloor \log_2 K \rfloor + 3$ for all $K \ge 8$ (as $2 + 4\log_2 K < 4\lfloor \log_2 K \rfloor + 6 < (\lfloor \log_2 K \rfloor + 2)^2$), any $\rho > N - t$ with $\rho \le d_x - 3 - \lfloor \log_2 |B(x, \rho)| \rfloor$ forces $\lfloor \log_2 |B(x, \rho)| \rfloor \le t - 4 < \lfloor \log_2 K \rfloor$, so $B(x, \rho) \ne X$ and every remaining vertex lies in $(\rho, N] \subseteq (\rho, \rho + H_0]$. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.5 (Proposition 1.6); referee audit, subcase completion, and corrected statement in `attacks/round62-dicke-beyond-32-25/12-referee-09.md`.

## History

- 2026-11-25 created in round 62 by referee 12 as corrected replacement for S40725.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
