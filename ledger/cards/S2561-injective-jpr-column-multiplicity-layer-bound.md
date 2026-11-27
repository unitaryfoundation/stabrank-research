---
id: S2561
kind: theorem
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N04.md]
priority: high
tags: [Dicke, affine-flats, parity-check-matrix, column-multiplicity, krawtchouk, layer-bound]
uses: [S1640, S2560, S4171]
related: [S1641, S2562, S2565, S2567, S2569]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Exact injective (j,p,r) column-multiplicity layer bound for affine flats meeting a Dicke layer"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
statement_sha: 102369b2ba30e7c6
---

## Statement

Let $1 \le k \le n$ and let $A = \{x \in \mathbb{F}_2^n : M x = b\}$ be a $d$-dimensional affine flat with invariants $(s_0(A), \{s_v(A)\}_{v \ne 0}, s_{\max}(A), q_{\mathrm{nz}}(A), d_{\mathrm{pair}}(A), d_{\mathrm{code}}(A))$ as in [[S2560]]. Let $w_0(\bar{A}) := \min_{u \in \bar{A}} |u|$ be the minimum Hamming weight of the reduced coset $\bar{A}$ ($w_0(\bar{A}) = 0$ if $0 \in A$, $w_0(\bar{A}) = 1$ if $0 \notin A$ and $s_b(A) \ge 1$, and $w_0(\bar{A}) \ge 2$ if $0 \notin A$ and $s_b(A) = 0$), and for each $r \ge 0$, let $N_r(\bar{A}) := |\bar{A} \cap \Lambda_r(q_{\mathrm{nz}}(A))|$.

1. **(Exact Injective $(j, p, r)$ Layer Decomposition Bound):** Let
   $$E_{2p}(A) := \big|V_{\mathrm{pair}}(A) \cap \Lambda_{2p}(n - s_0(A))\big| = [t^{2p}] \prod_{v \ne 0,\, s_v(A) \ge 2} \frac{(1 + t)^{s_v(A)} + (1 - t)^{s_v(A)}}{2} \le D_{2p}\!\big(d_{\mathrm{pair}}(A)\big).$$
   Then
   $$|A \cap \Lambda_k| \le \sum_{\substack{j, p, r \ge 0 \\ j + 2p + r = k \\ r \ge w_0(\bar{A})}} \binom{s_0(A)}{j} E_{2p}(A)\, N_r^{\mathrm{odd}}(A) \le \sum_{\substack{j, p, r \ge 0 \\ j + 2p + r = k \\ r \ge w_0(\bar{A})}} \binom{s_0(A)}{j} D_{2p}\!\big(d_{\mathrm{pair}}(A)\big) N_r^{\mathrm{odd}}(A),$$
   where $N_r^{\mathrm{odd}}(A) := \sum_{u \in \bar{A} \cap \Lambda_r(q_{\mathrm{nz}}(A))} \prod_{v \in \mathrm{supp}(u)} s_v(A) \le s_{\max}(A)^r N_r(\bar{A})$.

2. **(Explicit Low-$r$ and General-$r$ Odd-Block Bounds):**
   - $N_0^{\mathrm{odd}}(A) = \mathbf{1}_{0 \in A}$;
   - $N_1^{\mathrm{odd}}(A) = s_b(A)\,\mathbf{1}_{0 \notin A} \le s_{\max}(A)\,\mathbf{1}_{0 \notin A}$;
   - if $0 \in A$, then $N_1^{\mathrm{odd}}(A) = N_2^{\mathrm{odd}}(A) = 0$; if $0 \notin A$, then $N_2^{\mathrm{odd}}(A) \le \frac{s_{\max}(A)}{2}(n - s_0(A) - s_b(A))$;
   - for every $r \ge 1$,
     $$N_r^{\mathrm{odd}}(A) \le \min\!\left(\frac{s_{\max}(A)}{r} \binom{n - s_0(A)}{r - 1},\; s_{\max}(A)^r \left(D_{r-1}\!\big(d_{\mathrm{code}}(A)\big) + \frac{1}{r}\binom{d_{\mathrm{code}}(A)}{r-1}\right)\right).$$

## Proof

**Part 1:** By [[S2560]](1), $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{rest}}$. For any $x = (x_{\mathrm{free}}, z) \in A \cap \Lambda_k$, let $j = |x_{\mathrm{free}}| \in [0, s_0(A)]$, so $|z| = k - j$. For each non-zero column class $C_v(A)$, let $S_v := \mathrm{supp}(z) \cap C_v(A)$ and $w_v := |S_v|$. Let $u = \pi(z) \in \bar{A}$, where $u_v = w_v \bmod 2 \in \{0, 1\}$, and let $r = |u| \ge w_0(\bar{A})$ be the number of odd-occupied classes $C_v(A)$. Since $w_v \equiv u_v \pmod 2$ and $w_v \ge u_v$, the excess weight $\sum_{v \ne 0} (w_v - u_v) = k - j - r$ is a non-negative even integer $2p$.

Fix $u \in \bar{A} \cap \Lambda_r(q_{\mathrm{nz}}(A))$. For each class $v \in \mathrm{supp}(u)$ ($u_v = 1$, $w_v \ge 1$), let $a_v := \min S_v \in C_v(A)$ be the smallest coordinate in $S_v$ under the standard ordering of $[n]$. Define $y \in \mathbb{F}_2^{[n] \setminus C_0(A)}$ by setting $\mathrm{supp}(y) \cap C_v(A) = S_v \setminus \{a_v\}$ for $v \in \mathrm{supp}(u)$ and $\mathrm{supp}(y) \cap C_v(A) = S_v$ for $v \notin \mathrm{supp}(u)$. Then $|y \cap C_v(A)| = w_v - u_v$ is even for every $v \ne 0$, so $y \in V_{\mathrm{pair}}(A) \cap \Lambda_{2p}(n - s_0(A))$. The map $z \mapsto (u, (a_v)_{v \in \mathrm{supp}(u)}, y)$ is injective because $\mathrm{supp}(z) = \mathrm{supp}(y) \sqcup \{a_v : v \in \mathrm{supp}(u)\}$. Summing over the $\prod_{v \in \mathrm{supp}(u)} s_v(A)$ choices for $(a_v)_{v \in \mathrm{supp}(u)}$ and the $E_{2p}(A) = |V_{\mathrm{pair}}(A) \cap \Lambda_{2p}(n - s_0(A))|$ choices for $y$, and bounding $E_{2p}(A) \le D_{2p}(d_{\mathrm{pair}}(A))$ via [[S0047]] since $\dim V_{\mathrm{pair}}(A) = d_{\mathrm{pair}}(A)$, yields Part 1.

**Part 2:** For $r = 0$, $0 \in \bar{A} \iff 0 \in A$, so $N_0^{\mathrm{odd}}(A) = \mathbf{1}_{0 \in A}$. For $r = 1$, a weight-1 vector $e_v \in \bar{A}$ satisfies $\bar{M} e_v = b \iff v = b$, so $N_1^{\mathrm{odd}}(A) = s_b(A)\mathbf{1}_{0 \notin A}$. If $0 \in A$, $\bar{A} = \bar{A}_0$ has minimum distance $\ge 3$ by [[S2560]](1), so $N_1(\bar{A}) = N_2(\bar{A}) = 0$. If $0 \notin A$, any $u \in \bar{A} \cap \Lambda_2$ consists of $\{v, w\}$ with $v + w = b$ ($v, w \notin \{0, b\}$); for each $v$, $w = v + b$ is unique, so $\sum_{\{v, w\}: v+w=b} s_v(A) s_w(A) \le \frac{s_{\max}(A)}{2} \sum_{v \notin \{0, b\}} s_v(A) = \frac{s_{\max}(A)}{2}(n - s_0(A) - s_b(A))$.
For general $r \ge 1$, given any $(r-1)$-subset of $[n] \setminus C_0(A)$ choosing $i_1, \dots, i_{r-1}$ from distinct classes $v_1, \dots, v_{r-1}$, the $r$-th class $v_r = b + \sum_{t=1}^{r-1} v_t$ is uniquely determined and has at most $s_{\max}(A)$ elements; each $r$-tuple of classes is counted $r$ times, yielding $N_r^{\mathrm{odd}}(A) \le \frac{s_{\max}(A)}{r}\binom{n - s_0(A)}{r - 1}$. Alternatively, applying the distance-3 layer bound [[S0740]] (and [[S1640]](a)) to the reduced flat $\bar{A} \subseteq \mathbb{F}_2^{q_{\mathrm{nz}}(A)}$ of dimension $d_{\mathrm{code}}(A)$ gives $N_r(\bar{A}) \le D_{r-1}(d_{\mathrm{code}}(A)) + \frac{1}{r}\binom{d_{\mathrm{code}}(A)}{r-1}$, and multiplying by $s_{\max}(A)^r$ completes the proof. $\blacksquare$

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Minor. Injection and all bounds hold. S0740 is not a distance-3 bound; the general-$r$ clause follows from the last clause of S1640(b), with $2^{d_{\mathrm{code}}}$ when $d_{\mathrm{code}}<r$. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: S0740 is not a distance-3 bound, the last clause of S1640(b) is; S0065 Lemma 2.1 is the reference for $E_{2p}\le D_{2p}$ (attacks/round36-referee/referee-N04.md).
- 2026-10-30 $E_{2p}\le D_{2p}$ is Lemma 2.1, S4171(1), as N04 says; attacks/round36-referee/Y1-report.md.
