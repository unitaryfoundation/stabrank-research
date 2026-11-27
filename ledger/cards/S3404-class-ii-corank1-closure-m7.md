---
id: S3404
title: "Class II Corank-1 Closure Theorem at M = 7 via varpi^1 Bonus and L1 <= 14 Bound"
kind: theorem
status: refereed
referees: [attacks/round38-prove/referee-Q13.md]
priority: archived
tags: [single-flat-log-law, mod-2-fibres, corank-1, class-ii, M7]
uses: [S2462, S3401, S3403, S0100, S3789]
related: [S1908, S2107, S0100, S4381, S4383]
proofs: [attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md, attacks/round38-prove/P07-note.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: a95335a78f2847d9
---

## Statement

Let $V = \mathrm{span}_{\mathbb{Q}(i)}(\tau_1, \dots, \tau_7)$ have $\rho_{\max} = \rho_0 = 6$ with primitive integer nullvector $w_0 \in \mathbb{Z}^7$ belonging to one of the 9 realisable Class II profiles (`(0,1,1,1,1,1,3)`, `(0,1,1,1,2,2,3)`, `(1,1,1,1,1,2,3)`, `(1,1,1,1,2,2,2)`, `(1,1,1,1,2,2,4)`, `(1,1,1,1,2,3,3)`, `(1,1,1,2,2,2,3)`, `(1,1,1,2,2,3,4)`, `(1,1,2,2,2,3,3)`). Then:

1. By `S3401` and `S3403`, $\epsilon_0 = 1$ ($2 c' \in R^7 \iff \varpi^2 c' \in R^7$), and for all $x \in A$ and all $a \in W, y, y' \in K$:
   $$\varpi^1 \alpha S(x) \in R \qquad \text{and} \qquad \alpha\bigl(S(x_a + y) - S(x_a + y')\bigr) \in R.$$
2. Whenever either (a) there exists $x_* \in A$ with $0 \ne S(x_*)$ and $v_\varpi(S(x_*)) \le 5$, or (b) there exists $a \in W$ and $y, y' \in K$ with $0 \ne S(x_a + y) - S(x_a + y')$ and $v_\varpi(S(x_a + y) - S(x_a + y')) \le 6$, we obtain $\varpi^6 \alpha \in R$, hence $\varpi^6 c \in R^7$ and $a_{\max}(V) \le e_B(V) \le 6$.
3. Because $L^1(w_0) \le 14 < 16$ across all 9 realisable Class II profiles, $|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le 14$, so $16 \nmid S(x)$ for all $S(x) \ne 0$, and conditions (a)–(b) fail only if $S(x) \in \{0, \pm 8, \pm 8i\}$ for all $x \in A$ and $8\varpi \mid (S(x_a + y) - S(x_a + y'))$ on every fibre $F_a$.
4. In particular, for profile `(0,1,1,1,1,1,3)` ($L^1(w_0) = 8$), $a_{\max}(V) \le 6$ holds **unconditionally**: if $S(x) \in \{0, \pm 8, \pm 8i\}$ for all $x \in A$, then $\psi := \frac{1}{8} S$ is supported on the codimension-3 phase-alignment subflat $F_*$ where all 6 active states align, so $\psi = \pm \mathbf{1}_{F_*} \tau_{l_1} \in S(V)$ and $\varpi^1(8\alpha) \in R$, giving $\varpi^6 t = \varpi^4(2t') + \varpi^5(8\alpha)\psi \in L_S(V)$.

## Proof Sketch

Immediate from `S3401` ($\epsilon_0 = 1$), `S3403` ($\varpi^1 \alpha S(x) \in R$, $\alpha(S(x_a+y) - S(x_a+y')) \in R$, and $|\mathrm{Re}(S(x))| + |\mathrm{Im}(S(x))| \le L^1(w_0) \le 14$), and `S2904(1)` for the $L^1 = 8$ alignment subflat. See Theorem 5.1 of `attacks/round32-krypton/08-single-flat-l1-m7-m8-corank1-weight6-completion.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 08, Agent 08): verdict Gap: (4) "equal-phase locus is a subflat by S2904(1)": S2904(1) says nothing of the kind; loci are quadrics in general
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q13.md`): Minor. Clauses 1-3 follow from S3401(3),(4), S3403. Clause 4 is vacuous: S3789 excludes the profile. Six of the nine listed profiles are empty, so "realisable" is a false label on a hypothesis. |
- 2026-10-31 attacks/round38-prove/P07-report.md: clauses 1-3 direct from S3401, S3403; clause 4 vacuous, S3789 excludes the profile. The label realisable is wrong for six of the nine listed profiles.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
