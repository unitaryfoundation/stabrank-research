# Round 38, P01 note: hub absorption chain

Date 2026-10-31, agent P01. Read, not run. Proofs for the outcomes of S3025, S3267, S3269, S3275, S3278, S3303 and for the new cards S4320-S4325.

## 0. Conventions {#sec-0}

$R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $v=v_\varpi$, $v(2)=2$. For $\omega\in\mu_4$: $v(1+\omega)=\infty,2,1$ at $\omega=-1,1,\pm i$. Setting and notation of S2880 and S3797: $\varpi^3$-normalized coefficients $c_l=\varpi^{-e_l}u_l$, $u_l\equiv1\pmod{\varpi^3}$; S2342(1) reaches this form by absorbing a unit in $\mu_4$ into each $\tau_l$, which changes no term of the sum. $D_k(d)=\sum_{j\le k}\binom dj$ (S0041). $T_{\mathrm{deep}}(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$, $\mathrm{Ov}_r$ as in S3870.

Classical fact used without a card: a non-zero $\mathbb F_2$-polynomial of degree $\le D$ on a flat of dimension $d$ has at least $2^{d-D}$ non-zeros (Reed-Muller minimum distance). It is the fact behind S2620(3).

**Bits.** On a flat $F$, a ratio of two Clifford phases has the form $\omega\,i^{a}(-1)^{q}$ with $\omega\in\mu_4$, $a$ affine, $\deg q\le2$ (S2620). For fixed $\omega$ the map $(a,q)\mapsto\omega i^a(-1)^q$ is a bijection $\mathbb F_2^2\to\mu_4$. A Boolean function of one affine bit and one quadratic bit has degree $\le3$.

## S3025 (outcome B) {#S3025}

**Two readings of "hub-regular".** Clause (ii) says "$d$ satisfies S3023(2) or S3024(2)".

- Reading R1: "satisfies S3024(2)" means the hypothesis of that clause, $B_{\mathrm{full}}^{\mathrm{bad}}(F_j)=\emptyset$ along a chain. The clause states a depth display with no dimension condition, and only its last sentence names thresholds.
- Reading R2: it means the stated thresholds, $\dim F_m\ge T_*+3$ with all $\Delta\rho_j\le3$, or $\ge T_*+1$ with all $\Delta\rho_j\le2$.

**R1 is false.** This is X2's Example E' (`attacks/round35-repair/referee-X2.md`), rechecked. $k=2$, $n=13$, $e_{\mathrm{sh}}=0$: $\binom{13}2=78$, $a_N=7$, $T_*=6+5=11$. Let $F=\{x_{13}=0\}\cong\mathbb F_2^{12}$, $d=12>T_*$. On $F$, expand $\mathbf 1_{\Lambda_2^{12}}=\sum_{\alpha\in\mathbb F_2^{12}}b_\alpha\chi_\alpha$, $b_\alpha=2^{-12}K(|\alpha|)$, $K(w)=((12-2w)^2-12)/2$. The values of $K$ at $w=0,\dots,6$ are $66,44,26,12,2,-4,-6$, symmetric under $w\mapsto12-w$; none is zero and $v_2(K)\le2$. So $e_l\in\{20,22\}$. The decomposition is these 4096 pieces on $F$ and the 12 point pieces at $(e_i,1)$. It is exact: the layer has $66+12$ points. Then $H=H_{\mathrm{deep}}$ is the 4096 pieces, $L(F)=\emptyset$ (the points miss $F$), $F_{\mathrm{prop}}^{\mathrm{deep}}(F)=\emptyset$, and $g_{\mathrm{full},F}^{\mathrm{deep}}=\mathbf 1_{\Lambda_2^{12}}\in R$, so $B_{\mathrm{full}}^{\mathrm{bad}}(F)=\emptyset$. Take the chain $\mathbb F_2^{13}\supsetneq F$ and any two pieces $l_1,l_2$: $F=A_{12}$, $s_{\mathrm{deep}}=4096$. Clause (1) would read $66\le0$.

**R2 is unproved.** $F$ with $\rho\le8$ and $d$ at the threshold of S3023(2b), and at $k=2$ the branch $\rho=3$, $d\ge a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+6)\rceil$ of (2a) and all of (2c), have no proof (R12, W2-F, X2). No counterexample is known. So the sealed text overclaims under R2 and is false under R1. By the brief, this is outcome B.

**What is proved.** S3885 (refereed) has the inequality and the overlap containment on regimes (a)-(d). S4320 adds the cell sentences of (1), (2), and needs only the congruence. S4321 is (3), repaired at $s_{\mathrm{deep}}=3$ as X2 proposes. S4322 and S4325 are new regimes that bear on the missing step; they do not close it.

**Reading of (3).** $\mathcal P_{\mathrm{lead}}$ of S2803 (refuted) is read as: leader pairs of S3870 with $\mathcal T_3(l_1,l_2)\ne\emptyset$. Without $\mathcal T_3\ne\emptyset$, $s_{\mathrm{deep}}$ is uncontrolled and the proof below has no bound on $\rho$.

## S4320: cells on a congruent flat {#S4320}

Let $F$ be a flat with $d>T_*$ and $g:=g_{\mathrm{full},F}^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $F$. Let $x\in F\setminus U_{\le T_*}(F)$ and $J(x)=T_{\mathrm{deep}}(x)\cap F_{\mathrm{prop}}^{\mathrm{deep}}(F)$.

(1) $F_{\mathrm{full}}^{\mathrm{deep}}(F)\subseteq T_{\mathrm{deep}}(x)$ since $x\in F$. If $l\in T_{\mathrm{deep}}(x)$, then $x\in A_l\cap F\ne\emptyset$. If $\dim(A_l\cap F)\le T_*$, then $l\in L(F)$ and $x\in U_{\le T_*}(F)$, which is excluded. So $\dim(A_l\cap F)>T_*$, and $l$ is full or proper. The two sectors are disjoint by definition.

The same argument shows that every piece $l\in[M]$ active at $x$ has $\dim(A_l\cap F)>T_*$, so it lies in $H$. Hence
$$\mathbf 1_{\Lambda_k}(x)=\sum_{l\in H_{\mathrm{sh}},\,x\in A_l}c_l\tau_l(x)+g(x)+\sum_{l\in J(x)}c_l\tau_l(x).$$
The left side and the first two terms on the right lie in $\varpi^{-e_{\mathrm{sh}}}R$, so
$$\sum_{l\in J(x)}c_l\tau_l(x)\in\varpi^{-e_{\mathrm{sh}}}R.\tag{$*$}$$

(2) If $J(x)=\{l\}$, the sum has valuation $-e_l\le-e_{\mathrm{sh}}-1$, against $(*)$.

(3) Let $J(x)=\{l,l'\}$. If $e_l>e_{l'}$, the sum has valuation $-e_l<-e_{\mathrm{sh}}$, against $(*)$. So $e:=e_l=e_{l'}$. If $e\ge e_{\mathrm{sh}}+3$, multiply $(*)$ by $\varpi^e\overline{\tau_l(x)}$: with $\zeta=\overline{\tau_l(x)}\tau_{l'}(x)\in\mu_4$, $u_l+u_{l'}\zeta\in\varpi^{e-e_{\mathrm{sh}}}R\subseteq\varpi^3R$. Since $u_l\equiv u_{l'}\equiv1\pmod{\varpi^3}$, $1+\zeta\equiv0\pmod{\varpi^3}$, so $\zeta=-1$.

(4) $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))\subseteq\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))\setminus U_{\le T_*}(F)$ by S3797, so such a point has $|J(x)|\ge3$, and by (1) $|T_{\mathrm{deep}}(x)|\ge s_{\mathrm{deep}}+3$.

(5) The congruence holds in each regime of S3885. Regime (a): $g=-\sum_{l\in H_{\mathrm{sh}},F\subseteq A_l}c_l\tau_l\in\varpi^{-e_{\mathrm{sh}}}R$. Regimes (b), (c): it is a hypothesis of S3881, S3882. Regime (d): first conclusion of S3886. The inequality and containment are S3885. Finally $L(F)$ is disjoint from $F_{\mathrm{full}}^{\mathrm{deep}}(F)$, because a full piece has $\dim(A_l\cap F)=d>T_*$. So $|L(F)|\le M-s_{\mathrm{deep}}$. For $F=A_T$ with $T\subseteq H_{\mathrm{deep}}$, $T\subseteq F_{\mathrm{full}}^{\mathrm{deep}}(F)$, so $s_{\mathrm{deep}}\ge|T|$. $\square$

No dimension regime enters (1)-(4). The word "absorbed" in S3025(1) is (3) with (4): such a point is off $\mathrm{Ov}_3$ of the proper web, and at depth $\ge e_{\mathrm{sh}}+3$ its two proper phases cancel exactly. At depth $e_{\mathrm{sh}}+1,e_{\mathrm{sh}}+2$ the web of S2880 leaves those coefficients unchanged, so no discrepancy arises there either.

Test: the congruence cannot be dropped from (2). Let $c=\varpi^{-e}$, $e\ge e_{\mathrm{sh}}+3$, and add to a decomposition the null triple $a=c\mathbf 1_E$, $b=-c(-1)^{y}\mathbf 1_E$, $h=-2c\mathbf 1_{E\cap\{y=1\}}$. On $F=E$, $g=c(1-(-1)^y)$ is $0$ on $\{y=0\}$ and $2c$ on $\{y=1\}$, of valuation $2-e<-e_{\mathrm{sh}}$. So the congruence fails exactly on $\{y=1\}$, which is where the 3-cell $\{a,b,h\}$ lives. This is a sound example of a realized 3-cell on a pair hub off the regular case.

## S4321: leader-pair dichotomy {#S4321}

Setting of S3797, S2880, S3870 at the same $T_*$, $e_{\mathrm{sh}}$. Let $\{l_1,l_2\}$ be a leader pair with $\mathcal T_3(l_1,l_2)\ne\emptyset$, $F=A_{12}$, $d=\dim F$, $c_*=\lceil\log_2M\rceil+4$, $d>T_*+c_*+1$. Write $B=B_{\mathrm{full}}^{\mathrm{bad}}(F)$.

**Step 1: $s:=s_{\mathrm{deep}}\in\{2,3\}$.** Take $l_3\in\mathcal T_3(l_1,l_2)$ and $x_0\in\Omega^\circ_{\{l_1,l_2,l_3\}}$. Then $x_0\in F$ and $F_{\mathrm{full}}^{\mathrm{deep}}(F)\subseteq T_{\mathrm{deep}}(x_0)=\{l_1,l_2,l_3\}$. By S4080(1), the two largest exponents of this triple are equal and exceed the third. Since $e_{l_1}=e_{l_2}$, this forces $e_{l_3}<e_{l_1}$. So if $s=3$, then $F_{\mathrm{full}}^{\mathrm{deep}}(F)=\{l_1,l_2,l_3\}$ and $\delta:=e_{l_1}-e_{l_3}\ge1$, with $e_{l_3}\ge e_{\mathrm{sh}}+1$.

**Step 2: $B=\emptyset$ or $|B|\ge2^{d-3}$.** Put $e=e_{l_1}$, $n_1=e-e_{\mathrm{sh}}$, $W=\tau_{l_2}/\tau_{l_1}$ on $F$, and for $s=3$, $Y=\tau_{l_3}/\tau_{l_1}$. Multiplying $g$ by the unit $\overline{\tau_{l_1}}$, $x\notin B$ iff $\Phi(x)\in\varpi^{n_1}R$, where $\Phi=u_1+u_2W$ if $s=2$ and $\Phi=u_1+u_2W+\varpi^\delta u_3Y$ if $s=3$.

- $s=2$. $B$ is a Boolean function of the two bits of $W$, so of degree $\le3$. Done by Reed-Muller.
- $s=3$, $\delta\ge3$. Then $n_1\ge\delta+1\ge4$ and $\Phi\equiv1+W\pmod{\varpi^3}$. So $x\notin B$ forces $W(x)=-1$. Put $\omega_0=-1$.
- $s=3$, $\delta=2$. Then $n_1\ge3$ and $\Phi\equiv1+W+\varpi^2\pmod{\varpi^3}$, as $Y\equiv1\pmod\varpi$. So $x\notin B$ forces $v(1+W(x))=2$, that is $W(x)=1$. Put $\omega_0=1$.
- In these two cases let $G=\{x\in F:W(x)=\omega_0\}$; its indicator has degree $\le3$. If $G\ne F$, then $F\setminus G\subseteq B$ is non-empty of degree $\le3$. If $G=F$, then $\Phi=(u_1+u_2\omega_0)+\varpi^\delta u_3Y$ depends only on the two bits of $Y$, so $B$ has degree $\le3$.
- $s=3$, $\delta=1$. Then $n_1\ge2$, and modulo $\varpi^2$: $\Phi\equiv1+W+\varpi$. So $x\notin B$ forces $v(1+W(x))=1$, that is $W(x)=\pm i$. The set $\{W=\pm i\}$ is a level set of the affine bit of $W$. If it is not all of $F$, its complement is a non-empty subset of $B$ of degree $\le1$. So let $W=i(-1)^q$ on $F$, $\deg q\le2$.
  - If $n_1=2$: $1+W$ has valuation 1 at every point, so $\Phi=\varpi(\text{unit}+\text{unit})+\varpi^3(\cdot)\in\varpi^2R$, and $B=\emptyset$.
  - If $n_1\ge3$: modulo $\varpi^3$, $\Phi\equiv\varpi(1+Y)$ where $q=0$ and $\Phi\equiv\varpi(Y-i)$ where $q=1$, using $1+i=\varpi$, $1-i=-i\varpi$. So $x\notin B$ forces $Y(x)=\pm1$ where $q=0$ and $Y(x)=\pm i$ where $q=1$. Let $p$ be the affine form with $p(x)=0\iff Y(x)=\pm1$. Then $x\notin B$ forces $p(x)=q(x)$. If $p+q\not\equiv0$, then $\{p+q=1\}\subseteq B$ is non-empty of degree $\le2$. If $p\equiv q$, then $(W,Y)$ is a function of the affine bit $p$ and the quadratic bit of $Y$, so $B$ has degree $\le3$.

In every case $B=\emptyset$ or $B$ contains or equals the support of a non-zero polynomial of degree $\le3$.

**Step 3.** Suppose (b) fails: every $l\in F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ has $\mathrm{codim}_F(A_l\cap F)\ge c_*+1$. The hypothesis gives $d\ge T_*+\lceil\log_2M\rceil+6$, so each $l\in L(F)$ has $|A_l\cap F|\le2^{T_*}\le2^{d-\lceil\log_2M\rceil-6}$. Each proper piece has $|A_l\cap F|\le2^{d-\lceil\log_2M\rceil-5}$. $L(F)$ and the proper sector are disjoint, so by S4040, $|B|\le M\,2^{d-\lceil\log_2M\rceil-5}\le2^{d-5}<2^{d-3}$. By Step 2, $B=\emptyset$. Then $\rho\le s\le3$ and $d\ge T_*+6$, so S3881(i) or (ii) applies: this is regime (b) of S3885, and S4320 applies with $s_{\mathrm{deep}}\ge2$.

If (b) holds for $l$, then $A_l\cap F\ne\emptyset$ and $l_1,l_2,l$ are distinct members of $F_{\mathrm{full}}^{\mathrm{deep}}(A_l\cap F)$. $\square$

Check of Step 2 at $s=3$, $\delta=1$, $n_1=2$: $e_{l_3}=e_{\mathrm{sh}}+1$, $e=e_{\mathrm{sh}}+2$. At a point with $W=i$, $Y=1$: $\Phi\equiv1+i+\varpi=2\varpi\equiv0\pmod{\varpi^2}$, as claimed.

## S4322: degree closure on a flat, every rank {#S4322}

Setting of S3797, S2880, $k\ge2$. Let $F$ be a flat with $d>T_*$, $F_{\mathrm{full}}^{\mathrm{deep}}(F)\ne\emptyset$, $g:=g_{\mathrm{full},F}^{\mathrm{deep}}\in\varpi^{-e}R$ on $F$, where $e:=e_{\mathrm{sh}}$. Let $\rho$, $r$, $A=2(\rho-1)+r$ be as in S3880, and suppose $2(d-a_N)>(k+A)(e+2)$. Put $K=k+A$, $S=F\cap\Lambda_k$, $E=U_{\le T_*}(F)\cup\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$.

**Digits.** Let $I\subseteq F_{\mathrm{full}}^{\mathrm{deep}}(F)$ be a basis of the span of the $\tau_l|_F$, $l_0\in I$, and write the relative phases as in S2620: $\overline{\tau_{l_0}}\tau_j=\omega_ji^{\lambda_j}(-1)^{q_j}$. On $F$, $g$ is a $\mathbb Q(i)$-combination of the $\tau_j$, $j\in I$. So $h:=\varpi^e\overline{\tau_{l_0}}g$ is $R$-valued and is a function of the bit vector $(\lambda_j(x),q_j(x))_j$. Every $z\in R$ has a unique expansion $z=\sum_{t=0}^e\varepsilon_t(z)\varpi^t+\varpi^{e+1}z'$ with $\varepsilon_t(z)\in\{0,1\}$, $z'\in R$, because $R/\varpi=\mathbb F_2$. Put $\delta_t=\varepsilon_t\circ h$ and let $h'$ be the function $x\mapsto h(x)'$. Each $\delta_t$ is a Boolean function of those bits. The $\lambda_j$ span an $r$-dimensional space of affine forms modulo constants, so $\delta_t$ is a polynomial of degree $\le r+2(\rho-1)=A$ on $F$.

**Pairing.** If $S\setminus E=\emptyset$, then $|S|=h_S(k)\le h_E(k)$ at once. Otherwise let $y\in S\setminus E$ and suppose $p_1$ has degree $\le k$, $p_1|_E=0$, $p_1(y)=1$. As in the proof of S3783, take a product $p_2$ of at most $a_N$ affine forms with $p_2(y)=1$, $p_2=0$ on $(S\setminus E)\setminus\{y\}$; this uses $|S\setminus E|\le\binom nk\le2^{a_N}$. Let $W=F\cap\{p_2=1\}$, a flat of dimension $m\ge d-a_N$, and $p=p_1p_2$. Then $\sum_{x\in F}p(x)\mathbf 1_S(x)=1$.

Let $G_0$ be the sum of the shallow pieces with $\dim(A_l\cap F)>T_*$ and the replaced proper deep pieces $\tilde c_l\tau_l\mathbf 1_{A_l\cap F}$, $\tilde c_l\in\varpi^{-(e+2)}R$. As in the proofs of S3881 and S4041 (the transfer of S2880 to $F$, rechecked by N31 and N15): the congruence on $g$ puts the proper deep sum in $\varpi^{-e}R$ on $F\setminus U_{\le T_*}(F)$, and $G_0+g=\mathbf 1_S$ on $F\setminus E$. Since $p=0$ on $E$,
$$1=\sum_{x\in F}p(x)G_0(x)+\sum_{x\in W}p_1(x)g(x).$$
The first sum has valuation $\ge1$, by the computation in the proof of S3783 at $a=a_N$: pieces of $G_0$ have dimension $\ge T_*+1=a_N+\lceil\frac k2(e+5)\rceil$ and depth $\le e+2$.

For the second sum, with $Q_t:=p_1\delta_t$, a $0/1$ polynomial of degree $\le K$ on $W$,
$$\sum_{x\in W}p_1(x)g(x)=\sum_{t=0}^e\varpi^{t-e}\Sigma_t+\varpi\sum_{x\in W}p_1(x)\tau_{l_0}(x)h'(x),\qquad\Sigma_t:=\sum_{x\in W}\tau_{l_0}(x)Q_t(x).$$
The last term has valuation $\ge1$. Write $Q_t=\frac12(1-(-1)^{Q_t})$. By S4170(1) with its parameter equal to $K\ge2$, $v(\sum_W\tau_{l_0})\ge m\ge2m/K$ and $v(\sum_W\tau_{l_0}(-1)^{Q_t})\ge2m/K$. Valuations are integers, so $v(\Sigma_t)\ge\lceil2m/K\rceil-2$. Since $2m/K\ge2(d-a_N)/K>e+2$, the ceiling is $\ge e+3$, so $v(\Sigma_t)\ge e+1$ and $v(\varpi^{t-e}\Sigma_t)\ge t+1\ge1$.

So $1\in\varpi R$, a contradiction. Hence $S\setminus E\subseteq\mathrm{cl}_k(E)$ and $|S|=h_S(k)\le h_E(k)\le|L(F)|D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k)$, by S0047 and subadditivity. $\square$

Remarks. At $e_{\mathrm{sh}}=0$ the condition is $d\ge a_N+k+A+1$, and the argument is parity: $g\bmod\varpi$ is a polynomial of degree $\le A$, so $p_1g$ sums to $0$ over a flat of dimension $>k+A$. There is no bound on $\rho$. X2's Example E is not a counterexample: there $\rho=4096$, $A\ge8190$, $d-a_N=5$.

Comparison with S3023(2b) at $e_{\mathrm{sh}}=0$, $\rho=4$, $k=7$: $A\le9$, so the condition $d\ge a_N+17$ is implied by $d>T_*=a_N+17$. So at $k=7$, $e_{\mathrm{sh}}=0$, rank $4$ slicing holds at every $d>T_*$, whatever $a_{\max}(V)$ is. This is new against S3882, whose threshold there is $r+a_N-1+\lceil\frac72\cdot7\rceil$.

## S4325: ray-codimension form of S3023(2b) {#S4325}

Setting of S4322, with $V$, $a:=a_{\max}(V)$, $\tau_a=a_N+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil$ as in S4041, and suppose $d\ge A+\tau_a$. Take the proof of S4041(1) (W3-B note, section 1). It gives $g=\sum_{i\le\rho}b_is_i$, $s_i=\sigma_i\mathbf 1_{B_i}\in\Sigma(V)$, $v(b_i)\ge-(e_{\mathrm{sh}}+a)$. Each $s_i$ is a non-zero element of $V$, so a combination of the $\tau_j|_F$, $j\in I$. S2620(3) with $\mathcal S=\mathbb C\setminus\{0\}$ gives $|B_i|\ge2^{d-A}$. So $\dim B_i\ge d-A\ge\tau_a$ for every $i$: $I_{\mathrm{lo}}=\emptyset$, $E'=E$, and the cost term of S4041(1) vanishes. $\square$

This is R12's suggested repair of S3023(2b), "add the ray codimension to the threshold", with the bound $A$ on that codimension, for every $\rho$ and every $k\ge2$.

## Setting for S3267, S3269, S4323, S4324 {#sec-web}

Setting of S3624 with $\mu_0=4$, as in S3625, S3626: $T_*(e)=a_\#-1+\lceil\frac k2(e+3)\rceil$, low cutoff $T=T_*(e_{\mathrm{sh}}+2)$, $U=U_{\le T}$, shifts $\Delta_3,\Delta_4\ge0$, $T_3=T_*(e_{\mathrm{sh}}+2)+\Delta_3$, $T_4=T_*(e_{\mathrm{sh}}+4)+\Delta_4$. Atoms $A_{Q,a}$, $\Omega_{Q,a}^\circ=\{x\in A_{Q,a}\setminus U:T_{\mathrm{deep}}(x)=Q\}$; active means non-empty; $\mathcal H_m$ is the selected set; $\mathrm{Res}_m$ the union of the unselected active atoms; $E_{\mathrm{web}}=U\cup\mathrm{Res}_3\cup\mathrm{Res}_4\cup\mathrm{Ov}_5(H_{\mathrm{deep}})$.

**Fact W.** An active atom outside $\mathcal H_3$ has $\dim A_{S,b}\le T_3$; an active atom outside $\mathcal H_4$ has $\dim A_{Q,a}\le T_4$. By the selection rule of S3624, $\dim A_{Q,a}\le T_*(e(Q,a))+\Delta_m$. By the depth clause of S3623 with S3622, $e(S,b)\le e_{\mathrm{sh}}+2$ at $m=3$ and $e(Q,a)\le e_{\mathrm{sh}}+4$ at $m=4$. $T_*$ is non-decreasing.

## S3267 (outcome B) {#S3267}

**The sealed text is false as written.** Clause (1) ends with $\binom M3D_k(d_3^*)\le\binom M3\binom{d_3^*}k$, and the summary cites S0620 for $D_k(d_3^*)\le\binom{d_3^*}k$. With $D_k$ of S0041, which is the $D_k$ of S0620, $D_k(d)=\binom dk+\sum_{j<k}\binom dj>\binom dk$. So the inequality fails for every $M\ge3$. No repair by reading $D_k$ as the in-layer maximum works: the flat $\{y\in\mathbb F_2^{d+1}:|y|\equiv k\pmod2\}\times\{0\}$ has dimension $d$ and $\binom{d+1}k>\binom dk$ layer points when $d\ge k$.

**The setting is undefined.** "Surviving", $T_*^{(3)}$, $T_*^{(4)}$ come from the webs of route 01, which are withdrawn (S3261 refuted; S3262, S3263, S3264, S3266 deprecated). In the sound web the caps are $T_3+2$, $T_4+3$ (S3626), so the sealed partition is not shown to be exhaustive: the cap allows a 4-cell with all triples above $d_3^*$ and $\dim A_Q=T_4+3$, which is in neither class, and no card excludes it.

**Clause (1), true core.** S3625, whose proof is the covering: a residual point of a 3-atom lies in $A_S$ with $\dim A_S\le T_3+2\le d$; a residual point of a 4-atom lies in every $A_S$, $S\subset Q$ (S3844). The capacity is $\binom{M_{\mathrm{deep}}}3D_k(d)$.

**Clause (2), true core.** S4323 below. The sealed last sentence asks for one sector of dimension $>T_*^{(4)}$ and the other of dimension $\le T_*^{(4)}$. By S4323(1) two non-empty sectors have equal dimension, so the second sector is empty and $F_0\cap A_{l_4}$ is the first sector. Then "promoting from $A_{T,(b,a_4)}$ to $F_0\cap A_{l_4}$" moves a flat to itself, and there is nothing to disengage. The variant "(or to $F_0=A_{S,b}$)" has no meaning without a definition: $\tau_{l_4}$ is not defined off $A_{l_4}$, and a correction extended to $F_0$ changes the web at points of $F_0\setminus A_{l_4}$, where the identity of S3623 must hold. The route's analogy with S3002, S3025 is a remark, not a proof: S3002 moves no correction between flats; its clauses are dimension counts on top of S3000.

## S4323: extensions of a triple subflat {#S4323}

Let $S\in\binom{H_{\mathrm{deep}}}3$, $b\in W_S$, $F_0=A_{S,b}\ne\emptyset$, $l\in H_{\mathrm{deep}}\setminus S$, $Q=S\cup\{l\}$, $E=F_0\cap A_l$. Fix $l_1\in S$.

(1) *Sectors.* The restriction $W_Q\to W_S$ has two-element fibres; let $a^0,a^1$ be the extensions of $b$, labelled by $a(l)-a(l_1)$. By the definition in S2940, $A_{Q,a^i}=\{x\in E:\lambda_l(x)-\lambda_{l_1}(x)\equiv i\pmod2\}$: the conditions on pairs in $S$ say $x\in F_0$, and those on pairs $(l,l')$ follow from $(l,l_1)$ and $(l_1,l')$. The $\lambda$'s are affine (S2260). So $\pi=\lambda_l+\lambda_{l_1}$ is an affine form on $E$. If $E\ne\emptyset$: either $\pi$ is constant, and one sector is $E$ and the other empty, or both sectors are hyperplanes of $E$. In particular two non-empty sectors have equal dimension.

(2) *Jump.* Suppose $(Q,a)$ is active and outside $\mathcal H_4$, and $b=a|_S$. Fact W gives $\dim A_{Q,a}\le T_4$. By (1), $\dim E\le\dim A_{Q,a}+1\le T_4+1$. $F_0$ is a fibre of an affine map $A_S\to\mathbb F_2^2$, so $\dim F_0\ge\dim A_S-2$. Hence
$$c(l\mid F_0):=\dim F_0-\dim E\ge\dim A_S-T_4-3.$$

(3) *The hub is selected.* If $(S,b)$ is active and $\dim A_S\ge T_3+3$, then $\dim A_{S,b}\ge T_3+1$, so $(S,b)\in\mathcal H_3$ by Fact W. $\square$

With $\dim A_S>d_3^*$, (2) gives $c\ge d_3^*-T_4-2$, one better than the sealed $d_3^*-T_4-3$. So the bound $c_j\ge c_{\min}$ of S3268, whose source its History flags, holds in the sound web.

Test: $S$ with $\dim F_0=9$, $T_4=5$. If $\pi$ is non-constant on a 6-dimensional $E$, both sectors have dimension 5 and may be unselected; $c=3$. If $\dim E=7$, sectors have dimension 6, so neither can be unselected.

## S3269 (outcome B) {#S3269}

Clause (1) is a true identity, and is S4324(3) with the discrepancy hypothesis removed: "equal telescoped discrepancy" is undefined, and it plays no role. In the sound web corrections are phase-weighted (S3623), so the identity of indicators does not merge two web pieces with different phases. That is why S4324(3) is stated as an identity only.

Clause (2) has three faults.

- "Zero closure cost" and "avoid low-cell crosstalk" are undefined.
- The complement decomposition exists only in codimension 1. If $\mathbf 1_{E}=\mathbf 1_{F_0}-\sum_\gamma\mathbf 1_{H_\gamma}$ with hyperplanes $H_\gamma$ of $F_0$ and $\emptyset\ne E\ne F_0$, then the $H_\gamma$ partition $F_0\setminus E$. Two disjoint hyperplanes are complementary and fill $F_0$, which would leave $E$ empty. So there is one $H_\gamma$, and $E$ is the other coset. Then $\dim E=\dim F_0-1$, which the clause itself takes $>T_*^{(4)}$. So the decomposition is available only when $E$ is already high, and for $c_j\ge2$ the clause is vacuous. This is what the review calls false for codimension $\ge2$.
- The route's proof stops at "$K$ is a high flat inside $\mathrm{Ov}_5$", which says nothing about the cells $T_j$.

What is true is stronger and needs no decomposition: S4324.

## S4324: a high core excludes residual atoms {#S4324}

Keep the notation of S4323. Let $l'\in H_{\mathrm{deep}}\setminus(S\cup\{l\})$, $E'=F_0\cap A_{l'}$.

(1) *If $\dim(E\cap E')>T_4$, no extension of $b$ to $Q$ is an active atom outside $\mathcal H_4$.* Suppose $(Q,a)$ is one, with $a|_S=b$. By S4323(2), $\dim E\le T_4+1$. Since $E\cap E'\subseteq E$ has dimension $\ge T_4+1$, $E=E\cap E'\subseteq A_{l'}$. So every point of $E$ lies in $A_{S\cup\{l,l'\}}$, in five deep pieces. But $\Omega_{Q,a}^\circ\subseteq E$ consists of points with $|T_{\mathrm{deep}}|=4$. So the atom is empty, a contradiction.

(2) *Then $E\cap E_{\mathrm{web}}\subseteq U\cup\mathrm{Ov}_5(H_{\mathrm{deep}})$.* Let $x\in E$, $x\notin U\cup\mathrm{Ov}_5$. Then $T_{\mathrm{deep}}(x)\supseteq Q$ and has at most 4 elements, so it equals $Q$. So $x\notin\mathrm{Res}_3$, and if $x\in\mathrm{Res}_4$ it lies in an unselected active atom $(Q,a)$. As $x\in F_0$, $a|_S=b$ by S2940(3). This contradicts (1).

For a family $l^{(1)},\dots,l^{(r)}$, $r\ge2$, with $K=\bigcap_jE_j$, $\dim K>T_4$: apply (1), (2) to any two indices, since $K\subseteq E_i\cap E_j$.

(3) *Diagonal identity.* Let $F'$ be a flat and $u_1,u_2$ affine forms on it with $1,u_1,u_2$ linearly independent. Put $E_i=\{u_i=0\}$, $F_{\mathrm{diag}}=\{u_1+u_2=1\}$, a hyperplane of $F'$. Then $\mathbf 1_{E_1}+\mathbf 1_{E_2}=\mathbf 1_{F_{\mathrm{diag}}}$ on $F'\setminus(E_1\cap E_2)$: at $(u_1,u_2)=(0,1),(1,0)$ both sides are $1$, at $(1,1)$ both are $0$. If $E_1\subseteq A_{S\cup\{l\}}$ and $E_2\subseteq A_{S\cup\{l'\}}$ with $l\ne l'$ outside $S$, then $E_1\cap E_2\subseteq\mathrm{Ov}_5(H_{\mathrm{deep}})$, so the identity holds on $F'\setminus\mathrm{Ov}_5(H_{\mathrm{deep}})$. $\square$

Test of (1): $T_4=5$, $\dim E=6$, $\dim(E\cap E')=6$: $E\subseteq E'$, the two sectors of $E$ have dimension 5, small enough to be unselected, but they lie in $\mathrm{Ov}_5$, so they are inactive. With $\dim(E\cap E')=T_4$ the argument stops: a sector of $E$ may avoid $E'$.

## S3275 (outcome B) {#S3275}

**Fault 1: two readings of "$e_{\mathrm{sh}}=0$ ($H_{\mathrm{deep}}=H_{\ge3}$)".** In S2240, $e_{\mathrm{sh}}=0$ means $H_{\mathrm{deep}}=\{l\in H:e_l\ge1\}$ with $e_l=-v(c_l)$. Route 01 section 7 has $H_{\ge3}=\{d_l\ge3\}$, $d_l=-v(c_l)$, and $e_l=\max(0,d_l-2)$. So the sealed sentence equates two different sets.

- R1: S2240's $H_{\mathrm{deep}}$ at $e_{\mathrm{sh}}=0$. Then the bracket is false. $T_*(2)=a_N+22$ is the right threshold for pair-web pieces and non-Hadamard atoms. Hadamard atoms carry depth $4$ (S3622), so their threshold is $T_*(4)=a_N+31$; the sealed main value $T_*(3)=a_N+26$ has no proof, and S3622 records that linear algebra on the atom cannot give it.
- R2: $H_{\mathrm{deep}}=\{-v(c_l)\ge3\}$, which is $e_{\mathrm{sh}}=2$ in S2240. Then pair-web depth is $4$ and Hadamard depth $6$, so the thresholds are $T_*(4)=a_N+31$, $T_*(6)=a_N+40$, not $a_N+22$, $a_N+26$. The claimed gain of 9 to 18 dimensions on $a_N+40$ disappears.

Arithmetic: $a_N-1+\lceil\frac92(e+3)\rceil=a_N+22,26,31,40$ at $e=2,3,4,6$.

**Fault 2.** (1), (2) rest on S3261 (refuted), S3263, S3264, S3266 (deprecated). The 3-cell locks in (2) survive (S4080(5)), but the 4-cell cap $T_*^{(4)}+2$ needs a lock on all of $\Omega_T^\circ$ that no card gives (S3626).

**Fault 3.** $\chi_{\mathrm{odd}}$ is defined on no card, and "subcomplete" is undefined. Read as an in-layer count, the last step of (2), (3) has no proof: closure is not containment (S3621, Description; S3624, Description; S3627). The pairing gives only Hilbert functions. Also (3) charges $\binom{d_3^*}9$ per flat, the capacity shown too small under S3267.

**True core: S3625 at $k=9$.** For $n$ large, $a_\#=9$. Fix $e_{\mathrm{sh}}$, take $\Delta_3=\Delta_4=0$, $d=\max(T_3+2,T_4+3)$. Then $T,T_3,T_4,d$ are constants, and S3625 reads
$$\binom n9\le|L|\,D_9(T)+\binom{M_{\mathrm{deep}}}3D_9(d)+h_{\mathcal J}(9)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(9),\qquad h_{\mathcal J}(9)\le\binom{M_{\mathrm{deep}}}4D_9(T_4+3).$$
Sound forms of the sealed rates, with $c=c(\delta,e_{\mathrm{sh}})>0$ and $M$ the number of pieces:

- (2'): if $h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(9)\le(1-\delta)\binom n9$, then $\delta\binom n9\le C(M+M^3+M^4)$, so $M\ge cn^{9/4}$.
- (3'): if $h_{\mathcal J}(9)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(9)\le(1-\delta)\binom n9$, then $\delta\binom n9\le C(M+M^3)$, so $M\ge cn^3$.

There is no logarithm: the sealed $\log$ comes from $a_N$, and S3624 has $a_\#=k$. Both are two-line consequences of S3625, so no new card is written. Neither hypothesis is known for any decomposition.

## S3278 (outcome B) {#S3278}

Faults. (a) The hypotheses cite the webs of S3271 (deprecated) and S3269 (outcome B here). (b) $\chi_{\mathrm{odd}}$ and "subcomplete" are undefined, and an in-layer reading has no proof, as for S3275. (c) "$e_{\mathrm{sh}}=0$ ($H_{\mathrm{deep}}=H_{\ge3}$)" and $U_{\le a_N+17}$ mix conventions, as for S3275 (succ-01 note, section 5). (d) The capacity $\binom M2\binom{d_2^*}7$ is not an upper bound: a flat of dimension $d$ can hold $\binom{d+1}7$ points of $\Lambda_7$ (the odd-weight part of a $(d+1)$-subcube). The right charge is $D_7(d_2^*)$.

**True core: S3644 at $k=7$.** Setting of S3640, with $T=a_N-1+\lceil\frac72(e_{\mathrm{sh}}+7)\rceil$, $d_2\ge T$. The pair-bounded hypothesis is exactly $\mathcal R_3^{\mathrm{hi}}(d_2)=\mathcal R_4^{\mathrm{hi}}(d_2)=\emptyset$, and then $\mathcal E^{(2)}(d_2)=\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T}$. The covering of clause 1 is S3844 at $|S|=2$. S3644 gives
$$\binom n7\le|L|\,D_7(T)+\binom{M_d}2D_7(d_2)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T}}(7).$$
If the last term is $\le(1-\delta)\binom n7$ and $T,d_2=O(\log n)$, then $\delta\binom n7\le2M^2D_7(O(\log n))$, so $M=\Omega_\delta((n/\log n)^{7/2})$. That is the sound clause 2. S3644's Description records this rate.

## S3303 (outcome B) {#S3303}

**Clause 1 is meaningless as sealed.** "Incident relative hyperplanes" and $\Delta_{\mathrm{hub}}$ are undefined, and S3025 has no elementary-symmetric step. A sound statement of the same shape needs no such step. In the setting of S3626: if $F=A_{12}$, $\dim F\ge T_3+4$, $A_l\cap F$ a hyperplane of $F$, then $\dim A_{\{l_1,l_2,l\}}\ge T_3+3$, so that 3-cell has no atom outside $\mathcal H_3$. If $\dim A_S\ge T_4+5$ and $A_l\cap A_S$ is a hyperplane of $A_S$, then $\dim A_{S\cup\{l\}}\ge T_4+4$, so that 4-cell has no atom outside $\mathcal H_4$. Both are S3626 read backwards. No cost $MD_7(T_*)$ arises.

**Clause 2.** $m_2$ is defined on no card it cites (S3142, S3650 Description), and no cap on $r_1+3m_2$ exists. Under the route's reading of "remaining" ($\dim A_{T_4}>d_{\mathrm{cut}}(4)$, prefix triple above $d_3^*$) the chain is false, whatever $m_2$ means.

*Example.* $k=7$, $n$ large, $s=\lceil n/2\rceil$, $Q=\mathbb F_2^{[s]}\times\{0\}$. Fix $x_0\in Q\cap\Lambda_7$ with $x_{0,1}=x_{0,2}=1$ and put $Q'=Q\cap\{x_1=x_2=1\}$. Write $Q'\setminus\{x_0\}=\bigsqcup_{i\le s-2}B_i$ with flats $B_i$ of dimensions $s-3,\dots,0$. For $u\in\mathbb F_2^2$ let $\chi_u(x)=(-1)^{u_1(x_1+1)+u_2(x_2+1)}$, so $\frac14\sum_u\chi_u=\mathbf 1_{x_1=x_2=1}$ on $Q$. Then
$$\mathbf 1_{\Lambda_7}=\sum_{x\in\Lambda_7\setminus\{x_0\}}\mathbf 1_{\{x\}}+\tfrac14\sum_u\chi_u\mathbf 1_Q-\sum_i\mathbf 1_{B_i}$$
is exact, with $M=\binom n7+s+1$. Take $T_*=O(\log n)$, $T_4$ the four pieces on $Q$, of depth $4$. No point piece and no $B_i$ contains $x_0$, so $x_0$ is an active in-layer point of the cell, and off $U_{\le T_*}$ it lies in exactly these deep pieces. Every triple has $A_S=Q$. Since $\log_2M=O(\log n)$, $\dim Q=s$ exceeds $d_{\mathrm{cut}}(4)$ and $d_3^*$.

As $0\in Q$, S3898 gives $\mathrm{aff}(Q\cap\Lambda_7)=$ the odd-weight part of $Q$, so $d=s-1$, and $|A_{T_4}\cap\Lambda_7|=\binom s7=\binom{d+1}7\ge\binom d7$. The sealed chain ends in $O(\frac{\log n}d)\binom d7=o(\binom d7)$. Contradiction. The first inequality fails too if $m_2$ counts swap classes: $r_1=0$, $m_2=1$ give $\binom{d+1}7\le3\binom d6$, false at $d\ge21$. If "remaining" also excludes cells with a high parity hull, as S3302(2) would, then this $T_4$ is out, but no proof of the chain exists on that reading: it needs a cap, and S3966's hypothesis is exactly that cap.

**True core: S3967**, with the hypothesis of S3966 stated: at $k=7$, $|T|=4$, $r_1<7$,
$$|A_T\cap\Lambda_7|\le D_{6-r_1}(d)+\frac{\bar d(4)+6-r_1}{7-r_1}\binom d{6-r_1}.$$
In the example the conclusion fails for large $n$, so the hypothesis of S3966 must fail there. S3650 is the shifted-cone hull fact. The degree drop of the sealed clause holds only under that hypothesis, with a coefficient of order $\bar d(4)=O(\log(nM))$ when $T_*=O(\log(nM))$.
