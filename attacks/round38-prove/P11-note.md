# P11 note: reductions to the goal

Round 38, group P11, 2026-10-31. Every proof below is by hand; nothing was run.

Conventions. $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $v=v_\varpi$, so $v(2)=2$. $D_k(d)=\sum_{j\le k}\binom dj$ (S0041). $h_X(k)$ is the Hilbert function of S0047, the dimension of the degree-$\le k$ polynomials restricted to $X\subseteq\mathbb F_2^n$. Three facts are used freely, all in S0047: (a) $h$ is monotone and subadditive under union, $h_X(k)\le|X|$; (b) $h_F(k)=D_k(\dim F)$ for a flat $F$; (c) $h_X(k)=|X|$ for $X\subseteq\Lambda_k$.

Sections: S2150, S2364, S2488, S2544, S2890, S3225, in list order.

## S2150 {#s2150}

Outcome D. No proof, and no refutation. What follows is the state of the gap.

**Reading.** $W$ is undefined in S2149. I read it as in route 24: $W=\{l:v_\varpi(c_l)<0\}$. The coefficients are in $\mathbb Q(i)$, by S4170(2) after absorbing a $\mu_8$ constant; S2149's ring $\mathbb Z[\zeta_8]_{(\varpi)}$ plays no role below.

**What S4104(3) gives under S2149.** Fix $(\mu_0,k)$ with $k>2\mu_0$, $e_{\mathrm{sh}}=0$. Let $T_0=3\mu_0+k+\lceil k\log_2n\rceil$. Take $\hat s_{\mu_4}\ge s_{\mu_4}(\mu_0)$ so large that $T_*(\mu_0)=a_N+\lceil\frac k2(\hat s_{\mu_4}+3)\rceil\ge T_0$; since $\lceil k\log_2n\rceil-a_N=O_k(1)$, a constant $\hat s_{\mu_4}=O_{k,\mu_0}(1)$ does. Then $H_{\mathrm{deep}}\subseteq W_{>T_0}$, because the threshold only went up, so every point of multiplicity $\le\mu_0$ for $W_{>T_0}$ has multiplicity $\le\mu_0$ for $H_{\mathrm{deep}}$. With $Y:=\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*(\mu_0)}$, S4104(3) at $E_{\mathrm{ov}}=Y$ and (a), (c) give
$$N\le\Big(|L|+\sum_{j=2}^{\mu_0}\tbinom{|H_{\mathrm{deep}}|}j\Big)D_k(T_*(\mu_0))+|Y\cap\Lambda_k|+h_{Y\setminus\Lambda_k}(k)+D_{k-1}(n).\tag{1}$$
S2149 gives $|Y\cap\Lambda_k|\le(1-\delta)N$ on the modified decomposition. The points of weight $<k$ cost at most $D_{k-1}(n)=o(N)$ by (a). So everything is proved except a bound on the part above the layer.

**Missing lemma.** With $Y^+:=\{x\in Y:|x|>k\}$: for an optimal decomposition, after the same modification, $h_{Y^+}(k)\le(\delta-\delta')N$ for a constant $\delta'>0$. Given this, (1) gives $(\delta'-o(1))N\le(M'+1)^{\mu_0}D_k(T_*(\mu_0))$ with $M'\le\chi(D^n_k)+O(n^2)$, which is the sealed display, since $D_k(T_*(\mu_0))=O_{k,\mu_0}((\log n)^k)$. Closure cannot avoid such a bound: if $n>2k$ and $Y^+\supseteq\{|x|>k\}$, then $Y^+$ contains the radius-$k$ ball around $1^n$, no non-zero polynomial of degree $\le k$ vanishes on it, and $h_{Y^+}(k)=D_k(n)\ge N$. This is Example E of `attacks/round35-repair/referee-X4.md`; it is not rank-attaining, so it refutes nothing.

**What I tried.** (i) Isolating with the subcube $W_y$ (S3621(2)): removes weights $<k$ only, as above. (ii) Raising the degree of the test polynomial: killing all weights above $k$ needs degree of order $n$, and such a polynomial pairs non-trivially with every piece of smaller dimension. (iii) Restricting to coordinate subcubes, or using S2149 at other $n$: restriction keeps weights, and a restricted decomposition need not be optimal, so S2149 does not apply to it. (iv) Using optimality through linear independence: it constrains nothing at a given off-layer point. None of these moves information from layer points to points above the layer.

The Hilbert form is proved: S4093(3) at general $\mu_0$, S3221 at $\mu_0=2$. No new card: (1) is S4104(3) plus (a), (c).

## S2364 {#s2364}

Outcome B. The sealed text is partly undefined, and clause 1, second bullet, is false in its own ring. The true content is on S2242 and S2880.

**Undefined terms.** "$T_*$-trapping core matching union", $Q_H$, $F_{\mathrm{sh}}$, (H-surv), (H-pair), $\widetilde G_H^{\mathrm{red}}$, $\widetilde M_H^{\mathrm{red}}$, $d_{\max}$ and the $\delta$ of clause 3 occur in no other card (grep over `ledger/cards/`). S2240 to S2244 define none of them. I read the hypotheses by the sentence that follows them: the surviving deep pieces on $Q_H$ split into same-flat pairs of depth $\ge e_{\mathrm{sh}}+3$.

**The ring.** S2240 to S2244 work in $\mathbb Z_{(2)}[i]$, where $v(2)=2$. The sealed text sets $\varpi'=1-\zeta_8$, $v'(2)=4$, and the proof uses $v'(2\alpha)=4$. So depth $e_{\mathrm{sh}}+3$ in $v'$ is below what S2242(2) needs.

**Counterexample to clause 1, second bullet.** Let $n\ge3$, $1\le k\le n$, $k\le T_*\le n-2$, $c=\varpi'^{-4}$, $u=2c$, so $v'(u)=0$. Then
$$\mathbf 1_{\Lambda_k}=c\,\mathbf 1_{\mathbb F_2^n}+c\,(-1)^{x_1}\mathbf 1_{\mathbb F_2^n}-u\,\mathbf 1_{\{x_1=0\}}+\sum_{y\in\Lambda_k}\mathbf 1_{\{y\}},$$
since the first two terms sum to $2c\,\mathbf 1_{\{x_1=0\}}$. Take $H=\emptyset$, $Q_H=\mathbb F_2^n$. The two pieces on $\mathbb F_2^n$ have depth $4$; all others have depth $0$, so $e_{\mathrm{sh}}=0$. The only deep pieces form one same-flat pair $P$, with $A_P=\mathbb F_2^n$, $e_P=4\ge e_{\mathrm{sh}}+3$. The low union is $U_{\le T_*}=\Lambda_k$. The pair sum $S_P$ is $u$ on $\{x_1=0\}$ and $0$ on $\{x_1=1\}$, so $v'(S_P)\ge0=-e_{\mathrm{sh}}$ everywhere: the lead sentence of clause 1 holds. The ratio $(-1)^{x_1}$ is non-constant, so the second bullet applies, and it says two false things.

- The locus $\{v'(S_P)\ge-(e_P-3)=-1\}$ is all of $A_P$, not inside a proper hyperplane.
- For every hyperplane $H_P$, the half-flat $A_P\setminus H_P$ has $2^{n-1}>\binom nk=|U_{\le T_*}|$ points (true for all $n\ge3$), so it is not in $U_{\le T_*}$.

The error in the proof: $v'((1+\alpha)-(1-\alpha))=4$ gives $\min(v'(1+\alpha),v'(1-\alpha))\le4$, not $\le2$. At $\alpha=1$ both valuations are $\ge4$.

**The route's own ring does not save it.** Over $\mathbb Z_{(2)}[i]$ take $c=\varpi^{-3}$ and the pair $c\,\mathbf 1_{\mathbb F_2^n}$, $-c\,(-1)^{x_1x_2}\mathbf 1_{\mathbb F_2^n}$, whose sum is $2c\,\mathbf 1_B$ with $B=\{x_1=x_2=1\}$; cancel it by point pieces on $B$, and add the layer by point pieces. All other pieces are low, so with $e_{\mathrm{sh}}$ read on high pieces, as $H_{\mathrm{sh}}$ of S2240, $e_{\mathrm{sh}}=0$ and $e_P=3$. The locus is $\{x_1x_2=0\}$, of density $\frac34$, which affinely spans $\mathbb F_2^n$. So "a single affine hyperplane" is wrong there too. The correct statement is the atom $Q_{12}(\zeta_{12})$ of S2242(2).

**What holds, and where.**

- Clause 1 lead sentence and the collapse: S2242(2), (3) over $\mathbb Z_{(2)}[i]$. The cell lies in one atom, and the other atoms lie in $U_{\le T_*}\cup\mathrm{Ov}_3(H_{\mathrm{deep}})$. If the ratio is constant on $A_P$, the pair is one piece, of depth $\le e_{\mathrm{sh}}$ as soon as the cell is non-empty, by S2240(1).
- Clause 2 (depth-$2$ web): S2880(1), (2). It is better than the sealed form: same flats $A_l$, no pair flats, coefficients in $\varpi^{-(e_{\mathrm{sh}}+2)}R$.
- Clause 3: S2880(3) at $e_{\mathrm{sh}}=0$: $N\le|L|D_k(T_*)+h_{E_{\mathrm{ov}}}(k)$ at $T_*=a_N-1+\lceil5k/2\rceil$, one below the sealed threshold, with no $\binom{|H_{\mathrm{deep}}|}2$ term. Route 04 Theorem 5.1(3) at $T=a_N+\lceil5k/2\rceil$ follows the same way: S2880(2) at $T$, then S4170(3) with $e=2$, $a=a_N$. The clause "$a_N+\lceil3k/2\rceil+1$ when $\mu_R=1$", the bound $r=\Omega(n^{\delta k})$ and the claim $a_N<2k$ have no definition or proof: $a_N$ grows with $n$.

`superseded_by: S2880`. The card has no live user.

## S2488 {#s2488}

Outcome D. Clauses 1 and 2 are proved below. Clause 3 is proved in a narrower form, card S4420; three cases stay open.

**Readings.** Notation of S2100. For a realised $T$ fix $j_0\in T$ and put $h_j=\tau_j/\tau_{j_0}$ on $A_T$. For $S\subseteq A_T$ let $\mathcal P(S)=\{(h_j(x))_{j\in T}:x\in S\}$; another $j_0$ gives a bijection. $K_0(F_*)$ is the period group $\{y\in\mathrm{dir}(F_*):h_j(x+y)=h_j(x)\ \forall x\in F_*,\ j\in T\}$, which is route 10's "constant up to a common character" on cosets; it is a subgroup, hence a subspace. $B_l=A_T\cap A_l$. For a flat $F\subseteq F_*$, $c^*_l(F)=\mathrm{codim}_F(B_l\cap F)$, and the sum runs over $l\in S_{\mathrm{high}}$ with $B_l\cap F\ne\emptyset$. $V_{F_*}=\mathrm{span}\{\tau_j\mathbf 1_{F_*}:j\in T\}$, $V_T=\mathrm{span}\{\tau_j\mathbf 1_{A_T}:j\in T\}$.

**Clause 1.** If $U+K_0=\mathrm{dir}(F_*)$, every coset of $K_0$ in $F_*$ meets $x_0+U$, and $h$ is constant on such cosets, so $\mathcal P(x_0+U)=\mathcal P(F_*)$. For the second sentence, $\mathrm{dir}(F)+K_0=\mathrm{dir}(F_*)$ lets us pick $U\le\mathrm{dir}(F)$ of dimension $d:=d_{\mathrm{pat}}(T)$ with $U\cap K_0=0$, $U+K_0=\mathrm{dir}(F_*)$. If $d\ge1$, S3807 with $A=A_T$, $S=S_{\mathrm{high}}$, $d_0=d$ gives $W=x_0+U\subseteq F\setminus\bigcup_{l\in S_{\mathrm{high}}}B_l$. If $d=0$, the sum is $<1$, so the proper subflats $B_l\cap F$ do not cover $F$ (each term is $<1$, and they cover a fraction at most the sum); take $W$ a point off them. Since $F$ avoids $S_{\mathrm{low}}$ (S3805), $W\subseteq\Omega_T$. Then $\mathcal P(F_*)=\mathcal P(W)\subseteq\mathcal P(\Omega_T)\subseteq\mathcal P(F_*)$. $\blacksquare$

**Clause 2.** Let $\mathcal P(\Omega_T)=\mathcal P(A_T)$ or $\mathcal P(\Omega_T)=\mathcal P(F_*)$; in both cases $\mathcal P(\Omega_T)=\mathcal P(F_*)$, as $\Omega_T\subseteq F_*\subseteq A_T$. Let $t=\sum_lc_ls_l\in L_V$. For $x\in F_*$ pick $x'\in\Omega_T$ with $h(x')=h(x)$. Then $g_T(x)=\tau_{j_0}(x)\sum_jc_jh_j(x)=\tau_{j_0}(x)\tau_{j_0}(x')^{-1}t(x')\in R$. So $g_T\in L_{V_{F_*}}$. Rows of equal pattern are proportional, so $\dim V_{F_*}=\rho_T$. Hence S2107 on $V_{F_*}$ gives $\varpi^{2\lceil\log_2\rho_T\rceil}g_T\in L_S(V_{F_*})$. $\blacksquare$

**Theorem (S4420, clause 3).** Let $B$ be a finite family of unit-entry stabilizer states as in S2100, and $f\ge0$ an integer. Suppose every realised $T$ satisfies (i) $\epsilon_T\le f$, or (ii) $\mathcal P(\Omega_T)=\mathcal P(A_T)$ and $a_{\max}(V_T)\le f$. Then $\varpi^fL_V\subseteq L_S(V^{\mathrm{cell}})$.

*Proof.* Let $t=\sum_lc_ls_l\in L_V$. List the cells of type (ii) as $T_1,\dots,T_m$ with $|T_1|\le\dots\le|T_m|$, and put $r_0=t$. Inductively $r_i\in R^{2^n}$, $r_i=0$ off $\bigcup_lA_l$, $r_i=0$ on $\Omega_{T_e}$ for $e\le i$, and on each realised $\Omega_U$ the function $r_i$ is a $\mathbb Q(i)$-combination of $\tau_j$, $j\in U$. Given $r_i$, let $T=T_{i+1}$, write $r_i=\sum_{j\in T}b_j\tau_j$ on $\Omega_T$, and put $g_{i+1}=\sum_{j\in T}b_j\tau_j\mathbf 1_{A_T}$. As in clause 2, $g_{i+1}$ is integral on $A_T$, so $g_{i+1}\in L_{V_T}$ and $\varpi^fg_{i+1}\in L_S(V_T)\subseteq L_S(V^{\mathrm{cell}})$. Put $r_{i+1}=r_i-g_{i+1}$. It vanishes on $\Omega_T$. On $\Omega_U$: if $T\not\subseteq U$, then $\Omega_U\cap A_T=\emptyset$, and nothing changes; if $T\subseteq U$, the form is kept. If $e\le i$ then $T\not\subseteq T_e$, by the ordering and $T\ne T_e$, so $\Omega_{T_e}$ stays clear.

Now $r_m$ is integral, zero on type (ii) cells, and on any other realised $U$ it is integral and in the $\mathbb Q(i)$-span of the columns of $N_U$. So $\varpi^{\epsilon_U}r_m|_{\Omega_U}\in\Lambda_U$, as $\epsilon_U$ is the exponent of $\mathrm{tors}(R^{\Omega_U}/\Lambda_U)$. Hence $\varpi^fr_m|_{\Omega_U}=N_U\phi(U)$ with $\phi(U)\in R^U$. Put $\phi(U)=0$ on type (ii) cells and on non-realised $U\in\mathcal I(B)$. Moebius as in S2100: $d_{l,T}=\sum_{l\in T'\subseteq T}(-1)^{|T\setminus T'|}\phi_l(T')$ gives $\sum_{l\in T\subseteq U}d_{l,T}=\phi_l(U)$, so $\sum_{T,l}d_{l,T}\tau_l\mathbf 1_{A_T}=\varpi^fr_m$ at every point. Thus $\varpi^fr_m\in L_{B^{\mathrm{cell}}}\subseteq L_S(V^{\mathrm{cell}})$, and $\varpi^ft=\varpi^fr_m+\sum_i\varpi^fg_i\in L_S(V^{\mathrm{cell}})$. $\blacksquare$

Check at $n=2$: $s_1=\mathbf 1$, $s_2=(-1)^{x_1}$, $s_3=\mathbf 1_{\{x_2=1\}}$. Then $T=\{1,2\}$ is non-flat with $\Omega_T=\{x_2=0\}$ and $\mathcal P(\Omega_T)=\mathcal P(A_T)$, and $a_{\max}(V_T)=0$; the flat cell $\{1,2,3\}$ has rank 2 and $a_{\max}=0$. For $t=\frac12s_1+\frac12s_2=\mathbf 1_{\{x_1=0\}}\in L_V$ the first step already gives $g_1=t$, $r_1=0$, and $f=0$ is right.

This is S2101(ii) with non-flat pattern-complete cells added. The subtraction $t-\sum_Tg_T$ of S2481(1) does not work directly: $g_T$ does not vanish on $\Omega_U$ for $U\supsetneq T$, which is why the ordered recursion is needed.

**Corollary (S4420, clause 4).** Let $f(\mu)=2\lceil\log_2\mu\rceil$. If $a_{\max}(V_T)\le f(\mu)$ for every flat cell and every pattern-complete cell, in particular under S2107, and every realised non-flat cell $T$ satisfies one of: (a) $|T|\le4$; (b) all ratios real on $\Omega_T$, $|T|\le6$; (c) $|T|=5$, $\mu\ge9$; (d) $\mathcal P(\Omega_T)=\mathcal P(A_T)$; (e) $\epsilon_T\le f(\mu)$, for example the hypothesis of S2481(2); then $r(V,V^{\mathrm{cell}})\le f(\mu)$.

*Proof.* A non-flat cell has $|T|\le\mu-1$ (S2101). By S2100(ii): $s(1)=0$, $s(2)=2$, $s(3)\le3$, $s(4)=5$, $s(5)\le8$, $s_{\mathbb R}(\rho)\le6$ for $\rho\le6$, and $\rho_T\le|T|$. Against $f(2)=2$, $f(3)=f(4)=4$, $f(\mu)\ge6$ for $\mu\ge5$, $f(\mu)\ge8$ for $\mu\ge9$, cases (a), (b), (c) give (i) of the Theorem at $f=f(\mu)$: at $\mu\le4$ a cell has $|T|\le3$, with $\epsilon_T\le3$ if $\mu\ge3$ and $\epsilon_T=0$ if $\mu\le2$. Case (d) is (ii). S2481(2) gives $\epsilon_T\le2\lceil\log_2(\mu-1)\rceil$. Flat cells are (ii). $\blacksquare$

**What stays open in sealed clause 3.** With $f=f(\mu)$:

1. $\mu\in\{6,7,8\}$, non-real non-flat cell with $|T|=5$. At $\mu=6$ the sealed hypothesis is empty, so clause 3 reads "S2107 implies S1908 at $\mu=6$". Missing lemma: if $r\in R^{2^n}$ is supported on such an $\Omega_T$ and $r|_{\Omega_T}$ lies in the column span of $N_T$, then $\varpi^6r\in L_S(V^{\mathrm{cell}})$. By the proof above this is all that remains, and here $\epsilon_T$ may be $7$ or $8$ (S2485), so Smith alone does not give it.
2. A cell with $\mathcal P(\Omega_T)=\mathcal P(F_*)$ and $F_*\subsetneq A_T$. Then $V_{F_*}\not\subseteq V^{\mathrm{cell}}$, so $L_S(V_{F_*})$ does not help, and clause 2's parenthesis changes the closure. Missing lemma: a bound on $\epsilon_T$ here, or a transfer of $L_S(V_{F_*})$ into $L_S(V^{\mathrm{cell}})$.
3. A cell with only the hypothesis of S2481(3): it gives $2k+2\max_jv_2(2^{c'_S}-m_S(\psi_j))$, not $f(\mu)$. Its odd branch is S4312(3) and falls under (e).

I do not know that the sealed clause fails. In cases 1 and 2 a refutation would have to produce a basis with $r>f(\mu)$ while S2107 holds, and S2107 is open.

## S2544 {#s2544}

Outcome B. Target S4421, new.

**Faults of the sealed text.** The symbols $\delta_l(\cdot)$, $U_{\le T_*}$, $C$ are not defined: `uses` holds S2243 and S4102, and S4102 has "any reals $\delta_l$". The only definition with the sealed argument is in refuted S2543, a codimension of $\mathrm{aff}(A_l\setminus U)$. S1120's $\delta_l$ is a depth and takes no argument. The readings differ in force.

- Codimension reading. $\delta_l\ge3$ forces $A_l\setminus U$ into a subflat of codimension $\ge T_*+4$ in $A_l$, so every piece of dimension above $T_*+\log_2M+1$ has $\delta_l=0$, whatever its 2-adic depth. If no piece has $\delta_l\ge 3$, the display reads $N\le MD_k(T_*)+D_{k-1}(n)$ for that decomposition, with arbitrarily deep high pieces. No proof reaches this: closure charges deep pieces, and this is what S2543 failed on (N03).
- Depth reading. A piece with $d_l^{(k)}\le T_*<d_l$ of large depth is not in $H_{\mathrm{deep}}$, so overlaps among such pieces are charged to nobody. The display would again say $N\le MD_k(T_*)+D_{k-1}(n)$ when all deep pieces miss the layer. Closure pays Hilbert functions in $\mathbb F_2^n$, and S4102 records that nothing replaces the hull-clipped capacity.

I cannot refute either reading: both need a decomposition with $M\ll N/\mathrm{polylog}$, and the only known upper bound is $(c_k^*+o(1))N$ (S0310). So the fault is the undefined symbol and the unproved hull step.

**What the review got wrong.** The first missing step in the History, "$a_N\approx\log_2n$ is below the S0052 threshold", is not missing. S3621 needs only $a\ge\min(k,\lceil\log_2|P|\rceil)$, so for valuation-deep pieces a threshold of size $\log_2n$ is fine, and a constant is too.

**Theorem (S4421).** Let $k\ge2$, $n\ge k$, $a$ an integer with $a\ge\min(k,a_N)$, $T_a=a+\lceil7k/2\rceil$, $T_1\ge T_2\ge T_a$. Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb Q(i)$. Let $L_{T_1}$, $H^{>T_1}_{\mathrm{deep}}$, $U^{\mathrm{pair}}_{T_1,T_2}$ be as in S3832. For every $E\subseteq\mathbb F_2^n$ containing $\mathrm{Ov}_3(H^{>T_1}_{\mathrm{deep}})\setminus U^{\mathrm{pair}}_{T_1,T_2}$,
$$N\le|L_{T_1}|D_k(T_1)+\tbinom{|H^{>T_1}_{\mathrm{deep}}|}2D_k(T_2)+h_E(k).\tag{2}$$

*Proof.* Same as S3832, with S3621 for S4170(3). S2243 at threshold $T_1\ge k$ gives the web $\widetilde G_H$: the pieces $c_l\tau_l\mathbf 1_{A_l}$, $l\in H_{\mathrm{sh}}$, of depth $\le2$ and dimension $>T_1$, and for each pair $P$ two pieces on $A_P$ of depth $\le4$, with $\widetilde G_H=\mathbf 1_{\Lambda_k}$ off $U_{\le T_1}\cup\mathrm{Ov}_3(H^{>T_1}_{\mathrm{deep}})$. Let $\widetilde G$ drop the pair pieces with $\dim A_P\le T_2$, and $X=U^{\mathrm{pair}}_{T_1,T_2}\cup E$. A point $x\notin X$ is not in $U_{\le T_1}$, not in $\mathrm{Ov}_3$, and not on a dropped flat, so $\widetilde G(x)=\mathbf 1_{\Lambda_k}(x)$. Every piece of $\widetilde G$ has dimension $>T_2\ge a+\lceil\frac k2(4+3)\rceil$ and depth $\le4$. If $\Lambda_k\subseteq X$, then $N\le h_X(k)$ by (a), (c). Otherwise S3621(1) applies with $E:=X$ and this $a$, as $a\ge\min(k,a_N)\ge\min(k,\lceil\log_2|\Lambda_k\setminus X|\rceil)$, and gives $N\le h_X(k)$. Finish with (a), (b). $\blacksquare$

At $a=a_N$ this is S3832. At $a=k$, $T_1=T_2=T_k=k+\lceil7k/2\rceil$ is a constant: $14$ at $k=3$, $9$ at $k=2$. The sealed $T_*=a_N'+11$ ($k=3$), $a_N'+8$ ($k=2$), with $a_N'\approx\log_2n$, are of the form $T_a$ once $a_N'\ge k$.

**Corollary (S4421, clauses 2, 3).** Let $T\ge T_a$, $H=H^{>T}_{\mathrm{deep}}$, and $E$ as above at $T_1=T_2=T$ with $h_E(k)\le(1-\eta)N$, $\eta\in(0,1]$. Then $(|L_T|+\binom{|H|}2)D_k(T)\ge\eta N$ by (2).

- Since $|L_T|+|H|\le M$, $|L_T|+\binom{|H|}2\le\binom{M+1}2\le M^2$, so $M\ge(\eta N/D_k(T))^{1/2}$.
- If $\binom{|H|}2D_k(T)\le\eta N/2$, then $M\ge|L_T|\ge\eta N/(2D_k(T))$.
- At $k=2$, $n\ge3$, $|H|\le\sqrt\eta\,n/(T+2)$: $D_2(T)=\frac12(T^2+T+2)\le\frac12(T+2)^2$, so $\binom{|H|}2D_2(T)\le\frac14\eta n^2\le\frac34\eta N$, and $M\ge\eta N/(4D_2(T))$.

So at $k=3$ the sealed rates hold for valuation-deep pieces, and at constant $T$ without the logarithms. Check: $T=14$, $D_3(14)=470$; $T=9$, $D_2(9)=46$. For $n\le T$ all pieces are low and (2) is trivial.

S2707 and S2826, the two cards with S2544 in `uses`, are deprecated and refuted, so no live card is touched.

## S2890 {#s2890}

Outcome D. Reading: $a_2=a_N$ (S3906), tree and hubs as in S2887, S2889, which require on a regular leaf or hub $F$ that $g:=g_{\mathrm{full},F}^{\mathrm{deep}}$ has values in $\varpi^{-e_{\mathrm{sh}}}R$ on $F$ and $\dim F\ge a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+a_{\mathrm{full}}(F)+3)\rceil$. S2887, S2889, S2886 are refuted, but only their notation is needed; I use S4043, S4044, S4045.

**The gap, narrowed.** S4041(2) gives the node bound needed by S4043, S4044, S4045 at $a_{\mathrm{full}}\le2$ only. The threshold in its proof can be lowered from $a_N$ to $k$, as S3631 suggests for such pairings. This gives a much wider regime, and with S2107 the sealed rates.

**Theorem (S4422).** In the notation of S3797, with $k\ge2$ and $a_N\ge k$, let $F$ be an affine flat with $\dim F>T_*$ and $g(x)\in\varpi^{-e_{\mathrm{sh}}}R$ on $F$. Let $V$, $\rho$, $a_{\mathrm{full}}(F)$ be as in S4041 and $\Delta:=\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$. For an integer $A\ge a_{\mathrm{full}}(F)$ put $\tau^\sharp_A=k+\lceil\frac k2(e_{\mathrm{sh}}+A+3)\rceil$, $T^\sharp_A=\max(T_*,\tau^\sharp_A-1)$. Then:

1. $|F\cap\Lambda_k|\le|L(F)|D_k(T_*)+\rho D_k(\tau^\sharp_A-1)+h_\Delta(k)\le MD_k(T^\sharp_A)+h_\Delta(k)$.
2. If $k+\lceil\frac k2(a_{\mathrm{full}}(F)-2)\rceil\le a_N$, then $|F\cap\Lambda_k|\le(|L(F)|+\rho)D_k(T_*)+h_\Delta(k)\le MD_k(T_*)+h_\Delta(k)$.

*Proof.* Let $S=F\cap\Lambda_k$. As in S4041's proof (W3-B note, section 1): $L_S(V)$ is free of rank $\rho$ with an $R$-basis of rays $s_i=\sigma_i\mathbf 1_{B_i}$, $B_i\subseteq F$ flats, and since $\varpi^{e_{\mathrm{sh}}}g\in L_V$ and $\varpi^{a_{\mathrm{full}}(F)}L_V\subseteq L_S(V)$, $g=\sum_{i\le\rho}b_is_i$ with $v(b_i)\ge-(e_{\mathrm{sh}}+A)$. Let $I_{\mathrm{hi}}=\{i:\dim B_i\ge\tau^\sharp_A\}$ and $I_{\mathrm{lo}}$ the rest. Again as there, with $E=U_{\le T_*}(F)\cup\Delta$, $E'=E\cup\bigcup_{i\in I_{\mathrm{lo}}}B_i$ and $G$ the sum of the shallow pieces with $\dim(A_l\cap F)>T_*$, the replaced proper deep pieces (S2880 on $F$, depth $\le e_{\mathrm{sh}}+2$) and $\sum_{i\in I_{\mathrm{hi}}}b_is_i$, one has $G=\mathbf 1_S$ on $F\setminus E'$.

Let $y\in S\setminus E'$. Put $W_y=\{x:x_i=1\ \forall i\in\mathrm{supp}\,y\}$, $W=F\cap W_y$, a flat through $y$ cut from $F$ by $k$ affine equations. For $x\in W\setminus E'$, $G(x)=\mathbf 1_S(x)=\delta_{x,y}$, since $x\supseteq y$ has weight $k$ only at $y$. A piece $F_\alpha\subseteq F$ of $G$ with $F_\alpha\cap W\ne\emptyset$ has $\dim(F_\alpha\cap W)\ge\dim F_\alpha-k$. Shallow and replaced pieces have $\dim F_\alpha\ge T_*+1=a_N+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil\ge k+\frac k2(e_{\mathrm{sh}}+5)$, using $a_N\ge k$, and depth $\le e_{\mathrm{sh}}+2$. Pieces of $I_{\mathrm{hi}}$ have $\dim F_\alpha-k\ge\frac k2(e_{\mathrm{sh}}+A+3)$ and depth $\le e_{\mathrm{sh}}+A$. So S3620 applies with exceptional set $E'$: $y\in\mathrm{cl}_k(E'\cap W)\subseteq\mathrm{cl}_k(E')$. Hence $S\setminus E'\subseteq\mathrm{cl}_k(E')$, and $|S|=h_S(k)\le h_{E'\cup S}(k)=h_{E'}(k)$ by (c) and the definition of closure. If $S\subseteq E'$ the same count holds at once. Finally $h_{E'}(k)\le|L(F)|D_k(T_*)+\sum_{i\in I_{\mathrm{lo}}}D_k(\dim B_i)+h_\Delta(k)$, each $\dim B_i\le\tau^\sharp_A-1$, $|I_{\mathrm{lo}}|\le\rho$. And $|L(F)|+\rho\le M$ since $\dim F>T_*$ makes $L(F)$ disjoint from the full sector. This is clause 1.

For clause 2 take $A=a:=a_{\mathrm{full}}(F)$. By $\lceil x+y\rceil\le\lceil x\rceil+\lceil y\rceil$,
$$\tau^\sharp_a-1\le k-1+\big\lceil\tfrac k2(e_{\mathrm{sh}}+5)\big\rceil+\big\lceil\tfrac k2(a-2)\big\rceil\le a_N-1+\big\lceil\tfrac k2(e_{\mathrm{sh}}+5)\big\rceil=T_*.\quad\blacksquare$$

The condition of clause 2 reads $a_{\mathrm{full}}(F)\le\frac2ka_N$, about $2\log_2(n/k)$. At $a_{\mathrm{full}}\le2$ it holds as soon as $a_N\ge k$; so clause 2 contains S4041(2) there.

**Consequences for S2890.** Let $a_N\ge k$, $M=\chi(D^n_k)$.

Suppose $a_{\mathrm{full}}\le A$ on every regular leaf, hub, or on the terminal subcube, and write $D=D_k(T^\sharp_A)$. By the ceiling inequality above, $T^\sharp_A=T_*$ whenever $A\le\frac2ka_N$.

- Clause (1). The leaves partition $\mathbb F_2^n$ (S4160(1)), a low leaf has $|F_v\cap\Lambda_k|\le D_k(T_*)$ by (a), (b), (c), and a regular leaf obeys clause 1. As in S4043, $\delta N\le|\mathcal L_{\mathrm{term}}|MD$. So $\chi(D^n_k)\ge\delta N/(|\mathcal L_{\mathrm{term}}|D)$.
- Clause (2). By S2880(3), $N\le|L|D_k(T_*)+h_{\Delta_3(H_{\mathrm{deep}})}(k)$, with $h_{\Delta_3(H_{\mathrm{deep}})}(k)\le h_{\Delta_3^{\mathrm{out}}}(k)+|\Delta_{3,\mathrm{rem}}^{\mathrm{in}}|+\sum_b|A_*^{(b)}\cap\Lambda_k|$ by (a), (c). Each hub obeys clause 1. So the sealed hypothesis gives $\delta N\le(B+1)MD$. This is direct; the sum in S4044 is larger than the sealed one, so S4044 is not quoted here.
- Clause (3). $|\mathcal Q_R\cap\Lambda_k|=\binom{n_R}k$ and clause 1 give $\chi(D^n_k)\ge\delta\binom{n_R}k/D$, once $n_R>T_*$.

So at $A\le\frac2ka_N$ one gets the sealed displays of (1), (2), and of (3) without the term $\sum_ir_i$. For $A=O_k(\log n)$ one gets $D=O_k((\log n)^k)$, the sealed rates.

Under S2107: $a_{\mathrm{full}}(F)\le2\lceil\log_2\rho\rceil$, and $\rho\le M\le N$ since point states give $\chi(D^n_k)\le N$. So $A=2\lceil\log_2N\rceil=O_k(\log n)$ works, and **S2107 implies the rates of S2890(1), (2), (3)**. The sealed displays follow from S2107 on flats with $\rho\le n/(2k)$: then $\lceil\log_2\rho\rceil\le\log_2(n/k)\le a_N/k$.

**Missing lemma.** For the exact sealed statement: for an optimal decomposition, every flat $F$ with $\dim F>T_*$, $g$ congruent on $F$, and $a_{\mathrm{full}}(F)>\frac2ka_N$, satisfies $|F\cap\Lambda_k|\le MD_k(T_*)+h_\Delta(k)$; and for (3) a way to add $\sum_ir_i$, since $|L(\mathcal Q_R)|+\rho$ may already use all full pieces. For the rate alone: $a_{\mathrm{full}}(F)=O_k(\log n)$ on those flats, which is a single-flat log law in the sense of S2107 at dimension $\rho\le\chi(D^n_k)$.

I tried to avoid the rays altogether: $g$ mod $\varpi$ has $\mathbb F_2$-degree $\le3\rho$ (S2142 type), which only helps at bounded $\rho$; and a choice of ray basis with large $B_i$ is not available, since rays can be points (Example E of `attacks/round35-repair/referee-X2.md`). S2890 is not refuted: $M$ optimal excludes Example E.

## S3225 {#s3225}

Outcome D. The four routes separate as follows, in the reading $\mathbf 1_{\Lambda_k}$, $M=\chi(D^n_k)$, $k\in\{3,5\}$. The conclusion $\Omega(n^{2+\epsilon_0}/(\log n)^k)$ has $\epsilon_0$ from Routes C, D; for Routes A, B read it with $\epsilon_0=k-2$.

- **Route B** is proved: S4065 at $h_{\mathcal E_2}(k)\le(1-\delta)N$. The rate there is $(n/\log n)^k$.
- **Route A** has an undefined symbol: $\mathcal F_4^{\mathrm{hull},\le d}$ occurs on no other card, and hull capacity needs the off-layer term of S4066 (false without it: S2826(1)). What is proved is the ambient form. The proof of S2687(2) in W3-D note, section 5, works with $\mathcal T_{\mathrm{surv}}$ of S2687, any $d_4\ge T_*$, and any $d\ge T_*+2$ in place of $d_{\mathrm{cut}}(3)$. It gives $N\le|L|D_k(T_*)+$ the three terms, so if they sum to at most $(1-\delta)N$, then $M\ge\delta N/D_k(T_*)$. Note that $\mathcal T_{\mathrm{surv}}$ there has $e_3\ge1$. The sealed family has $e_3\ge3$, which is the family of the exchange at cutoff $2$ (S4143), and that exchange is not the one closed at this $T_*$ by S2880(3). It can be closed for large $n$: pieces of depth $\le4$ and dimension $>T_*$ clear S3621 at $a=k$ once $a_N\ge k+\lceil7k/2\rceil-\lceil5k/2\rceil$. So the $e_3\ge3$ form is within reach, but its cover must also hold the cells of S4143(1) with $\delta\ge3$ and $c_{l_1}-c_{l_2}\notin\varpi^{-2}R$, which the sealed parenthesis excludes.
- **Routes C, D** are S2890(1), (2), (3) with the same open lemma; see above. By S4422 they hold in the regime $a_{\mathrm{full}}\le\frac2ka_N$, and with the sealed rate under S2107. The rate is all S3225 claims, so S2107 implies Routes C, D of S3225, with the tree and hub data read as in S2890.

Missing lemma: that of S2890 for Routes C, D, and for Route A a definition of $\mathcal F_4^{\mathrm{hull}}$ together with a bound on the off-layer part (S4066). The word "equivalent" in the title is not claimed by the Statement and is not true of the proofs. No new card: each proved part is on S4065, S2687(2), S4043, S4044, S4045, S4422. Users S3548, S3553 keep their edge; I did not check them.

