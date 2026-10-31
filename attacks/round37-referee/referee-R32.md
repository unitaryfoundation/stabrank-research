# Round 37 referee R32

Referee: Claude (batch R32). Date 2026-10-31. Cards: S4112, S4116, S4118, S4121, S4123, S4124. Nothing was run; every check is by hand.

Process: batch cards were read only up to `## History`. I read the History of `uses` cards, which shows verdicts on those cards only. Referee files opened were the cards' own pointers: N04, N07 in the part on the root, and for N05, N06 only the lines naming the root. Z4 and Z5 notes are pointers too.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4112 | Correct | yes | Overlap count gives a code of dimension $2^t$, $Z^h$ gives the support, a level set of density $\le\frac34$ gives Kraft $\frac14$ and the codimension, clause 3 is counting. |
| S4116 | Minor | yes | Every clause re-derived from S4080, S4026, S4115, S4220, S2620, S4061, S3906. Slip: $\Gamma_2^{\mathrm{deep}}$, $r_{\mathcal K}$ undefined, and S2342(3) needs component depth $\ge3$, which S2342(2) supplies. |
| S4118 | Correct | yes | S2400(1), S4026, S4080(1) at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$ give clause 1 and the inclusion. The in-particular follows from S2342(2),(3) along edges of $\widehat G_{\ge e_{\mathrm{cut}}+3}$. |
| S4121 | Correct | yes | S4170(4) at $e=2,0$ gives clause 1, S3906 the rate. The $\mathbb Z_4$ coordinate on $R/\varpi^3R$ gives clause 3, rechecked on all units and on small cells. |
| S4123 | Correct | yes | Direct covers plus Reed-Muller give each bound. $d_4'$ covers S2681(4c). $\hat q_{12}\equiv\ell_{13}$ and $r_{12}=0$ recomputed. Last sentence: S2400, S2342(2), S2682(2). |
| S4124 | Correct | yes | Mod $\varpi^2$ reduction gives $b$, the identity $i^{\lambda'-\lambda}=i^s(-1)^{s\lambda}$ the ratios, degrees $2+1+2$ give $5$, S4171(1) the slice bound. Numerics $D_3(14)=470$, $D_5(20)=21700$ checked. |

## 2. Clauses that stand

All six are Correct or Minor with "yes": every clause stands.

## 3. `uses` corrections

- **S4112.** None needed. The proof is self-contained; S4261(1),(2) at $r_{12}=0$ is the carded form of its overlap fact and could be added as an edge.
- **S4116.** S2240, S2400 are not invoked directly, only through S4080, S4115. S2343 supplies the root and component language and could be listed; it is reached through S4115. S0047 ($h$) is likewise reached through S4115, S4062.
- **S4118.** None needed.
- **S4121.** S0620 is listed, but only S4170(4) is needed for the threshold.
- **S4123.** Add S2620, the only definition of $\rho_T$ in reach. S4262, S4261 are needed only for $\widetilde B_\tau$, $r_{ll'}$; the density is proved directly in Z5.
- **S4124.** None needed. S4171(1) is the layer-section bound that the Description and Z5 call S0065 Lemma 2.1.

## 4. Notes

**S4112.** Clause 1: $|\langle s_1,s_2\rangle|^2=2^{-n}\sum_{g\in G_1\cap G_2}\varepsilon_1\varepsilon_2(g)$, so a non-zero overlap forces $|S_\cap|=2^{-t}2^n$; this agrees with S4261(2). Constancy gives the overlap $2^{-t}$, with $A_{12}\ne\emptyset$ from the header. Extending $S_\cap$ to a maximal group gives a stabilizer basis of the code. $\chi$ of a space is not defined in S0001; maximum over vectors and size of a spanning stabilizer set are both $\le2^t$. Support: $h\perp\mathrm{dir}(A_{l_1})+\mathrm{dir}(A_{l_2})$ and $x_0\in A_{12}$ make $(-1)^{h\cdot x_0}Z^h$ fix both states; with non-empty $A_{12}$ the affine hull is $x_0+\mathrm{dir}+\mathrm{dir}$.
Clause 2: $i^{\lambda_2-\lambda_1}=i^{\lambda_1\oplus\lambda_2}(-1)^{\lambda_1(1+\lambda_2)}$, so the ratio has the stated shape. The cases $W_{12}=\emptyset$ and $-c_{l_1}/c_{l_2}\notin\mu_4$ only strengthen the cover. At most $r-2$ terms sum to $\ge\frac14$, so one is $\ge\frac1{4r}$. Clause 3: $M-2\ge1$ other flats at each point. The N04 example has $W_{12}\cap\Lambda_4\ne\emptyset$, so it is outside clause 2.

**S4116.** (a), (b): cutoff $2$ in S4080, S4026 makes the deep web $H_{\ge3}$ and the cell $C_T^{\ge3}$; $T_*\ge k$ holds. Strict ultrametric gives $v_\varpi(c_{l_1}-c_{l_2})=-e_3$. Repair of the Description: $\Gamma_2^{\mathrm{deep}}$ is $G_2$ of S2342(3) at $e_{\mathrm{sh}}=0$ and $r_{\mathcal K}$ is a root as in S2343. S2342(3) covers components of depth $\ge3$ only. Each edge at a vertex of depth $\ge3$ joins equal depths by S2342(2), so $\mathcal K(l_j)$ has constant depth $e_1\ge6$. If $l_1,l_2$ were in one component then $c_{l_1}-c_{l_2}\in R$, against $-e_3\le-3$. The last equality holds mod $R$.
(c): off $U$ and off $H_{\ge3}\setminus T$, $r_{\mathrm{deep}}=r_T$ since $\hat c_l=0$ off $H_{\ge3}$. The bad set lies in at most $M$ sets of size $\le2^{T_*}$, against $2^{d-6}>2^{T_*+2}M$. $V=\mathrm{span}\{\tau_{l_j}\mathbf 1_{A_{123}}\}$ has $\varpi^2L_V\subseteq L_S(V)$ by S4220 and S0100, and $\varpi^2r_T\in L_V$.
Clause 2: S4061 and subadditivity of codimension. Clause 3: S4115(2) with $E_{\mathrm{ov}}=\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U$; $T_*(2)=a_N-1+\lceil5k/2\rceil$; $M+\binom M3\le M^3$; $(n/\log n)^{7/3}/n^{2.33}\to\infty$; $k/(2+\epsilon)\ge1$. The $\mu_0=3$ bullets read $e_*=e_{\mathrm{cell}}^*(3)$ throughout.

**S4118.** Cell $C_T^{H'}$ read as in S4080; at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$ it is $C_T^{\mathrm{deep}}$. $e_{\mathrm{diff}}\le e_1-3$ follows from normalization, with $-\infty$ when $c_{l_1}=c_{l_2}$. $e_3\ge e_1$ means $1$ or $3$ leaders, empty by S2400(1). $\delta\ge3$ is S4026. An edge of $\widehat G$ is a deep 2-cell at cutoff $e_{\mathrm{cut}}$ with both depths $\ge e_{\mathrm{cut}}+3$, so S2342(2) applies; sum along paths. Inclusion: a point outside the last set has exactly three active pieces of $H_{\ge e_{\mathrm{cut}}+1}$, S4080(1) gives $T\in\mathcal T_{2+1}$ with $e_1\ge e_{\mathrm{cut}}+2$, then split on $\dim(A_{l_1}\cap A_{l_2})$ and on $\dim A_T$. Dropping the Moreover clause removes N05 E4.

**S4121.** Clause 1: S4170(4) with $T=T_*$; $H$ is exactly $\{d_l>T\}$, and $U\subseteq\mathrm{cl}_k(U)$ gives $\Lambda_k\subseteq\mathrm{cl}_k(U)$. The N06 example ($n=18$, $T_*=17$, $M=818$, $|L|=816$, $D_3(17)=834$) agrees. Clause 2: S3906, contrapositive; valuations are integers. Clause 3: $R/\varpi^3R=\mathbb Z_4\cdot1\oplus\mathbb Z_2\cdot\varpi$ checked. Values: $a(1)=a(-i)=1$, $a(-1)=a(i)=-1$; $a(\varpi\tau)=0,0,2,2$ on $1,-1,i,-i$; $a(\varpi^2\tau)=2$. So $a(\tau)=1-2(\lambda\oplus q)$. A constant from $\mu_4$ moves $\lambda$ by a constant and $q$ by an affine function of $\lambda$. $C$ is even on a non-empty cell. Tests: $c_1=c_2=\frac12$, $\tau_2=(-1)^q$ gives $P=1+q$; $c_1=c_2=\varpi^{-1}$, $\tau_1=1$, $\tau_2\in\{-1,i\}$ gives $P=\lambda$. $C_T^H$ read as in S2402.

**S4123.** $e_1\ge e_{\mathrm{sh}}+3$, and $E_{\max}\ge3$ is automatic. Clause 1, bullet 1: covered set $\le(M-3)2^D$, $D=\max(T_*,d_4)$, so $d\le D+\lceil\log_2M\rceil$, better than sealed. Bullet 2: $\ell_{12}\equiv0$ empties the deep cell by S2681(2). Bullet 3: on $C_T^{\ge e_1-2}\setminus U$, $\tau_1+\tau_2+\varpi\tau_3\equiv0$ mod $\varpi^3$; with $\rho=\tau_2/\tau_1=i(-1)^{\hat q_{12}}$ the cases $\hat q=0,1$ give $\tau_3/\tau_1\in\{\pm1\},\{\pm i\}$, which is $\hat q_{12}=\ell_{13}$. Then Reed-Muller with $d_4'$. $r_{12}=0$: the second difference of a $\mathbb Z_4$ exponent $f=\lambda+2q$ is $2\widetilde B_\tau$ mod $4$, so $\widetilde B_{\tau_2}-\widetilde B_{\tau_1}$ is the form of the ratio $i(-1)^{\ell_{13}}$, zero on $\mathrm{dir}(A_{123})$.
Clause 2: density $\frac14$ by the three cases of Z5; $H_{\ge e_1-2}=H_{\ge e_3}$ at $\delta=2$; $e_1\ge e_{\mathrm{sh}}+4$ holds. $\rho_T\le2$ from $\tau_2=\tau_1$, with $\rho_T$ as in S2620. Clause 3: both atoms miss $Q_{12}(-1)$. Last sentence: S2400(1) excludes $e_3\ge e_1$, then $e_1\ge e_{\mathrm{sh}}+3$, S2342(2) gives the difference, and S2682(2) excludes $\delta\ge3$. N07 E1 has $d_4'=9$, so the threshold is $17>10$. E2 has $\delta=3$ and an empty 2-cell. Neither applies. Flat-closure is never used.

**S4124.** $\varpi^{e_1}\sum c_{l_r}\tau_{l_r}\in\varpi^{e_1-e_{\mathrm{sh}}}R\subseteq\varpi^2R$ since $e_1\ge e_{\mathrm{sh}}+2$. Mod $\varpi^2$: $\tau_1+\tau_2+\varpi^\delta\tau_3\equiv0$, so the ratio is $\pm i$ at $\delta=1$ and $\pm1$ at $\delta\ge2$. $\lambda'=\lambda\oplus s$ gives $\lambda'-\lambda=s(1-2\lambda)$ in $\mathbb Z$, hence both displays, with $s=b$, $s=L_3$. $L_3\tilde\lambda_{l_1}$ has degree $\le2$. Clause 2: only $T$ is active on $C_T^H\setminus U$, $g=\tau_1G(\hat q_{12},L_3,\hat q_{13})$, and a monomial has degree $\le2+1+2$. Clause 3: Reed-Muller against S4171(1). $D_3(14)=470<512$; $D_5(20)=21700<32768$; $D_k(d+1)\le2D_k(d)$. Cells read as in S4080, S2402. The target is $\mathbf 1_{\Lambda_k}$, so N07 E4 does not apply.

## 5. Flags outside the batch

- $\Gamma_2^{\mathrm{deep}}$ has no definition in any card Statement (pattern search negative); S2342(3) calls it $G_2$. S4115, S2682 and S4116 use it.
- S4123's sealed text points to refuted S2341 for $r_{ll'}$; S4262 has the same definition, so nothing changes.
- S4026 and S2682 keep the sealed setting or citation S2401; S4080 is the live statement.
- Z5 note and S4124's Description cite S0065, S0052 by name; S4171(1), S4170(4) are the live statements. S4116's Description names S0183 where `uses` has S4220.
