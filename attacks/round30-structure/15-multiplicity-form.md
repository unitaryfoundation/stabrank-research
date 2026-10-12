# Route 15: the multiplicity form of the enlargement law (S1726)

Status (2026-10-10): DONE. S1726 is not proved and not refuted. Proved: the log law on tensor products of bounded-multiplicity factors, uniform in the number of factors and free of $n$ (S1903), via an $n$-free bounded-multiplicity law (S1902) and the multiplicity-$2$ lemma (S1900); towers satisfy S1726 with $C=1$, $C_0=2$ at $V'=V$ (S1904); the halving mechanism works on any supports when local images are full (S1905). Obstruction side (conditional): under graded multiplicativity (S1906) the constant $C_0=2$ is forced, the atom method loses linearly in $\mu$, and S1726 is equivalent on tower vectors to a multiplicity lower bound (S1907). New conjecture S1908 (cell closure), supported by S1909.

## 0. Setup and notation

Notation of [[S0100]], [[S0741]], [[S0820]], route 06 (`06-log-enlargement.md`): $R=\mathbb Z[i]_{(\varpi)}$ (a DVR), $\varpi=1+i$, $2=-i\varpi^2$; $s_l=\tau_l\mathbf 1_{A_l}$, $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$; $T(x)=\{l:x\in A_l\}$, $A_T=\bigcap_{l\in T}A_l$, $A_T^\circ=\{x:T(x)=T\}$; $\mu_B=\max_x|T(x)|$; $N=\#\{T\ne\emptyset:A_T\ne\emptyset\}$. $r(V,V')=\min\{e:\varpi^eL_V\subseteq L_S(V')\}$ ([[S0710]]). For a spanning set $B'$ write $L_{B'}=\sum_{s\in B'}Rs\subseteq L_S(\mathrm{span}B')$. S1726 asks for $r(V,V')\le C_0\log_2(2\mu(V))$ at $\dim V'\le(nM)^C$.

Prior halving mechanisms already in the ledger (read for this route): single-flat Fourier granularity [[S0424]] (full image: exponent of $L_V/L_B\le2\lceil\log_2M\rceil$, cost $2$ per halving of the spectrum) via separating configurations [[S0423]]; multiplicity $\le2$ deep webs have depth $\le2$ ([[S0442]](5)); the glue lemma [[S0701]] and relaxed halving [[S0710]], [[S0711]] (halving of dimension, not of multiplicity).

## 1. Halving mechanisms and the towers

**1.1 Multiplicity 2 needs no enlargement. Proved** (corollary of [[S0442]](5); direct proof below). If $B$ is a stabilizer basis of $V$ with $\mu_B\le2$ then $\varpi^2L_V\subseteq L_B$; so $a_{\max}(V)\le2$ and $r(V,V)\le2$, with no dependence on $n$ or $M$.

*Proof.* Let $t=\sum c_ls_l\in L_V$ and $W=\{l:v(c_l)<0\}$; $t_W=t-\sum_{l\notin W}c_ls_l$ is integral, $W$ is independent of multiplicity $\le2$, so its depth is $\le2$ by S0442(5). Direct argument: a private point of $A_l$ forces $c_l\in R$. On a cell $C=A_l\cap A_{l'}$ (no third piece) $c_l+c_{l'}\omega\in R$ pointwise, $\omega=\tau_{l'}/\tau_l$; two values of $\omega$ give $v(c_{l'}(\omega(x)-\omega(y)))\ge0$, and differences of distinct fourth roots of unity have valuation $1$ or $2$, so $v(c_l),v(c_{l'})\ge-2$. Let $G_-=\{l:v(c_l)<-2\}$; by the above its members have no private points, only constant-ratio cells, and their cell partners have equal valuation, so $G_-$ is a union of components $H$ of the cover graph. Propagating along a spanning tree, $c_l\equiv c_{l_0}u_l$ mod $R$ with units $u_l$; on every cell $c_{l_0}(u_l+u_{l'}\omega_C)\in R$ and $u_l+u_{l'}\omega_C\in\{0\}\cup\{v\le2\}$, so it is $0$ (else $v(c_{l_0})\ge-2$). Then $\sum_{l\in H}u_ls_l$ vanishes at every point of $\bigcup_HA_l$ (each lies in exactly one cell inside $H$): a dependency. So $G_-=\emptyset$. $\square$

**1.2 Halving on one flat is Fourier granularity (S0424); on several supports it is local.** S0424 is the halving mechanism of the brief in its purest form: a random linear $L:\mathbb F_2^r\to\mathbb F_2^k$ separates $\sigma_0$ from the other $M-1$ spectral points once $2^k\ge M$, each coordinate of $L$ halves the surviving set, and each halving costs depth $2$ (the functional of S0423 has $\psi(s_{l_0})=2^k$). The multi-support version needs nothing new:

**Lemma 1.2 (local separating configurations). Proved.** Let $B=\{s_l\}$ be a stabilizer basis of $V$ (any supports), fix $l_0$, and suppose points $x_y\in A_{l_0}$ ($y\in\mathbb F_2^k$) satisfy $\sum_y\overline{\tau_{l_0}(x_y)}s_l(x_y)=0$ for every $l\ne l_0$ (e.g. all $x_y\in A_T^\circ$ for one $T\ni l_0$, and $\tau_l/\tau_{l_0}$ restricted to the configuration is $\gamma_l(-1)^{\alpha_l\cdot y}$ with $\alpha_l\ne0$ for $l\in T\setminus l_0$). Then $v(c_{l_0})\ge-2k$ for every $t=\sum c_ls_l\in L_V$. *Proof.* $\psi(f)=\sum_y\overline{\tau_{l_0}(x_y)}f(x_y)$ is integral, kills $s_l$ ($l\ne l_0$; pieces not containing the points vanish there) and $\psi(s_{l_0})=2^k$. $\square$
**Corollary 1.3.** If for every $l_0$ some $T\ni l_0$ has ratio map $\Phi_T:A_T\to\mathbb F_2^{r}$ (so $\tau_l/\tau_{l_0}=\gamma_l(-1)^{\sigma_l\cdot\Phi_T}$ on $A_T$ with distinct $\sigma_l$, $l\in T$) whose image of the **exact region** $A_T^\circ$ is all of $\mathbb F_2^r$, then $\varpi^{2\lceil\log_2\mu_B\rceil}L_V\subseteq L_B$. (S0424's random $L$ with $2^k\ge|T|$, configuration chosen inside $A_T^\circ$.) So S1726 holds with $V'=V$, $C_0=2$, on every span whose basis has full local images on exact regions (generic quadric phases, flats in general position with large exact regions).

**Where depth beyond $2\log_2\mu$ lives.** By 1.2 a piece of depth $>2\lceil\log_2\mu_B\rceil$ has no separating configuration inside any exact region: its local ratios are thin (constant ratios on cells, exact cancellation). That is the sign-chain / two-strand-chain mechanism ([[S0562]], [[S0663]]), which atoms remove ([[S0825]], [[S0826]], [[S0983]], S1722). The two mechanisms are complementary: Fourier depth is bounded by $2\log_2$ of the local multiplicity, propagated depth is unbounded at $\mu=3$ but enlargement-cheap. No proof that they exhaust all depth.

## 2. Products: the log law holds uniformly in the number of factors

**Lemma 2.1 (tensor products of lattices). Proved.** Let $V_i\subseteq\mathbb Q(i)^{2^{n_i}}$ ($i\le j$) be stabilizer-spanned on disjoint blocks. Then $L_{\otimes V_i}=\bigotimes_RL_{V_i}$, and if $\varpi^{e_i}L_{V_i}\subseteq L_S(V'_i)$ with $V'_i\supseteq V_i$, then $\varpi^{\sum e_i}L_{\otimes V_i}\subseteq L_S(\otimes V'_i)$, $\dim\otimes V'_i=\prod\dim V'_i$. A product basis $\otimes B_i$ has multiplicity $\prod_i\mu_{B_i}$.
*Proof.* $L_{V_1}=V_1\cap R^{N_1}$ is saturated, so $R^{N_1}/L_{V_1}$ is finitely generated torsion-free over the PID $R$, hence free, and $R^{N_1}=L_{V_1}\oplus P_1$; likewise $R^{N_2}=L_{V_2}\oplus P_2$. Then $R^{N_1N_2}=(L_1\otimes L_2)\oplus(L_1\otimes P_2)\oplus(P_1\otimes L_2)\oplus(P_1\otimes P_2)$, the first summand lies in $V_1\otimes V_2$ and the $K$-span of the other three meets $V_1\otimes V_2=(L_1\otimes L_2)\otimes K$ in $0$; so $(V_1\otimes V_2)\cap R^{N_1N_2}=L_1\otimes L_2$. Induct on $j$. $L_1\otimes L_2$ is spanned by $x_1\otimes x_2$, and $\varpi^{e_1+e_2}x_1\otimes x_2\in L_S(V'_1)\otimes L_S(V'_2)\subseteq L_S(V'_1\otimes V'_2)$ because tensor products of stabilizer states are stabilizer states ([[S0821]](iv)). The multiplicity at $(x_1,\dots,x_j)$ is $\prod_i|T_i(x_i)|$. $\square$ (The vector form is [[S0743]](1).)

**Proposition 2.2 ($n$-free bounded-multiplicity law). Proved.** Let $V$ be spanned by $s_l=\tau_l\mathbf 1_{A_l}$ ($l\le M$) of multiplicity $\le\mu$, $N$ as in Section 0. Then $\varpi^{2\mu}L_V\subseteq L_S(V'')$ for a stabilizer-spanned $V''\supseteq V$ with $\dim V''\le\sum_{T'}(5^{|T'|}-1)\le5^\mu N\le(5(M+1))^\mu$, **independent of $n$**. (Route 06's C1 has exponent $0$ at $(4\lfloor n/2\rfloor+5)^\mu N$; here each ladder is replaced by a half-sum.)
*Proof.* As in route 06 C1 steps (1)-(2): $t=\sum_at(a)\mathbf 1_a$, $t(a)\in R$ ([[S0825]]), $\mathbf 1_{a(T,\zeta)}=\sum_{T'\supseteq T}\pm\mathbf 1_{B_{T'}(T,\zeta)}$. With $\zeta_l/\kappa_l=i^{a_l}(-1)^{b_l}$ and $F=A_{T'}\cap\bigcap_{l\in T}\{\lambda_l=a_l\}$ (a flat or empty),
$$\mathbf 1_{B_{T'}(T,\zeta)}=\mathbf 1_F\prod_{l\in T}\tfrac12\big(1+(-1)^{b_l}(-1)^{q_l}\big)=2^{-|T|}\sum_{S\subseteq T}(-1)^{\sum_Sb_l}\,(-1)^{\sum_{l\in S}q_l}\mathbf 1_F ,$$
and $(-1)^{\sum_Sq_l}\mathbf 1_F$ is a real stabilizer state (a quadratic phase on a flat). $2^{|T|}$ is a unit times $\varpi^{2|T|}$, $|T|\le\mu$. The states depend on $(T',T,a,S)$ only, $4^{|T|}$ per $(T',T)$, and $\sum_{\emptyset\ne T\subseteq T'}4^{|T|}=5^{|T'|}-1$. Every atom indicator lies in $V''$, so $V\subseteq V''$. $\square$

**Theorem 2.3 (log law on products of bounded-multiplicity factors). Proved.** Let $V=\bigotimes_{i\le j}V_i$ on disjoint blocks ($n=\sum n_i$), $B_i$ a basis of $V_i$ with $\mu_i=\mu_{B_i}\le\mu_0$, $M_i=\dim V_i$, $M=\prod M_i$, $\mu_B=\prod\mu_i$. Put $e(1)=0$, $e(2)=2$, $e(\mu)=2\mu$ ($\mu\ge3$). Then there is $V'\supseteq V$ with
$$\varpi^{e}L_V\subseteq L_S(V'),\quad e=\sum_ie(\mu_i)\le c(\mu_0)\log_2\mu_B,\quad\dim V'\le\prod_{\mu_i\le2}M_i\prod_{\mu_i\ge3}(5(M_i+1))^{\mu_i}\le M^{3\mu_0},$$
with $c(2)=2$ and $c(\mu_0)=2\mu_0/\log_2\mu_0$ for $\mu_0\ge3$ ($c(3)<3.8$). If all $\mu_i\le2$ one can take $V'=V$. The bound is uniform in $j$, has no $n$, and $\mu_B\le M$, so S0828 also holds on this class (with $C_0=c(\mu_0)$, $C=3\mu_0$).
*Proof.* Factor by factor: $\mu_i=1$: disjoint supports, every point private, $L_{V_i}=L_{B_i}$. $\mu_i=2$: 1.1. $\mu_i\ge3$: 2.2. Then Lemma 2.1. Exponent: $e(\mu)\le c(\mu_0)\log_2\mu$ for $2\le\mu\le\mu_0$ since $2\mu/\log_2\mu$ increases for $\mu\ge3$; sum over $i$ and $\sum\log_2\mu_i=\log_2\mu_B$. Dimension: $M_i\ge\mu_i\ge3$ gives $5(M_i+1)\le M_i^{\log_320}$, $\log_320<2.73$. $\square$

**Corollary 2.4 (exponent $0$ on products costs $(nM)^{O(\log\mu)}$, not $(nM)^{O(\mu)}$). Proved.** In 2.3, using route 06 C1 / [[S1723]](a) on each factor with $\mu_i\ge2$ (cost $\le(nM_i)^{3\mu_i}$, $n,M_i\ge2$) gives $L_V\subseteq L_S(V')$ with $\dim V'\le\prod_{\mu_i\ge2}(nM_i)^{3\mu_0}\prod_{\mu_i=1}M_i\le(n^{j'}M)^{3\mu_0}\le(nM)^{3\mu_0\max(1,\log_2\mu_B)}$, $j'=\#\{i:\mu_i\ge2\}\le\log_2\mu_B$. So on products the exponent-$0$ dimension exponent is $O(\log\mu_B)$; S1722's exponent $\mu$ is an artefact of counting $\mu$-fold intersections.

*Why the $n$-free 2.2 is needed.* Exponent $0$ per factor costs $\prod_i n_i^{O(1)}$, superpolynomial for $j=\sqrt n$ blocks of $\sqrt n$ qubits; the factor $n$ is unavoidable at exponent $\le1$ ([[S0824]]), and exponent $2$ per halving is what removes it. So the right per-factor statement is "bounded exponent at $n$-free dimension", which composes under tensor products (Lemma 2.1), while "exponent $0$ at $(nM)^C$" does not.

## 3. Towers: the trade-off curve, and what would force $C_0\ge2$

Quadric towers: $V=\bigotimes_{j\le m}V_j$, $V_j=\mathrm{span}(\mathbf 1_{E_j},(-1)^{q_j}\mathbf 1_{E_j})$ on disjoint blocks, $q_j$ of half-rank $r_j\ge2$ on the flat $E_j$ (the sieve tower [[S0125]]: $E_j$ the odd coset, $q_j=e_2$). $M=2^m$ and $\mu(V)=M$ (route 14: every stabilizer state of $V$ has full support).

**Proposition 3.1 (tower trade-off, upper curve). Proved.** (a) $\varpi^{2m}L_V\subseteq L_B$: the exponent-$2m$ representation is $V$ itself, of dimension $M=\mu(V)$. So S1726 holds on towers with $C=1$, $C_0=2$ ($\lceil2\log_2(2\mu)\rceil=2m+2$). (b) For $0\le i\le m$, $\varpi^{2(m-i)}L_V\subseteq L_S(V'_i)$, $V'_i=\bigotimes_{j\le i}V'_j\otimes\bigotimes_{j>i}V_j$, $\dim V'_i\le2^{m-i}\prod_{j\le i}(\lfloor\dim E_j/2\rfloor+4)$, with $V'_j$ the rank-$2$ enlargement of [[S0823]].
*Proof.* (a) 1.1 per factor and Lemma 2.1. (b) Lemma 2.1 with $e_j=0$ ($j\le i$), $e_j=2$ ($j>i$). $\square$ (Vector version: route 11 Cor B5.5.)

**Proposition 3.2 (exponent $\le1$ on towers, conditional on S0991). Proved implication.** Assume [[S0991]]. Take $E_j=\mathbb F_2^{2r}$, $q_j=\sum_{s\le r}x_{2s-1}x_{2s}$, $n=2rm$, $t=\bigotimes_j\mathbf 1_{\{q_j=1\}}\in L_V$. Every $V'\supseteq V$ with $\varpi L_V\subseteq L_S(V')$ has $\dim V'\ge\frac12r^m$. With $r=2^m$, $\dim V'\le(nM)^C$ forces $C\ge\frac{m^2-1}{2m+1+\log_2m}=(\frac12-o(1))\log_2\mu(V)$.
*Proof.* $\chi_R(\varpi t)\ge\frac12\rho_2(t\bmod\varpi)=\frac12\prod_j\rho_2(\mathbf 1_{q_j=1})\ge\frac12r^m$ ([[S0821]](iii), S0991, $\rho_2\ge r$ from [[S0822]]), and $\chi_R(\varpi t)\le\dim V'$ ([[S0101]]); $nM=m2^{2m+1}$. $\square$
So, conditionally, the exponent-$\le1$ enlargement constant is $\Theta(\log\mu)$ on products (Cor 2.4: $O(\log\mu)$ at exponent $0$). **At exponent $0$ the dimension need not grow like $(nM)^\mu$: on the one family where growth is forced it grows like $(nM)^{\Theta(\log\mu)}$.** S1722's exponent $\mu$ is not known to be needed anywhere.

**Conjecture 3.3 (graded multiplicativity, G).** There is $c>0$ such that for quadric level sets $Q_1,\dots,Q_m$ of half-rank $r\ge2$ on disjoint blocks and $0\le e\le2m$: $\chi_R(\varpi^e\bigotimes_j\mathbf 1_{Q_j})\ge(cr)^{m-\lfloor e/2\rfloor}$. Consistent with every known construction (product splittings $e=\sum e_j$ cost $\le r+1$ at $e_j\le1$ and $\le2$ at $e_j\ge2$; [[S0822]] gives $\ge r/2$ at $e_j=1$). For $e\le1$ it follows from S0991 with $c=\frac12$.

**Proposition 3.4 (G forces $C_0\ge2$). Proved implication.** If G holds, S1726 fails for every $C$ and every $C_0<2$; in the normalisation $e=C_0\log_2(2nM)$ of S0828 it forces $C_0\ge1$.
*Proof.* $r=2^m$, $n=m2^{m+1}$, $M=\mu=2^m$. If $\varpi^eL_V\subseteq L_S(V')$, $\dim V'\le(nM)^C$: $(c2^m)^{m-\lfloor e/2\rfloor}\le\chi_R(\varpi^et)\le(m2^{2m+1})^C$, so $m-e/2\le C(2m+1+\log_2m)/(m+\log_2c)=2C+o(1)$, $e\ge2m-4C-o(1)$; S1726 allows only $\lceil C_0(m+1)\rceil<2m-4C-1$ for $C_0<2$, $m$ large. For S0828, $\log_2(2nM)=2m+2+\log_2m$. $\square$
Towers therefore pin the constant: under G the multiplicity form holds at best with $C_0=2$, and 3.1(a) attains it there.

**Obstruction to the atom method (conditional on G). Proved implication.** Take $V=\mathrm{span}\{\mathbf 1,(-1)^{q_1},\dots,(-1)^{q_m}\}$ on $\mathbb F_2^{2rm}$ ($q_j$ as in 3.2, $r\ge m$). Its $2^m$ atoms are the level-set intersections $\bigcap_j\{q_j=b_j\}$, and under G each atom indicator needs exponent $\ge2m-O(C)$ at dimension $(nM)^C$. So S1722-type proofs (represent every atom) lose **linearly in $\mu$**. Yet $L_V$ is cheap: $\sum c_l s_l$ is integral iff $2c_j\in R$ and $c_0+\sum_jc_j\in R$, so $L_V=L_B+\sum_jR\mathbf 1_{\{q_j=1\}}$ and $L_V\subseteq L_S(V')$ with $\dim V'\le(m+1)+m(r+1)$. A proof of S1726 must use that $L_V$ has rank $M$ (the atom indicators enter $L_V$ only when $2^m$ product states are present).

## 4. The precise test of S1726: low-multiplicity families containing tower vectors

**Proposition 4.1 (dichotomy). Proved implication.** Let $t_m=\bigotimes_{j\le m}\mathbf 1_{Q_j}$ ($r=2^m$, $n=m2^{m+1}$), and $\mu_*(t_m,K)$ the least multiplicity of a family of $\le K$ stabilizer states whose span contains $t_m$. Assume G. (i) If S1726 holds with $(C,C_0)$ then $\log_2(2\mu_*(t_m,2^{am}))\ge(2m-2C(1+a)-1-o(1))/C_0$ ($a\ge1$): polynomial-size families containing a tower vector need multiplicity $2^{\Omega(m)}$. (ii) A family with $|B|\le2^{am}$, $\log\mu_B=o(m)$ and $t_m\in\mathrm{span}B$ refutes S1726 for every $(C,C_0)$, while being compatible with S0828 (which allows $e\ge2m$).
*Proof.* $V=\mathrm{span}B\ni t_m$ integral, so $t_m\in L_V$; $\chi_R(\varpi^et_m)\le\dim V'\le(n2^{am})^C$ and G give $e\ge2m-2C(1+a)-o(1)$ as in 3.4; compare with $e\le\lceil C_0\log_2(2\mu_B)\rceil$. $\square$
Under S0991 alone, route 06 D1(b) gives only $r^m\le\chi_R(t_m)\le K+((2n+5)(K+1))^{\mu}$, i.e. $\mu_*(t_m,2^{am})\ge m/(1+a)-o(1)$. **Question 4.2:** is $\mu_*(t_m,\mathrm{poly}(2^m))=2^{\Omega(m)}$? Product families have $\mu_B\ge2^m$: a block with $\mu_j=1$ must write $\mathbf 1_{Q_j}$ as a disjoint sum of flats inside $Q_j$, of dimension $\le r$, so it needs $\ge|Q_j|2^{-r}\approx2^{r-1}$ states. A non-product family of polynomial size with multiplicity $2^{o(m)}$ is the counterexample candidate.

## 5. Computations (scripts/r30_15_*.py)

**Tool (Computed, validated).** `scripts/r30_15_zi.py`: arithmetic in $R/2^{1400}R$; exact Smith form of a basis matrix (an $R$-basis of $L_V$ from the row-transformation matrix), column echelon form of $L_{B'}$ over the DVR, forced back-substitution for $\min\{e:\varpi^et\in L_{B'}\}$. Output $e(B')=\min\{e:\varpi^eL_V\subseteq L_{B'}\}\ge r(V,\mathrm{span}B')$ (exact $L_S$ would need all stabilizer states of the span). Validation: sieve pair on $4$ bits $e(B)=2$; two sieve pairs ($8$ qubits) $e(B)=4$ ([[S0424]] tight case); two-strand chains reproduce $a_{\max}=2(L+1)$ ([[S0663]]).

**Closures compared.** $B^{\rm cell}$: all restrictions $\tau_l\mathbf 1_{A_T}$, $l\in T$ ($n$-free, $\le\mu N$ states). $B''$: the half-sum closure of Prop 2.2 ($n$-free, exponent $\le2\mu$ guaranteed).

**Computed 5.1 (two-strand chains).** Route 03's builder (`scripts/r29_03_halving.py`), zero and random translates:

| $L$ | $n$ | $M$ | $\mu$ | $N$ | $e(B)$ | $e(B^{\rm cell})$, $\lvert T\rvert\le2$ only | $e(B^{\rm cell})$ |
|---|---|---|---|---|---|---|---|
| 2 | 7 | 10 | 3 | 27 | 6 | 2 | 2 (18 states) |
| 3 | 8 | 14 | 3 | 39 | 8 | 2 | 2 (26 states) |

(4 instances each for $L=3$ zero translates and $L=2$ random translates, plus 2 more each by hand; all identical counts.) **The chain depth disappears in the $n$-free cell closure.** Diagnostic (`uv run --with numpy python scripts/r30_15_diag.py 2 1`, exponent of each atom indicator in $L_{B\cup\rm cell}$): the non-flat level-$0$ atom $N_0$ and all lower atoms have exponent $0$; the residual $2$ sits only at the top level, on the atoms $H^L_a$, $N^L_a$ (the two level sets of the affine sign of the top piece on $T^L_a$): flats, but not intersections of supports, so the cell closure reaches them only as half-sums $\frac12(\mathbf 1_{T}\pm u'^L_a)$. Adding the level flats of affine phase parts (the flats $F$ of Prop 2.2) would give exponent $0$, as route 11 found.

**Computed 5.2 (random families).** $35$ random families ($n=4,5,6$; $M=6,8,10$; $\mu\le3,4,6$; random flats of dimension $\ge2$, $30\%$ reused supports, random $\kappa,\lambda,q$): $e(B)\le2$, $e(B^{\rm cell})\le2$, $e(B'')\le2$ throughout (Prop 2.2's bound $2\mu$ never approached). Random phases have full local images (Cor 1.3), so random families say nothing about deep structures; they only confirm the code and Prop 2.2.

**Sketch 5.3 (sign chains in the cell closure).** Route 19's proof of [[S0983]] (Theorem 3.5 there) uses the flat atoms ($Z$-atoms $(E\cap F^k_{j'})\times k$, triple intersections of supports: cells), the flats $E\times k$ (pairwise intersections: cells, the restriction of a $B$-piece there being $\pm\mathbf 1_{E\times k}$) and the ladders of the top atoms $(E\cap\{q^L_a=c\})\times L$; replacing each ladder by the half-sum $\frac12(\mathbf 1_{E\times L}\pm u'^L_a|_{E\times L})$ (cells) gives $\varpi^2L_V\subseteq L_S(V^{\rm cell})$ for every sign chain. Sketch only: I did not re-verify that every flat atom of S0562's general chains is an intersection of supports.

**Not done.** (i) Exact $L_S(V')$ (enumerating stabilizer states of the span) instead of $L_{B'}$; (ii) a search for low-multiplicity families containing a tower vector (Question 4.2): the smallest meaningful case needs half-rank $r\ge2$ blocks and $m\ge3$ ($12$ qubits) to separate $\mu$ from $2^m$, out of reach of this tool; at $m=2$ ($8$ qubits) $\mu_*$ is between $2$ and $4$ trivially and says nothing asymptotic.

## 6. Cards (`cards-15/`)

| card | label | content |
|---|---|---|
| S1900 | Proved | basis multiplicity $\le2$: $\varpi^2L_V\subseteq L_B$ (span form of S0442(5)) |
| S1901 | Proved | $L_{\otimes V_i}=\otimes L_{V_i}$; relative exponents add, dimensions multiply |
| S1902 | Proved | $n$-free law: exponent $2\mu$ at $\dim\le5^\mu N$ |
| S1903 | Proved | log law on products of bounded-multiplicity factors, uniform in the number of factors, no $n$; exponent-$0$ cost $(nM)^{O(\log\mu)}$ |
| S1904 | Proved | towers: $\varpi^{2m}L_V\subseteq L_B$ ($C=1$, $C_0=2$), trade-off curve; conditional lower bounds in Description |
| S1905 | Proved | local separating configurations: full images on exact regions give $2\lceil\log_2\mu\rceil$ in $B$ |
| S1906 | Conjecture | graded multiplicativity G; consequences (proved implications): $C_0\ge2$ forced, atom method linear in $\mu$ |
| S1907 | Question | least multiplicity of polynomial families containing a tower vector (the sharp test of S1726) |
| S1908 | Conjecture | cell-closure log law: $\varpi^{2\lceil\log_2\mu\rceil}L_V\subseteq L_S(V^{\rm cell})$ |
| S1909 | Computed | chains drop to exponent $2$ in the cell closure; random families $\le2$ |

Ids used: S1900 to S1909. Free: S1910 to S1919.

## Hand-back

**Status: DONE. S1726 neither proved nor refuted.** No ledger edits, no git, no box use. Cards S1900 to S1909 are in `cards-15/`.

1. **Towers (task 1c, Proved, S1904).** The exponent-$2m$ representation is $V$ itself, of dimension $M=\mu(V)=2^m$. So S1726 holds on towers with $C=1$, $C_0=2$. Trade-off: exponent $2(m-i)$ at dimension $2^{m-i}\prod_{j\le i}(\dim E_j/2+4)$.
2. **Halving mechanism (task 1).**
   - On one flat it is exactly S0424 (Fourier granularity): each halving of the spectrum costs depth $2$.
   - On any supports it works locally (S1905, Proved): full ratio images on exact regions give exponent $\le2\lceil\log_2\mu\rceil$ with $V'=V$.
   - Generic families are therefore shallow (Computed: $35$ random families, all $\le2$). Depth beyond $2\log_2\mu$ needs thin local images, i.e. the chain mechanism.
3. **Products (task 2, Proved).**
   - S1900: multiplicity $2$ gives $\varpi^2L_V\subseteq L_B$.
   - S1901: tensor lattices.
   - S1902: an **$n$-free** law, exponent $2\mu$ at $\dim\le5^\mu N$.
   - **S1903:** a tensor product of any number of factors of multiplicity $\le\mu_0$ has exponent $\le c(\mu_0)\log_2\mu_B$ at dimension $M^{3\mu_0}$, with no $n$ ($c(2)=2$, $V'=V$; $c(\mu_0)=2\mu_0/\log_2\mu_0$). At exponent $0$ the cost is $(nM)^{O(\log\mu_B)}$.
   - Why $n$-free matters: exponent-$0$ factor laws carry a factor $n$ (S0824), and $\prod n_i^{O(1)}$ is superpolynomial.
   - Caveat: the bound is in $\mu_B$ of the product basis, not the least $\mu(V)$.
4. **Why the dimension does not need $(nM)^\mu$ (Proved implications).**
   - Under S0991, exponent $\le1$ on towers needs $C\ge(\frac12-o(1))\log_2\mu$.
   - On products $O(\log\mu)$ suffices. S1722's exponent $\mu$ is an artefact of counting atoms.
   - Under graded multiplicativity G (**S1906**, Conjecture):
     - (a) S1726 can hold only with $C_0\ge2$, which the towers attain;
     - (b) every proof that represents all atom indicators loses linearly in $\mu$;
     - (c) on tower vectors, S1726 is equivalent to Question **S1907**: polynomial-size families whose span contains $\bigotimes_{j\le m}\mathbf 1_{Q_j}$ must have multiplicity $2^{\Omega(m)}$. A non-product family of size $2^{O(m)}$ and multiplicity $2^{o(m)}$ would refute S1726 but not S0828: that is the counterexample candidate (task 3).
   - Unconditionally only $\mu_*\ge m/(1+a)$ is known, and that bound also needs S0991.
5. **Conjecture S1908 (cell closure).** Restricting the basis states to all intersection flats gives exponent $\le2\lceil\log_2\mu\rceil$ ($n$-free, $\le\mu N$ states). With $N$ polynomial it would give S1726 with $C_0=2$.
   - Computed (S1909): two-strand chains go from $a_{\max}=2(L+1)$ to $2$ at $L=2,3$. The residual $2$ sits only on the top affine-sign atoms.
   - Sketch: sign chains reach $\le2$.
6. **Not done.**
   - Exact $L_S(V')$: only $L_{B'}$ is computed, which gives upper bounds.
   - Any search for low-multiplicity tower families: the first meaningful size is $12$ qubits.
   - A proof of S1726 for spans with superpolynomially many intersections.
7. **Scripts.** `scripts/r30_15_zi.py` (R-lattice tools), `r30_15_fam.py`, `r30_15_chain.py`, `r30_15_diag.py`; each check takes under 30 s. Logs: `logs/r30_15_fam.log`, `logs/r30_15_chain.log`, `logs/r30_15_chain_rand.log`.

Coordinator note (2026-10-12, ledger review): S1900 was dropped before the merge as a duplicate of route 16's S1920 (whole-basis case); S1903, S1904 and S1905 now cite S1920.
