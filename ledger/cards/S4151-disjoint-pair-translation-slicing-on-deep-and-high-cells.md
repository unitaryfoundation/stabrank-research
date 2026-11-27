---
id: S4151
aliases: [S4151]
kind: theorem
title: Disjoint-pair translation slicing on deep and high cells with outside-layer void cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0047, S2240, S2241, S2840, S2841, S4081, S4090, S4156]
assumes: []
concludes: []
related: [S2844, S2422, S3950, S3955, S3956, S3368]
proofs: [attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-51, attacks/round36-referee/referee-N12.md, attacks/round35-repair/W2-I-note.md#sec-3]
referees: [attacks/round36-referee/referee-N46.md]
superseded_by:
tags: [round36, Dicke, disjoint-pair-reflection, deep-cell-slicing, outside-layer-forcing]
lean:
statement_sha: 6186a1e5454949e2
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ with $k \ge 1$, fix $T_* \ge k$ and $e_{\mathrm{sh}} \ge 0$, let $L, H, U_{\le T_*}, H_{\mathrm{deep}}$ be as in `S2240`, and let $\emptyset \ne T \subseteq H$. Take one of:

- (D) $T \subseteq H_{\mathrm{deep}}$, $\Omega := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ with $C_T^{\mathrm{deep}} := A_T \setminus \bigcup_{l \in H_{\mathrm{deep}} \setminus T} A_l$, and $\mathcal{E} := L \cup (H_{\mathrm{deep}} \setminus T)$;
- (H) $\Omega := C_T^H \setminus U_{\le T_*}$ with $C_T^H := A_T \setminus \bigcup_{l \in H \setminus T} A_l$, and $\mathcal{E} := L \cup (H \setminus T)$.

Suppose $E_T := \Omega \cap \Lambda_k \ne \emptyset$, and let $F := \operatorname{aff}_{\mathbb{F}_2}(E_T)$, $d := \dim F$.

1. **(Dichotomy.)** Either:
   - **Case 1 (no disjoint pair).** Every $x_1, x_2 \in E_T$ have $\operatorname{supp}(x_1) \cap \operatorname{supp}(x_2) \ne \emptyset$. Then fixing any $x_1 \in E_T$ covers $E_T$ by the $k$ subflats $\{x \in F : x_i = 1\}$ ($i \in \operatorname{supp}(x_1)$), and $h_{E_T}(k) \le k D_{k-1}(d)$, $|E_T| \le k D_{k-1}(d)$.
   - **Case 2 (disjoint pair).** There are $x_1, x_2 \in E_T$ with disjoint supports. Let $u_{12} := x_1 + x_2 \in \operatorname{dir}(F) \cap \Lambda_{2k}$ and $E_T^{\mathrm{core}}(x_1, x_2) := \{x_3 \in E_T : \operatorname{supp}(x_3) \subseteq \operatorname{supp}(x_1) \sqcup \operatorname{supp}(x_2)\}$, of size at most $\binom{2k}{k}$. For every $x_3 \in E_T \setminus E_T^{\mathrm{core}}(x_1, x_2)$, $u_{12} + x_3 \in F \cap (\Lambda_{k+2} \cup \dots \cup \Lambda_{3k})$, and
     $$E_T \setminus E_T^{\mathrm{core}}(x_1, x_2) \subseteq \Big(u_{12} + \big((\Omega \cap F) \setminus \Lambda_k\big)\Big) \cup \bigcup_{l' \in \mathcal{E}} \Big(u_{12} + (A_{l'} \cap F)\Big),$$
     where every non-empty $A_{l'} \cap F$ ($l' \in \mathcal{E}$) has dimension at most $\min(\dim A_{l'},\, d - 2)$.
2. **(Outside-layer void cells.)** Suppose $\Omega \setminus \Lambda_k = \emptyset$. In Case 2 the first term of the display is empty, so $E_T \setminus E_T^{\mathrm{core}}(x_1, x_2)$ is covered by the translated flats $u_{12} + (A_{l'} \cap F)$, $l' \in \mathcal{E}$. In both cases the set $Y_{\mathrm{sf}}(E_T)$ of `S2841` satisfies
   $$Y_{\mathrm{sf}}(E_T) \subseteq F \setminus \Lambda_k \subseteq \bigcup_{l' \in \mathcal{E}} (A_{l'} \cap F), \qquad \sum_{l' \in \mathcal{E}} \big|A_{l'} \cap Y_{\mathrm{sf}}(E_T)\big| \ge \big|Y_{\mathrm{sf}}(E_T)\big|,$$
   and if moreover $|E_T| \ge f(k, 3) + 1$, then $|Y_{\mathrm{sf}}(E_T)| \ge \binom{|E_T|}{3} \big/ \big(M_{\mathrm{sf}}(k)\binom{f(k, 3) + 1}{3}\big)$, with $M_{\mathrm{sf}}(k) := \max_r M_{\mathrm{sf}}(k, r)$.
3. **(When the hypothesis of (2) holds.)** On branch (H), given $E_T \ne \emptyset$, one has $\Omega \setminus \Lambda_k = \emptyset$ for $T = \{l_1, l_2\}$ with $\max(e_1, e_2) \ge 3$ (`S2241`(3)), and for $T = \{l_1, l_2, l_3\}$ with $e_1 \ge e_2 \ge e_3$ and $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ for some $\zeta_{12} \in \mu_4$ whenever $e_1 - e_3 \ge 3$ or $e_3 \ge 3$ (`S4081`(2), (3)).

## Description

Successor of refuted S2844. What was wrong, from `attacks/round36-referee/referee-N12.md`.

- The sealed clause 2 drops $|E_T| \ge f(k, 3) + 1$ from the cubic bound. Counterexample: $k = 3$, $n = 6$, a cell with $|E_T| = 4$, $Y_{\mathrm{sf}} = \emptyset$ and positive right side. The hypothesis is restored.
- The sealed list of cells with $\Omega_T \setminus \Lambda_k = \emptyset$ cited S2422(2) backwards. It makes the in-layer part void, not the outside part, and is deleted. S2241 and S2402(3) say only that a cell cannot meet both sides, so those items now need $E_T \ne \emptyset$, which is assumed throughout. The citation S2241(2) is corrected to S2241(3). The item "1-cells" is deleted: deep 1-cells are empty off $U_{\le T_*}$ (S2240(2)).
- On the $C_T^H$ branch the sealed index set $L \cup (H_{\mathrm{deep}} \setminus T)$ omits high flats with $v_\varpi \ge 0$. Branch (H) uses $H \setminus T$, as S3950 does, and needs no restriction on $e_{\mathrm{sh}}$.

Proof. Case 1: pin a coordinate, delete it, and apply S4090(1); $h_{E_T}(k) \le |E_T|$. Case 2: $y = u_{12} + x_3$ lies in $F \subseteq A_T$ and has weight at least $k + 2$ (S2840(3)), so $y \in (\Omega \cap F) \setminus \Lambda_k$ or $y \in A_{l'} \cap F$ with $l' \in \mathcal{E}$; the dimension bound is S4156(2) with $\mathcal{I} = \mathcal{E}$. Clause 2: $Y_{\mathrm{sf}}(E_T) \subseteq F \setminus \Lambda_k$ by S2841(1), and $F \setminus \Omega = \bigcup_{l' \in \mathcal{E}} (A_{l'} \cap F)$; the size bound is S2841(3). Clause 3 is the "in particular" of S2241(3) and the contrapositives of S4081(2), (3).

`uses`: S0001, S2140, S2401 are never invoked; S2422 goes with the deleted item; S0047 supplies $h_E(k)$; S2402 and S2420 are replaced by their successors S4081 and S4090.

## Evidence

Route 28 Theorem 5.1. The (H) branch argument: `attacks/round35-repair/W2-I-note.md`, section 3. Counterexample and clauses that stand: `attacks/round36-referee/referee-N12.md`.

## History

- 2026-10-30 created in round 36 by agent Z8 as the successor of S2844.
- 2026-10-30 Created as successor of S2844: cubic bound needs $|E_T|\ge f(k,3)+1$, S2422(2) dropped, high branch index set corrected; attacks/round36-referee/Z8-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N46.md`): Minor. Clauses 1, 2 hold on both branches. Clause 3 uses $e_j$ undefined in the sealed text and needs $c_{l_j}\ne0$ on 3-cells, as S4081 assumes. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
