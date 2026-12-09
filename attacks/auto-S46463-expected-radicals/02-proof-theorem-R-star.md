## Proof of S47700: Theorem R with expected radicals (run 148)

Notation as in Theorem R of [[S36660]] (proof file `attacks/round55-beyond-linear/06-referee-01.md`, Section 1.6). Put $\Lambda^*(N)=8+72\sqrt{N\log_2(72N)}$.

**Setting for Lemmas A-C.**
- $V_W$ is an $\mathbb F_2$-space of dimension $w$, and $V_P\le V_W$.
- $\beta$ is a symmetric bilinear form on $V_P$ with radical $R$, and $d=\dim R$.
- $V_X$ is a uniformly random $x$-dimensional subspace of $V_W$, and $M=V_P\cap V_X$.
- $t=\dim(V_X\cap R)$, and $\rho=\dim\mathrm{rad}(\beta|_M)$.
- $\rho'$ is the largest dimension of a subspace $L\le\mathrm{rad}(\beta|_M)$ with $L\cap R=0$.

**Lemma A.** For $u\ge1$, $\Pr[t\ge u]\le3.5\cdot2^{-u(w-x-d)}$.

*Proof.* If $t\ge u$, some $u$-dimensional $U\le R$ lies in $V_X$. $R$ has $\binom du_2\le2^{u(d-u)}/\prod_{j\ge1}(1-2^{-j})\le3.5\cdot2^{u(d-u)}$ such $U$. For a fixed one, $\Pr[U\le V_X]=\prod_{i<u}\frac{2^{x-i}-1}{2^{w-i}-1}\le2^{-u(w-x)}$. A union bound gives $\le3.5\cdot2^{u(d-u)-u(w-x)}\le3.5\cdot2^{-u(w-x-d)}$. $\square$

**Lemma B.** For $r\ge1$, $\Pr[\rho'\ge r]\le3.5\cdot2^{-\binom r2}$.

*Proof.* This is the argument of Lemma R1(ii) in the proof of [[S36660]]. That argument uses $M\cap R=0$ only to produce an $r$-dimensional $L\le\mathrm{rad}(\beta|_M)$ with $L\cap R=0$; on the event $\rho'\ge r$ such an $L$ exists by definition. For completeness:
- Such an $L$ satisfies $L\le V_X$, $L\cap R=0$, $\beta(L,L)=0$ and $M\le L^\perp=\{v\in V_P:\beta(v,L)=0\}$.
- Since $L\cap R=0$, the functionals $\beta(l,\cdot)$, $l\in L$, are independent on $V_P$. So $\mathrm{codim}_{V_P}L^\perp=r$. Building a basis $l_1,\dots,l_r$ with $l_i\in\{l_1,\dots,l_{i-1}\}^\perp$ shows there are at most $2^{r\dim V_P-\binom r2}/|GL_r(\mathbb F_2)|\le3.5\cdot2^{r\dim V_P-\binom r2-r^2}$ candidates $L$.
- For one candidate, $\Pr[L\le V_X]\le2^{-r(w-x)}$.
- Given $L\le V_X$: $M/L$ is uniform among subspaces of $V_P/L$ of its dimension $\mu\ge\mu_0=\max(0,x+\dim V_P-w-r)$. So it lies in the codimension-$r$ subspace $L^\perp/L$ with probability at most $2^{-r\mu_0}$.
- So the expected number of such $L$ is at most $3.5\cdot2^{r(\dim V_P-r+x-w)-r\mu_0-\binom r2}\le3.5\cdot2^{-\binom r2}$, and Markov's inequality gives the claim. $\square$

**Lemma C.** $\rho\le t+\rho'$. If $w-x-d\ge3$, then $\mathbb E[2^\rho]\le36$.

*Proof.*
- $\mathrm{rad}(\beta|_M)\le M\le V_X$, so $\mathrm{rad}(\beta|_M)\cap R\le V_X\cap R$ has dimension at most $t$. A complement $L$ of $\mathrm{rad}(\beta|_M)\cap R$ in $\mathrm{rad}(\beta|_M)$ has $L\cap R=0$ and $\dim L\ge\rho-t$. So $\rho'\ge\rho-t$.
- By AM-GM, $2^\rho\le2^t2^{\rho'}\le\frac12(4^t+4^{\rho'})$.
- For an integer variable $Y\ge0$, $\mathbb E[4^Y]=1+\sum_{u\ge1}3\cdot4^{u-1}\Pr[Y\ge u]$.
- By Lemma A with $w-x-d\ge3$: $\mathbb E[4^t]\le1+\sum_{u\ge1}3\cdot4^{u-1}\cdot3.5\cdot2^{-3u}=1+2.625\sum_{u\ge1}2^{-u}=3.625$.
- By Lemma B: $\mathbb E[4^{\rho'}]\le1+10.5\sum_{r\ge1}2^{(r-1)(4-r)/2}$. The terms are $1,2,2,1,\frac14,\frac1{32},2^{-9},\dots$; the tail from $r=8$ on is below $2^{-13}$, so the sum is below $6.29$. Hence $\mathbb E[4^{\rho'}]\le67.1$.
- So $\mathbb E[2^\rho]\le\frac12(3.625+67.1)<36$. $\square$

**Theorem R\* (S47700).** In the setting of [[S36660]](a), $G\le\Lambda^*(N)$. In the setting of [[S36660]](b), if $\lfloor(p-1)/3^k\rfloor>\Lambda^*(K)$, then (A) or (B) of S36473 holds.

*Proof of (a).* If $G\le8$ there is nothing to prove, so let $G\ge9$.
- *Face.* Exactly as in the proof of Theorem R: there is a nonempty codimension-2 subflat $W\subseteq C\cap\{|x_I|\ge2\}$ with $\lambda+\sum_jc_jg_j\equiv0$ on $W$, and $D_W=\dim W=D-2$. For $P_j\cap W\ne\emptyset$, write $V_j=V_{P_j\cap W}$, $\beta_j$ for the bilinear form of $\psi_j|_{P_j\cap W}$, and $R_j=\mathrm{rad}\,\beta_j$. Then $\dim R_j\le D_W-G+5$ by [[S35820]](a),(b).
- *Random subflat.* Put $x=G-8\ge1$ and let $V_X\le V_W$ be uniform of dimension $x$. Apply Lemma C with $V_P=V_j$, $\beta=\beta_j$, $w=D_W$. Then $w-x-\dim R_j\ge D_W-(G-8)-(D_W-G+5)=3$, so $\mathbb E[2^{\rho_j}]\le36$ with $\rho_j=\dim\mathrm{rad}(\beta_j|_{V_j\cap V_X})$.
- Hence $\mathbb E[\sum_j2^{\rho_j}]\le36N$, the sum running over $j$ with $P_j\cap W\ne\emptyset$. Fix a $V_X$ with $s:=\sum_j2^{\rho_j}\le36N$, and put $X=w_0+V_X$ with $w_0\in W$.
- For $P_j\cap X\ne\emptyset$, $\psi_j|_{P_j\cap X}$ has direction space $V_j\cap V_X$ and bilinear form $\beta_j|_{V_j\cap V_X}$, which is base-point free. So its radical has dimension $\rho_j$, as in the proof of Theorem R.
- *Uncertainty.* On $X\cong\mathbb F_2^x$ we have $\lambda\mathbf 1_X=-\sum_jc_j\psi_j\mathbf 1_{P_j\cap X}$. Walsh-transform both sides:
  - $\lambda2^x\delta_0$ equals a combination of the transforms;
  - the transform of piece $j$ is a stabilizer function on a flat of codimension at most $\rho_j$ ([[S35820]](c)), hence a combination of at most $2^{\rho_j}$ full-support $\mathbb Z_4$-phases (the indicator of a flat of codimension $c$ is $2^{-c}$ times a sum of $2^c$ characters, and each character times the extended phase is a full-support phase; written out in Step 4 of the proof of [[S47580]]).
- So $\delta_0$ is a nonzero combination of at most $s\le36N$ such phases, and [[S2303]](2) gives $2^x\le\mathcal B(s)$, that is, $x\le12\sqrt{s\log_2(2s)}\le12\sqrt{36N\log_2(72N)}$.
- So $G=x+8\le8+72\sqrt{N\log_2(72N)}=\Lambda^*(N)$. $\square$

*Proof of (b).* Corollary R2 in the proof of [[S36660]] uses only part (a), applied with at most $K-1$ pieces, and the monotonicity of $\Lambda$. $\Lambda^*$ is increasing, so the same argument with $\Lambda^*$ gives (b). $\square$

**Size.** $\Lambda^*(N)=O(\sqrt{N\log N})$, against $\Lambda(N)=N^{1/2+o(1)}$ with the factor $2^{\sqrt{(\log_2N)/2}+O(1)}$ inside the square root. Consequently $\nu(G)=\min\{N:\Lambda^*(N)\ge G\}\ge(G-8)^2/(5184\log_2(72N))$, which is $\Omega(G^2/\log G)$. Comparing squares, $\Lambda^*(N)<\Lambda(N)$ as soon as $2^{\sqrt{2\log_2(16N)}}\log_2(2s_N)\ge18\log_2(72N)$, which holds from about $N=32$ on (at $N=32$ the left side is about $213$, the right $201$). For smaller $N$ the old $\Lambda$ can be the smaller one; both bounds hold.

NORM-BASED.
