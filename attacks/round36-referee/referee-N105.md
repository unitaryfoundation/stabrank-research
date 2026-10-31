# Referee N105 (round 36)

Cards: S3907, S3908, S3913. Proof pointer: `attacks/round35-repair/W2-G-note.md`, sections 0, 4, 6. Verdicts written before any History of these cards was read. Nothing was run.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3907 | Minor | yes | Web, pointwise claim, F4 and budget all check. The S0420 step needs a rank-deficient form: at most two atoms occupy $\Omega_{Q,a}^\circ$. A direct solve over $\frac12R$ repairs it. |
| S3908 | Correct | yes | S3000(2) at $e_{\mathrm{sh}}=2$ gives a depth-4 web on flats of dimension $\ge32$, exact off the three sets; F4 from S3621(2) at $a=7$ and subadditivity give the sealed display. |
| S3913 | Minor | yes | Pointer quotes the refuted S2624 family on $H_{\ge5}$. S4115(2) at $e_{\mathrm{sh}}=2$ has the same threshold, family on $H_{\ge3}$; the arithmetic uses only $\le M$. Constants check. |

## 2. Clauses that stand

Not needed: no card is below Minor.

## 3. `uses` corrections

- S3907: nothing missing. The note says S2401, the card correctly lists S4080 (clauses 1 and 5 are what is invoked). After the direct solve in the notes, S0420 and S3000 are dispensable; S3000 is cited only as "as in". Leave them or drop them, the proof holds either way.
- S3908: correct as listed. S3000(2) and S3621(2) carry everything; S0041, S0047, S2240 give notation.
- S3913: S4115 is the only logical input. S0041, S0047, S2240 give notation. The sealed text names S2624 for the symbol $s_{\mathbb R}$ and cannot list it, as it is refuted. The symbol is the ceiling of S4104 (see notes), reached through S4115.

## 4. Notes

**S3907.** Steps checked, each by hand.
- Shells: pieces of depth $\le2$ are never shifted, as effective depth $\le$ original depth. For $x\in\mathcal N_e^{\mathrm{eff}}$, multiply $\sum_Hc_l^{(e)}s_l(x)=\mathbf 1_{\Lambda_7}(x)$ by $\varpi^e$ ($e\ge3$). This gives at least two pieces of $H_{=e}^{\mathrm{eff}}\subseteq H_{\ge3}$ and at least three of $H_{\ge1}$, so $\mathcal E_{\mathrm{sh}}\subseteq(\mathrm{Ov}_2(H_{\ge3})\cap\mathrm{Ov}_3(H_{\ge1}))\setminus U$. This also covers $e=3,4$, where S2664(3) names undefined shells.
- Hierarchy and parity: S4080(1),(5) at $e_{\mathrm{sh}}=0$ give $e_1=e_2>e_3$ and constant $\omega_{12}^2$, hence constant $\lambda_{l_1}-\lambda_{l_2}$ mod 2, as $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$. So $|\mathcal T|\le\binom{|H_{\ge3}|}2|H_{\ge1}|$ and two flats per $Q$.
- The slip: S0420 as sealed needs a nonsingular $3\times3$ row-submatrix. On $\Omega_{Q,a}^\circ$ the values $g(s_2,s_3)=c_1+s_2c_2'+s_3c_3'$ lie in $R$. Three occupied atoms would force all $c_l\in\frac12R$, against $e_1\ge3$, so at most two are occupied.
- Repair: for one atom take $f_1=g$. For two atoms $g,g'$ differing in coordinate $j$, take $f_1=\frac12(g+g')$, $f_j=\pm\frac12(g-g')$, and the third $f=0$. All lie in $\varpi^{-2}R$.
- Claim $G=\mathbf 1_{\Lambda_7}$ off $Z$: the two cases are exhaustive. In the second, $Q_0=T_{\ge1}(x)$ is the only active correction, and the other active pieces have depth $\le0$, so they are unshifted and the sum is $t_{\mathrm{sh}}^H+t_{\mathrm{deep}}$.
- Threshold: $\lceil\frac72\cdot5\rceil=18$, so dimension $\ge25$ suffices, and $T+1\ge25$. F4 needs $P\ne\emptyset$ only in the second branch; if $\Lambda_7\subseteq Z$ the count is F2.

**S3908.** S3000(2) has no threshold condition beyond $T_*\ge k$. I re-derived it: S2343 on normalized pieces, 1-cells empty by S2240(2), 2-cells by the root shift, 3-cells by the correction. At $e_{\mathrm{sh}}=2$ the depth is $\le4$, $\lceil\frac72\cdot7\rceil=25$, so dimension $32\le T+1$. The residual $\mathcal R'$ lies in at most $2\binom{|H_{\ge3}|}3$ flats $A_{T,a}$ of dimension $\le T$. F4: for $y\in\Lambda_7\setminus Z$, $Z\cap W_y\subseteq Z^{>7}$, then F2. Splitting $Z^{\ge7}$ by F1 gives exactly the sealed display. If $H=\emptyset$ or $n<32$ the display is the trivial cover count.

**S3913.**
- Threshold: S4115 at $e_{\mathrm{sh}}=2$, $\mu_0\ge3$ has $e_{\mathrm{acell}}^*=4+s_{\mathbb R}(\mu_0)$, so $T_*(\mu_0)$ equals the sealed $T$ and $H_{\mathrm{deep}}=H_{\ge3}$. Take $E_{\mathrm{ov}}=\mathrm{Ov}_{\mu_0+1}(H_{\ge3})\setminus U$.
- Slip: section 6 displays the family on $H_{\ge5}$, the form S4115's Description reports as unproved. Replace $H_{\ge5}$ by $H_{\ge3}$; the proof continues unchanged.
- Arithmetic: $|L|+\sum_{j=3}^{\mu_0}2^{j-1}\binom Mj\le(1+\frac12(e^2-5))M^{\mu_0}\le2^{\mu_0+1}M^{\mu_0}$. With $T\le k\log_2n+O_{k,\mu_0}(1)$ and $\binom nk\ge(n/k)^k$ the rate follows, with $c$ depending only on $k,\mu_0,\delta$.
- Symbol: S2624 only cites S0420, S2260, S2261 for $s_{\mathbb R}$. The max over exact $m\times m$ matrices equals S4104's max over $r\le m$: bordering by a copy of the first row and column with the corner negated gives Smith form $\mathrm{diag}(N',2)$, so the ceiling is monotone. So the sealed $T$ is unambiguous.
- I read S4115's proof (Z4-note section 1) on the steps used here and found no fault, but S4115 is `proved`, not refereed.

## 5. Flags outside the batch

- S4115 is unrefereed, so S3913 cannot exceed `proved` effective status until S4115 is refereed.
- S3000 route 36 Theorem 2.1(3): same S0420 reading. For a triple with $e_1\ge e_{\mathrm{sh}}+3$ no nonsingular $3\times3$ row-submatrix exists; the form needed is S4104's maximal nonsingular submatrix.
- S3000 route 36 Theorem 2.1(2): "$b_{12}=1$ if $\delta=1$, $0$ if $\delta\ge2$" holds only for normalized phases; by S4080(5) the parity also depends on $\zeta_{12}$. The sealed text says only "unique forced", which is true.
- S3000 route 36 Theorem 2.1(3): the case $|T_{\mathrm{deep}}(x)|=1$ is omitted; it is empty off $U$ by S2240(2).
- W2-G note section 6 and the Description of S3913 still present the result as S2624 with $H_{\ge5}$; update them to S4115 with $H_{\ge3}$.
- W2-G note section 4 cites S2401 (refuted card, clause 1 stands); S4080 is the live citation. S3912 in the same section inherits this.
