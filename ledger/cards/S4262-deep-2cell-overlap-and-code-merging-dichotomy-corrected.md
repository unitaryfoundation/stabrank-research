---
id: S4262
aliases: [S4262]
kind: theorem
title: Deep 2-cell quantum overlap bound and code-merging dichotomy on H_deep, with the density hypothesis on the low flats
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S2240, S2242, S4261]
assumes: []
concludes: []
related: [S2341, S2142, S2241, S2342, S2781, S2682, S4123]
proofs: [attacks/round31-argon/03-dicke-code-merging-multiplicity.md, attacks/round36-referee/referee-N52.md]
referees: [attacks/round36-referee/referee-N117.md]
superseded_by:
tags: [deep-cells, code-merging, overlap-dichotomy, quadratic-phase, H-deep, successor, round36]
lean:
statement_sha: 3c21db231317aa49
---

## Statement

In the setup of [[S2240]], put $e_l := -v_\varpi(c_l)$ and $m := |H_{\mathrm{deep}}|$, and for $T \subseteq H_{\mathrm{deep}}$ put $C_T^{\mathrm{deep}} := \bigcap_{l \in T} A_l \setminus \bigcup_{l'' \in H_{\mathrm{deep}} \setminus T} A_{l''}$. Write the pieces as in [[S4261]](2), with normalized states $|s_l\rangle$, forms $\widetilde{B}_{\tau_l}$ and projectors $P_l = |s_l\rangle\langle s_l|$. For $l \ne l'$ with $A_l \cap A_{l'} \ne \emptyset$, let $W_{ll'}$ be the direction of $A_l \cap A_{l'}$, and put $c(l,l') := \mathrm{codim}_{A_l}(A_l \cap A_{l'})$, $r_{ll'} := \operatorname{rank}_{\mathbb{F}_2}((\widetilde{B}_{\tau_l} - \widetilde{B}_{\tau_{l'}})|_{W_{ll'} \times W_{ll'}})$, and $Q_{ll'}(\zeta) := \{x \in A_l \cap A_{l'} : \bar{\tau}_l(x)\tau_{l'}(x) = \zeta\}$ for $\zeta \in \mu_4$.

1. **(Atom density)** Let $l \ne l'$ be any two pieces, deep or not, let $F \subseteq A_l \cap A_{l'}$ be a non-empty affine flat with direction $W_F$, and let $r_F$ be the rank of $\widetilde{B}_{\tau_l} - \widetilde{B}_{\tau_{l'}}$ on $W_F \times W_F$. If $\bar{\tau}_l\tau_{l'}$ is non-constant on $F$, then for every $\zeta \in \mu_4$ the set $Q := \{x \in F : \bar{\tau}_l(x)\tau_{l'}(x) = \zeta\}$ satisfies
   $$\frac{|Q|}{|F|} \le \frac{1}{2} + \frac{1}{2} 2^{-r_F/2} \qquad \text{and} \qquad |Q| \le \frac{3}{4}|F|.$$
   At $F = A_l \cap A_{l'}$ one has $Q = Q_{ll'}(\zeta)$ and $r_F = r_{ll'}$.

2. **(Lower bound on quantum overlap from deep 2-cell mass)** Let $l \ne l' \in H_{\mathrm{deep}}$ with $A_l \cap A_{l'} \ne \emptyset$ and $\max(e_l, e_{l'}) \ge e_{\mathrm{sh}} + 3$, and put $\alpha_{ll'} := |C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}| / |A_l \cap A_{l'}|$. Then $C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is contained in a single atom $Q_{ll'}(\zeta_*)$, and
   $$\|P_l P_{l'}\|_{\mathrm{op}} = |\langle s_l | s_{l'} \rangle| \ge 2^{-(c(l,l') + c(l',l))/2}\,(2\alpha_{ll'} - 1).$$
   Moreover:
   - If $\alpha_{ll'} > \frac{1}{2}$, then $\langle s_l | s_{l'} \rangle \ne 0$, $\dim \mathcal{C}(s_l, s_{l'}) = 2^{c(l,l') + c(l',l) + r_{ll'}}$, and $r_{ll'} \le 2\log_2(1/(2\alpha_{ll'} - 1))$.
   - If $\alpha_{ll'} > \frac{3}{4}$, then $r_{ll'} = 0$, $\bar{\tau}_l\tau_{l'} \equiv \zeta_*$ is constant on all of $A_l \cap A_{l'}$, and $\dim \mathcal{C}(s_l, s_{l'}) = 2^{c(l,l') + c(l',l)}$.

3. **(Multiplicity-2 vs. Multiplicity-3 Code-Merging Dichotomy)** Assume $m \ge 2$, and let $l \in H_{\mathrm{deep}}$ have $e_l \ge e_{\mathrm{sh}} + 3$ and
   $$|A_l \cap U_{\le T_*}| \le \frac{1}{16} 2^{\dim A_l},$$
   which holds in particular if $16|L|2^{T_*} \le 2^{\dim A_l}$. Let $\kappa := \lceil \log_2(m-1) \rceil$. Then at least one of the following holds:
   - **(a) Coherent code-merging partner:** There exists $l' \in H_{\mathrm{deep}} \setminus \{l\}$ with $A_l \cap A_{l'} \ne \emptyset$ such that $c(l,l') \le \kappa + 1$, $r_{ll'} = 0$, $\bar{\tau}_l\tau_{l'}$ is constant on $A_l \cap A_{l'}$, and $|\langle s_l | s_{l'} \rangle| = 2^{-(c(l,l') + c(l',l))/2} > 0$.
   - **(b) Dense triple intersection:** There exist $l' \ne l''$ in $H_{\mathrm{deep}} \setminus \{l\}$ such that $c(l,l') \le \kappa + 1$ and $A_l \cap A_{l'} \cap A_{l''}$ is non-empty of codimension $\mathrm{codim}_{A_l}(A_l \cap A_{l'} \cap A_{l''}) \le 2\kappa + 4$.

## Description

Successor of S2341, which is Wrong in two places (`attacks/round36-referee/referee-N52.md`).

**Part 3.** The root assumed only $\dim A_l > T_* + 2$. Its count $|A_l \cap U_{\le T_*}| \le 2^{T_*}$ covers one flat, but $U_{\le T_*}$ is a union of $|L|$ flats, and the route's hypothesis on $|L|$ was dropped. Counterexample: $k = 1$, $n = 5$, $T_* = 1$, $e_{\mathrm{sh}} = 0$, deep pieces $\varpi^{-3}\mathbf{1}_{\{x_1 = j\}}$ for $j = 0, 1$, and all 32 point pieces. Then $U_{\le T_*} = \mathbb{F}_2^5$; (a) needs a non-zero overlap, but the flats are disjoint; (b) needs two partners. Here the hypothesis is the density bound, with (a), (b), $\kappa$ unchanged. The route's own constant $\frac18$ does not survive: in its subcase $S_3 < \frac18$ the off-atom points may all lie in $U_{\le T_*}$, and neither its mass claim nor its triple follows. The mass claim of route Branch 2 is not kept.

**Part 2.** The root's strict $r_{ll'} < 2\log_2(\cdot)$ fails at $\alpha_{ll'} = 1$, $r_{ll'} = 0$ (N52 gives a decomposition). It is now $\le$. Pairs with $A_l \cap A_{l'} = \emptyset$ are excluded, since $c(l,l')$ is undefined there.

**Part 1** was stated for deep pieces on $A_l \cap A_{l'}$ but is used on subflats ([[S2781]], [[S4123]], [[S4140]]; flagged by N07, N10). The proof uses neither, so the clause is stated on any flat $F$.

Proof. Clause 1: route 03 Theorem 2.1(1) for the pieces $\tau_l\mathbf{1}_F$, $\tau_{l'}\mathbf{1}_F$, with [[S4261]](2) for the modulus $|\mathbb{E}_F\,\bar{\tau}_l\tau_{l'}| \in \{0, 2^{-r_F/2}\}$. Clause 2: S2242(1),(2) for the atom; the triangle inequality on $A_l \cap A_{l'}$; the thresholds follow from clause 1 and S4261(2).

Clause 3, N52 notes, in fractions of $|A_l|$. Suppose (a) and (b) fail, and put $U := U_{\le T_*}$, $A_{ll'} := A_l \cap A_{l'}$, $B_0 := \{l' : A_{ll'} \ne \emptyset,\ c(l,l') \le \kappa + 1\}$. S2240(2) gives $\sum_{l'} |A_{ll'}| \ge \frac{15}{16}$. Partners outside $B_0$ carry at most $(m-1)2^{-\kappa-2} \le \frac14$, so $B_0$ carries at least $\frac{11}{16}$. Since (a) fails, each $l' \in B_0$ has non-constant ratio, so by clauses 1 and 2 at least $\frac14$ of $A_{ll'}$ lies off $C_{\{l,l'\}}^{\mathrm{deep}} \setminus U$, hence in $U$ or in a third deep flat. Since (b) fails, each triple has size less than $2^{-2\kappa-4}$, so at most $2^{-2\kappa-5}$; with $|A_{ll'}| \ge 2^{-\kappa-1}$ the third flats cover at most $(m-2)2^{-\kappa-4} \le \frac{1}{16}$ of $A_{ll'}$. So $|A_{ll'} \cap U| \ge \frac{3}{16}|A_{ll'}|$, and summing over $B_0$ gives at least $\frac{33}{256}$. Bonferroni gives at most $\frac{1}{16} + \binom{m-1}{2}2^{-2\kappa-5} \le \frac{20}{256}$. Contradiction.

`uses`: S2241 was cited for the 1-cell covering, which is S2240(2); S2142 was setup only. Both are removed, and the Gauss-sum modulus is [[S4261]](2), not S2240.

## Evidence

- `attacks/round31-argon/03-dicke-code-merging-multiplicity.md`, Section 2, Theorem 2.1, parts (1), (2).
- `attacks/round36-referee/referee-N52.md`, section 2 and the notes on S2341: both counterexamples and the proof of clause 3.

## History

- 2026-10-31 created in round 36 by agent Y10 as the successor of S2341 (`attacks/round36-referee/Y10-report.md`).
- 2026-10-31 Created in round 36 by agent Y10 as the successor of S2341; see attacks/round36-referee/Y10-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N117.md`): Correct. Clause 1 case analysis on $r_F$ holds; clause 2 from S2242(1),(2), so `max` is safe; clause 3 contradiction recomputed: $\frac{33}{256}$ against $\frac{20}{256}$. |
