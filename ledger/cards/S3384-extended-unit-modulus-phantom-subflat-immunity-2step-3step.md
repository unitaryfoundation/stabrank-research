---
id: S3384
aliases: [S3384]
kind: theorem
title: Extended unit-modulus phantom-subflat immunity for 2-step and 3-step deep extensions and valuation-mismatch exclusion
status: refuted
priority: high
date: 2026-10-26
round: attacks/round32-krypton
uses: [S2242, S2342, S2620, S2621, S2622, S2880, S3160, S3161, S3164, S3381, S3987]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: []
superseded_by: S3701
tags: [Dicke, phantom-immunity, unit-modulus-indicator, 2-step-extension, 3-step-extension, valuation-mismatch, round32]
statement_sha: 7f8ca677c25a8087
---

## Statement

Let $T \subseteq H$ be an active cell and let $T' \supsetneq T$ be a Phantom Cluster on $A_{T'}$ ($g_{T'}^H \equiv 0$ on $A_{T'}$, so $g_T^H(x) = -g_S^H(x)$ on $A_{T'}$ where $S := T' \setminus T$). Assume the deep pieces of $S \subseteq H_{\mathrm{deep}}$ are $\varpi^3$-normalized ($c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$, $e_l \ge 1$). Then in addition to cases (a), (b), and (c) of [[S3164]](2):
1. **(Two-Step Deep Phantom Extensions $|T' \setminus T| = 2$):**
   Let $S = T' \setminus T = \{l'_1, l'_2\} \subseteq H_{\mathrm{deep}}$ with $e'_1 \ge e'_2 \ge 1$.
   - If $e'_1 > e'_2$, $|S_{\max}| = 1$ is odd, so $P_T^{\in \mu_4}|_{A_{T'}} \equiv P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ across $100\%$ of $A_{T'}$.
   - If $e'_1 = e'_2 = e' \ge 3$, then for every $x \in A_{T'}$ with $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) \in \{1, i, -i\}$ we have $v_\varpi(g_S^H(x)) \in \{2 - e', 1 - e'\} \subseteq (-\infty, -1]$, while for $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) = -1$ we have $g_S^H(x) = (c_{l'_1} - c_{l'_2})\tau_{l'_1}(x)$. Consequently:
     $$P_T^{\in \mu_4}\big|_{A_{T'}} \equiv 0 \quad \text{whenever } c_{l'_1} - c_{l'_2} \notin \mu_4, \qquad \text{and} \qquad P_T^{\in R^\times}\big|_{A_{T'}} \equiv 0 \quad \text{whenever } v_\varpi(c_{l'_1} - c_{l'_2}) \ne 0$$
     (in particular whenever $c_{l'_1} = c_{l'_2}$, whenever $l'_1, l'_2$ lie in the same connected component of $\widehat{\Gamma}_2^{\mathrm{deep}}$, or whenever $e' \ge 4$ and $r'_1 \equiv r'_2 \pmod{\varpi}$).
2. **(Three-Step Deep Phantom Extensions $|T' \setminus T| = 3$):**
   Let $S = T' \setminus T = \{l'_1, l'_2, l'_3\} \subseteq H_{\mathrm{deep}}$ with $e'_1 \ge e'_2 \ge e'_3 \ge 1$.
   - If $|S_{\max}| \in \{1, 3\}$, then $|S_{\max}|$ is odd, so $P_T^{\in \mu_4}|_{A_{T'}} \equiv P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ across $100\%$ of $A_{T'}$.
   - If $|S_{\max}| = 2$ ($e'_1 = e'_2 > e'_3 \ge 1$) with $e'_1 \ge 3$, $c_{l'_1} = c_{l'_2}$, and $e'_3 \ge 3$, then $P_T^{\in \mu_4}|_{A_{T'}} \equiv P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ across $100\%$ of $A_{T'}$.
3. **(Branch-A Valuation-Mismatch Exclusion on $\operatorname{supp}_{F_*(T,a)}(\hat{q}_{12})$):**
   For any cell $T$ with $|T_{\max}| = 2$ ($e_1 = e_2 > e_3 \ge \dots \ge e_m$, $e_1 \ge 3$), at every point $x \in \operatorname{supp}_{F_*(T,a)}(\hat{q}_{12}) = \{x \in F_*(T,a) : \hat{q}_{12}(x) = 1\}$, [[S3381]](1) gives $v_\varpi(g_T^H(x)) = 2 - e_1 \le -1$. Therefore, on any phantom subflat $A_{T'} \subsetneq A_T$ ($g_{T'}^H \equiv 0$ on $A_{T'}$), $\operatorname{supp}_{F_*(T,a)}(\hat{q}_{12}) \cap A_{T'} \subseteq \{x \in F_*(T,a) \cap A_{T'} : v_\varpi(g_{T' \setminus T}^H(x)) = 2 - e_1\}$, which is empty whenever $g_{T' \setminus T}^H \equiv 0$, whenever $\max_{l' \in T' \setminus T} e_{l'} \le e_1 - 3$, or whenever $|(T' \setminus T)_{\max}| \equiv 1 \pmod 2$ with $e_{\max}(T' \setminus T) \ne e_1 - 2$.

## Description

Extends Agent 44's phantom-subflat immunity theorem (`S3164(2)`) from single-step and odd-top-shell phantom supersets to 2-step and 3-step deep phantom extensions ($|T' \setminus T| \in \{2, 3\}$) with even top-shell size $|(T' \setminus T)_{\max}| = 2$, and establishes a valuation-mismatch exclusion rule for Branch A ($\hat{q}_{12}(x) = 1$, where $v_\varpi(g_T^H(x)) = 2 - e_1$).

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 5, Theorem 5.1) and verified exhaustively across $208$ 2-step and $1{,}728$ 3-step deep phantom extensions in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 5).
- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07): (2) counterexample $e'=(5,5,3)$, $c_3=\varpi^{-3}+1$, $\tau=(1,1,i)$ gives $g_S=i\in\mu_4$; (1) "in particular" clause false at $e'=4$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-07-report.md`, under this card.

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-07-report.md: false as sealed, Lemma 0 embeds the review's counterexamples in an exact decomposition; even bullet of (2) fails at gaps 1, 2, and (1) has two false items.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: already refuted; S3380 goes to S3987 across S3381-S3389 when S3380 is deprecated.
