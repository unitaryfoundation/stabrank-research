---
id: S2963
aliases: [S2963]
kind: theorem
title: "Point-anchored hyperplane slicing and k-independent unpunctured subflat obstruction inside E_ker^(0)(x_0)"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2303, S2620, S2760, S2761, S2780, S2781, S2782, S2960, S3805, S3806, S3854]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2962, S2964, S2965, S4141]
proofs: [attacks/round31-argon/34-singleton-pinning-downward-cascade.md]
referees: [attacks/round35-repair/referee-R10.md]
tags: [Dicke, point-anchored-slicing, singleton-pinning, zero-support-kernel, kraft-inequality, column-splitting]
statement_sha: 3a071e449613f005
---

## Statement

In the setting of `S2961`, let $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, let $E_0 := E_{\ker}^{(0)}(x_0) \subseteq A_T$ have dimension $d_0 = \dim E_0$, and define the $k$-independent zero-support dimension thresholds
$$d_{\mathrm{SL-RM}}^{(0)}(T) := \lfloor b^*(T, E_0) \rfloor + 1 \le \lfloor b^*(|T|) \rfloor + 1, \qquad d^{+,(0)}_{\mathrm{SL-RM}}(T) := \lfloor b^*(T, E_0) \rfloor + 2 \le \lfloor b^*(|T|) \rfloor + 2$$
(so $d_{\mathrm{SL-RM}}^{(0)} = 1, 3, 7, 10$ and $d^{+,(0)}_{\mathrm{SL-RM}} = 2, 4, 8, 11$ at $|T| = 1, 2, 3, 4$ for every $k \ge 1$). Partition $\{l' \in \mathrm{Ref}_H(A_T, x_0) : B_{l'}^{(0)} := E_0 \cap A_{l'} \ne \emptyset\} = S_{\mathrm{low}}^{(0)} \sqcup S_{\mathrm{high}}^{(0)}$, and let
$$F_0 := \bigcap_{l' \in S_{\mathrm{low}}^{(0)}} H_{l'}^{(0)}(x_0) \subseteq E_0 \qquad \Big(x_0 \in F_0,\quad r_{\mathrm{low}}^{(0)} := \mathrm{codim}_{E_0}(F_0) \le |S_{\mathrm{low}}^{(0)}|,\quad d'_0 := \dim F_0 = d_0 - r_{\mathrm{low}}^{(0)}\Big)$$
be a point-anchored hyperplane slice (`S2483`) inside $E_0$ avoiding $\bigcup_{l' \in S_{\mathrm{low}}^{(0)}} B_{l'}^{(0)}$. Then:

1. **($k$-Independent Unpunctured Subflat Impossibility and Point-Anchored Kraft Bound on $F_0$):** Every affine subflat $W \subseteq E_0$ containing $x_0$ satisfies $W \cap \Lambda_k = \{x_0\}$ ($|W \cap \Lambda_k| = 1$). Consequently, no affine subflat $W \subseteq E_0 \cap (C_T^H \setminus U_{\le T_*})$ of dimension $\dim W \ge d_{\mathrm{SL-RM}}^{(0)}(T) = \lfloor b^*(T, E_0) \rfloor + 1$ can contain $x_0$. Whenever $d'_0 = \dim F_0 \ge d^{+,(0)}_{\mathrm{SL-RM}}(T) = \lfloor b^*(T, E_0) \rfloor + 2$:
   $$\sum_{l' \in S_{\mathrm{high}}^{(0)} \cup L : B_{l'}^{(0)} \cap F_0 \ne \emptyset} 2^{-\mathrm{codim}_{F_0}(B_{l'}^{(0)} \cap F_0)} \ge \frac{\big|F_0 \cap \big(\bigcup_{l' \in S_{\mathrm{high}}^{(0)}} B_{l'}^{(0)} \cup U_{\le T_*}\big)\big|}{|F_0|} \ge 2^{-b^*(T, E_0)} - 2^{-d'_0} \ge 2^{-b^*(T, E_0) - 1}.$$

2. **(Forced Low-Codimension Kernel-Refining Cut Rank $r_{\mathrm{low}}^{(0)}(T, c_*) \ge k_0 + 1$):** For any integer $k_0 \ge 0$ and codimension cutoff $c_* := \lceil b^*(T, E_0) \rceil + k_0 + \lceil \log_2(2|\mathrm{Ref}_H(A_T, x_0)| + 1) \rceil + 1$ with $S_{\mathrm{low}}^{(0)}(T, c_*) := \{l' \in \mathrm{Ref}_H(A_T, x_0) : 1 \le c_{E_0}(A_{l'}) \le c_*\}$, if
   $$\dim E_{\ker}^{(0)}(x_0) \ge T_* + \lceil b^*(T, E_0) \rceil + k_0 + \lceil \log_2(2|L| + 1) \rceil + 2,$$
   then every point-anchored slice $F_0 = \bigcap_{l' \in S_{\mathrm{low}}^{(0)}(T, c_*)} H_{l'}^{(0)}(x_0) \subseteq E_0$ satisfies $|S_{\mathrm{low}}^{(0)}(T, c_*)| \ge r_{\mathrm{low}}^{(0)}(T, c_*) = \mathrm{codim}_{E_0}(F_0) \ge k_0 + 1$.

3. **(Simultaneous Multi-Split Intersection Forcing by Codimension-1 Punctures of $E_0$):** Let $S_1^{(0)}(T) := \{l' \in \mathrm{Ref}_H(A_T, x_0) : c_{E_0}(A_{l'}) = 1\}$ be the codimension-1 punctures of $E_0$, and let $s_1^{(0)}(T) := \dim_{\mathbb{F}_2}\mathrm{span}\{d\alpha_{l'} : l' \in S_1^{(0)}(T)\}$ be their functional rank on $E_0$. Then for any $1 \le s \le s_1^{(0)}(T)$ and any $l'_1, \dots, l'_s \in S_1^{(0)}(T)$ with linearly independent differentials on $E_0$, the simultaneous intersection
   $$E_0 \cap A_{T \cup \{l'_1, \dots, l'_s\}} = \bigcap_{i=1}^s \big(E_0 \cap A_{l'_i}\big) \subseteq \big(E_0 \cap \mathrm{Ov}_{|T|+s}(H)\big) \setminus \Lambda_k$$
   is a non-empty affine subflat of $E_0$ of exact dimension $d_0 - s$ that is $100\%$ disjoint from $\Lambda_k$ and satisfies $|\mathcal{V}_{\mathrm{nz}}(A_{T \cup \{l'_1, \dots, l'_s\}})| \ge |\mathcal{V}_{\mathrm{nz}}(A_T)| + s$.

## Description

Applies Point-Anchored Hyperplane Elimination (`S2483`) and the Hybrid Sinha-Lovitz / Reed-Muller Obstruction (`S2782`, `S2784`) directly inside the upward zero-support kernel subflat $E_0 = E_{\ker}^{(0)}(x_0)$. Because every affine subflat $F_0 \subseteq E_0$ through $x_0$ meets $\Lambda_k$ in the singleton $\{x_0\}$, the binomial term $D_k(\dim F_0)$ of `S2782` is replaced by $1$, collapsing the unpunctured subflat threshold from $d_{\mathrm{SL-RM}}(T, k)$ to the $k$-independent constant $\lfloor b^*(T, E_0) \rfloor + 1$.

## Evidence

Proved in `attacks/round31-argon/34-singleton-pinning-downward-cascade.md` (Section 4, Theorem 4.1) and verified in `scripts/r31_34_singleton_pinning_cascade_check.py`.

## History

- 2026-10-22: Created and proved in Round 31 Wave 3 by Agent 34.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R10.md`): Minor. All three clauses check. $b^*(T,W)\le b^*(T,E_0)$ is unargued; repaired by restricting degree. Needs only S2961(1); same re-pointing. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: same use as S2782, inside $E_0$.
- 2026-10-30 attacks/round35-repair/W2-D-report.md: S2961 re-pointed to S3854; needs clause 1 only.
- 2026-10-30 Route 34 cites S2545 only inside the S2961 proof; the support bound here comes through S3854. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 attacks/round36-referee/Z7-report.md: route 34 section 4 reruns the hyperplane argument inside $E_0$ and never cites S2784; S2784 appears only in the Description.
- 2026-10-31 Route 34 never cites S2341; the support bound comes through S3854, S2781, S2782; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
