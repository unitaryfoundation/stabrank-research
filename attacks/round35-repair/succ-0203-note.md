# Round 35, succ-0203 note: proofs for the successors of routes 02 and 03

Cards S3640-S3651. Cards outrank this note. No computation was run; every proof is by hand.

## 0. Conventions

An exact decomposition is $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)$ and $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$ as in S2940. A rank-attaining decomposition can be taken of this form: the pieces are independent vectors of $\mathbb Q(i)^{2^n}$ up to scalars, so the unique solution lies in $\mathbb Q(i)$ (S0052, S0620).

Put $a_N=\lceil\log_2\binom nk\rceil$. Fix $e_{\mathrm{sh}}\ge0$ and
$$T:=a_N-1+\Big\lceil\frac k2(e_{\mathrm{sh}}+7)\Big\rceil ,$$
the threshold of S2941(3). Then $L,H,U_{\le T},H_{\mathrm{sh}},H_{\mathrm{deep}}$ are as in S2240 at cutoff $T$, and $W_S,A_{S,a},\Omega^\circ_{S,a}$ are as in S2940 at $T_*=T$. All these sets live in $\mathbb F_2^n$: $\Omega^\circ_{S,a}$ contains off-layer points.

$D_k(d)=\sum_{j\le k}\binom dj$ (S0041, S2420). The formula $\sum_{j\le\lfloor k/2\rfloor}\binom k{2j}\binom{d-k+j}j$ that S2345, S2346, S2945, S2955 attribute to S2140 is not a bound on layer points of a flat: a $d$-subcube has $\binom dk$ of them.

$\mathrm{cl}_k(E)$ and $h_E(k)$ are the closure and the degree-$k$ Hilbert function of `attacks/round24-k5/02-schur.md` Def 2.0 and S0047. Facts used: $h$ is monotone and subadditive on unions, $h_F(k)\le D_k(\dim F)$ for a flat $F$, and $Y\subseteq\Lambda_k\cap\mathrm{cl}_k(E)$ gives $|Y|\le h_E(k)$.

Warning, after referees R11 and R15. $h_E(k)$ is not $|E\cap\Lambda_k|$. The closure pairing needs the web identity at every point of $\mathbb F_2^n$ off $E$, so a cover $E$ must contain the off-layer part of the exceptional set, and $h_E(k)$ can exceed $|E\cap\Lambda_k|$ by a lot. Every inequality in this note is a Hilbert-count inequality. The identifications $h_E(k)=|E\cap\Lambda_k|$ in S2345 and S3103 are not used.

## 1. Ambient-high elimination (S3640)

For $m\in\{3,4\}$ let
$$\mathcal R_m:=\bigcup\big\{\Omega^\circ_{S,a}:\ S\in\tbinom{H_{\mathrm{deep}}}m,\ a\in W_S,\ \dim A_{S,a}\le T\big\},\qquad \mathcal H_m:=\big\{(S,a):\ \Omega^\circ_{S,a}\ne\emptyset,\ \dim A_{S,a}>T\big\}.$$

**Theorem 1.1.** If $E\subseteq\mathbb F_2^n$ contains $U_{\le T}\cup\mathcal R_3\cup\mathcal R_4\cup(\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T})$, then $\Lambda_k\subseteq\mathrm{cl}_k(E)$, hence $\binom nk\le h_E(k)$.

*Step 1, local coefficients.* For $(S,a)$ with $\Omega^\circ_{S,a}\ne\emptyset$ and $|S|\in\{3,4\}$ there are $f_{l,S,a}\in\varpi^{-(e_{\mathrm{sh}}+4)}R$ ($l\in S$) with $\sum_{l\in S}f_{l,S,a}\tau_l(x)=t_{\mathrm{deep}}(x)$ for all $x\in\Omega^\circ_{S,a}$. At $|S|=4$ this is S2941(1). At $|S|=3$ it is the same argument: S2940(4) makes the phases on the fibre real up to constants and a common unit, S2240(1) gives $t_{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on the whole fibre, and S0425, S2462(2) solve the system at depth $e_{\mathrm{sh}}+2$ (as in S3000(2)). The system is solved on the full cell, off-layer points included.

*Step 2, the web.* Let $\tilde c_l$ be the coefficients of S2343 and $\widetilde G^{(2)}=\sum_{H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{H_{\mathrm{deep}}}\tilde c_l\tau_l\mathbf 1_{A_l}$. For $(S,b)\in\mathcal H_3$ put $\tilde h_{S,b}=\sum_{l\in S}(f_{l,S,b}-\tilde c_l)\tau_l\mathbf 1_{A_{S,b}}$. For $(Q,a)\in\mathcal H_4$ put
$$\hat c_{l,Q,a}:=\tilde c_l+\sum_{\substack{S\subset Q,\ |S|=3,\ l\in S\\(S,a|_S)\in\mathcal H_3}}(f_{l,S,a|_S}-\tilde c_l),\qquad \tilde h_{Q,a}:=\sum_{l\in Q}(f_{l,Q,a}-\hat c_{l,Q,a})\tau_l\mathbf 1_{A_{Q,a}},$$
and $G:=\widetilde G^{(2)}+\sum_{\mathcal H_3}\tilde h_{S,b}+\sum_{\mathcal H_4}\tilde h_{Q,a}$. Each term of $G$ lives on a flat of dimension $\ge T+1$ with coefficient in $\varpi^{-(e_{\mathrm{sh}}+4)}R$ (the module is closed under sums; S2343(2) gives $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$). Each $\tau_l\mathbf 1_{A_{S,b}}$ is a stabilizer piece since $A_{S,b}\subseteq A_l$.

*Step 3, the identity.* Claim: $G(x)=\mathbf 1_{\Lambda_k}(x)$ at every $x\in\mathbb F_2^n$ off the set of the theorem. Put $T_0=T_{\mathrm{deep}}(x)$, $m_0=|T_0|\le4$. Off $U_{\le T}$ we have $\mathbf 1_{\Lambda_k}(x)=t_{\mathrm{sh}}^H(x)+t_{\mathrm{deep}}(x)$.
- $m_0\le2$: $x\notin\mathrm{Ov}_3$, so every correction vanishes (S2940(1)) and S2343(1) applies.
- $m_0\in\{3,4\}$: $x\in\Omega^\circ_{T_0,a_0}$ for a unique $a_0$, and $x\notin\mathcal R_{m_0}$ gives $(T_0,a_0)\in\mathcal H_{m_0}$. For an index $(S,b)$: if $S\not\subseteq T_0$ then $x\notin A_S$; if $S\subseteq T_0$ and $b\ne a_0|_S$ then $x\notin A_{S,b}$ (S2940(3)); if $S\subseteq T_0$ and $b=a_0|_S$ then $x\in A_{S,b}$. So at $m_0=3$ only $\tilde h_{T_0,a_0}$ is active and $G(x)=t^H_{\mathrm{sh}}(x)+\sum_{T_0}f_{l,T_0,a_0}\tau_l(x)$. At $m_0=4$ the active 3-cell corrections are those with $(S,a_0|_S)\in\mathcal H_3$, which is the sum defining $\hat c_{l,T_0,a_0}$, so $G(x)=t^H_{\mathrm{sh}}(x)+\sum_{T_0}\hat c_l\tau_l(x)+\sum_{T_0}(f_l-\hat c_l)\tau_l(x)=t^H_{\mathrm{sh}}(x)+t_{\mathrm{deep}}(x)$.

*Step 4, the pairing.* Let $e=e_{\mathrm{sh}}+4$ and $R_0:=\mathbf 1_{\Lambda_k}-G$, so $\mathrm{supp}\,R_0\subseteq E$. Suppose $y\in\Lambda_k\setminus\mathrm{cl}_k(E)$. Take $p_1$ with $\deg p_1\le k$, $p_1|_E=0$, $p_1(y)=1$, and a product $p_2$ of $a\le a_N$ affine forms with $p_2(y)=1$, $p_2=0$ on $(\Lambda_k\setminus E)\setminus\{y\}$. For $p=p_1p_2$: $\sum_xp\,\mathbf 1_{\Lambda_k}=1$ and $\sum_xp\,R_0=0$, so $\sum_xp\,G=1$. Each term of $\varpi^eG$ has valuation $\ge2(T+1-a)/k-2\ge e+1$ as in `attacks/round24-k5/04-slack.md` Thm 4.2, because $T+1-a\ge\frac k2(e+3)$. Then $\varpi^e=\varpi^e\sum_xpG$ has valuation $\ge e+1$, a contradiction. So $\Lambda_k\subseteq\mathrm{cl}_k(E)$. $\square$

Remarks. (a) This is the 4-cell analogue of S3000(2): the phase identity of S3280(2) is not needed, only the correction supported on the ambient flat. (b) Since $\dim F_*(S,a)\le\dim A_{S,a}$, $\mathcal R_m$ lies in the hull-low locus, so Theorem 1.1 implies S2941(3). (c) The telescoping is S2942's and is the one the review verified for S3262; the pairing is R11's check of S3000, with $e=e_{\mathrm{sh}}+4$; the uniform depth replaces the uncarded $e_{T,a}\le e_{\mathrm{sh}}+3$ of S3262.

## 2. Cubic and quadratic budgets (S3641, S3644)

Keep the setting of section 1 and put $M_d=|H_{\mathrm{deep}}|$.

**Theorem 2.1 (cubic budget).** Let $d_3\ge T+3$ be an integer and
$$\mathcal J_4(d_3):=\bigcup\big\{\Omega^\circ_{Q,a}:\ Q\in\tbinom{H_{\mathrm{deep}}}4,\ a\in W_Q,\ \dim A_{Q,a}\le T,\ \dim A_S>d_3\ \ \forall S\in\tbinom Q3\big\},$$
$\mathcal E(d_3):=\mathcal J_4(d_3)\cup(\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T})$. Then
$$\binom nk\le|L|\,D_k(T)+\binom{M_d}3D_k(d_3)+h_{\mathcal E(d_3)}(k).$$

*Proof.* Let $B$ be the union of the flats $A_S$, $S\in\binom{H_{\mathrm{deep}}}3$, $\dim A_S\le d_3$, and $E:=U_{\le T}\cup B\cup\mathcal E(d_3)$. If $\Omega^\circ_{S,a}\ne\emptyset$ with $|S|=3$ and $\dim A_{S,a}\le T$, then $A_{S,a}$ has codimension $\le2$ in $A_S$, so $\dim A_S\le T+2\le d_3$ and $\Omega^\circ_{S,a}\subseteq A_S\subseteq B$. So $\mathcal R_3\subseteq B$. If $\Omega^\circ_{Q,a}\subseteq\mathcal R_4$, either every triple of $Q$ is high and the fibre lies in $\mathcal J_4(d_3)$, or some triple $S\subset Q$ has $\dim A_S\le d_3$ and the fibre lies in $A_Q\subseteq A_S\subseteq B$. So $E$ contains the set of Theorem 1.1. Subadditivity of $h$ and $h_F(k)\le D_k(\dim F)$ finish. $\square$

Remark (the sound part of S3281(1),(2)). For $(Q,a)$ in $\mathcal J_4(d_3)$ one has $\dim A_Q\le T+3$, since $A_{Q,a}$ has codimension $\le3$ in $A_Q$. So $Q$ is a jump cell of S3569 with $(T_3,T_4)=(d_3,T+3)$, and each $l\in Q$ meets the triple flat of the other three in dimension $\le T+3$. Here $r_Q\le2$ on "coupled fibres" is not available: S2943(2) locks a parity on $F_*(Q)$, not on $A_Q$.

**Theorem 2.2 (quadratic budget).** Let $d_2\ge T$ be an integer. For $m\in\{3,4\}$ let $\mathcal R_m^{\mathrm{hi}}(d_2)$ be the union of the fibres $\Omega^\circ_{S,a}\subseteq\mathcal R_m$ with $\dim A_P>d_2$ for every pair $P\subset S$, and $\mathcal E^{(2)}(d_2):=\mathcal R_3^{\mathrm{hi}}(d_2)\cup\mathcal R_4^{\mathrm{hi}}(d_2)\cup(\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T})$. Then
$$\binom nk\le|L|\,D_k(T)+\binom{M_d}2D_k(d_2)+h_{\mathcal E^{(2)}(d_2)}(k).$$

*Proof.* Let $B_2$ be the union of the $A_P$, $P\in\binom{H_{\mathrm{deep}}}2$, $\dim A_P\le d_2$. Each fibre in $\mathcal R_m$ has either all pairs high or lies in a low pair flat. Apply Theorem 1.1 with $E=U_{\le T}\cup B_2\cup\mathcal E^{(2)}(d_2)$. $\square$

No mechanism for 3-cells on high pairs is claimed. S3286 lost its cubic costs by silently dropping them; here they sit inside $\mathcal E^{(2)}(d_2)$. With $M^2(\log n)^k\gtrsim_\delta n^k$ the conditional exponent is $n^{k/2}/(\log n)^{k/2}$, the shape of S3106, with no log sharpening.

Not included, and why. (a) Hub pruning, clause (iii) of S3284: S3025(1) is a local inequality for layer points of $A_{12}$. Removing a hub cell from $E$ needs the web identity at its off-layer points too (section 0), and no card supplies a global hub correction compatible with the corrections of section 1. (b) The $e_{\mathrm{cut}}=2$ branch: S3088-S3090 and S3093 were found Wrong by R15; S3102(2) stays the only carded $e_{\mathrm{cut}}=2$ statement. (c) Clause (iv) of S3284 beyond section 3.

## 3. Paired fibres (S3651)

The sound part of the domino clause. Let $\mathcal D$ be the union of the fibres $\Omega^\circ_{Q,a}$, $Q=\{l_1,l_2,l_3,l_4\}\in\binom{H_{\mathrm{deep}}}4$, of one of two kinds, with $e_l=-v_\varpi(c_l)$ and $\equiv_{\mathrm{sh}}$ as in S2952:
- (A) $e_{l_1}=e_{l_2}\ge e_{l_3}+3$, $e_{l_3}=e_{l_4}$, and $l_1\equiv_{\mathrm{sh}}l_2$, any $a\in W_Q$;
- (B) $e_{l_1}=\dots=e_{l_4}\ge e_{\mathrm{sh}}+3$, $l_1\equiv_{\mathrm{sh}}l_2$, $l_3\equiv_{\mathrm{sh}}l_4$, and $\tau_{l_2}=-\tau_{l_1}$, $\tau_{l_4}=-\tau_{l_3}$ on $\Omega^\circ_{Q,a}$.

**Theorem 3.1.** Theorem 1.1 holds with $\mathcal R_4$ replaced by $\mathcal R_4\setminus\mathcal D$. The same replacement holds in Theorems 2.1, 2.2.

*Proof.* Run section 1 with the coefficients $\tilde c_l$ of S2952 instead of those of S2343: S2952(1) gives the same two properties, depth $\le e_{\mathrm{sh}}+2$ and agreement off $U_{\le T}\cup\mathrm{Ov}_3(H_{\mathrm{deep}})$. Only Step 3 changes, at $x\in\Omega^\circ_{Q,a}\subseteq\mathcal D$ with $\dim A_{Q,a}\le T$ and $x\notin\mathrm{Ov}_5$. No 3-subset of $Q$ has a realized cell. In (A): $\{l_i,l_3,l_4\}$ has one piece of top depth, excluded by S2344(1); $\{l_1,l_2,l_j\}$ has $\delta\ge3$ with $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$, excluded by S2682(2). In (B): three pieces of equal depth, excluded by S2344(2). So no index of $\mathcal H_3$ lies inside $Q$, every correction vanishes at $x$, and $G(x)=\widetilde G_H^{(2)}(x)=\mathbf 1_{\Lambda_k}(x)$ by S2952(2),(3). $\square$

At $\delta=2$ the 3-subcell $\{l_1,l_2,l_3\}$ can be realized and the correction need not vanish (R09), so (A) cannot be extended to $\delta=2$ by this argument. Coherent Type $(2+1+1)$ cells with $\delta_{13}\ge3$ are empty by S2943(3) and need no pruning.

## 4. Reductions (S3643, S3646)

**Proposition 4.1 (S3642 implies S0622 at $k=7$).** Take $\delta\in(0,1)$, $\epsilon\in(0,\frac13)$ and $n_0$ from S3642. At $k=7$, $e_{\mathrm{sh}}=0$: $T=a_N+24$, $d_3=T+3$, and $a_N\le7\log_2n+1$, so $D_7(d_3)\le(d_3+1)^7\le(8\log_2n)^7$ for large $n$. Suppose an exact decomposition of rank $M\le n^{2+\epsilon}$ exists. Theorem 2.1 and S3642 give
$$\delta\binom n7\le M\,D_7(T)+\binom M3D_7(d_3)\le2M^3(8\log_2n)^7\le2n^{6+3\epsilon}(8\log_2n)^7.$$
Since $6+3\epsilon<7$ this fails for large $n$. So $\chi(D^n_7)>n^{2+\epsilon}$ for all large $n$, which is S0622 with $k=7$. The reduction S0623 then gives S0023. $\square$

The argument never touches S3103. Without the cut $M\le n^{2+\epsilon}$ the same line reads $M\ge c_\delta n^{7/3}/(\log n)^{7/3}$ for any decomposition with $h_{\mathcal E(d_3)}(7)\le(1-\delta)\binom n7$. The power $(\log n)^{7/3}$ is the honest one; the $\log n$ of S3285 came from the false $D_7$.

**Proposition 4.2 (S3645 implies S0045).** Take $\delta$, $\epsilon\in(0,\frac12)$, $n_0$ from S3645. At $k=5$, $e_{\mathrm{sh}}=0$: $T=a_N+17$, $d_2=T$. Suppose an exact decomposition of rank $M\le n^{2+\epsilon}$ exists. Theorem 2.2 and S3645 give $\delta\binom n5\le(M+\binom M2)D_5(T)\le2M^2(6\log_2n)^5\le2n^{4+2\epsilon}(6\log_2n)^5$ for large $n$, false since $4+2\epsilon<5$. So $\chi(D^n_5)>n^{2+\epsilon}$ for all large $n$, which is S0045. $\square$

Both conjectures are implied by their conclusions: if no decomposition of rank $\le n^{2+\epsilon}$ exists they hold vacuously. So each reduction is an equivalence with a fixed-layer lower bound, and the conjecture records what a proof would have to show about low-rank decompositions, not an independent weakening. The same is true of S3103 relative to S0622.

## 5. Free-cone lemmas (S3647, S3648, S3649, S3650)

Notation (S2560, S2721). For a non-empty flat $W\subseteq\mathbb F_2^m$: $C_0(W)=\{i:e_i\in\mathrm{dir}(W)\}$, $s_0(W)=|C_0(W)|$, $S_1(W)=\{i:e_i\in W\}$, $s_1(W)=|S_1(W)|$. If $0\notin W$ then $S_1(W)\cap C_0(W)=\emptyset$, since $e_i\in W\cap\mathrm{dir}(W)$ puts $0$ in $W$.

**Lemma 5.1 (S3647).** If $0\notin W$ and $C\subseteq C_0(W)$ then $W\cap(\mathbb F_2^C\times\{0\})=\emptyset$. *Proof.* $\mathbb F_2^C\times\{0\}\subseteq\mathrm{dir}(W)$. A common point $x$ gives $0=x+x\in W$. $\square$

**Proposition 5.2 (S3648).** Let $\mathbf 1_{\Lambda_k^n}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$, $C\subseteq[n]$ with $|C|\ge k$, and $\mathcal D(C)=\{l:\ 0\notin A_l,\ C\subseteq C_0(A_l)\}$. Then $\chi(D^{|C|}_k)\le M-|\mathcal D(C)|$. *Proof.* Restrict the identity to $\mathcal Q=\mathbb F_2^C\times\{0\}$. The left side becomes $\mathbf 1_{\Lambda_k^{|C|}}$; each piece restricts to a stabilizer piece of $\mathbb F_2^C$ or to $0$; Lemma 5.1 kills each $l\in\mathcal D(C)$. $\square$

This is S3300(2) with the undefined $r_{\mathcal Q'}$ and the unsupported citation of S3180 removed. For $M=\chi(D^n_k)$ it reads $\chi(D^n_k)\ge\chi(D^{|C|}_k)+|\mathcal D(C)|$.

**Proposition 5.3 (S3649).** Let $\{W_l\}_{l\in K}$ be non-empty flats in $\mathbb F_2^m$, $m\ge k\ge2$, $\mu\ge1$. For $y\in\Lambda_k^m$ put $T(y)=\{l:y\in W_l\}$ and $W_y=\bigcap_{l\in T(y)}W_l$. Let $\mathcal C_\mu$ be the set of $y$ with $|T(y)|\ge\mu$ and $\mathrm{supp}(y)\subseteq C_0(W_y)$, and $\mathcal S_\mu$ the set of $y$ with $|T(y)|\ge\mu$ and $|\mathrm{supp}(y)\setminus C_0(W_y)|=1$. Then
$$\mu\,|\mathcal C_\mu|\le\sum_{l:\,0\in W_l}\binom{s_0(W_l)}k,\qquad |\mathcal S_\mu|\le\sum_{l:\,0\notin W_l}s_1(W_l)\binom{s_0(W_l)}{k-1}.$$

*Proof.* Note $C_0(W_y)\subseteq C_0(W_l)$ for $l\in T(y)$. Let $y\in\mathcal C_\mu$. Then $y\in\mathrm{dir}(W_y)$, so $0\in W_y$, and every $l\in T(y)$ has $0\in W_l$ and $\mathrm{supp}(y)\subseteq C_0(W_l)$; so $y$ is counted at least $\mu$ times on the right. Let $y\in\mathcal S_\mu$, $y=e_j+z$ with $\mathrm{supp}(z)\subseteq C_0(W_y)$, $j\notin C_0(W_y)$. Then $e_j\in W_y$. If $0\in W_y$ then $e_j\in\mathrm{dir}(W_y)$, a contradiction. So some $l\in T(y)$ has $0\notin W_l$, and for it $j\in S_1(W_l)$, $\mathrm{supp}(z)\subseteq C_0(W_l)$. $\square$

Consequence. If $s_0(W_l)\le\alpha m$ and $s_1(W_l)\le S_*$ for all $l$ and $|K|\le M$, then $|\mathcal C_\mu|\le\frac M\mu\alpha^k\binom mk$ and $|\mathcal S_\mu|\le MS_*\binom{\lfloor\alpha m\rfloor}{k-1}$. With $\alpha^k=\mu\delta_0/M$ the second bound is $\mu\delta_0\frac{kS_*}{\lfloor\alpha m\rfloor-k+1}\binom mk$: the factor $\mu$ is missing from S3300(3), whose multiplicity claim fails when $T(y)$ has a single origin-avoiding piece. No cap on $s_1$ follows from S3163, which contains no singleton pinning. The trivial cap $s_1\le m$ works if $\alpha$ is lowered to $(\delta_0/M)^{1/(k-1)}$: then $|\mathcal S_\mu|\le\delta_0\frac{km}{m-k+1}\binom mk$. S3182 is not used: R18 found its Regime III bound false, and the two bounds above have this direct proof.

**Proposition 5.4 (S3650).** Let $k\ge3$ be odd, $W\subseteq\mathbb F_2^m$ a flat, $0\notin W$, $s_0(W)\ge k$, $S_1(W)\ne\emptyset$, $W^{(k)}=\mathrm{aff}(W\cap\Lambda_k)$. Then $\mathrm{Even}(C_0(W))$ and $\mathrm{Even}(S_1(W))$ lie in $\mathrm{dir}(W^{(k)})$, and $S_1(W)\subseteq S_1(W^{(k)})$.

*Proof.* Fix $u\in S_1(W)$. For distinct $i,i'\in C_0(W)$ choose $J\subseteq C_0(W)\setminus\{i,i'\}$, $|J|=k-2$. Then $e_u+e_i+e_J$ and $e_u+e_{i'}+e_J$ lie in $W\cap\Lambda_k$, so $e_i+e_{i'}\in\mathrm{dir}(W^{(k)})$. For $u,v\in S_1(W)$ and $J'\subseteq C_0(W)$, $|J'|=k-1$: $e_u+e_{J'},e_v+e_{J'}\in W\cap\Lambda_k$, so $e_u+e_v\in\mathrm{dir}(W^{(k)})$. Since $k-1$ is even, $e_{J'}\in\mathrm{Even}(C_0(W))\subseteq\mathrm{dir}(W^{(k)})$, so $e_u=(e_u+e_{J'})+e_{J'}\in W^{(k)}$. $\square$

$s_0(W^{(k)})=0$ is S2820(2). Route 03 Thm 3.1(1) also states "no weight-1 vector lies in $W^{(k)}$"; that line is false, as its own proof finds, and the sealed S3301 does not contain it. The statement that $C_0$, $S_1$ are single swap classes is not repeated: it rests on S3140, whose clause (3) R17 found Wrong in part.
