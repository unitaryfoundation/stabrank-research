---
id: S3141
aliases: [S3141]
kind: theorem
title: "Hull RREF information-set joint incidence law and sharpened free-cone-free layer bound for all k"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0065, S1640, S2420, S2560, S2562, S2702, S2820, S2821, S3140]
related: [S0045, S0351, S0622, S2149, S3142, S3144, S3145]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
tags: [Dicke, layer-hull, rref-information-set, joint-incidence, column-multiplicity, degree-drop]
superseded_by: S3963
statement_sha: d881af864726313c
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), let $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ have dimension $d = d^{(k)}(A)$, core size $r_1 = |F_1(A^{(k)})| < k$, reduced layer weight $k' = k - r_1 \ge 1$, and maximum hull swap multiplicity $s_{\max}^{(k)}(A) = \max_w |C_w(A^{(k)})| \ge 1$. Let $P \subseteq V_{\mathrm{var}}(A^{(k)})$ ($|P| = d$) be any RREF information set for $\widetilde{A} = A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})}$ so that $\mathrm{proj}_P : \widetilde{A} \to \mathbb{F}_2^P$ is an affine bijection, and for $w \in \{0, 1, \dots, k'\}$ let $m_w := |\{z \in \widetilde{A} \cap \Lambda_{k'} : |\mathrm{supp}(z) \cap P| = w\}|$.

1. **(Slice Bounds and Exact Top-Two-Slice Joint Incidence Law):** For every $0 \le w \le k' - 1$, $m_w \le \binom{d}{w}$, with $m_0 \le 1 - \mathbf{1}_{0 \in \widetilde{A}}$ (and $0 \notin \widetilde{A}$ whenever $k' = k - r_1$ is odd). Moreover, the top two slices $w = k' - 1$ and $w = k'$ satisfy the exact identity and bound
   $$m_{k' - 1} + (k - r_1)\, m_{k'} = \sum_{S \in \binom{P}{k - r_1 - 1}} \big|\mathrm{Ext}_{\widetilde{A}}(S)\big| \le s_{\max}^{(k)}(A) \binom{d^{(k)}(A)}{k - r_1 - 1}.$$

2. **(Sharpened Free-Cone-Free Hull Layer Bound for All $k \ge 2$):** Consequently,
   $$m_{k' - 1} + m_{k'} \le \left(1 + \frac{s_{\max}^{(k)}(A) - 1}{k - r_1}\right)\binom{d^{(k)}(A)}{k - r_1 - 1},$$
   and summing over $w = 0, 1, \dots, k'$ yields for every affine flat $A \subseteq \mathbb{F}_2^n$:
   $$|A \cap \Lambda_k| \le D_{k - r_1 - 1}\!\big(d^{(k)}(A)\big) - \mathbf{1}_{0 \in \widetilde{A}} + \frac{s_{\max}^{(k)}(A) - 1}{k - r_1}\binom{d^{(k)}(A)}{k - r_1 - 1} \le D_{k-1}\!\big(d^{(k)}(A)\big) + \frac{s_{\max}^{(k)}(A) - 1}{k}\binom{d^{(k)}(A)}{k - 1}.$$
   In particular, whenever $s_{\max}^{(k)}(A) = 1$ ($d_{\mathrm{pair}}^{(k)}(A) = 0$), $|A \cap \Lambda_k| \le D_{k - r_1 - 1}(d^{(k)}(A)) - \mathbf{1}_{0 \in \widetilde{A}} \le D_{k-1}(d^{(k)}(A))$.

3. **(Explicit Specializations at $k \in \{3, 5, 7\}$):**
   - At $k = 3$: $|A \cap \Lambda_3| \le D_2(d^{(3)}(A)) + \frac{s_{\max}^{(3)}(A) - 1}{3}\binom{d^{(3)}(A)}{2} = 1 + d^{(3)}(A) + \frac{s_{\max}^{(3)}(A) + 2}{3}\binom{d^{(3)}(A)}{2}$;
   - At $k = 5$: $|A \cap \Lambda_5| \le D_4(d^{(5)}(A)) + \frac{s_{\max}^{(5)}(A) - 1}{5}\binom{d^{(5)}(A)}{4}$;
   - At $k = 7$: $|A \cap \Lambda_7| \le D_6(d^{(7)}(A)) + \frac{s_{\max}^{(7)}(A) - 1}{7}\binom{d^{(7)}(A)}{6}$.

## Description

Combines the RREF information-set projection method of `S2702` with the hull $(k-1)$-subset swap-class uniqueness law (`S3140`). Double-counting incidences $(S, z)$ with $S \in \binom{P}{k'-1}$ couples the $w = k' - 1$ and $w = k'$ slices via $m_{k'-1} + k' m_{k'} \le s_{\max}^{(k)}(A)\binom{d}{k'-1}$, removing $s_{\max}^{(k)}(A)$ from all slices $w \le k' - 1$, eliminating the $\binom{s_0(A)}{k}$ term of `S2702`, and strictly improving `S2821(3)` for all $k \ge 2$.

## Evidence

Proved in `attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md` (§2, Theorem 2.1) and verified across 1,241 hull flats (strictly beating `S2821(3)` on 1,241/1,241 instances) in `scripts/r31_43_distance4_hull_quotient_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R17.md`, under this card.

## History

- 2026-10-22 created in Round 31 Wave 3 by Agent 43.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R17.md`): Wrong. Last link of the (2) chain false: $k=4$, $r_1=1$, $d=2$, $s_{\max}=2$ gives $13/3>4$; $k=5$ too. Route proves only the outer bound. (1), (3) and both outer bounds hold. |
- 2026-10-30 attacks/round35-repair/W2-I-report.md: the link $b \le c$ is false at $k = 4, 5$; $a \le b$ and $a \le c$ are separate cards; successors S3961, S3962, S3963.
