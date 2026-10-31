# Referee batch N68

Date 2026-10-30. Cards: S2180, S2183, S2600, S2603, S2687, S3260, S3268, S3321.

Each verdict was reached before reading that card's History. `47-referee-round31-wave1-wave2-key-chains.md` was not opened. The Evidence notes on S2180, S2183 sit above History and were seen.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2180 | Wrong | no | Clause 2, first bullet: $n=k=1$, $\tilde s=(-1)^{xy}$, $\varphi=\mathbf 1$ gives $s'(\cdot,0)=r=\delta_0$, $d=1$, yet $\dim U=1\ne k-d=0$ and $2^d=2\ne\lvert\sigma\rvert^2=4$. |
| S2183 | Gap | unknown | Clause 1's Parseval step is reversed: it yields $\sum c\le\sum c^2$, always true. Every lift through $\mathbf 1_k$ meets the norm hypothesis. Sealed $M=2L+4$ contradicts the $4L+2$ listed basis at $L\ge2$. |
| S2600 | Correct | yes | Symplectic count re-derived: $Bu$ is uniform for $u\ne0$, each nonzero $u\in U$ contributes $2^{t_0-n}$. Integrality gives $2k-1$. The expansion into $2^t$ full-support states re-derived. |
| S2603 | Correct | yes | Overlap, crossover $c_*$, closed form, maximality for $k\le c_*n$ and the Stirling constant all re-derived; the local limit error at $k=\lfloor c_*n\rfloor$ is relative $O(1/n)$. |
| S2687 | Minor | yes | Clause 1 re-derived directly. Display follows from S3000(3) as in W3-D section 5. The $g_T^H$ sentence needs S4092(2) rerun at threshold $d_4$, $\mu_0=3$, which S4091 permits. |
| S3260 | Minor | yes | Both identities are set theory plus bijectivity on $W_T^{\mathrm{lock}}$. The sealed text drops "nonempty": $\widetilde A_{T,a}$ can be empty, and then it is no flat of the stated dimension. |
| S3268 | Minor | yes | Sealed excess bounds differ from the route's display, which is false; they hold by a two-line count. Sealed $d_0\ge d_3^*-1$, $c_{\min}$ are right. $\mathrm{mult}$ is undefined but has one natural reading. |
| S3321 | Minor | yes | Parity lock and injectivity re-derived from S3660, S3661 and (F3), (F4). Sealed "from S3320" points at a refuted card; read as the branches of S3660, all clauses hold. |

## 2. Clauses that stand

**S2180.**
- Clause 1 stands in full, with $\beta$ taken relative to an affine section $\tilde\alpha$ of $\alpha$.
- Clause 2 stands after replacing $2^{-k}$ by $\sigma^{-1}$ in the definition of $s'$ (the S1680 normalisation): $U$ is a linear subspace; $\alpha,\beta$ are linear; each active slice is $\mu_zX^{\alpha(z)}Z^{\beta(z)}r$ with $\mu_z\in\mu_4$.
- The third bullet ($d=0$) stands: vertical fibre dimension $0$ gives $\sigma\in\mu_4$ and $U=\mathbb F_2^k$.
- False: $s'(\cdot,0)=r$ under $2^{-k}$ unless $\sigma=2^k$; $\dim U=k-d$; $2^d=\lvert\sigma\rvert^2$.
- The true dimension is $\dim U=k+\dim\mathrm{supp}\,\tilde s-\dim W-h$ with $\lvert\sigma\rvert^2=2^h$. It gives $1$ on the counterexample.

**S2183.**
- Clause 2, the implication: if all but two fibres $\tilde s_l(x,\cdot)$ vanish and $\min_iv_\varpi(\tilde\alpha_{l_i})\le-3$, then $\tilde t(x,\cdot)=\mathbf 1_{F_x}$ and $c(x)\in\{0\}\cup\mu_4\varpi^{\mathbb Z_{\ge0}}$. It uses nothing about chains. The repair is in the notes.
- It applies as sealed on $N_0$, $N^m_a$, where two pieces really are the active ones.
- The final "in particular" stands only on atoms where the second bullet holds.
- Clause 1 stands with the inequality turned round: if $\|b_z\|\ge\|b_0\|$ for all $z$, then $\sum c\ge\sum c^2$ and $c$ is $0/1$. That is the S1683(a) mechanism.
- The Parseval identity itself stands.

## 3. `uses` corrections

- **S2180.** S0144 is listed for the normal form $\lambda i^{\ell}(-1)^q$, but sealed S0144 is the even cancellation lemma and says no such thing. Replace it with S0001 (Description holds the normal form). S1320 is never needed beyond S1680. S0373 and S1680 are invoked and listed.
- **S2183.** Add S0373 (a fibre of a stabilizer state is a stabilizer state) and S4181 (depth at most $2$ in the pair, which is the fact clause 2 needs). S0144 is cited as "S0144(3)", a clause that does not exist; the Gauss-sum fact needs S1320(1) plus constant modulus. "S1680(4)" does not exist either; Parseval is in the Description of S1683. S0921 is cited for rank-2 depth, which it does not state; keep it only for $\chi(t)\le2L+2$. Listed, never invoked: S0165 (its (1) is not what is cited), S0381, S1545 (cited for a bound that is S0921's).
- **S2600.** None.
- **S2603.** None. Extent duality and multiplicativity are literature.
- **S2687.** W3-D section 5 uses S3000, S2687(1), and facts on $h$ from S0041, S0047. Add S0041, or leave it to S0047. S4092 at threshold $d_4$ needs S4091, already below S4092. Listed, never invoked by the surviving proof: S2140, S2142, S2242, S2343 (only in the invalid route step). Sealed text names S2401 (refuted) and S2422 (deprecated); `uses` rightly holds S4080, S4092.
- **S3260.** Listed, never invoked: S0740, S2943, S3000. S2260 only supplies the setting. S2940 is the one real use (the $z_r$ are affine).
- **S3268.** S3260 is never invoked. The bound $c_j\ge c_{\min}$ uses $\dim A_{T_j}\le T_*^{(4)}+2$ from the definition of jump 4-cells in S3267, which is `stated`. Inline the definition or add S3267 and accept the conditional status.
- **S3321.** None. S3320 is correctly absent from `uses`, though the sealed text names it.

## 4. Notes

**S2180.** Check for $n=k=1$, $\tilde s(x,y)=(-1)^{xy}$ (CZ on $\lvert{+}{+}\rangle$), $\varphi=(1,1)$:
- $\Phi_\varphi\tilde s=2\delta_0$, so $r=\delta_0$, $\sigma=2$, $W=0$.
- $s'(x,z)=\frac12\sum_y(-1)^{(x+z)y}=\delta_{x,z}$. So $s'(\cdot,0)=r$ exactly as sealed, and $s'(\cdot,1)=Xr\ne0$.
- Thus $U=\mathbb F_2$. But $\mathrm{supp}\,\tilde s=\mathbb F_2^2$ gives $d=1$, so $k-d=0$. If $d$ is read off $\lvert\sigma\rvert^2$ instead, then $d=2\notin\{0,1\}$.
- It is a real lift: $\tilde t=\frac12(\mathbf 1+\tilde s)$ is $0/1$ with $\Phi_\varphi\tilde t=(2,1)=r_1+r_2$, for $r_1=\mathbf 1$, $r_2=\delta_0$ independent (S1680).
- Second example: $\tilde s=(-1)^{y_1y_2}$, $k=2$: $\sigma=2$, $d=2$, $U=\mathbb F_2^2$, and $s'(\cdot,0)=\frac12r$.
- The route's $\|s'(\cdot,z)\|^2=2^{-d}\|r\|^2$ is credited to S1680(2), which gives equal norm to $r$ in its own normalisation. The sealed $2^{-k}$ is also not S1680's $W$.
- The polarisation in clause 1 omits the cross term $(-1)^{\ell(v)\ell_0(w)}$ from $i^{\ell}$; it is affine in $a$, so clause 1 is unharmed.

**S2183.**
- Clause 1. Parseval gives $\sum_z\|b_z\|^2=2^{-k}\sum_xc(x)$, and the hypothesis gives $\le2^{-k}\sum_xc(x)^2$. So $\sum c\le\sum c^2$, true of every non-negative integer vector. Route line 127 then asserts the opposite inequality.
- The hypothesis is empty: $\lvert\sum_y(-1)^{z\cdot y}\tilde t(x,y)\rvert\le\sum_y\tilde t(x,y)$ pointwise, the $B_z$ bound of S1680. So clause 1 really says that no lift through $\mathbf 1_k$ has all $b_z\in V$, which is an open case of S1546.
- Test object: $t_0,t_1\in V\cap\{0,1\}^{2^n}$, $\tilde t=t_0\otimes\delta_0+t_1\otimes\delta_1$, $c=t_0+t_1$, $b_1=\frac12(t_0-t_1)\in V$. Parseval excludes nothing here; only $\chi(c)=M$ could, and S0921 only gives $\chi(c)\le4L+4$. I cannot certify $\chi(c)=M$ by hand, so this is no counterexample.
- Parameters. $\mathcal B$ has $4L+2$ elements; S0662, S0663 give $M=4L+2$, $a_{\max}=2L+2$. Sealed $M=2L+4$, $e=L+3$ fit only $L=1$, which the card excludes. Pieces are independent (triangular by level), so at $L\ge2$ the setup has no instance and is vacuous as written. "Unknown" refers to the corrected reading.
- Clause 2 repair (replaces S0921). Let $t=\alpha_1s_1+\alpha_2s_2$ be $0/1$ with $s_1,s_2$ independent, supports $A_1,A_2$. A point of $A_1\setminus A_2$ forces $\alpha_1\in\mu_4$, then $v(\alpha_2)\ge0$ on $A_2$. If $A_1=A_2$, pick $\rho=s_2/s_1$ with two values: $\alpha_2=(w-w')/(\rho-\rho')$ with $w,w'\in\{0\}\cup\mu_4$ has $v\ge-2$, and so has $\alpha_1$. This is S4181's "depth $\le2$ in the pair". $e^{\min}$ alone would not do: it is a minimum over decompositions.
- "Only two basis elements" fails on $H^m_a$ in the level reading: $F^{m-1}_a\times(m-1)$ carries $u'^{m-1}_a$ (or $u^0,u'^0$), and $B^{m-2}_a$, $B^{m-1}_a$. The referee note above History says the same. The parentheticals "when $L\ge k$" and on $H^1_a$ have no proof in the route; $h_l\ge0$ only deepens valuations.
- The last sentence drops "deep": on $N^L_a$ the presented coefficient has $v=-2$, so the second bullet can fail there.

**S2600.** $2^t=\lvert\{u\in U:Bu\in v_s(u)+U^\perp\}\rvert$ checked from $(u,0)\in G_{D_B s}$ iff $(u,Bu)\in G_s$. Uniformity of $Bu$: the column for a pivot of $u$ is free, diagonal entry included. $n=1$ check: $\lvert+\rangle$ gives $(2+1)/2=2-\frac12$. The expansion: extend the phase by an affine projection onto $A$, multiply by $\mathbf 1_A=2^{-t}\sum_{w\in A^\perp}\pm(-1)^{w\cdot x}$; $D'_j$ may contain $Z$ gates, which the sealed "diagonal-Clifford" allows.

**S2603.** $F_S$ from the six overlaps. $2c^2-2c+\frac14=0$ gives $c_*$. Duality: $\lvert\langle\omega|\psi\rangle\rvert\le\|c\|_1\sqrt{F_S(\omega)}$. On $[c_*,\frac12]$, $c^k(1-c)^{n-k}$ is non-increasing since $k/n\le c_*$, and $F_S$ increases. Stirling: with $\hat p=k/n$, $\binom nkc_*^k(1-c_*)^{n-k}=(2\pi n\hat p\hat q)^{-1/2}e^{-nD(\hat p\|c_*)}(1+O(1/n))$, $nD=O(1/n)$, $c_*(1-c_*)=\frac18$.

**S2687.**
- Clause 1. At $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, $\sum_{l\in T}c_l\tau_l(x)\in R$. Then (1) is residue parity. For (2), $\tau_2=-\tau_1$ at $x$ leaves $c_{l_3}\tau_{l_3}(x)\in R$, impossible; $\delta\ge3$ forces $\tau_2=-\tau_1$ mod $\varpi^3$. For (3), $\ell_{12}(x)=1$ if $\delta=1$, and $\ell_{12}(x)=0$ if $\delta=2$.
- Display. W3-D section 5 checked: $\dim A_T\le T_*+2\le d_{\mathrm{cut}}(3)$ places every ambient-low atom in $E_3$; $E_4$ covers both readings of "inclusion-maximal". $h$ subadditivity finishes.
- The $g_T^H$ sentence. Take S4092(2) with $T_*:=d_4$, $\mu_0=3$, so $d_{\mathrm{cut}}(4)=d_4$ and the bound is $d\ge d_4+\lceil\log_2M\rceil+11$, as sealed. "No 4-intersection above $d_4$ in $A_T$" gives flat-closed and the superset bound. The conclusion does not see the threshold, since $A_T$ minus all other flats is the same set. Over route threshold $T_*$ the sealed $d_4$ does not fit, hence Minor.

**S3260.** Clause 1: $T\subseteq T_{\mathrm{deep}}(x)$ and $\lvert T_{\mathrm{deep}}(x)\rvert\le m$. Clause 2: $x\in\widetilde A_{T,a}\setminus A_{T,a}$ has $z(x)=a'\notin W_T^{\mathrm{lock}}$, so $\Omega_{T,a'}^\circ=\emptyset$ and (1) applies. Disjointness: same $T$ by bijectivity; $T\ne T'$ by $\lvert T\cup T'\rvert\ge m+1$. Empty case: real phases give $z\equiv0$, so at $m=3$, $\Pi_{\mathrm{free}}=z_2$, $a=(0,1,0)$, $\widetilde A_{T,a}=\emptyset$. The route carries the word "nonempty"; the card lost it.

**S3268.** Let $\mathrm{mult}(x)=\lvert\{j:x\in E_j\}\rvert$, $P=F_0\cap\mathrm{Ov}_5$. Off $P$, $\mathrm{mult}\le1$. So $\sum_{x\in P}\mathrm{mult}\ge\sum_j\lvert E_j\rvert-(2^{d_0}-\lvert P\rvert)$, which is the mass bound; it survives points of $P$ with $\mathrm{mult}=0$. Then $\mathrm{mult}\le r$ gives the factor $\frac1{r-1}$; $r=1$ never has $\sum2^{-c_j}>1$. The route's display $\lvert P\rvert\ge\sum_j\lvert E_j\rvert-\lvert F_0\rvert$ fails for $E_1=E_2=E_3=F_0$. $\dim A_S\ge d_3^*+1$ gives the sealed $d_0\ge d_3^*-1$, sharper than the route.

**S3321.** Same $\zeta$: $\delta_{34}=1$, $\eta=\pm i\eta^*$, and residues $\epsilon,-i\epsilon$ of $\varpi^{e_4}\tilde c_{123}$ give opposite parity of $\zeta_{34}$. Different $\zeta$: $\delta_{13}=1$, $\eta^*(-i)=-i\eta^*(+i)$, and $\eta/\eta^*$ has one parity on both, so $\eta$ differs in parity. (F3), (F4) checked by hand, including $(1-i)/\varpi=-i$. Clauses 1 to 3 follow since the slices partition $\Omega_T^\circ$. S3320's congruence for $\zeta_{34}$ has a spurious $i$, so read $\zeta_{34}$ as the ratio $\tau_{l_4}/\tau_{l_3}$ of S3660.

## 5. Flags outside the batch

- S2181, S2182 share route 26's dangling citations "S0144(3)", "S1680(4)", and S2182 carries the same "uniform fibre dimension $d$" reading as S2180.
- Route 01 Theorem 6.2's last display is false as written; S3268 sealed a corrected form, so any user citing the route should cite the card.
- S3260's route defines $C_T^{\mathrm{deep}}$ with shallow avoidance and puts high shallow flats in $U_{\le T_*}$; S2240 and route 04 do neither. Each is consistent alone, but mixing them changes $\Omega_{T,a}^\circ$. The route's claim that shallow flats have dimension at most $T_*$ is not used.
- S3268 is `refereed` while the definition it needs sits in S3267, `stated`.
- S2183's route Remark 4.2 and S1545 both treat $\chi(c)=M$ as open for lifted $c$; S2183(1) should not be cited as settling any part of S1546.
