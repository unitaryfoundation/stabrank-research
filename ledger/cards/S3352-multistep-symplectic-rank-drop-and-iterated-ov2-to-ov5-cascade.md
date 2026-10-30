---
id: S3352
title: Multi-Step Symplectic Rank Drop and Iterated Ov2 to Ov5 Cascade
kind: theorem
status: refuted
referees: []
priority: normal
tags: [gaussian-integers, symplectic-geometry, rank-drop, 4-overlap, 5-overlap, overlap-cascade]
uses: [S2680, S2683, S2860, S2941, S3681, S3683, S3840, S3904, S3905]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 521236dd88c538e0
---

## Statement

Let $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ be a top-shell leader pair ($e_1 = e_2 \ge e_{\mathrm{sh}} + 2$) whose quadratic character $\beta_{12}$ has symplectic rank $2r_{12}$ on $L_{12} = \{\ell_{12} = 0\} \subseteq A_{12}$. Consider any nested chain of deep intersections
$$
A_{12} \supseteq A_{123} \supseteq A_{1234} \supseteq A_{12345}
$$
with step codimensions $\Delta d_3 := \mathrm{codim}_{A_{12}}(A_{123}) \in \{0, 1, 2\}$, $\Delta d_4 := \mathrm{codim}_{A_{123}}(A_{1234}) \in \{0, 1, 2\}$, and $\Delta d_5 := \mathrm{codim}_{A_{1234}}(A_{12345}) \in \{0, 1, 2\}$, so that $d_{1\dots m} := \mathrm{codim}_{A_{12}}(A_{1\dots m}) = \sum_{j=3}^m \Delta d_j$. Let $2r^{(m)} := \mathrm{rank}(\omega_{12}|_{V_{1\dots m} \cap \ker \ell_{12}})$ be the restricted symplectic rank at depth $m \in \{2, 3, 4, 5\}$. Then:

1. **Bounded Step Rank Drop:** At each step $m \to m+1$, restricting the alternating form $\omega_{12}$ to a subspace of codimension $\Delta d_{m+1} \in \{0, 1, 2\}$ reduces the half-rank $r^{(m)}$ by at most $\Delta d_{m+1}$:
   $$
   r^{(m)} - \Delta d_{m+1} \le r^{(m+1)} \le r^{(m)}.
   $$
   In particular, for every $m \in \{3, 4, 5\}$,
   $$
   r^{(m)} \ge r_{12} - d_{1\dots m} \ge r_{12} - 2(m - 2).
   $$

2. **Persistence of Non-Isotropy Across the $\mathrm{Ov}_2 \to \mathrm{Ov}_3 \to \mathrm{Ov}_4 \to \mathrm{Ov}_5$ Cascade:**
   - If $r_{12} \ge 3$, then even at maximal step codimension $\Delta d_3 = 2$, the $3$-way intersection $A_{123}$ has $r^{(3)} \ge r_{12} - 2 \ge 1$ (non-isotropic), forcing $\ge \frac{1}{4}|A_{123}|$ into $U_{\le 2} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})$.
   - If $r_{12} \ge 5$, then even at maximal step codimensions $\Delta d_3 = \Delta d_4 = 2$ ($d_{1234} = 4$), the $4$-way intersection $A_{1234}$ has $r^{(4)} \ge r_{12} - 4 \ge 1$ (non-isotropic), forcing $\ge \frac{1}{4}|A_{1234}|$ into $U_{\le 3} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.
   - More generally, for any $r_{12} \ge 1$, the cascade $\mathrm{Ov}_2 \to \mathrm{Ov}_3 \to \dots \to \mathrm{Ov}_m$ cannot reach an isotropic intersection $A_{1\dots m}$ ($r^{(m)} = 0$) until the cumulative codimension satisfies
     $$
     d_{1\dots m} = \mathrm{codim}_{A_{12}}(A_{1\dots m}) \ge r_{12},
     $$
     which requires overlap multiplicity at least
     $$
     m \ge 2 + \left\lceil \frac{r_{12}}{2} \right\rceil.
     $$

## Proof Summary

By linear algebra over $\mathbb{F}_2$, restricting an alternating bilinear form $\omega$ of rank $2r$ on a vector space $V$ to a subspace $W \subseteq V$ of codimension $c$ produces a form $\omega|_W$ whose radical in $W$ has dimension at most $\dim(\mathrm{rad}(\omega)) + c$, so $\mathrm{rank}(\omega|_W) = 2r' \ge 2(r - c)$. Applying this inductively along $V_{12} \supseteq V_{123} \supseteq V_{1234} \supseteq V_{12345}$ with step codimensions $\Delta d_j \le 2$ and invoking `S3342`–`S3343` at each non-isotropic stage yields the cascade bounds.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05a-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Overclaimed: part 1 fine; part 2 needs $+3$; $\Delta d_j\le2$ unexplained
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: part 2 false at $+2$ by E3 with $r\ge3$, codimension 2, nothing forced; part 1 is S2860(2), and at $+3$ part 2 is S3683.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: part 2 forcing bullets are S3683 at $m=3,4$ with the floor $e_1\ge e_{\mathrm{sh}}+3$; part 1 never uses S3343.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3064 re-pointed to S3904, S3905; route cites S3064(1)-(2) only.
