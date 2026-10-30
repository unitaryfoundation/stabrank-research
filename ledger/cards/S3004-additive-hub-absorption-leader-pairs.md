---
id: S3004
slug: additive-hub-absorption-leader-pairs
title: Outer-branch-free additive hub coverage over core-regular leader-pair flats and quadratic pair collapse
kind: theorem
status: refuted
priority: high
tags: [dicke, fixed-k, leader-pair, hub-absorption, additive-coverage, round31]
uses: [S0001, S0047, S0052, S0100, S2240, S2345, S2803, S2883, S2889, S3000, S3002]
related: [S0023, S0045, S0351, S0622, S2805]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3875
statement_sha: 4dd68aa5f1992db1
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$, set $e_{\mathrm{sh}} = 0$, $T_* = a_2 - 1 + \lceil 5k/2 \rceil$, and $T_*^{\mathrm{sub}} := \max(T_* + 2,\ a_2 - 1 + \lceil 9k/2 \rceil) = O(k \log n)$ as in `S2883(2)`. Let $\mathcal{H}_{\mathrm{lead}} = \{F_q\}_{q=1}^Q$ ($F_q = A_{l_{1,q}} \cap A_{l_{2,q}}$) be any family of $Q \ge 1$ high-dimension leader-pair flats ($\dim F_q > d_2^* \ge T_*^{\mathrm{sub}}$). Then:
1. **(Subflat-Low Containment of Surviving 3-Cells):** For each $F_q \in \mathcal{H}_{\mathrm{lead}}$ with $F_{\mathrm{full}}^{\mathrm{deep}}(F_q) = \{l_{1,q}, l_{2,q}\}$, every surviving ambient-low 3-cell $\Omega_{\{l_{1,q}, l_{2,q}, l_3\}, a}^\circ$ ($\dim A_{\{l_{1,q}, l_{2,q}, l_3\}, a} \le T_*$) has $l_3 \in L_{T_*^{\mathrm{sub}}}(F_q)$ and
   $$F_q \cap \bigl(\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}\bigr) \subseteq U_{\le T_*^{\mathrm{sub}}}(F_q) := \bigcup_{l \in L_{T_*^{\mathrm{sub}}}(F_q)} (A_l \cap F_q).$$
2. **(Core-Regular Hub Absorption Without Cubic Blowup):** If each $F_q \in \mathcal{H}_{\mathrm{lead}}$ is core-regular at subflat cutoff $T_*^{\mathrm{sub}}$ (`S2883(2)`, which holds whenever $F_q \cap \mathrm{Ov}_4(H_{\mathrm{deep}}) \subseteq U_{\le T_*^{\mathrm{sub}}}(F_q)$ and $F_q \cap \Lambda_k \ne \emptyset$), then $F_q \cap \Lambda_k \subseteq \mathrm{cl}_k(U_{\le T_*^{\mathrm{sub}}}(F_q))$ and
   $$h_{\bigcup_{q=1}^Q (F_q \cap \Lambda_k)}(k) \le \sum_{q=1}^Q \bigl|L_{T_*^{\mathrm{sub}}}(F_q)\bigr| \cdot D_k(T_*^{\mathrm{sub}}) \le Q \cdot M \cdot D_k(T_*^{\mathrm{sub}}).$$

## Proof Summary

By `S3002(3)`, every surviving ambient-low 3-cell on $F_q$ has $\dim(A_{l_3} \cap F_q) \le T_* + 2 \le T_*^{\mathrm{sub}}$, hence lies in $U_{\le T_*^{\mathrm{sub}}}(F_q)$. Since $F_{\mathrm{full}}^{\mathrm{deep}}(F_q) = \{l_{1,q}, l_{2,q}\}$, $F_q \cap \mathrm{Ov}_4(H_{\mathrm{deep}}) \subseteq U_{\le T_*^{\mathrm{sub}}}(F_q)$ implies $\mathrm{Ov}_2(F_{\mathrm{prop}}^{\mathrm{deep}}(F_q)) \setminus U_{\le T_*^{\mathrm{sub}}}(F_q) = \emptyset$, so `S2883(2)` and `S2889(1)` absorb $\{l_{1,q}, l_{2,q}\}$ and annihilate all 1-cells of $F_{\mathrm{prop}}^{\mathrm{deep}}(F_q)$ on $F_q$. See Theorem 6.1 of `attacks/round31-argon/36-leader-pair-absorption-k3-k5.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R12.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Wrong. Clause 1 correct. Clause 2 false under S2883(2) core-regularity: phantom hub with $U(F)=\emptyset$, $F\cap\Lambda_k\ne\emptyset$. The parenthetical sufficient condition is false too (3-term null relat
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Wrong; clause 1 is S3002(3); S3875 assumes integrality and the 4-overlap containment, and loses the cutoff $T_*^{\mathrm{sub}}$ and the closure form.
