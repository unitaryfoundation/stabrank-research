---
id: S3366
aliases: [S3366]
kind: theorem
title: "Unconditional single-flat pair-intersection sunflower bound and multi-cell sunflower downward induction with phantom reset"
status: refereed
priority: archived
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S2620, S2621, S3360, S3703, S4302, S4103]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-32, attacks/round38-prove/P02-note.md]
referees: [attacks/round38-prove/referee-Q03.md]
tags: [Dicke, single-flat-sunflower-bound, downward-induction, phantom-reset, erdos-rado, round32]
statement_sha: e4d8316e35716859
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($k \ge 1$, $c_l \ne 0$).
1. **(Unconditional Single-Flat Pair-Intersection Sunflower & Erdős–Rado Cardinality Bound):** For **every** piece $l_1 \in [M]$ (with zero 2-adic valuation hypotheses and zero $2^d > D_k(d)$ side conditions), let $d_{\max}^{(2)}(l_1) := \max_{l_2 \in [M] \setminus \{l_1\}} \dim(A_{l_1}^{(k)} \cap A_{l_2})$. Then the maximum sunflower size $p_{\max}(A_{l_1} \cap \Lambda_k)$ in $A_{l_1} \cap \Lambda_k$ and the cardinality $|A_{l_1} \cap \Lambda_k|$ satisfy
   $$p_{\max}(A_{l_1} \cap \Lambda_k) \le d_{\max}^{(2)}(l_1) + \lceil \log_2 M \rceil + 3, \qquad \big|A_{l_1} \cap \Lambda_k\big| \le k!\, \Big(d_{\max}^{(2)}(l_1) + \lceil \log_2 M \rceil + 3\Big)^k.$$
2. **(Multi-Cell Sunflower Downward Induction Step with Multi-Epoch Phantom Reset on $F_p$):** Fix $T_* \ge 1$, let $L = \{l \in [M] : \dim A_l \le T_*\}$ and $H = [M] \setminus L$, and let $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq \Lambda_k(\mathbb{F}_2^n)$ ($p \ge 3$) be any $p$-sunflower spanning $F_p = \mathrm{aff}_{\mathbb{F}_2}(\mathcal{X})$. For any non-empty subset $T \subseteq H$, set $F' := F_p \cap A_T$, $d' := \dim F'$, $s' := |F' \cap \Lambda_k| = |A_T \cap \mathcal{X}|$, and $\delta(s') = \min(s', 2) \in \{0, 1, 2\}$. Let $T_{\mathrm{phant}} \subseteq T$ be a maximal subset such that $g_{T_{\mathrm{phant}}}^H|_{F'} \equiv 0$ on $F'$, and set $T_{\mathrm{act}} := T \setminus T_{\mathrm{phant}}$. Whenever $T_{\mathrm{act}} \ne \emptyset$ and $d' > T_* + \psi_*(|T_{\mathrm{act}}|) + \lceil \log_2 M \rceil + \delta(s')$ ($\psi_*(m) = \min(3(m-1), \lceil 12\sqrt{m\log_2(2m)}\rceil)$), there exists $l' \in H \setminus T$ such that $T' := T \cup \{l'\}$ satisfies
   $$\dim\big(F_p \cap A_{T'}\big) \ge \dim\big(F_p \cap A_T\big) - \psi_*\big(|T_{\mathrm{act}}|\big) - \lceil \log_2 M \rceil - \delta(s') \ge \dim\big(F_p \cap A_T\big) - \psi_*\big(|T|\big) - \lceil \log_2 M \rceil - 2.$$

## Description

Proves two consequences of `S3365`: (1) on any single flat $A_{l_1}$ ($c_{l_1} \ne 0$), $100\%$ of the outside subflat $F_p^{\{1, 2\}} \subseteq A_{l_1}^{(k)} \setminus \Lambda_k$ must be covered by $\bigcup_{l_2 \ne l_1} (F_p^{\{1, 2\}} \cap A_{l_2})$, unconditionally bounding $p_{\max}(A_{l_1} \cap \Lambda_k) \le d_{\max}^{(2)}(l_1) + \lceil \log_2 M \rceil + 3$ and $|A_{l_1} \cap \Lambda_k| \le k!(d_{\max}^{(2)}(l_1) + \lceil \log_2 M \rceil + 3)^k$ without any $2^d > D_k(d)$ hypothesis; and (2) downward induction on $\dim(F_p \cap A_T)$ holds for every multi-cell intersection $F_p \cap A_T$ with phantom subsets $T_{\mathrm{phant}}$ resetting the degree penalty from $\psi_*(|T|)$ to $\psi_*(|T \setminus T_{\mathrm{phant}}|)$.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 3 (Theorem 3.2).

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06): verdict Gap: (2) needs $d'\ge\deg+\delta$; the Sinha-Lovitz branch of $\psi_*$ not covered; S2882(1) is for $g_{\mathrm{full}}$
- 2026-10-30 attacks/round35-repair/succ-07-report.md: the cited step is Theorem 2.1(1), so re-pointed to S3703; stays `stated` for its own review Gap.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: the step cites the outside subflat, which is S2822(2) with S3360(1), so S3120 goes to S2822 and S3122 is dropped.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 06 Theorem 3.2 never cites S2622; the phantom reset is subtraction. Card stays stated for its own Gap.
- 2026-10-30 Route 06 Theorem 3.2 goes through S2620 and S2882(1), never S2545. Stays stated for its own Gap. See attacks/round36-referee/Z3-report.md.
- 2026-10-31 Theorem 3.2(1) applies only Erdos-Rado, S3124(1), kept in S4302(1) for any subset of the layer; stays stated for its own Gap; attacks/round36-referee/Y14-report.md.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q03.md`): Correct. Clause 1: pigeonhole on the off-layer flat $c_1=c_2=1$ of size $2^{p-3}$. Clause 2: S2620(3), S4103(3)(a) on $F'$, off-layer count rechecked in all three $s'$ cases. No degree hypothesis needed. |
- 2026-10-31 Proved as sealed: outside flat and pigeonhole in clause 1; clause 2 counts off-layer support directly, with S2620(3) and S4103(3)(a), no pinning; see attacks/round38-prove/P02-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
