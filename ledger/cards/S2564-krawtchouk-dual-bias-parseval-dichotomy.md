---
id: S2564
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [krawtchouk, fourier-analysis, dual-bias, column-classes, parseval, Dicke, affine-flats]
uses: [S2560, S2563]
related: [S1644, S2561, S2562, S2569, S4110]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Krawtchouk dual-bias layer bound, Parseval column-class second moment, and codimension-bias dichotomy"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4110
statement_sha: b76f2a15cdb7583e
---

## Statement

Let $A = \{x \in \mathbb{F}_2^n : M x = b\} = x_0 + A_0$ be a $d$-dimensional affine flat with dual parity-check code $A_0^\perp = \mathrm{rowspan}(M)$ of size $|A_0^\perp| = 2^{n-d}$ and column class sizes $s_0(A) = |C_0(A)|$, $s_v(A) = |C_v(A)|$ ($v \in \mathbb{F}_2^{n-d} \setminus \{0\}$).

1. **(Exact Parseval Second-Moment Identity Between Dual Biases and Column Classes):**
   $$\frac{1}{2^{n-d}} \sum_{h \in A_0^\perp} (n - 2|h|)^2 = s_0(A)^2 + \sum_{v \in \mathbb{F}_2^{n-d} \setminus \{0\}} s_v(A)^2,$$
   and subtracting the $h = 0$ term gives the non-trivial dual-bias variance
   $$\sum_{h \in A_0^\perp \setminus \{0\}} (n - 2|h|)^2 = 2^{n-d}\!\left(s_0(A)^2 + \sum_{v \ne 0} s_v(A)^2\right) - n^2.$$

2. **(Dual-Bias Layer Bound):** For any bias threshold $\Delta \in \{0, 1, \dots, n\}$, let $N_{>\Delta}(A_0^\perp) := |\{h \in A_0^\perp \setminus \{0\} : |n - 2|h|| > \Delta\}|$. Then
   $$N_{>\Delta}(A_0^\perp) \le \frac{2^{n-d}\!\left(s_0(A)^2 + \sum_{v \ne 0} s_v(A)^2\right) - n^2}{(\Delta + 1)^2},$$
   and
   $$|A \cap \Lambda_k| \le \frac{1}{2^{n-d}}\binom{n}{k} + \left(1 - \frac{N_{>\Delta}(A_0^\perp) + 1}{2^{n-d}}\right) \max_{0 \le b \le \Delta} B_k(b; n) + \frac{N_{>\Delta}(A_0^\perp)}{2^{n-d}} \max_{\Delta < b \le n} B_k(b; n).$$

3. **(Codimension / Biased-Dual Dichotomy Resolving [[S1644]]):** Let $1 \le k \le n/2$ and let $\Delta \ge 0$ and $\eta \in (0, 1]$ be such that $\max_{0 \le b \le \Delta} B_k(b; n) \le \frac{\eta}{2}\binom{n}{k}$. Then every $d$-dimensional affine flat $A \subseteq \mathbb{F}_2^n$ with $|A \cap \Lambda_k| \ge \eta \binom{n}{k}$ satisfies at least one of:
   - **(Small codimension):** $\mathrm{codim}(A) = n - d < \log_2(2/\eta)$; or
   - **(Biased dual codewords):** $N_{>\Delta}(A_0^\perp) \ge \frac{\eta}{2}\, 2^{n-d} - 1 > 0$, and in particular
     $$\max_{v \in \mathbb{F}_2^{n-d}} s_v(A) = \max\!\big(s_0(A), s_{\max}(A)\big) \ge \frac{n}{2^{n-d}} + \frac{(\Delta + 1)^2}{n}\left(\frac{\eta}{2} - \frac{1}{2^{n-d}}\right).$$

## Proof

**Part 1:** Each dual codeword $h \in A_0^\perp$ corresponds uniquely to $u \in \mathbb{F}_2^{n-d}$ via $h = u^T M$, so $h_i = \langle u, m_i \rangle$ for $i \in [n]$. Hence
$$n - 2|h| = \sum_{i=1}^n (-1)^{\langle u, m_i \rangle} = s_0(A) + \sum_{v \ne 0} s_v(A) (-1)^{\langle u, v \rangle}.$$
Squaring and averaging over $u \in \mathbb{F}_2^{n-d}$ using character orthogonality $\mathbb{E}_{u}[(-1)^{\langle u, v \oplus w \rangle}] = \mathbf{1}_{v = w}$ gives
$$\frac{1}{2^{n-d}} \sum_{h \in A_0^\perp} (n - 2|h|)^2 = s_0(A)^2 + \sum_{v \ne 0} s_v(A)^2.$$
Since the $h = 0$ ($u = 0$) term contributes $n^2$, subtracting $n^2$ yields the non-trivial variance formula.

**Part 2:** Markov's inequality on $\{h \in A_0^\perp \setminus \{0\} : |n - 2|h|| \ge \Delta + 1\}$ immediately gives the upper bound on $N_{>\Delta}(A_0^\perp)$. By the exact Krawtchouk Fourier expansion [[S1643]],
$$|A \cap \Lambda_k| = \frac{1}{2^{n-d}}\binom{n}{k} + \frac{1}{2^{n-d}} \sum_{h \in A_0^\perp \setminus \{0\}} (-1)^{\langle h, x_0 \rangle} K_k(|h|; n).$$
Applying the triangle inequality and $|K_k(|h|; n)| \le B_k(|n - 2|h||; n)$ from [[S2563]](2) to the $2^{n-d} - 1 - N_{>\Delta}(A_0^\perp)$ codewords with $|n - 2|h|| \le \Delta$ and the $N_{>\Delta}(A_0^\perp)$ codewords with $|n - 2|h|| > \Delta$ yields the layer bound.

**Part 3:** Using $\max_{b > \Delta} B_k(b; n) \le \binom{n}{k}$ and $\max_{0 \le b \le \Delta} B_k(b; n) \le \frac{\eta}{2}\binom{n}{k}$ in Part 2 gives
$$\eta \binom{n}{k} \le |A \cap \Lambda_k| \le \frac{N_{>\Delta}(A_0^\perp) + 1}{2^{n-d}}\binom{n}{k} + \frac{\eta}{2}\binom{n}{k}.$$
Dividing by $\binom{n}{k}$ yields $\frac{N_{>\Delta}(A_0^\perp) + 1}{2^{n-d}} \ge \frac{\eta}{2}$, i.e., $N_{>\Delta}(A_0^\perp) \ge \frac{\eta}{2} 2^{n-d} - 1$. If $n - d \ge \log_2(2/\eta)$, then $\frac{\eta}{2} 2^{n-d} > 1$ (since $N_{>\Delta}$ is an integer, $N_{>\Delta}(A_0^\perp) \ge 1$ whenever $2^{n-d} > 2/\eta$). Combining $N_{>\Delta}(A_0^\perp) \ge \frac{\eta}{2} 2^{n-d} - 1$ with Part 1 and $\sum_{v \in \mathbb{F}_2^{n-d}} s_v(A)^2 \le n \max_v s_v(A)$ completes the proof. $\blacksquare$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N04.md`, under this card.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Wrong. Parts 1, 2 hold. Part 3's chain needs $\frac\eta22^{n-d}-1>0$, false at $2^{n-d}=2/\eta$: odd-weight plane, $n=3,k=1,\eta=1,\Delta=1$. Boundary value only; $N_{>\Delta}\ge1$ survives. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: Wrong in attacks/round36-referee/referee-N04.md; the chain in Part 3 fails at $2^{n-d}=2/\eta$, example $n=3$, $k=1$. Successor S4110 keeps Parts 1, 2 and corrects the boundary.
