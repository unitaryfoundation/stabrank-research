---
id: S2562
kind: theorem
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N04.md]
priority: high
tags: [dicke, affine-flats, column-multiplicity, free-subcube, swap-class, origin-avoiding, distance-3-code]
uses: [S1640, S2560]
related: [S1641, S2565, S2567, S2569]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Decoupled free-subcube and swap-class layer bound, origin-avoiding collapse, and linear distance-3 collapse"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
statement_sha: fdc118c9ee8eb4cf
---

## Statement

Let $1 \le k \le n$ and let $A \subseteq \mathbb{F}_2^n$ be a $d$-dimensional affine flat with free coordinate count $s_0(A) = |C_0(A)|$, maximum non-zero column multiplicity $s_{\max}(A) = \max_{v \ne 0} |C_v(A)|$, and reduced dimension $d_{\mathrm{rest}}(A) := d - s_0(A) = d_{\mathrm{pair}}(A) + d_{\mathrm{code}}(A)$.

1. **(Decoupled Free-Subcube / Swap-Class Split):** Let $j_{\max}(A) := k - 2$ if $0 \in A$ and $j_{\max}(A) := k - 1$ if $0 \notin A$. Then
   $$\begin{aligned}
   |A \cap \Lambda_k| &\le \binom{s_0(A)}{k} \mathbf{1}_{0 \in A} + \sum_{j=0}^{j_{\max}(A)} \binom{s_0(A)}{j} \left(1 + \left(\frac{k - 1 - j}{2} + \frac{1}{k - j}\right) s_{\max}(A)\right) D_{k-1-j}\!\big(d - s_0(A)\big) \\
   &\le \binom{s_0(A)}{k} \mathbf{1}_{0 \in A} + \left(1 + \left(\frac{k - 1}{2} + \frac{1}{k}\right) s_{\max}(A)\right) D_{k-1}(d).
   \end{aligned}$$

2. **(Origin-Avoiding Free-Subcube Collapse):** If $0 \notin A$, the leading $\binom{s_0(A)}{k}$ term vanishes identically regardless of how large $s_0(A)$ is:
   $$0 \notin A \implies |A \cap \Lambda_k| \le \left(1 + \left(\frac{k - 1}{2} + \frac{1}{k}\right) s_{\max}(A)\right) D_{k-1}(d).$$

3. **(Linear Distance-3 Collapse for $0 \in A$ and $s_{\max}(A) \le 1$):** If $0 \in A$ and $s_{\max}(A) \le 1$, then $d_{\mathrm{pair}}(A) = 0$, $A_{\mathrm{rest}} = \bar{A}_0$ is a linear code of minimum distance $\ge 3$ and dimension $d - s_0(A)$, both the $j = k - 1$ and $j = k - 2$ cross-terms vanish, and
   $$|A \cap \Lambda_k| \le \binom{s_0(A)}{k} + \sum_{j=0}^{k-3} \binom{s_0(A)}{j} \left(D_{k-1-j}\!\big(d - s_0(A)\big) + \frac{1}{k - j}\binom{d - s_0(A)}{k - 1 - j}\right) \le \binom{s_0(A)}{k} + \frac{4}{3} D_{k-1}(d).$$

## Proof

**Part 1:** By [[S2560]](1), $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{rest}}$, where $A_{\mathrm{rest}} \subseteq \mathbb{F}_2^{[n] \setminus C_0(A)}$ has dimension $d_{\mathrm{rest}} = d - s_0(A)$, $C_0(A_{\mathrm{rest}}) = \emptyset$ (so $s_0(A_{\mathrm{rest}}) = 0$), and $s_{\max}(A_{\mathrm{rest}}) = s_{\max}(A)$. Decomposing $x = (x_{\mathrm{free}}, z) \in A \cap \Lambda_k$ by $j = |x_{\mathrm{free}}| \in [0, k]$ gives
$$|A \cap \Lambda_k| = \sum_{j=0}^k \binom{s_0(A)}{j} |A_{\mathrm{rest}} \cap \Lambda_{k-j}|.$$
For $j = k$, $|A_{\mathrm{rest}} \cap \Lambda_0| = \mathbf{1}_{0 \in A_{\mathrm{rest}}} = \mathbf{1}_{0 \in A}$. Moreover, if $0 \in A$, then $0 \in A_{\mathrm{rest}}$, and any $z \in A_{\mathrm{rest}} \cap \Lambda_1$ would be a weight-1 vector $e_i \in A_{\mathrm{rest}} - 0 = \mathrm{dir}(A_{\mathrm{rest}})$, contradicting $C_0(A_{\mathrm{rest}}) = \emptyset$; hence $|A_{\mathrm{rest}} \cap \Lambda_1| = 0$ and the $j = k - 1$ ($m = 1$) summand vanishes when $0 \in A$. For each $0 \le j \le j_{\max}(A)$, let $m = k - j \ge 1$. Applying [[S1640]](b) to $A_{\mathrm{rest}}$ on layer $\Lambda_m$ with $s_0(A_{\mathrm{rest}}) = 0$ and $s_{\max}(A_{\mathrm{rest}}) = s_{\max}(A)$ yields
$$|A_{\mathrm{rest}} \cap \Lambda_m| \le D_{m-1}(d_{\mathrm{rest}}) + \left(\frac{m - 1}{2} + \frac{1}{m}\right) s_{\max}(A)\, D_{m-1}(d_{\mathrm{rest}}).$$
Since $\frac{m-1}{2} + \frac{1}{m} \le \frac{k-1}{2} + \frac{1}{k}$ for all $1 \le m \le k$ and $\sum_{j=0}^{k-1} \binom{s_0(A)}{j} D_{k-1-j}(d - s_0(A)) = D_{k-1}(d)$ by Vandermonde convolution on the binomial tail sums $D_r$, the global bound follows.

**Part 2:** Immediate from Part 1 since $\mathbf{1}_{0 \in A} = 0$ when $0 \notin A$.

**Part 3:** If $0 \in A$ and $s_{\max}(A) \le 1$, then $A_{\mathrm{rest}} = \bar{A}_0$ is a linear subspace of dimension $d_{\mathrm{rest}} = d - s_0(A)$ with minimum nonzero weight $\ge 3$ by [[S2560]](1). Thus $|A_{\mathrm{rest}} \cap \Lambda_1| = |A_{\mathrm{rest}} \cap \Lambda_2| = 0$ (killing $j = k - 1$ and $j = k - 2$), and for $m = k - j \ge 3$, [[S0740]] gives $|A_{\mathrm{rest}} \cap \Lambda_m| \le D_{m-1}(d_{\mathrm{rest}}) + \frac{1}{m}\binom{d_{\mathrm{rest}}}{m-1} \le \frac{4}{3} D_{m-1}(d_{\mathrm{rest}})$. Summing over $0 \le j \le k - 3$ via Vandermonde convolution gives $\sum_{j=0}^{k-3} \binom{s_0(A)}{j} \frac{4}{3} D_{k-1-j}(d - s_0(A)) \le \frac{4}{3} D_{k-1}(d)$. $\blacksquare$

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Minor. Coefficient $\frac{m-1}2+\frac1m$ comes from the middle term of S1640(b); the route covers $d_{\mathrm{rest}}<m$. Part 3 needs the last clause of S1640(b), not S0740. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: never validly invoked; S1640 and S2560 carry the proof (attacks/round36-referee/referee-N04.md).
