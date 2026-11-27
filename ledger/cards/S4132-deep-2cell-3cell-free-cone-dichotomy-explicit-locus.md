---
id: S4132
aliases: [S4132]
kind: theorem
title: Deep 2-cell and 3-cell free-cone dichotomy on Q_0(A_T) with explicit congruence locus
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2240, S2242, S2400, S2560, S2740, S4130]
assumes: []
concludes: []
related: [S2744, S2401, S2403, S2566, S2568, S2741]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round36-referee/referee-N08.md, attacks/round36-referee/Z6-note.md]
referees: [attacks/round37-referee/referee-R33.md]
superseded_by:
tags: [round36, Dicke, deep-2-cell, deep-3-cell, free-cone-dichotomy, reed-muller, kraft-sum-rule]
lean:
statement_sha: 7d07c2d6c3f1a55c
---

## Statement

In the setting of [[S2400]], put $C_T^{\mathrm{deep}} := A_T \setminus \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} A_{l'}$ and $g_T^{\mathrm{deep}} := \sum_{l \in T} c_l \tau_l$ on $A_T$. Let $T \subseteq H_{\mathrm{deep}}$ satisfy $0 \in A_T$ and $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, write $e_j := -v_\varpi(c_{l_j})$, and assume either $T = \{l_1, l_2\}$ with $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$, or $T = \{l_1, l_2, l_3\}$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 2$. On $\mathcal{Q}_0(A_T) := \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$, $s_0 := s_0(A_T)$, put
$$Z_T^{\mathrm{mod}} := \big\{y \in \mathcal{Q}_0(A_T) : g_T^{\mathrm{deep}}(y) \in \varpi^{3 - e_1} R\big\}.$$
Then $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \mathcal{Q}_0(A_T) \subseteq Z_T^{\mathrm{mod}}$, and $Z_T^{\mathrm{mod}}$ is the common zero locus of $r \le 2$ polynomials $P_{T,1}, \dots, P_{T,r} : \mathcal{Q}_0(A_T) \to \mathbb{F}_2$ of degree at most $2$. Moreover:

1. **(Phase-locked branch):** The following are equivalent: $Z_T^{\mathrm{mod}} = \mathcal{Q}_0(A_T)$; every $P_{T,j} \equiv 0$ on $\mathcal{Q}_0(A_T)$; $\mathcal{Q}_0(A_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) \subseteq Z_T^{\mathrm{mod}}$. In that case:
   - if $|T| = 2$ and $\zeta_{12}$ is as in [[S2242]](2), then $\bar{\tau}_{l_1}\tau_{l_2} \equiv \zeta_{12}$ on $\mathcal{Q}_0(A_T)$ and $(c_{l_1}\tau_{l_1} + c_{l_2}\tau_{l_2})|_{\mathcal{Q}_0(A_T)} = (c_{l_1} + c_{l_2}\zeta_{12})\tau_{l_1}|_{\mathcal{Q}_0(A_T)}$ with $v_\varpi(c_{l_1} + c_{l_2}\zeta_{12}) \ge -e_{\mathrm{sh}}$;
   - if $|T| = 3$, then $g_T^{\mathrm{deep}}|_{\mathcal{Q}_0(A_T)}$ takes values in $\varpi^{3 - e_1} R$.

2. **(Protrusion and Kraft branch):** If $Z_T^{\mathrm{mod}} \subsetneq \mathcal{Q}_0(A_T)$, some $P_T \in \{P_{T,j}\}$ is non-zero on $\mathcal{Q}_0(A_T)$, and:
   - $|\mathcal{Q}_0(A_T) \setminus Z_T^{\mathrm{mod}}| \ge |\mathrm{supp}(P_T)| \ge \frac{1}{4} 2^{s_0}$, and every point of $\mathcal{Q}_0(A_T) \setminus Z_T^{\mathrm{mod}}$ lies in $U_{\le T_*} \cup \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (\mathcal{Q}_0(A_T) \cap A_{l'})$;
   - if $(C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \mathcal{Q}_0(A_T) \ne \emptyset$, then $c_0(T; l') := \operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'}) \ge 1$ for all $l' \in H_{\mathrm{deep}} \setminus T$, and with $2^{-c_0(T; l')} := 0$ on empty intersections,
     $$\sum_{l' \in H_{\mathrm{deep}} \setminus T} 2^{-c_0(T; l')} \ge \frac{1}{4} - |L| \cdot 2^{T_* - s_0},$$
     forcing $\min_{l' \in H_{\mathrm{deep}} \setminus T} c_0(T; l') \le \lceil \log_2(|H_{\mathrm{deep}}| - |T|) \rceil + 3$ whenever $s_0 \ge T_* + \lceil \log_2(8|L|) \rceil$;
   - $\mathrm{supp}(P_T) \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2) \ne \emptyset$, forcing a point of weight $\le 2$ of $\mathcal{Q}_0(A_T)$ into $U_{\le T_*} \cup \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} (\mathcal{Q}_0(A_T) \cap A_{l'})$.

## Description

Successor of S2744. Its false clause, "or at $k = 5$, $\mathcal{Q}_0(A_T) \cap (\Lambda_1 \cup \Lambda_2) \subseteq Z_T^{\mathrm{mod}}$", is dropped: a quadric can vanish on $\Lambda_1 \cup \Lambda_2$ with $P(0) = 1$, and N08 gives an explicit decomposition on $\mathbb{F}_2^6$ at $k = 5$. Everything else stands.

S2744 defines $Z_T^{\mathrm{mod}}$ only in its route. Here it has one uniform definition, which gives the route's atoms $Q_{12}(\zeta_{12})$, $Q_{12}(-\zeta_{12})$ and, at gap $\delta = 1$, one linear and one quadratic equation. S2401 is no longer a dependency, so this card avoids the false second bullet of S2401(4) (N01): `attacks/round36-referee/Z6-note.md` computes all regimes directly from the $\varpi^3$ congruence.

Proof. Containment and cut-out: Z6 note. Clause 1: degree-$\le 2$ polynomials are determined by their values on weights $\le 2$; at $|T| = 2$ a cell point gives $c_{l_1} + c_{l_2}\zeta_{12} \in \varpi^{-e_{\mathrm{sh}}} R$ by S2242(2) and S2240(1), wherever that point lies; at $|T| = 3$ the claim is the definition. Clause 2: Reed-Muller distance; a point off $Z_T^{\mathrm{mod}}$ is off $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$; divide by $2^{s_0}$; average.

$\mathcal{Q}_0(A_T) \subseteq A_T$ follows from S2560(1), so S2568 is not needed. S2403, S2562, S2566, S2741 are never invoked (N08).

## Evidence

- `attacks/round31-argon/23-lower-weight-shells-pinning.md`, Theorem 5.1.
- `attacks/round36-referee/referee-N08.md`, sections 2 and 4 (S2744).
- `attacks/round36-referee/Z6-note.md`.

## History

- 2026-10-30 created in round 36 by agent Z6, successor of S2744.
- 2026-10-30 Successor of S2744, false k=5 equivalence dropped, explicit locus, no dependence on S2401; attacks/round36-referee/Z6-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R33.md`): Correct. All four $\varpi^3$ regimes recomputed, including $c$ at gap 1. Containment, Möbius on weights $\le2$, Reed-Muller, Kraft and the forcing bound all check. $s_0\le1$ and empty intersections are harmless. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
