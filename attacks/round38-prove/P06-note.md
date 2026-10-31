# Round 38, P06 note: single-flat log law

Conventions of S0100, S2462: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$, $v(2)=2$. Skeleton; sections are appended in small pieces.

## S3406 {#s3406}

Outcome B. The sealed clause 2 is false as written. Clauses 1 and 3 are true and are the successor S4370.

**Clause 2 is false.** Clause 2 says $\varpi^4\mathbf 1_Kt'\in L_S(V)$. Since $L_S(V)\subseteq V$, this needs $\mathbf 1_Kt'\in V$. Take $A=\mathbb F_2^3\times\mathbb F_2\ni(y,s)$, let $\tau_1=1,\tau_2,\dots,\tau_7$ be seven distinct characters of $\mathbb F_2^3$, viewed on $A$ independently of $s$, and $\tau_8=i^s\tau_7$. All $\tau_l(0)=1$, $\ell_l=0$ for $l\le7$, $\ell_8=s$, so $K=\{s=0\}$ and the fibres are $K$ and $\{s=1\}$. Columns 7, 8 are equal on $K$, and $\tau_8=i\tau_7$ on the other fibre, while the seven characters are independent on either fibre. So $\rho_0=\rho_1=7=\rho_{\max}$ and $w_0=e_7-e_8$ is primitive with zero sum. The $\tau_l$ are independent: a relation gives $c_l=0$ for $l\le6$ and $c_7+c_8=0=c_7+ic_8$. Since $\tau_8=\tau_7+(i-1)\tau_7\mathbf 1_{s=1}$,
$$V=\{f(y)+g\,\tau_7(y)\mathbf 1_{s=1}:f\in\mathrm{span}(\tau_1,\dots,\tau_7),\ g\in\mathbb Q(i)\}.$$
Take $t=\tau_1\in L_V$ and $l_*=7$. Then $c=e_1$, $c_{l_*}=0$, $c'=c$, $t'=\tau_1$, $\mathbf 1_Kt'=\mathbf 1_{s=0}$. If $\mathbf 1_{s=0}\in V$ then $f=\tau_1$ on $s=0$, and on $s=1$, $\tau_1+g\tau_7=0$, which is impossible for distinct characters. So $\varpi^4\mathbf 1_Kt'\notin V\supseteq L_S(V)$.

The only other reading is $\varpi^4t|_K\in L_S(V|_K)$. On real rank-7 spans the ledger has only $\varpi^6$ (S2162(3)), so that reading has no proof either: it would need $a_{\max}\le4$ on the image of $L_V$, and the referee of route 08 rejected $\varepsilon_{\rm char}(A_7)\le4$. The two readings differ, which is a fault of the card.

**Clause 1.** Let $z=(z_2,\dots,z_7)$ be integers, some $z_l$ odd, $P_z=\{p\in\{0,1\}^6:\sum p_lz_l\equiv0\pmod8\}$, $N=N_{P_z}$ with rows $(1,(-1)^{p_2},\dots,(-1)^{p_7})$, and suppose $\mathrm{rank}\,N=7$. Then the $2$-adic Smith exponents of $N$ are $(0,1,1,1,1,1,4)$.

*Proof.* Let $a_1\le\dots\le a_7$ be the exponents of $N$ over $\mathbb Z_{(2)}$. The row $p=0$ is all-ones, so $a_1=0$. All $2\times2$ minors of a $\pm1$ matrix are even, so $a_j\ge1$ for $j\ge2$.

Lower bound at 7. Put $\tilde z=(-\sum_lz_l,z_2,\dots,z_7)$. It is primitive at $2$, and $N(p)\cdot\tilde z=-2\sum_lp_lz_l\equiv0\pmod{16}$ on $P_z$. Writing $N=U\,\mathrm{diag}(2^{a_j})W$ with $U,W$ invertible over $\mathbb Z_{(2)}$, the vector $W\tilde z$ is primitive, so $2^{a_j}$ is divisible by $16$ at a coordinate $j$ where it is odd. Hence $a_7\ge4$.

Upper bounds. Pick a nonsingular $7\times7$ row-submatrix $N'$, with exponents $a'_j$. Its row lattice lies in that of $N$, so $\mathbb Z_{(2)}^7/\mathrm{Row}(N)$ is a quotient of $\mathbb Z_{(2)}^7/\mathrm{Row}(N')$ and $a_j\le a_j'$ for every $j$. Normalising signs of rows and columns and subtracting, $|\det N'|=2^6|D|$ with $D$ a non-zero determinant of a $6\times6$ $0/1$ matrix, and $|D|\le9$ (Williamson 1946, used in S2162(1)), so $\sum_ja'_j=6+v_2(D)\le9$. As $a'_1=0$, $a'_j\ge1$ for $2\le j\le6$ and $a'_7\ge a_7\ge4$, equality holds everywhere: $a_j'=1$ for $2\le j\le6$, $a_7'=4$. So $a_j=1$ for $2\le j\le6$ and $a_7=4$. $\square$

No enumeration is used, so this covers each of the 37 sets of S2162 and S2901(1), and the route's script is not needed.

**Clause 3.** On $K$, $t=\sum_{l\ne l_*}c_l'\tau_l$ and the columns $l\ne l_*$ of $N^{\mathbb R}_{F_0}$ are independent, since $(w_0)_{l_*}\ne0$ spans the kernel. They form $A_7$. So $2^{\epsilon_0}c'\in R^8$ when the top Smith exponent of $A_7$ is $\epsilon_0$. S3403(1), (2) give the two displayed congruences. If $v(S(x_*))=m\le7-2\epsilon_0$ with $S(x_*)\ne0$, then $\varpi^{2\epsilon_0-1+m}\alpha\in R$, and $2\epsilon_0-1+m\le6$. If a fibre difference is non-zero of valuation $m'\le8-2\epsilon_0$, then $\varpi^{2\epsilon_0-2+m'}\alpha\in R$, and $2\epsilon_0-2+m'\le6$. Either way $\varpi^6\alpha\in R$, and with $\varpi^4c'\in R^8$ this gives $\varpi^6c=\varpi^6c'+(\varpi^6\alpha)w_0\in R^8$, so $a_{\max}(V)\le e_B(V)\le6$. $\square$

## S2904 {#s2904}

Outcome B. Clause 3 contains a false sub-claim, clause 2 rests on an undefined lattice and a false lift. The true core is S2902 (clause 1), S3794 and S3795 (clause 2, with their hypotheses), packaged for the fibre setting in S4372.

**Clause 3.** It says that for $\rho_{\max}\le5$, $2\overline\Lambda_a\subseteq\Lambda_a$ on every non-$H_4$ fibre. An $H_4$-fibre has rank 4 (S3790(2), S2465 Subcase 3a), so a rank-5 fibre is non-$H_4$. Counterexample at $M=7$. Let $A=\mathbb F_2^3\times\mathbb F_2\ni(y,s)$ and
$$\tau_1=1,\ \tau_2=(-1)^{y_1+y_1y_2},\ \tau_3=(-1)^{y_1y_2},\ \tau_4=(-1)^{y_1(1+s)},\ \tau_5=(-1)^{y_2y_3},\ \tau_6=(-1)^{y_2y_3+y_1y_2},\ \tau_7=i^s.$$
Only $\ell_7=s$ is non-zero, so $K=\{s=0\}$, and $F_0=K$, $F_1=\{s=1\}$ are the fibres. The eight values of $y$ give on columns $1,\dots,6$ of $K$ the five rows
$$r_1=(+,+,+,+,+,+),\ r_2=(+,+,+,+,-,-),\ r_3=(+,-,+,-,+,+),\ r_4=(+,+,-,-,+,-),\ r_5=(+,+,-,-,-,+),$$
and column 7 equals column 1 on $K$. This is R02's matrix. The nullvector of the $5\times6$ matrix is $w_0=(1,-1,-1,1,0,0)$, and deleting column 4 gives a minor of absolute value $32$: subtract $r_1$ from the other rows, factor $(-2)^4$, and the remaining $4\times4$ $0/1$ determinant is $\pm2$. So $k=2$ in S3791(1), all $5\times5$ minors are divisible by $32$, one equals $\pm32$, and the $2$-adic Smith exponents of $N^{\mathbb R}_{F_0}$ are $(0,1,1,1,2)$: their sum is $5$, the first is $0$, the others are at least $1$. So $\overline\Lambda_0/\Lambda_0$ has exponent $4$ and $2\overline\Lambda_0\not\subseteq\Lambda_0$, with $\rho_0=5$.

On $F_1$ columns 1, 4, 7 coincide up to the constant $i$ on column 7, and columns $1,2,3,5,6$ are the $5\times5$ matrix above, of rank 5. So $\rho_1=5$ and $\rho_{\max}=5$. Independence: a relation gives on $F_1$ $c_2=c_3=c_5=c_6=0$ and $c_1+c_4+ic_7=0$; on $F_0$, $(c_1+c_7,c_2,\dots,c_6)$ is a multiple of $w_0$, which is then $0$, so $c_4=0$, $c_1+c_7=0$, hence $c_7(i-1)=0$. All $\tau_l$ are Clifford phases. So the family is a legal $M=7$ family with $\rho_{\max}\le5$ and the sub-claim fails on $F_0$. The last sentence of clause 3 rests on S2460, S2461, S2466, all refuted, and has no proof.

**Clause 2.** $L_{\rm char}$ is defined in S2162 for real patterns only; on a $\mu_4$ family with $\ell\ne0$ it has no meaning. The proof cites S2900(3), which is false: a ray on $K$ need not lift to $A$ (attacks/round35-repair/W3-E-report.md). Without a Smith bound on $A_{M-1}$ there is no $\varpi^4$ on $c'$: the top exponent of $A_{M-1}$ can be 3 (S4163(1) allows it, and route 08 lists it). What survives is the implication with $\epsilon_0\le2$:

**S4372.** Let $\tau_1,\dots,\tau_M$ be independent Clifford phases on $A$, normalised as in S2462, with $\rho_0=M-1$ on $K$, primitive nullvector $w_0$ and $(w_0)_{l_*}=\pm1$. Let $A_{M-1}$ be the columns $l\ne l_*$ of $N^{\mathbb R}_{F_0}$, of top $2$-adic Smith exponent $\epsilon_0$. If $\epsilon_0\le2$ and $w_0$ is $\pm(e_a-e_b)$ or $\pm(e_a+e_b-e_c-e_d)$ with distinct indices, then $a_{\max}(V)\le6$.

*Proof.* Let $t=\sum c_l\tau_l\in L_V$, $\gamma=c_{l_*}/(w_0)_{l_*}$, $c'=c-\gamma w_0$, $S=\sum(w_0)_l\tau_l$, $t'=t-\gamma S$. On $K$, $t'=t$ and $c'_{l_*}=0$. The columns $l\ne l_*$ are independent, as $(w_0)_{l_*}\ne0$. So $A_{M-1}c'_{-l_*}=t|_K\in R^K$ and $2^{\epsilon_0}c'\in R^M$, hence $\varpi^4c'\in R^M$ for every $t\in L_V$. In the first case take $a=l_*$ (swap names if needed): $\varpi^4t'=\sum(\varpi^4c'_l)\tau_l\in L_S(V)$, and S3794 applies. In the second case take $a=l_*$ after relabelling and a sign: S3795 applies with $\gamma$ chosen so that $c'_a=0$. $\square$

## S3463 {#s3463}

Outcome B. The sealed clause 2 is false: the tuple $(0,2,4,4,6,6,8,10)$ has the wrong values at $m=3$ and $m=5$. A $3\times3$ $\pm1$ matrix has $\det\in\{0,\pm4\}$, so a nonsingular one has Smith form $(1,2,2)$ and $v_\varpi(d_3)=2$, and the same holds for a tall rank-3 matrix, whose $d_3$ divides that of a nonsingular row-submatrix. S2100(ii) gives $s_{\mathbb R}(3)=2$, $s_{\mathbb R}(5)=4$. Clause 3 at $M=6,7,8$ is S2107 at those $M$ and has no proof: at $M=6$ see the section on S2465 below.

**S4371.** With $\tau_1=1$, $\tau_l=i^{\ell_l}(-1)^{q_l}$ on $A$:

(1) On $F_a=\Lambda^{-1}(a)$, $\ell_l$ is the constant $a_l$, so $\tau_l(x)=i^{a_l}(-1)^{q_l(x)}$ and $N_{F_a}=N^{\mathbb R}_{F_a}D_a$ with $D_a=\mathrm{diag}(1,i^{a_2},\dots,i^{a_M})\in\mathrm{GL}_M(R)$; compare S2462(1). So the two matrices have the same Smith form. Since $N^{\mathbb R}_{F_a}$ is real and $R=\mathbb Z_{(2)}\oplus i\mathbb Z_{(2)}$, the real and imaginary parts of $N^{\mathbb R}_{F_a}(D_ac)$ decouple, as in S4070.

(2) $s_{\mathbb R}(m)=0,2,2,4,4,6,8,10$ for $m=1,\dots,8$: $s_{\mathbb R}(1)=0$ is clear; $m=2,\dots,6$ is S2100(ii); $m=7$ is S2162(1); $m=8$ is S4243(1).

(3) Real families: $M\le5$ S0425; $M=6,7$ S2162(3); $M=8$ S4243(2). So $a_{\max}\le2\lceil\log_2M\rceil$ for $M\le8$, and $a_{\max}\le4$ at $M=6$.

(4) $\mu_4$ families with $M\le5$: S0425 for $M\le4$, S4241 for $M=5$. Since $a_{\max}(V)\le2\log_2M$ for $M\le4$ and $a_{\max}\le4$ at $M=5$, $\varpi^{2\lceil\log_2M\rceil}L_V\subseteq L_S(V)$. $\square$

The closure depth ceilings of the sealed Consequence are S2260(b) with the true $s_{\mathbb R}$, namely $2,2,4,4,6,8,10$ for $\mu_0=2,\dots,8$; S4104 uses any proved ceiling. They are not restated in S4371.

## S2465 {#s2465}

Outcome D. Case 3 ($\rho_{\max}\le4$) stays open; S3792 and S3793 are unchanged. Four partial results follow. Throughout, $B_l$ is the form of S3785, so $\tau_l(x+y)=\tau_l(x)\tau_l(y)(-1)^{B_l(x,y)}$ when $\tau_l(0)=1$.

**S4373 (joint radical).** Let $\tau_1,\dots,\tau_6$ be independent phases on $A$, $\tau_l(0)=1$, and $0\ne u\in\bigcap_l\mathrm{rad}(B_l-B_1)$. Multiplying by $\bar\tau_1$ preserves $R^A$ and $\Sigma$, so take $\tau_1=1$, $B_1=0$. Then $\tau_l(x+u)=\tau_l(u)\tau_l(x)$ for all $x$, and $\tau_l(u)^2=\tau_l(0)(-1)^{B_l(u,u)}=1$, so $\xi_l:=\tau_l(u)=\pm1$.

If some $\xi_l=-1$, put $U=\langle u\rangle$, $I_\pm=\{l:\xi_l=\pm1\}$. Then $B_l|_{U\times U}=0$, and for every coset $C$, $\chi_{l,C}(u)=(-1)^{B_l(x_C,u)}\tau_l(u)=\xi_l$. So (H) of S3787 holds with $s=2$ classes, each of size at most $5$, $e_U=2$. By S0425 and S4241 each class span has $a_{\max}\le4$, so $a_{\max}(V)\le2+4=6$.

If all $\xi_l=1$, each $\tau_l$ is $u$-invariant. Let $A'$ be a linear complement of $\langle u\rangle$, $\pi:A\to A'$ the projection, $\bar\tau_l=\tau_l|_{A'}$, so $\tau_l=\bar\tau_l\circ\pi$. Then $\pi^*$ maps $\bar V=\mathrm{span}(\bar\tau_l)$ isomorphically to $V$, $L_{\bar V}$ onto $L_V$, and $\Sigma(\bar V)$ into $\Sigma(V)$: a Clifford phase on a flat $F'$ pulls back to a Clifford phase on the flat $\pi^{-1}F'$. So $a_{\max}(V)\le a_{\max}(\bar V)$. Here $\ell_l(u)=0$, so $u\in K$, fibres map onto fibres and all $\rho_a$ are kept. Induction on $d$ reduces S2465 to the case $\bigcap_l\mathrm{rad}(B_l-B_1)=0$. $\square$

**S4374 (symbol of a congruence).** Let $\tau_l=i^{\ell_l}(-1)^{q_l}$, $\tau_l(0)=1$, $\mathcal A_l=B_{q_l}$ the polar form, $l\le M$. For $x_1,\dots,x_k\in A$ put $E_k(l)=\mathrm{Pf}(\mathcal A_l(x_i,x_j))$ if $k$ is even, $E_k(l)=\sum_j\ell_l(x_j)\mathrm{Pf}(\mathcal A_l|_{\hat j})$ if $k$ is odd, both in $\mathbb F_2$, with $\mathrm{Pf}$ the sum over perfect matchings of the products. Let $z\in R^M$, $I=\{l:z_l\in R^\times\}$, and suppose $\sum_lz_l\tau_l\equiv0\pmod{\varpi^e}$ on $A$. Then:

(a) $\sum_{l\in I}E_k(l)=0$ for all $1\le k\le e-1$ and all $x_1,\dots,x_k$, and $|I|$ is even if $e\ge1$.

(b) If $e\ge3$ and $z_l\equiv\mathbf 1_I(l)+\varpi\mathbf 1_{I'}(l)\pmod{\varpi^2}$, then $\bigoplus_{l\in I}\ell_l=0$ and $\bigoplus_{l\in I}q_l=\bigoplus_{l\in I'}\ell_l$. In particular if $I=\{a,b\}$ then $\tau_b=\tau_a(-1)^\mu$ with $\mu$ linear, vanishing on $K$.

*Proof.* (a) Let $\delta\tau=\sum_{T\subseteq[k]}(-1)^{k-|T|}\tau(\sum_{j\in T}x_j)$. By the shift law, $\tau(\sum_Tx_j)=\prod_{j\in T}(1+a_j)\prod_{j<j'\in T}(1+b_{jj'})$ with $a_j=\tau(x_j)-1$, $b_{jj'}=(-1)^{B(x_j,x_{j'})}-1$. Expanding and summing over $T$ keeps exactly the terms $\prod_{j\in S}a_j\prod_{e\in G}b_e$ with $S\cup V(G)=[k]$. As $v(a_j)\ge1$, $v(b_e)\ge2$, such a term has valuation at least $|S|+2|E(G)|\ge k$, with equality only if $G$ is a matching on $[k]\setminus S$. So modulo $\varpi^{k+1}$, $\delta\tau$ is the sum over matchings $m$ of $[k]$ of $\prod_{j\notin m}a_j\prod_{e\in m}b_e$. With $a_j\equiv\varpi\ell(x_j)\pmod{\varpi^2}$, $b_e\equiv\varpi^2B(e)\pmod{\varpi^3}$ and $B=\mathcal A+\ell\otimes\ell$,
$$\varpi^{-k}\delta\tau\equiv\sum_m\prod_{j\notin m}\ell(x_j)\prod_{e\in m}\big(\mathcal A(e)+\ell\ell(e)\big)\pmod\varpi.$$
Expand the second product. For a matching $m'$ of the edges that pick $\mathcal A$, with complement $C$, $|C|=s$, the coefficient of $\prod_{m'}\mathcal A\prod_{C}\ell$ is the number of matchings of a complete graph on $s$ vertices. That number is the involution number, odd for $s\le1$, even for $s\ge2$. So $\varpi^{-k}\delta\tau\equiv E_k\pmod\varpi$. Applying the alternating sum to $f=\sum z_l\tau_l$ gives $\sum_lz_l\delta\tau_l\equiv0\pmod{\varpi^e}$, and dividing by $\varpi^k$, $k<e$, gives (a). At $x=0$, $\sum z_l\equiv0\pmod\varpi$, so $|I|$ is even.

(b) Use $\tau_l=(1+\eta\ell_l)(1-2q_l)$, $\eta=i-1$, with $\ell_l,q_l$ read in $\{0,1\}$, so $\tau_l-1\equiv\eta\ell_l-2q_l\pmod{\varpi^3}$. Subtracting the value at $0$, $\sum_lz_l(\eta\ell_l-2q_l)\equiv0\pmod{\varpi^3}$. Modulo $\varpi^2$ this says $\sum_{l\in I}\ell_l$ is even, which is (a) at $k=1$. So $\eta\sum_{I}\ell_l\equiv0\pmod{\varpi^3}$; with $\eta\varpi=-2$ what remains is $-2(\sum_{I'}\ell_l+\sum_Iq_l)\equiv0\pmod{\varpi^3}$. For $I=\{a,b\}$ this gives $\ell_a=\ell_b$ and $q_a\oplus q_b=\mu:=\bigoplus_{I'}\ell_l$, and $\tau_b=\tau_a(-1)^\mu$. $\square$

Reading: $\Omega_l=(1+\ell_l)\exp\mathcal A_l$ in the divided-power exterior algebra of $A^*$ over $\mathbb F_2$ is multiplicative in $\tau$, $E_k(l)$ is its degree-$k$ part, and (a) says $\sum_{l\in I}\Omega_l$ vanishes below degree $e$. At $e\ge5$, $|I|=4$, real ratios, it gives $\mathcal A_b\wedge\mathcal A_c=0$ with $\tau_a=1$; this fails for $V_4$ of S0940, whose depth is 4.

**S4375 (two differences).** Let $f_1,f_2,g_1,g_2:A\to\mu_4$, $S_1=f_1-f_2$, $S_2=g_1-g_2$, with $S_1,S_2$ linearly independent over $\mathbb Q(i)$. If $\gamma\in\mathbb Q(i)^2$ and $\gamma_1S_1+\gamma_2S_2\in R^A$, then $\varpi^4\gamma\in R^2$.

*Proof.* The difference of two distinct elements of $\mu_4$ lies in $\varpi\mu_4$ or in $\varpi^2\mu_4=2\mu_4$. So every value of $S_j$ is $0$ or $\varpi^vu$ with $v\in\{1,2\}$, $u\in\mu_4$. Suppose $n=\max(-v(\gamma_1),-v(\gamma_2))\ge5$. By symmetry $v(\gamma_2)=-n$ and $\gamma_1=\kappa\gamma_2$, $\kappa\in R$. Then $S_2+\kappa S_1\equiv0\pmod{\varpi^5}$ on $A$. If $\kappa=0$ then $S_2\equiv 0$ mod $\varpi^5$, so $S_2=0$, excluded. Let $j=v(\kappa)$, $\kappa=\varpi^j\kappa_0$. Where $S_2(x)\ne0$ we have $v(S_2(x))\le2$, so $S_1(x)\ne0$ and $j+v(S_1(x))=v(S_2(x))$; as $S_2\ne0$ this gives $j\le1$. Where $S_1(x)\ne0$, $v(\kappa S_1(x))\le3$, so $S_2(x)\ne0$. So the supports are equal, $=Z\ne\emptyset$. For $x\in Z$ write $S_1(x)=\varpi^{v_1}u_1$, $S_2(x)=\varpi^{v_2}u_2$, so $v_2=j+v_1$ and $u_2+\kappa_0u_1\equiv0\pmod{\varpi^{5-v_2}}$, hence modulo $\varpi^3$. Distinct elements of $\mu_4$ are incongruent modulo $\varpi^3$. So $\xi=u_2/u_1\in\mu_4$ does not depend on $x$, and $S_2=\varpi^j\xi S_1$ on $A$, contradicting independence. $\square$

Sharp: for Boolean $g,h$, the functions $f_1=1$, $f_2=(-1)^{h}$, $g_1=(-1)^{g}$, $g_2=(-1)^{g+h}$ give $\frac14(S_1-S_2)=gh\in\{0,1\}$, with $v(\gamma_j)=-4$.

**S4376.** Let $V$ be spanned by $6$ independent phases on $A$, and suppose some fibre $F=F_a$ has rank $4$ and the real matrix $N^{\mathbb R}_F$ has exactly four distinct columns, which do not form a Hadamard matrix on four rows. Then $a_{\max}(V)\le e_B(V)\le6$.

*Proof.* Multiply by $\bar\tau_1$, so $\tau_1=1$, and replace $\tau_l$ by $\bar\tau_l(x_a)\tau_l$; this keeps $V$ and $L_B$, and on $F$ the matrix is now $N=N^{\mathbb R}_F$ (S2462(1)), with an all-ones row and a constant column. In alternative 2 of S3790 the signs are $+$, so the four distinct columns would be Hadamard on exactly four rows up to sign. So alternative 1 holds: a $4\times4$ submatrix $B$ on rows $Z$ and columns $I$, $|\det B|=8$, $2B^{-1}$ integral. Being nonsingular, $B$ has four distinct columns, so $I$ is a set of representatives. For the two other indices $b_1,b_2$ let $p_1,p_2\in I$ have the same column. Put $S_j=\tau_{b_j}-\tau_{p_j}$: these vanish on $F$ and are independent. For $t=\sum c_l\tau_l\in L_V$ put $t'=t-c_{b_1}S_1-c_{b_2}S_2=\sum_{l\in I}c_l'\tau_l$. On $F$, $t'=t$ is integral, so $Bc'_I=t|_Z$ and $2c'\in R^6$. Then $2c_{b_1}S_1+2c_{b_2}S_2=2t-2t'\in R^A$, and S4375 gives $\varpi^6c_{b_j}\in R$. With $\varpi^6c'\in R^6$ this gives $\varpi^6c\in R^6$. $\square$

**S4377 (character pair).** Let $\tau_1,\dots,\tau_M$ be independent phases on $A$, $\tau_b=\zeta(-1)^\mu\tau_a$, $\zeta\in\mu_4$, $\mu$ non-constant affine, and suppose $\varpi^ec_l\in R$ for all $t\in L_V$ and all $l\ne a,b$. Then $a_{\max}(V)\le e$.

*Proof.* Let $H_j=\{\mu=j\}$, $\phi_j=\tau_a\mathbf 1_{H_j}$. Then $\tau_a=\phi_0+\phi_1$, $\tau_b=\zeta(\phi_0-\phi_1)$, so $\phi_0,\phi_1\in V$, and they are stabilizer states. For $t\in L_V$, $h:=\varpi^et-\sum_{l\ne a,b}\varpi^ec_l\tau_l$ is integral and equals $g_0\phi_0+g_1\phi_1$. Reading it on a point of $H_j$ gives $g_j\in R$. So $\varpi^et\in L_S(V)$. $\square$

**What is missing.** After S3792, S3793, S4373, S4376 the open family is: $\rho_{\max}\le4$, trivial joint radical, every ratio a function of the others, and no rank-4 fibre with four distinct non-Hadamard columns. Let $K$ be a fibre of maximal rank, $\Lambda_0=\ker N^{\mathbb R}_K\cap\mathbb Z_{(2)}^6$ and $\Psi=\{g\in V:g|_K=0\}\cap R^A$.

Missing lemma: if $K$ has rank $4$ in alternative 1 of S3790, then $\varpi^4(\Psi\cap(L_B+\varpi^2R^A))\subseteq L_S(V)$; if $K$ is an $H_4$-fibre, the same with $\varpi^2$ and $\varpi^4R^A$; and if $\rho_{\max}\le3$, the same as in alternative 1 for the kernel of rank $\ge3$.

Why this suffices: by S3790, $\varpi^2t\in L_B+\Psi$ for $t\in L_V$ in alternative 1, and the $\Psi$-part lies in $L_B+\varpi^2R^A$.

The expansion of S3792 gives one more digit: if $\psi\in\Psi$, $\varpi^f t=\psi+\sum d_l\tau_l$ with $f\ge2$, then $\psi=\varpi\psi'$, $\psi'\in\Psi$, with $\psi'$ modulo $\varpi$ a linear form vanishing on $K$. So the first branch needs only $\varpi^5$ on such $\psi'$. It would suffice that no primitive $w\in\Lambda_0\otimes R$ has $\sum w_l\tau_l\equiv0\pmod{\varpi^6}$ on $A$, or that where one does, a stabilizer state of $V$ absorbs it.

What was tried. (1) The size argument of S3792, S3795 needs a one-dimensional kernel: with two dimensions the coefficient $\kappa$ in $S_2+\kappa S_1$ is not bounded in size, only in $R$. S4375 replaces size by the rigidity of $\mu_4$ modulo $\varpi^3$, but values of weight-4 relations leave $\mu_4\cup\varpi\mu_4\cup2\mu_4$: for instance $3+i=\varpi(2-i)$. (2) The kernel types at rank 4 in alternative 1 are: the six columns as points of $AG(3,2)$ have 4 distinct points (S4376), 5 distinct points (a pair plus a coplanar quadruple, relation weight 4 or profile $(2,1,1,1,1)$), or 6 distinct points (three parallel pairs). One sub-branch of the second type was worked by the method of S4375; the list was not finished, and nothing here is claimed for those types. (3) At $\rho_{\max}\le3$ the kernel has rank $\ge3$. Whether three independent differences satisfy the bound of S4375 is not known to me. (4) For a primitive $z$ of depth at least 4 with all coordinates units, scaling each $\tau_l$ by $\mu_4$ gives $z\equiv\mathbf 1\pmod{\varpi^3}$, because the units of $R/\varpi^3$ are $\mu_4$. Then either $\sum_l\tau_l(x)\in\{0,\pm4,\pm4i\}$ for all $x$, or $\sum_l\tau_l(x)\in\{\pm2\pm2i\}$ for all $x$. So every row has few patterns. This gave a dependency or $\frac14\sum_l\tau_l\in L_S(V)$ in the one sub-case worked ($\dim W=1$, a real-class fibre and a fibre with two imaginary columns), but the casework over $\dim W\le4$ and over unit supports of size $2,4$ was not completed. (5) Rays of $V|_K$ do not lift to $A$, as for S2900(3), and the row lattice alone cannot suffice: at $M=4$ the exponent 5 of S2100 already exceeds the log law on a family with $a_{\max}=0$.
