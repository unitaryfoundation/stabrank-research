# Referee N92 (round 36)

Cards: S3874, S3876, S3877. Verdicts written before any History or referee file was opened.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3874 | Minor | yes | Every count checked. $M_{\mathrm{deep}}$ is undefined in S3870, read $|H_{\mathrm{deep}}|$. The proof cites refuted S2401 for $b_{12}$; S4080(5), in `uses`, gives it. |
| S3876 | Minor | yes | Direct use of S3000(3), checked to S4170. S3000 needs $k\ge2$; the sealed setting allows $k=1$, repaired in note 3 by a direct pairing. |
| S3877 | Correct | yes | Both parts follow from S3000(3) and S3876; the rates and $|\mathcal P|\le\binom M2$ check. |

## Clauses that stand

No card here is below Minor, so nothing to list.

## `uses` corrections

- S3874: none in the frontmatter. The Description should read S4080(5) where it writes S2401; S4080 is already listed. S3000 is invoked only for the definitions of the slices, keep it. S3872 appears only in a remark on the third piece and is rightly in `related`.
- S3876: none in the frontmatter. The Description should read S4080(1) where it writes S2401(1). If the coordinator keeps $k=1$ in range rather than reading $k\ge2$ into the setting, add S4170 (clause 1) for note 3.
- S3877: none. S0001 ($\chi$), S0041 ($D_k$), S0047 ($h$), S3000(3), S3870, S3876 are all invoked.

## Notes

**S3874.**
1. Ambient-low count. A point of $A_{12}$ in the locus has $T_{\mathrm{deep}}(x)=T\supseteq\{l_1,l_2\}$, so at most $M_{\mathrm{deep}}-2$ triples, two values of $a$, each slice of size $\le|A_{T,a}|\le2^{T_*}$. With $2^{d_{12}}\ge128M_{\mathrm{deep}}2^{T_*}$ this is $\le2^{-6}|A_{12}|$.
2. Covering. For $x\in Q\setminus U_{\le T_*}$ off $\mathrm{Ov}_4$, $|T_{\mathrm{deep}}(x)|\in\{2,3\}$. Size 2 gives $\hat c_{12}(\zeta)\tau_{l_1}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ (S2240(1), S3871), against $e_{12}=e_1-1\ge e_{\mathrm{sh}}+2$, $e_1-2\ge e_{\mathrm{sh}}+1$, or $e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+1$. The hypothesis $e_1\ge e_{\mathrm{sh}}+3$ is used exactly on the atom $-\zeta_{12}$. Size 3: $x\in\Omega_T^\circ$, which splits into the two slices by S4080(5), since $\omega_{12}^2$ constant means the parity of $\lambda_{l_1}\oplus\lambda_{l_2}$ is constant.
3. $|L|2^{T_*}\le\frac1{16}|A_{12}|$ from $2^{d_{12}-T_*}\ge16|L|+1$. So $|Q\setminus\mathcal A|\le\frac5{64}|A_{12}|$.
4. Even atom: on $H_{12}^{\mathrm{even}}$, $\bar\tau_{l_1}\tau_{l_2}=\zeta_0(-1)^{\hat q}$ with $\deg\hat q\le2$ (factor $1$ or $i(-1)^{\lambda_{l_1}}$). A nonempty level set is the support of a nonzero element of $\mathrm{RM}(2,d)$, $d=\dim H_{12}^{\mathrm{even}}\ge d_{12}-1\ge2$, so size $\ge2^{d-2}\ge\frac18|A_{12}|$. Hence $\frac8{64}-\frac5{64}=\frac3{64}$, and $\frac{32}{64}-\frac5{64}=\frac{27}{64}$ on a hyperplane.
5. The route's Theorem 5.1 proof is not the proof: it has $\frac1{32}$ and leans on S2804. The card's Description with W2-E-note section 6 is complete without them.
6. Slip: $M_{\mathrm{deep}}$ occurs in the sealed text, and S3870 does not define it (no occurrence there). S2805 and S3845 fix $M_{\mathrm{deep}}=|H_{\mathrm{deep}}|$, the only reading the proof fits.

**S3876.**
1. Cover. Each slice with $(T,a)\in\mathcal S$ lies in $A_{12}(T)$ and in $\mathrm{aff}(\Omega_{T,a}^\circ)\subseteq A_{T,a}$, hence in a maximal member of the family that applies. $\mathcal S$ is exactly the set of nonempty terms of S3000's locus, and the cover is of the full sets in $\mathbb F_2^n$. Then S3000(3) at $e_{\mathrm{sh}}=0$ has the sealed $T_*$, and subadditivity with $h_F(k)=D_k(\dim F)$ and monotonicity of $D_k$ give the display. S4080(1) gives a unique leader pair.
2. The black box, checked. Off $U\cup\mathrm{Ov}_4\cup$ locus, S3000's web equals $\mathbf 1_{\Lambda_k}$: $|T_{\mathrm{deep}}|=1$ is empty by S2240(2), $\le2$ by S2343(1) (edges have $\omega=-1$ when $e\ge e_{\mathrm{sh}}+3$, so differences of $c_l$ are in $\varpi^{-e_{\mathrm{sh}}}R$), and $3$ by the Smith step, with invariants dividing 2, so depth $\le e_{\mathrm{sh}}+2$. S4060 with $e=e_{\mathrm{sh}}+2$ then gives S3000(3), since $\frac k2(e+3)=\frac k2(e_{\mathrm{sh}}+5)$.
3. Range. S3000, S4060 and S4170 require $k\ge2$; S3876's setting is S2240's, with only $T_*\ge k$ (which excludes $k=0$). $k=1$ is the case where S0052 failed, so it was tried as a counterexample; it holds. Put $E=U\cup E_{\mathrm{ov},3}\cup E_{\mathrm{ov},4}$ and suppose $h_E(1)\le n-1$. The affine forms vanishing on $E$ have dimension $\ge2$, and only $1+\sum x_i$ vanishes on $\Lambda_1$, so some form has $f|_E=0$, $f(e_j)=1$. The flat $W=\{f=1,x_j=1\}$ misses $E$ and meets $\Lambda_1$ only in $e_j$, so $1=\sum_{x\in W}G(x)$. Each term has valuation $\ge\dim B-2-2\ge a_N-1$ by $v(\sum\tau)\ge d'$, a contradiction for $n\ge3$. For $n\le2$, $T_*\ge n$, so no high piece exists and $\Lambda_1\subseteq U$. Hence $n\le h_E(1)$, and subadditivity gives the display.

**S3877.**
1. Part 1: S3000(3) with the two loci as their own covers gives $\delta\binom nk\le|L|D_k(T_*)$, and $|L|\le\chi+B$. Rate: $a_N\le k\lceil\log_2n\rceil$, $D_k(d)\le(d+1)^k$, $\binom nk\ge(n/k)^k$; $k\ge3$ makes $B=O(n^2)$ lower order.
2. Part 2: S3876 with $|L|\le M$, $|\mathcal P|\le\binom M2$ (each member of $\mathcal P$ is the intersection of one pair) and $M+\binom M2\le M^2$ gives $\delta\binom nk\le(1+C)M^2D_k(\max(T_*,d_2^*))$.
3. Reading of the constants: part 2's constant also depends on the one hidden in $d_2^*=O(\log n)$, and part 1's threshold on $n$ on the one in $B$. That is the usual convention, not a defect.
4. The S0045, S0622 and $\omega(n^2)$ remarks are in the Description only, not sealed; the arithmetic there is right.

## Flags outside the batch

- S3870 does not define $M_{\mathrm{deep}}$, which S3874 uses.
- S3870's setting has no $k\ge2$, while S3000, S4060 and S4170 need it. Other cards "in the setting of S3870" that invoke S3000(3) inherit the gap; only S3876 is settled here.
- Descriptions of S3874 and S3876 still cite refuted S2401 as a proof step; the valid citations are S4080(5) and S4080(1).
- S3000's sealed Statement takes its notation from S2802 (refuted, superseded by S3879) and cites S2801(1). Only notation and the parity $b_{12}$ are used, and S4080(5) gives the parity; not chased further.
