---
id: S40725
aliases: [S40725]
kind: proposition
title: realizable stabilizer-Lagrangian disjoint-cycles barrier against dense forcing - K stabilizer states on N qubits satisfy all closure and telescoping-cutoff laws yet have min pairwise distance >= H0 and max MST<=N cluster size O(N/Lambda(K))
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S36780, S40603]
assumes: []
concludes: []
related: [S37881, S37911, S37942, S38297, S40401, S40407, S40604, S40722, S40724]
proofs: [attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md]
referees: []
superseded_by: S40840
tags: [barrier, closure, Lagrangian-distance, dense-forcing, construction, ceiling]
lean:
statement_sha: 60aaf8f9b8547843
---

## Statement

(a) *(Abstract metric barrier)* Let $N \ge 2$, $K \ge 8$, $H : \{1, \dots, K\} \to \mathbb N_{\ge 1}$ nondecreasing with $H_0 = H(\lfloor K/2 \rfloor) \le N$, and $r = \lceil N / H_0 \rceil$. Whenever $K \ge 4 r$, there exists a finite metric space $(X, d)$ of size $|X| = K$ and diameter $N$ such that:
(1) for every $u \in X$ and every integer $0 \le \rho \le N - 1$, some $v \in X$ satisfies $\rho < d(u, v) \le \rho + H_0$;
(2) for every $u \in X$ and every integer $0 \le \rho \le N - 1$, the sorted positive distances $0 = d_0 < d_1 \le \dots \le d_M$ of $X \setminus B(u, \rho)$ from $u$ satisfy $d_{k+1} - d_k \le H(M - k)$ for all $0 \le k \le M - 1$ and $\rho + d_M = N$;
(3) yet $d(x, y) \ge H_0$ for all $x \ne y \in X$, so every nonempty $S \subseteq X$ with $\mathrm{MST}_d(S) \le N$ satisfies $|S| \le \lfloor N / H_0 \rfloor + 1$.
(b) *(Realizable $N$-qubit stabilizer-Lagrangian barrier)* Let $N \ge 100$ and $K \ge 8$ be integers, $H(m) = \lfloor \Lambda(m) + \log_2 K \rfloor + 2$ ($\Lambda$ of [[S36660]]), $H_0 = H(\lfloor K/2 \rfloor)$, $r = \lfloor N / H_0 \rfloor$, and $t = \lceil \sqrt{2\log_2(2 K^2)} \rceil + 1$. Assume $N \ge 2 H_0$ (so $r \ge 2$) and $K = 2 r m$ for an integer $m \ge 2$. Then there exists a set $X$ of $K$ stabilizer states on $N$ qubits (with the exact Lagrangian metric $\delta$ of [[S36780]]) such that:
(1) every $x \in X$ has support dimension $d_x = \pi_x \ge N - t + 1$;
(2) for every $x \in X$ and every integer $0 \le \rho \le N - t$, some $v \in X$ satisfies $\rho < \delta(x, v) \le \rho + H_0$;
(3) for every $x \in X$ and every integer $0 \le \rho \le N - t$, the sorted distances $0 = d_0 < d_1 \le \dots \le d_M$ of $X \setminus B(x, \rho)$ from $x$ satisfy $d_{k+1} - d_k \le H(M - k)$ for all $0 \le k \le M - 1$ and $\rho + d_M \ge N - t + 1$;
(4) yet $\delta(x, y) \ge H_0$ for all $x \ne y \in X$, so every nonempty $S \subseteq X$ with $\mathrm{MST}_\delta(S) \le N$ has $|S| \le r + 1 = \lfloor N / H_0 \rfloor + 1 = O(N / \Lambda(K))$.

## Description

Sharp barrier proving that *no* purely metric or Lagrangian-geometry closure argument — even combining every single-centre and multi-centre radius-only closure ([[S40401]]), directional closure ([[S40407]], [[S40722]]), and Telescoping-Cutoff Closure ([[S40724]]) — can force dense clusters ($\gg N / \Lambda(K)$ terms of $\mathrm{MST} \le N$) or break the $O(N^{4/3})$ ceiling ([[S40604]], [[S40524]]) across the entire window $N^{4/3} \le K \le N^2 2^{-C_0\sqrt{\log_2(2N)}}$.

Construction for (b): build an isometric $2 r$-cycle $C_0$ of $N$-qubit product stabilizer states using a sliding window of $r$ blocks of $H_0$ qubits in $|+\rangle^{\otimes H_0}$ vs $|0\rangle^{\otimes H_0}$ (so $\delta(v_i, v_j) = \mathrm{dist}_{\mathrm{cyc}}(i, j) \cdot H_0$), then apply $m$ independent uniformly random Cliffords $U_1, \dots, U_m \in \mathrm{Cliff}_N$. By [[S40603]](b.2) and a union bound over $< K^2$ pairs, with probability $> 1/2$ every state has $d_x \ge N - t + 1$ and every inter-cycle pair has $\delta(x, y) \in [N - t + 1, N]$. Since $2(t - 1) < 10 + \log_2 K < H(1) \le H_0$, all pairwise distances are $\ge H_0$, while every annulus up to $N - t$ and every telescoping-cutoff inequality $d_{k+1} - d_k \le H(M - k)$ hold at every vertex. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md`, Section 1.5 (Proposition 1.6).

## History

- 2026-11-25 created in round 62 (wave 2) by line 09.
