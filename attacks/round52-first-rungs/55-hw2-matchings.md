# Line 55 (round 52, wave 4): HW$_2$, class decompositions of $D^n_2$ by matchings

Status: DONE. HW$_2$ (S33894) is not reached, in either form, and no $o(n^2)$ construction is found. Proved: $h_2(6)=6$ (S34340); junk cancellation beats every junk-free decomposition, $h_2(n)\le\frac25\binom n2+O(n)$ (S34341, Wilson's theorem cited); a window lemma reducing a term with $\mu$ singly covered pairs to the single-hull cleaning number $\rho(\mu)$, with the dichotomy $|T|\ge\min\{1+\rho(\epsilon n),\frac{2(n-1)}{1+2\epsilon}\}$ (S34342); $\mu-2\le\rho(\mu)\le\mu\lceil\log_2\mu\rceil$, $\rho(3),\rho(4),\rho(5)=1,2,4$ (S34343); the reduction "$\rho(\mu)-2\mu\to\infty$ implies weak HW$_2$" (S34344), with S34345 the smallest open statement. Hull-only decompositions need $2n-O(n^{2/3})$ terms (remark, Section 1.6). Coordinator's sieve question answered in Section 1.7. Ids used S34340–S34345, cards in `cards-55/`; S34346–S34369 unused.

## 0 Inputs read

- Briefs `00-brief-wave4.md`, `00-brief.md`; `README.md`.
- Line 42 in full (`42-junk-charge-third-layer.md`) and `cards-42/` S33894; referee 50 in full and `cards-50/S34190`; `cards-51/S34220`.
- Line 31, Sections 1.3–1.5 and 2 (S33563, Lemma J = S33564, phase rigidity).
- Ledger: [[S0311]] (statement), [[S0030]], [[S0031]] (statements), [[S0373]] (full).
- INDEX not re-searched beyond the searches of lines 31, 42 and referee 50 (Jamison, Hamming, Steiner, parity of junk). The objects introduced here (the single-hull cleaning number $\rho$, Section 1.3) are new to round 52 as far as those searches show.

Notation as in line 42. $\delta_{n,2}=\sum_{|x|=2}|x\rangle$; for a stabilizer state $s$: support $A_s=p_s+V_s$, $d_s=\dim A_s$. Class $\mathcal H$: $V_s$ has no nonzero vector of weight $\le2$; $h_2(n)$ is the least $|T|$, $T\subseteq\mathcal H$, with $\delta_{n,2}\in\operatorname{span}T$ ([[S33892]]). For a class term, $M_s=A_s\cap\Lambda_2$ is a matching ([[S33892]](2)), $\mu_s=|M_s|$, and its hull $H(M)=\{\sum_{p\in Y}p:Y\subseteq M,\ |Y|\text{ odd}\}$. In a decomposition $\delta_{n,2}=\sum_{s\in T}c_ss$ (all $c_s\ne0$), $M^1_s\subseteq M_s$ is the set of pairs covered by $s$ alone, $\mu^1_s=|M^1_s|$, $\sigma_1=\sum_s\mu^1_s$ the number of singly covered pairs. On $\mathbb F_2^\mu$: $O_\mu$, $E_\mu$ odd and even vectors, $P_\mu=\{e_1,\dots,e_\mu\}$ the units, $J_\mu=O_\mu\setminus P_\mu$ (odd weight $\ge3$). $\mu_4=\{\pm1,\pm i\}$.

Two facts used throughout (both standard; proofs in one line).
- (F1) Restricting a stabilizer state to an affine subspace $F$ gives $0$ or a stabilizer state (product of projectors $\frac12(1\pm Z^u)$); composing with an affine injection $\mathbb F_2^k\to F$ keeps the form $\kappa i^{\ell}(-1)^q$ ($\ell$ affine, $\deg q\le2$).
- (F2) Cross-ratio: a stabilizer state $v$ on a 2-flat $\{a,b,c,a+b+c\}$ has $v(a)v(a+b+c)=\pm v(b)v(c)$, since $\ell(a)+\ell(a+b+c)\equiv\ell(b)+\ell(c)\pmod2$ for affine $\ell$, so $i^{\ell}$ contributes $\pm1$, and so does $(-1)^q$. Hence three values fix the fourth up to sign.

## 1 Claims

### 1.1 $h_2(6)=6$ (PROVED, S34340)

**Proposition 1.1.** $h_2(6)=6$.

Proof. Lower bound: [[S34190]]. Upper bound: let $M_1,\dots,M_5$ be a $1$-factorisation of $K_6$, $M_j=\{p_{j1},p_{j2},p_{j3}\}$. Since the three pairs partition $[6]$, $p_{j1}+p_{j2}+p_{j3}=\mathbf 1$, so $H(M_j)=\{p_{j1},p_{j2},p_{j3},\mathbf 1\}$, a 2-flat with direction space $\{0,p_{j1}+p_{j2},p_{j1}+p_{j3},p_{j2}+p_{j3}\}$, all nonzero vectors of weight $4$: a class flat. The state $t_j=|p_{j1}\rangle+|p_{j2}\rangle+|p_{j3}\rangle+|\mathbf 1\rangle$ is a stabilizer state (in affine coordinates of the flat it is $|{+}{+}\rangle$ up to scale). Every pair lies in exactly one $M_j$, and $\mathbf 1$ lies in all five hulls, so
$$\delta_{6,2}=\sum_{j=1}^5t_j-5\,|\mathbf 1\rangle,$$
six class states ($|\mathbf 1\rangle$ has $V=\{0\}$). $\square$

Remarks. (i) The five $t_j$ are unit terms and $|\mathbf 1\rangle$ is free; the only junk point $\mathbf 1$ lies in the free support, where [[S33890]] imposes nothing (its multiplicity is $6$). (ii) Replacing $t_j$ by $|p_{j1}\rangle+|p_{j2}\rangle+|p_{j3}\rangle-|\mathbf 1\rangle$ (the state $CZ|{+}{+}\rangle$) changes the last coefficient to $-\sum_j\epsilon_j$, which is odd, never $0$: one point cleaner is always needed, in line with the top-coefficient remark of referee 50 ($\binom62$ odd). (iii) The construction does not extend to $n\equiv2\pmod4$, $n\ge10$: the hulls of a perfect matching then also carry junk on $L_6,\dots,L_{n-4}$ (Section 2, item 4).

### 1.2 Junk cancellation beats every junk-free decomposition by a constant factor (PROVED, S34341)

**Lemma 1.2 (clique subadditivity).** If the edge set of $K_n$ is the disjoint union of the edge sets of cliques on vertex sets $B_1,\dots,B_k$, then $h_2(n)\le\sum_jh_2(|B_j|)$. Also $h_2(n)\le h_2(n+1)$.

Proof. Let $F_B=\{x:\mathrm{supp}(x)\subseteq B\}$. A class decomposition of $\delta_{B,2}$ on the qubits $B$, tensored with $|0\rangle$ on $[n]\setminus B$, is a family of class states on $n$ qubits (direction spaces are unchanged, padded with zeros, weights unchanged) whose combination is the function $\delta_{B,2}$ supported in $F_B$. Summing over $j$ gives $\sum_j\delta_{B_j,2}=\delta_{n,2}$, since every pair lies in exactly one $B_j$. No interaction between blocks needs checking: each block decomposition is an exact identity. Monotonicity: restrict a class decomposition of $\delta_{n+1,2}$ to $x_{n+1}=0$ (the slice of a class state is $0$ or a class state, [[S33892]](1) with the roles of the slices exchanged). $\square$

**Theorem 1.2.** (a) $h_2(31)\le186=\frac25\binom{31}2$ (lines of the projective plane $PG(2,5)$ are $31$ blocks of size $6$). (b) Whenever a Steiner system $S(2,6,n)$ exists, $h_2(n)\le\frac25\binom n2$. (c) By Wilson's existence theorem (classical, cited, not reproved here: $S(2,6,n)$ exists for all large $n\equiv1,6\pmod{15}$) and monotonicity, $h_2(n)\le\frac25\binom n2+O(n)$ for all $n$. Every decomposition of $\delta_{n,2}$ by junk-free class states needs $\ge\frac12\binom n2$ terms, since a junk-free class state covers $\le2$ pairs ([[S33894]], Description).

Proof. Lemma 1.2 with $h_2(6)=6$ (Proposition 1.1) and $\binom62=15$; in (c) the next admissible $n'\ge n$ has $n'-n\le10$, and $\frac25\binom{n'}2-\frac25\binom n2=O(n)$. $\square$

So the class does allow profitable junk cancellation: the ratio $h_2(n)/\binom n2$ drops from $\frac12$ (junk-free, and the referee-50 bound $(n-1)\lceil n/4\rceil$) to $\le\frac25$. More generally $\limsup_nh_2(n)/\binom n2\le h_2(r)/\binom r2$ for every $r$ (Wilson for $S(2,r,n)$), so a single good finite decomposition improves the constant for all $n$, and $o(n^2)$ holds iff $\inf_rh_2(r)/\binom r2=0$. I found no $r$ with ratio below $\frac25$; lower bounds give only $h_2(r)/\binom r2\ge\frac{2}{r-1}$.

### 1.3 The single-hull window and the cleaning number $\rho$ (PROVED, S34342)

**Definition.** For $\mu\ge1$ and a graph $G$ on $[\mu]$ put $\phi_G=(-1)^{e_G(y)}\mathbf 1_{O_\mu}$ ($e_G(y)$ = number of edges of $G$ inside $\mathrm{supp}\,y$). A *cleaner* is a stabilizer state on $\mathbb F_2^\mu$ whose support avoids $P_\mu$ and whose direction space has no vector of weight $1$. $\rho(\mu,G)$ is the least $r$ such that $\phi_G\mathbf 1_{J_\mu}$ is a linear combination of $r$ cleaners; $\rho(\mu)=\min_G\rho(\mu,G)$ and $\bar\rho(\mu)=\max_G\rho(\mu,G)$.

Since $\phi_G\mathbf 1_{J_\mu}$ is supported on $O_\mu$, applying $\frac12(1-Z^{\mathbf 1})$ to every cleaner keeps a valid combination; so WLOG cleaners are supported in $O_\mu$, and then their directions are even, so the weight condition is automatic. In words: $\rho(\mu,G)$ is the cost of cleaning the junk of one full hull of $\mu$ pairs with phase graph $G$ by terms that touch none of its pairs.

**Lemma 1.3 (window).** Let $\delta_{n,2}=\sum_{s\in T}c_ss$ with $T\subseteq\mathcal H$, all $c_s\ne0$. Let $s\in T$ and $M=\{p_1,\dots,p_\mu\}\subseteq M^1_s$. Then at least $\rho(\mu)$ terms of $T\setminus\{s\}$ meet $\operatorname{span}(M)$. In particular $|T|\ge1+\rho(\mu^1_s)$ for every $s\in T$.

Proof. The pairs are disjoint, so $\iota(y)=\sum_jy_jp_j$ is a linear injection $\mathbb F_2^\mu\to\mathbb F_2^n$ with $|\iota(y)|=2|y|$; pull every function back along $\iota$ (F1). The target becomes $\delta_{n,2}\circ\iota=\mathbf 1_{P_\mu}$.
- The term $s$. $\iota^{-1}(A_s)$ is a flat containing $P_\mu$, hence $O_\mu$. If it contained an even vector it would be all of $\mathbb F_2^\mu$, so $0,e_1\in\iota^{-1}(A_s)$ and $p_1\in V_s$, of weight $2$: impossible. So $\iota^{-1}(A_s)=O_\mu$. Each $p_j$ is covered by $s$ alone, so $c_ss(p_j)=1$. Write $c_ss\circ\iota=\kappa i^{L}(-1)^{Q}$ on $O_\mu$ with $L=\beta+\sum\alpha_jy_j$, $Q=\gamma+\sum\gamma_jy_j+\sum_{j<k}g_{jk}y_jy_k$ (values mod $2$). If $\alpha_j\ne\alpha_k$, the values at $e_j,e_k$ would be $\pm\kappa$ and $\pm i\kappa$, not both $1$; so all $\alpha_j$ are equal and $L\equiv\beta+\alpha$ on odd vectors. Then $\kappa'(-1)^{\gamma_j}=1$ for all $j$, so the $\gamma_j$ are equal and the linear part of $Q$ is constant on $O_\mu$. Hence $c_ss\circ\iota=\phi_G$ with $G=\{jk:g_{jk}=1\}$.
- The other terms. For $s'\ne s$, $s'\circ\iota$ is $0$ or a stabilizer state; its support avoids $P_\mu$ ($p_j\in M^1_s$), and a direction $v$ has $|\iota(v)|=2|v|\ge3$, so $|v|\ge2$: a cleaner.

Hence $\sum_{s'\ne s}c_{s'}\,s'\circ\iota=\mathbf 1_{P_\mu}-\phi_G=-\phi_G\mathbf 1_{J_\mu}$, a combination of the cleaners $s'\circ\iota\ne0$, i.e. of the terms meeting $\operatorname{span}(M)$; there are at least $\rho(\mu,G)\ge\rho(\mu)$ of them. The last sentence takes $M=M^1_s$ and uses monotonicity (Lemma 1.4(a)). $\square$

The window target $-\phi_G\mathbf 1_{J_\mu}$ lives on $\iota(J_\mu)\subseteq L_6\cup L_{10}\cup\cdots$; Section 1.7 relates this to the coordinator's sieve remark.

**Corollary 1.3 (dichotomy).** For every class decomposition $T$ of $\delta_{n,2}$, with $m=\max_s\mu^1_s$:
$$m\ \ge\ \frac{n(n-1)}{|T|}-\frac n2,\qquad |T|\ \ge\ 1+\rho(m),\qquad |T|\ \ge\ \min\Big\{1+\rho(\lceil\epsilon n\rceil),\ \frac{2(n-1)}{1+2\epsilon}\Big\}\ \ (\epsilon>0).$$

Proof. Every pair is covered once or at least twice, so $|T|\lfloor\frac n2\rfloor\ge\sum_s\mu_s\ge\sigma_1+2(\binom n2-\sigma_1)=n(n-1)-\sigma_1$, and $\sigma_1\le|T|m$; this gives the first inequality, and the second is Lemma 1.3. If $m<\epsilon n$ the first gives $|T|(\frac12+\epsilon)n>n(n-1)$; otherwise $m\ge\lceil\epsilon n\rceil$ and Lemma 1.4(a) applies. $\square$

### 1.4 What is known about $\rho$ (PROVED, S34343)

**Lemma 1.4.** (a) $\rho(\mu+1,G)\ge\rho(\mu,G-(\mu+1))$; hence $\rho$ and $\bar\rho$ are non-decreasing.
(b) $\rho(\mu,G)\ge\mu-2$ for $\mu\ge2$.
(c) For every $G$: $\rho(1,G)=\rho(2,G)=0$, $\rho(3,G)=1$, $\rho(4,G)=2$, $\rho(5,G)=4$.
(d) $\bar\rho(\nu_1+\nu_2)\le\bar\rho(\nu_1)+\bar\rho(\nu_2)+\nu_1+\nu_2-2$; hence $\bar\rho(\mu)\le\mu\lceil\log_2\mu\rceil$, and $\bar\rho(6)\le6$, $\bar\rho(8)\le10$.

Proof. (a) Restrict a combination for $(\mu+1,G)$ to $y_{\mu+1}=0$: cleaners restrict to cleaners or $0$ (F1), $\phi_G$ restricts to $\phi_{G-(\mu+1)}$ and $J_{\mu+1}$ to $J_\mu$.

(b) Add $\phi_G$ to a combination: $\mathbf 1_{P_\mu}=\phi_G-\sum_\tau c_\tau\tau$. Take the window $F=\{y\in O_\mu:y_a=1\}$, of dimension $\mu-2$; $\mathbf 1_{P_\mu}|_F=\delta_{e_a}$, only $\phi_G$ covers $e_a$, and $A_{\phi_G}\cap F=F$. Lemma J ([[S33564]]) gives at least $\mu-2$ cleaners meeting $F$.

(c) WLOG cleaners lie in $O_\mu$. A flat $B\subseteq O_\mu$ avoiding $P_\mu$ has codimension $\ge2$ in $O_\mu$: a hyperplane $\{\lambda=1\}$ of $O_\mu$ containing no unit would leave all units in $\{\lambda=0\}$, whose affine hull would then contain $O_\mu$. So $|B|\le2^{\mu-3}$, and every point of $J_\mu$ must lie in some cleaner (the target is $\pm1$ there). $\mu\le2$: $J_\mu=\emptyset$. $\mu=3$: $J_3=\{111\}$, one point. $\mu=4$: $|J_4|=4$, cleaners have $\le2$ points, so $\ge2$; and $\{1110,1101\}$, $\{1011,0111\}$ (directions of weight $2$) with the restrictions of $\phi_G$ work. $\mu=5$: $|J_5|=11$, cleaners have $\le4$ points. Three cleaners would need sizes $4,4,4$ with exactly one point $x$ in two of them, say $\tau_1,\tau_2$, and all other points private. On its three private points $c_1\tau_1=-\phi_G$; both $c_1\tau_1$ and $-\phi_G$ restricted to the 2-flat $B_1$ are stabilizer states, so by (F2) $c_1\tau_1(x)=\pm(-\phi_G(x))$, and likewise $c_2\tau_2(x)$. Their sum is $0$ or $\mp2\phi_G(x)$, never $-\phi_G(x)$. So $\rho(5,G)\ge4$. Four suffice, writing points as supports: $\{123,124,125,12345\}=\{y_1=y_2=1,\ \pi_{345}=1\}$, $\{135,145,235,245\}=\{y_5=1,\ \pi_{12}=1,\ \pi_{34}=1\}$, $\{134,234\}$, $\{345\}$ partition $J_5$, all avoid units, and each carries the restriction of $-\phi_G$ ($\pi_X$ = parity of $y$ on $X$).

(d) Split $[\mu]=L\sqcup R$, $|L|=\nu_1$, $|R|=\nu_2$. Then
$$J_\mu=\big[O_L\times(E_R\setminus0)\big]\sqcup\big[J_L\times\{0\}\big]\sqcup\big[(E_L\setminus0)\times O_R\big]\sqcup\big[\{0\}\times J_R\big].$$
(An odd vector has exactly one odd half; if the even half is $0$ the odd half has weight $\ge3$.) Partition $E_R\setminus0$ ($\dim E_R=\nu_2-1$) into $\nu_2-1$ flats avoiding $0$ (a chain $\{\lambda_1=1\}$, $\{\lambda_1=0,\lambda_2=1\}$, … for a basis $\lambda$ of $E_R^*$). Each $O_L\times F$ is a flat avoiding all units (units have $y_L=0$ or $y_R=0$) with nonzero directions $(u,v)$, $u\in E_L$, $v\in E_R$, of weight $\ge2$. Carry the restriction of $\phi_G$ on each piece; on $J_L\times\{0\}$ use an optimal combination for $(\nu_1,G[L])$, embedded by $y_L\mapsto(y_L,0)$ (embedding keeps unit-avoidance and weights), and similarly for $R$. Count: $(\nu_2-1)+(\nu_1-1)+\bar\rho(\nu_1)+\bar\rho(\nu_2)$. The bound $\mu\lceil\log_2\mu\rceil$ follows by induction with $\nu_1=\lfloor\mu/2\rfloor$, $\nu_2=\lceil\mu/2\rceil$ (both have $\lceil\log_2\nu_i\rceil\le\lceil\log_2\mu\rceil-1$ for $\mu\ge2$); $\bar\rho(6)\le2\bar\rho(3)+4$, $\bar\rho(8)\le2\bar\rho(4)+6$. $\square$

So $\mu-2\le\rho(\mu)\le\bar\rho(\mu)\le\mu\lceil\log_2\mu\rceil$, with $\rho(5)=4$ already above the Jamison count: the excess comes from exact cancellation (F2), not from covering.

Covering alone is linear (PROVED, remark). Let $\kappa(\mu)$ be the least number of flats avoiding $P_\mu$ whose union contains $J_\mu$; then $\mu-2\le\kappa(\mu)\le\rho(\mu,G)$ (the lower bound is the covering step inside Lemma J), and $\kappa(\mu)\le3\mu$ for large $\mu$: the 3-partition flats $B_{XYZ}=\{\pi_X=\pi_Y=\pi_Z=1\}$ ($X\sqcup Y\sqcup Z=[\mu]$, $\pi_X$ the parity on $X$) avoid all units, and for a uniformly random colouring a fixed $y\in J_\mu$ of weight $w$ lies in $B_{XYZ}$ with probability $\frac14(1-3^{1-w})\ge\frac29$ (character count: $\#\{$colourings with three odd classes$\}=\frac{3^w-3}4$ for odd $w$), so $r\ge\mu\ln2/\ln\frac97$ random ones cover $J_\mu$. A 3-partition flat contains $|X||Y||Z|$ points of weight $3$, up to $\frac29$ of all of them; this is the cleaner that defeats every counting argument (Section 2).

### 1.5 Reduction: weak HW$_2$ from one hull (PROVED, S34344; open statement S34345)

**Theorem 1.5.** (a) If $\rho(\mu)-2\mu\to\infty$, then $h_2(n)-n\to\infty$ (the weak form of [[S33894]]), hence $h_3(n)-n\to\infty$ ([[S33892]](1)).
(b) If $\rho(\mu)\ge(2+\delta)\mu$ for all $\mu\ge\mu_0$, with $0<\delta\le1$, then $h_2(n)\ge(1+\frac\delta8)(n-1)$ for all large $n$, hence $h_3(n)\ge(1+\frac\delta8)(n-2)$.

Proof. (a) Fix $c\ge0$ and suppose $|T|\le n+c$. Corollary 1.3: $m\ge\frac{n(n-1)}{n+c}-\frac n2\ge n-1-c-\frac n2$ (because $(n-1-c)(n+c)=n^2-n-c-c^2\le n(n-1)$), so $m\ge\lceil\frac n2\rceil-c-1$ and $|T|\ge1+\rho(\lceil\frac n2\rceil-c-1)$. Choose $\mu_0$ with $\rho(\mu)\ge2\mu+3c+4$ for $\mu\ge\mu_0$; for $n\ge2(\mu_0+c+1)$ this gives $|T|\ge1+2\lceil\frac n2\rceil-2c-2+3c+4\ge n+c+3$, a contradiction. So $h_2(n)>n+c$ for all large $n$, for every $c$.
(b) Corollary 1.3 with $\epsilon=\frac12-\frac\delta8$: the first branch gives $\ge(2+\delta)(\frac12-\frac\delta8)n=(1+\frac\delta4-\frac{\delta^2}8)n\ge(1+\frac\delta8)n$, the second $\frac{2(n-1)}{2-\delta/4}\ge(1+\frac\delta8)(n-1)$. Layer 3: $h_3(n)\ge h_2(n-1)$. $\square$

**S34345 (OPEN).** $\rho(\mu)-2\mu\to\infty$; equivalently, for every $G$, cleaning the junk of one full hull of $\mu$ singly covered pairs, by stabilizer states touching none of its pairs, costs $2\mu+\omega(1)$ terms.

Why this is the right size. The statement concerns one hull, has no $n$, and its target is explicit ($\pm1$ on odd weights $\ge3$, signs from one graph). What is known: $\rho(\mu)\ge\mu-2$, $\rho(5)=4$, $\bar\rho(\mu)\le\mu\lceil\log_2\mu\rceil$ (so the statement is not refuted by the only construction I have; $\bar\rho(32)\le 98>64$). If the truth is $\Theta(\mu\log\mu)$, as the doubling construction suggests, then (a) and (b) both hold. The constant $2$ is forced by the second branch of Corollary 1.3 (decompositions in which most pairs are covered twice need $\approx2n$ terms anyway), so (a) is the exact threshold this route can use. A purely $\mathbb F_2$ sufficient condition is $\kappa(\mu)-2\mu\to\infty$ (covering, no phases), but $\kappa\le3\mu$, so it would need the constant between $2$ and $3$; I did not pursue it.

What the reduction does not give. The strong form of HW$_2$: even $\rho(\mu)\ge\mu^{1+\epsilon}$ yields only $h_2(n)\ge(2-o(1))n$ through Corollary 1.3, because the second branch (no term with $\epsilon n$ singly covered pairs) is handled by covering alone. A strong form needs a window lemma for pairs covered up to $k$ times, where the window term is no longer $\mu_4$-normalised and the other terms may also cover units (they can then be pair terms, which makes the window problem as cheap as $\chi(W_\mu)=\lceil\mu/2\rceil$).

### 1.6 Hull-only decompositions: the mechanism works when cleaners are hulls (PROVED, remark)

Call a class decomposition *hull-only* if every term has $A_s=H(M_s)$ with $\mu_s\ge1$; let $h^H(n)$ be the least size. (It excludes point cleaners such as $|\mathbf 1\rangle$ in Proposition 1.1, so $h^H\ge h_2$ and it is only a test model.)

**Proposition 1.6.** In a hull-only decomposition, the window of Lemma 1.3 with $M=M^1_s$, $\mu=\mu^1_s\ge3$, needs at least $\binom\mu3/\lfloor\mu/3\rfloor\ge\frac{(\mu-1)(\mu-2)}2$ cleaners. Hence $h^H(n)\ge2n-O(n^{2/3})$.

Proof. A weight-3 point $y=e_a+e_b+e_c$ of $J_\mu$ is $\iota(y)=\mathbf 1_U$ with $U=p_a\cup p_b\cup p_c$, $|U|=6$, and it must lie in some cleaner, since $\phi_G(y)\ne0$ and the target is $0$. $\mathbf 1_U\in H(M_{s'})$ iff $M_{s'}$ contains a perfect matching of $U$; its three pairs differ from $p_a,p_b,p_c$ (those are covered by $s$ alone), so $M[U]\cup M_{s'}[U]$ is 2-regular on $6$ vertices without repeated edges: an alternating $6$-cycle, closed under both partner maps. Two such $6$-sets for the same $s'$ that meet coincide (the alternating cycle through a common vertex is determined, both matchings being matchings), so one cleaner contains at most $\lfloor2\mu/6\rfloor$ weight-3 points of $J_\mu$. For the bound on $h^H$: Corollary 1.3 holds verbatim with $1+\frac{(m-1)(m-2)}2$ in place of $1+\rho(m)$; take $\epsilon=n^{-1/3}$. $\square$

So in the hull-only model the window charge is quadratic in $\mu$, and the reduction of Theorem 1.5 runs with room to spare. In the full class the same weight-3 points can be cleaned by a 3-partition flat ($\frac29$ of them at once), and that is the whole difference.

### 1.7 The coordinator's question: junk on $L_6\cup L_{10}\cup\cdots$ (PROVED parts as labelled)

The note: outside the class, $\mathbf 1_{\{|x|\equiv2\ (4)\}}=\frac12\big(\mathbf 1_{E_n}-i^{|x|}\mathbf 1_{E_n}\big)$ is a two-term sieve agreeing with $\delta_{n,2}$ off $L_6\cup L_{10}\cup\cdots$. Answers.
1. (PROVED) The sieve pair is not in the class (both terms have support $E_n$, whose directions include all weight-2 vectors), and no class state contains more than $\lfloor n/2\rfloor$ pairs. But every class term is a *local* sieve: on its own window $\operatorname{span}(M)$, $M\subseteq M_s$, it equals $\phi_G$, which agrees with the target off $\iota(J_\mu)\subseteq L_6\cup L_{10}\cup\cdots$, and its hull carries exactly $\binom{\mu_s}{2j+1}$ junk points on $L_{4j+2}$, $j\ge1$ ($2^{\mu_s-1}-\mu_s$ in all). This is the layer-2 analog of S34131 (line 47), with the face replaced by the hull.
2. (PROVED) Yes, this junk carries a usable charge, and it is exactly $\rho$: by Lemma 1.3 the hull junk on $L_6\cup L_{10}\cup\cdots$ of a term with $\mu$ singly covered pairs must be cleaned by $\ge\rho(\mu)\ge\mu-2$ other terms, none touching its pairs; $\rho(5)=4$ shows the charge sees exact cancellation; and Theorem 1.5 says growth $\rho(\mu)-2\mu\to\infty$ is all that weak HW$_2$ needs.
3. (PROVED) Junk on $L_4\cup L_8\cup\cdots$ carries no charge in these windows: the window term has none ($\iota^{-1}(A_s)=O_\mu$), and cleaners may be projected to $O_\mu$ (Section 1.3). Junk of $A_s$ off its hull can sit on any layer (the cosets $A_v$ of the layer-2 barrier have junk on every even layer), and nothing forces it onto $L_{4j+2}$.
4. (SKETCH) The charge from point 2 is a single-term charge; summed over terms it gives nothing beyond $\max_s$, because one cleaner can serve many windows (a 3-partition flat of one hull can lie in a class flat that meets other hulls). I did not find a summed version.

## 2 Obstruction

HW$_2$ is not reached, in either form. What stands (labels per item):

1. (SKETCH, heuristic counts) Every lower bound I could make from windows is linear. A window $\operatorname{span}(M)$ forces $\chi(W_{|M|})=\lceil|M|/2\rceil$ terms to meet it, while a class term meets a random window of size $\mu$ with probability $O(\mu/n)$ (it has $\le\frac n2$ pairs, and points of weight $2t$ in a window of $\mu$ pairs are rarer by $(\mu/n)^t$); the two scale alike. The same holds for subcube restrictions: a class decomposition of $\delta_{n,2}$ restricted to $\{x_{R^c}=0\}$ keeps a term with probability $\gtrsim\mu_s(r/n)^2$, matched by the $r^2$-sized restricted target only if $h_2$ is already quadratic. Amplification must come from inside one window, which is what $\rho$ measures.
2. (PROVED) Inside one window, covering is linear: $\kappa(\mu)\le3\mu$ (3-partition flats), and Lemma J is a covering bound. Exact cancellation gives more at $\mu=5$ ((F2): a stabilizer state on a 2-flat is fixed up to sign by three values, so two unit-normalised cleaners cannot share one point), but I have no general form of this beyond $\mu=5$. The doubling construction ($\bar\rho\le\mu\lceil\log_2\mu\rceil$) partitions $J_\mu$ into flats; its log factor comes from the Jamison chains in each half, and I could not show chains are necessary.
3. (PROVED) The threshold $2\mu$ in S34345 is intrinsic to the route: decompositions where every pair is covered twice cost $\approx2n$ by covering, and Lemma 1.3 needs singly covered pairs. The strong form would need a window lemma for $k$-fold covered pairs (Section 1.5), where the unit normalisation is lost.
4. (PROVED) No $o(n^2)$ construction: the best is $\frac25\binom n2+O(n)$ (Theorem 1.2), from blocks of size $6$ whose hull junk is a single shared point. For $n\equiv2\pmod4$, $n\ge10$, the hulls of a perfect matching carry junk on $L_6,\dots,L_{n-4}$, and for $n=10$ a $1$-factorisation cannot clean its $L_6$ junk internally: each 4-set $Q$ would need an even number of monochromatic perfect matchings, while two colour classes of a $1$-factorisation of $K_{10}$ form at most one alternating 4-cycle, so the $\binom52=10$ pairs of edges of one colour cannot all lie in such cycles with only $8$ other colours. By Lemma 1.2 any single $r$ with $h_2(r)<\frac25\binom r2$ would lower the constant for all large $n$ (via Wilson's theorem).
5. No 2-adic or valuation arguments; no NORM-BASED arguments; no computation. Wilson's existence theorem is cited, not proved, and only (c) of Theorem 1.2 and the remark after it use it.

Smallest precise open statements:
- **S34345:** $\rho(\mu)-2\mu\to\infty$. It implies weak HW$_2$ and $h_3(n)-n\to\infty$ (S34344); with a linear gain $(2+\delta)\mu$ it gives $h_2(n)\ge(1+\frac\delta8)(n-1)$. It is a statement about one hull of $\mu$ pairs in $\mathbb F_2^\mu$, with known values $\rho(3),\rho(4),\rho(5)=1,2,4$.
- (not carded) $\kappa(\mu)-2\mu\to\infty$ for the covering number of $J_\mu$ by flats avoiding the units: phase-free and sufficient, but possibly false ($\kappa\le3\mu$).
- (not carded) $\inf_rh_2(r)/\binom r2=0$, equivalent to $h_2(n)=o(n^2)$ via Lemma 1.2 and Wilson; deciding it either way needs either a cleaner family sharing junk across many hulls or a summed window charge (Section 1.7, item 4).

## Hand-back

HW$_2$ (S33894) not reached, weak or strong; no $o(n^2)$ class decomposition found. No 2-adic, NORM-BASED or computational arguments; Wilson's existence theorem for $S(2,6,n)$ is cited (used only for the asymptotic upper bound). Cards in `cards-55/`, ids S34340–S34345 (S34346–S34369 unused).
- PROVED (S34340) $h_2(6)=6$: five perfect-matching hulls $\{p_1,p_2,p_3,\mathbf 1\}$ of a $1$-factorisation of $K_6$ plus the point cleaner $-5|\mathbf 1\rangle$; lower bound S34190.
- PROVED (S34341) $h_2$ is subadditive over clique decompositions of $K_n$ and monotone; hence $h_2(31)\le186$ (PG$(2,5)$), $h_2(n)\le\frac25\binom n2$ when $S(2,6,n)$ exists, and $h_2(n)\le\frac25\binom n2+O(n)$ for all $n$ (Wilson). Junk-free decompositions need $\ge\frac12\binom n2$, so exact junk cancellation does pay in the class. $o(n^2)$ holds iff $\inf_rh_2(r)/\binom r2=0$.
- PROVED (S34342, window lemma) If $s$ has $\mu$ pairs covered by $s$ alone, restricting to the span of those pairs turns $s$ into $\phi_G=(-1)^{e_G}\mathbf 1_{O_\mu}$ and every other term into a stabilizer state avoiding the $\mu$ units, so $|T|\ge1+\rho(\mu)$, where $\rho(\mu)$ is the least number of unit-avoiding stabilizer states spanning $\phi_G\mathbf 1_{\{\text{odd weight}\ge3\}}$ (one hull, no $n$). With covering: $|T|\ge\min\{1+\rho(\lceil\epsilon n\rceil),2(n-1)/(1+2\epsilon)\}$.
- PROVED (S34343) $\rho$ is monotone; $\rho(\mu)\ge\mu-2$ (Lemma J); $\rho(3),\rho(4),\rho(5)=1,2,4$ for every $G$ ($\rho(5)=4$ by the 2-flat cross-ratio, an exact-cancellation effect); $\bar\rho(\nu_1+\nu_2)\le\bar\rho(\nu_1)+\bar\rho(\nu_2)+\nu_1+\nu_2-2$, so $\rho\le\mu\lceil\log_2\mu\rceil$. Covering alone is linear ($\le3\mu$, random 3-partition flats $\{\pi_X=\pi_Y=\pi_Z=1\}$), and these flats are what defeats counting.
- PROVED reduction (S34344): $\rho(\mu)-2\mu\to\infty$ implies $h_2(n)-n\to\infty$ and $h_3(n)-n\to\infty$; $\rho(\mu)\ge(2+\delta)\mu$ implies $h_2(n)\ge(1+\frac\delta8)(n-1)$. The constant $2$ is the exact threshold of this route.
- OPEN (S34345, smallest statement) $\rho(\mu)-2\mu\to\infty$. Consistent with everything known ($\mu-2\le\rho\le\mu\log_2\mu$). Even superlinear $\rho$ gives only $h_2\ge(2-o(1))n$ here; the strong form needs a window lemma for doubly covered pairs.
- PROVED (remark, Section 1.6) in hull-only decompositions the window charge is quadratic ($\ge(\mu-1)(\mu-2)/2$, via alternating 6-cycles), so $h^H(n)\ge2n-O(n^{2/3})$. The full class differs only by unit-avoiding flats such as 3-partition flats.
- Coordinator (sieve on $L_6\cup L_{10}\cup\cdots$): class terms are local sieves, with hull junk exactly on $L_{4j+2}$, $j\ge1$ ($\binom{\mu}{2j+1}$ points). That junk carries a usable charge, and the charge is $\rho$. Junk on $L_{4j}$ carries none in these windows. The charge is per term; I found no summed version (Section 1.7).
- No bearing on W$_\epsilon$ (S34220): the route stops at weak HW$_2$.
- File: `attacks/round52-first-rungs/55-hw2-matchings.md`.
