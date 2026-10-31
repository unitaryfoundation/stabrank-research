# Round 37 referee, batch R20: S3909, S3911, S3912

Referee: Claude (R20). Date 2026-10-31. Proof pointer for all three: `attacks/round35-repair/W2-G-note.md` sections 0, 4, 5. Histories of these three cards not read. No referee file opened.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3909 | Correct | yes | Exact trivially; points are low, $F$ high, $U=\Lambda_7$ misses $F$, locus is $F$. RM$(7,n-1)$ minimum weight $2^{n-8}$ exceeds $245506$ even points of weight $\le6$ at $n=26$, and for larger $n$; $h=D_7(n-1)\ge\binom n7$. |
| S3911 | Correct | yes | Both cases give $\delta\binom n7\le2M^3D_7(a_N+24)$; constant $c_\delta$ recomputed exactly; $\chi\ge M-Cn^2$ absorbs the factor $\frac12$; S0622 and S0623 follow. Q(i) rank-attaining input is S4170(2). |
| S3912 | Correct | yes | S3000(2) web at $e_{\mathrm{sh}}=2$ plus F4 from S3621(2) gives $\binom n7\le h_{Z^{\ge7}}(7)$. Every ambient-low atom has an equal-depth leader pair (S4080(1)); cover by pair flat or by at most two $A_{Q,a}$ per $l_3$. |

## Clauses that stand

All three cards hold in full; none is below Minor.

## uses corrections

- S3909: none. S0041 ($D_7$, $\Lambda_7$), S0047 ($h$), S2240 ($L,H,U$), S3907 (the locus) are the definitions used; the RM minimum weight is standard.
- S3911: none required. S0302 is reached only by the unsealed rate in the Description and inside S0623; harmless, keep. S4170 is invoked, for clause 2, though the card's proof does not name it (note section 0 says S0052 there).
- S3912: none. S3908 serves as setting; its web is S3000(2) and its closure is S3621(2), both listed.

## Notes

**S3909.** Depth of each $F$ piece is $6$ whether the unit sits in $c_l$ or $\tau_l$. $T\ge0$ makes all points low, $T<n-1$ makes $F$ high, so $H_{\ge3}=H_{\ge1}$ is the four pieces and $\mathcal E_4^{\mathrm{strat}}(H)=F\setminus\Lambda_7=F$. $T<24$ only reads the definitions of S3907, not its theorem, so this is legal. Bound: $1+\binom{26}2+\binom{26}4+\binom{26}6=1+325+14950+230230=245506<262144=2^{18}$. Growth: each binomial grows by at most $\frac{n+1}{n-5}\le\frac{27}{21}<2$ per step. (At $n=25$ the sum is $190051>2^{17}$, so $n\ge26$ is the argument's true range.) $F^{\ge7}=F^{\ge8}$ by parity. Restriction of degree $\le7$ polynomials to $F$ is onto RM$(7,n-1)$, so injectivity on $F^{\ge8}$ gives $h=D_7(n-1)\ge\binom{n-1}7+\binom{n-1}6=\binom n7$.

**S3911.** Non-vacuous: a rank-attaining decomposition of $\mathbf 1_{\Lambda_7}$ has independent pieces with phases in $\mu_4$ up to constant (S0001), so S4170(2) gives coefficients in $\mathbb Q(i)$. $n\ge14$ gives $a_N\ge12$, so $T_*\ge29$, $T_*^{(2)}\ge36$. Case (a): $|L|\le M$ and $2\binom{|H_{\ge3}|}2|H_{\ge1}|\le M^3$. Case (b): a point on four $H_{\ge3}$ pieces lies in $\mathrm{Ov}_3(H_{\ge3})\cap\mathrm{Ov}_4(H_{\ge1})$, and $S\subseteq S'$ gives $h_{S^{\ge7}}\le h_{S'^{\ge7}}$; $M+2\binom M3\le2M^3$. $D_7$ is monotone. $a_N+24\le8\log_2n$ for large $n$ and $D_7(d)\le d^7$ give $D_7(a_N+24)\le(8\log_2n)^7$. With $\binom n7\ge(n/7)^7$: $M^3\ge\frac\delta2(n/(56\log_2n))^7$, so $M\ge2c_\delta(n/\log_2n)^{7/3}$. Then $\chi\ge M-Cn^2\ge c_\delta(n/\log_2n)^{7/3}$ for large $n$, exponent $7/3>2+\epsilon$.

**S3912.** Setting: $H_{\mathrm{deep}}=H_{\ge3}$ at $e_{\mathrm{sh}}=2$. Web depth $\le4$ on flats of dimension $\ge32=7+\lceil\frac72\cdot7\rceil$. F4 rechecked from S3621(2): $W_y\cap\Lambda_7=\{y\}$, so $Z\cap W_y\subseteq Z^{>7}$; points of $\Lambda_7\cap Z$ lie in $Z^{\ge7}$; independence of layer evaluations gives the count. Subadditivity splits $Z^{\ge7}$. Atoms: $\Omega_{Q,a}^\circ\ne\emptyset$ forces $e_1=e_2>e_3$ (S4080(1)), so $\{l_1,l_2\}\in\mathcal P_{\mathrm{lo}}\sqcup\mathcal P_{\mathrm{hi}}$ and $l_3$ has smaller depth. Swapping the leader labels sends $a\mapsto a+b_{12}$, so the two flats per $Q$ are label-free. The hypothesis $d_2\ge T$ is not used. Pairs with empty intersection carry no atom, so their reading is immaterial. Description arithmetic (exponent $7/2$) also checks.

Coefficient step of S3000(2), rechecked because S3912 rests on it. On $A_{Q,a}$ the phases are $\mu_4$-constants times signs, so the rows are among $(1,\pm1,\pm1)$. One row: put all weight on $l_1$. Two rows: solve by half-sum and half-difference, coefficients in $\frac12\varpi^{-e_{\mathrm{sh}}}R$. Three or more rows: the inverse has entries in $\frac12\mathbb Z$, as $2\times2$ minors are even and the determinant is $\pm4$, so $f=c$ already lies in $\varpi^{-(e_{\mathrm{sh}}+2)}R$. So the depth bound holds in every rank, though S0420 as sealed covers only the independent case.

## Flags outside the batch

- S3912 Description still cites S2401(1); S2401 is refuted, the clause stands as S4080(1), already in `uses`.
- S3000 route step (3) cites S0420, whose hypothesis needs independent phases; rank-deficient atoms need the direct solve above, same as the repair recorded for S3907.
- S3000 sealed text leaves $\Omega_T^\circ$ undefined; S3912 inherits this; route 36 line 56 defines it as $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$.
- W2-G note section 0 cites S0052 for rationality; S0052 is superseded by S4170, clause 2 of which carries it.
- S0047 sealed text does not define $h$; S4170 does, and note section 0 does.
