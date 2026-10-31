---
id: S2742
aliases: [S2742]
kind: theorem
title: "Degree-2 polynomial cut-out and free-cone collapse versus lower-shell incidence bound for 1-, 2-, and 3-cells meeting Lambda_3 and Lambda_5"
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-23
uses: [S0047, S2142, S2421, S2560, S2562, S2568, S2740, S2741]
related: [S0023, S0351, S0622, S2149, S2743, S2744, S2746]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, degree-2-polynomial, reed-muller, free-cone-collapse, lower-shell-incidence, round31]
superseded_by: S4130
statement_sha: 3d1923f4fdb8a9da
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 3$), fix $T_* \ge k$, and let $H = \{l \in [M] : \dim A_l > T_*\}$ and $U_{\le T_*} = \bigcup_{l \notin H} A_l$. Let $T \subseteq H$ have size $|T| \in \{1, 2, 3\}$ with $0 \in A_T$ and free coordinate cone $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$ of size $s_0 = s_0(A_T)$, and let $g_T^H(y) := \sum_{l \in T} c_l \tau_l(y)$ on $A_T$. Define $Z_T := \{y \in \mathcal{Q}_0(A_T) : g_T^H(y) = 0\}$ on $\mathcal{Q}_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$. Then:
1. **(Exact Degree-$\le 2$ Polynomial Cut-Out):** There exist $r \le |T|$ polynomials $P_{T,1}, \dots, P_{T,r} : \mathcal{Q}_0(A_T) \to \mathbb{F}_2$ of $\mathbb{F}_2$-degree at most $2$ such that $Z_T = \{y \in \mathcal{Q}_0(A_T) : P_{T,1}(y) = \dots = P_{T,r}(y) = 0\}$ (and similarly on all of $A_T \cong \mathbb{F}_2^{\dim A_T}$). If $g_T^H|_{\mathcal{Q}_0(A_T)} \not\equiv 0$, then $|\{y \in \mathcal{Q}_0(A_T) : g_T^H(y) \ne 0\}| \ge \frac{1}{4} 2^{s_0(A_T)}$.
2. **(Free-Cone Layer Bound by Weight-1 and Weight-2 External Punctures):** For $w \in \{0, 1, 2\}$, let
   $$W_w^{\mathrm{ext}}(A_T) := \Big|\big(\mathcal{Q}_0(A_T) \cap \Lambda_w\big) \cap \Big(U_{\le T_*} \cup \bigcup_{l' \in H \setminus T} A_{l'}\Big)\Big|.$$
   - **At $k = 5$ (unconditionally, even if $W_0^{\mathrm{ext}}(A_T) = 1$):**
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_5^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 1}{4} + W_2^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 2}{3}.$$
   - **At $k = 3$ (whenever $0 \in C_T^H \setminus U_{\le T_*}$, i.e. $W_0^{\mathrm{ext}}(A_T) = 0$):**
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_3^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0(A_T) - 1}{2} + W_2^{\mathrm{ext}}(A_T) \big(s_0(A_T) - 2\big).$$
3. **(Complete Free-Cone Collapse when $W_1^{\mathrm{ext}}(A_T) = W_2^{\mathrm{ext}}(A_T) = 0$):** Whenever $W_1^{\mathrm{ext}}(A_T) = W_2^{\mathrm{ext}}(A_T) = 0$ (and $W_0^{\mathrm{ext}}(A_T) = 0$ if $k = 3$), $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T) = \emptyset$, so by [[S2562]]:
   $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k\big| \le \big|\Lambda_k^{\mathrm{rest}}(A_T)\big| \le \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A_T)\right) D_{k-1}(\dim A_T).$$

## Description

Sharpens the cell polynomial degree bound from $3|T| \le 9$ ([[S2142]]) to $\deg_{\mathbb{F}_2} \le 2$ for all 1-, 2-, and 3-cells on $A_T$ and $\mathcal{Q}_0(A_T)$, and proves that the free-cone contribution $|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T)|$ is bounded directly by the number of externally punctured weight-1 and weight-2 vectors in $\mathcal{Q}_0(A_T)$, collapsing to $0$ when the weight-1 and weight-2 shells of $\mathcal{Q}_0(A_T)$ are unpunctured.

## Evidence

Proved in `attacks/round31-argon/23-lower-weight-shells-pinning.md` Section 3 (Theorem 3.1) and verified in `scripts/r31_23_lower_shells_check.py`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N08.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 23.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N08.md`): Wrong. Clause 3 has no bound on $k$ beyond $k\ge3$ and fails at $k=4$: explicit 13-flat decomposition on $\mathbb F_2^5$. The route proves $k=3,5$ only, and at those values every clause holds. |
- 2026-10-30 Round 36 N08: clause 3 fails at $k=4$ by an explicit 13-flat decomposition; clauses 1, 2 stand in S4130; attacks/round36-referee/Z6-report.md.
