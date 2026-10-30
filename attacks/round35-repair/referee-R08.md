# Referee R08 (round 35): S2940-S2949

Proof file: `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md`.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2940 | Correct | yes | All four clauses follow from the definitions; (4) checked by hand: on $A_{T,a}$ the integer $\lambda_l-\lambda_{l_1}$ has constant parity, so it is a constant plus twice an affine form. |
| S2941 | Minor | yes | Is the $\mu_0=4$ case of Thm 2.2; rank and non-$H_4$ depths follow from S2462(2), S2464(2). Slips: 3-cell $f_{l,S,b}$ undefined on the card, $a_3$ written for $a_N$. |
| S2942 | Overclaimed | unknown | Proved for $\mu_0\le6$. For $\mu_0\in\{7,8\}$, $f$ at depth $e_{\mathrm{sh}}+6$ exists only in the S2902/S2904/S2905 regime; cited ceilings give 8 at $m=7$, 10 at $m=8$. "Unconditional" unproved. |
| S2943 | Minor | yes | (1)-(3) check. Last bullet of (2) cites S2683(3b), which needs $e_3\ge e_{\mathrm{sh}}+3$; sealed $e_3\ge e_{\mathrm{sh}}+2$ follows by reducing mod $\varpi^2$ after $\tau_{l_2}=-\tau_{l_1}$. |
| S2944 | Minor | yes | (1) is only a codimension-$\ge2$ puncture law; route omits the bound $\dim F-T_*$, immediate from $\dim A_{l'}\le T_*$. (2), (3) are exact double counting. |
| S2945 | Wrong | no | (2) fails at $k=3$: $W$ three antidiagonal pairs, $\rho=1$, $2^3>D_3(3)=4$, yet $g\equiv1$ on $W$. The sealed $D_k$ formula is not in S2140 and is no slice bound. (1) is correct. |
| S2946 | Wrong | no | Closed form for $d_{\mathrm{cut}}^{\mathrm{par}}(m)$ is false: at $\mu_0=m=2$ recursion gives $T_*+\lceil\log_2M\rceil+4$, closed form $T_*+\lceil\log_2M\rceil+2$. (1) and the recursive bound are proved. |
| S2947 | Wrong | no | (3) uses S2943(2) without its hypothesis $e_1\ge e_{\mathrm{sh}}+3$. Counterexample at $e_1=e_{\mathrm{sh}}+1$, $M_{\mathrm{deep}}=8$, $c_*=7$: Kraft sum $5/64>1/16$. (1), (2) hold. |
| S2948 | Correct | yes | (1) is S2683(1) plus the ultrametric; (2) rechecked directly: $U$ covers under $\frac18$ of $H_T^{\mathrm{odd}}$, then every remaining point off $\mathrm{Ov}_6$ lies in some $S_{l_5}$. |
| S2949 | Overclaimed | unknown | (2) and the dichotomy hold; the inequality in (1) rests on S2942(2) and is unproved for $\mu_0\in\{7,8\}$ outside the regime, despite "unconditionally". Proved for $\mu_0\le6$. |

## Notes per card

### S2940

Conventions: $\lambda_l:A_l\to\mathbb F_2$ is affine with lift in $\{0,1\}$ (S2260), so $\Lambda_T^{\mathrm{rel}}$ is affine and each $A_{T,a}$ is a flat.
(1)-(3) are set-theoretic. (4): if $\lambda_l\oplus\lambda_{l_1}=0$ on $A_{T,a}$ the integer difference is $0$; if it is $1$ the difference is $1-2\lambda_{l_1}$. So the ratio of phases is a constant in $\mu_4$ times $(-1)^{\text{quadratic}}$.
If $F_*(T,a)=\emptyset$ no $x_a$ exists and (4) is vacuous for that pair.

### S2941

Clause (1): the joint proof gives only depth $\bar e_{\mathrm{acell}}$. The rank refinement: take $\rho$ independent columns of the real sign matrix on $\Omega_{T,a}^\circ$, set $f=0$ off them, and apply S2462(2) to $\overline{\tau_{l_1}}\,t_{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ (S2240(1)). The proof of S2462(2) only uses the rows present, so a punctured fibre is fine.
Non-$H_4$: lines of $\{\pm1\}^4$. A basis of determinant $16$ is Hadamard; any further line has all four coordinates $\pm\frac12$ in that basis, so an exchange gives determinant $8$ and $2B^{-1}$ is integral. Agrees with S2464(2).
Clause (2): the sealed formula for $\widehat c_{l,T,a}$ is the $m=4$ recursion of Thm 2.2, since $\widehat c_{l,S,b}=\tilde c_l$ at $|S|=3$. It uses 3-cell coefficients and $\mathrm{Ov}_3^{\mathrm{lo}}$ that the card never defines (they come from S2942 at $m=3$). Clause (3) is S0052 with threshold as in 04-slack Thm 4.2.
Slip: "$a_3$" in clause (3) should read $a_N$; route 33 inherits the symbol from S2345, where $a_N$ means something else.

### S2942

For $\mu_0\le6$: every step checked. The pointwise sum in Case 2 reassembles exactly the recursion for $\widehat c_{l,T_0,a_0}$; supports on $A_{T,a}$ for $m<\mu_0$ make lower corrections constant on higher cells; pieces have dimension $\ge T_*+1$; closure of $\varpi^{-e_*}R$ under addition; S0052 Thm 4.2 applies to a web with an arbitrary exception set, threshold $a_N-1+\frac k2(e+3)$ as in S0620.
Fault: clause (1) says "choose" $f$ at depth $e_*(\mu_0)$, and the header says "any $\mu_0\in\{3,\dots,8\}$", clause (3) "Unconditional". There is no multiplicity bound here, so $\mu_0$-cells are punctured by $\mathrm{Ov}_{\mu_0+1}$. S2260(b) gives $s_{\mathbb R}(7)=8$ for arbitrary punctures at $\mu=7$; for $\mu\ge8$ only $s_{\mathbb R}(\mu)$, and S2221(1) gives $s_{\mathbb R}(8)=10$. The sealed parenthesis covers punctured 7-cells only, and does not change $T_*(\mu_0)$.
S2906(1) does not help: it assumes multiplicity $\le8$ everywhere, and its proof says $s_{\mathbb R}(7)=8$ before concluding 6.
Repair: $\bar e_{\mathrm{acell}}(7)=8$, $\bar e_{\mathrm{acell}}(8)=10$, or state the regime as a hypothesis.

### S2943

(1): S2344(1) excludes $|T_{\max}|\in\{1,3\}$; the three types are exhaustive.
(2): with $u_j\equiv1\pmod{\varpi^3}$, $\tau_1+\tau_2\equiv i\varpi(\tilde\lambda_1\oplus\tilde\lambda_2)\pmod{\varpi^2}$. The lower terms give $0$ except at $\delta_{13}=1$ in Type $(2+1+1)$, where they give $\varpi$, so $b_{12}=1$ there. The card's $b_{12}$ is right; the theorem text of the route (always $0$) is not, its proof is. An affine identity on $\Omega_T^\circ$ passes to $F_*(T)$.
Last bullet, repair: $\delta\ge2$ gives $\tau_1+\tau_2\in\varpi^3R$, so $\tau_2=-\tau_1$. Then $c_{l_3}\tau_3+c_{l_4}\tau_4\in\varpi^{-e_{\mathrm{sh}}}R$, and multiplying by $\varpi^{e_3}$ gives $\tau_3+\tau_4\in\varpi^2R$ when $e_3\ge e_{\mathrm{sh}}+2$, i.e. $\tilde\lambda_3\equiv\tilde\lambda_4$. Elements $(s,s,t,t)$ of $W_T$: two.
(3): route proof correct; it uses $e_1\ge e_{\mathrm{sh}}+5$, which the hypotheses force. The clause on connected components is S2342(3), whose depth condition holds for the same reason.

### S2944

Exact content of S2944(1): for a realized deep $m$-cell $T$ and $F\in\{F_*(T)\}\cup\{F_*(T,a):a\in W_T^{\mathrm{act}}\}$, every non-empty $F\cap B_l$ ($l\in H_{\mathrm{deep}}\setminus T$) has $\mathrm{codim}_F\ge2$, and every non-empty $F\cap D_{l'}$ ($l'\in L$) has $\mathrm{codim}_F\ge\max(2,\dim F-T_*)$. Nothing else: no phases, coefficients, valuations, closure, classification of subsets of $\mathbb P^2(\mathbb F_2)$.
`attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md` cites S2944(1) (line 157) for a "92 of 93" count of projective subsets with $\sum\tau_l\equiv0,2\pmod4$, and S2944(2) (line 199) for denominators $\varpi^{-(e_{\mathrm{sh}}+m-1)}$. Neither is in this card.
Proof of (1): $\Omega$ avoids the flat; codimension $0$ or $1$ would put $\Omega$ in a proper subflat of $F$. The route stops at $2$; $\dim(F\cap D_{l'})\le\dim A_{l'}\le T_*$ gives the rest in one line.
(2): swap of sums over $x\in F$. (3): each $x\in F$ lies in at most one $B_l$; $\Omega$ points lie in none; each codimension-$\le c_*$ puncture weighs at least $2^{-c_*}$ and the sum is $<1$.

### S2945

(1) correct: S2940(4) gives $r_{\lambda,\mathrm{rel}}=0$ and S2620(1) last parenthesis gives the degree. The parenthetical "as holds in S2344(3), S2683(3b)" gives proportionality on the cell, not on its hull, so it applies to $W$ and not to $F_*(T,a)$; harmless, the sealed text takes it as a hypothesis.
(2) counterexample. $k=3$, $n=6$, $T_*=3$, $e_{\mathrm{sh}}=0$. $W=\{x_1+x_2=x_3+x_4=x_5+x_6=1\}\subset\Lambda_3$, $d_0=3$. Pieces: $\frac12\cdot1$ and $\frac12(-1)^{x_1+x_2+1}$ on $\mathbb F_2^6$, plus point pieces for the residual, which vanishes on $W$. Then $T$ has size 2, $W\subseteq(C_T^H\setminus U)\cap A_{T,0}$, $\rho_T(W)=1$, $2^{3}>D_3(3)=4$, and $g_T^H\equiv1$ on $W$. In general $2^k>D_k(k)=2^{k-1}$.
Cause: $W\subset\Lambda_k$ does not fit the formula, and S2140 states no such bound. The formula also fails on the odd-weight hyperplane of $\mathbb F_2^{12}$: $d=11$, 220 weight-3 points, $D_3(11)=28$.
Bullets: the arithmetic matches the sealed formula, but the proof is void. With S2420's $\sum_{j\le k}\binom dj$ the same argument gives $d_0\ge(16,13,10)$, $(21,18,14)$, $(26,23,18)$ at $k=3,5,7$. Whether the sealed bullets are true is open.

### S2946

$D_k$ here is the S0041 one (S2420 is in `uses`), so $|F\cap\Lambda_k|\le D_k(d)$ is valid.
(1) checked, including the Kraft step and the bound on the partner codimension. S2944(1) is stated for $\mathrm{aff}(\Omega_{T,a}^\circ)$ over $H_{\mathrm{deep}}$; here $F$ is the hull of the in-layer fibre over $H$. The same one-line proof applies, since $\Omega_{T,a}^{\circ,\Lambda}$ avoids every $A_l$.
(2), fault: $\sum_{j=m}^{\mu_0}2(j-1)=(\mu_0-m+1)(\mu_0+m-2)$, not the sealed $(\mu_0-m)(\mu_0+m-1)$. They differ by $2(m-1)$, so the displayed equality fails for every $m\ge2$.
The bound itself is proved from the recursion: $d>d_{\mathrm{cut}}^{\mathrm{par}}(m)$ meets the size hypotheses of (1), the second by $D_k(d+1)\le2D_k(d)$ from $d=d_{\mathrm{cut}}^{\mathrm{par}}(2)+1$ upward, and then a partner puncture has dimension $>d_{\mathrm{cut}}^{\mathrm{par}}(m+1)$. The sealed closed form does not satisfy (1)'s hypothesis at $m=\mu_0\ge2$, so it cannot replace the recursion.
Successor: same text with the corrected closed form. The Description's saving is then $\frac12(\mu_0-m+1)(\mu_0+m-2)$.

### S2947

(1), (2): containments, and $h_F(k)=D_k(\dim F)$ with the S0041 $D_k$ (the dimension of $\mathrm{RM}(k,F)$).
(3), counterexample. $e_{\mathrm{sh}}=0$, $T=T_*^{(4)}$, $n$ large. $A$ a flat of dimension $T+9$. Pieces 1,2,3 on $A$; pieces 4 to 8 on pairwise disjoint parallel $(T+3)$-flats $B_l\subset A$. All eight coefficients $\varpi^{-1}$. Phases $1,\ i^{u_1},\ i^{u_2}$ and $i^{u_3}$ ($l\ge4$), with $u_1,u_2,u_3$ independent on the direction of $B_l$.
On each $B_l$ the four-term sum lies in $R$, four units being $\equiv0\pmod\varpi$. Put $\Omega=\bigcup_lB_l$. Each $x\in\Omega$ with non-zero residual gets a shallow flat of dimension $T+1$ meeting $\Omega$ only at $x$, coefficient in $R$. Every other point is a point piece in $L$. So $U\cap\Omega=\emptyset$.
Then $M_{\mathrm{deep}}=8$, $c_*=7$ is allowed, $\dim A_{123}=T+9>d_3^*$, each $T_3\cup\{l\}$ has 8 active fibres with $F_*=A_{T,a}$ of dimension $T$. The sum is $5\cdot8\cdot2^{-9}=5/64>1/16=4M_{\mathrm{deep}}2^{-(c_*+2)}$.
The cell has $e_1=e_{\mathrm{sh}}+1$, outside S2943(2). Repair: add $e_1\ge e_{\mathrm{sh}}+3$ to (3), or keep it general with 8 for 4 and $2^{-3}$ for $2^{-4}$.

### S2948

(1): from S2683(1), $\varpi^e\sum_jc_{l_j}\tau_{l_j}\equiv i\varpi\pmod{\varpi^2}$ on $H_T^{\mathrm{odd}}$, exact valuation $1-e<-e_{\mathrm{sh}}$; S2240(1) excludes 4-cell points. A 5-cell needs $e_{l_5}=e-1$ by the ultrametric, with or without $e_{l_5}\le e$.
(2): the route argues by reference to route 26 Thm 5.1. Direct check: $d_T-1\ge T_*^{(4)}+\lceil\log_2(8|L|+1)\rceil$ gives $|H_T^{\mathrm{odd}}\cap U|<\frac182^{d_T-1}$; a point off $U\cup\mathrm{Ov}_6$ is in exactly one fifth piece, of depth $e-1$. Sum over $l_5$. If $|H_T^{\mathrm{odd}}\cap\mathrm{Ov}_6|<\frac382^{d_T-1}$ the sum exceeds $\frac12$, so some codimension is $\le\lceil\log_2|H_{=e-1}|\rceil$, stronger than sealed.

### S2949

(2): $F_*\subseteq A_{T_{m-1}}$; at most $M_{\mathrm{deep}}2^{m-1}$ hulls, each of relative size at most $2^{-(d_{m-1}^*+1-T_*(\mu_0))}$. Correct.
(1), dichotomy: exhaustive by definition. Inequality: exception set $U\cup\bigcup\mathcal P_j^{\max}\cup\bigcup\mathcal T_m^{\max}\cup(\mathrm{Ov}_{\mu_0+1}\setminus U)$ contains that of S2942(2), then S0052 and subadditivity of $h$. Valid for $\mu_0\le6$. For $\mu_0\in\{7,8\}$ it has the fault recorded under S2942, and "unconditionally" is the sealed word.

## Flags outside the batch

- S2622(2) (refereed) has the same false closed form: $\frac32(\mu_0-m)(\mu_0+m-1)$ should be $\frac32(\mu_0-m+1)(\mu_0+m-2)$.
- S2345 and S2346 (refereed) state $D_k(T)=\sum_j\binom k{2j}\binom{T-k+j}j$ as "the exact flat-slice maximum of S2140", false by the S2945 note. S2345 Part 1 also writes $h_F(k)=|F\cap W_k|$.
- S2941, S2942, S2947, S2949 do not define $D_k$. They hold with S0041's $D_k(d)=\sum_{j\le k}\binom dj$. With the S2345 formula S2947's $h_{A_{12}}(k)=D_k(\dim A_{12})$ is false, and route 33 §7 ($D_7(T_*)=\Theta((\log n)^3)$) uses that formula. Their `uses` should cite S0041, not S2345 or S2140, for $D_k$.
- S2906(1) claims depth 6 at multiplicity 8 while its proof records $s_{\mathbb R}(7)=8$ on non-flat cells.
