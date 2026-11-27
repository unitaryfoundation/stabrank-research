---
id: S2668
aliases: [S2668]
kind: proposition
title: "Small-E_max direct 2-adic closure and F2-polynomial carry-degree bound at fixed k = 3 and k = 5"
status: refuted
priority: normal
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S0047, S0052, S2660]
assumes: []
concludes: []
related: [S0045, S0351, S0622, S2148, S2346, S2669, S2670, S2671]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4121
tags: [small-depth, carry-degree, 2-adic-closure, dicke-state, k3, k5, round31]
statement_sha: 236ea6cf49d652ba
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($k \ge 3$), fix $T_* \ge k$, and let $E_{\max} := \max_{l \in H}(-v_\varpi(c_l))$ be the maximum $\varpi$-adic depth of the high flats $H = \{l \in [M] : \dim A_l > T_*\}$. Then:

1. **(Unconditional Near-Dimension Lower Bound When $E_{\max} \le 2$):**
   If $E_{\max} \le 2$ and $T_* \ge a_2 - 1 + \lceil 5k/2 \rceil$ (or if $E_{\max} \le 0$ and $T_* \ge a_1 - 1 + \lceil 3k/2 \rceil$), then $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*})$ with zero high-overlap exceptional set ($E_{\mathrm{ov}} = \emptyset$), so
   $$\chi(D^n_k) \ge |L| \ge \frac{\binom{n}{k}}{D_k(T_*)} = \Omega_k\!\left(\frac{n^k}{(\log n)^{\lfloor k/2 \rfloor}}\right).$$
   In particular, any stabilizer decomposition of $\mathbf{1}_{\Lambda_3}$ with $M = o(n^3/\log n)$ or of $\mathbf{1}_{\Lambda_5}$ with $M = o(n^5/\log^2 n)$ must satisfy $E_{\max} \ge 3$ and $|H_{\max}| \ge 2$.
2. **(Explicit $\mathbb{F}_2$-Polynomial Carry Degree on Any High Cell When $E_{\max} \le 2$):**
   On any intersection flat $A_T = \bigcap_{l \in T} A_l$ ($T \subseteq H$) where $\max_{l \in T}(-v_\varpi(c_l)) \le e \le 2$, the target value $\mathbf{1}_{\Lambda_k}(x) \pmod 2$ on $C_T^H \setminus U_{\le T_*}$ coincides with an $\mathbb{F}_2$-polynomial $P_{T, e} : A_T \to \mathbb{F}_2$ in the linear forms $\{\lambda_l|_{A_T}\}$ and quadratic forms $\{q_l|_{A_T}\}$ of algebraic degree
   $$\deg_{\mathbb{F}_2}(P_{T, e}) \le e + 2 \le 4.$$
   In particular, for $k = 5$ and $e \le 2$, $\deg_{\mathbb{F}_2}(P_{T, e}) \le 4 < 5$, and for $k = 3$ and $e \le 0$, $\deg_{\mathbb{F}_2}(P_{T, 0}) \le 2 < 3$.

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 9 (Proposition 9.1). Certifies the base case $E_{\max} \le 2$ (and $E_{\max} \le 0$) of the top-shell valuation induction for fixed $k = 3, 5$: whenever all high flats have $\varpi$-adic depth $\le 2$, [[S0052]] immediately yields $\chi(D^n_k) = \Omega_k(n^k/(\log n)^{\lfloor k/2\rfloor})$ with zero high-overlap exceptional set, and on each high cell the binary carry polynomial has $\mathbb{F}_2$-degree $\le E_{\max} + 2 \le 4 < 5$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §9 (Proposition 9.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N06.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Wrong. $\chi(D^n_k)\ge\lvert L\rvert$ fails at $n=18$, $k=3$: $\lvert L\rvert=816$, $\chi\le408$. The $\Omega$ rate is false with S0041's $D_k$. $\lvert H_{\max}\rvert\ge2$ drops a hypothesis. |
- 2026-10-30 Refuted, referee N06: the rank bound fails at $n=18$, $k=3$, and the rate is false. Successor S4121; attacks/round36-referee/Z5-report.md.
