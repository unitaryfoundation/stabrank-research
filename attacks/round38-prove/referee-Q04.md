# Referee Q04: batch group P02 (S4334, S4335; roots S3369, S3277)

Round 38. Independent referee of prover P02. Judged from the cards and `attacks/round38-prove/P02-note.md`; the report was read only for the rows of the two roots. Every cited card's clause and status was opened.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4334 | Correct | yes | $E$ of S3623 lies in $U\cup V\cup\mathcal J^{(3)}\cup\mathcal J^{(4)}\cup(\mathrm{Ov}_5\setminus U)$ by S3844; $\binom nk\le h_E(k)$ of S3624 and subadditivity give the display; caps are S3626. |
| S4335 | Correct | yes | Inversion gives $\varpi^{e_{\mathrm{sh}}}\eta_lc_l=\frac14s_l$, all $s_l$ congruent mod $\varpi^2$. On a Hadamard atom $f=c$, so $e(Q,a)\le e_{\mathrm{sh}}+2$ by S2343(2), S3623; non-Hadamard is S3626. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3369 | Clause 1 false twice: per-hub bound at $n=4096$, $\mathrm{Ov}_5$ forcing at $e_{\mathrm{sh}}=2$. Clauses 2, 3 are S3708 summed. | yes | Both decompositions exact, all entries rechecked; $2^{71.4}>2^{69.1}$ recomputed. S3101 itself fixes $H_{\mathrm{deep}}=H_{\ge3}$. Constants $+6,+9,+12$ match S3708; the little-$o$ needs $T_*=O(\log(nM))$. |
| S3277 | No defined web, 3-cell cap off by one, $T_*^{(4)}$ off at odd $e_{\mathrm{sh}}$, $\binom d5$ no capacity, in-layer residual; containment true. | yes, as deprecation, no refutation claimed | "surviving" undefined in card and `uses`; arithmetic and capacity example check. My check: Example D at $k=5$, $n=36$ breaks the 4-cell cap for the S3623 web. |

## Clauses that stand

No card of the batch failed. For the roots: S3369, "all pure 4-cells are empty on $\mathcal X$" (S3706), clauses 2, 3 with $d_{\max}$ over $H\setminus T_0$ and $T_*=O(\log(nM))$ (S3708). S3277, the containment of clause 2 (S3844), the formula for $T_*^{(3)}$ at all $e_{\mathrm{sh}}$ and for $T_*^{(4)}$ at even $e_{\mathrm{sh}}$, the rate $O(M^2(\log n)^5)$ with $D_5$.

## `uses` corrections

- S4334: add S0041, for $D_k$, as S3625 does. S0047 ($h$) comes through S3624, S3844. All three listed cards are invoked.
- S4335: add S2940, for $\dim A_Q\le\dim A_{Q,a}+3$ in the Hadamard case, which S3626 does not cover. All listed cards are invoked.

## Notes

### S4334

1. S3624 has two inequalities. The second, with $h_{\mathrm{Res}_3}+h_{\mathrm{Res}_4}$ apart, would count $V$ twice, so the sealed coefficient $\binom{M_{\mathrm{deep}}}2$ needs the first, $\binom nk\le h_E(k)$, with $E$ read off S3623. The note's "S3624 gives the inequality" is right in that reading.
2. A point of $\mathrm{Res}_m$ lies in $A_Q\ne\emptyset$, so every pair flat of $Q$ is non-empty, and S3844 ($|S|=2$, $T=Q$) applies. Then either a pair is low and $x\in V$, or all pairs are high and $x\in\mathcal J^{(m)}$. Cells with $x$ in $U$ are excluded by the definition of the atom.
3. $h_V(k)\le\binom{M_{\mathrm{deep}}}2D_k(d)$: at most that many flats, $h_A(k)=D_k(\dim A)$, $D_k$ non-decreasing.
4. Each contributing cell has an active atom outside $\mathcal H_m$, so S3626 caps $\dim A_Q$ at $T_3+2$, $T_4+3$. The atoms of one cell lie in one flat $A_Q$, so $J_m$ counts cells, not atoms.
5. Ranges. $k\ge2$ by S3624, so "every $k$" means $k\ge2$. $M=1$: $n=k$, one point piece, $1\le D_k(T)$. $M_{\mathrm{deep}}\le2$: no 3-cells, $\mathcal J^{(m)}=\emptyset$. $d=0$: $D_k(0)=1$, a point flat. $d$ above every pair dimension: $\mathcal J^{(m)}=\emptyset$. Empty sets have $h=0$.
6. Not a duplicate of S3846: that card is on the web of S3840 with hulls $F_*$ and hypothesis (R). This one is on S3623 with ambient atoms.
7. The arithmetic of the $k=5$ reading is right: $T_*(e_{\mathrm{sh}}+2)=17+\lfloor2.5e_{\mathrm{sh}}\rfloor$ when $a_\#=5$.

### S4335

1. On the atom $T_{\mathrm{deep}}(x)=Q$, so $\sum_{l\in Q}c_l\tau_l=t_{\mathrm{deep}}$ there, and $t'_j\in R$ by S2240(1). I checked $\tau_l=\eta_l\tau_{l_1}N_{jl}$ gives $N_0(\varpi^{e_{\mathrm{sh}}}f')=t'$, and $N_0^{-1}=\frac14N_0^{\mathsf T}$ holds for rows up to sign.
2. $s_l\equiv\sum_jt'_j$ mod $2R$, $v(2)=2$, $v(4)=4$, $s_l\ne0$ since $c_l\ne0$. If $v(s_{l_0})\le1$ then $v(s_l-s_{l_0})\ge2>v(s_{l_0})$ for all $l$. Uniqueness of $f$ is not needed for this part: $c$ itself solves the system.
3. Second sentence. Uniqueness is needed: $N$ has rank 4, so the $f$ fixed in S3623 is the normalized $c$. Normalization multiplies by $\mu_4$ (S2342(1)), so depths and the Hadamard property are kept, and the first part applies to the normalized decomposition. At level 3, $\bar\epsilon=2$ by S3622, and $\mathcal H_3$ holds active atoms only. Ultrametric on $g=f-\tilde c-\sum g_S$ gives $e(Q,a)\le e_{\mathrm{sh}}+2$. $T_*$ is non-decreasing. Non-Hadamard is the last clause of S3626.
4. Ranges. Example $(\frac12,\frac12,\varpi^{-1},\varpi^{-1})$ recomputed on the four rows: $2-i,\ i,\ 0,\ 0$, so zero targets occur and the case is not vacuous. $Q\subseteq H_{\mathrm{deep}}$ has no zero coefficient. The $+3$ is $|Q|-1$.
5. Example D rechecked: $g=\theta\mathbf 1_{x_1=0}\mathbf 1_{x_2x_3=0}$, four sign rows, all in $\Omega^\circ$ when $n\ge k+5$, depth $e_{\mathrm{sh}}+4$, four equal depths. Consistent with the card.

### S3369

Setting checked: S3101, S3102, S3105, S3367 deprecated, S3091, S3093 refuted. $H_{\ge s}$ is in S3102, $E^{\mathrm{np}}$ in S3367(3) and route 06 line 239; no card assumes minimality or a bound on $M$ for the per-hub line.

*Counterexample 1.* $2^{71}<\binom{4096}7<2^{72}$, so $T=96$. The coefficients sum: $\varpi^{-4}(1+i)+1-\varpi^{-3}=1$, then $l^*$ gives $0$ on $B$. Over $w$ the pieces give $\delta_x$; $x+V$ meets $B$ only in $x$; $|x+v|>7$ for $v\ne0$, so no layer point of $\Lambda_7\setminus B$ lies on a flat $x+V$. Hence the sum is $\mathbf 1_{\Lambda_7}$. Low pieces are exactly the point pieces, flats $x+V$ have dimension $97>96$. Depths $4,4,3,0$ and $2m$; $l^*\notin H_{\ge1}$. $A_{T_0}^{(7)}$ is the odd-weight part of $B$, and it meets $x+V$ in $\{x\}$, so $d_{\max}^{(4)}(T_0)=0$. $g_{T_0}^H\equiv1$ on $B$, and every hull lies in $B$. Each $x\in E$ lies in $\mathcal E_4^{\mathrm{cut}}$ and has further pieces of $H_{\ge1}$, so it is in the sealed "4-overlap across $l_4\in H_{\ge1}\setminus T_0$". $M\le4+2^{97}\binom{4096}7<2^{170}$. $5040\cdot275^7\approx5.995\cdot10^{20}<2^{69.1}$. $\binom{3999}7>2^{71.4}$. The sealed bound fails. S3708 has no conflict, since $l^*\in H\setminus T_0$ gives $d$ large. The display over all triples is not refuted: its right side is huge here.

*Counterexample 2.* $\binom{100}7\approx1.6\cdot10^{10}$, $a=34$, $T=58$. Coefficients sum to $1$, first three to $0$. $H_{\ge3}=T_0$, and $H_{\ge1}$ has five pieces. $\Lambda_7\subseteq\mathcal E_4^{\mathrm{cut}}$, any 3-sunflower works, $g\equiv0$ lies in every $\varpi^{-e}R$. Then $\mathrm{Ov}_5(H_{\mathrm{deep}})=\emptyset$. The prover says $H_{\mathrm{deep}}$ is not fixed by the text; in fact S3101 and S3105 define it as depth $\ge3$, so this is not a matter of taste. The example also works for $H_{\mathrm{deep}}=H_{\ge2}$, $H_{\ge4}$. Only $H_{\mathrm{deep}}=H_{\ge1}$ escapes, and there S3706 proves the bullet, as the note says.

### S3277

"Surviving": no definition in S3277 or in `uses` (S0620, S2940, S3000, S3260, S3265, S3621, S3623, S3626, S3844; searched). Only route 01 Theorem 5.4 says it, relative to the web of S3262, S3264, both deprecated. S3623 explains why that web is not exact off the layer. $a_N$ is defined in S0620, so it is not a further gap. $\delta$, Types and "non-$H_4$" live in S3264, S3265.

Arithmetic: $T_*(e_{\mathrm{sh}}+2)$ matches the floor formula for all $e_{\mathrm{sh}}$; $T_*(e_{\mathrm{sh}}+3)=a_N+14+\lceil2.5e_{\mathrm{sh}}\rceil$, one above the sealed value at odd $e_{\mathrm{sh}}$ (at $e_{\mathrm{sh}}=1$, $a_N+17$ against $a_N+16$). $T_*^{(4)}=T_*(e_{\mathrm{sh}}+3)$ is S3264's definition.

Capacity: the odd-weight flat on $d+1$ coordinates has dimension $d$ and $\binom{d+1}5>\binom d5$ layer points for $d\ge4$, so route 01's "at most $\binom{d_2^*}5$ weight-5 points" is false. This is a fault of a proof step. The sealed display has an undefined "capacity", so it is not a refutation.

3-cell cap: route 01 Theorem 5.4 proves only $\dim H_S^{\mathrm{lock}}\le T_*^{(3)}+1$, which gives $\dim A_{123}\le T_*^{(3)}+2$ when $z_2$ is non-constant on $A_{123}$. So the $+1$ is unproved, matching S3626. I did not build a counterexample: with $\tilde c=c$ at depth $\le e_{\mathrm{sh}}+2$ a rank-3 atom has $g=0$, so a tight example needs more care.

Own check of the 4-cell cap, for the only exact web. Take Example D with $k=5$, $e_{\mathrm{sh}}=0$, $n=36$: $\binom{36}5=376992$, $a_N=19$, $T_*^{(3)}=31<36$, four high pieces of depth $4$, no 2-cells or 3-cells, $\tilde c_l\in\varpi^{-2}R$, $f=c$, so $e(Q,0)=4$. Selection at $a_N$: $T_*(4)=a_N-1+18=36$, and $\dim A_{Q,0}=36$, unselected. All parities are constant on $A_Q$, so a reduced flat gains nothing. $36>T_*^{(4)}+2=35$. With $a_\#$ the same happens at $n=22$: $T_*(4)=22$, $T_*(3)+2=21$. So the sealed 4-cell cap fails on the web of S3623. It is no counterexample to the sealed text, whose web is the constant one.

## Flags outside the batch

1. New cards taken as given in the S3277 row: S3265's refutation, S4330, S4332. All are in Q03 or this round; S3265 is still `stated` in the ledger.
2. Note, S3265, Example D: "$c^{(2)}_{T,a}$ is not a constant on this atom" fails for S2343's Case 2, where singleton components give $\tilde c_l=0$ and the pair web is $0$ there. For Q03; it does not touch S4335.
3. S3369 has an explicit counterexample. README allows `deprecated` when the statement is at fault, so the plan's `deprecated` to S4330 is within the rule; `refuted` is the coordinator's other option.
4. S4334 sits at cutoff $a_\#$, the sealed S3277 at $a_N$, so it is not a literal drop-in. No live card needs that: S3279, the only card with S3277 in `uses`, is `deprecated`.
