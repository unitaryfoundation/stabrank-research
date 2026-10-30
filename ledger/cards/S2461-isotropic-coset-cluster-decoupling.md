---
id: S2461
title: "Single-flat isotropic coset cluster decoupling and two-stage Smith bound"
kind: proposition
status: refuted
priority: high
tags: [single-flat, isotropic-coset, cluster-decoupling, smith-bound]
uses: [S0420, S0424, S2164, S2262]
round: attacks/round31-argon
proofs: [attacks/round31-argon/09-single-flat-l1-code-merging.md]
date: 2026-10-22
superseded_by: S3787
statement_sha: 330867553926a951
---

## Statement

Let $\tau_1, \dots, \tau_M$ be $M$ linearly independent full-support quadratic phase states on a single flat $A \cong \mathbb{F}_2^d$ ($0 \in A$, $\tau_l(0) = 1$), with shift bilinear forms $B_l(x,y) = B_{q_l}(x,y) \oplus \ell_l(x)\ell_l(y)$. Let $U \le \mathbb{F}_2^d$ be a common isotropic subspace of $B_1, \dots, B_M$ (`S2164`, `S2262`), so that on each coset $C = x_C + U$ ($C \in \mathbb{F}_2^d / U$) every state restricts to the character multiple
$$\tau_l(x_C + z) = \tau_l(x_C) \chi_{l, C}(z), \qquad \chi_{l, C}(z) := (-1)^{B_l(x_C, z)} \tau_l(z) \quad (z \in U).$$
1. **(Fixed-Coset Character Partition):** On any single coset $C_0 = x_{C_0} + U$, partition $\{1, \dots, M\} = \bigsqcup_{\alpha = 1}^s I_\alpha$ according to the character $\chi_{l, C_0} : U \to \{\pm 1, \pm i\}$ ($l \in I_\alpha \iff \chi_{l, C_0} = \chi_\alpha$). Since $\chi_1, \dots, \chi_s$ are distinct characters of $U$ (or distinct character rays on $U$), by `S0424` their $s$-column evaluation matrix on $U$ has Smith exponent at most $e_U := 2\lceil\log_2 s\rceil$. Consequently, for any $t = \sum_{l=1}^M c_l \tau_l \in L_V$, the cluster sums
   $$\Sigma_\alpha(x_{C_0}) := \sum_{l \in I_\alpha} c_l \tau_l(x_{C_0}) \qquad (\alpha = 1, \dots, s)$$
   satisfy $\varpi^{e_U} \Sigma_\alpha(x_{C_0}) \in R$.
2. **(Constant-Cluster Decoupling):** If for each $\alpha \in \{1, \dots, s\}$ and all $l, l' \in I_\alpha$ the difference form $B_l - B_{l'}$ vanishes on $\mathbb{F}_2^d \times U$ (i.e. $U \le \bigcap_{\alpha} \bigcap_{l,l' \in I_\alpha} \mathrm{rad}(B_l - B_{l'})$), then the partition $\{I_\alpha\}$ is invariant across all cosets $C \in \mathbb{F}_2^d / U$, and on every coset $C$:
   $$\varpi^{e_U} \sum_{l \in I_\alpha} c_l \tau_l(x_C) \in R \qquad \forall \alpha \in \{1, \dots, s\}, \; \forall C \in \mathbb{F}_2^d / U.$$
   Hence $e_B(V) \le e_U + \max_{1 \le \alpha \le s} e_B(V_\alpha)$ and $a_{\max}(V) \le e_U + \max_{1 \le \alpha \le s} a_{\max}(V_\alpha)$, where $V_\alpha = \mathrm{span}(\tau_l : l \in I_\alpha)$.

## Proof

1. On $C_0 = x_{C_0} + U$, $t(x_{C_0} + z) = \sum_{\alpha=1}^s \left(\sum_{l \in I_\alpha} c_l \tau_l(x_{C_0})\right) \chi_\alpha(z) = \sum_{\alpha=1}^s \Sigma_\alpha(x_{C_0}) \chi_\alpha(z) \in R$ for all $z \in U$. Since $\chi_1, \dots, \chi_s$ are $s$ distinct characters on $U$, `S0424` gives $\varpi^{2\lceil\log_2 s\rceil} \Sigma_\alpha(x_{C_0}) \in R$ for every $\alpha = 1, \dots, s$.
2. If $(B_l - B_{l'})(x_C, z) = 0$ for all $x_C \in \mathbb{F}_2^d$, $z \in U$, and $l, l' \in I_\alpha$, then $\chi_{l, C}(z) = (-1)^{B_l(x_C, z)}\tau_l(z)$ depends only on $\alpha$ for every coset $C$, and the $s$ characters $\{\chi_{\alpha, C}\}_{\alpha=1}^s$ remain distinct on every coset $C$. Applying (1) on each coset $C$ gives $\varpi^{e_U} \sum_{l \in I_\alpha} c_l \tau_l(x_C) \in R$ for all $C$, which means $\varpi^{e_U} t_\alpha(x) \in R$ for all $x \in A$, where $t_\alpha := \sum_{l \in I_\alpha} c_l \tau_l \in V_\alpha$. The bounds on $e_B(V)$ and $a_{\max}(V)$ follow immediately. $\blacksquare$

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R02.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R02.md`): Wrong. Explicit $d=3$, $M=4$: clusters $\{1,2\},\{3,4\}$ merge on another coset, so "characters remain distinct" fails; the display of clause 2 fails and $e_B(V)=4>3$. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: clause 2 needs the characters distinct on every coset, added as (H) in S3787; the $a_{\max}$ form without (H) is open; Evidence in attacks/round35-repair/referee-R02.md.
