---
id: S2944
aliases: [S2944]
slug: general-m-affine-hull-codim2-multiplicity-kraft-law
kind: theorem
title: General-m affine-hull codimension-2 puncture law and multiplicity-Kraft identity on parity hulls
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0425, S2480, S2486, S2940, S3800]
assumes: []
concludes: []
related: [S2108, S2149, S2801]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: [attacks/round35-repair/referee-R08.md]
tags: [affine-hull, codimension-2, multiplicity-kraft, general-m, punctures, parity-hull, round31, wave3]
statement_sha: fd46fe9c78bf38cc
---

## Statement

Let $T \in \binom{H_{\mathrm{deep}}}{m}$ ($m \ge 2$) be a realized deep $m$-cell off $U_{\le T_*}$ ($\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$), let $F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T$, and for each $a \in W_T^{\mathrm{act}}$ let $F_*(T,a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq F_*(T) \cap A_{T,a}$. For each $l \in H_{\mathrm{deep}} \setminus T$, put $B_l := A_T \cap A_l$, and for each $l' \in L$, put $D_{l'} := A_T \cap A_{l'}$. Then:

1. (**Universal codimension-2 puncture law on $F_*(T)$ and $F_*(T,a)$ for all $m \ge 2$**) For every $F \in \{F_*(T)\} \cup \{F_*(T,a) : a \in W_T^{\mathrm{act}}\}$, every non-empty deep puncture $F \cap B_l$ ($l \in H_{\mathrm{deep}} \setminus T$) and every non-empty low puncture $F \cap D_{l'}$ ($l' \in L$) has codimension at least $2$ in $F$:
   $$\mathrm{codim}_F(F \cap B_l) \ge 2 \quad (\forall l \in H_{\mathrm{deep}} \setminus T \text{ with } F \cap B_l \ne \emptyset), \qquad \mathrm{codim}_F(F \cap D_{l'}) \ge \max\big(2,\, \dim F - T_*\big) \quad (\forall l' \in L \text{ with } F \cap D_{l'} \ne \emptyset).$$

2. (**Exact $m$-cell Multiplicity-Kraft sum rule**) For every affine subflat $F \subseteq A_T$ with $F \cap \Omega_T^\circ \ne \emptyset$ (in particular, for $F = A_T$, $F = F_*(T)$, and $F = F_*(T,a)$):
   $$\sum_{l \in H_{\mathrm{deep}}\setminus T : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} = \frac{1}{|F|} \sum_{x \in F \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})} \big(|T_{\mathrm{deep}}(x)| - m\big).$$

3. (**Overlap-$(m+1)$-Clean pairwise disjointness and $\le 3$ codimension-2 cap**) If $F \in \{F_*(T), F_*(T,a)\}$ satisfies $F \cap \mathrm{Ov}_{m+2}(H_{\mathrm{deep}}) = \emptyset$ (i.e. $\max_{x \in F}|T_{\mathrm{deep}}(x)| \le m + 1$; at $m = 4$, $F \cap \mathrm{Ov}_6(H_{\mathrm{deep}}) = \emptyset$), then:
   - All non-empty deep punctures $\{F \cap B_l : l \in H_{\mathrm{deep}} \setminus T,\ F \cap B_l \ne \emptyset\}$ are pairwise disjoint in $F$;
   - Their Kraft sum satisfies $\sum_{l \in H_{\mathrm{deep}}\setminus T : F \cap B_l \ne \emptyset} 2^{-\mathrm{codim}_F(F \cap B_l)} = \frac{|F \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})|}{|F|} \le 1 - \frac{|F \cap \Omega_T^\circ|}{|F|} < 1$ with all codimensions $\ge 2$;
   - For every cutoff $c_* \ge 2$, the number of deep punctures of codimension $\le c_*$ in $F$ is strictly $< 2^{c_*}$, and in particular $F$ has at most $3$ punctures of codimension $2$ (independently of $M$ and $n$).

## Description

Extends `S2801` from deep 3-cells to arbitrary deep $m$-cells ($m \ge 2$) on both the cell affine hull $F_*(T)$ and every realized parity-fibre affine hull $F_*(T,a)$. Shows that every active puncture inside $F_*(T,a)$ has codimension $\ge 2$ and that in the Overlap-$(m+1)$-Clean regime ($F_*(T,a) \cap \mathrm{Ov}_{m+2}(H_{\mathrm{deep}}) = \emptyset$), all deep punctures are pairwise disjoint with at most $3$ punctures of codimension $2$.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 4, Theorem 4.1).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Minor. (1) is only a codimension-$\ge2$ puncture law; route omits the bound $\dim F-T_*$, immediate from $\dim A_{l'}\le T_*$. (2), (3) are exact double counting. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: clause 1 on $\Omega_T^\circ$, $\Omega_{T,a}^\circ$ with $G=B_l,D_{l'}$; (2), (3) self-contained; S2483 is not in route 33.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; clause 1 is S3800, already in `uses`; clauses 2, 3 are self-contained double counts.
- 2026-10-30 attacks/round36-referee/Z2-report.md: no layer count here; clause 1 is S3800 and clauses 2, 3 are double counts. S2420 not invoked; edge dropped.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
