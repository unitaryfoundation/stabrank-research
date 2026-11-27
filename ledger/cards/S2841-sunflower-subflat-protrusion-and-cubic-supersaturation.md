---
id: S2841
aliases: [S2841]
kind: theorem
title: "Sunflower Subflat Outside-Layer Protrusion Law and Cubic Supersaturation Multiplicity Bound"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 28
uses: [S4101]
assumes: []
concludes: []
related: [S0351, S0622, S2149]
proofs: [attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-21, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, literature: Erdos-Rado 1960 sunflower bound]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N12.md]
tags: [Dicke, sunflower, outside-layer-protrusion, supersaturation, third-layer, fifth-layer, round31]
statement_sha: b929d74fd9b24b60
---

## Statement

Let $k \ge 1$ and let $A \subseteq \mathbb{F}_2^n$ be an affine flat.
1. **(Exact $p$-Sunflower Subflat Protrusion Law for All $p \ge 3$):** Let $\{x_1, \dots, x_p\} \subseteq A \cap \Lambda_k$ ($p \ge 3$) be a $p$-sunflower of core size $r = |S| \in \{0, 1, \dots, k-1\}$ ($\operatorname{supp}(x_i) \cap \operatorname{supp}(x_j) = S$ for all $1 \le i < j \le p$). Then $x_1, \dots, x_p$ are affinely independent over $\mathbb{F}_2$, spanning a $(p-1)$-dimensional affine subflat $F_p := \operatorname{aff}_{\mathbb{F}_2}(x_1, \dots, x_p) \subseteq A^{(k)} \subseteq A$ ($|F_p| = 2^{p-1}$). Every point $w_c = \sum_{i=1}^p c_i x_i \in F_p$ ($c \in \{0, 1\}^p$ with odd weight $|c| = 2j + 1$) has exact Hamming weight
   $$|w_c| = r + (2j + 1)(k - r) = (2j + 1)k - 2jr = k + 2j(k - r).$$
   Consequently, $F_p \cap \Lambda_k = \{x_1, \dots, x_p\}$ has size **strictly $p$**, while all remaining $2^{p-1} - p$ points of $F_p$ lie strictly in $\Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \cup \Lambda_{k + 2\lfloor(p-1)/2\rfloor(k-r)} \subseteq A^{(k)} \setminus \Lambda_k$ (for $p = 3$, $y = x_1+x_2+x_3 \in \Lambda_{3k-2r}$; for $p = 4$, $4$ points in $\Lambda_{3k-2r}$; for $p = 5$, $10$ points in $\Lambda_{3k-2r}$ and $z = x_1+\dots+x_5 \in \Lambda_{5k-4r}$).
2. **(Exact Reconstruction Multiplicity $M_{\mathrm{sf}}(k, r)$):** Each fixed outside-layer point $y \in \Lambda_{3k - 2r}$ ($0 \le r \le k - 1$) is the sum $x_1 + x_2 + x_3$ of at most
   $$M_{\mathrm{sf}}(k, r) := \binom{3k - 2r}{r} \frac{\big(3(k - r)\big)!}{6\,\big((k - r)!\big)^3} = O_k(1)$$
   unordered 3-sunflowers in $\Lambda_k$. Explicitly, at $k = 3$, $M_{\mathrm{sf}}(3, r) = (280, 105, 10)$ for $r = (0, 1, 2)$ ($M_{\mathrm{sf}}(3) := \max_r M_{\mathrm{sf}}(3, r) = 280$); at $k = 5$, $M_{\mathrm{sf}}(5, r) = (126126, 75075, 15400, 1260, 35)$ for $r = (0, 1, 2, 3, 4)$ ($M_{\mathrm{sf}}(5) = 126126$).
3. **(Cubic Supersaturation Lower Bound):** Let $f(k, 3) \le 2^k k!$ be the 3-sunflower threshold ($f(1,3) = 2$, $f(2,3) = 6$, $f(3,3) \le 26$, $f(5,3) \le 2080$). For any subset $E \subseteq A \cap \Lambda_k$ of size $|E| \ge f(k, 3) + 1$, the set of distinct outside-layer 3-sunflower sums $Y_{\mathrm{sf}}(E) \subseteq \operatorname{aff}_{\mathbb{F}_2}(E) \cap \bigcup_{r=0}^{k-1} \Lambda_{3k - 2r} \subseteq A^{(k)} \setminus \Lambda_k$ satisfies
   $$\big|Y_{\mathrm{sf}}(E)\big| \ge \sum_{r=0}^{k-1} \frac{\mathcal{S}_3^{(r)}(E)}{M_{\mathrm{sf}}(k, r)} \ge \max\!\left(\frac{|E| - f(k, 3)}{M_{\mathrm{sf}}(k)},\; \frac{\binom{|E|}{3}}{M_{\mathrm{sf}}(k)\binom{f(k, 3) + 1}{3}}\right) = \Omega_k\big(|E|^3\big).$$

## Description

Proves that every $p$-sunflower $\{x_1, \dots, x_p\} \subseteq A \cap \Lambda_k$ of core size $r \le k - 1$ spans a $(p-1)$-dimensional affine subflat $F_p \subseteq A^{(k)}$ on which 100% of the $2^{p-1} - p$ non-generator points have Hamming weight $k + 2j(k - r) \ge k + 2$ and thus protrude outside $\Lambda_k$. Because the shells $\Lambda_{3k - 2r}$ ($0 \le r \le k - 1$) are pairwise disjoint and each $y \in \Lambda_{3k - 2r}$ can be reconstructed from at most $M_{\mathrm{sf}}(k, r) = O_k(1)$ unordered 3-sunflowers, Erdős–Rado supersaturation guarantees at least $\Omega_k(|E|^3)$ distinct outside-layer points in $\operatorname{aff}_{\mathbb{F}_2}(E) \cap (\Lambda_{k+2} \cup \dots \cup \Lambda_{3k})$.

## Evidence

Proved in `attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md` Section 2 (Theorem 2.1).

## History

- 2026-10-22: Created in Round 31 Wave 2 (branch `argon`) by Agent 28.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N12.md`): Minor. Route never proves $f(3,3)\le26$ (it reaches 36, then cites) nor $\mathcal S_3\ge|E|-f$. Short repairs in Notes; all numbers recomputed. |
- 2026-10-30 S2541 supplied $A^{(k)}$ only (N12), now S4101. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 Referee N12: these are never invoked; repairs of $f(3,3)\le26$ and $\mathcal S_3\ge|E|-f$ are in attacks/round36-referee/referee-N12.md; attacks/round36-referee/Z8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
