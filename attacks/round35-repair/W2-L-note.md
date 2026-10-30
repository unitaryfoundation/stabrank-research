# W2-L note: proofs for S4011-S4029

Round 35, wave 2, agent W2-L. Date 2026-10-30. Setting and notation: card S4010. Route 46 is `attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md`; route 18 is `attacks/round31-argon/18-iterated-component-collapse-3cells.md`.

## 0. Arithmetic used throughout {#sec-0}

In $R=\mathbb Z_{(2)}[i]$ with $\varpi=1+i$: $\varpi^2=2i$, $v_\varpi(2)=2$. Modulo $\varpi^3$: $4\equiv0$, $2\varpi\equiv0$, $2\varpi^2\equiv 0$, and $2=-i\varpi^2\equiv\varpi^2$ (because $-i-1=-\varpi$).

(F1) For bits $a,q$: $i^a(-1)^q\equiv1+a\varpi+(a\oplus q)\varpi^2\pmod{\varpi^3}$ (route 46 Lemma 4.1).

(F2) So for $\rho=i^a(-1)^q$: $1+\rho\equiv a\varpi+(1\oplus a\oplus q)\varpi^2\pmod{\varpi^3}$, and $1+\rho\equiv a\varpi\pmod{\varpi^2}$.

(F3) The elements of $\mu_4$ are all $\equiv1\pmod\varpi$; modulo $\varpi^2$ they fall in two classes, $\{\pm1\}$ and $\{\pm i\}$; $v_\varpi(1\pm i)=1$.

Throughout a deep cell is $\varpi^3$-normalized: $c_{l_j}=\varpi^{-e_j}u_j$ with $u_j=1+\varpi^3r_j$. Put $\rho_j:=\overline{\tau_{l_1}}\tau_{l_j}=i^{a_j}(-1)^{q_j}$, $a_j=\tilde\lambda_{1j}$, $q_j=\tilde q_{1j}$, $\rho_1=1$. On $A_T$:
$$\varpi^{e_1}\,\overline{\tau_{l_1}}\,g_T^H=\sum_j\varpi^{e_1-e_j}u_j\rho_j.\tag{0.1}$$
Modulo $\varpi^3$ every $u_j$ may be replaced by $1$.

Top multiplicity. If $x_0\in\Omega_T^\circ$, $T\subseteq H_{\mathrm{deep}}$, then $g_T^H(x_0)=1$, so the left side of (0.1) has valuation $e_1\ge1$. Modulo $\varpi$ the right side is the number of $j$ with $e_j=e_1$. So that number is even (this is S2400, S2401(1), S2683 in the present setting).

## S4011 {#s4011}

Let $F\subseteq A_T$ with $g:=g_T^H|_F\not\equiv0$, $d=\dim F$. $m=1$: $g=c\tau$ with $c\ne0$ is nowhere zero. $m=2$: nowhere zero, or S2781(3). $m\ge3$: S2781(2) gives $|\mathrm{supp}\,g|\ge2^{d-(2(\rho-1)+\tilde r_\lambda)}$ with $\rho=\rho_T(F)$; on $F\cong\mathbb F_2^d$, $g$ is a combination of $\rho$ full-support stabilizer phases (a basis of the span), so S2303(2) gives $|\mathrm{supp}\,g|\ge2^{d-12\sqrt{\rho\log_2(2\rho)}}$. Take the better bound. On $F\setminus\mathcal P_T\subseteq C_T^H\setminus U_{\le T_*}$ we have $g=\mathbf 1_{\Lambda_k}$, so $\mathrm{supp}\,g\subseteq(F\cap\Lambda_k)\cup(F\cap\mathcal P_T)$. $b^*(T,F)\le b^*(m)$ because $\tilde r_\lambda\le\rho-1$, $\rho\le m$, and $x\mapsto x\log_2(2x)$ increases.

## S4012 {#s4012}

Definition of cell exponent with $|F\cap\Lambda_k|=1$ gives the first bound. Dividing by $|F|$ and the union bound $|F\cap\mathcal P_T|\le\sum|F\cap A_l|$ give the second. If $W\cap\mathcal P_T=\emptyset$ then $0\ge2^{\dim W-b}-1$. (Here $x_0\in F$, $E\cap\Lambda_k=\{x_0\}$ give $F\cap\Lambda_k=\{x_0\}$.)

## S4013 {#s4013}

Suppose $r:=\mathrm{codim}_E(F_E)\le k_0$. Each $\alpha_l$ exists since $x_0\notin A_l$ (S3805); $F_E$ is a flat with $x_0\in F_E$, disjoint from $\bigcup_{S_{\mathrm{low}}}A_l$. Put $d'=\dim F_E$. By hypothesis $|F_E\cap\mathcal P_T|\ge2^{d'-b}-|F_E\cap\Lambda_k|>2^{d'-b-1}$, so
$$\sum_{l\in(\mathcal A\setminus S_{\mathrm{low}})\cup L:\ A_l\cap F_E\ne\emptyset}2^{-\mathrm{codim}_{F_E}(A_l\cap F_E)}>2^{-b-1}.\tag{1}$$
For $l\in\mathcal A\setminus S_{\mathrm{low}}$, S3806 gives $\mathrm{codim}_{F_E}(A_l\cap F_E)\ge c_*+1-r\ge\lceil b\rceil+\lceil\log_2(2|\mathcal A|+1)\rceil+2$, so these terms sum to at most $|\mathcal A|\,2^{-\lceil b\rceil-2}/(2|\mathcal A|+1)\le2^{-\lceil b\rceil-3}$. For $l\in L$, $\dim(A_l\cap F_E)\le T_*$ and $d'\ge\dim E-k_0$, so the codimension is at least $\lceil b\rceil+\lceil\log_2(2|L|+1)\rceil+2$, and these terms sum to at most $2^{-\lceil b\rceil-3}$. The total is at most $2^{-\lceil b\rceil-2}\le2^{-b-2}$, against (1). The two sufficient conditions: pinned, $\dim F\ge\dim E-k_0\ge\lfloor b\rfloor+2>b+1$ gives $1<2^{\dim F-b-1}$; hull, $\dim F\ge d^+(b,k-r_1(T))$ gives $|F\cap\Lambda_k|\le D_{k-r_1(T)}(\dim F)<2^{\dim F-b-1}$ by S4015 and the monotonicity in S4010.

## S4014 {#s4014}

Apply S3800 to $E=\Omega_T^\circ$, $G=A_l$: $c^*_l\ge2$. Take $x_0$ as origin, $B^*_l=v_l+W_l$; $v_l\notin W_l$ since $x_0\notin A_l$. A functional $\alpha\in V_*^*$ is constant $1$ on $v_l+W_l$ iff $\alpha\in W_l^\perp$ and $\alpha(v_l)=1$. $\dim W_l^\perp=c^*_l$, and evaluation at $v_l$ is a non-zero functional on $W_l^\perp$. This is route 46 Theorem 2.1(1).

## S4015 {#s4015}

$F$ has $d'$ pivot coordinates, none of them among the $r_1(T)$ coordinates constant $1$ on $F_*(T)$. For $y\in F\cap\Lambda_k$ the pivot projection has weight at most $k-r_1(T)$, so $|F\cap\Lambda_k|\le D_{k-r_1(T)}(d')$ (S2420(1), S2820(3)). The displayed chain is the union bound and the definition of cell exponent. For $d'\ge d^+$: $D_{k-r_1(T)}(d')<2^{d'-b-1}$ by S4010.

The route's further inequality $\frac1{|F|}\sum_{x\in F\cap\mathrm{Ov}_{|T|+1}(H)}(|T_H(x)|-|T|)+\frac{|F\cap U_{\le T_*}|}{|F|}\ge\sum_{S^*_{\mathrm{high}}\cup L}\dots$ is dropped: the $L$ part runs the wrong way when two low pieces overlap on $F$.

## S4016 {#s4016}

Project $F_*(T)$ onto its variable coordinates; the image $\widetilde F$ is a flat of dimension $d_*$, each point loses weight exactly $r_1(T)$, and $\widetilde F$ is the $(k-r_1(T))$-layer hull of the image of $\Omega_T^\circ$. If $d_*\ge1$ then $k-r_1(T)\ge1$. Apply S2824(2) at layer $k-r_1(T)$ to $Q=P_T^{\ne0}|_{F_*(T)}$, non-zero since $Q(x_0)=1$. Pulling back gives $F_+$ of dimension $d_*-(k-r_1(T)+1)$, inside $\Lambda_{k+2}\cup\Lambda_{k+4}\cup\dots$ (S2824(1) and S2820(2)), with $Q|_{F_+}\not\equiv0$. S4011 gives the support bound; $\mathrm{supp}_{F_+}(g_T^H)\subseteq\mathcal P_T$ because $F_+\cap\Lambda_k=\emptyset$. Finally $|F_+\cap U_{\le T_*}|\le|L|2^{T_*}$ and the union bound over $H\setminus T$ give the Kraft form.

## S4017 {#s4017}

Multiplicity: section 0 with $|T|=3$ gives $e_1=e_2>e_3\ge1$, so $e_1\ge2$.

Parity. At $x\in\Omega_T^\circ$ the left side of (0.1) has valuation $e_1\ge2$. Modulo $\varpi^2$ the right side is $(a_2+1)\varpi$ if $\delta=1$ and $a_2\varpi$ if $\delta\ge2$ by (F2). So $a_2=\mathbf 1_{\delta=1}$ on $\Omega_T^\circ$ (also S2784(2)), and $a_2$ is affine, so this holds on $F_*(T)$.

Vanishing. Let $y\in F_*(T)$ with $g_T^H(y)=0$. Then (0.1) vanishes at $y$. Modulo $\varpi^3$, by (F1), (F2):
- $\delta=1$, $a_2=1$: $(\varpi+q_2\varpi^2)+(\varpi+a_3\varpi^2)\equiv(q_2\oplus a_3)\varpi^2$;
- $\delta=2$, $a_2=0$: $(1\oplus q_2)\varpi^2+\varpi^2\equiv q_2\varpi^2$;
- $\delta\ge3$, $a_2=0$: $(1\oplus q_2)\varpi^2$.
In each case $\Phi_{123}(y)=0$.

Case A. $\Phi_{123}|_F$ is non-zero of degree at most $2$, so its support has at least $2^{\dim F-2}$ points, and it lies in $\mathrm{supp}_F(g_T^H)$ by the vanishing statement.

Case B, $\delta=1$. On $F$: $a_2=1$, $q_2=a_3$, so $\rho_2=i(-1)^{a_3}$, and $\overline{\tau_{l_1}}g_T^H=c_{l_1}+c_{l_2}\rho_2+c_{l_3}\rho_3$ is a function of $(a_3,q_3)$. Each atom $\{(a_3,q_3)=(\alpha,\beta)\}$ has indicator $(1\oplus a_3\oplus\alpha)(1\oplus q_3\oplus\beta)$ of degree at most $3$ on $F$, and a function of the two bits is a sum of atom indicators. Case B, $\delta\ge2$: $a_2=0$ and $q_2=\mathbf 1_{\delta\ge3}$ on $F$, so $\rho_2$ is constant.

Route 46 Theorem 3.1(1) is this statement. What the sealed S3202 adds (the exact formula at $\delta=1$, $P\equiv1$ at $\delta\ge2$) is not in the route and fails (R19).

## S4018 {#s4018}

Case A of S4017: $|\mathrm{supp}_F(g_T^H)|\ge2^{\dim F-2}$. Case B, $\delta=1$: $P_T^{\ne0}|_F$ has degree at most $3$ and $P_T^{\ne0}(x_0)=1$, so its support has at least $2^{\dim F-3}$ points. Case B, $\delta\ge2$: $g_T^H|_F=c\,\tau_{l_1}+c_{l_3}\tau_{l_3}$ with $c=c_{l_1}+(-1)^{\mathbf 1_{\delta\ge3}}c_{l_2}$, and $g_T^H(x_0)=1$. If $c=0$ it is nowhere zero; otherwise it is nowhere zero or S2781(3) applies to the two-term sum. Then $\mathrm{supp}_F(g_T^H)\subseteq(F\cap\Lambda_k)\cup(F\cap\mathcal P_T)$ as in S4011.

## S4019 {#s4019}

Hierarchies: section 0 gives multiplicity $2$ or $4$ at the top. At $x\in\Omega_T^\circ$ use (0.1) modulo $\varpi^2$.
- I: $e_1\ge3$ and $e_1-e_4\ge2$, so $0\equiv(1+\rho_2)+\varpi^{\delta}\rho_3\equiv(a_2+\mathbf 1_{\delta=1})\varpi$.
- II: $e_1\ge2$, and $\rho_3+\rho_4\equiv0\pmod\varpi$, so $0\equiv a_2\varpi$.
- III: the right side is $\sum_j\rho_j\equiv(a_2+a_3+a_4)\varpi$; the left side is $\varpi^e\overline{\tau_{l_1}}\equiv\mathbf 1_{e=1}\varpi$.
These affine relations hold on $\Omega_T^\circ$, hence on $F_*(T)$. In III with $e=1$: at any $y\in F_*(T)$, (0.1) reads $\varpi\overline{\tau_{l_1}}g_T^H(y)\equiv\varpi\pmod{\varpi^2}$, so $g_T^H(y)\ne0$.

## S4020 {#s4020}

Vanishing. Let $y\in F_*(T)$, $g_T^H(y)=0$; reduce (0.1) modulo $\varpi^3$ using S4019 for the linear bits.
- I, $\delta=1$: $(\varpi+q_2\varpi^2)+(\varpi+a_3\varpi^2)+\mathbf 1_{\delta_4=2}\varpi^2\equiv(q_2\oplus a_3\oplus\mathbf 1_{\delta_4=2})\varpi^2$.
- I, $\delta=2$ ($\delta_4\ge3$): $(1\oplus q_2)\varpi^2+\varpi^2\equiv q_2\varpi^2$.
- I, $\delta\ge3$: $(1\oplus q_2)\varpi^2$.
- II: $(1\oplus q_2)\varpi^2+\varpi^\delta(\rho_3+\rho_4)$; here $\varpi(\rho_3+\rho_4)\equiv(a_3\oplus a_4)\varpi^2$, and $\varpi^\delta(\rho_3+\rho_4)\equiv0$ for $\delta\ge2$.
- III, $e\ge2$: $a_2\oplus a_3\oplus a_4=0$, so $\sum_j\rho_j\equiv(q_2\oplus q_3\oplus q_4)\varpi^2$. III, $e=1$: vacuous by S4019.
In each case $\Phi_T(y)=0$. These are the route's computations (route 46, proof of Theorem 4.2(2)). The route's displayed $\Phi_T$ omits the term $\mathbf 1_{\delta_4=2}$ in I, which its proof adds, and the constant $1$ in II at $\delta\le2$, which its proof line shows.

Case A: as in S4017.

Case B. In I, II on $F$: $a_2$ is constant and $\Phi_T\equiv0$ makes $q_2$ an affine function of $(a_3,a_4)$. So all $\rho_j$ are functions of the four bits. In III: $a_4=a_2\oplus a_3\oplus\mathbf 1_{e=1}$, $q_4=q_2\oplus q_3$ on $F$, same conclusion with $(a_2,a_3,q_2,q_3)$. Atom indicators have degree at most $1+1+2+2=6$.

Second linear lock, $\delta\ge2$ (I, II). Here $e_1\ge3$, so at $x\in\Omega_T^\circ$ the left side of (0.1) is $\equiv0\pmod{\varpi^3}$, and the vanishing computation applies at $x$: $\rho_2(x)=\epsilon$ for a fixed sign $\epsilon$ ($\epsilon=1$ in I at $\delta=2$, $\epsilon=-1$ otherwise). Put $w:=\varpi^{e_3}(c_{l_1}+\epsilon c_{l_2})$. Then at $x$:
$$\varpi^{e_3}\overline{\tau_{l_1}(x)}=w+u_3\rho_3+\varpi^{e_3-e_4}u_4\rho_4.$$
I: $e_3\ge2$, $e_3>e_4$; so $w\in R^\times$ by valuations, and modulo $\varpi^2$: $w+1+(a_3+\mathbf 1_{e_3-e_4=1})\varpi\equiv0$. Hence $a_3$ is constant on $\Omega_T^\circ$, so on $F_*(T)$.
II: $e_3=e_4\ge1$; $w\in\varpi R$, and modulo $\varpi^2$: $w+(a_3+a_4)\varpi\equiv\mathbf 1_{e_3=1}\varpi$. Hence $a_3\oplus a_4$ is constant on $F_*(T)$.
So in Case B at $\delta\ge2$ the $\rho_j$ are functions of one affine bit and $(q_3,q_4)$, of degree at most $1+2+2=5$.

## S4021 {#s4021}

III with $e=1$: S4019, so $b=0$. Otherwise S4020: Case A gives $2^{\dim F-2}$, and Case B gives a polynomial $P_T^{\ne0}|_F$ of degree at most $6$ (at most $5$ when $\delta\ge2$), non-zero at $x_0$. Then $\mathrm{supp}_F(g_T^H)\subseteq(F\cap\Lambda_k)\cup(F\cap\mathcal P_T)$.

## S4022 {#s4022}

Let $m=|T|$, $b=b_{\mathrm{deep}}(m)$, $r_1=r_1(T)$. By S4011 ($m\le2$, $m\ge5$), S4018 ($m=3$), S4021 ($m=4$), $b$ is a cell exponent of $T$ on $F_*(T)$. Suppose $d_*\ge d_{\mathrm{cut}}(m)+1$ and $d_*\ge d^+(b,k-r_1)$. S4015 gives $|F_*(T)\cap\mathcal P_T|>2^{d_*-b-1}\ge2^{d_{\mathrm{cut}}(m+1)+\lceil\log_2M\rceil+1}$. On the other side, a point of $F_*(T)\cap\mathcal P_T$ lies in $U_{\le T_*}$ or in some $A_l\setminus U_{\le T_*}$, $l\in H\setminus T$, and such $l$ has $\dim(F_*(T)\cap A_l)\le d_{\mathrm{cut}}(m+1)$. So $|F_*(T)\cap\mathcal P_T|\le|L|2^{T_*}+|H\setminus T|2^{d_{\mathrm{cut}}(m+1)}<M2^{d_{\mathrm{cut}}(m+1)}$, a contradiction.

Route 46 Theorem 5.1(2)(a), with two changes: the punctures are all of $H\setminus T$ and not only $H_{\mathrm{deep}}\setminus T$ (a shallow high piece can puncture the hull, and $g_T^H\ne\mathbf 1_{\Lambda_k}$ on it), and the parenthetical bound "via S2824" is replaced by S4023.

## S4023 {#s4023}

Let $D=\dim E$, $b=b_{\mathrm{deep}}(m)$. $b$ is a cell exponent on every flat through $x_0$ in $E\subseteq F_*(T)$, as in S4022. Suppose $D\ge d_{\mathrm{cut}}(m)+1$. Then $D-b-1\ge d_{\mathrm{cut}}(m+1)+\lceil\log_2M\rceil+1\ge1$, and S4012 gives $|E\cap\mathcal P_T|\ge2^{D-b}-1>2^{D-b-1}$. As in S4022, $|E\cap\mathcal P_T|<M2^{d_{\mathrm{cut}}(m+1)}\le2^{D-b-1}$, a contradiction. For the last clause, $F_*(T)^\uparrow(x_0)$ is cut out of $F_*(T)$ by $k-r_1(T)$ coordinate equations (the other $r_1(T)$ coordinates of $\mathrm{supp}(x_0)$ are constant $1$ on $F_*(T)$), so its codimension is at most $k-r_1(T)$. It is singleton-pinned: $y$ in it has $|y|\ge k$ with equality only at $x_0$.

Route 46 Theorem 5.1(2)(b) also claims the $E_{\ker}^{(0)}(x_0)$ bounds at the deep exponents. Those are not proved at $m\ge3$: S4018, S4021 hold on flats inside $F_*(T)$, and $E_{\ker}^{(0)}(x_0)$ lies in $A_T$ only. With $\lceil b^*(m)\rceil$ in place of $b_{\mathrm{deep}}(m)$ the same argument works on $A_T^\uparrow(x_0)$ by S4011, S4012. The route's $E_*^{(0)}(x_0)$ is contained in $F_*(T)^\uparrow(x_0)$.

## S4024 {#s4024}

$F\cap\mathcal P_T\subseteq U_{\le T_*}$, so $2^{\dim F-b}\le|F\cap U_{\le T_*}|+|F\cap\Lambda_k|\le|L|2^{T_*}+2^{T_*}$. At the route's threshold $T_*=a_N-1+\lceil5k/2\rceil$ the hypothesis on $|F\cap\Lambda_k|$ is automatic: $|F\cap\Lambda_k|\le\binom nk\le2^{a_N}\le2^{T_*}$. This recovers both displays of route 46 Theorem 6.1(2)(a), for $F=E_*^{(0)}(x_0)$ and $F=F_*(T)$, with $H$ in place of $H_{\mathrm{deep}}$. The route's reason for the second display ("from Theorem 5.1(2)") does not give it; the count here does.

## S4025 {#s4025}

Every $y\in F_*(T)$ lies in all $A_l$, $l\in T$, so in at most one flat of $H'\setminus T$: disjoint. So the $|B^*_l|$ add up to the size of the union, which misses $\Omega_T^\circ\ne\emptyset$: the sum is $<1$. Each $c^*_l\ge2$ by S4014; four terms of codimension $2$ would sum to at least $1$. Route 46 Theorem 6.1(2)(b).

## S4026, S4027, S4028 {#s2641}

Setting of S2401, $\varpi^3$-normalized, $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, so $t:=c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)+c_{l_3}\tau_{l_3}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ (S2240(1)). Write $\rho=\rho_2(x)$, $\sigma=\rho_3(x)$; multiplying by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$ gives
$$u_1+u_2\rho+\varpi^\delta u_3\sigma\in\varpi^{e_1-e_{\mathrm{sh}}}R.\tag{2}$$

S4026 ($\delta\ge3$). $\rho=-1$ by S2401(2) with $\zeta_{12}=-1$. So $c_{l_1}\tau_{l_1}+c_{l_2}\tau_{l_2}=(c_{l_1}-c_{l_2})\tau_{l_1}$ at $x$, and the common shift $c_0$ cancels. Since $(c_{l_1}-c_{l_2})\tau_{l_1}(x)+c_{l_3}\tau_{l_3}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ and $-e_3<-e_{\mathrm{sh}}$, the valuations agree. Route 18 Theorem 2.1(1).

S4027 ($\delta=2$, $e_3\ge e_{\mathrm{sh}}+2$). $\rho=1$ by S2401(3). In (2) the right side lies in $\varpi^4R$. With $u_j=1+\varpi^3r_j$ and $2=-i\varpi^2$, dividing by $\varpi^2$:
$$\sigma-i\equiv-\varpi(r_1+r_2)\equiv\varpi(r_1+r_2)\pmod{\varpi^2}.$$
If $r_1\equiv r_2\pmod\varpi$ then $\sigma\equiv i\pmod{\varpi^2}$, so $\sigma=\pm i$ by (F3). Otherwise $v_\varpi(\sigma-i)=1$, so $\sigma=\pm1$. Finally $\varpi^{-e_1}\Sigma_{e_1}+\varpi^{-e_3}\Sigma_{e_3}=\varpi^{-e_3}\tau_{l_1}(x)(\sigma-i)$, since $2\varpi^{-e_1}=-i\varpi^{-e_3}$.

The route's error (route 18, proof of Theorem 2.1(2)): "the only elements of $\mu_4$ congruent to $i\pmod\varpi$ are $\pm i$". All four are, by (F3). The step "$\bar\tau_{l_1}\tau_{l_3}-i\in\varpi R$" carries no information.

Counterexample to S2641(2). $e_{\mathrm{sh}}=0$, $e_1=e_2=4$, $e_3=2$, $r_1=1$, $r_2=r_3=0$. Then $c_{l_1}+c_{l_2}+c_{l_3}=\varpi^{-4}(2+\varpi^3+\varpi^2)=\varpi^{-4}\cdot4i=-i$. Take $n$ large, $k\ge1$, $T_*\ge k$ with $T_*<n-2$, $A_{l_1}=\mathbb F_2^n$, $A_{l_2}=\{x_n=0\}$, $A_{l_3}=\{x_{n-1}=0\}$, all three with constant phase $i$. Add, at every point $y$ other than those of $\Lambda_k\cap\{x_{n-1}=x_n=0\}$, a singleton piece with coefficient $\mathbf 1_{\Lambda_k}(y)$ minus the current sum, when non-zero. This is an exact decomposition with $H=T$, $H_{\mathrm{deep}}=T$. On $C_T^{\mathrm{deep}}\setminus U_{\le T_*}=\Lambda_k\cap\{x_{n-1}=x_n=0\}$ the sum is $i\cdot(-i)=1$, $\tau_{l_3}=\tau_{l_1}$, so $\tau_{l_3}\notin\{\pm i\tau_{l_1}\}$, and $\varpi^{-2}(\tau_{l_3}-i\tau_{l_1})=\varpi^{-1}\notin R=\varpi^{-(e_3-2)}R$. (R20 found the coefficient triple.)

S4028 ($\delta=1$, $e_3\ge e_{\mathrm{sh}}+2$). $\rho=s\,i$ by S2401(4), and $1+si=\varpi\,i^{(s-1)/2}$. In (2) the right side lies in $\varpi^3R$ and $u_j\equiv1$, so $\varpi(i^{(s-1)/2}+\sigma)\equiv0\pmod{\varpi^3}$. Route 18 Theorem 2.1(3).

## S4029 {#s4029}

$t\in\varpi^{-e_{\mathrm{sh}}}R\subseteq\varpi^{-(e_3-2)}R$. Dividing by $\tau_{l_1}(x)$: $c_{l_1}+\rho c_{l_2}+\sigma c_{l_3}\equiv0$. Multiplying by $\bar\sigma$ and using $2c_{l_3}\in\varpi^{-(e_3-2)}R$: $c_{l_3}\equiv\bar\sigma(c_{l_1}+\rho c_{l_2})$, and also $c_{l_3}\equiv-\bar\sigma(c_{l_1}+\rho c_{l_2})$. Hence $c_{l_3}\equiv\omega(c_{l_1}+\rho c_{l_2})$ with $\omega=1$ for $\sigma=\pm1$ and $\omega=i$ for $\sigma=\pm i$. Insert $\rho$ from S2401 and, at $\delta=1$, $\sigma$ from S4028. Route 48 Lemma 4.1(1) takes $\sigma$ from an alignment hypothesis that S2641 does not supply; at $\delta\ge3$ it fails ($r_1-r_2=i$, $\delta=3$, $\sigma=-i$, R20).
