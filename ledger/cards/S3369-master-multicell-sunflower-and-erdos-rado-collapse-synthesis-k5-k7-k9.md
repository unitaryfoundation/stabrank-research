---
id: S3369
aliases: [S3369]
kind: theorem
title: "Master multi-cell sunflower and Erdos-Rado collapse synthesis on Ov4 at k = 7, Ov3 at k = 5, and Ov5 at k = 9"
status: deprecated
priority: high
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S2343, S2620, S3000, S3025, S3360, S3365, S3366, S3368, S3703, S3706, S3708, S3876, S3877, S3907, S3908, S3913, S3932, S3934]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001, S4330]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-61]
referees: []
tags: [dicke, k-7, k-5, k-9, multi-cell-sunflower, erdos-rado, ov4, ov5, round32]
superseded_by: S4330
statement_sha: 6f0e2ef0fec230ef
---

## Statement

In the setting of `S3101`, `S3102`, `S3091`, `S3093`, `S3105`, and `S3367`:
1. **(Fixed $k = 7$: Factor-$M$-Free Triple-to-$\mathrm{Ov}_4$ Sunflower Collapse on $\mathcal{E}_4^{\mathrm{cut}}(H)$ and $\mathrm{Ov}_4(H_{\mathrm{deep}})$):** At $k = 7$ and $T_*^{(2)} = \lceil \log_2 \binom{n}{7} \rceil + 24$, on $\mathcal{E}_4^{\mathrm{cut}}(H) = (\mathrm{Ov}_3(H_{\ge 3}) \cap \mathrm{Ov}_4(H_{\ge 1})) \setminus U_{\le T_*^{(2)}}$, for every triple $T_0 \in \binom{H_{\ge 3}}{3}$:
   - on any sunflower subflat $F_p \subseteq A_{T_0}^{(7)}$ with $g_{T_0}^{\mathrm{deep}}|_{F_p} \in \varpi^{-e_{\mathrm{sh}}} R$, all pure 4-cells $C_{T_0 \sqcup \{l_4\}}^{\mathrm{deep}} \setminus U_{\le T_*^{(2)}}$ are empty on $\mathcal{X}$, forcing $\mathcal{X} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$;
   - on the non-phantom locus $E^{\mathrm{np}}(A_{T_0}, 4)$ with $d_{\max}^{(4)}(T_0) = \max_{l_4 \in H_{\ge 1} \setminus T_0} \dim(A_{T_0}^{(7)} \cap A_{l_4}) \le d_4^*$, the entire multi-cell 4-overlap set across all $l_4 \in H_{\ge 1} \setminus T_0$ combined satisfies $|E^{\mathrm{np}}(A_{T_0}, 4)| \le 5040\,(\max(T_*^{(2)}, d_4^*) + \lceil \log_2 M \rceil + 9)^7$, summing over all $\binom{|H_{\ge 3}|}{3} \le \binom{M}{3}$ triples with $d_{\max}^{(4)}(T_0) \le d_4^* = O(\log(nM))$ to
     $$\sum_{\substack{T_0 \in \binom{H_{\ge 3}}{3} \\ d_{\max}^{(4)}(T_0) \le d_4^*}} \big|E^{\mathrm{np}}(A_{T_0}, 4)\big| \le 5040 \binom{M}{3} \Big(\max(T_*^{(2)}, d_4^*) + \lceil \log_2 M \rceil + 9\Big)^7 = O\!\left(M^3 \log^7(nM)\right) = o\!\left(\binom{n}{7}\right)$$
     for all $M = o(n^{7/3} / \log^{7/3} n)$ with cubic $O(M^3)$ scaling instead of quartic $O(M^4)$.
2. **(Fixed $k = 5$: Factor-$M$-Free Pair-to-$\mathrm{Ov}_3 / \mathrm{Ov}_4$ Sunflower Collapse on Leader Pairs $A_{12}$):** At $k = 5$, summing $|E^{\mathrm{np}}(A_{12}, 3)| \le 120\,(\max(T_*, d_3^*) + \lceil \log_2 M \rceil + 6)^5$ over all $\binom{|H_{\mathrm{deep}}|}{2} \le \binom{M}{2}$ pairs with $d_{\max}^{(3)}(l_1, l_2) \le d_3^* = O(\log(nM))$ contributes $O(M^2 \log^5(nM)) = o(\binom{n}{5})$ for all $M = o(n^{5/2} / \log^{5/2} n)$ with quadratic $O(M^2)$ scaling instead of cubic $O(M^3)$.
3. **(Fixed $k = 9$: Factor-$M$-Free 4-Tuple-to-$\mathrm{Ov}_5$ Sunflower Collapse):** At $k = 9$ ($\mu_0 = 4$), summing $|E^{\mathrm{np}}(A_{T_0}, 5)| \le 9!\,(\max(T_*, d_5^*) + \lceil \log_2 M \rceil + 12)^9$ over all $\binom{|H_{\mathrm{deep}}|}{4} \le \binom{M}{4}$ 4-tuples with $d_{\max}^{(5)}(T_0) \le d_5^* = O(\log(nM))$ contributes $O(M^4 \log^9(nM)) = o(\binom{n}{9})$ for all $M = o(n^{9/4} / \log^{9/4} n)$ with quartic $O(M^4)$ scaling instead of quintic $O(M^5)$.

## Description

Synthesizes the factor-$M$-free multi-cell hub-to-overlap sunflower collapse (`S3367`) with `S3101`–`S3105`, `S3091`, and `S3093` at $k = 7$, $k = 5$, and $k = 9$, showing that on every $m_0$-tuple hub $A_{T_0}$ ($m_0 = 3$ at $k = 7$, $m_0 = 2$ at $k = 5$, $m_0 = 4$ at $k = 9$) whose $(m_0 + 1)$-way intersections have dimension $O(\log(nM))$, the entire non-phantom multi-cell overlap $E^{\mathrm{np}}(A_{T_0}, m_0 + 1)$ across all $(m_0+1)$-st flats $l' \in H \setminus T_0$ is bounded by $O_k(\log^k(nM))$ per $m_0$-tuple, preserving $O(M^{m_0} \log^k n)$ scaling without paying an extra factor of $M$.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 6 (Theorem 6.1).

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06): verdict Overclaimed: (1) fails for a 4th piece of depth 1 or 2; $d_{\max}$ range narrowed from $H$ to $H_{\ge1}$ silently; compound
- 2026-10-30 attacks/round35-repair/succ-07-report.md: used at $m_0\in\{2,3,4\}$, deep hubs, $3(m_0-1)=\psi_*(m_0)$; stays `stated`: 4th piece of depth 1, 2 and the narrowed $d_{\max}$ remain.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S3005 re-pointed to S3876, S3877, generic citation, card already stated; S2802 entry unclear in the text.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3101 re-pointed to S3908, S3102 to S3907, S3105 to S3913; card stays Overclaimed.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3091 to S3932, S3093 to S3934.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: S3125 is named in a preamble only; no step uses S3125(2).
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 06 Theorem 6.1 is a sum of S3367(3) with no use of S2622. Card stays stated for its own reasons.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: route 06 never names S2346. Card stays stated.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: route 06 never cites S2905, S2906; the S3362 step is S3703, already in `uses`; stays stated.
- 2026-10-30 Route 06 never cites it; the card sums S3367; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Route 06 Theorem 6.1 names S3124 in a preamble only and sums the hub bound, now S3708; stays stated; attacks/round36-referee/Y14-report.md.
- 2026-10-31 Clause 1 false: narrowed $d_{\max}$ fails at $n=4096$, forcing into $\mathrm{Ov}_5$ fails at $e_{\mathrm{sh}}=2$; clauses 2, 3 are sums of S3708; successor S4330; see attacks/round38-prove/P02-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q04.md` confirmed the rejection of the sealed text.
