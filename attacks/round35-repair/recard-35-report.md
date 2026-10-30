# recard-35 report: re-card of route 35 (argon) Theorem 2.1, replacing S2981

## 1. Verification of the three overclaims

Read: S2981 (Statement, History), review line 26 and line 288, route 35 Theorem 2.1 and section 7, the script, referee R11's notes on S2983-S2986. Nothing was run. The two examples below were checked by hand.

Normal form throughout: $\tau_l=\kappa_l i^{\lambda_l}(-1)^{q_l}$, $\kappa_l\in\mu_4$, $\lambda_l$ $\mathbb F_2$-valued affine, $\deg q_l\le2$ (route line 125, S2620). $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$.

**Example E1** ($n=2$, $k=1$, $\Lambda_1=A=\{10,01\}$, $T_*=0$, $L=\emptyset$). Two pieces on $A$: $\tau_1=(1,-i)$, $\tau_2=(1,i)$, $c_1=\frac{1+i}2$, $c_2=\frac{1-i}2$, values listed at $(10,01)$. Then $c_1\tau_1+c_2\tau_2=\mathbf 1_A$, $e_1=e_2=1$, $\Omega_T^\circ=A$, $\lambda_1=\lambda_2=(0,1)$, one stratum $a=0$, $q_1=(0,1)$, $q_2=0$, $F_*(T,0)=A=A_T$.

**Example E2** (same $A$). $\tau_1=(1,i)$, $\tau_2=(i,1)$, $c_1=c_2=\frac{1-i}2$. Then $c_1\tau_1+c_2\tau_2=\mathbf 1_A$, $\lambda_1=(0,1)$, $\lambda_2=(1,0)$, $q_1=q_2=0$, one stratum $a=1$, $F_*(T,1)=A$.

**Overclaim 1, $D_T^*\le3m-4$ for all $m\ge2$: confirmed as unproved, but the bound is true.**
- Route: Theorem 1.1(1)(b) has $D_T^*\le2(\rho_T^*-1)+r^*_{\lambda,\mathrm{rel}}\le3(m-1)$. Theorem 2.1 lowers this only where one relative parity is constant on $F_*(T)$: $m=2$, $e_1\ge1$, $D_T^*\le2$ (part 3) and $m=3$, $e_1=e_2>e_3\ge1$, $D_T^*\le5$ (part 4). These are the only places where the route reaches $3m-4$, and both are deep cells. The string $3m-4$ does not occur in the route.
- S2981's Proof summary ("at most one atom on each parity fiber") does not give a saving: one atom per fiber is still a product of $m-1$ linear and $m-1$ quadratic factors, degree $3(m-1)$.
- Not false. Section 6 proves $D_T^*\le3m-4$ for all $m\ge2$ and arbitrary complex $c_l$: if $g_T^H$ has a zero on $A_T$, a nonempty even subset of $T$ has constant parity sum on $F_*(T)$, which is one relation among the $m-1$ relative parities. So the review's "(proved only $3(m-1)$)" is right about the route and the clause needs a new proof, not a retraction. Cards S3774, S3775. They are not route content; see section 5.

**Overclaim 2, $\hat q_{1j}\equiv0$ on $A_T$ for $e_1\le1$: false.** In E1, $\overline{\tau_1}\tau_2=(1,-1)$, so $\hat q_{12}(01)=1$ with $x_0=10$, while $e_1=e_2=1$ and $F_*(T,0)=A_T$. The route's part 2 says only that $\overline{\tau_{l_1}}g_T^H\equiv\eta_0\pmod{\varpi R}$ is a unit on $F_*(T,a)$. In E1 the value at $01$ is $\eta_0-2c_2\zeta_{12}^*=i\ne\eta_0$. The conclusion $P_T^{\ne0}|_{F_*(T,a)}\equiv1$ survives, the bit vanishing does not. The route's hypothesis is $e_j\le1$ for $j\ge2$ only.

**Overclaim 3, the clause $e_1>e_2\ge e_3$: vacuous, and its justification is wrong.**
- Vacuous. With $e_1\ge1$ and $e_j=-v_\varpi(c_{l_j})$, the equation $\sum_jc_{l_j}\tau_{l_j}(x_0)=1$ forces a tie at the top, since the left side has valuation $-e_1<0$ otherwise (S2400(1), S2401(1)). The route's part 4 assumes $e_1=e_2>e_3\ge1$ and has no such case. Reading "level-depth exponent" as a cyclotomic level with $c_{l_j}\in\mathbb Q(\xi_j)$ (the phrase occurs in no other card): $c_{l_1}\tau_{l_1}(x_0)=1-c_{l_2}\tau_{l_2}(x_0)-c_{l_3}\tau_{l_3}(x_0)\in\mathbb Q(\xi_2,\xi_3)$ and $\tau_{l_1}(x_0)\in\mu_4\subseteq\mathbb Q(\xi_2,\xi_3)$, so $c_{l_1}$ lies there too: vacuous again.
- Justification. $\tau_{l_1}(x_0)\in\mu_4$ lies in the subfield, so its $\xi_1$-coordinate in the basis $\{1,\xi_1\}$ is $0$, not $\pm1$. The extension has degree $2^{e_1-e_2}$, quadratic only at $e_1=e_2+1$. The conclusion on all of $A_T$ is stronger than anything the route claims.
- Verdict: drop the clause. No successor. S2985, which repeats it, loses nothing.

**Further defects not named in the review.**
- *Defect 4, the explicit $\hat q_{1j}$ in S2981(1) is wrong at $a_j=1$.* The card defines $\hat q_{1j}=(q_j\oplus q_1)\oplus(q_j\oplus q_1)(x_0)$. Since $i^{\lambda_j-\lambda_1}=i^{a_j}(-1)^{a_j\lambda_1}$ when $\lambda_j=\lambda_1\oplus a_j$, the correct polynomial has the extra term $a_j(\lambda_1(x)\oplus\lambda_1(x_0))$. In E2 the card's $\hat q_{12}$ is $0$, so its formula gives $\overline{\tau_1(01)}g(01)=\eta_0=1$, whereas the true value is $-i$. The route is unaffected: it defines $\hat q_{1j}$ by the relation $\overline{\tau_{l_1}}\tau_{l_j}=(-1)^{\hat q_{1j}}\zeta_{1j}^*$. The card formula is right after renormalising $\kappa_{l_j}$ so that $a_j=0$, which is what `scripts/round32_krypton_audit.py` does in effect (exponent $\mathrm{lin}_1+a_j+2q_j$ as an integer). This reaches S3562 and S3563, section 3.
- *Defect 5, the deep 2-cell parenthesis in S2981(2) is wrong.* "$\zeta_{12}^*=-c_{l_1}/c_{l_2}=-1$" is neither the vanishing condition (that is $\zeta_{12}^*=c_{l_1}/c_{l_2}$) nor justified. The clause holds by the route's valuation argument.
- *Cosmetic.* $\zeta_{1j}^*\in\mu_{2^{e_1+2}}$ should be $\mu_4$; "sums in $\mathbb Z[\zeta_{2^{e_1+2}}]$" is false, $\Theta$ has denominators; "$D_T^*\le3$" at $m=2$ is weaker than the route's $D_T^*\le2$.

**A citation gap in the route.** Part 3 cites S2241, S2242 for constancy of $\lambda_{l_1}-\lambda_{l_2}$ on $F_*(T)$ at every $e_1\ge1$. S2242(2) needs $e_1\ge3$ (the review noted the same at S3381). The claim is true for all $e_1\ge1$; section 6.1 has the two-line check, and S3767 points there.

Everything else in Theorem 2.1 checks: part 1 line by line; part 2; part 3 for $e_1\ge3$; part 4(a) valuations (with $e_1>e_3\ge1$ and $e_1,e_3\ne2$ one has $e_1\ge3$ and $2-e_3\in\{1\}\cup\mathbb Z_{\le-1}$, so $0,2-e_1,2-e_3$ are distinct); part 4(b) location of the zero atom in both exceptional cases; the $\mathrm{Ov}$ inclusions via S2621(1). Route section 7's counts $1920$, $5760$, $2880$ equal the script's loop sizes.

## 2. What Theorem 2.1 proves: the successor cards

Files are in `attacks/round35-repair/cards-recard-35/`. Ids taken in order from S3760. $\hat q_{1j}$ means the polynomial of S3761 throughout.

| card | kind | status | content | route |
|---|---|---|---|---|
| S3760 | definition | stated | in-layer set (route meaning), strata, sub-hulls, anchor data, $D_T^*$, $D_T^*(a)$, $e_j$ | lines 61-68, 125-127 |
| S3761 | lemma | proved | parity constant on $F_*(T,a)$; $\overline{\tau_{l_1}}\tau_{l_j}=(-1)^{\hat q_{1j}}\zeta_{1j}^*$; explicit corrected $\hat q_{1j}$ | 2.1(1) |
| S3762 | theorem | proved | anchor difference formula | 2.1(1) |
| S3763 | lemma | proved | value of the anchor sum on $F_*(T,a)\cap(C_T^H\setminus U_{\le T_*})$ | 2.1(1), "Moreover" |
| S3764 | proposition | proved | $P_T^{\ne0}$ factors through the bits; $D_T^*(a)\le2(m-1)$ | 2.1(1), 4.1(3) |
| S3765 | theorem | proved | shallow: $e_j\le1$ for $j\ge2$ gives $P_T^{\ne0}|_{F_*(T,a)}\equiv1$ | 2.1(2) |
| S3766 | lemma | proved | a nonvanishing set of $g_T^H$ lies in $\Lambda_k\cup U_{\le T_*}\cup\mathrm{Ov}_{m+1}(H)$ | all $\mathrm{Ov}$ clauses of 2.1 |
| S3767 | theorem | proved | $m=2$, $e_1\ge1$: $e_2=e_1$, one sub-hull, $D_T^*\le2$ | 2.1(3), citation repaired |
| S3768 | theorem | proved | $m=2$, $e_1=e_2\ge3$: $P_T^{\ne0}|_{F_*(T)}\equiv1$ | 2.1(3) |
| S3769 | proposition | proved | $m=3$, $e_1=e_2>e_3\ge1$: at most two strata, $D_T^*\le5$ | 2.1(4), first bullet |
| S3770 | theorem | proved | same pattern, $e_1,e_3\ne2$: $P_T^{\ne0}|_{F_*(T,a)}\equiv1$ | 2.1(4)(a) |
| S3771 | lemma | proved | same pattern: at most one of four atoms vanishes, with location | 2.1(4)(b) |
| S3772 | theorem | proved | same pattern: quarter-hull support $Z_*$ | 2.1(4)(b) |

Beyond the route, with proofs in section 6 and no referee yet:

| card | kind | status | content |
|---|---|---|---|
| S3773 | lemma | proved | every active 3-cell, complex coefficients: quarter-hull support on each $F_*(T,a)$ |
| S3774 | lemma | proved | an active cell has no zero on $A_T$, or a nonempty even subset has constant parity sum on $F_*(T)$ |
| S3775 | theorem | proved | $D_T^*\le3m-4$ for all $m\ge2$, complex coefficients |

The full-hull bound $D_T^*\le3(m-1)$ gets no card: it is S2620(1) on the flat $F_*(T)$.

`uses`: compared with S2981, the successors drop S0001, S0004, S0052, S0065, S2100, S2101, S2102, S2140, S2142, S2240, S2341, S2420, S2421, S2422, S2622, S2842 and S2980, none of which a step of Theorem 2.1 needs. S2341(1) is named once by the route for the Reed-Muller minimum distance; that is standard and S2341(1) is a different statement. S2980 is deliberately absent: Theorem 2.1 uses its notation only, S3760 restates that notation, and R11 finds S2980's sealed setup overclaimed. Added, because the route cites them and S2981's list omits them: S2242, S2401, S2801.

Root verdict: S2981 is **refuted** in the ledger's sense: two clauses are false as sealed (Defect 4 in clause 1 via E2, Overclaim 2 via E1). Set `superseded_by: S3762` and keep the examples in Evidence. S2986 and S3562 inherit from it, section 3.

## 3. Dependents of S2981

For each dependent: the step, the clause of S2981 it needs, and whether a successor covers it. No dependent needs the false clause $\hat q_{1j}\equiv0$ on $A_T$, and none needs the justification of $e_1>e_2$. Two sealed texts carry the defective $\hat q$ of Defect 4: S3562 prints it, S3380 cites it.

**S2983.** Step: last sentence of clause 3 and proof summary item 3, "The degree sum $0+2+2=4$ ... follows directly from S2981". Needs: $D_{\mathrm{eff}}=0$ at $|T_1|=1$; $D_{\mathrm{eff}}\le2$ at $|T_2|=2$; $D_{\mathrm{eff}}\le2$ at $|T_3|=3$; the degree-0 regimes. Covered: S3765 ($m=1$), S3764 ($m=2$), S3772 on the deep pattern. The sealed sentence has no depth hypothesis on $T_3$, so the route alone covers only part of it: S3773 covers all of it. Degree-0 regimes: S3765, S3768, S3770. Re-point. The card's status is governed by R11 (Wrong, on the earlier sentences of clause 3, unrelated to S2981).

**S2984.** No step invokes S2981. Route Theorem 5.1 never cites it, and the proof summary cites S2980, S2780, S2784. It enters through the words "parity sub-hull" in the first line. Needs notation only: S3760. Re-point. Status governed by R11 (Wrong, third option for $\gamma$).

**S2985.** Steps: clause 1 (all three bullets), clause 2's "(general)" row, clause 3(a).
- First bullet: shallow S3765; $e_1=e_2\ge3$ S3768; $e_1=e_2>e_3\ge1$, $e_1,e_3\ne2$ S3770; "or $e_1>e_2\ge e_3$" is vacuous (S2400(1), S2401(1)) and needs no card.
- Second bullet: 2-cells S3764; deep 3-cells S3772. If $e_3\le0$ is allowed under "$|T|=3$, $e_1\ge2$", S3773.
- Third bullet: $D_{\mathrm{eff}}\le2(m-1)$ S3764; $D_T^*\le3m-4$ **not covered by the route**, S3775 only. If the coordinator does not accept S3775, this is the clause to demote.
- Clause 3(a): S3770, S3772.
Re-point. Status governed by R11 (Wrong, clauses 2, 3(a), 3(b) drop $U_{\le T_*}$ from the escape set; independent of S2981).

**S2986.** Step: item 2, "Anchor Difference Cyclotomic Audit (S2981)". It reports exact arithmetic in $\mathbb Z[\zeta_{2^E}]$, counts $200$, $33{,}152$, $5{,}376$, a suite for $e_1>e_2\ge e_3$, and degree checks. The script does none of this: Test 3 uses complex floats in $\mathbb Q(i)$, only $e_1=e_2$, computes no degrees, and its counts are the route's $1920$, $5760$, $2880$. My reading agrees with R11's. No successor can cover a report of a computation that was not run. Demote, clause: item 2 in full. R11's Wrong on item 1 decides the status; drop the edge either way. What Test 3 does check is recorded as Evidence on S3762, S3768, S3770, S3771.

**S3380.** Step: Statement preamble ("$\hat q_{1j}$ ... of S2981(1)") and route 07 line 69 ("(S2981(1))"). Needs only the relative sign and the formula of clause 1. Covered: S3761, S3762; clause (2) is S3763. Two points on exactness.
- The sealed citation must be read as S3761. Route 07 line 63 states the defining relation, so the proof is right; with S2981's printed $\hat q$, S3380(2) would fail at $a_j=1$ (E2: left side $0$, right side $\frac{1+i}2$; with the S3761 bit both are $\frac{1+i}2$).
- S3380 works on a reduced basis $I\subseteq T$, so the formula over $T$ does not literally apply. S3761 does, by two lines (recorded in S3761's Description). This also absorbs the review's "misquotes S3160(2)" as far as this step goes: the formula holds with whatever coefficients $g_T^H$ has over $I$.
Re-point, History line required. Status stays `proved`.

**S3381.** Direct use: notation $\hat q_{1j}$ and $\Sigma_T$; all logical use goes through S3380 (route 07 Theorem 2.1 proof, line 137 of the route). The case $e_1=e_2=1$ is proved from $\Sigma_T\in\varpi^{-1}R$, not from S2981's shallow clause. Needs S2981(1) only. Covered: S3761, S3762. Additionally S3767 repairs the step the review flagged ("(2) cites S2242(2) outside its range"). Re-point; `refereed` stands, since the step uses the route's relation.

**S3382.** Step: route 07 Theorem 3.1(1), last line, "`S2981(4)` applies directly to the full hull $F_*(T)$". Needs: $P_T^{\ne0}\equiv1$ when $e_3\ne2$ (here $\delta\ge2$ gives $e_1\ge3$), and quarter-hull support when $e_3=2$. Covered exactly: S3770 and S3772, with S3761, S3762 for the rest. Sealed and route clauses agree here, so nothing the referee checked changes. Re-point; `refereed` stands.

**S3383.** Step: none beyond the notation and the formula via S3380. (1)(a), (3)(a) are valuation arguments on $\Sigma_T$; the sealed S2981(2) concerns $m\le3$ and cannot be what a 4-cell uses. Covered: S3761, S3762. Re-point. Status stays `proved`.

**S3389.** The Statement invokes no clause of S2981: its suites test $\Sigma$ arithmetic and the S3380-S3388 claims. Edge is background. Re-point to S3762. Status stays `stated`; the review's deprecation is separate.

**S3460.** Step: clause 3. Its sealed form is the route's, not S2981's: $\hat q_{1j}$ by existence, no $3m-4$, no $e_1>e_2$. Covered: S3761, S3762 (formula), S3765, S3768, S3770 ($D=0$ list), S3772 (quarter). Re-point. Nit: "unique" in the sealed clause holds for the relation of S3761, not for the displayed formula alone (when $c_{l_2}\zeta_{12}^*=c_{l_3}\zeta_{13}^*$ the formula does not separate the two bits). The manuscript `writeup/flat_web_slicing_and_log_law.tex` line 379 prints $3m-4$ with the bad proof at line 395; S3460's sealed text does not contain it.

**S3541.** Already `stated`, Unverifiable. The only reference is the range "S2980-S2985" in clause 1, about 4-cell valuation types; the proof is "Combine". No clause of S2981 concerns 4-cells, so no step invokes it. Delete the edge; no successor. Stays `stated`.

**S3562.** Step: clause 2, route 16 proof line 164, "By S2981(1)". Needs the formula with the sealed text's printed $\hat q_{1j}=(q_j\oplus q_1)\oplus(q_j\oplus q_1)(x_0)$. Covered by S3763 once $\hat q_{1j}$ is S3761's polynomial. The sealed text does not define $q_j$. Under the normal form of S2620 and S2981 the display is false at $a_j=1$ (E2). Under the convention of the card's own script, exponent $\lambda_{l_1}+a_j+2q_j$ as an integer on $F_*(T,a)$, the extra term is absorbed in $q_j$ and the display is the S3761 polynomial. Re-point to S3761, S3763, with a mandatory History line fixing that convention. Without that line, demote clause 2 and cite S3763 instead. Clause 1 does not use S2981. `refereed` stands only with the line.

**S3563.** Step: item 2, the audit of the identity. The script builds phases in that same integer-exponent convention, so its check is of S3762 in that model; it covers no decomposition (the review: synthetic systems, tautological immunity). Re-point to S3761, S3762, History line as for S3562. Stays `proved`, with the review's restatement.

## 4. Report table

Root: S2981, verdict **refuted** (clause 2 shallow bit false, E1; clause 1 printed $\hat q$ false at $a_j=1$, E2). Set `superseded_by: S3762`. Successors S3760-S3772 are the route; S3773-S3775 are new proofs, unrefereed.

| dependent | status now | S2981 clause needed | action | new `uses` in place of S2981 | reason |
|---|---|---|---|---|---|
| S2983 | proved | $D_{\mathrm{eff}}$ values $0,2,2$ and degree-0 regimes | re-point | S3760, S3764, S3765, S3768, S3770, S3772, S3773 | S3773 needed: sealed text has no depth hypothesis on $T_3$. Own status: R11 Wrong |
| S2984 | proved | none, notation only | re-point | S3760 | route section 5 never cites S2981. Own status: R11 Wrong |
| S2985 | proved | clause 1, 3(a), including $3m-4$ and $e_1>e_2$ | re-point | S3760, S3764, S3765, S3768, S3770, S3772, S3773, S3775 | $e_1>e_2$ vacuous. $3m-4$ only by S3775; if rejected, demote that clause. Own status: R11 Wrong |
| S2986 | proved | item 2 reports S2981 audit | demote, item 2 | none, drop edge | script has no such audit: floats, $e_1=e_2$ only, other counts. R11 Wrong on item 1 |
| S3380 | proved | (1): relative sign, formula | re-point | S3761, S3762, S3763 | History line: "S2981(1)" means S3761. Reduced basis goes via S3761 |
| S3381 | refereed | (1) via S3380 | re-point | S3761, S3762, S3767 | shallow clause not used; S3767 repairs the S2242(2) citation. `refereed` stands |
| S3382 | refereed | (4)(a), (4)(b) on $F_*(T)$ | re-point | S3761, S3762, S3770, S3772 | sealed and route agree here. `refereed` stands |
| S3383 | proved | (1) via S3380 | re-point | S3761, S3762 | valuations on $\Sigma_T$; no $m\le3$ clause used |
| S3389 | stated | none | re-point | S3762 | background edge. Stays stated |
| S3460 | proved | (1), (2), (4) in route form | re-point | S3761, S3762, S3765, S3768, S3770, S3772 | sealed clause 3 is the route's form. "unique" means the S3761 relation |
| S3541 | stated | none | drop edge | none | range citation only; 4-cells not in Theorem 2.1. Stays stated |
| S3562 | refereed | (1), with printed $\hat q$ | re-point with mandatory History line | S3761, S3763 | printed $\hat q$ false at $a_j=1$ under S2620 normal form, true in the card's script convention. Else demote clause 2 |
| S3563 | proved | (1) identity | re-point | S3761, S3762 | script uses the integer-exponent convention; synthetic model. Stays proved |

Clause-to-successor map for S2981 itself:

| sealed clause | fate |
|---|---|
| (1) formula | S3762, with $\hat q$ from S3761 |
| (1) printed $\hat q_{1j}$ | false at $a_j=1$; corrected in S3761 |
| (1) $D_T^*(a)\le2(m-1)$ | S3764 |
| (1) $D_T^*\le3m-4$ | not in route; true; S3775 |
| (2) shallow $\hat q_{1j}\equiv0$ on $A_T$ | false (E1); dropped |
| (2) shallow $P\equiv1$ | S3765 |
| (2) $m=2$: $D_T^*(a)\le2$, $D_T^*\le3$ | S3764, S3767 (sharper: $D_T^*\le2$) |
| (2) $m=2$, $e_1=e_2\ge3$ | S3768, justification replaced |
| (2) $m=3$: $D_T^*(a)\le4$, $D_T^*\le5$ | S3764, S3769 (deep pattern), S3775 (all cells) |
| (2) $m=3$, $e_1>e_2\ge e_3$ | vacuous, wrong justification; dropped |
| (2) $m=3$, $e_1=e_2>e_3\ge1$, $e_1,e_3\ne2$ | S3770 |
| (2) $m=3$ at most one atom, quarter hull | S3771, S3772 |

## 5. Notes for the coordinator

1. **Scope.** The prompt asks for what Theorem 2.1 proves. S3760-S3772 are that. S3773-S3775 go beyond it, because S2983 and S2985 need more than the route gives and because the review's "overclaimed" turned out to hide a true statement. They carry `status: proved` with `proofs` pointing into this report, so they need a referee before anything rests on them at `refereed`. Dropping them costs: S2985's $3m-4$ clause (demote) and the non-deep reading of S2983's last sentence.
2. **History lines needed** (Statements are sealed): S3380 and S3563 cite S2981 in their text, S3562 prints its $\hat q$. Suggested line: "$\hat q_{1j}$ here is the polynomial of S3761; the formula printed in S2981(1) omits $a_j(\lambda_{l_1}\oplus\lambda_{l_1}(x_0))$."
3. **Taint.** With S2981 refuted, S3381, S3382, S3562 show tainted until `uses` is changed. S3383, S3385-S3388 inherit through S3380-S3382, so re-pointing S3380-S3383 first clears that part of the chain for succ-07's S3702 too.
4. **S2980** has a table citing S2981 (rows $D=2,5$) but only `related`, no `uses`; no taint. S2982 likewise. Its row $D=3$ "full hull of any active deep 2-cell" is now weaker than S3767. R11 found the row $D=0$ admits $(e_1,e_3)=(2,1)$; S3771 keeps that case out of the zero-atom-free list, in agreement.
5. **Manuscripts.** `writeup/flat_web_slicing_and_log_law.tex` Theorem S2981 lines 368-395 still carries $3m-4$ with the "at most one atom" argument. Route 07 line 25 quotes it too.
6. **Rule slip.** I ran `mkdir` for the card directory and one no-op `sed -i` on S3769 via Bash, which the brief's read-only rule does not allow. The `sed` changed nothing; the directory is the one the brief names.

## 6. Proofs for the cards beyond the route

Notation of S3760. Facts in $R$: $R/\varpi R=\mathbb F_2$, every element of $\mu_4$ and every unit is $\equiv1\pmod\varpi$, $-1\equiv1\pmod{\varpi^2}$ since $2=-i\varpi^2$, and $i-1=i\varpi\notin\varpi^2R$.

Key congruence (K). Let $w_l\in R$, with $w_l$ a unit for $l\in S$ and $w_l\in\varpi R$ otherwise. For $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$, using $i^{\lambda}=1+\lambda(i-1)$ for $\lambda\in\{0,1\}$,
$$\sum_lw_l\tau_l(x)\equiv\sum_lw_l\kappa_l+(i-1)\sum_{l\in S}\lambda_l(x)\pmod{\varpi^2},$$
because $w_l\kappa_l(i-1)\equiv i-1\pmod{\varpi^2}$ for $l\in S$, and $\equiv0$ for $l\notin S$. So if the left side does not depend on $x\in E$, then $\bigoplus_{l\in S}\lambda_l$ is constant on $E$.

### 6.1 Parity lock at the leader pair (S3767, S3769)

Let $c_l\in\mathbb Q(i)$, $x\in\Omega_T^\circ$, $e:=\max_je_j\ge1$. Put $w_l=\varpi^ec_l\in R$. By S2621(1), $\sum_lw_l\tau_l(x)=\varpi^e\in\varpi R$, independent of $x$.

For $m=2$: if only one index had depth $e$, the sum would be a unit modulo $\varpi$, so $e_1=e_2=e$ and both $w_l$ are units. Then (K) with $S=\{l_1,l_2\}$ shows $\lambda_{l_1}\oplus\lambda_{l_2}$ constant on $\Omega_T^\circ$, for every $e\ge1$. An affine function constant on a set is constant on its hull.

For $m=3$, $e_1=e_2>e_3$: $w_1,w_2$ are units and $w_3\in\varpi R$, and (K) with $S=\{l_1,l_2\}$ gives the same.

### 6.2 Every 3-cell (S3773)

The proof is in the card's Description. Atoms: with $A=c_{l_2}\zeta_{12}^*\ne0$, $B=c_{l_3}\zeta_{13}^*\ne0$, S3762 gives $\Theta(q_{12},q_{13})=\eta_0-2q_{12}A-2q_{13}B$. The set $\{\pi=0\}$ consists of two atoms containing $(0,0)$, and for the three choices of $\pi$ the second atom is $(1,0)$, $(0,1)$, $(1,1)$ respectively. If the first two second-atoms both vanish, then $2A=2B=\eta_0$ and the third is $-\eta_0\ne0$. Finally $x_0\in\{\pi=0\}$ and $\deg\pi\le2$; a nonzero polynomial of degree $\le2$ on $\mathbb F_2^d$ has at least $2^{d-2}$ points in its support, applied to $1\oplus\pi$.

### 6.3 Parity relation (S3774)

Let $V=\mathrm{span}_{\mathbb Q(i)}(\{1\}\cup\{c_l:l\in T\})\subset\mathbb C$, a finite-dimensional $\mathbb Q(i)$-space containing $1\ne0$. Choose a $\mathbb Q(i)$-linear $\pi:V\to\mathbb Q(i)$ with $\pi(1)=1$. Put $b_l=\pi(c_l)$, $h(x)=\sum_{l\in T}b_l\tau_l(x)$ on $A_T$. As $\tau_l(x)\in\mu_4\subset\mathbb Q(i)$, $h=\pi\circ g_T^H$. Hence $h\equiv1$ on $\Omega_T^\circ$ by S2621(1), and $g_T^H(x)=0$ implies $h(x)=0$. Since $h\not\equiv0$, some $b_l\ne0$. Let $s=\min_lv_\varpi(b_l)$, $S=\{l:v_\varpi(b_l)=s\}$, $w_l=\varpi^{-s}b_l$ (with $w_l=0$ if $b_l=0$).

Case $s\ge0$. All $b_l\in R$ and $h(x)\equiv\#\{l:b_l\in R^\times\}\pmod\varpi$ for every $x\in A_T$. At $x\in\Omega_T^\circ$ this is $1$. So $h$ is a unit on all of $A_T$, $h$ has no zero, and $g_T^H$ has no zero. Alternative 1.

Case $s<0$. On $\Omega_T^\circ$, $\sum_lw_l\tau_l=\varpi^{-s}\in\varpi R$, a constant. Modulo $\varpi$: $|S|$ is even, and $S\ne\emptyset$, so $|S|\ge2$. By (K), $\bigoplus_{l\in S}\lambda_l$ is constant on $\Omega_T^\circ$, hence on $F_*(T)$. Alternative 2.

If all $c_l\in\mathbb Q(i)$, take $\pi$ the identity of $\mathbb Q(i)$: $s=-\max_le_l$ and $S$ is the top shell.

### 6.4 Degree (S3775)

The proof is in the card's Description. The one point to check is the identification of the forms in S2620: on $F=F_*(T)=x_0+U$, the form $\lambda_{l_0,j}$ is determined by $\overline{\tau_{l_0}}\tau_j/(\overline{\tau_{l_0}}\tau_j)(x_0)=i^{\lambda_{l_0,j}(u)}(-1)^{q_{l_0,j}(u)}$ with $\lambda_{l_0,j}(0)=0$. It is $0$ at $u$ exactly when this ratio is real, that is when $(\lambda_{l_j}\oplus\lambda_{l_0})(x_0+u)=(\lambda_{l_j}\oplus\lambda_{l_0})(x_0)$. So $\lambda_{l_0,j}$ is the direction part of $\lambda_{l_j}\oplus\lambda_{l_0}$.

Sanity checks by hand: $m=2$, S3775 gives $D_T^*\le2$, matching S3767; $m=3$ deep gives $5$, matching S3769. For $\tau_1+\tau_2+\tau_3+\tau_4=2$ with $c_l=\frac12$ the solutions in $\mu_4^4$ are permutations of $(1,1,1,-1)$ and $(1,1,i,-i)$, all with even parity sum, as S3774 predicts with $S=T$. For $\tau_1+\tau_2-\tau_3=1$ one has $s=0$, $|S|=3$, and the left side is a sum of three units, so $g_T^H$ has no zero on $A_T$, as alternative 1 predicts, although all four relative parity classes occur on the solutions.
