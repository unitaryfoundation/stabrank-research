# succ-01 report: route 01 (S3261, S3270, S3272)

Proofs: `attacks/round35-repair/succ-01-note.md`. Cards: `attacks/round35-repair/cards-succ-01/` (S3620-S3631). Nothing was run. Delete the stub `cards-succ-01/S3627-conj-k7-local-closure-escape.md` before copying: it is a withdrawn draft and I may not delete files.

## Report table

Actions: (a) re-point; (b) demote, stays `stated`, missing step named; (c) refute; (d) deprecate. I use (d) for a dependent whose sealed Statement is about the withdrawn constant-$D$ web or the in-layer count and which a successor replaces; the `superseded_by` value is in the reason column.

| root | successor id(s) | root verdict | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|
| S3261 | S3620, S3621, S3622 | refuted | S3262 | (d) | superseded_by S3623. Constant $D\mathbf 1_{A}$ is not exact off the layer; $c^{(2)}_{S,b}$ is not constant. S3623 is the phase form. |
| S3261 | | | S3263 | (d) | superseded_by S3623. Same web; depth $e_{\mathrm{sh}}+m-1$ unproved, S2944(2) is a Kraft rule. S3623 gives the Smith depth. |
| S3261 | | | S3264 | (d) | superseded_by S3626. Threshold $T_*(e_{\mathrm{sh}}+3)$ unavailable: Hadamard atoms carry $e_{\mathrm{sh}}+4$ (S3622). Web is S3262's. |
| S3261 | | | S3265 | (b) | $[v_l]$ undefined; $r_{\mathrm{lock}}\ge2$ unproved, S3001's locks false as sealed (R11). Depth clause is the constant-$D$ form. |
| S3261 | | | S3266 | (d) | superseded_by S3626. Cap $T^{(3)}+1$ wrong for these webs, true cap $+2$. Single-flat covering is inside S3625's proof. |
| S3261 | | | S3267 | (b) | Clause 1 is inside S3625. Clause 2's promotion sentence has no proof; its cap needs S3626. |
| S3261 | | | S3268 | (a) | Set theory, review Correct, stays `refereed`. Proof uses neither S3266 nor S3267: `uses: [S2940, S3260]`, move S3266, S3267, S3093 to `related`. |
| S3261 | | | S3269 | (b) | Clause 1 is a true identity. Clause 2: coset step false for codim $\ge2$; $\dim K>T^{(4)}$ forces $\dim E_j>T^{(4)}$, only a boundary window. |
| S3261 | | | S3271 | (d) | superseded_by S3625. "$\equiv1$ mod $\varpi$ on $S_t$" is the wrong exactness; $H_{\ge3}$ at $e_{\mathrm{sh}}=0$ mismatch; S3625 exhausts by construction. |
| S3261 | | | S3273 | (d) | superseded_by S3627. In-layer point off $E$ contradicts nothing: closure is not containment. Undefined symbols. S3569 excludes support-level proofs. |
| S3261 | | | S3274 | (d) | superseded_by S3628. Rests on the false "Consequently"; S3273 gives no contradiction. Concludes S0622 only, through S3627. |
| S3261 | | | S3275 | (b) | Status `proved` to `stated`. Depth $e_{\mathrm{sh}}+3$ and $H_{\ge3}$ mismatch in (1); "subcomplete" must be Hilbert. S3625 at $k=9$ is the sound inequality. |
| S3261 | | | S3276 | (b) | Depth $e_{\mathrm{sh}}+m-1$ unproved at $m=4,6$ (S3623 gives $\bar\epsilon$); in-layer subcompleteness. S3624 is the sound general-$\mu_0$ slicing. |
| S3261 | | | S3277 | (b) | Status `proved` to `stated`. 3-cell cap off by one, constant-$D$ web, in-layer residual. Clause 2 is S2947 and true. |
| S3261 | | | S3278 | (b) | Prose hypotheses; needs a reduction card with Hilbert $h_{\mathrm{Ov}_5}$; rests on S3269 and on S3271's residual. |
| S3261 | | | S3279 | (d) | superseded_by S3623. Audits the constant-$D$ web and the $\mathbb P^2$ table; outputs unrecorded; no surviving card rests on it. |
| S3270 | S3629, S3630 | refuted | none | | No card uses S3270. Kraft clause false at multiplicity $>2$; S3630 pays the excess by multiplicity, equality on the review's example. |
| S3272 | S3624, S3625, S3626 | refuted | none | | No card uses S3272. Ceiling $T_*$ replaces the floor formula; S3625 takes $d\ge\max(T_3+2,T_4+3)$, repairing absorption for $\Delta_3>\Delta_4+3$. |

S3631 is a by-product, not a successor. Re-pointing map for the (b) cards: S3261 to S3621; S3262, S3263 to S3623; S3264, S3266 to S3626; S3271 to S3625.

## Root S3261: analysis

Three defects, all confirmed.

1. Exactness. The pairing needs the identity on the whole isolating flat off the exception set, off-layer points included. Correct hypothesis (S3620, S3621): $\widetilde G\equiv\mathbf 1_{\Lambda_k}\pmod\varpi$ on all of $\mathbb F_2^n\setminus E$; only a congruence is needed, and only on the flat. Same finding as R11 for S3000.
2. Threshold. $\chi_{\mathrm{odd}}$ is defined on no card. $v_2$ is false even with exactness repaired: for $k=3$, $n=7$, $N=35$, one 5-flat of depth $0$ plus point pieces is an exact decomposition with $y\notin\mathrm{cl}_3(U)$ (note Section 2). Correct parameter: the codimension of a flat isolating $y$ in $\Lambda_k\setminus E$.
3. Clause (2) cited a puncture law. S3622 is the true statement, per atom: depth $e_{\mathrm{sh}}+2$, except $e_{\mathrm{sh}}+4$ on Hadamard atoms. The route's $e_{\mathrm{sh}}+3$ is unproved.

New point, also beyond the review: $\lceil\log_2|\Lambda\setminus U|\rceil$ is correct but not needed. The subcube $\{x\supseteq y\}$ isolates $y$ at codimension $k$, so $a=\min(k,\cdot)$. Hence S3631: S0620 without the $\log n$. It changes no exponent and needs its own referee; the ledger search found it nowhere.

Honest size of the per-piece gain: exactly $k$ dimensions against S2941's uniform threshold. A constant factor in $D_k$, never an exponent.

## Root S3270: analysis

Clause 1 and the Reed-Muller half of clause 2 are true (S3629; the review keeps clause 1). The Kraft bound omits multiplicity (S3630). S2944(2) and S3268 already hold the identity; S3630 states it in S3270's setting. S3270 rested on S3267, which neither successor needs.

## Root S3272: analysis

Clause 1 is free once thresholds are per piece: S3624 allows arbitrary shifts $\Delta_m$. Clause 2 becomes S3626 (caps $T_3+2$, $T_4+3$) and S3625. Depth at $H_4$ atoms is $e_{\mathrm{sh}}+4$, so $T_4=T_*(e_{\mathrm{sh}}+4)$, not $T_*(e_{\mathrm{sh}}+3)$. At $k=7$, $H_{\mathrm{deep}}=H_{\ge3}$ means $e_{\mathrm{sh}}=2$: $T_3=31$, $T_4=38$ (or $a_N+24$, $a_N+31$).

## Does the k=7 route survive

Not as carded.

What stands, proved: S3620, S3621 (closure), S3622 (depth), S3623 (exact phase web), S3624, S3626, S3625 (slicing). S3625 is a real, unconditional improvement of S3101 as R15 repaired it: for $M=o(n^{7/3})$, $h_{\mathcal J}(7)+h_{\mathrm{Ov}_5(H_{\ge3})\setminus U}(7)\ge(1-o(1))\binom n7$, with no logarithm, where $\mathcal J$ is the jump 4-atoms. The residual shrinks from $\mathrm{Ov}_4$ to jump atoms and $\mathrm{Ov}_5$. The chain rests on S0047, S0052, S2240, S2342, S2343 (all refereed) and S2940's definitions and (3); it does not use S2462, S2941 or S3260. S3260's sealed $U$ contains all shallow flats, so it cannot be used with a Hilbert count.

What does not stand: the step from a residual bound to S0622 as carded. S3273 is an in-layer count, and no lemma under S3621's hypotheses can turn it into a contradiction, since $\mathbf 1_{\Lambda_k}=\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_k}\mathbf 1_{\{x\}}$ meets them all with $E\cap\Lambda_k=\emptyset$.

The formal repair is S3627 (Hilbert form) and S3628. S3627 is equivalent to S0622 at $k=7$: if the bound holds it is vacuous. I parked it. S3569 shows no support-level argument can prove it, because $O(n^2\log n)$ flats already exhaust $\Lambda_7$ by jump cores. So the honest position: the route gives a structure theorem for cheap decompositions, not a reduction that brings S0622 nearer. S3103 and S0023 are not concluded. If you prefer no reformulation in the ledger, drop S3627 and S3628 and leave S3273, S3274 deprecated with S3625 as the replacement.

## Notes for the coordinator

- Referee requests: S3620, S3621, S3622, S3623 first; S3631 stands on S3621 alone.
- R08 and R02 were skeletons when I worked. S3622 reproves the depth facts it needs from S2941(1) and S2464(2), so their verdicts do not reach it.
- Add to S3261's Evidence: the $k=3$, $n=7$ threshold counterexample of note Section 2.
- Add to S3569's Description, if wanted: "residual of S3271" now reads "$\mathcal J$ of S3625".
