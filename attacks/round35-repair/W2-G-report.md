# W2-G report: route 39 and the k=7 reduction spine

Id block S3900-S3919, used S3900-S3913. Cards in `attacks/round35-repair/cards-W2-G/`. Proofs and examples E1-E3 in `attacks/round35-repair/W2-G-note.md`. Nothing was run.

## Report table

| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|---|
| S3060 | Overclaimed | S3750, S3923, S3924 (succ-10-12, W2-H) | deprecated, `superseded_by` S3750 | S3345, S3349, S3350, S3353 | (a) S3750 | Route Thm 1.1 is the four-branch lock. Those cards hold it; no new card. Sealed clause 3 contradicts its preamble. |
| S3060 | | | | S3346, S3347 | (b) drop | Their proofs are elementary and never invoke S3060 or S3061. |
| S3061 | Overclaimed | S3900, with S3926 (W2-H) | deprecated, `superseded_by` S3900 | S3345, S3349, S3350, S3353 | (a) S3926 | Sealed text is amplitude equalities with "Wait:"; the route proves congruences. Sibling law is S3926, coherent-pair law is S3900. |
| S3062 | Overclaimed | S3901, S3902 | deprecated, `superseded_by` S3901 | S3351, S3358 | none, refuted | Holonomy survives, proved directly. Undirected forest bullet false by E1; rooted form S3902. |
| S3063 | Wrong | S3903 | refuted, `superseded_by` S3903 | S3064, S3065 | (b) drop | Only route Thm 3.1(2) is true. Route 3.1(1),(3) false by E2. |
| S3064 | Wrong | S3904, S3905 | refuted, `superseded_by` S3904 | S3352, S3354, S3355, S3356 | (a) S3904, S3905 | Route cites S3064(1)-(2) only. Middle display false by E3; final tree bound true with a new proof. |
| S3065 | Wrong | none; true bullets are S2682(2), S3900 | refuted, `superseded_by` S3900 | S3354, S3355, S3356 | (b) drop | Route 5.1(2) false by E2; bullet 3 rests on 3.1(3). Nothing new survives. |
| S3066 | Overclaimed | none | see dependent row | S3066 | (c) stated | No proof of any of the four laws for optimal decompositions; route 5.2 is another theorem, whose true form is S3693 with S3902. |
| S3100 | Overclaimed | S3906 | deprecated, `superseded_by` S3906 | S3464, S3547 | none | Last sentence false as written. Both dependents are stated; S3464 held by succ-10-12. |
| S3101 | Overclaimed | S3908 | deprecated, `superseded_by` S3908 | S3369 | (a) S3908 | $H_{\ge3}$ at $a_N+17$ is proved for $n\ge16$ through S3621; $n=14,15$ open. Clause 3 drops a logarithm. |
| S3102 | Overclaimed | S3907, S3908 | deprecated, `superseded_by` S3907 | S3369 | (a) S3907 | "Any $T$" false; route's step fails; repaired at $T\ge24$, $T\ge31$ with Hilbert $h$ above the layer. |
| S3103 | stated, gap source | S3910 | deprecated, `superseded_by` S3910 | S3274 | none, succ-01 | Layer count does not feed closure (S3909). S3910 implies it. Copy the S3569 History note. |
| S3104 | Gap | S3911 | deprecated, `superseded_by` S3911; clear `assumes`, `concludes`, `priority: goal` | S3285, S3304 | none, succ-0203 | One-line change of hypothesis to S3910 closes it. Rest of proof checks. |
| S3105 | Overclaimed | S3913 | deprecated, `superseded_by` S3913 | S3275, S3369 | (b) S3275 drop; (a) S3369 S3913 | S2624 at $e_{\mathrm{sh}}=2$ gives $7+s_{\mathbb R}(\mu_0)$ with $H_{\ge3}$. S3275 only compares thresholds. |
| S3106 | Overclaimed | S3912 | deprecated, `superseded_by` S3912 | S3464, S3547 | none | With $H_{\mathrm{deep}}=H_{\ge3}$ defined and the S3000 web, Part 1 holds at $T\ge31$; Part 2 is arithmetic. |

## Notes on the Wrong cards (S3063, S3064, S3065)

Each sealed text is about optimal amplitudes on $\Sigma^n_k$, which the route never treats; X1-X3 of `referee-R14.md` refute them as sealed. The question here was what the route's own theorems are worth.

- **Route Theorem 3.1.** Only (2) is true (S3903). (1) and (3) read S2802(2) as a dimension bound on all realized cells. Route 26 Theorem 3.1 only moves high cells out of the residual. E2: point pieces plus $\varpi^{-4},\varpi^{-4},i\varpi^{-2}$ on the even-weight hyperplane, $k$ odd, has $\Omega_T^\circ=F$, $\dim F_*(T)=n-1$, $\mathrm{Ov}_4=\emptyset$.
- **Route Theorem 4.1.** (1): the display with $K_C$ is false for $m\ge3$. E3 has $\log_2\dim\mathcal C(C)=2d$ against $d+2$. Agreement of forms on $W_C$ does not give a common extension when $W_1\cap W_2\supsetneq W_C$. The final tree bound is true, with a one-piece-at-a-time proof in which the extra term cancels (S3904). (2) is correct (S3905). (3) restates S2881-S2883; no user, no successor.
- **Route Theorem 5.1.** Bullets: S2682(2), S3900, and 3.1(3), which is false. Part (2) fails on E2.

## Notes on S3060, S3061, S3062

What route 39 proves, card by card.

- **Theorem 1.1** is already carded: S3750 (phases and lock at $e_3\ge e_{\mathrm{sh}}+3$), S3923 (values of $\eta$), S3924 (single-sign confinement). Two clauses of the route's text are false and are correctly absent there. "$\zeta_{13}\in\{\pm i\}$ at $\delta=2$" reads a congruence mod $\varpi$ that holds for all of $\mu_4$: $r_1=i$, $r_2=0$, $c_3=\varpi^{-(E-2)}$ has $\zeta_{13}=1$. "$\omega_{13}=-i^{(s-1)/2}$" drops the route's own $\varepsilon_{12}$: $r_1=1$, $r_2=0$, $r_3=i$ has $\omega_{13}=+1$ on $Q_{12}(+i)$. The outside-layer branch ($e_{\mathrm{sh}}=0$, $e_3\ge2$) assumes $g_T=0$ on $C_T^{\mathrm{deep}}$, which holds on $C_T^H$ only. Dropped.
- **Theorem 2.1.** (1) is S3926 with S3923. (2) is S3900, with hypothesis $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$, so 2-cell components only, not the extended graph.
- **Theorem 2.2.** (1) holds, S3901; the route's proof needs $e_3\ge e_{\mathrm{sh}}+5$, the direct computation covers $e_3\ge e_{\mathrm{sh}}+3$. (2) fails as stated. E1: two chains from depth 6 meeting at depth 3 give $\tilde c=\varpi^{-3}\notin\varpi^{-2}R$ on an undirected path, all edges of 2-cell type. The last bullet fails at $e_3\le e_{\mathrm{sh}}+2$. S3902 is the true form: a parent map, depth never grows on a descent, and tree 3-cells leave $\Delta_d$ of S3693.

Overlap. S3085, S3086 of route 40 are a different forest (pivots, $\gamma=0$); S3902 is not a duplicate. succ-05b's Description of S3693 has the same parent map as a remark; S3902 supplies the holonomy that the remark assumes.

## Notes on S3066

Overclaimed, and the fix is not within reach: it asserts four laws for every optimal decomposition, and no step of any proof uses optimality. Route Theorem 5.2(1) needs the forest web and hence E1's bullet; gap (c) of `succ-05b-note.md`, section 5, also applies. Its sound content is S3693 with S3902. Demote to `stated`, and it is tainted anyway through S3063-S3065.

## Notes on the k=7 spine (S3100 to S3106)

One new fact changes the picture. S3621 lets the closure run with $a=k$ in place of $a_N$, so depth $e$ needs dimension $\ge k+\lceil\frac k2(e+3)\rceil$. At $k=7$: depth 2 needs $T\ge24$, depth 4 needs $T\ge31$. S3620 and S3621 are from wave 1, and I re-derived the step: the subcube $W_y$ has codimension $k$ and meets $\Lambda_k$ only at $y$. Consequences:

- R15's mismatch, $H_{\ge3}$ with $a_N+17$, dissolves for $n\ge16$, since $a_N+17\ge31$ there. Sealed S3101(1) holds in that range, on the S3000(2) web. Only $n=14,15$ stay unproved.
- S3106(1) with $H_{\mathrm{deep}}:=H_{\ge3}$ holds likewise, on the same web (S3912). R16's alternative $\{v_\varpi\le-1\}$ is not needed.
- S3102(1): R16's repair goes through and is written out (note, section 4). The case split on $|T_{\ge3}(x)|$ and $|T_{\ge1}(x)|$ is complete, on all of $\mathbb F_2^n$. S2664 is used directly, at any $T$, since S2669 fixes one $T_*$.
- S3102(2) and S3101(1) are one statement, with residual $\mathrm{Ov}_4(H_{\ge3})\setminus U$, smaller than $\mathcal E_4^{\mathrm{cut}}$ (S3908). The carry-degree clause is dropped. Closure does not use it, and S2668(2) stops at depth 2.
- S3105: the second inequality is dropped, $\bar e=s_{\mathbb R}(\mu_0)$, and the threshold is $7+\bar e$ for $H_{\ge3}$ (S3913).
- S3908 and S3912 rest on S3000(2). S3000 lists S2802 in `uses`; R11 says that is not a real dependency. If S2802 is deprecated, drop it from S3000, or these cards taint.

Overlap with W2-H. S3931, S3934 carry the same budget with a smaller residual $\mathcal O(d)\subseteq\mathrm{Ov}_4(H_{\ge3})\setminus U$ and the full Hilbert count. S3908 keeps the plain residual and counts only weight $\ge7$. Keep both, or put the upward refinement in S3931 and drop S3908 (then S3911 cites S3931 at $T_*=a_N+24$, and S3910 must drop $^{\ge7}$ or keep it by that refinement).

## The gap in S3104

Write $\mathcal E$ for $\mathcal E_4^{\mathrm{strat}}(H)$ or $\mathcal E_4^{\mathrm{cut}}(H)$. What S3907, S3908 give is
$$\binom n7\le(\text{cubic budget})\,D_7(T)+h_{\mathcal E^{\ge7}}(7),\qquad\mathcal E^{\ge7}=\{x\in\mathcal E:|x|\ge7\}.$$
For every set, $|\mathcal E\cap\Lambda_7|\le h_{\mathcal E^{\ge7}}(7)\le|\mathcal E\cap\Lambda_7|+h_{\mathcal E^{>7}}(7)$. S3103 bounds the left end, the reduction needs the middle.

**Exactly what is needed.** A bound on the Hilbert count of the part of $\mathcal E$ strictly above the layer: S3103 with constant $\delta$ plus $h_{\mathcal E^{>7}}(7)\le\frac\delta2\binom n7$ closes the gap. Points of weight $<7$ cost nothing, which is sharper than "off-layer points" (S3621(2)). The qualitative form is one point $y\in\Lambda_7$ off the exceptional set $Z$ with $y\notin\mathrm{cl}_7(Z\cap W_y)$, equivalently no word of $\mathrm{RM}(n-15,n-7)$ through $y$ supported on $\{y\}\cup(Z\cap W_y)$. S3103 produces points $y\notin Z$ and says nothing about $Z$ above them.

**It cannot come from a general lemma.** S3909: the point decomposition plus four pieces $\varpi^{-6}(1,-1,i,-i)$ on the even-weight hyperplane has $\mathcal E=F$, layer count $0$, Hilbert count $\ge\binom n7$. So closure-to-containment is false for exact decompositions as such. Any proof must use minimality or the $Cn^2$ modification. The example is not minimal, so S3103 is not refuted, and neither is the implication S3103 to S0622. That implication is simply unproved.

**Should S3103 be restated: yes.** S3910 is the restatement, on the sealed loci and thresholds, with $h$ of S0047 on $\mathcal E^{\ge7}$. It implies S3103 and is implied by the plain bound $h_{\mathcal E}(7)\le(1-\delta)\binom n7$. S3911 is proved: $\chi(D^n_7)\ge c_\delta(n/\log_2n)^{7/3}$, hence S0622 at $k=7$ for all $\epsilon<\frac13$, and S0023 by S0623. Recommend `deprecated` for S3103 and S3104. Move no `priority: goal` to S3911; S0023 is the goal.

Unlike S3642 and S3627, S3910 is not vacuous when no cheap decomposition exists: it speaks of rank-attaining decompositions. So S3910 implies S0622 and the converse is not claimed; S3642 and S3627 are equivalent to S0622 at $k=7$. S3569 blocks support counts for both forms, and S3909 adds that a proof must control overlap points above the layer.

## State of the S3103 to S0622 reduction

As sealed there is no proved reduction from S3103 to S0622: S3103 bounds the layer count $|\mathcal E\cap\Lambda_7|$, the closure pairing delivers the Hilbert count $h_{\mathcal E^{\ge7}}(7)$, and the difference is controlled by the overlap points of weight above $7$, on which S3103 says nothing. S3909 shows this is a real gap and not a missing citation: an exact decomposition can have layer count $0$ and Hilbert count at least $\binom n7$ on that locus, so any bridge must use minimality or the modification clause. The reduction is repaired by changing the hypothesis, not by proving S3103's implication: S3907, S3908 (repaired S3102, at constant thresholds $24$ and $31$, covering the sealed ones) plus the new conjecture S3910 give S3911, which is proved and reaches S0622 at $k=7$ with $\Omega_\delta((n/\log n)^{7/3})$ and S0023 through S0623. S3910 is open, implies S3103, and is not known to follow from S0622, while S3642 and S3627 are the forms equivalent to S0622 at $k=7$. No card in this block moves the bound on $\chi(D^n_7)$ itself.

## Collateral, outside my block

- S2344(3), second bullet, is false as sealed, though the card is `refereed`. It says gap 1 restricts $\overline{\tau_{l_1}}\tau_{l_2}$ to $\{\pm1\}$ and gap 2 forces $-1$. Truth (S2401, S3750): $\pm i$ at gap 1, $+1$ at gap 2. Example: $c=(\varpi^{-3},\varpi^{-3},\varpi^{-2})$, $\tau=(1,i,-1)$ has sum $0$. $1\equiv-1$ mod $\varpi^2$, so its step "congruence modulo $\varpi^2$ forces $-1$" fails. The parity law S2344(1) is unaffected. Users of clause (3) should cite S2401.
- S3369 stays Overclaimed after the re-pointing in the table.
- Sealed S3103's History note on S3569 should be copied to S3910's History when it is added.

## Recommended statuses

`proved` with proofs in `W2-G-note.md` or route 41: S3900-S3909, S3911-S3913. `stated`: S3910. Every card here cites S3621, S3750, S3923, S3693 or S3000 where needed, so add the wave-1 and W2-H cards first. All of mine are unrefereed. The steps most worth a referee: S3904 (cancellation of $\sigma$), S3901 (case analysis on $\eta$), S3907 (the case split), and F4 in the note.
