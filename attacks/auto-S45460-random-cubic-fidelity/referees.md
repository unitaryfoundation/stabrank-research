# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s45461

## Referee report on S45461

Referee: fresh-context agent (did not write the proof).
Sources checked: card S45461 (Statement), README.md#01-fidelity (Lemmas A, B, C),
README.md#02-theorem (Proposition D, Theorem E), S2301 (definition of extent).

### 1. Setup

- For $\deg p\le3$, $D_aD_bD_cp$ is constant in $x$ and multilinear in $(a,b,c)$; it is symmetric since the $D$'s commute. $D_aD_af=f(x+2a)+2f(x+a)+f(x)=0$ over $\mathbb F_2$, so $T(a,a,b)=0$, and with symmetry $T$ vanishes whenever two arguments agree: alternating. Correct.
- For distinct $i,j,k$, $D_{e_i}D_{e_j}D_{e_k}$ kills every monomial of degree $\le2$ and every cubic monomial $x_ax_bx_c$ with $\{a,b,c\}\ne\{i,j,k\}$, and gives $1$ on $x_ix_jx_k$. So $T(e_i,e_j,e_k)=a_{ijk}$. An alternating trilinear form is determined by these values ($i<j<k$) and any choice of them occurs, so $a\mapsto T$ is a linear bijection, and uniform $a$ gives uniform $T$. The lower-degree part does not enter $T$. Correct.

### 2. Stabilizer normal form

- Dehaene–De Moor (2003; also Van den Nest 2010): up to a global phase, every $n$-qubit stabilizer state is $2^{-d/2}\sum_{x\in A}i^{l(x)}(-1)^{q(x)}|x\rangle$ with $A$ affine of dimension $d$, $l$ linear and $q$ quadratic in an affine parametrization of $A$, $l$ read as an integer in $\{0,1\}$. As functions on $A$, $l$ is affine-linear and $q$ has degree $\le2$, which is what 01 states. The global phase is dropped; it does not change $|\langle s,u_p\rangle|$. Correct and covers all stabilizer states.

### 3. Lemma A

- $\langle s,u_p\rangle=\sum_x\overline{s_x}(u_p)_x=2^{-(n+d)/2}\sum_{x\in A}i^{-l(x)}(-1)^{q(x)+p(x)}$. Matches $g$. Correct.
- $|\sum_Ag|^2=\sum_{x,y\in A}g(y)\overline{g(x)}$, and $y=x+h$ with $h\in V$ ranges over $A$ bijectively. Correct.
- $i$-factor: $g(x+h)\overline{g(x)}$ carries $i^{l(x)-l(x+h)}$. If $l_0(h)=1$ then $l(x+h)=1-l(x)$ as integers, so the factor is $i^{2l(x)-1}=-i(-1)^{l(x)}$. If $l_0(h)=0$ it is $1$. So $c_h(-1)^{\lambda_h}$ with $\lambda_h\in\{0,l\}$ affine, $|c_h|=1$. Correct.
- $Q_h=D_hp+D_hq+\lambda_h$ (restricted to $A$). $D_hq$ is affine because $q$ is quadratic, $\lambda_h$ is affine, and $D_hp$ has degree $\le2$. Second differences on $V$: $D_uD_vQ_h=D_uD_vD_hp=T(h,u,v)$, since affine terms die. Correct.
- Bias: $Q(x+u)+Q(x)=D_uQ(x)$ is affine in $x$ with linear part $x\mapsto D_{x-x_0}D_uQ=B(u,x-x_0)$. Summing $(-1)^{B(u,x-x_0)+\kappa_u}$ over $x\in A$ gives $0$ unless $B(u,\cdot)\equiv0$ on $V$, else $\pm2^d$. So $|\sum|^2\le2^d|\operatorname{rad}B|=2^{2d-\rho}$. Correct.
- Triangle inequality over $h$ then gives $|\sum_Ag|^2\le\sum_h2^{d-r_h(V)/2}$, and multiplying by $2^{-(n+d)}$ gives the lemma. Correct.

### 4. Lemma B

- $\operatorname{rk}B\le e-k$ iff $\dim\operatorname{rad}B\ge k$, so the radical contains some $k$-dimensional $K$. Correct.
- A uniform alternating form is uniform in every basis (change of basis is a bijection on forms), so its coordinates $B(b_i,b_j)$, $i<j$, are independent uniform bits. $K\subseteq\operatorname{rad}B$ iff $B(k_i,k_j)=0$ ($i<j$) and $B(k_i,w_j)=0$: $\binom k2+k(e-k)$ bits. Correct.
- $\binom ek_2=\prod_{i=0}^{k-1}\frac{2^{e-i}-1}{2^{k-i}-1}\le\prod_{i=0}^{k-1}2^{e-k}\frac{2^{k-i}}{2^{k-i}-1}=2^{k(e-k)}\prod_{j=1}^k(1-2^{-j})^{-1}$, and $\prod_{j\ge1}(1-2^{-j})^{-1}\approx3.463<4$. Correct.
- Union bound gives $4\cdot2^{-k(k-1)/2}$. Edge cases $k=0$ (bound $4$, trivial) and $k=e$ (only $K=\mathbb F_2^e$, i.e. $B=0$) are fine. Correct.

### 5. Lemma C

- Restriction to $V$ is linear and onto (extend a basis of $V$; prescribe values on triples inside $V$, set the rest to zero), and the pushforward of the uniform measure under a linear surjection is uniform. Correct.
- In the basis $(h_1,\dots,h_m,w_1,\dots,w_{d-m})$ the coordinates of $T|_V$ are the values on strictly increasing triples of basis vectors, independent uniform bits. The form $T(h_i,\cdot,\cdot)|_W$ is the alternating bilinear form with coordinates $T(h_i,w_j,w_k)$, $j<k$, which is all of its coordinates. The index sets are disjoint across $i$, so the $m$ forms are independent and each uniform. Correct.
- Rank on $V$ at least rank on $W$ (used in D): in a basis of $V$ extending one of $W$, the Gram matrix on $W$ is a principal submatrix of that on $V$, and a submatrix has rank at most that of the matrix. Correct.

### 6. Proposition D

- Range of $r$: $0\le r\le d-2t$ forces $d\ge2t$; for $d<2t$ there is nothing to prove. Then $t\le d$, so $t$ independent $h_i$ can exist in $V$. Correct.
- $\dim W=d-t$, $r_{h_i}(W)\le r_{h_i}(V)\le r$, and $k=d-t-r$ satisfies $t\le k\le d-t=\dim W$ (lower bound from $r\le d-2t$, upper from $r\ge0$). So Lemma B applies with $e=d-t$. Correct.
- One tuple: by Lemma C the $t$ events are independent, each of probability $\le4\cdot2^{-k(k-1)/2}\le4\cdot2^{-t(t-1)/2}$ since $k\ge t\ge1$ and $k(k-1)$ increases. Product $\le2^{2t-t^2(t-1)/2}$. Correct. ($W$ is a fixed function of $(V,h_1,\dots,h_t)$, so the fixed-$W$ computation is legitimate.)
- Counting: subspaces of dimension $d$ are at most the ordered $d$-tuples of vectors, $2^{nd}\le2^{n^2}$; $t$-tuples in $V$ at most $2^{dt}\le2^{nt}$; pairs $(d,r)$ at most $(n+1)^2$. Correct (crude but valid).
- Exponent: using $t\ge3n^{2/3}$ in the cubic term (increasing in $t$) and $t\le3n^{2/3}+1$ in the linear terms, $n^2+nt+2t-t^2(t-1)/2\le n^2+3n^{5/3}+n+6n^{2/3}+2-13.5n^2+4.5n^{4/3}=-12.5n^2+O(n^{5/3})$. With the factor $(n+1)^2=2^{O(\log n)}$ the total is $<2^{-n}$ for large $n$. Correct. (The constant $3$ is far from needed; about $1.3n^{2/3}$ would suffice. Not an error.)
- Each bad configuration $(V,d,r)$ produces a bad tuple counted in the union, so the conclusion holds outside an event of probability $<2^{-n}$, for all $n\ge n_0$. Correct.

### 7. Theorem E

- Low rank ($d\ge2t$): $S_{d-2t}(V)$ spans dimension $\le t-1$ by D (with $r=d-2t$), hence has $\le2^{t-1}$ elements (it contains $h=0$, harmless), each contributing $2^{-r_h/2}\le1$. For $d<2t$ the set is empty since $r_h\ge0>d-2t$. Correct.
- High rank: $r_h>d-2t$ gives $2^{-r_h/2}<2^{-(d-2t)/2}$, and at most $2^d$ such $h$, total $\le2^{d/2+t}$. This is valid also when $d<2t$ (then it is weaker than the trivial $2^d$, but still true). Correct.
- $\Sigma\le2^{t-1}+2^{d/2+t}\le2^{d/2+t+1}$, so $|\langle s,u_p\rangle|^2\le2^{-n+d/2+t+1}\le2^{-n/2+t+1}$ using $d\le n$; with $t\le3n^{2/3}+1$ this is $\le2^{-n/2+3n^{2/3}+2}$. Max over $s$ gives the bound on $F$. Correct.
- Extent: S2301 has $\xi=\Lambda_S^2$, the square of the least $\ell_1$ norm of coefficients over decompositions into stabilizer states. For any decomposition $u_p=\sum c_is_i$, $1=|\langle u_p,u_p\rangle|\le\sum|c_i||\langle u_p,s_i\rangle|\le\sqrt{F}\sum|c_i|$. (02 writes the middle step without absolute values; harmless since the left side is the real number $1$.) So $\xi\ge1/F\ge2^{n/2-3n^{2/3}-2}$. Correct.

### 8. Statement versus proof

- The event of D depends on $T$ only, i.e. on the cubic coefficients only, and Theorem E is deterministic given that event. So the bound holds for every lower-degree part, even one chosen after seeing the cubic part. "Arbitrary" is covered in the strongest sense.
- Probability: D gives failure $<2^{-n}$, so success $\ge1-2^{-n}$ (indeed $>$). "For every $n\ge n_0$" is what D gives. Both bounds of the Statement ($F$ and $\xi$) hold on the same event.
- $F$ is a maximum over $n$-qubit stabilizer states, which all have the normal form of item 2, so Lemma A applies to each.
- The Statement is exactly what is proved. No gap.

### Other remarks (not part of the claim)

- Card Description, Lemma C bullet: "restricted to a complement of $\langle h_i\rangle$" should read "a complement of $\langle h_1,\dots,h_m\rangle$" (as in 01). With a complement of each $\langle h_i\rangle$ separately the forms are not independent. Typo in the Description only; the Statement and proof files are right.
- Remark "limit of this method": for $d=n$, $\Sigma\ge2^n\cdot2^{-n/2}$ since $r_h\le n$, so Lemma A alone cannot beat $2^{-n/2}$. Correct.
- Rényi remark: $|s\rangle\langle s|=2^{-n}\sum_{P\in G}P$ gives $F=2^{-n}\sum_{G}\langle P\rangle_\psi$; power means over $2^n$ terms give $F^4\le2^{-n}\sum_G\langle P\rangle^4\le2^{-n}\sum_{\text{all }P}\langle P\rangle^4=\Psi_2$ (normalization with $\Psi_2=1$ on stabilizer states, $M_2=-\log_2\Psi_2$). Correct. The sharpness example is a heuristic ("$\approx$"): the $G$-terms give about $F^4$, the Haar part about $2^{-n}$ and the cross terms about $F^22^{-n}$, so $\Psi_2\approx F^4$ when $F\gg2^{-n/4}$. Plausible as stated; not checked beyond this and not needed.
- Literature remark: Ben-Eliezer–Hod–Lovett is the right reference for the full-support real-phase case. The comparison with "the CCZ value $0.277$" refers to other cards and was not checked.

### Verdict

Every step of Lemmas A, B, C, Proposition D and Theorem E checks, including the edge cases $d<2t$ and $k\le\dim W$, and the proved statement matches the card's Statement exactly (only a typo in the card's Description, flagged above).

Verdict: Correct
The proof establishes the Statement as written: on an event of probability at least $1-2^{-n}$ depending only on the cubic coefficients, every stabilizer overlap satisfies $|\langle s,u_p\rangle|^2\le2^{-n/2+t+1}\le2^{-n/2+3n^{2/3}+2}$, and $\xi\ge1/F$.
