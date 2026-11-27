---
id: S3405
title: "Class III Corank-1 Closure Theorem at M = 7 via Intra-Fibre varpi^2 Bonus and L1 in {6, 8}"
kind: theorem
status: refereed
referees: [attacks/round38-prove/referee-Q13.md]
priority: archived
tags: [single-flat-log-law, mod-2-fibres, corank-1, class-iii, M7]
uses: [S2462, S3403, S0100, S3791, S3401]
related: [S1908, S2107, S0100, S4381, S4382]
proofs: [attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md, attacks/round38-prove/P07-note.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: db5c9cf066b6c53c
---

## Statement

Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_7)$ have $\rho_{\max} = \rho_0 = 6$ with primitive integer nullvector $w_0 \in \mathbb{Z}^7$ belonging to one of the 4 Class III profiles (`(0,0,1,1,1,1,2)`, `(0,1,1,1,1,1,1)`, `(0,1,1,1,1,2,2)`, `(1,1,1,1,1,1,2)`). Then:

1. **(Universal $\epsilon_0 \le 2$ Bound):** Across all rank-6 subsets $Q_0 \subseteq Q_{w_0}$, the $6$-column submatrix $A_6$ obtained by deleting a unit coordinate $l_*$ with $|(w_0)_{l_*}| = 1$ satisfies $\mathrm{snf}_2(A_6) \in \{(0,1,1,1,1,1), (0,1,1,1,1,2)\}$, so $4 c' \in R^7 \iff \varpi^4 c' \in R^7$ ($\epsilon_0 \le 2$).
2. **(Unconditional Closure of $\epsilon_0 = 1$ across All 4 Class III Profiles):** Whenever $\mathrm{snf}_2(A_6) = (0,1,1,1,1,1)$ ($\epsilon_0 = 1$), $a_{\max}(V) \le 6$ holds **unconditionally** for all 4 Class III profiles:
   - For `(0,0,1,1,1,1,2)` and `(0,1,1,1,1,1,1)` ($L^1(w_0) = 6$), $|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le 6 < 8$ forces $v_\varpi(S(x_*)) \le 4$ at every $x_* \in A$ with $S(x_*) \ne 0$, so $\varpi^1 \alpha S(x_*) \in R \implies \varpi^5 \alpha \in R \subset \varpi^6 R \implies \varpi^6 c \in R^7$.
   - For `(0,1,1,1,1,2,2)` and `(1,1,1,1,1,1,2)` ($L^1(w_0) = 8$), either $\min_{x:S(x)\ne 0} v_\varpi(S(x)) \le 5$ (giving $\varpi^6 c \in R^7$) or $S(x) \in \{0, \pm 8, \pm 8i\}$ for all $x \in A$, where $\psi = \frac{1}{8} S = \pm \mathbf{1}_{F_*} \tau_{l_1} \in S(V)$ on the alignment subflat $F_*$, giving $\varpi^6 t \in L_S(V)$.
3. **(Cross-Fibre and Intra-Fibre Congruence Closure at $\epsilon_0 = 2$):** When $\mathrm{snf}_2(A_6) = (0,1,1,1,1,2)$ ($\epsilon_0 = 2$), `S3403` yields for all $x \in A$ and all $a \in W, y, y' \in K$:
   $$\varpi^3 \alpha S(x) \in R \qquad \text{and} \qquad \varpi^2 \alpha\bigl(S(x_a + y) - S(x_a + y')\bigr) \in R.$$
   Consequently, $\varpi^6 \alpha \in R$ (and hence $\varpi^6 c \in R^7$, $a_{\max}(V) \le 6$) holds whenever either:
   - **(a)** there exists $x_* \in A$ with $0 \ne S(x_*)$ and $v_\varpi(S(x_*)) \le 3$, OR
   - **(b)** there exists $a \in W$ and $y, y' \in K$ with $0 \ne S(x_a + y) - S(x_a + y')$ and $v_\varpi(S(x_a + y) - S(x_a + y')) \le 4$ (in particular, whenever any fibre $F_a$ takes both $0$ and a value in $\{\pm 4, \pm 4i\}$).

## Proof Sketch

(1) is verified exhaustively in Section 3 of `scripts/r32_08_corank1_m7_m8_check.py`. (2) follows from `S3403(3)` ($|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le L^1(w_0)$ rules out $\pm 4 \pm 4i$ when $L^1 = 6$) and `S3404(4)`. (3) follows immediately from `S3403(1)–(2)`. See Theorem 5.2 of `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 08, Agent 08): verdict Gap: $L^1=6$ bullet new and correct; $L^1=8$ inherits S3404(4); (1) one sign class only
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q13.md`): Minor. Lemmas 4.1, 4.2, 4.3 and all clauses check. Two slips: printed $R\subset\varpi^6R$ means $\varpi^5\alpha\in R\Rightarrow\varpi^6\alpha\in R$, and $A_6$ in clause 2 must have rows taken on $K$. |
- 2026-10-31 attacks/round38-prove/P07-report.md: clause 1 by a hand bound $k\le3$; clause 2 needs the alignment locus flat, proved for $(0,1,1,1,1,2,2)$, and it is empty for $(1,1,1,1,1,1,2)$; clause 3 direct.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
