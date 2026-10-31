---
id: S3964
aliases: [S3964]
kind: lemma
title: Multi-way hull meet monotonicity for active cells
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S2820, S2821]
assumes: []
concludes: []
related: [S3143, S3965, S3966]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round36-referee/referee-N76.md]
superseded_by:
tags: [round35, dicke, layer-hull, swap-classes, monotonicity]
lean:
statement_sha: 155e469fb9814945
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($k \ge 2$), fix $T_* \ge 1$, let $L, H, U_{\le T_*}$ be as in `S2621`, let $\emptyset \ne T \subseteq H$ with $\Omega_T^{(k)} := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, and put $A_T^{(k)} := \mathrm{aff}(A_T \cap \Lambda_k)$, $F_*(T) := \mathrm{aff}(\Omega_T^{(k)})$. Then
$$F_*(T) \subseteq A_T^{(k)} \subseteq \bigcap_{l \in T} A_l^{(k)} \subseteq A_T, \qquad V_{\mathrm{var}}(F_*(T)) \subseteq V_{\mathrm{var}}(A_T^{(k)}) \subseteq \bigcap_{l \in T} V_{\mathrm{var}}(A_l^{(k)}),$$
$$F_1(F_*(T)) \supseteq F_1(A_T^{(k)}) \supseteq \bigcup_{l \in T} F_1(A_l^{(k)}),$$
and every hull swap class of $F_*(T)$ lies in a hull swap class of $A_T^{(k)}$, which lies in $\bigcap_{l \in T} C_{w_l}(A_l^{(k)})$ for some classes $C_{w_l}(A_l^{(k)})$. In particular
$$s_{\max}(F_*(T)) \le s_{\max}^{(k)}(A_T) \le \min_{l \in T} s_{\max}^{(k)}(A_l) \le \min_{l \in T} \max\big(s_0(A_l),\, s_{\max}(A_l)\big).$$

## Description

Clause (1) of S3143, correct as sealed. S3143 is refuted by the cutoff in its clause (3); the true clauses are here and in S3965, and the corrected cap is S3966. Here $F_*(T)$ is the in-layer hull. Taking affine hulls of $\Omega_T^{(k)} \subseteq A_T \cap \Lambda_k \subseteq A_l \cap \Lambda_k$ gives the chain, and the swap relation refines as the hull shrinks.

## Evidence

Route 43, section 4, Theorem 4.1(1). Referee: `attacks/round35-repair/referee-R17.md`, S3143.

## History

- 2026-10-30 created in round 35 by agent W2-I from clause (1) of S3143.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N76.md`): Correct. All chains follow from $\Omega_T^{(k)} \subseteq A_T \cap \Lambda_k \subseteq A_l \cap \Lambda_k$ and monotonicity of $\mathrm{dir}$, $V_{\mathrm{var}}$, $F_1$; singleton classes need the $V_{\mathrm{var}}$ inclusion; la
