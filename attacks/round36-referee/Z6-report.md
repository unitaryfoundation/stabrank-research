# Z6 report: successors and re-points

Round 36, second step. Group Z6, id block S4130-S4139; used S4130-S4135. Referee files N08, N09. Plan: `attacks/round36-referee/plan-Z6.jsonl`, 28 lines. Cards: `attacks/round36-referee/cards-Z6/`, 6 cards. Note: `attacks/round36-referee/Z6-note.md`, for S4132 only.

## Successors

| root | verdict | successor | change |
|---|---|---|---|
| S2742 | Wrong | S4130 | Clause 3 side condition is now $W_0^{\mathrm{ext}}=0$ if $k\equiv0,3\pmod4$. Clause 1 says the origin is not needed on $A_T$. |
| S2743 | Wrong | S4131 | $\lvert L\rvert(T_*+1)$ in the weight-1 inequality; $\lvert N_T\rvert$ in the forcing; the covering is now a stated clause. |
| S2744 | Wrong | S4132 | "Or at $k=5$" dropped; $Z_T^{\mathrm{mod}}$ defined explicitly; S2401 removed from the proof. |
| S2762 | Wrong | S4133 | Deep 2-cell bound summed over all third flats; Split only for $C$ in a non-zero class; ranks defined. |
| S2763 | Wrong | S4134 | Rate in $T_*$ and $\log M$; $x_0$ bound; hypothesis reduced to what the proof uses. |
| S2746 | Overclaimed | S4135 | Clause 2 is a consistency check; clause 3 at $k=3$ is only for $P(0)=0$; $\mathbb F_2$ identities written out. |

All six roots get a `superseded_by`. S2742 to S2763 are set `refuted`, each with N08 or N09's explicit counterexample; S2746 is `deprecated`.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2742 | clause 2 at $k=3$, setting | S3041 | re-point | S4130 | Route 38 removes the origin hypothesis of clause 2, which stands; $W_w^{\mathrm{ext}}$ is the same. |
| S2742 | clause 1 | S3042 | re-point | S4130 | Degree-2 cut-out on a coset; S4130(1) states the origin is not needed (R13). |
| S2742 | setting, $W_w^{\mathrm{ext}}$ | S3043 | re-point | S4130 | Notation only: no bound of S2742 is invoked. |
| S2742 | clause 1 | S3045 | re-point | S4130 | Tests the degree-2 Reed-Muller step on $Q_S$. |
| S2742 | clause 1 | S3896 | re-point | S4130 | A cut-out polynomial is non-zero at $\mathbf 1_S$. |
| S2742 | clauses 1, 2 as tested | S2746 | deprecate | S4135 | Overclaimed; a corrected card states what the script does. |
| S2743 | clause 1 | S3043 | re-point | S4131 | Only the shell structure is invoked, in steps $w=1,2$ and the boundary count. |
| S2744 | none | no live user | root only | S4132 | Successor written as the brief requires. |
| S2762 | clause 1, disjointness | S2766 | re-point | S4133 | Tests $E_0\cap A_{l'}=\emptyset$ for non-splitting flats; that sentence stands. |
| S2762 | none | S2962 | drop edge | none | Route 34 Theorem 3.1 rests on S2961(1) and S2761(1); no step cites S2762. |
| S2763 | none | S2766 | drop edge | none | N09: only through the emptiness assertion, which is S2761(3). |
| S2763 | none | S2962 | drop edge | none | Comparison only: the proof does not invoke S2763. |
| S2763 | none | S2964 | drop edge | none | Rests on S2962(2), S2821, S2842; S2763(3) is only named. |
| S2763 | none | S3042 | drop edge | none | Route 38 Theorem 3.1 never cites S2763; its Description names it as a predecessor. |
| S2763 | clause 2, setting, $d_{\mathrm{cut}}$ | S3899 | re-point | S4134 | Proof is S2763(2) with this pointwise hypothesis; S4134 states exactly that. |

## `uses` corrections, whole batch

| card | remove | add | source |
|---|---|---|---|
| S2740 | S0047, S2560, S2562, S2568 | none | N08 |
| S2741 | S0047, S2241, S2402, S2560, S2562 | none | N08 |
| S2745 | S0047, S1640 | none | N08 |
| S2760 | S0001, S2140, S2568 | none | N09 |
| S2761 | S0001, S1640, S2140, S2568 | S0041 | N09 |
| S2764 | S0001, S0420, S2568 | none | N09 |
| S2765 | S0001, S1640, S2140 | none | N09 |
| S2766 | S2568, S2763 | none | N09, in its re-point line |

S2742, S2743, S2744, S2762, S2763: corrections are applied in the successors. S2746: N08 lists none; S4135 moves S2741 to `related`, because the corrected card no longer tests it.

The successors also avoid four cards that are themselves under repair, because a short argument replaces each:

- S2568 (Wrong) from S4130, S4131, S4132, S4133. $\mathcal Q_0(A)\subseteq A$ is S2560(1), and $\lvert E\cap\Lambda_k\rvert=\binom{s_v}{r_0}$ is a direct count.
- S2540 (Wrong) from S4131. The weight-2 structure is the column test of S2560.
- S2422 (Gap) from S4134. It appeared only in a parenthetical that is monotonicity of dimension.
- S2401 (Wrong) from S4132, by the Z6 note.

## Real losses

None. No user invoked a false clause:

- S2742(3) at $k\equiv0,3\pmod4$ without $W_0^{\mathrm{ext}}=0$: no user.
- S2743's sealed weight-1 inequality and forcing: only clause 1 is used.
- S2744's "or at $k=5$": no user.
- S2762(2) second bullet: no user.
- S2763's rate in $\log n$: no sealed user. S3899 already drops the matching rate.

## Decisions the coordinator may want to review

1. S4134 weakens the hypothesis of S2763 to supersets meeting $(E_{\ker}^{(0)}(x_0)\setminus\{x_0\})\setminus U_{\le T_*}$. That goes beyond N09's list of what stands, but R13 and W2-F section 7 say the proof needs only this, S3899 relies on it, and the proof is on the card.
2. S4130(1) drops $0\in A_T$ on $A_T$, per R13's S3042 note, because S3042 cites it for $T$ that may have $0\notin A_T$.
3. S4132 fixes $Z_T^{\mathrm{mod}}:=\{g\in\varpi^{3-e_1}R\}$. The card S2744 never defined it; the Z6 note checks that this gives the route's loci, with the $\delta=1$ constant computed directly.
4. S2761 keeps S2760, which N09 says gives only the name $E_{\mathrm{pair}}$: Rule 3 counts definitions.
5. S2742 has a reading dependence (N08): see the `doubt` in its plan line.

## Flags not chased

- S3223 (root in Z7) lists S2743, S2744, S2762, S2763 in `uses`. Any Z7 successor citing them should cite S4131, S4132, S4133, S4134. Z7 was not contacted.
- Overlaps to merge: S2740, S2760, S2761, S2764, S2766 are also in Z4's list for S2568, and S2741 in Z1's for S2402. My lines remove those edges and carry a `doubt`. S3041, S3042 are in other lists for other edges, S3043, S2964 in Z3's.
- S4133(2) cites S2240 and S2242 at $T_*\ge0$, outside their sealed $T_*\ge k$. N09 says the arguments do not use it. Other cards with this slip were not searched.
- S2142 seals only $B_T$; $P^{\ne0}$, cited by S2422(2) and now S4133, rests on its Description (N09).
- N08's search flags were not run: cards bounding $\lvert A\cap\Lambda_1\rvert$ by $\dim A$ for $0\notin A$; cards citing S2400(3) for a cell; cards with $\lvert H_{\ge e}\rvert-\lvert T\rvert$ for $T$ with non-leaders.
- Immutable Statements of S3041, S3042, S3043, S3896, S3899, S2962, S2964, S2766 still name the roots in their text. Harmless, since their `uses` no longer do.
- Dead cards S3040, S3044, S3143, S3144, S3183, S3185, S3186, S3188, S3200, S3483, S3485, S2961 still list these roots. They are refuted or deprecated, so no action.
- `scripts/r31_23_lower_shells_check.py` comments are wrong ($4^7$ forms; Case 1 claimed tested). Route 23 line 3 points at a removed directory. Route 24 line 4 and its script docstring overclaim. The logged RSS of $0.00$ in S2766 is unexplained. S2764's Description cites refuted S2362.
- Route 24 Theorem 4.1 differs from sealed S2763. S4134's Description says to read only the final paragraph.
- The successors were checked by reasoning from the referee notes and route files; none has had an independent referee.
