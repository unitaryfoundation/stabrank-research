# Y2 report: successors and re-pointing for S0103 and S0110

Round 36, second step. Referee file `attacks/round36-referee/referee-N35.md`. Id block S4180-S4189: used S4180, S4181; S4182-S4189 are free. Plan: `attacks/round36-referee/plan-Y2.jsonl`, 49 lines. Cards: `attacks/round36-referee/cards-Y2/`. No note file: both repairs are already in `08-referee-01.md` and `referee-N35.md`, and the two one-line additions are proved in the Description of S4181.

**Result.** No user relies on a false form. The 45 live users split into 37 re-points and 8 dropped edges. One proof, S0823, needs a one-line repair that S4181 supplies; its Statement is unaffected.

| new card | replaces | what changed |
|---|---|---|
| S4180 | S0103, Wrong | Hadamard link restricted to pairs $(B,X)$ with $\det E[X,B]\ne0$; every other clause unchanged |
| S4181 | S0110, Wrong | Level-set rule $q+c+1$; (ii) needs $\lambda$ non-constant; (iii) takes $\gamma\in\mu_4$; (iv) is the omitted affine case; "depth $\le2$ in $B$" stated for all cases |

S4181 goes slightly beyond the sealed text, for drop-in use. Rescaling $s_2$ by $\gamma^{-1}$ moves the constant-$\lambda$ case out of (ii) and into (iii) or (iv), which S0403 and S0823 need. Clause (iv) is fix F1, which S0823 cites.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S0103 | root | S0103 | refute | S4180 | N35 counterexample, $n=3$, $M=3$. True for nonsingular minors. |
| S0103 | $a_{\max}=\max_te^{\min}$ | S0105 | re-point | S4180 | Gives $a_{\max}\ge m$; the upper bound is S0104. |
| S0103 | none | S0151 | drop | | Round 26 referee: rays are finite, so the $M\log_2M$ bound is unnecessary. Kept in `related`. |
| S0103 | Hadamard, row bases | S0161 | re-point | S4180 | Runs over row bases, the true form. Route 04 Lemma 1.1(3) agrees. |
| S0103 | $e^{\min}\le a_{\max}$ | S0169 | re-point | S4180 | The chain clause. No minors. |
| S0103 | Hadamard, nonsingular | S0241 | re-point | S4180 | Item (4) says nonsingular explicitly. |
| S0103 | $e^{\min}\le a_{\max}$ | S0381 | re-point | S4180 | The ($\le$) direction only. |
| S0103 | $a_{\max}$ identity, $M\log_2M$ | S0392 | re-point | S4180 | Definition card; both clauses stand. |
| S0103 | Hadamard, nonsingular | S0440 | re-point | S4180 | Item (3) says nonsingular explicitly. |
| S0103 | Smith form | S0443 | re-point | S4180 | $\min_Xv(\det)$ only, with $v(0)=\infty$. No Hadamard sum. |
| S0103 | $e\le a_{\max}\le M\log_2M$ | S0480 | re-point | S4180 | Clause (v), at the deep web. |
| S0103 | $a_{\max}$ identity | S0540 | re-point | S4180 | Route 28-01 line 9 cites only this identity. |
| S0103 | $e^{\min}\le a_{\max}$ | S0620 | re-point | S4180 | Second display. |
| S0103 | $A(M)\le M\log_2M$ | S0626 | re-point | S4180 | Large-$M$ remark. |
| S0103 | $e^{\min}\le a_{\max}$, $M\log_2M$ | S0630 | re-point | S4180 | Both stand. |
| S0103 | $e^{\min}\le a_{\max}$ | S0632 | re-point | S4180 | One step of the proof. |
| S0103 | $e^{\min}\le a_{\max}$ | S0634 | re-point | S4180 | The parenthesis of the hypothesis. |
| S0103 | $e^{\min}\le a_{\max}$ | S0689 | re-point | S4180 | Named in its referee note (i). |
| S0103 | exponent, length | S0702 | re-point | S4180 | Smith data of $Q(V)$ only. |
| S0103 | $\ell(V)\le M\log_2M$ | S0709 | re-point | S4180 | The bound it shows sharp stands. |
| S0103 | $\rho_2$ count | S0715 | re-point | S4180 | One nonzero divisor. |
| S0103 | $\rho_2$ count | S0716 | re-point | S4180 | $N=\dim V-\rho_2(V)$. |
| S0103 | $\rho_2$ count | S0717 | re-point | S4180 | $\dim V-\rho_2(V)=1$. |
| S0103 | $\rho_2$ criterion | S1100 | re-point | S4180 | $a_{\max}=0$ on $\mathbb F_2^3$. |
| S0103 | none | S1348 | drop | | Question; `e_min` is S0100. Route 37 never cites S0103. |
| S0103 | chain to $\ell(V)$ | S1360 | re-point | S4180 | Its own Hadamard runs over nonsingular $\mathcal X$. |
| S0103 | $M\log_2M$ | S1667 | re-point | S4180 | Second inequality, on $V_W$. |
| S0103 | $M\log_2M$ | S1668 | re-point | S4180 | Through $\dim V_W\le d$. |
| S0103 | $e^{\min}\le a_{\max}$ | S1669 | re-point | S4180 | Exact symmetric constant. |
| S0110 | root | S0110 | refute | S4181 | N35: $q+c$ rule and constant $\lambda$ fail. `uses` gains S0120. |
| S0110 | (i), depth $\le2$ | S0108 | re-point | S4181 | Last clause of its Statement. |
| S0110 | (iii), rigid case | S0125 | re-point | S4181 | Both level sets non-flat, so symmetric in $c$. |
| S0110 | depth $\le2$ | S0159 | re-point | S4181 | Case $\lvert W\rvert=2$ of a parked question. |
| S0110 | none | S0180 | drop | | Lemmas 1.1, 1.2 direct. Remark only; kept in `related`. |
| S0110 | none | S0181 | drop | | Sealed clauses follow from S0180. Route Thm 1.3(a) is not sealed. |
| S0110 | none | S0182 | drop | | Uses S0180, S0181 and Lemma 3.0. |
| S0110 | depth $\le2$ in $B$ | S0183 | re-point | S4181 | Route 05 Thm 2.1 and 6.1, every same-flat pair. |
| S0110 | none | S0185 | drop | | (i) explicit; (v) uses S0180, S0183, S0184. |
| S0110 | none | S0242 | drop | | Prop 4.5 is direct. Remark only; kept in `related`. |
| S0110 | (iii), rigid case | S0403 | re-point | S4181 | Ratio $\rho_0(-1)^{e_2}$ with $\rho_0\in\mu_4$ needs $\gamma$ of S4181(iii). |
| S0110 | $a_{\max}\le2$, (iii) | S0421 | re-point | S4181 | $A(2)\le2$ and $a_{\max}(V_2)=2$. |
| S0110 | none | S0442 | drop | | Its round 26 proof never invokes S0110, though that file lists it. |
| S0110 | name "rigid pair" | S0481 | re-point | S4181 | Already has the $q+c+1$ rule. |
| S0110 | (iii), (iv), rays | S0501 | re-point | S4181 | Flat level set gives a third ray. No false rule. |
| S0110 | (ii) | S0683 | re-point | S4181 | $V_1$ has $\lambda=x_1$, non-constant. |
| S0110 | (i)-(iv) | S0823 | re-point | S4181 | Route case (ii) wrong at constant $\lambda$; rescaling repairs it. |
| S0110 | (iii), rigid case | S1365 | re-point | S4181 | Bent $q$, $d\ge4$: neither $q$ nor $q+1$ is a product. |

## Real losses

None. The two places closest to a false form:

- **S0823.** Route 11 Cor B5.2 case (ii) says $L_V=L_B+Ru$ for "$\lambda\ne0$", which fails at constant $\lambda$: there $L_V/L_B\cong R/\varpi^2$ while $u$ has order $\varpi$. The Statement is about $V$ only, so rescale $s_2$ and use case (iii), or case (iv) when $L_S=L_V$. The dimension bound is unchanged.
- **S0403.** Its $\rho_0$ may be $\pm i$, which sealed S0110(iii) does not cover and sealed (ii) misclassifies. $V$ does not depend on $\rho_0$, so S4181(iii) covers it. The rest of its proof is direct.

No user invokes "$\{q=c\}$ flat iff $q+c$ is a product" for a fixed $c$. S0481 has the correct rule, and the others use the conclusion, which is symmetric in $c$. No user takes the S0103 minimum over singular minors.

## Flags not chased

- S0130 uses S0110 and is missing from my list because it is Y3's root. Y3's successor must cite S4181, not S0110. No plan line here.
- S4180 and S4181 are `proved`, so re-pointing caps every refereed user at effective `proved` until someone referees them. N35 Section 2 already lists exactly the clauses of S4180. For S4181, the $\gamma\in\mu_4$ form of (iii) and the quotient in (iv) are new wording. Coordinator decides.
- Sealed text of S0392, S0481, S0683, S0709, S0716 names the root. It cannot change; S0103 and S0110 stay as the pointer, with `superseded_by`.
- Route texts repeat the false forms: 01 Prop 2.1(2), 01 Prop 5.1, 02 Cor 2.2, 05 Section 1.1, 11 Cor B5.2. The successors' Evidence warns for 01 only.
- S0161: "row bases $Y$ of $E_D$" gives a square $E[Y,D]$ only if the columns of $D$ are independent over $\mathbb Q(i)$.
- S0159's Description still cites deprecated S0145, S0148.
- Dead users left alone: S0106, S0107, S0109, S0146, S0148, S0167, S0168, S0388.
- `related`-only cards (S0122, S0402, S0420, S0726, S0748, S0763, S0764, S0822, S1160) quote true clauses only; S0420 and S0122 quote the rank-2 values. No edit.
