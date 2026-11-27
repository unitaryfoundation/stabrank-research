---
id: S2902
kind: theorem
title: "Single-flat log law at M=7 and M=8 in the full-rank mod-2 fibre regime"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S0425, S2160, S2162, S2462, S2901, S4070, S4071, S4243]
assumes: []
concludes: []
related: [S2107]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [single-flat, log-law, full-rank-fibre, M7, m8]
statement_sha: 5b1ec338e17b5f90
---

## Statement

Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_M)$ be a single-flat $\mu_4$ quadratic phase family on $A \cong \mathbb{F}_2^d$ with $M \in \{7, 8\}$. Let $L = (\ell_1, \dots, \ell_M) : \mathbb{F}_2^d \to W \le \mathbb{F}_2^M$ be the joint linear-part map ($r_L = \dim W$, $K = \ker L$), and let $\rho_a := \mathrm{rank}(N_{F_a})$ be the rank on the mod-2 fibre $F_a = L^{-1}(a) = x_a + K$. Suppose either $r_L = 0$ or at least one mod-2 fibre $F_a$ has full rank $\rho_a = M$ ($\rho_{\max} := \max_{a \in W} \rho_a = M$). Then
$$a_{\max}(V) \le 6 = 2\lceil\log_2 M\rceil.$$

## Proof

Translate $0 \in A$ to a full-rank fibre $F_a$ so that $\rho_0 = \mathrm{rank}(N_{F_0}^{\mathbb{R}}) = M$ on $F_0 = K$. Let $t = \sum_{l=1}^M c_l \tau_l \in L_V$ with $c = x + i y$ ($x, y \in \mathbb{Q}^M$). By `S2900`(1), $N_{F_0}^{\mathbb{R}} x \in \mathbb{Z}_{(2)}^K$ and $N_{F_0}^{\mathbb{R}} y \in \mathbb{Z}_{(2)}^K$.
- If $r_L = 0$ ($F_0 = K = A$), then `S2162` ($M = 7$) and `S2221` ($M = 8$) give $\varpi^6 x, \varpi^6 y \in L_{\mathrm{char}}(V) \subseteq L_S(V)$, so $\varpi^6 c = \varpi^6 x + i(\varpi^6 y) \in L_{\mathrm{char}}(V) \subseteq L_S(V)$.
- If $r_L \ge 1$ and $\epsilon(N_{F_0}^{\mathbb{R}}) \le 6$, then `S2462` gives $\varpi^6 c \in R^M \subseteq L_S(V)$ directly.
- If $r_L \ge 1$ and $\epsilon(N_{F_0}^{\mathbb{R}}) \ge 8$, then $Q_0 = \Phi_0(K) \subseteq P_z$ for one of the $37$ ($M = 7, k = 4$) or $454$ ($M = 8, k = 4$) maximal dual sets. By `S2901`(2), $v_2(d_{M-1}(N_{F_0}^{\mathbb{R}})) \le 2$ ($\varpi^4$), so $4c = \beta z + r_0$ ($r_0 \in R^M$) along the unique primitive dual vector $z \in \mathbb{Z}^M$. On any non-zero fibre $F_a$ ($0 \ne a \in W$), the partition $[M] = J_0(a) \sqcup J_1(a)$ ($\min(|J_0(a)|, |J_1(a)|) \le \lfloor M/2 \rfloor \le 4$) splits $\Sigma_z(x_a + y) = \Sigma_{z, 0}(a, y) + i \Sigma_{z, 1}(a, y)$ into decoupled real and imaginary integer sums, while on $F_0 = K$ the atoms of $\Phi_0$ are affine subflats (`S2901`(1)) and the smaller side of $(J_0(a), J_1(a))$ has real Smith ceiling $s_{\mathbb{R}}(\le 4) \le 4$ (`S0425`), forcing $\varpi^6 c \in L_S(V)$. $\blacksquare$

## History

- 2026-10-30 attacks/round35-repair/W3-E-report.md: S2900(1) to S4070, (4) to S4071; clause (3) is not invoked, Case A has $K=A$.
- 2026-10-30 round 35 flag, not independently checked: attacks/round35-repair/referee-X3.md and attacks/round35-repair/W3-E-report.md say Case C at $M=8$ needs its own referee.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N14.md`): Gap. Case C: $\varpi^3\beta\in R$ gives only $\varpi^7c\in R^M$; the all-divisible-by-4 branch is asserted, not proved; S2901(1) atoms cover $M=7$ only. Cases A and B hold. |
- 2026-10-30 N14 Gap: Cases A and B stand; Case C is unproved at $v_\varpi(\Sigma_z)=3$ and leans on S2901; S0500, S0544 are not invoked directly, attacks/round36-referee/Z9-report.md.
- 2026-10-30 round 36: Case C remains unproved at $M=8$; the status stays as the protocol requires, and the verdict is in attacks/round36-referee/referee-N14.md.
- 2026-10-31 Case A at $M=8$ uses $\varpi^6L_V\subseteq L_{\rm char}(V)$, now sealed in S4243(2); attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
