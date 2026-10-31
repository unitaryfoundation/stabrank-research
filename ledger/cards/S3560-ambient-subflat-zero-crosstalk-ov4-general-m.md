---
id: S3560
aliases: [S3560]
kind: lemma
title: "Ambient relative-phase subflat zero-crosstalk identity and low-hull gap elimination for 4-cells and general m"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
uses: [S0047, S0425, S2240, S2260, S2343, S2462, S2940, S2941, S3000, S3840, S4170]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S3561, S0001, S4360]
proofs: [attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md]
referees: []
tags: [dicke, fixed-k, ambient-subflat, zero-crosstalk, 4-overlap, general-m, round32, krypton]
superseded_by: S4360
statement_sha: 0de82ec6149552a5
---

## Statement

In the setting of [[S2940]], [[S2941]], [[S2942]], and [[S3000]], let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* \ge k$, and let $H_{\mathrm{deep}} = \{l \in [M] : \dim A_l > T_*,\ v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$. For every integer $m \ge 2$ (in particular $m = 3, 4$), every $T \in \binom{H_{\mathrm{deep}}}{m}$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$, and every relative parity vector $a \in W_T = \mathbb{F}_2^T / \mathbb{F}_2\mathbf{1}_T \cong \mathbb{F}_2^{m-1}$, let $A_{T,a} = \{x \in A_T : \lambda_l(x) - \lambda_{l'}(x) \equiv a_l - a_{l'} \pmod 2 \ \forall l, l' \in T\}$ be the ambient relative-phase subflat, $\Omega_{T,a}^\circ = (C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap A_{T,a} = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*}$, and $F_*(T,a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a}$. Then:

1. **(Exact Pointwise Set and Indicator Identity Outside $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$):**
   $$A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ,$$
   and $A_{T,a} \cap (\mathbb{F}_2^n \setminus \mathrm{Ov}_m(H_{\mathrm{deep}})) = \emptyset$. Consequently, $\mathbf{1}_{A_{T,a}}(x) = \mathbf{1}_{\Omega_{T,a}^\circ}(x)$ holds identically for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))$.

2. **(Strict Horizontal Zero Crosstalk Outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$):**
   For any two distinct pairs $(T,a) \ne (T',a')$ with $T, T' \in \binom{H_{\mathrm{deep}}}{m}$ ($|T| = |T'| = m$) and $a \in W_T$, $a' \in W_{T'}$,
   $$\bigl(A_{T,a} \cap A_{T',a'}\bigr) \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset.$$

3. **(Elimination of the Low-Hull / High-Flat Puncture Gap on 4-Cells and General $m$-Cells):**
   Defining the ambient-low $m$-cell residual locus
   $$\mathrm{Ov}_m^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*} := \bigsqcup_{T \in \binom{H_{\mathrm{deep}}}{m}} \ \bigsqcup_{\substack{a \in W_T \\ \dim A_{T,a} \le T_*}} \Omega_{T,a}^\circ \subseteq \mathrm{Ov}_m^{\mathrm{lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*},$$
   supporting the high-cell replacement corrections $\tilde{h}_{T,a}^{\mathrm{amb}}(x) = \sum_{l \in T} (f_{l,T,a} - \widehat{c}_{l,T,a})\tau_l(x)\mathbf{1}_{A_{T,a}}(x)$ of [[S2941]]–[[S2942]] on the ambient subflats $A_{T,a}$ for all $(T,a)$ with $\Omega_{T,a}^\circ \ne \emptyset$ and $\dim A_{T,a} > T_*$ eliminates every $m$-cell fibre with $\dim A_{T,a} > T_*$ at zero closure cost and zero $\varpi$-adic dilution, even when $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ heavily punctures $A_T$ so that $\dim F_*(T,a) \le T_* < \dim A_{T,a}$.

## Description

Extends the ambient relative-phase subflat zero-crosstalk theorem [[S3000]] from $m = 3$ to $m = 4$ and general $m \ge 3$, closing the low-hull / high-flat puncture gap of [[S2941]] and [[S2942]]. Because $A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}) = \Omega_{T,a}^\circ$ and $(A_{T,a} \cap A_{T',a'}) \setminus \mathrm{Ov}_{m+1} = \emptyset$, supporting high-cell corrections directly on $A_{T,a}$ whenever $\dim A_{T,a} > T_*$ eliminates all fibres where $\mathrm{Ov}_{m+1}$ punctures $A_{T,a}$ down to a low-dimensional hull $\dim F_*(T,a) \le T_* < \dim A_{T,a}$.

## Evidence

Proved in `attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md`, Section 1.1 (Lemma 1.1), and verified numerically across $29,889$ ambient 3-cell and 4-cell subflats in [[S3561]].

## History

- 2026-10-26 created in round 32 by agent 16.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 16, Agent 16): verdict Gap: (1)-(2) restate S2940/S3000; (3) "zero dilution" for general $m$ unproved
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: route 16 never names S2345; no step of the card invokes it. Card stays stated.
- 2026-10-30 $k\ge2$: clause 3 kills high pieces by S4170(3); S0065 is never cited; the card stays stated; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Clauses 1, 2 true; clause 3 has no closure threshold or ceiling and its readings differ in truth value; precise web and slicing in S4360; see attacks/round38-prove/P05-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q09.md` confirmed the rejection of the sealed text.
