---
id: S3268
title: High-Triple Hub Kraft Subcriticality and Ov_5 Density Forcing
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N68.md]
priority: archived
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, general-k, ambient-subflat, triple-hub, kraft-inequality, ov5-forcing]
uses: [S2940]
related: [S0622, S2107, S3103, S3105, S3093, S3266, S3267]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
statement_sha: 5ae01e0eb4e55f21
---

## Statement

Let $S \in \binom{H_{\mathrm{deep}}}{3}$ be a high-dimension triple hub with $\dim A_S > d_3^*$, let $F_0 := A_{S,b}$ be an active ambient subflat of $A_S$ ($\dim F_0 = d_0 \ge d_3^* - 1$), and let $l^{(1)}, \dots, l^{(r)} \in H_{\mathrm{deep}} \setminus S$ be $r \ge 1$ distinct fourth hubs such that each $T_j := S \cup \{l^{(j)}\}$ ($1 \le j \le r$) is a surviving jump 4-cell on $F_0$. Set
$$E_j := F_0 \cap A_{l^{(j)}} = A_{T_j} \cap F_0, \qquad c_j := \mathrm{codim}_{F_0}(E_j) = d_0 - \dim E_j \ge d_3^* - T_*^{(4)} - 3 =: c_{\min}.$$
Then:
1. **(Pairwise intersection inside $\mathrm{Ov}_5(H_{\mathrm{deep}})$):** For every $1 \le i < j \le r$,
   $$E_i \cap E_j \subseteq A_{S \cup \{l^{(i)}, l^{(j)}\}} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}}).$$
2. **(Exact Kraft subcriticality outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$):** On $F_0 \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$, the punctured subflats $E_1 \setminus \mathrm{Ov}_5(H_{\mathrm{deep}}), \dots, E_r \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ are pairwise disjoint. Consequently, the fraction of $F_0$ covered by the surviving jump 4-cells outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$ is at most
   $$\frac{\bigl|\bigcup_{j=1}^r (E_j \setminus \mathrm{Ov}_5(H_{\mathrm{deep}}))\bigr|}{|F_0|} \le \min\left(1,\, \sum_{j=1}^r 2^{-c_j}\right) \le r \cdot 2^{-c_{\min}},$$
   and whenever $\sum_{j=1}^r 2^{-c_j} > 1$, the $\mathrm{Ov}_5(H_{\mathrm{deep}})$ overlap locus inside $F_0$ has cardinality at least
   $$\bigl|F_0 \cap \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr| \ge \frac{1}{r-1} \cdot 2^{d_0}\left(\sum_{j=1}^r 2^{-c_j} - 1\right)_+ \quad \text{and overlap multiplicity mass } \sum_{x \in F_0 \cap \mathrm{Ov}_5} \bigl(\mathrm{mult}(x) - 1\bigr) \ge 2^{d_0}\left(\sum_{j=1}^r 2^{-c_j} - 1\right)_+.$$

## Proof Summary

For $i \ne j$, $S \cup \{l^{(i)}, l^{(j)}\}$ is a 5-element subset of $H_{\mathrm{deep}}$, so $E_i \cap E_j \subseteq A_{S \cup \{l^{(i)}, l^{(j)}\}} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$. Thus the sets $E_j \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ are pairwise disjoint inside $F_0 \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$, giving the Kraft inequality $\sum_{j=1}^r |E_j \setminus \mathrm{Ov}_5| \le |F_0 \setminus \mathrm{Ov}_5| \le 2^{d_0}$ and the excess overlap formula on $F_0 \cap \mathrm{Ov}_5(H_{\mathrm{deep}})$. See Theorem 6.2 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01); every step checked. Remark: elementary; $1/(r-1)$ factor right (route omits it)
- 2026-10-30 attacks/round35-repair/succ-01-report.md: set theory, review Correct, stays refereed; proof uses neither S3266 nor S3267, so `uses` becomes [S2940, S3260] and those plus S3093 move to `related`.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: S3093 entry dropped; proof is pairwise intersection plus Kraft, route cites S3093 only as a tool being lifted; other entries stay.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N68.md`): Minor. Sealed excess bounds differ from the route's display, which is false; they hold by a two-line count. Sealed $d_0\ge d_3^*-1$, $c_{\min}$ are right. $\mathrm{mult}$ is undefined but has one natural reading. |
- 2026-10-31 Per attacks/round36-referee/referee-N68.md, S3260 is never invoked; the bound $c_j\ge c_{\min}$ rests on a definition in S3267, whose handling is left open.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
