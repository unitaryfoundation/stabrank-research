---
id: S4371
aliases: [S4371]
kind: theorem
title: Single-flat fibre factorization, true real Smith ceilings through M=8, and the proved cases of the log law
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S0425, S2100, S2162, S2462, S4070, S4241, S4243]
assumes: []
concludes: []
related: [S3463, S2107, S2260, S4104, S3792]
proofs: [attacks/round38-prove/P06-note.md#s3463]
referees: [attacks/round38-prove/referee-Q11.md]
superseded_by:
tags: [round38, single-flat, smith-normal-form, log-valuation-law, successor]
lean:
statement_sha: 07e43bf28575db3d
---

## Statement

Let $V$ be spanned by $M$ independent Clifford phases on one flat $A\cong\mathbb F_2^d$, normalised so that $\tau_1=1$ and $\tau_l=i^{\ell_l}(-1)^{q_l}$ with $\ell_l$ linear and $q_l$ quadratic, $q_l(0)=0$. Let $\Lambda=(\ell_2,\dots,\ell_M)$ and $F_a=\Lambda^{-1}(a)$.

1. On $F_a$, $N_{F_a}=N^{\mathbb R}_{F_a}D_a$ with $N^{\mathbb R}_{F_a}=((-1)^{q_l(x)})$ and $D_a=\mathrm{diag}(1,i^{a_2},\dots,i^{a_M})\in\mathrm{GL}_M(R)$. So $N_{F_a}$ and $N^{\mathbb R}_{F_a}$ have the same Smith form over $R$, and if $c_li^{a_l}=\alpha_l+i\beta_l$ with $\alpha_l,\beta_l\in\mathbb Q$, then $\sum_lc_l\tau_l\in R^{F_a}$ if and only if $N^{\mathbb R}_{F_a}\alpha,N^{\mathbb R}_{F_a}\beta\in\mathbb Z_{(2)}^{F_a}$.
2. $s_{\mathbb R}(m)=\max_{\mathrm{rk}\,N=m}v_\varpi(d_m(N))$ equals $0,2,2,4,4,6,8,10$ for $m=1,\dots,8$.
3. If all phase ratios are real and $M\le8$, then $a_{\max}(V)\le2\lceil\log_2M\rceil$, and $a_{\max}(V)\le4$ at $M=6$.
4. If $M\le5$, then $\varpi^{2\lceil\log_2M\rceil}L_V\subseteq L_S(V)$, and $a_{\max}(V)\le4$.

## Description

Successor of S3463. What was wrong with the root. Its clause 2 seals the tuple $(0,2,4,4,6,6,8,10)$: a nonsingular $3\times3$ $\pm1$ matrix has Smith form $(1,2,2)$, so $s_{\mathbb R}(3)=2$, and $s_{\mathbb R}(5)=4$ by S2100. Its clause 3 at $M=6,7,8$ is S2107 at those $M$: no proof exists, and the proof pointer was withdrawn in round 32. Its closure ceiling 8 at $\mu_0=8$ is unproved; S2260(b) with the true ceilings gives $2,2,4,4,6,8,10$ for $\mu_0=2,\dots,8$, and S4104 takes any proved ceiling, so the ceilings are not restated.

Proved at $M=6$ for $\mu_4$ phases: S3792, S3793, S4373, S4376. The rest of $M=6$ and all of $M=7,8$ stay in S2465, S2107.

Proof: clause 1 is $\ell_l\equiv a_l$ on $F_a$ with S2462(1), S4070. Clause 2 is S2100(ii), S2162(1), S4243(1). Clause 3 is S0425, S2162(3), S4243(2). Clause 4 is S0425, S4241.

## Evidence

- `attacks/round38-prove/P06-note.md`, section S3463.

## History

- 2026-10-31 created in round 38 by agent P06, successor of S3463.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q11.md`): Correct. (1) is $\ell_l\equiv a_l$ on $F_a$. (2) is S2100(ii), S2162(1), S4243(1). (3), (4) are S0425, S2162(3), S4243(2), S4241, rechecked at each $M\le8$ including $M=1,2,3$. |
- 2026-10-31 Created in round 38 as the successor of S3463: true real Smith ceilings and the proved cases of the law; attacks/round38-prove/P06-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
