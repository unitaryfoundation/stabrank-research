---
id: S3333
title: Reed-Muller Degree-Zero Collapse on Deep 3-Cell and 4-Cell Branches
kind: theorem
status: deprecated
referees: []
priority: high
tags: [round32, reed-muller, degree-zero-collapse, 3-cell, 4-cell, clifford-hierarchy]
uses: [S3322, S3331, S3665, S3848, S3926]
related: [S3335, S3336, S3337, S4347, S4342, S3673, S3925]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4347
statement_sha: 115eb8453bce6a8d
---

## Statement

Let $e_{\mathrm{sh}} = 0$ and consider the subtracted indicator residual on $\mathbb{F}_2^n \setminus U_{\le T_*}$ after applying the 2–3–4 hypergraph forest collapse (`S3330`–`S3331`) across all shells $e \ge 3$. On every deep 2-cell branch slice $\Omega_{P,b}^H$, deep 3-cell branch slice $\Omega_{T,b}^H$ ($e_3 \ge 3$), and deep 4-cell branch slice $\Omega_{Q,b}^H$ ($e_4 \ge 3$ for Type $(2+1+1)$, or $e_{\mathrm{eff}} \ge 3$ for Type $(2+2)$ and Type $(4)$):

1. **Exact Degree-Zero Collapse ($\mathrm{deg}_{\mathrm{RM}} = 0$):** Prior to subtraction, the restricted indicator $\mathbf{1}_{\Lambda_k}|_{\Omega_{\bullet,b}^H}$ is a **constant Boolean function** ($\mathrm{deg}_{\mathrm{RM}} = 0$) equal to $|\tilde{c}_{\bullet}^{(b)}| \in \{0, 1\}$, completely bypassing the polynomial-method degree barrier $\mathrm{deg}_{\mathrm{RM}} = 3(e - 2)$ on all isolated deep 2-, 3-, and 4-cells with effective valuation $\ge 3$.
2. **Global Congruence Collapse to Depth $\le 2$:** After subtracting the forest-shifted deep pieces $\{d_u\tau_u\mathbf{1}_{H_u}\}_{u \in H_{\ge 3}}$ ($d_u \in R$) and the zero-crosstalk rank-1 pieces $\{g_\bullet\}$ (`S3331`), the residual valuation depth on $\Lambda_k \setminus U_{\le T_*}$ drops from $e_{\max} = k - 1$ to $e_{\mathrm{rem}} \le 2$, so the remaining congruence depends solely on shells $e \in \{1, 2\}$ (where $\mathrm{deg}_{\mathrm{RM}} \le 3(2 - 2) = 0$ on shell $2$).

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): verdict Overclaimed: item 1 for 3/4-cells is route Thm 4.4(1); 2-cell clause, "$3(e-2)$" barrier and item 2 unproved
- 2026-10-30 attacks/round35-repair/succ-04-report.md: stays stated; item 1 for 4-cells is S3673, but the 2-cell clause, $3(e-2)$ barrier and item 2 are unproved.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2953 re-pointed to S3848 for absorption.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3084 to S3926.
- 2026-10-31 attacks/round38-prove/P03-report.md: item 1 holds by S4347, S3925, S3673; item 2 takes $d_u \in R$, $e_{\max} = k - 1$ and no residual, its true form is S4342; the degree barrier is undefined.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q06.md` confirmed the rejection of the sealed text.
