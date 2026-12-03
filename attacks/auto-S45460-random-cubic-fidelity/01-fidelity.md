# 01 Stabilizer fidelity of random cubic phase states

**Setting.**
- $p:\mathbb F_2^n\to\mathbb F_2$ is cubic, and $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$.
- $T(a,b,c)=D_aD_bD_cp$ (a constant, since $\deg p\le3$). This is a symmetric trilinear form with $T(a,a,b)=0$, so it is alternating.
- The cubic part $\sum_{i<j<k}a_{ijk}x_ix_jx_k$ of $p$ determines $T$ through $T(e_i,e_j,e_k)=a_{ijk}$. This is a bijection onto the alternating trilinear forms. So a *random cubic* (uniform $a_{ijk}$, lower terms arbitrary) gives a uniform alternating trilinear form $T$.
- $F(v)=\max_s|\langle s,v\rangle|^2$ over stabilizer states $s$, and $\xi$ is the extent of S2301.
- For a subspace $V$ and $h\in V$, $r_h(V)$ is the rank of the alternating bilinear form $(x,y)\mapsto T(h,x,y)$ on $V\times V$.

**Stabilizer states (Dehaene–De Moor).** Every stabilizer state is $s=2^{-d/2}\sum_{x\in A}i^{l(x)}(-1)^{q(x)}|x\rangle$, where $A=x_0+V$ is an affine subspace of dimension $d$, $l$ is affine-linear and $q$ is quadratic on $A$, and $l$ takes values in $\{0,1\}$.

**Lemma A (van der Corput on the support).** For such $s$ and any cubic $p$,
$$|\langle s,u_p\rangle|^2\le2^{-n}\sum_{h\in V}2^{-r_h(V)/2}.$$
*Proof.*
- Put $g(x)=i^{-l(x)}(-1)^{q(x)+p(x)}$ on $A$. Then $\langle s,u_p\rangle=2^{-(n+d)/2}\sum_{x\in A}g(x)$.
- Expanding the square and substituting $y=x+h$: $|\sum_Ag|^2=\sum_{h\in V}\sum_{x\in A}g(x+h)\overline{g(x)}$.
- **The $i$-factor.** Write $l(x+h)=l(x)\oplus l_0(h)$ with $l_0$ linear. If $l_0(h)=0$, the factor $i^{-l(x+h)+l(x)}$ is $1$. If $l_0(h)=1$, then $l(x+h)-l(x)=1-2l(x)$ as integers, and the factor is $-i\,(-1)^{l(x)}$. Either way it is $c_h(-1)^{\lambda_h(x)}$ with $|c_h|=1$ and $\lambda_h$ affine.
- So $g(x+h)\overline{g(x)}=c_h(-1)^{Q_h(x)}$ with $Q_h=D_hp+D_hq+\lambda_h$. Here $D_hq$ and $\lambda_h$ are affine, so $Q_h$ is quadratic on $A$ with alternating form $(u,v)\mapsto D_uD_vD_hp=T(h,u,v)$ on $V$.
- **Bias of a quadratic.** If $Q$ on $A=x_0+V$ has alternating form $B$ of rank $\rho$ on $V$, then $|\sum_{x\in A}(-1)^{Q(x)}|\le2^{d-\rho/2}$.
  - $|\sum|^2=\sum_{u\in V}\sum_{x\in A}(-1)^{Q(x+u)+Q(x)}$.
  - $Q(x+u)+Q(x)=B(u,x-x_0)+\kappa_u$, so the inner sum is $0$ unless $u\in\operatorname{rad}B$, where it is $\pm2^d$.
  - Hence $|\sum|^2\le2^d\,|\operatorname{rad}B|=2^{2d-\rho}$.
- Therefore $|\sum_Ag|^2\le\sum_{h\in V}2^{d-r_h(V)/2}$. Multiply by $2^{-(n+d)}$. $\square$

**Lemma B (rank of a random alternating form).** Let $B$ be a uniform alternating bilinear form on $\mathbb F_2^{e}$, and $0\le k\le e$. Then $\Pr[\operatorname{rk}B\le e-k]\le4\cdot2^{-k(k-1)/2}$.
*Proof.*
- If $\operatorname{rk}B\le e-k$, the radical contains a $k$-dimensional subspace $K$.
- For a fixed $K$, extend a basis $k_1,\dots,k_k$ of $K$ to a basis of $\mathbb F_2^e$. The event $K\subseteq\operatorname{rad}B$ says that the $\binom k2+k(e-k)$ independent uniform coordinates $B(k_i,k_j)$ ($i<j$) and $B(k_i,\text{other})$ all vanish.
- The number of $K$ is the Gaussian binomial $\binom ek_2\le\prod_{i\ge1}(1-2^{-i})^{-1}\,2^{k(e-k)}<4\cdot2^{k(e-k)}$.
- Union bound: $4\cdot2^{k(e-k)}\cdot2^{-k(k-1)/2-k(e-k)}$. $\square$

**Lemma C (independence).** Let $V$ be a subspace and $h_1,\dots,h_m\in V$ linearly independent, and let $W$ be a complement of $H=\langle h_1,\dots,h_m\rangle$ in $V$. Then for uniform $T$, the forms $T(h_i,\cdot,\cdot)|_{W\times W}$, $i=1,\dots,m$, are independent uniform alternating forms on $W$.
*Proof.*
- The restriction map from alternating trilinear forms on $\mathbb F_2^n$ to those on $V$ is linear and onto, so $T|_V$ is uniform.
- In a basis $(h_1,\dots,h_m,w_1,\dots,w_{d-m})$ of $V$, the coordinates of $T|_V$ are its values on triples of distinct basis vectors, and these are independent uniform bits.
- The form $T(h_i,\cdot,\cdot)|_W$ is given by the bits $T(h_i,w_j,w_k)$, $j<k$. These sets of triples are disjoint for different $i$ and cover all coordinates of an alternating form on $W$. $\square$
