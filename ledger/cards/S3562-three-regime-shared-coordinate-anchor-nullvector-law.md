---
id: S3562
aliases: [S3562]
kind: lemma
title: "Intersection-level three-regime shared non-free coordinate pinning and in-layer anchor-difference nullvector law"
status: refuted
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2101, S2560, S2561, S2620, S2621, S2720, S2721, S2722, S3761, S3763, S3992]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3563, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md]
tags: [dicke, three-regime, shifted-cone, coordinate-pinning, anchor-difference, nullvector, round32, krypton]
superseded_by: S4282
statement_sha: 5e3271317ab6e5d8
---

## Statement

1. **(Intersection-Level Free-Coordinate Meet and Shared Single Non-Free Coordinate Pinning at $m_{\mathrm{nf}}(y; A_T) = 1$, extending [[S3182]]):**
   For any intersection flat $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ ($m = |T| \ge 2$), the free-coordinate set $C_0(A_T) = \{i \in [n] : e_i \in \operatorname{dir}(A_T)\}$ satisfies
   $$C_0(A_T) = \bigcap_{l \in T} C_0(A_l), \qquad \operatorname{supp}(y) \setminus C_0(A_T) = \bigcup_{l \in T} \bigl(\operatorname{supp}(y) \setminus C_0(A_l)\bigr) \qquad \forall y \in A_T \cap \Lambda_k.$$
   Consequently, partitioning $y \in A_T \cap \Lambda_k$ by its non-free weight $m_{\mathrm{nf}}(y; A_T) := |\operatorname{supp}(y) \setminus C_0(A_T)| \in \{0, 1, \ge 2\}$ yields:
   - **$m_{\mathrm{nf}}(y; A_T) = 0$:** $\operatorname{supp}(y) \subseteq C_0(A_l)$ ($m_{\mathrm{nf}}(y; A_l) = 0$) for all $l \in T$;
   - **$m_{\mathrm{nf}}(y; A_T) = 1$:** There exists a unique coordinate $i_* \in \operatorname{supp}(y)$ such that $\operatorname{supp}(y) \setminus C_0(A_T) = \{i_*\}$, $\operatorname{supp}(y) \setminus \{i_*\} \subseteq C_0(A_l)$ for all $l \in T$, and every $l \in T$ satisfies $\operatorname{supp}(y) \setminus C_0(A_l) \subseteq \{i_*\}$ (with $\operatorname{supp}(y) \setminus C_0(A_l) = \{i_*\}$ for at least one $l \in T$ and for every $l \in T$ with $m_{\mathrm{nf}}(y; A_l) > 0$);
   - **$m_{\mathrm{nf}}(y; A_T) \ge 2$:** $(A_T \cap \Lambda_k) \setminus (\Lambda_k^{(0)}(A_T) \cup \Lambda_k^{(1)}(A_T)) = \Lambda_k^{(\ge 2)}(A_T)$ with $|\Lambda_k^{(\ge 2)}(A_T)| \le R_k(A_T)$.

2. **(Exact In-Layer Anchor-Difference Nullvector Collapse into $\varpi^{-1} R$ on $\Omega_{T,a}^\circ$, chaining [[S2981]] and [[S2621]]):**
   Let $T = \{l_1, \dots, l_m\} \subseteq H$ ($m \ge 2$) have a non-empty in-layer parity fibre $\Omega_{T,a}^\circ = (C_{T,a}^H \setminus U_{\le T_*}) \cap \Lambda_k$ with parity sub-hull $F_*(T,a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a}$ and anchor $x_0 \in \Omega_{T,a}^\circ$. Let $\hat{q}_{1j}(x) := (q_j(x) \oplus q_1(x)) \oplus (q_j(x_0) \oplus q_1(x_0)) \in \{0, 1\}$ and $\zeta_{1j}^* := \overline{\tau_{l_1}(x_0)}\tau_{l_j}(x_0) \in \mu_4$ ($2 \le j \le m$). Then at every in-layer core point $x \in \Omega_{T,a}^\circ$,
   $$\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j} \zeta_{1j}^* = \frac{1}{2}\Bigl(\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}\Bigr) \in \Bigl\{0,\ \pm 1,\ \pm i,\ \frac{\pm 1 \pm i}{2}\Bigr\} \subseteq \varpi^{-1} R,$$
   and whenever $\lambda_{l_1}(x) \equiv \lambda_{l_1}(x_0) \pmod 2$, $\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^* \in \{0, \pm 1, \pm i\} \subseteq R$.

## Description

Establishes two structural laws for multi-cell Dicke layer intersections: (1) on any $m$-cell intersection $A_T$, every weight-$1$ shifted-cone point $y \in \Lambda_k^{(1)}(A_T)$ ($m_{\mathrm{nf}}(y; A_T) = 1$) pins a single non-free coordinate $i_* \in \operatorname{supp}(y)$ shared across all non-free members $l \in T$, while the remaining $k-1$ coordinates of $\operatorname{supp}(y)$ are simultaneously free in every $A_l$ ($l \in T$); and (2) combining the Universal In-Layer Anchor Difference Formula [[S2981]](1) with the in-layer agreement $g_T^H(x) = 1$ on $\Omega_{T,a}^\circ$ ([[S2621]](1)) collapses the binary combination $\sum_{j=2}^m \hat{q}_{1j}(x) c_{l_j} \zeta_{1j}^*$ at every $x \in \Omega_{T,a}^\circ$ from $\varpi^{-e_2} R$ into $\frac{1}{2}(\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}) \in \varpi^{-1} R$.

## Evidence

Proved in `attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md`, Section 2.1 (Lemma 2.1), and verified numerically in [[S3563]].

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N87.md`, under this card.

## History

- 2026-10-26 created in round 32 by agent 16.
- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 16, Agent 16); every step checked. Remark: every step checked; $R_k(A_T)$ undefined; $\mu_4$ only; compound
- 2026-10-30 attacks/round35-repair/recard-35-report.md: $\hat q_{1j}$ is the polynomial of S3761, with exponent $\lambda_{l_1}+a_j+2q_j$ as an integer on $F_*(T,a)$; under the S2620 normal form the printed display is false at $a_j=1$.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: clause 2 uses S2621 and S3761 only, so S3164 leaves `uses`.
- 2026-10-30 attacks/round35-repair/W2-K-report.md: S3182 here means S3182(1), now S3992.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 16 Lemma 2.1 never cites S2622; clause 2 uses S2621 and S3761 only.
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 16 of round 32 never cites S2420, and this card has no $D_k$; edge dropped.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N87.md`): Wrong. Part 2's explicit $\hat q_{1j}$ omits $a_j(\lambda_{l_1}\oplus\lambda_{l_1}(x_0))$; explicit $n=3$, $k=1$ decomposition has left side $0$, right side $-\frac{1+i}2$. Part 1 stands. |
- 2026-10-31 Round 36: part 2's explicit $\hat q_{1j}$ omits $a_j(\lambda_{l_1}\oplus\lambda_{l_1}(x_0))$ (attacks/round36-referee/referee-N87.md); part 1 stands; successor S4282, see attacks/round36-referee/Y12-report.md.
