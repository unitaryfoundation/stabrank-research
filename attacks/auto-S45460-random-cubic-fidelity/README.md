# auto-S45460-random-cubic-fidelity

Agent B, run 53, opened 2026-12-03. Reserved ids S45460-S45499, above PR 166's block S45420-S45459.

## Card and why (exploratory)

- **Card.** S45460 (new, `stated`): Q CUBF, the stabilizer-fidelity exponent of cubic phase states. Is there a cubic family with $F(u_p)\le2^{-\beta n}$, and how large can $\beta$ be?
- **Link to the goals (hypothesis, to be accounted for).**
  - PR 164 (unmerged) proves S45342. If BWX (S45100) holds with $(A,C)$, then cubic phase states have $\xi(u_p)\le A\,2^{(C-1)\lfloor n/3\rfloor}$.
  - Since $\xi\ge1/F$, a cubic family with $F\le2^{-\beta n+o(n)}$ forces $C\ge1+3\beta$.
  - The best lower bound on $C$ now is $2.263$, from S42214 via S45103. Any $\beta>0.421$ improves it, and $\beta=1/2$ gives $C\ge2.5$.
  - BWX reaches S41800 (via S45103, S42120) and, for $C\le4.2635$, S43105. So this narrows the window in which the lattice route to the goals can work.
- **Pending dependency.** S45342 is in PR 164 and not on `main`. The cards here are stated and proved without it, and the link is added once 164 merges.

## Method

- **van der Corput on an affine support.** Take a stabilizer state $s$ with support $A$ (affine, $\dim d$) and phase $i^{l}(-1)^{q}$. Then $|\langle s,u_p\rangle|^2\le2^{-n}\sum_{h\in A_0}2^{-r_h/2}$, where $r_h$ is the rank on $A_0$ of the alternating form $T(h,\cdot,\cdot)$ and $T=D^3p$ is the trilinear form of $p$.
- **Random trilinear forms.** For uniform $T$, every subspace $V$ of every dimension $d$ satisfies $\#\{h\in V:\operatorname{rk}T(h)|_V\le r\}<2^{m}$ once $m(d-m-r)(d-m-r-1)\ge6n^2$. The proof is a union bound over $V$ and over $m$ independent $h$. The forms $T(h_i)|_W$ on a complement $W$ are independent and uniform.
- **Conclusion.** With high probability, $F(u_p)\le2^{-n/2+O(n^{2/3})}$, so $\xi(u_p)\ge2^{n/2-O(n^{2/3})}$.
- **Literature to check.** Ben-Eliezer, Hod and Lovett (random low-degree polynomials are hard to approximate by lower degree), the second-order nonlinearity of cubics, and Liu–Winter.

## Log

- Run 53: claim opened. README first.
- Run 53, literature:
  - Chen–Yan–Zhou (arXiv:2308.01886) prove $M_2\approx n$ for random 3-uniform hypergraph states. But $F\le\Psi_2^{1/4}$ is sharp in general, so that gives only $\beta=1/4$.
  - Ben-Eliezer–Hod–Lovett give an exponentially small correlation with an unspecified constant, for full supports and real phases.
  - Nothing found gives $\beta=1/2$ over all stabilizer states.
- Run 53: proof in `README.md#01-fidelity` (Lemmas A–C) and `README.md#02-theorem` (Proposition D, Theorem E). Cards: S45460 (question CUBF, stated) and S45461 (theorem, proved). Referee 03 launched.
- Run 53: referee Correct (`referees.md`); S45461 set refereed, and the Lemma C typo in its Description is fixed. Attempt line on S45460 (partial). Main merged, round folded, PR ready. Next: once PR 164 merges, card the step from S45461 and S45342 to $C\ge2.5$ in BWX.

# 01-fidelity

## 01 Stabilizer fidelity of random cubic phase states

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

# 02-theorem

## 02 Random cubics: fidelity at most $2^{-n/2+O(n^{2/3})}$

Notation as in `README.md#01-fidelity`. Put $t=\lceil3n^{2/3}\rceil$ and $S_r(V)=\{h\in V:\ r_h(V)\le r\}$.

**Proposition D (low ranks are rare on every subspace).** There is $n_0$ such that for $n\ge n_0$ and a uniform alternating trilinear form $T$ on $\mathbb F_2^n$, the following holds with probability at least $1-2^{-n}$. For every subspace $V$ with $d=\dim V$, and every $r$ with $0\le r\le d-2t$, the set $S_r(V)$ spans a subspace of dimension less than $t$.
*Proof.*
- **Bad event.** Suppose the conclusion fails for some $V$ and $r$. Then there are linearly independent $h_1,\dots,h_t\in S_r(V)$.
- Let $W$ be a complement of $\langle h_1,\dots,h_t\rangle$ in $V$, so $\dim W=d-t$. A restriction cannot raise rank, so each $T(h_i,\cdot,\cdot)|_W$ has rank at most $r=(d-t)-k$ with $k=d-t-r\ge t$.
- **One tuple.** For fixed $V$ and $h_1,\dots,h_t$, Lemmas C and B bound the probability of this by
$$\big(4\cdot2^{-k(k-1)/2}\big)^t\le2^{\,2t-t^2(t-1)/2}.$$
- **Union bound.** There are at most $(n+1)^2$ pairs $(d,r)$, at most $2^{nd}\le2^{n^2}$ subspaces $V$ (count ordered bases), and at most $2^{dt}\le2^{nt}$ tuples in $V$. So the failure probability is at most
$$(n+1)^2\,2^{\,n^2+nt+2t-t^2(t-1)/2}.$$
- **Exponent.** With $t\ge3n^{2/3}$, $t^2(t-1)/2\ge\frac92n^{4/3}(3n^{2/3}-1)=13.5n^2-4.5n^{4/3}$, while $nt+2t\le3n^{5/3}+O(n)$. So the exponent is at most $-12.5n^2+O(n^{5/3})$, and the bound is below $2^{-n}$ for large $n$. $\square$

**Theorem E.** Let $p$ be a cubic whose form $T$ satisfies the event of Proposition D, with $n\ge n_0$. Then every stabilizer state $s$ has $|\langle s,u_p\rangle|^2\le2^{-n/2+t+1}$. Hence
$$F(u_p)\le2^{-n/2+3n^{2/3}+2},\qquad\xi(u_p)\ge2^{\,n/2-3n^{2/3}-2}.$$
In particular, for every $n\ge n_0$, at least a $1-2^{-n}$ fraction of the cubic forms (and any lower-degree part) give such a $p$.
*Proof.*
- Let $s$ have support $A=x_0+V$ with $d=\dim V$. By Lemma A, $|\langle s,u_p\rangle|^2\le2^{-n}\Sigma$ with $\Sigma=\sum_{h\in V}2^{-r_h(V)/2}$.
- **Low-rank $h$.** The $h$ with $r_h(V)\le d-2t$ lie in $S_{d-2t}(V)$ (empty when $d<2t$). By Proposition D this set spans a space of dimension at most $t-1$, so it has at most $2^{t-1}$ elements, each contributing at most $1$.
- **High-rank $h$.** Each other $h$ contributes less than $2^{-(d-2t)/2}$, and there are at most $2^d$ of them, which gives at most $2^{d/2+t}$.
- So $\Sigma\le2^{t-1}+2^{d/2+t}\le2^{d/2+t+1}$, and $|\langle s,u_p\rangle|^2\le2^{-n+d/2+t+1}\le2^{-n/2+t+1}$ because $d\le n$. Also $t\le3n^{2/3}+1$.
- **Extent (NORM-BASED).** If $u_p=\sum_ic_is_i$ with stabilizer states $s_i$, then $1=\langle u_p,u_p\rangle=\sum_ic_i\langle u_p,s_i\rangle\le\sum_i|c_i|\sqrt{F(u_p)}$. So $(\sum|c_i|)^2\ge1/F(u_p)$, and $\xi(u_p)\ge1/F(u_p)$. $\square$

**Remarks.**
- **The exponent $1/2$ is the limit of this method.** Lemma A loses a square root: with $d=n$, the full-rank terms alone give $\Sigma\approx2^{n/2}$. Going beyond $\beta=1/2$ needs a second moment over the quadratic phases, not one Cauchy–Schwarz step.
- **Why the stabilizer Rényi entropy does not give this.**
  - Let $G$ be the stabilizer group of $s$. Then $F=2^{-n}\sum_{P\in G}\pm\langle P\rangle$, and Hölder gives $2^{-n}\sum_{P\in G}\langle P\rangle^4\ge F^4$. So $F\le\Psi_2^{1/4}$.
  - The power $1/4$ cannot be improved in general. For $\psi=\sqrt F\,s+\sqrt{1-F}\,\phi$ with $\phi\perp s$ random and $F\gg2^{-n/4}$, one has $\Psi_2\approx F^4$.
  - So the concentration $M_2\ge n-O(1)$ for random 3-uniform hypergraph states (Chen, Yan, Zhou, arXiv:2308.01886) gives only $F\lesssim2^{-n/4}$, which is $\beta=1/4$, below the CCZ value $0.277$.
- **Literature.**
  - Ben-Eliezer, Hod and Lovett (Comput. Complexity 21, 2012) prove that random degree-$(d+1)$ polynomials have exponentially small correlation with all degree-$d$ polynomials. That is the full-support, real-phase case with an unspecified constant.
  - Theorem E gives the constant $1/2$ (in $F$) and covers every stabilizer state: affine supports and $i$-phases.
  - The method (van der Corput, then a union bound on the ranks of the derivatives) is the standard one.
