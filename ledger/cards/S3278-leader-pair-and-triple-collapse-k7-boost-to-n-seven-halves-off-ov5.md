---
id: S3278
title: Leader-Pair and Leader-Triple Collapse at k=7 Boosting Rank to n^(7/2) Off Ov_5
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, k7, ambient-subflat, leader-pair, leader-triple, super-quadratic]
uses: [S0620, S3267, S3269, S3621, S3623, S3625, S3626, S3844]
related: [S0023, S0622, S3103, S3273, S3644]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3644
statement_sha: 4641437be9207f2c
---

## Statement

Let $k = 7$ and $e_{\mathrm{sh}} = 0$ ($H_{\mathrm{deep}} = H_{\ge 3}$, $M = |H_{\ge 3}|$). Suppose that on a balanced Dicke witness decomposition with $a_N \le O(\log n)$, $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le a_N+17}$ is subcomplete and every surviving 3-cell and 4-cell after ambient telescoping (`S3271`) and core-regular additive absorption (`S3269`) contains at least one hub pair $\{l_i, l_j\} \subset T$ of ambient pair-flat dimension $\dim A_{l_i,l_j} \le d_2^* = O(\log n)$. Then:
1. The union of all surviving 3-cells and 4-cells is covered by at most $\binom{M}{2}$ pair flats $A_{l_i,l_j}$ of dimension $\le d_2^*$, with total weight-7 Dicke capacity at most
   $$\binom{M}{2}\binom{d_2^*}{7} = O\bigl(M^2 (\log n)^7\bigr) = o\left(\binom{n}{7}\right) \quad \text{whenever } M = o\bigl(n^{7/2} / (\log n)^{7/2}\bigr).$$
2. Consequently, under this pair-bounded residual condition off $\mathrm{Ov}_5(H_{\ge 3})$, the odd-weight stabilizer rank at $k=7$ satisfies
   $$\chi_{\mathrm{odd}}(\mathcal{D}_n^7) \ge \tilde{\Omega}\bigl(n^{7/2}\bigr).$$

## Proof Summary

Every surviving 3-cell or 4-cell $T$ containing a pair $\{l_i, l_j\}$ with $\dim A_{l_i,l_j} \le d_2^*$ satisfies $\Omega_T^\circ \subseteq A_T \subseteq A_{l_i,l_j}$ (`S2947(2)`). By `S0620`, each such pair flat contains at most $\binom{d_2^*}{7}$ points of $\Lambda_7$. Summing over at most $\binom{M}{2}$ pairs gives $O(M^2 (\log n)^7)$ weight-7 points, which is $o(\binom{n}{7})$ unless $M = \tilde{\Omega}(n^{7/2})$. See Theorem 7.4 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Gap: hypotheses are prose; must be a reduction card
- 2026-10-30 attacks/round35-repair/succ-01-report.md: stays stated; prose hypotheses, needs a reduction card with Hilbert $h_{\mathrm{Ov}_5}$, and rests on S3269 and on S3271's residual.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2947 re-pointed to S3844.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 01 Theorem 7.4 is a count over pair flats and does not invoke S3101; edge dropped; stays stated.
- 2026-10-30 $k=7$: a count over pair flats; route 01 Theorem 7.4 has no closure step; attacks/round36-referee/Y1-report.md.
- 2026-10-31 attacks/round38-prove/P01-report.md: hypotheses cite withdrawn webs, $\chi_{\mathrm{odd}}$, subcomplete undefined, capacity needs $D_7$ not $\binom d7$; S3644 with empty high-pair residual is the sound form, rate $(n/\log n)^{7/2}$.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q01.md` confirmed the rejection of the sealed text.
