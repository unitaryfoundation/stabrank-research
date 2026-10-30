# W2-L report

Round 35, wave 2. Id block S4010-S4029, all 20 used. Cards: `attacks/round35-repair/cards-W2-L/`. Proofs: `attacks/round35-repair/W2-L-note.md`. All 19 theorem cards are `status: proved`; S4010 is a definition.

## Report table

| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|---|
| S3200 | Wrong (R19) | S4011, S4012, S4013 | refuted, `superseded_by: S4012` | S3206 | none, stays tainted | Clause 4 false, $d_0=1$ example. Clauses 1-3 need $W$ inside the cell. Route Thm 1.1 sound. |
| S3201 | Wrong (R19) | S4014, S4015, S4016; last bullet of Thm 2.1(2) in S4013 | refuted, `superseded_by: S4015` | S3206 | none, stays tainted | Clause 2 false on E1, $d_{\mathrm{tr}}$ undefined; clause 4 wrong codimension. Clauses 1, 3 true. |
| S3202 | Wrong (R19) | S4017, S4018 | refuted, `superseded_by: S4017` | S3382 | (a) re-point to S4017 | Clause (3) uses only Branch B at $\delta=1$, and sealed and successor $\Phi_{123}$ agree. |
| S3203 | Wrong (R19) | S4019, S4020, S4021 | refuted, `superseded_by: S4020` | S3383 | (a) re-point to S4019, S4020 | (3)(a) needs S4019; (4) needs Branch B of S4020, read with the corrected $\Phi_T$. |
| S3204 | Wrong (R19) | S4022, S4023 | refuted, `superseded_by: S4022` | S3206 | none, stays tainted | Clause 1 bullet 3 false; clause 2 sums rest on S3202, S3203 and on a nonexistent S2783(4). |
| S3205 | Wrong (R20) | S4024, S4025; (2)(c) in S4013; (1) is S3879 | refuted, `superseded_by: S4024` | S3206 | none, stays tainted | Different theorem from route Thm 6.1; clause 2 false; $d_{\mathrm{tr}}$ undefined. |
| S3246 | Wrong (R20) | S4029; clause 2 is S2622(2)-(3) | refuted, `superseded_by: S4029` | S3247 | none, stays tainted | Four-set omits two values, alignment hypothesis unsupplied; clause 2 dropped the superset hypothesis. |
| S2641 | Wrong (extra check) | S4026, S4027, S4028 | refuted, `superseded_by: S4027` | S3246 | replaced by S4029 | Clause 2 false. Clauses 1, 3 correct. See the S2641 section. |

Dependents outside my list that touch these cards are in the section "Other users".

## Definitions used (the d_tr problem)

The sealed S3200-S3205 rest on three things that exist nowhere: a "gap-free canonical hyperplane realization over $\mathbb Q(\zeta_8)$", the index set $H_{\le T_*}$, and $d_{\mathrm{tr}}$. S3205 cites S2783 for $d_{\mathrm{tr}}$; S2783 has no such object. Route 46 works with an arbitrary exact decomposition and the $(d_{\mathrm{SL-RM}},d^+_{\mathrm{SL-RM}})$ of S2782.

S4010 fixes the setting on top of S3760 (recard-35) and S2621, and adds what route 46 needs:
- $\mathcal P_T$, the union of $U_{\le T_*}$ and all of $H\setminus T$. Every sealed card and the route use $U_{\le T_*}$ alone, or $\mathrm{Ov}_{|T|+1}(H_{\mathrm{deep}})$. On a shallow high piece $g_T^H\ne\mathbf 1_{\Lambda_k}$, so neither is right unless $H=H_{\mathrm{deep}}$.
- $F^\uparrow(x_0)$, the flat of points of $F$ above $x_0$. This is the object the sealed cards call $F\cap E^{(0)}(x_0)$ and which S3240 calls $E_{\ker}^{(0)}(x_0)$ for $F=A_T$. It has codimension at most $k-r_1$ in $F_*(T)$, which the route's $E_*^{(0)}(x_0)$ does not.
- Cell exponent: the inequality $|F\cap\mathcal P_T|\ge2^{\dim F-b}-|F\cap\Lambda_k|$. All of route 46 sections 1, 3, 4, 5 run on this one inequality, with different $b$ and different $F$.
- $d^+(b,j)$, in place of $d_{\mathrm{tr}}$. It is S2782's $d^+_{\mathrm{SL-RM}}$ with $D_j$ for $D_k$.

## Card-by-card notes

**S3200 (route Thm 1.1).** Route proof read line by line; (1)-(4) are sound for the route's text, with $b^*(T,F)$ a support exponent, not a degree. S4011 is the local support bound, S4012 is (1)-(3) with an abstract exponent $b$ so that the deep exponents plug in, S4013 is (4). Dropped: the sealed clause 4 (Schubert covering and the $q$-Kraft bound), the forcing into $\mathrm{Ov}_{|T|+1}(H)$, and "degree $\le b^*(T)$". S4013 uses S3805, S3806 instead of S2483(3) (Overclaimed, R03).

**S3201 (route Thm 2.1).** S4014 is clause 1. S4015 is route (2). The route's first inequality in (2), multiplicity sum plus $|F\cap U_{\le T_*}|/|F|$ over the Kraft sum, has the $L$ part the wrong way when low pieces overlap, so S4015 uses the plain union bound, which is all the route uses later. S4016 is route (3). Sealed clause 3 needs no successor: S3806 gives the bounds, and its last sentence rested on S3200.

**S3202 (route Thm 3.1).** Route is sound in the $C_T^H$ setting. Its proof of (2) has one slip: the identity $F\setminus((F\cap(C_T^H\setminus U_{\le T_*}))\setminus\Lambda_k)=(F\cap\Lambda_k)\cup(F\cap(U_{\le T_*}\cup\mathrm{Ov}_4(H_{\mathrm{deep}})))$ needs $H=H_{\mathrm{deep}}$; with $\mathcal P_T$ it is exact. The numerical pairs $(11,13)$ etc. of route (3) come from the script and are not carded.

**S3203 (route Thm 4.2).** S4019, S4020, S4021. I recomputed all of $\Phi_T$ modulo $\varpi^3$ (note, S4020). Type I needs the route proof's extra $\mathbf 1_{\delta_4=2}$; type II needs constant $1$ for every $\delta$, so the displayed route formula is wrong at $\delta\le2$ and right at $\delta\ge3$. The $\le5$ claim is proved in the note by a second linear lock, which the route only sketches. S4020 also covers type III at $e=1$: the vanishing is vacuous there, and Branch B still has two affine and two quadratic bits; S3383(4) has no restriction on $e$.

**S3204 (route Thm 5.1).** S4022 is (2)(a); S4023 is the hull part of (2)(b). Two defects of the route. (2)(b) claims the $E_{\ker}^{(0)}(x_0)$ bounds at the deep exponents, but those hold only on flats inside $F_*(T)$; at $m\ge3$ that part is a gap, repaired by using $\lceil b^*(m)\rceil$ in the recursion. The parenthetical of (2)(a) needs $d_*\ge k-r_1+1+\deg P$, which $d_{\mathrm{cut}}$ does not imply at large $m$; S4023 replaces it, via the upward flat, by $d_*(T)\le d_{\mathrm{cut}}(m)+k-r_1(T)$ with no degree condition. Sealed clause 1 bullets 1, 2 are linear algebra (S3800, S2784(1)); bullet 3 is false and dropped.

**S3205 (route Thm 6.1).** The sealed card is another theorem; I carded the route.
- (1): the inequality is route 26 Thm 3.1(2), which is S3879 (W2-E), so no new card. The rest of (1) mixes two hulls: route 26's $F_*(T,a)$ is the hull of the full cell, while "$C_0(F)=\emptyset$" and "codimension $\ge2$" need the in-layer hull. Those claims are not carried over.
- (2)(a): S4024. The route's second display is true at its own $T_*$, but not for the reason it gives; the count in S4024 proves it, since $|F\cap\Lambda_k|\le\binom nk\le2^{T_*}$.
- (2)(b): S4025.
- (2)(c): omits the hypothesis $d_*(T)\ge k_0+d^+$ of Thm 2.1(2). With it restored this is S4013, case (b). Without it, not proved.
- (3): table of $(d_{\mathrm{SL-RM}},d^+_{\mathrm{SL-RM}})$ from a script with no log. Not carded. I checked one entry by hand ($b=2$, $k=3$ gives $(10,11)$).

**S3246 (route 48 Lemma 4.1).** S4029 removes the alignment hypothesis and has the true set of six values, so nothing is assumed. Clause 2: with the hypotheses of S2622(2) restored it is S2622(2) then S2622(3), so no new card.

## Dependents

**S3382 (refereed).** Step: route 07 Thm 3.1(3), "in Branch B of S3202". It needs: at $\delta=1$, $\Phi_{123}|_F\equiv0$ makes $\overline{\tau_{l_1}}g_T^H|_F$ a function of $(\tilde\lambda_{13},\tilde q_{13})$ on four atoms of degree at most $3$, and $x_0\in F$. S4017 (B) says exactly this, with the same $\Phi_{123}$. Action (a): replace S3202 by S4017 in `uses`. Sealed text cites [[S3202]] only to name the branch, and the polynomial is unchanged. `refereed` stands (S2981 side: recard-35 re-points it).

**S3383 (proved).** Steps: (3)(a), "by S3203(1)" on $F_*(T)$; (4), "follows from S3203(2)". (3)(a) needs $g_T^H\ne0$ on $F_*(T)$ at $e=1$: S4019. (4) needs the phases on Branch B to depend on two affine and two quadratic bits (one affine at $\delta\ge2$): S4020 (B). Action (a): replace S3203 by S4019, S4020. Caveat for the History line: the sealed (4) says "Branch B of [[S3203]] ($\Phi_T|_F\equiv0$)". The sealed $\Phi_T$ in type $2+2$ is linear and removes no quadratic bit, so read literally against the sealed card, (4) has no proof. The route means route 46 Thm 4.2(2), and with S4020's $\Phi_T$ it holds. S4020 also closes the review's "($\le5$ transferred without argument)".

**S3206 (computation, R20 Overclaimed).** No successor. Its Statement claims verification of the sealed S3200-S3205, so it cannot be re-pointed to cards that say something else. Keep `uses`, keep the History note; it shows tainted, which is correct. If the coordinator prefers (d): the Schubert size is false ($d=3$, $c=2$, $d_0=2$: 5 hitting planes, formula 1), and S3205 is false.

**S3247 (computation, R20 Overclaimed).** No successor. Clause 1 counts configurations after a filter on the alignment hypothesis, which the Statement does not say; without the filter the lock to the four-set fails ($\delta=3$ example in S4029). Clause 2 is not tested (R20). Keep `uses`; tainted.

## Other users

Not in my list; for the coordinator's re-pointing. Invocations checked by grep in routes 18, 36, 40, 41 and in the cards.

| user | status | rejected card | action | reason |
|---|---|---|---|---|
| S2642 | refereed | S2641 | (b) drop | "Setting of S2641" is the normalization; phases come from S2401, already in `uses` |
| S2643 | refereed | S2641 | (b) drop | Proof invokes S2342, S2343, S2402(3), S0052 only |
| S2644 | refereed | S2641 | (a) S4026 | Proof uses clause 1, $v_\varpi(c_{l_1}-c_{l_2})=-e_3$ |
| S3001 | W2-E | S2641 | (b) drop | Prose mention; phases are S2401 |
| S3081 | W2-H | S2641 | (b) drop | Branch list is S2401 |
| S3102 | proved | S2641 | (b) drop | Route 41 line 241: phase lock via S2241, S2401 |
| S3547, S3551, S3552 | deprecate/refuted (succ-13-15) | S3246 | (b) drop | They cite S3246 for a "coordinate-pinning cascade", which it is not |
| S3385 | stated | S3200-S3203 | map | S4012, S4015, S4017, S4020 |
| S3387 | stated | S3204 | map | S4022, S4023 |
| S3388, S3389 | stated | S3200, S3205 | map | S4012, S4024; S3388's "$b^*$ on $F_*(T)$ (S3205)" is S4018, S4021 |
| S3540 | stated | S3203-S3205 | map | S4020-S4024 (succ-13-15 deprecates) |

## S2641 referee

Read against route 18 Thm 2.1 and the cards S2401, S2640, S2342. Independent of R20.

| clause | verdict | reason |
|---|---|---|
| 1, $\delta\ge3$ | Correct | S2401(2) gives $\tau_{l_2}=-\tau_{l_1}$; the identity is immediate; $v_\varpi(c_{l_1}-c_{l_2})=-e_3$ by the ultrametric inequality. Iteration count checked: $\lceil(\delta-2)/3\rceil=\lfloor\delta/3\rfloor$. |
| 2, $\delta=2$ | Wrong | $\tau_{l_3}\in\{\pm i\tau_{l_1}\}$ and the display fail when $r_{l_1}\not\equiv r_{l_2}\pmod\varpi$. |
| 3, $\delta=1$ | Correct | S2401(4), $1+si=\varpi i^{(s-1)/2}$; congruence modulo $\varpi^3$ as in route. |

Overall verdict: **Wrong, `refuted`**. R20's flag is confirmed.

Counterexample, as an exact decomposition (note, section S4026-S4028). $e_{\mathrm{sh}}=0$, $e_1=e_2=4$, $e_3=2$, $r_{l_1}=1$, $r_{l_2}=r_{l_3}=0$: $c_{l_1}+c_{l_2}+c_{l_3}=\varpi^{-4}(2+\varpi^3+\varpi^2)=-i$. Pieces on $\mathbb F_2^n$, $\{x_n=0\}$, $\{x_{n-1}=0\}$ with constant phase $i$, singletons elsewhere. On $\Lambda_k\cap\{x_{n-1}=x_n=0\}$ the sum is $1$, $\tau_{l_3}=\tau_{l_1}$, and $\varpi^{-2}(\tau_{l_3}-i\tau_{l_1})=\varpi^{-1}\notin R$.

Fault in the proof: route 18 says the only elements of $\mu_4$ congruent to $i$ modulo $\varpi$ are $\pm i$. All four are congruent modulo $\varpi$. The referee file `attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md` section 3.2 audits only $\delta\ge3$ and never opens clause 2.

Correct form, S4027: reduce modulo $\varpi^4$. Then $\sigma-i\equiv\varpi(r_{l_1}+r_{l_2})\pmod{\varpi^2}$, so $\sigma\in\{\pm i\}$ if $r_{l_1}\equiv r_{l_2}\pmod\varpi$ and $\sigma\in\{\pm1\}$ otherwise, and in the second case the depth stops at $e_3-1$.

Cost: nothing outside S3246 and S3247. No refereed card uses clause 2. S2644 uses clause 1, and S2642, S2643 use neither. So S2641 can be refuted with no real loss once the `uses` entries above are changed.

## Verdict summary

- 7 Wrong cards and S2641: all `refuted`, each with a successor. No clause in use was lost.
- Real losses: the $k$-linear thresholds $k+2$, $k+3$, $k+4$ of S3201-S3205 are gone. On the hull the threshold is $d^+$, of order $b+k\log_2 d$ (S4015). On pinned flats the $k$-independent thresholds survive (S4012). The covering of the Grassmannian by Schubert varieties and the $q$-Kraft bound are gone. The sealed terminal caps of S3205 clause 3 are gone. $P\equiv1$ on Branch B at $\delta\ge2$ is gone.
- Route defects found beyond the referees' notes: the $L$ part of Thm 2.1(2), the $H$ versus $H_{\mathrm{deep}}$ slip in Thms 3.1, 4.2, 5.1, 6.1, the $E_{\ker}^{(0)}$ bounds in Thm 5.1(2)(b) at $m\ge3$, the missing $d^+$ hypothesis in Thm 6.1(2)(c), and the mixed hulls in Thm 6.1(1).
- Open for the coordinator: S4010 and S4011-S4029 cite S3760 (recard-35), S3800, S3805, S3806 (W2-B), and S3879 appears in text only. These must go in with this batch. Add cards in id order, so that `uses` resolve.
