# Line 01: linear merge law (round 59)

Status: DONE. BK$^*$, BK$^*_{\dim}$ and TG$'$ are not proved; window unchanged. PROVED:
- Remark 1 is correct: BK$^*_{\dim}\Rightarrow$TG$'$, and BK$^*\Rightarrow$BK$^*_{\dim}$.
- A linear kernel law: growth $\ge$ expected kernel dimension of any distribution of good admissible maps; the kernel splits into kills, merges and dependences; RB and S38252 are its kill part.
- Slice-space bounds and a linear version of the S38334 barrier.
- A pair-merge lemma: merges occur at rate $\le2^{-\min r}$, and Pauli partners merge at exactly $\frac{1-p}{2^r+1}$.
- A **code-skeleton law** (RB for arbitrary bases of the span), which sees closed Pauli-partner classes at the product rate $\frac13$.
- Stall rigidity: a stalled optimal span is nearly skeleton-free across every block.
- $T\otimes T$ calibration: the absorbing span is $\mathrm{span}\{TT,ZT\,ZT\}$, a magic product skeleton.
- Weaker witness target BK$^*_\theta$ (kernel fraction $cm^{-\theta}$) $\Rightarrow$ PG$_\theta\Rightarrow$ S0023, implied by BK$^*_{\dim}$.

OPEN: BK$^*_\theta$ (smallest), and its block-bra form SK$_\theta$, the rigidity statement whose positive resolution finishes. No claim is NORM-BASED.

## 0 Inputs read

- `attacks/round59-bk-star/00-brief.md` (full).
- Round 58: `cards-08/S38501-...` (BK$^*$), `cards-08/S38502-BK-star-implies-TG-prime.md`; `08-referee-03.md` (full: RB, exact product kill probability, BK, BK$^*$); `01-near-full-rigidity.md` (full) and `05-referee-01.md` (full); `03-uncertainty-on-the-new-block.md` (full); `02-tower-across-heights.md` §1.4-§2 (TG$''$ S38297, PG$_\theta$ S38299, S38300); `07-referee-02.md` §1.4-end; `README.md`.
- Ledger: `ledger/TEMPLATE.md`; `ledger/INDEX.md` rows S0001-S0005.
- Not read: the card files of S38190, S38191, S38297, S38299 (exact names unknown, no Glob). Their Statements are used as quoted in S38502 and in `02-tower-across-heights.md` §1.6, §2, which referee 07 checked.

No Bash, no code, no numerics, nothing 2-adic. Nothing here is NORM-BASED: no claim uses S2303 or Sinha-Lovitz.

## 1 Claims

### 1.0 Setting and notation

$C$ is a block of $m$ qubits, $R$ the rest; $W=W_m=\sum_{i\in C}|e_i\rangle$ (unnormalized), $E=\{e_i\}$; $\Phi=W\otimes\Psi$, $g=\chi(\Psi)$. For the tower, $\Phi_j=W_m^{\otimes j}$ and $r_j=\chi(\Phi_j)$.

- A *stabilizer span* is a subspace spanned by stabilizer states. An *optimal span* of $\Theta$ is a stabilizer span containing $\Theta$ of dimension $\chi(\Theta)$, i.e. the span of an optimal decomposition (optimal decompositions are linearly independent: a dependent one has a proper spanning subset).
- *Admissible* $F$: a linear map that sends every stabilizer state to a stabilizer state or $0$ (as in S38250, S38501). $F$ is *good* for $\Phi=W\otimes\Psi$ if $\chi(F\Phi)\ge\chi(\Psi)$.
- For $T$ linearly independent with span $V$ and admissible $F$: $\mathrm{Kill}(F)=\{t:Ft=0\}$, $N(F)=|T|-|\mathrm{Kill}(F)|$, $\rho(F)$ = number of distinct rays among the nonzero $Ft$.
- For a stabilizer state $t$ on $C\cup R$ I use line 03's conventions (S38330, S38331): $r_t$ its entanglement across $C|R$; $L_t$ its $C$-local group (isotropic, $\dim L_t=m-r_t$) with sign character $\chi_t$; $L^R_t$ its $R$-local group ($\dim|R|-r_t$). New: $Y_t\subseteq\mathcal H_R$, the *$R$-slice space*, the span of all slices $\langle x|_Ct$; it is the joint eigenspace of the signed $L^R_t$, of dimension $2^{r_t}$. (Line 01's "frame" is a different object.)
- $\theta_t$: the symplectic isomorphism $L_t^\perp/L_t\to(L^R_t)^\perp/L^R_t$, $g_C\mapsto g_R$ for $g_C\otimes g_R\in G_t$ (standard Schmidt form of a stabilizer state). For a stabilizer state $\sigma$ on $C$ with Lagrangian $S_\sigma$: $\bar S^{(t)}_\sigma=((S_\sigma\cap L_t^\perp)+L_t)/L_t$, a Lagrangian of $L_t^\perp/L_t$ (symplectic reduction).

### 1.1 Remark 1 checked: BK$^*_{\dim}$ suffices (PROVED; cards S38600-S38603)

**Lemma LC (linear contraction count, S38600).** If $V$ is a stabilizer span, $\Theta\in V$ and $F$ is admissible, then $\chi(F\Theta)\le\dim F(V)$; equivalently $\dim(V\cap\ker F)\le\dim V-\chi(F\Theta)$.

*Proof.* $V$ is spanned by stabilizer states $t$, so $F(V)$ is spanned by the nonzero $Ft$, which are stabilizer states; a spanning set contains a basis, so $F\Theta\in F(V)$ is a combination of $\dim F(V)$ stabilizer states. $\square$

This is S38250(i) with kills replaced by the kernel. Consequences (all PROVED):
- (a) **Remark 1 is correct.** If $V$ is an optimal span of $\Phi_{j+1}$, $F$ is admissible with $\chi(F\Phi_{j+1})\ge r_j$ and $\dim F(V)\le(1-\delta')\dim V$, then $r_j\le(1-\delta')r_{j+1}$. This is the proof of S38502 with "rays" replaced by "dimension". Conjecture BK$^*_{\dim}$ (S38601) is BK$^*$ with this replacement; BK$^*_{\dim}\Rightarrow$TG$'$ (S38602).
- (b) BK$^*\Rightarrow$BK$^*_{\dim}$ (S38603): an optimal $T$ is a basis of $V$, and $\dim F(V)\le\rho(F)$ (one representative per ray spans). The converse fails in general: three pairwise non-parallel images can be dependent.
- (c) BK$^*_{\dim}$ depends on $V$ only, not on the optimal basis $T$ chosen in it.
- (d) Near-optimal spans: if $\dim V\le(1+\eta)\chi(\Phi_{j+1})$ and $\dim F(V)\le(1-\delta')\dim V$, then $r_{j+1}\ge r_j/((1-\delta')(1+\eta))$, a gain whenever $\eta<\delta=\frac{\delta'}{1-\delta'}$ (so $\eta<\delta'$ suffices, as the coordinator says).
- (e) If $\chi(F\Phi)\ge\chi(\Phi)$ (e.g. $F\Phi=\Phi$, the block parity projector, or a Clifford symmetry of $\Phi$), LC gives $\dim F(V)\ge\dim V$: $F$ is injective on every optimal span. BK$^*_{\dim}$ needs $r_j\le\chi(F\Phi_{j+1})<r_{j+1}$.
- (f) **Gain factorization.** For an optimal span $V$ and good $F$,
$$\frac{r_{j+1}}{r_j}=\underbrace{\frac{\dim V}{\dim F(V)}}_{\text{collapse}}\cdot\underbrace{\frac{\dim F(V)}{\chi(F\Phi_{j+1})}}_{\text{waste}}\cdot\underbrace{\frac{\chi(F\Phi_{j+1})}{r_j}}_{\text{image gain}},$$
each factor $\ge1$ by LC. BK$^*_{\dim}$ asks the collapse factor to be $\ge\frac1{1-\delta'}$ for one good $F$. Referee 08's risk (growth from wasteful contractions) is growth carried by the second factor for every good $F$.

### 1.2 The kernel-dimension law (PROVED; card S38604)

**Theorem LK.** Let $V$ be a stabilizer span, $\Theta\in V$, $h\ge0$, and $\mathcal D$ a probability distribution on a finite set of admissible maps; put $q=\Pr_{F\sim\mathcal D}[\chi(F\Theta)\ge h]$.
- (i) $\dim V\ \ge\ q\,h+\mathbb E_{F\sim\mathcal D}\dim(V\cap\ker F)$.
- (ii) If $T$ is a basis of $V$ made of stabilizer states, then for every admissible $F$
$$\dim(V\cap\ker F)=|\mathrm{Kill}(F)|+\big(N(F)-\rho(F)\big)+\big(\rho(F)-\dim F(V)\big),$$
with all three terms $\ge0$ (kills, merges, higher dependences).
- (iii) If $U_1,\dots,U_k\subseteq V$ are subspaces whose sum is direct, then $\dim(V\cap\ker F)\ge\sum_l\dim(U_l\cap\ker F)$. In particular, for any basis $B$ of $V$ (arbitrary vectors, not only stabilizer states), $\dim(V\cap\ker F)\ge|\{v\in B:Fv=0\}|$.
- (iv) If $\mathbb E_{\mathcal D}\dim(V\cap\ker F)\ge(\delta'+1-q)\dim V$, some $F$ in the support with $\chi(F\Theta)\ge h$ has $\dim(V\cap\ker F)\ge\delta'\dim V$. Conversely a single such $F$ is a point mass. So the averaged and pointwise forms of BK$^*_{\dim}$ agree up to the loss $1-q$.

*Proof.* (i) Rank-nullity, $\dim V=\dim F(V)+\dim(V\cap\ker F)$ for each $F$. Average it, and use LC: $\mathbb E\dim F(V)\ge\mathbb E[\mathbf 1\{\chi(F\Theta)\ge h\}\chi(F\Theta)]\ge qh$. (ii) Identify $V$ with $\mathbb C^T$. The kernel of $a\mapsto\sum_ta_tFt$ contains $\mathbb C^{\mathrm{Kill}(F)}$, and the quotient is the relation space of the $N(F)$ nonzero images, of dimension $N(F)-\dim F(V)$. One representative per ray spans $F(V)$, so $\rho(F)\ge\dim F(V)$. (iii) The spaces $U_l\cap\ker F$ lie in $V\cap\ker F$ and their sum is direct. (iv) $\mathbb E[\mathbf 1_{\rm good}\dim(V\cap\ker F)]\ge\mathbb E\dim(V\cap\ker F)-(1-q)\dim V$. $\square$

**Instances.** Take $\Theta=W\otimes\Psi$, $h=g$, and $V$ the span of an independent decomposition $T$, $K=|T|$.
- Uniform stabilizer bras on $C$: $q\ge1-\frac{40}m$ (S38331(iii)), and the kill term averages to $\sum_tp_t$. This gives
$$K\ \ge\ \Big(1-\frac{40}m\Big)g+\sum_tp_t+\mathbb E_\sigma\big[(N-\rho)+(\rho-\dim\langle\sigma|_CV)\big].$$
That is Theorem RB (S38332) plus a merge term and a dependence term.
- Line 01's distribution (S38252: $\langle e_i|$ with weight $\frac37$, $\langle e_i|+\alpha\langle e_i+e_j+e_k|$ with weight $\frac47$) has $q=1$:
$$K-g\ \ge\ \frac17\sum_t2^{-r_t}-\frac{3K}{7(m-1)}+\mathbb E\big[(N-\rho)+(\rho-\dim F(V))\big].$$
- Flat bras over $H_I$ (odd-weight strings supported in $I$) with a $\mathbb Z_4$-quadratic phase $\sigma$ are good iff $\sum_{i\in I}\overline{\sigma(e_i)}\ne0$. This always holds for $|I|$ odd: a sum of an odd number of fourth roots of unity is nonzero, since its real or its imaginary part is a sum of an odd number of $\pm1$. So for $|I|$ odd every such distribution has $q=1$.
- Twisted two-point maps $\langle e_i|+\alpha\langle x|\otimes Q$ (S38250) and the Clifford compositions of line 01's Remark 1 have $q=1$. LK applies verbatim, including maps that act on $R$.

**Meaning.** LK is exact in the following sense. For an optimal span, $K-g$ is bounded below by the expected kernel dimension of any distribution of good maps, and the best such bound is $\max_{\text{good }F}\dim(V\cap\ker F)$, which is exactly the quantity of BK$^*_{\dim}$. RB and S38252 are the kill part of this bound. Merges and dependences add to it, and §1.3 says where they can come from.

### 1.3 Where merges can come from (PROVED; cards S38605-S38607)

**Slice-space bounds (S38605).** Let $T$ be linearly independent stabilizer states on $C\cup R$, $V=\mathrm{span}\,T$, and $f$ any vector on $C$; write $\langle f|$ for $\langle f|_C\otimes I_R$.
- (a) For every partition $\mathcal G$ of $T$: $\dim(V\cap\ker\langle f|)\ge\sum_{G\in\mathcal G}\big(|G|-\dim\sum_{t\in G}Y_t\big)_+$.
- (b) $\dim(V\cap\ker\langle f|)-|\mathrm{Kill}(f)|\le\sum_{t\notin\mathrm{Kill}(f)}2^{r_t}-\dim\sum_{t\notin\mathrm{Kill}(f)}Y_t$.
- (c) If the sum $\sum_tY_t$ is direct, then $V\cap\ker\langle f|=\mathrm{span}\,\mathrm{Kill}(f)$ for every $f$.
- (d) (Linear barrier.) Let $\mathcal D$ be any distribution on stabilizer states of $C$, $0\le r\le m$, $K\ge1$ and $|R|\ge r+\lceil\log_2K\rceil$. Then there are $K$ orthogonal stabilizer states of entanglement $r$ across $C|R$ whose span $V$ has $\mathbb E_{\sigma\sim\mathcal D}\dim(V\cap\ker\langle\sigma|)<K2^{-r}$.

*Proof.* $\langle f|t\in Y_t$. (a) Apply LK(iii) to $U_G=\mathrm{span}\,G$, using $\dim(U_G\cap\ker)\ge|G|-\dim\langle f|U_G\ge|G|-\dim\sum_GY_t$. (b) A relation $\sum_{t\notin\mathrm{Kill}}a_t\langle f|t=0$ gives the vector $(a_t\langle f|t)_t$ in the kernel of the addition map $\bigoplus_{t\notin\mathrm{Kill}}Y_t\to\mathcal H_R$. This is injective in $a$ because every $\langle f|t\ne0$, and that kernel has dimension $\sum2^{r_t}-\dim\sum Y_t$. Then use LK(ii). (c) is (b). (d) S38334 gives an isotropic $L$ of dimension $m-r$ with $\Pr_{\mathcal D}[S_\sigma\cap L\ne0]<2^{-r}$; this also holds for $r=0$ ($\frac{2^m-1}{2^m+1}<1$) and for $r=m$ ($L=0$). Let $t_0$ be a stabilizer state on $C\cup R_1$, $|R_1|=r$, with $C$-local group $L$ (S38334's Bell-pair realization). Put $t_k=t_0\otimes|b_k\rangle_{R_2}\otimes|0\rangle$ with distinct basis strings $b_k$ on $R_2$. The $Y_{t_k}=\mathcal H_{R_1}\otimes|b_k\rangle\otimes|0\rangle$ are orthogonal, so by (c) the kernel is spanned by the kills. All $t_k$ are killed by the same event, which needs $S_\sigma\cap L\ne0$ (S38331(i)). $\square$

Reading. Merges and dependences under a bra on $C$ need overlapping $R$-slice spaces (b). (a) is the generic part: it holds for every $f$, stabilizer or not. For products it is the factor-sharing mechanism of referee 08 §1.6(3). (d) extends S38334 from kills to kernel dimension: on slice-independent families no bra distribution on $C$ fixed in advance certifies more than $2^{-r}$ per term. Like S38334, (d) is a per-family worst case, not a decomposition of $W\otimes\Psi$.

**Pair-merge lemma (S38606).** Let $\sigma$ be a uniformly random stabilizer state on $C$, and $t,t'$ stabilizer states on $C\cup R$ of entanglements $r,r'$.
- (a) If $\langle\sigma|t\ne0$, its (unsigned) stabilizer group is a Lagrangian $\Lambda_t(\sigma)\supseteq L^R_t$ with $\Lambda_t(\sigma)/L^R_t=\theta_t(\bar S^{(t)}_\sigma)$. Moreover $\bar S^{(t)}_\sigma$ is a uniform Lagrangian of $L_t^\perp/L_t$, also conditionally on whether $\langle\sigma|t=0$.
- (b) If $Y_t\ne Y_{t'}$, then $\Pr[\langle\sigma|t,\langle\sigma|t'\text{ nonzero and parallel}]\le\frac1{2^{\min(r,r')}+1}$.
- (c) If $r\ge1$ and $t'=(P\otimes I)t$ with $P\in L_t^\perp\setminus L_t$ (a *Pauli partner*), then $Y_{t'}=Y_t$, $t'$ is killed iff $t$ is, and the merge probability is exactly $\frac{1-p_t}{2^r+1}$.

*Proof.* (a) $g_R$ stabilizes $\langle\sigma|t$ up to sign for every $g_C\otimes g_R\in G_t$ with $g_C\in S_\sigma$. The group $J$ of such $g$ has dimension $\dim(S_\sigma\cap L_t^\perp)+|R|-r$ ($\pi_C(G_t)=L_t^\perp$, $\ker\pi_C=L^R_t$). Its image $\pi_R(J)$ has kernel $S_\sigma\cap L_t$, so $\dim\pi_R(J)=|R|$ by symplectic reduction, and $\pi_R(J)/L^R_t=\theta_t(\bar S)$. The stabilizer $H$ of $L_t$ in $\mathrm{Sp}_{2m}(\mathbb F_2)$ maps onto $\mathrm{Sp}(L_t^\perp/L_t)$. Write $\mathbb F_2^{2m}=L_t\oplus M\oplus L'$, and extend any $\phi\in\mathrm{Sp}(M)$ by the identity. Realize this extension by a Clifford, corrected by a Pauli so that it fixes the signs on $L_t$. The result preserves the uniform measure, preserves the kill event (which depends only on $S_\sigma\cap L_t$ and the signs there, S38331(i)), and acts on $\bar S$ by $\phi$. Since $\mathrm{Sp}(M)$ is transitive on Lagrangians, $\bar S$ is conditionally uniform. (b) If the unsigned $L^R_t,L^R_{t'}$ are equal but $Y_t\ne Y_{t'}$, the slice spaces are orthogonal and the images never merge. Otherwise say $L^R_{t'}\not\subseteq L^R_t$ (else swap the roles, and then $r'>r$), and pick $Q\in L^R_{t'}\setminus L^R_t$. A merge forces $\Lambda_t(\sigma)=\Lambda_{t'}(\sigma)\ni Q$. This is impossible if $Q\notin(L^R_t)^\perp$. Otherwise it needs the fixed nonzero vector $\theta_t^{-1}(\bar Q)$ in the uniform Lagrangian $\bar S$, which has probability $\frac{2^r-1}{4^r-1}=\frac1{2^r+1}$. (c) $\langle\sigma|t'=\langle P\sigma|t$, and $\chi_{P\sigma}$ agrees with $\chi_\sigma$ on $S_\sigma\cap L_t$ ($P$ commutes with $L_t$), so the kill events coincide. If $\bar P\in\bar S$, write $P=s\ell$ with $s\in S_\sigma\cap L_t^\perp$, $\ell\in L_t$; then $\langle\sigma|Pt\parallel\langle\sigma|t$. If $\bar P\notin\bar S=\bar S^\perp$, some $s\in S_\sigma\cap L_t^\perp$ anticommutes with $P$. Its partner $g_R$ ($s\otimes g_R\in G_t$) has opposite eigenvalues on $\langle\sigma|t$ and $\langle\sigma|Pt$, so these are orthogonal. By (a), $\Pr=(1-p_t)\frac1{2^r+1}$. $\square$

Reading. Pairwise merges seen by uniform bras have rate at most $\frac1{2^{\min r}+1}$ unless the slice spaces coincide. The most correlated pairs (Pauli partners) merge at rate $\frac{1-p_t}{2^r+1}$, the same scale as kills ($p_t\in[\frac{2^{-r}}{12},2^{-r}]$). One pair at a time, merges do not beat the $2^{-r}$ scale. Closed families of partners do, as the next law shows.

**Code-skeleton law (S38607): RB for arbitrary vectors of the span.** For a vector $v$ on $C\cup R$ let $X_v\subseteq\mathcal H_C$ be its $C$-marginal space, the span of the $(I\otimes\langle y|)v$. Let $V$ be a stabilizer span containing $W_m\otimes\Psi$. Then for every linearly independent $v_1,\dots,v_k\in V$
$$\dim V\ \ge\ \Big(1-\frac{40}m\Big)\chi(\Psi)+\sum_{l=1}^k\Pr_\sigma\big[\sigma\perp X_{v_l}\big],$$
with $\sigma$ a uniform stabilizer state on $C$. Suppose $X_v$ is a *stabilizer code* of dimension $2^s$, i.e. the joint eigenspace of a signed isotropic group of dimension $m-s$. Then $\Pr[\sigma\perp X_v]=p(s)$, the kill probability of any stabilizer state of entanglement $s$: $p(0)=\frac13(1-2^{-m})$ (S38500), $p(s)\in[\frac{2^{-s}}{12},2^{-s}]$ for $1\le s\le m-1$ (S38331), and $p(m)=0$. In particular:
- (i) the terms of a decomposition are such vectors with $s=r_t$, and we recover RB;
- (ii) each product vector $u\otimes w\in V$ with $u$ a stabilizer state on $C$ counts $\frac13(1-2^{-m})$;
- (iii) *closed partner classes.* Let $r=r_t\ge1$ and $A$ a Lagrangian of $L_t^\perp/L_t$ with representatives $P_a$. The $2^r$ Pauli partners $\{(P_a\otimes I)t\}_{a\in A}$ span the same space as $2^r$ orthogonal product stabilizer vectors $u_\lambda\otimes w_\lambda$. So such a class contributes $\frac13(1-2^{-m})2^r$, against at most $2^rp_t\le1$ from its kills.

*Proof.* LK(i),(iii) with $U_l=\mathbb Cv_l$, $\Theta=W\otimes\Psi$, $h=\chi(\Psi)$, $q\ge1-\frac{40}m$. Write $v=\sum_\xi x_\xi\otimes y_\xi$ with the $y_\xi$ independent; then $\langle\sigma|v=0$ iff $\sigma\perp X_v$. For a code of the signed group $(L,\chi)$, $\|\Pi_{L,\chi}\sigma\|^2=2^{-\dim L}\sum_{g\in S_\sigma\cap L}\chi(g)\chi_\sigma(g)$. This vanishes iff $\chi\chi_\sigma$ is nontrivial on $S_\sigma\cap L$, which is the criterion of S38331(i) with $L_t$ replaced by $L$. Cliffords on $C$ act transitively on signed isotropic groups of a given dimension and preserve the uniform measure, and every one of them is the $C$-local group of a stabilizer state of entanglement $s$ (S38334). Hence $p(s)$. (iii) Lift $A$ to a Lagrangian $\tilde A\supseteq L_t$ of $C$. Let $u_\lambda$ be the stabilizer states with signed Lagrangian $(\tilde A,\lambda)$, for the $2^r$ characters $\lambda$ that agree with $\chi_t$ on $L_t$. The projector onto the code of $(L_t,\chi_t)$ fixes $t$ and equals $\sum_\lambda|u_\lambda\rangle\langle u_\lambda|/\|u_\lambda\|^2$. So $t=\sum_\lambda u_\lambda\otimes w_\lambda$ with $w_\lambda\propto\langle u_\lambda|t$, a nonzero stabilizer state (the character is trivial on $S_{u_\lambda}\cap L_t=L_t$). Then $(P_a\otimes I)t=\sum_\lambda\lambda(P_a)u_\lambda\otimes w_\lambda$, and the matrix $(\lambda(P_a))$ is (up to phases) the character table of $A\cong\mathbb F_2^r$, which is invertible. $\square$

Reading. This is the merge law asked for. RB is the case "basis = the terms". Any basis of the span may be used, and closed partner classes, a span-level form of factor sharing, are seen at the product rate $\frac13$ although each partner pair merges only at rate $\approx2^{-r}$ (S38606(c)). Every block of the tower may serve as $C$. In a stall (§1.4) the law becomes a rigidity statement for $V$: stalled optimal spans are nearly free of stabilizer-product vectors across every block cut.

### 1.4 What the W identities give; stall rigidity of the span (card S38609)

**Hyperplane-section form (PROVED).** $\langle\sigma|_Cv=0$ iff $v\in\sigma^\perp\otimes\mathcal H_R$. So for $F=\langle\sigma|_C$, BK$^*_{\dim}$ says: some stabilizer hyperplane $\sigma^\perp\subset\mathcal H_C$ *not containing $W$* cuts the optimal span in dimension $\ge\delta'K$. In this language the W identities say:
- $\langle x|_C\Phi=0$ for $x\notin E$ and $(\langle e_i|-\langle e_j|)\Phi=0$: every hyperplane *through* $W$ (the bras in $W^\perp\subset\mathcal H_C^*$, of dimension $2^m-1$) cuts $V$ in a space containing $\Phi$;
- $\langle e_i|\Phi=\Psi$ and LC: every stabilizer hyperplane *not through* $W$ cuts $V$ in dimension $\le K-g=\Delta$; in a stall the unit-slice hyperplanes $e_i^\perp$ do so with every slice span $\langle e_i|V$ of dimension in $[g,K]$, i.e. near-optimal for $\Psi$.

So the identities supply exactly one kernel vector, $\Phi$, and only on the wrong side (sections through $W$). The rest of a kernel of dimension $\delta'K$ must come from $V$ itself. Below are the constraints a stall puts on that.

**Theorem (stall rigidity of the optimal span, S38609).** Let $V$ be an optimal span of $\Phi=W_m\otimes\Psi$ ($m\ge3$) with $K=\dim V<(1+\delta)g$, and $\Delta=K-g$. Then:
- (a) every good admissible $F$ has $\dim(V\cap\ker F)\le\Delta$, and $F(V)$ is a near-optimal span of $F\Phi$: $\chi(F\Phi)\le\dim F(V)<(1+\delta)\chi(F\Phi)$. This covers stabilizer bras on $C$ with $\langle\sigma|W\rangle\ne0$, two-point and twisted contractions (S38250), the maps $M_{jk}$ (S38254), Pauli projectors fixing $\Psi$ composed with these, and the sub-block restrictions $\Pi_I$ (the Pauli projector onto odd-weight strings supported in $I$, with $\Pi_I\Phi=W_I\otimes\Psi$ good);
- (b) for every optimal basis $T$ and every partition $\mathcal G$ of it, $\sum_{G}(|G|-\dim\sum_{t\in G}Y_t)_+\le\Delta$; in particular $\dim\sum_tY_t\ge K-\Delta$, and the generic contraction rank $\max_f\dim\langle f|_CV$ is $\ge K-\Delta$;
- (c) (skeleton bound) for linearly independent $v_1,\dots,v_k\in V$, $\sum_l\Pr_\sigma[\sigma\perp X_{v_l}]\le\Delta+\frac{40}mg$. Hence $V$ contains at most $\frac{3}{1-2^{-m}}(\Delta+\frac{40}mg)$ linearly independent product vectors $u\otimes w$ with $u$ a stabilizer state on $C$, and at most that many terms of $T$ lie in closed partner classes;
- (d) the vectors of $V$ vanishing on all unit slices form a space of dimension $\le\Delta$;
- (e) for the tower, (a)-(d) hold with $C$ any of the $j+1$ blocks.

*Proof.* (a) LC gives $\dim F(V)\ge\chi(F\Phi)\ge g>K/(1+\delta)$. $\Pi_I$ is a product of commuting Pauli projectors, $\prod_{l\notin I}\frac{I+Z_l}2\cdot\frac{I-Z_I}2$, and $\chi(W_{|I|}\otimes\Psi)\ge g$ by contracting with $\langle e_i|$, $i\in I$. (b) S38605(a) at $f=e_1$, then LC. (c) S38607 with $\dim V=K=g+\Delta$. (d) Such vectors lie in $\ker\langle e_1|$. (e) Block symmetry of $W_m^{\otimes(j+1)}$. $\square$

(a) for $\Pi_I$ adds nothing new: $V\cap\ker\Pi_I\subseteq V\cap\ker\langle e_i|$ for $i\in I$. The $\Pi_I$ are listed because they are the good maps for which BK$^*_{\dim}$ would compare $\chi(W_m\otimes\Psi)$ with $\chi(W_{|I|}\otimes\Psi)$ instead of with $\chi(\Psi)$. (c) is the new constraint. RB2 (S38332) and S38252(ii) say the *terms* of a stall are entangled; (c) says the same for *every* basis of the span. A stalled optimal span contains almost no vectors whose $C$-marginal is a low-dimensional stabilizer code.

**What I could not do (OPEN).** Derive from the identities above a stabilizer hyperplane not through $W$ that cuts $V$ in $\delta'K$ dimensions. The reason, as a SKETCH: the identities are $2^m-m$ vector equations $A_xc=0$ and $m$ equations $S_ic=\Psi$ on the one coefficient vector $c$, and a kernel of dimension $\delta'K$ needs $\delta'K$ independent vectors. Everything the identities force on the other $K-1$ dimensions of $V$ goes through the slice counts, and those are met with negligible $\Delta$ by fully twisted families (S38253, also at window sizes, referee 05). §2 states what is missing.

### 1.5 Test against $T\otimes T$ (PROVED; card S38608)

$T=|0\rangle+\omega|1\rangle$, $\omega=e^{i\pi/4}$, $ZT=|0\rangle-\omega|1\rangle$ (so $\langle T|ZT\rangle=0$); $t_1=|00\rangle+i|11\rangle$, $t_2=|01\rangle+|10\rangle$; $C$ is the first qubit, $R$ the second.

**Proposition.** (i) $T\otimes T=t_1+\omega t_2$ and $ZT\otimes ZT=t_1-\omega t_2$, so the optimal span $V=\mathrm{span}\{t_1,t_2\}$ equals $\mathrm{span}\{T\otimes T,ZT\otimes ZT\}$. (ii) For a bra $f$ on $C$, $\dim\langle f|_CV\le1$ iff $f\propto\langle T|$ or $f\propto\langle ZT|$. $\langle T|_C$ *merges* the two terms ($\langle T|_Ct_1=T$, $\langle T|_Ct_2=\bar\omega T$), and $\langle ZT|_C$ kills $T\otimes T$. Neither is a stabilizer bra, so all six stabilizer bras on $C$ are injective on $V$. (iii) More generally, if $\chi(\phi\otimes\Psi)=\chi(\Psi)$ and $\phi$ is orthogonal to no stabilizer state of $C$, then every stabilizer bra on $C$ is injective on every optimal span of $\phi\otimes\Psi$. This applies to $T^{\otimes2}$ and to $T^{\otimes6}=T\otimes T^{\otimes5}$ across any single-qubit cut ($\chi(T^{\otimes6})=\chi(T^{\otimes5})=6$, ledger S0010, S0011 as cited in round 58 line 02 §1.4). Such spans contain no nonzero vector $u\otimes w$ with $u$ a stabilizer state on $C$.

*Proof.* (i) Expand $(|0\rangle\pm\omega|1\rangle)^{\otimes2}=|00\rangle\pm\omega(|01\rangle+|10\rangle)+\omega^2|11\rangle$, with $\omega^2=i$. (ii) $\langle f|_CV=\mathrm{span}\{\langle f|T\rangle T,\langle f|ZT\rangle ZT\}$, and $T,ZT$ are independent. Then $t_1=\frac12(TT+ZT\,ZT)$ and $t_2=\frac1{2\omega}(TT-ZT\,ZT)$, with $\|T\|^2=2$. The six one-qubit stabilizer states are not parallel to $T$ or $ZT$. (iii) LC: $\dim\langle\sigma|_CV\ge\chi(\langle\sigma|\phi\rangle\Psi)=\chi(\Psi)=\dim V$. If $u\otimes w\in V$ with $u$ a stabilizer state, then a stabilizer $\sigma\perp u$ (e.g. $Pu$ for a Pauli $P$ anticommuting with a stabilizer of $u$) kills it, which contradicts injectivity. $\square$

**Every claim of this file, tested on $T\otimes T$** ($m=1$, $\Delta=0$):
- LC and BK$^*_{\dim}$: every good $F$ is injective on the 2-dimensional $V$, so BK$^*_{\dim}$ fails, as it must.
- LK with uniform bras ($q=1$): $2\ge2+0$, with equality.
- S38605(a): one slice class ($Y_{t_1}=Y_{t_2}=\mathbb C^2$), excess $2-2=0$.
- S38606: no pair of Pauli partners ($(P\otimes I)t_1\not\parallel t_2$ for $P\in\{X,Y,Z\}$, by inspection), and the merge rate is $0$ on all six bras.
- S38607: the only product vectors in $V$ are $TT$ and $ZT\,ZT$ (a span of two product vectors with independent factors on both sides contains no others), both with magic factors, so the skeleton sum is $0$.
- The stall rigidity (generalized to $\phi$ with $q_\phi=1$) holds with $\Delta=0$.

**Lesson.** The absorbing span of $T\otimes T$ has a *magic product skeleton*: it is spanned by product vectors whose $C$-factors ($T$, $ZT$) are non-stabilizer, and its only collapsing bras are the magic ones. Any proof of BK$^*_{\dim}$ for $W$ must therefore show that optimal tower spans cannot be like this. By S38609(c), a stalled tower span would have to be like this: up to $O(\Delta+\frac Km)$, no vector of it may have a low-dimensional stabilizer-code marginal on any block, just as no vector of $\mathrm{span}\{TT,ZT\,ZT\}$ is orthogonal to any of the six stabilizer bras. For $W$ the $C$-factor of the one product vector we know, $W\otimes\Psi$, is itself orthogonal to a $\le\frac{40}m$ fraction of stabilizer states (S38331(iii)). So this distinction is not visible on $\Phi$ alone.

### 1.6 Weaker targets that still give S0023 (PROVED reductions; cards S38610-S38614)

**BK$^*_\theta$ (polynomial kernel, S38610, OPEN).** This is BK$^*_{\dim}$ with kernel fraction $c\,m^{-\theta}$ instead of $\delta'$, on PG$_\theta$'s height range $1\le j\le\lceil m^\theta\rceil\log_2^2m$, with $\theta\in[0,\frac\epsilon2)$.
- **S38611 (PROVED): BK$^*_\theta\Rightarrow$ PG$_\theta$** (S38299), hence S0023 through S38300, S38298 (refereed in round 58, file 07). LC gives $r_j\le\dim F(V)\le(1-cm^{-\theta})r_{j+1}$, so $r_{j+1}\ge(1+cm^{-\theta})r_j$; at or above the cap the minimum in PG$_\theta$ is trivial.
- **S38612 (PROVED): BK$^*_{\dim}\Rightarrow$ BK$^*_\theta$** for every $\theta\in[0,\frac\epsilon2)$, with $c=\delta'$ and $m_0$ enlarged in terms of $\delta'$. For $j\le J_0=\frac{3\log_2m}{\log_2(1+\delta)}$ the BK$^*_{\dim}$ witness works, since $(1-\delta')\le(1-\delta'm^{-\theta})$. For larger $j$ the hypothesis is void: by S38602, TG$'$ holds, and iterating it from $r_1=\lceil m/2\rceil$ gives $r_{\lfloor J_0\rfloor+1}\ge\min\{\frac{m^4}{2(1+\delta)},m^{2+\epsilon}\}=m^{2+\epsilon}$ once $m\ge2(1+\delta)$ and $m^3\ge1+\delta$. Then $r_{j+1}\ge r_j\ge m^{2+\epsilon}$, because $r$ is nondecreasing in $j$ (contract one block with $\langle e_1|$).

So the chain is BK $\Rightarrow$ BK$^*\Rightarrow$ BK$^*_{\dim}\Rightarrow$ BK$^*_\theta\Rightarrow$ PG$_\theta\Rightarrow$ TG$''\Rightarrow$ S0023. BK$^*_\theta$ is the weakest witness form found: it needs only a kernel of polynomially small fraction $cm^{-\theta}$.

**Where BK$^*_\theta$ already holds (PROVED, from S38607 and LK(iv)).** BK$^*_\theta$'s conclusion holds at $(m,j)$ for an optimal span $V$ if, for some block $C$, $V$ contains linearly independent $v_l$ with $\sum_l\Pr_\sigma[\sigma\perp X_{v_l}]\ge(cm^{-\theta}+\frac{40}m)\dim V$. This holds in particular if, for some optimal basis, at least a $12\cdot2^\rho(cm^{-\theta}+\frac{40}m)$ fraction of the terms have entanglement $\le\rho\le m-1$ with $C$ (using $p_t\ge\frac1{12}2^{-r_t}$, and $\ge\frac16$ for products), or if closed partner classes cover a $3(1+2^{1-m})(cm^{-\theta}+\frac{40}m)$ fraction. So a counterexample to BK$^*_\theta$ needs, across *every* block, almost all terms of entanglement $\ge\theta\log_2m-O(1)$ and a span with almost no code skeleton.

**SK$_\theta$ (skeleton conjecture, S38613, OPEN), and SK$_\theta\Rightarrow$ BK$^*_\theta$ (S38614, PROVED).** SK$_\theta$ says: on BK$^*_\theta$'s range, some optimal span of $\Phi_{j+1}$ has, across some block $C$, linearly independent vectors with $\sum_l\Pr_\sigma[\sigma\perp X_{v_l}]\ge(cm^{-\theta}+\frac{40}m)\dim V$. By LK(iv) with uniform $\sigma$ on $C$ ($1-q\le\frac{40}m$), some $\sigma$ with $\langle\sigma|W\rangle\ne0$ has $\dim(V\cap\ker\langle\sigma|_C)\ge cm^{-\theta}\dim V$. Then $F=\langle\sigma|_C\otimes I$ is admissible with $F\Phi_{j+1}=\langle\sigma|W\rangle\Phi_j$, so BK$^*_\theta$ holds. SK$_\theta$ is the concrete, $C$-bra form of the target, and the negation of the skeleton bound S38609(c) at the PG scale. It is false for the $T$-analogue (S38608: the absorbing spans of $T^{\otimes2}$, $T^{\otimes6}$ have no skeleton).

## 2 Obstruction

**Smallest open statement (S38610, BK$^*_\theta$).** There are $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$, $c\in(0,1)$ and $m_0$ such that for all $m\ge m_0$ and $1\le j\le\lceil m^\theta\rceil\log_2^2m$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, some optimal span $V$ of $W_m^{\otimes(j+1)}$ and some admissible $F$ with $\chi(FW_m^{\otimes(j+1)})\ge\chi(W_m^{\otimes j})$ satisfy $\dim F(V)\le(1-c\,m^{-\theta})\dim V$.

It implies S0023 (S38611 with S38300, S38298, S38018). It is implied by BK$^*_{\dim}$, BK$^*$ and BK (S38612, S38603, S38503), and by its $C$-bra form SK$_\theta$ (S38614).

**Restatement checks.**
1. *Not PG$_\theta$ in disguise.* It asks for a witness map whose image of an optimal span is small. PG$_\theta$ can hold through the waste factor of the gain factorization (§1.1(f)) with every collapse factor near $1$. The converse PG$_\theta\Rightarrow$BK$^*_\theta$ is not known.
2. *Genuinely weaker than BK$^*$ and BK$^*_{\dim}$.* The kernel fraction is $cm^{-\theta}$ instead of a constant, and any linear dependence counts. The only price is the longer height range of PG$_\theta$, and S38612 shows that this range costs nothing under BK$^*_{\dim}$.
3. *False for the $T$-analogue, as it must be.* If $\chi(\phi\otimes\Psi)=\chi(\Psi)$, LC makes every good admissible map injective on every optimal span (S38608(iii) for bras; for general $F$, $\dim F(V)\ge\chi(F\Phi)\ge\chi(\Psi)=\dim V$).
4. *True where the low-complexity part is large* (§1.6): low-entanglement mass, products, closed partner classes, any code skeleton of mass $\ge(cm^{-\theta}+\frac{40}m)\dim V$ across one block. A counterexample needs optimal spans that are nearly skeleton-free across every block and whose terms all have entanglement $\ge\theta\log_2m-O(1)$ with every block. This is the $T\otimes T$ picture (§1.5).
5. *Uniformity.* A version uniform over all $\Psi$ in place of $W_m^{\otimes j}$, without the cap, would give growth $1+cm_0^{-\theta}$ per block at fixed $m=m_0$, hence exponential lower bounds for $\chi(W_{m_0}^{\otimes k})$ and, by the transfers of round 57, for $\chi(T^{\otimes N})$. That is flagged too strong (S38190 check (5)). BK$^*_\theta$ keeps the tower and the cap.
6. *Not vacuous.* $j=1$ is always in range for large $m$ ($r_2\le\lceil m/2\rceil^2<m^{2+\epsilon}$). There TG$'$ holds (S37700, which round 58 records as NORM-BASED), but no witness map is known (referee 08 §1.6(2)). So even the calibration case $j=1$ is open.
7. *Refutation* needs optimal spans proved optimal, as for BK$^*$.

**The missing mechanism, precisely.** By S38605(d) and S38606, bra distributions on $C$ fixed in advance see three things: kills at rate $\lesssim2^{-r}$, pairwise merges at the same rate, and closed partner classes or code skeletons (S38607). A stall excludes all three up to $O(\Delta+\frac Km)$ (S38609). What remains open:
- (α) $T$-dependent bras: stabilizer hyperplanes chosen after $V$, cutting it through higher-order dependences among entangled images;
- (β) good maps acting on $R$ (twisted contractions, Clifford compositions), whose kernels are bounded below by nothing beyond kills (Lemma C);
- (γ) a proof that optimal tower spans are *not* magic-skeleton spans: that they cannot be spanned, up to $o(K)$, by vectors whose marginals on every block avoid all stabilizer hyperplanes not through $W$.

SK$_\theta$ (S38613) is (γ) at the PG scale, restatement-checked in its card. It is the sharp rigidity statement asked for: S38609(c) proves that a stall forces skeleton mass $\le\Delta+\frac{40}mg$ on every block, S38607 proves the converse direction (skeleton mass forces kernel), and resolving SK$_\theta$ positively finishes the goal.

## Hand-back

Line 01 (linear merge law), `attacks/round59-bk-star/01-linear-merge-law.md`. BK$^*$, BK$^*_{\dim}$ and TG$'$ are not proved; window unchanged. Nothing is NORM-BASED.
- Remark 1 is CORRECT. PROVED: $\chi(F\Theta)\le\dim F(V)$ for every stabilizer span $V\ni\Theta$ and admissible $F$ (S38600), hence BK$^*_{\dim}\Rightarrow$TG$'$ (S38602) and BK$^*\Rightarrow$BK$^*_{\dim}$ (S38603). Near-optimal spans work with $\eta<\delta$. Maps with $\chi(F\Phi)\ge\chi(\Phi)$ are injective on optimal spans. Gain factorization: collapse $\times$ waste $\times$ image gain.
- PROVED (S38604, linear kernel law): $\dim V\ge q\chi(\Psi)+\mathbb E\dim(V\cap\ker F)$ for any distribution of admissible maps. The kernel splits into kills, merges and higher dependences, and is superadditive over direct sums. RB (S38332) and S38252 are its kill part.
- PROVED (S38605): merges and dependences under a bra on $C$ need overlapping $R$-slice spaces. With independent slice spaces the kernel is the kill set, so S38334 extends to kernel dimension.
- PROVED (S38606): uniform bras merge pairs with distinct slice spaces at rate $\le\frac1{2^{\min r}+1}$, and Pauli partners at exactly $\frac{1-p_t}{2^r+1}$. Pairwise merges stay at the kill scale.
- PROVED (S38607, code-skeleton law): $\dim V\ge(1-\frac{40}m)\chi(\Psi)+\sum_l\Pr[\sigma\perp X_{v_l}]$ for **any** independent $v_l\in V$. Code marginals of dimension $2^s$ count $p(s)$, and closed Pauli-partner classes count $\frac13$ per term (against $\le2^{-r}$ from their kills). This is the merge law asked for.
- PROVED (S38609, stall rigidity): in a stall every good map is $\Delta$-injective on the optimal span, the slice grouping excess is $\le\Delta$, and the skeleton mass is $\le\Delta+\frac{40}m\chi(\Psi)$ across every block. The W identities give one kernel vector, $\Phi$, and only in sections through $W$.
- PROVED (S38608, calibration): $T\otimes T$ has optimal span $\mathrm{span}\{TT,ZT\,ZT\}$, a magic product skeleton. Only the magic bras $\langle T|$ (which merges both terms) and $\langle ZT|$ collapse it. Every absorbing span is stabilizer-transversal ($T^{\otimes2}$, $T^{\otimes6}$). All claims pass this test, and all the conjectures fail for it, as they must.
- PROVED reductions: BK$^*_\theta\Rightarrow$PG$_\theta$ (S38611), so S0023 follows via S38300, S38298; BK$^*_{\dim}\Rightarrow$BK$^*_\theta$ for every $\theta$ (S38612); SK$_\theta\Rightarrow$BK$^*_\theta$ (S38614).
- OPEN, smallest: BK$^*_\theta$ (S38610), kernel fraction $cm^{-\theta}$ on PG's range. OPEN, sharp rigidity form: SK$_\theta$ (S38613), that some optimal tower span carries code-skeleton mass $\ge(cm^{-\theta}+\frac{40}m)\dim V$ across one block. Both are restatement-checked. A counterexample must be a near-magic-skeleton span across every block. Still missing: $T$-dependent bras (higher dependences), kernel bounds for maps acting on $R$, and exclusion of magic skeletons for $W$.
- Caveat: the card files of S38190, S38299 were not opened (names unknown). Their Statements are matched against S38502 and the round-58 line-02 file.
- Cards in `attacks/round59-bk-star/cards-01/`: S38600-linear-contraction-count-chi-of-F-Theta-at-most-dim-F-of-a-stabilizer-span.md, S38601-Conj-BK-star-dim-an-admissible-map-loses-a-delta-prime-fraction-of-the-dimension-of-an-optimal-W-tower-span.md, S38602-BK-star-dim-implies-TG-prime.md, S38603-BK-star-implies-BK-star-dim.md, S38604-linear-kernel-law-dimension-at-least-q-h-plus-expected-kernel-kills-merges-dependences.md, S38605-slice-space-bounds-merges-need-overlapping-R-slice-spaces-and-the-linear-bra-barrier.md, S38606-pair-merge-lemma-random-stabilizer-bras-merge-entangled-pairs-at-rate-at-most-one-over-two-to-the-r-plus-one.md, S38607-code-skeleton-law-RB-for-arbitrary-bases-of-the-span-closed-partner-classes-count-one-third.md, S38608-T-tensor-T-optimal-span-is-spanned-by-TT-and-ZT-ZT-only-magic-bras-collapse-it-absorbing-spans-are-transversal.md, S38609-stall-rigidity-of-the-optimal-span-good-maps-Delta-injective-slice-classes-and-skeleton-bounded.md, S38610-Conj-BK-star-theta-an-admissible-map-loses-a-c-m-to-the-minus-theta-fraction-of-an-optimal-W-tower-span.md, S38611-BK-star-theta-implies-PG-theta.md, S38612-BK-star-dim-implies-BK-star-theta-for-every-theta.md, S38613-Conj-SK-theta-optimal-W-tower-spans-carry-a-code-skeleton-across-some-block.md, S38614-SK-theta-implies-BK-star-theta.md. Ids S38615-S38639 unused.
