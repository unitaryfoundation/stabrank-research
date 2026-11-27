---
id: S3265
title: 3-Term Phase-Atom Collapse and Codimension-1 Elimination for Type (2+1+1) and Type (2+2) 4-Cells
kind: theorem
status: refuted
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, general-k, ambient-subflat, 4-cells, duplicate-hubs, parity-locking, codimension-1]
uses: [S2940, S2943, S2944, S3260, S3621, S3623, S3626, S3872]
related: [S0622, S2107, S3103, S4331, S4332, S4335]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S4331
statement_sha: 2964ff054bcc6e10
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a deep 4-cell with $\delta := e_{l_1} - e_{\mathrm{sh}} \ge 2$ whose projective hub classes $[v_{l_r}] \in \mathbb{P}^2(\mathbb{F}_2)$ have duplicate structure of **Type $(2+1+1)$** ($[v_1] = [v_2]$, with $[v_1], [v_3], [v_4]$ distinct) or **Type $(2+2)$** ($[v_1] = [v_2] \ne [v_3] = [v_4]$).

1. **(3-term phase collapse and depth $\le e_{\mathrm{sh}}+2$):** Because $[v_1] = [v_2]$, the relative parity $z_2(x) = (\lambda_2(x) - \lambda_1(x) \bmod 2)$ is locked to a deterministic constant $b_{12}^0 \in \mathbb{F}_2$ on $\Omega_T^\circ$, and $\tau_1(x) + \tau_2(x) \in \{0, 2\tau_1(x)\}$ collapses the 4-hub phase sum $\sum_{r=1}^4 \tau_r(x)$ to a 3-term or 2-term phase sum in $2\mathbb{Z}[i]$. Consequently, every active phase atom of $T$ has telescoped coefficient depth $e_{T,a} \le e_{\mathrm{sh}} + 2$ and threshold $T_*(e_{T,a}) \le T_*^{(3)}$.
2. **(Two-equation parity locking and codimension-1 elimination):** On $\Omega_T^\circ$, at least $r_{\mathrm{lock}} \ge 2$ independent linear parity equations are locked (in Type $(2+2)$, both $z_2 = b_{12}^0$ and $z_4 - z_3 = b_{34}^0$; in Type $(2+1+1)$ with $\delta \ge 2$, both $z_2 = b_{12}^0$ and a second parity $z_3 = a_{13}^0$ or $z_4 - z_3 = b_{34}^0$ by `S3001(1)`). Therefore $|W_T^{\mathrm{lock}}| \le 2$, each 1-equation reduced ambient subflat $\widetilde{A}_{T,a}^{(1)} \subseteq A_{1234}$ has
   $$\mathrm{codim}_{A_{1234}}\bigl(\widetilde{A}_{T,a}^{(1)}\bigr) \le 1, \qquad \dim \widetilde{A}_{T,a}^{(1)} \ge \dim A_{1234} - 1,$$
   and **every $\delta \ge 2$ Type $(2+2)$ or Type $(2+1+1)$ 4-cell with $\dim A_{1234} \ge T_*^{(3)} + 2$** is completely eliminated outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ at zero degree-$k$ closure cost.

## Proof Summary

When $[v_1] = [v_2]$, $q_1 \equiv q_2 \pmod 2$ on $A_{12}$, locking $z_2(x) = b_{12}^0$ on $\Omega_T^\circ$ (`S2801(1)`). If $b_{12}^0 = 1$, $\tau_1 + \tau_2 = 0$, leaving $\tau_3 + \tau_4$ which at $\delta \ge 2$ locks $z_4 - z_3 = b_{34}^0$; if $b_{12}^0 = 0$, $\tau_1 + \tau_2 = 2\tau_1 \equiv 0 \pmod{\varpi^2}$, so at $\delta \ge 2$ (`S3001(1)`) the $\bmod\,\varpi^2$ congruence on $\Omega_T^\circ$ forces $\tau_3 + \tau_4 \equiv 0 \pmod{\varpi^2}$, locking a second independent parity. Applying `S3260(2)` with $m=4, r_{\mathrm{lock}}=2$ and `S3261(2)` gives $\dim \widetilde{A}_{T,a}^{(1)} \ge \dim A_{1234} - 1 > T_*^{(3)}$ whenever $\dim A_{1234} \ge T_*^{(3)} + 2$. See Theorem 5.3 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## Evidence

Refuted in round 38: the counterexample is in `attacks/round38-prove/P02-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Gap: types by projective class vs S2943 by valuation; S3001(1) misapplied; S2683(3b) hypothesis wrong
- 2026-10-30 attacks/round35-repair/succ-01-report.md: stays stated; $[v_l]$ undefined and $r_{\mathrm{lock}}\ge2$ unproved, S3001's locks false as sealed; depth clause is the constant-$D$ form.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S3001 re-pointed to S3872; card already stated; one parity per atom only from depth $e_{\mathrm{sh}}+2$, so it must add that hypothesis.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; S2801(1) is a 3-cell lock and never covered this step. Stays stated, missing step: a lock of $z_2$ on a 4-cell off $U_{\le T_*}$.
- 2026-10-31 Refuted by four explicit decompositions in attacks/round38-prove/P02-note.md: no lock of $z_2$ by classes, one lock only at depths $(2,2,1,1)$, $(3,3,2,1)$, Hadamard depth $e_{\mathrm{sh}}+4$; report attacks/round38-prove/P02-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q03.md` confirmed the rejection of the sealed text.
