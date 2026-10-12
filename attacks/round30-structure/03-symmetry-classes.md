# Route 03: symmetry classes of the top valuation class

Status: DONE 2026-10-10 (route 03, round 30). The brief's lemma (one polynomial-orbit piece in the top class) is useless even if true (S1670); the useful form, joint Young symmetry of the top class, caps the top span and forces near-dimension rank (S1667, S1668, S1669: $E_0=2$), and its positive form is goal-strength (S1662, S1671). Also proved: junta exclusion (S1666), symmetric-state structure (S1664), orbit = defect (S1665). Cards S1660 to S1671 in `cards-03/`; hand-back in Section 8.

## 1. Setup and the S_n action

Notation of S0100, S0164: $t=\mathbf 1_{\Lambda_k}$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, a decomposition $D$ is a finite set of summands $b_ls_l$ ($s_l=\tau_l\mathbf 1_{A_l}$ $\mu_4$-normalised, $b_l\in\mathbb Q(i)^\times$). $W=W(D)=\{l:v(b_l)<0\}$ is the top class $W_{e-1}$ (all negative pieces), $V_W$ its span, $V=V(D)$ the span of all pieces. $\pi\in S_n$ acts by $P_\pi f(x)=f(\pi^{-1}x)$, a Clifford unitary (it maps $\mu_4$-normalised stabilizer states to such, flats to flats, preserves $R^{2^n}$).

**Lemma 1.1 (equivariance). Proved.** If $P_\pi t=t$ then $\pi D=\{b_lP_\pi s_l\}$ is a decomposition of $t$ with the same coefficients; it is rank-attaining iff $D$ is; $J_j(\pi D)=J_j(D)$ as index sets, carries $c_j(\pi D)=P_\pi c_j(D)$, $V_{W_j}(\pi D)=P_\pi V_{W_j}(D)$, $L_S(P_\pi V)=P_\pi L_S(V)$, $L_{P_\pi V}=P_\pi L_V$, so elementary divisors, $a_{\max}$, $e^{\min}(\cdot,t)$ agree. *Proof.* $P_\pi$ is an $R$-linear isometry of $R^{2^n}$ permuting $\Sigma$. $\square$

Let $G_D=\{\pi:\pi D=D\}$ (setwise, on summands). A summand determines $v(b_l)$ (the $\mu_4$-normalisation fixes $b_l$ up to a unit), so $G_D$ permutes each class $J_j$.

**Lemma 1.2 (orbit bound). Proved.** For $l\in J_j$: $|S_n\cdot[s_l]|\le|S_n:G_D|\cdot|J_j|$, and $|S_n:G_D|$ is the number of distinct decompositions in the orbit of $D$. *Proof.* $G_{[s_l]}\supseteq\mathrm{Stab}_{G_D}(l)$, which has index $\le|J_j|$ in $G_D$. $\square$

**Corollary 1.3 (unique optima are symmetric). Proved.** If $t$ is $S_n$-invariant, $n\ge5$, and $t$ has exactly one rank-attaining decomposition with $\chi(t)<n$ terms, then every piece is a symmetric function $s(x)=F(|x|)$ (one of the 18 symmetric rays of round 15). *Proof.* $G_D=S_n$, so each ray has orbit $\le\chi<n$; for $n\ge5$ the only subgroups of index $<n$ are $A_n,S_n$ (classical; Dixon-Mortimer Thm 5.2A). So $P_\pi s=\lambda(\pi)s$ on $A_n$ with $\lambda$ a character, trivial since $A_n$ is perfect; $A_n$ is transitive on every weight class for $n\ge3$. $\square$

Applies to $D^5_2,D^6_2,D^7_3,D^8_4$ (S0371): their optima are $\frac12(\mathbf 1_P\pm\rho(-1)^{\sigma_2}\mathbf 1_P)$ (S1160 sieve pair on a parity coset $P$) plus a point or GHZ term. Checked in Section 6.1.


## 2. Orbit sizes of top-class flats: symmetry defect, local and global pieces

**Definition 2.0.** For $\Omega\subseteq[n]$, $\Delta=[n]\setminus\Omega$, a function is $\Omega$-symmetric if it is invariant under $\mathrm{Sym}(\Omega)$. The transpositions fixing the ray $[s]$ generate a Young subgroup (components of the transposition graph); its largest block is $\Omega(s)$ and the defect is $\delta(s)=n-|\Omega(s)|$. For $|\Omega|\ge3$ ray-invariance equals function-invariance (a sign character would kill $s$ at every $x$, since three coordinates of $\Omega$ always contain two equal ones). $V_m$ = functions $F$ on $\{0,..,m\}$ with $F(w+4)=F(w)$ for $1\le w<w+4\le m-1$ ($\dim V_m=6$ for $m\ge5$). $\mathcal S_\Delta$ = functions $f(a,y)=g(a,|y|)$ on $\mathbb F_2^\Delta\times\mathbb F_2^\Omega$ with every $g(a,\cdot)\in V_m$; $\dim\mathcal S_\Delta=6\cdot2^{|\Delta|}$ for $m\ge5$.

**Lemma 2.1 (symmetric states are 4-periodic). Proved.** Every $\mathrm{Sym}(m)$-invariant stabilizer state $u$ on $m\ge3$ qubits has $u(x)=F(|x|)$ with $F\in V_m$; its support is one of $\{0\},\{\mathbf 1\},\{0,\mathbf 1\},E,O,\mathbb F_2^m$.
*Proof.* Invariant subspaces of $\mathbb F_2^m$ are $0,\langle\mathbf 1\rangle,E,\mathbb F_2^m$ (a vector $\ne0,\mathbf 1$ and its transposition images give all $e_i+e_j$), whence the six supports. Full support: $u=\lambda i^{\sum c_jx_j}(-1)^{\sum_{j<l}d_{jl}x_jx_l}$, unique ($\lambda=u(0)$, $c_j$ from $u(e_j)$, $d_{jl}$ from $u(e_j+e_l)$); invariance makes $c_j=c$, $d_{jl}=d$, and $i^{cw}(-1)^{d\binom w2}$ has period $4$ ($\binom{w+4}2-\binom w2=4w+6$). Support $E$: $y\mapsto(y,|y|\bmod2)$ is an affine bijection $\mathbb F_2^{m-1}\to E$, so $u'(y)=u(y,|y|\bmod 2)=G(|y|)$ is a full-support $\mathrm{Sym}(m-1)$-invariant state, $G(v)=\lambda i^{cv}(-1)^{d\binom v2}$, and $F(2j)=G(2j)=G(2j-1)$ forces $i^c=(-1)^d$, so $F(2j)=\lambda(-1)^{j(c+d)}$, period $4$. $O$ likewise with $y\mapsto(y,1+|y|\bmod2)$. Points and GHZ vanish on the interior. $\square$

**Lemma 2.2 (structure of $\Omega$-symmetric pieces). Proved.** Let $s$ be an $\Omega$-symmetric stabilizer state, $|\Omega|=m\ge5$, $|\Delta|=c$. Then (a) every slice $s(a,\cdot)$, $a\in\mathbb F_2^\Delta$, is $0$ or an $\Omega$-symmetric stabilizer state, so $s\in\mathcal S_\Delta$; (b) either every nonempty slice has support of size $\ge2^{m-1}$ (*global*: $\dim A\ge m-1$) or every nonempty slice has support in $\{0,\mathbf 1\}$ (*local*: $\dim A\le c+1$); (c) if $m>k$, a local piece meets $\Lambda_k$ only where $x_\Omega=0$, in at most $\binom ck$ points; a global piece is constant on each cell $\{x_\Delta=a\}\cap\Lambda_k$.
*Proof.* (a) Restriction to a subcube (S0373(1) iterated) and Lemma 2.1. (b) The nonempty slices of a flat over a coordinate projection are translates of one subspace, so all have the same size; sizes of the six supports are $1,1,2,2^{m-1},2^{m-1},2^m$. (c) Weight of $x$ with $x_\Omega=\mathbf 1$ is $\ge m>k$; on the cell, $|x_\Omega|=k-|a|$ is fixed. $\square$

**Lemma 2.3 (polynomial orbit = bounded defect). Proved, given Dixon-Mortimer Thm 5.2B.** (a) $|S_n\cdot[s]|\le n!/(n-\delta(s))!\le n^{\delta(s)}$. (b) If $n\ge9$, $c+1\le n/2$, $\binom n{c+1}\le\frac12\binom n{\lfloor n/2\rfloor}$ and $|S_n\cdot[s]|<\binom n{c+1}$, then $\delta(s)\le c$.
*Proof.* (a) $\mathrm{Sym}(\Omega(s))$ fixes the ray. (b) $H=G_{[s]}\cap A_n$ has index $<\binom n{c+1}$ in $A_n$. Thm 5.2B (index $<\binom nr$, $r\le n/2$): either $A_{(\Delta)}\le H$ with $|\Delta|<r$, or $n$ even and the index is $\frac12\binom n{n/2}$, or one of six exceptions with $n\le8$; the hypotheses leave the first case. $A_{(\Delta)}\cong\mathrm{Alt}(\Omega)$, $|\Omega|\ge n-c\ge5$, is perfect, so $s$ is $\mathrm{Alt}(\Omega)$-invariant as a function; each slice is then a function of $|y|$ ($\mathrm{Alt}(\Omega)$ is transitive on weight classes), i.e. $\Omega$-symmetric. $\square$

**Lemma 2.4 (Young-symmetric spans are small). Proved.** Let $Y=\prod_{j\le r}\mathrm{Sym}(B_j)$ for a partition $[n]=B_1\sqcup\dots\sqcup B_r$, and $\mathcal S_Y$ the span of all $Y$-invariant stabilizer states. Every $f\in\mathcal S_Y$ is $f(x)=g(|x_{B_1}|,\dots,|x_{B_r}|)$ with $g\in\bigotimes_jV_{|B_j|}$, so $\dim\mathcal S_Y\le\prod_j\min(|B_j|+1,6)$.
*Proof.* For a $Y$-invariant state $s=g(w_1,..,w_r)$, fixing all coordinates outside $B_j$ gives $0$ or a $\mathrm{Sym}(B_j)$-invariant stabilizer state (S0373(1)), so every coordinate line of $g$ in direction $j$ lies in $V_{|B_j|}$ (Lemma 2.1; for $|B_j|\le5$, $V_{|B_j|}$ is everything). Functions on a product grid all of whose lines in direction $j$ lie in $V_j$, for every $j$, form $\bigotimes_jV_j$. $\square$ (One block of size $n-c$ plus $c$ singletons gives $6\cdot2^c$, i.e. $\mathcal S_\Delta$. Round 15's computed dictionaries reach these dimensions.)

So "polynomial orbit" means "defect $O(1)$", and by Lemma 2.2 such a piece is either a small flat on $O(1)$ moving coordinates or a near-full flat whose layer restriction is a $c$-junta. The sieve pair of S1160 is global with $\delta=0$; the point and pair pieces of block constructions are local.


## 3. Low-defect pieces cannot make the layer (orbit-symmetric decompositions)

**Theorem 3.1 (junta exclusion). Proved.** Let $k\ge1$, $0\le c\le k-1$, $n\ge k+5c+5$. Then $\mathbf 1_{\Lambda_k}$ is not a $\mathbb C$-linear combination (any number of terms) of stabilizer states $s$ each of which has $\delta(s)\le c$ (each with its own $\Omega_s$).
*Proof.* Suppose $t=\sum b_ss$. Average over $S_n$: $t=\sum b_s\bar s$ with $\bar s(w)=$ mean of $s$ on $\Lambda_w$. Write $s(x)=g_s(x_{\Delta_s},|x_{\Omega_s}|)$ (Lemma 2.2(a)), $d=|\Delta_s|\le c$. For $|x|=w$ uniform, $\Pr[x_\Delta=a]=\binom{n-d}{w-|a|}/\binom nw=w^{\underline j}(n-w)^{\underline{d-j}}/n^{\underline d}$, $j=|a|$, a polynomial of degree $d$ in $w$. So $\bar s(w)=\sum_ap_{d,|a|}(w)\,g_s(a,w-|a|)$. For $w\in I=[c+1,n-c-1]$ every argument $w-|a|$ lies in $[1,n-d-1]$, the interior, where $g_s(a,\cdot)$ is $4$-periodic (Lemma 2.1). Hence on each residue class mod $4$ inside $I$, $\bar s$ and so $\sum b_s\bar s$ is a polynomial of degree $\le c$ in $w$. But $k\in I$ (as $c\le k-1$, $n\ge 2c+k+1$) and $k+4,\dots,k+4(c+1)\in I$ (as $n\ge k+5c+5$), where $[w=k]$ takes the values $1,0,\dots,0$: a polynomial of degree $\le c$ with $c+1$ zeros is $0$. $\square$

**Corollary 3.2. Proved (second part given Lemma 2.3(b)).** For $n\ge6k$ every decomposition of $\mathbf 1_{\Lambda_k}$, of any length, contains a piece with $\delta(s)\ge k$; if moreover $n\ge9$ and $\binom nk\le\frac12\binom n{\lfloor n/2\rfloor}$, it contains a piece whose $S_n$-orbit has at least $\binom nk$ rays.

Remarks. (1) Sharp in $c$: point masses $\delta_y$ have $\delta=k$ and $\binom nk$ of them decompose the layer. (2) $k=1$, $c=0$, $n\ge6$ is round 15's "$W_n\notin V_n$". (3) At $(n,k)=(6,2),(7,3),(8,4)$ we have $n<k+5$ and the optima are fully symmetric (Cor 1.3): consistent; at $(7,2)$, $n=k+5$, so $D^7_2$ has no decomposition by symmetric states. (4) It is the termwise-per-piece ("orbit-symmetric") form asked for in round 15 §4, and it is consistent with the profile obstruction S0343: it uses only $\delta\le k-1$ for **all** pieces, and a single point mass (profile $e_k$) escapes it. It is a statement about the whole decomposition, not about the top class.

**Invariant even covers.** The deepest class $J_0$ is an $\mathbb F_2$-dependence (S0165(1)); the union over the orbit of $D$ is an $S_n$-invariant family of rank-attaining pieces. I found nothing beyond Lemma 1.2 in this direction: an $S_n$-invariant even cover of $\Lambda_k$ by flats exists trivially (each flat twice, or any orbit counted with even multiplicity), so invariance of the orbit family carries no constraint unless the pieces of one decomposition are themselves symmetric, which is Section 4.


## 4. The top span: exchange through it, and jointly symmetric top classes

**Lemma 4.1 (top-span exchange). Proved.** For every exact decomposition $D$ of an integral $t$, with $V=V(D)$ and $W$ its negative pieces: $e^{\min}(V,t)\le a_{\max}(V_W)\le\dim V_W\log_2\dim V_W$ ($:=0$ if $W=\emptyset$). For $t=\mathbf 1_{\Lambda_k}$:
$$N\le\dim V\cdot D_k\big(a_N-1+\lceil\tfrac k2(3+a_{\max}(V_W))\rceil\big).$$
*Proof.* $h=\sum_{l\notin W}b_ls_l\in L_S(V)$ (integral coefficients). $c=t-h=\sum_Wb_ls_l\in V_W$ is integral, so $c\in L_{V_W}$ and $\varpi^ac\in L_S(V_W)\subseteq L_S(V)$ for $a=a_{\max}(V_W)$. So $\varpi^at\in L_S(V)$ and S0101 gives $e^{\min}(V,t)\le a$. The second inequality is S0103; the display is S0620 for $V$ ($D_k$ nondecreasing). $\square$

(Rank-attainment is not used. $c=c_{e-1}$ is the top carry of S0164.) The point of Section 2 is that symmetry bounds $\dim V_W$ without bounding $|W|$:

**Theorem 4.2 (jointly symmetric top class forces near-dimension rank). Proved.** Let $D$ be any exact decomposition of $\mathbf 1_{\Lambda_k}$ with $M$ pieces, $Y$ a Young subgroup with blocks $B_j$, $\sigma(Y)=\prod_j\min(|B_j|+1,6)$, and $W'\subseteq W$ the negative pieces that are not $Y$-invariant. Then $\dim V_W\le\sigma(Y)+|W'|=:d$ and (for one block of size $n-c$ and $c$ singletons, $\sigma=6\cdot2^c$)
$$N\le M\cdot D_k\big(a_N-1+\lceil\tfrac k2(3+d\log_2d)\rceil\big).$$
In particular if all negative pieces share one large block, $|W'|=0$, $d=6\cdot 2^c$, and $M\ge N/D_k(a_N+O_k(c2^c))\ge(n/k)^k/(k\log_2n+O_k(c2^c))^k$.
*Proof.* $V_W\subseteq\mathcal S_Y+\mathrm{span}(W')$ (Lemma 2.4), so $\dim V_W\le d$; Lemma 4.1 with $\dim V\le M$ and $x\log_2x$ increasing. $\square$

**Corollary 4.3 (cheap top classes are far from symmetric). Proved.** Let $e_*(n,M)=\frac2k\big(\frac n{kM^{1/k}}-k\log_2n-2\big)-3$ and $d_*=\min\{d\ge1:d\log_2d\ge e_*\}$. For every decomposition of $\mathbf 1_{\Lambda_k}$ with $M$ pieces and every Young subgroup $Y$: $|W'_Y|\ge d_*-\sigma(Y)$. For $k\ge3$, $M\le n^{2+\epsilon}$, $\epsilon<k-2$: $d_*\ge n^{1-(2+\epsilon)/k}/(C_k\log n)$, so the top class is not jointly invariant under any Young subgroup with $\sigma(Y)<d_*$, e.g. under $\mathrm{Sym}(\Omega)$ with $|[n]\setminus\Omega|\le(1-\frac{2+\epsilon}k)\log_2n-\log_2\log_2n-C_k$, or under any $Y$ with at most $(1-\frac{2+\epsilon}k)\log_6n-C_k'\log\log n$ blocks.
*Proof.* S0620 gives $e^{\min}(V,t)\ge e_*(n,\dim V)\ge e_*(n,M)$; Lemma 4.1 and Thm 4.2 give $e^{\min}(V,t)\le d\log_2d$ with $d=\sigma(Y)+|W'_Y|$. $\square$

**Lower bound on the symmetric constant.** Let $E_c=\sup a_{\max}(V)$ over stabilizer-spanned $V\subseteq\mathcal S_\Delta$, $|\Delta|=c$, any $n\ge c+5$. Then $2c-2\lceil\log_2c\rceil-4\le E_c\le6\cdot2^c\log_2(6\cdot2^c)$: the upper bound is Thm 4.2's; the lower bound embeds the two-strand chain span of S0667 on the $c$ coordinates of $\Delta$ as $V\otimes\delta_{0^\Omega}$ (local pieces, $\Omega$-symmetric, lattices unchanged). So the exponential-in-$c$ upper bound is the only slack; depth in a symmetric model can grow linearly with the number of non-symmetric coordinates, which is why the theorem needs $c=O(\log n)$. $E_0$ is computed in Section 6.2.


## 5. The target lemma of the brief: what it would give, and the obstruction

The brief's form: "the top class of a cheap rank-attaining decomposition contains a piece with polynomial orbit". By Lemma 2.3 this is "contains a piece of defect $O(1)$", and by Lemma 2.2 such a piece is local (a flat of dimension $\le c+1$ on $c$ moving coordinates) or global (dimension $\ge n-c-1$).

**Proposition 5.1 (small-orbit pieces are invisible to the closure count). Proved.** Let $D$ be an exact decomposition of $\mathbf 1_{\Lambda_k}$ of depth $e$, $X$ the exempt set of S1120, $c\ge0$, $n-c>\max(k,4)$. If $e\le\frac2k(n-c-1-a_N)-3$, then
$$N\ -\ \#\{l:\delta(s_l)\le c\}\cdot D_k(c+1)\ \le\ \sum_{l\in X,\ \delta(s_l)>c}D_k(d_l).$$
*Proof.* S1120: $N\le\sum_{l\in X}D_k(d_l)$. A local piece with $\delta\le c$ has $d_l\le c+1$. A global one has $d_l\ge n-c-1$ and $v(b_l)\ge-e$, so $d_l+\frac k2v(b_l)\ge n-c-1-\frac k2e\ge a_N+\frac{3k}2$: not exempt. $\square$

So for $k\ge3$, $M\le n^{2+\epsilon}$, $c=O(1)$ (where $M\,D_k(c+1)=o(N)$): almost all of the closure count is carried by exempt pieces of defect $>c$, i.e. (Lemma 2.3) of orbit $\ge\binom n{c+1}$, superpolynomial when $c\to\infty$. A single polynomial-orbit piece in the top class contributes $O_c(1)$ (local) or $0$ (global). **The brief's lemma, even if true, has no consequence through S0620/S1120.** It is also nearly automatic in the known constructions: block constructions (S0310, S0312) consist of local pieces on $O(1)$ blocks, which have polynomial orbits, and S1160 puts a global $\delta=0$ sieve pair on top.

**What does have a consequence** is joint symmetry of the whole top span (Thm 4.2): it caps $\dim V_W$, hence the depth, hence (S0620) gives near-dimension rank. Obstruction to proving it:
1. *Goal strength.* For $k\ge3$, "some rank-attaining decomposition of $\mathbf 1_{\Lambda_k}$ has a top class jointly invariant under $\mathrm{Sym}(\Omega)$ with $|[n]\setminus\Omega|\le(1-\frac{2+\epsilon}k)\log_2n-\log_2\log_2n-C_k$" already implies $\chi(D^n_k)>n^{2+\epsilon}$ (Cor 4.3), hence the goal S0023 by S0623. Any proof of the joint-symmetry lemma is a proof of the goal; it is a reformulation, not a lever.
2. *No symmetrisation is 2-adically free.* $S_n$ permutes rank-attaining decompositions (Lemma 1.1) but symmetrising one decomposition over $H\le S_n$ (averaging $\frac1{|H|}\sum_hhD$) divides by $|H|$: for $H\supseteq\mathrm{Sym}(\Omega)$ this costs $v_\varpi(|\Omega|!)=2(|\Omega|-s_2(|\Omega|))$ in depth and multiplies the piece count by up to $|H|/|H\cap G_D|$. Odd-order $H$ keep valuations but contain no transposition, so they make $V_W$ $H$-invariant without making any piece Young-symmetric; Lemma 2.4 needs termwise invariance (an $H$-invariant span is not contained in any $\mathcal S_Y$ in general).
3. *Termwise symmetry is not forced by optimality beyond uniqueness.* Lemma 1.2 gives termwise symmetry exactly when the orbit of $D$ is small; nothing bounds the number of rank-attaining decompositions of the layer, and at $(10,2)$ the deep sub-webs already break symmetry (Section 6.3).
4. *Small blocks are free for depth.* A chain on $c$ moving coordinates is jointly $\Omega$-symmetric with $a_{\max}\ge2c-2\lceil\log_2c\rceil-4$ (Section 4), so joint symmetry must hold with $c=O(\log n)$ moving coordinates, not $c=O(\sqrt n)$; and Cor 3.2 shows that the decomposition as a whole always contains defect-$\ge k$ pieces, so joint symmetry can only be asked of the top class.

**Symmetrised two-strand chains.** (a) The S1142 gadget (chain pushed into the flat $R$ by an affine injection $\phi$), with $\phi$ chosen coordinate-sparse (image in a subcube that moves $O(a(L))$ coordinates, possible since $\phi$ only has to hit four given points), has local pieces of defect $O(a(L)+k)$, so its top class is jointly $\Omega$-symmetric with $c=O(L+\log_2L+k)$, and $a_{\max}(V_W)=2L+2\le E_c$: consistent with Thm 4.2, whose bound is void once $c\ge\log_2n$. (b) Summing such a span over its $S_n$-orbit gives an $S_n$-invariant span, of dimension up to $\binom n{c}$ times larger: not rank-attaining, and its $e^{\min}$ can only drop ($L_S$ grows, S0101). (c) Neither is rank-attaining (S1142: dimension $\chi(D^n_k)+O_k(n^{k-1})$), so the brief's rank-attaining lemma says nothing about them; Lemma 4.1 and Thm 4.2 do apply (they need no rank-attainment) and are satisfied.


## 6. Tests: S0371, S0726, S0765

Commands (repo root, exact arithmetic, each under 30 s except `D102`, about 1 min): `uv run --with numpy python scripts/r30_03_sym.py check 7`, `... dec N K R`, `... emax N`, `uv run --with numpy python scripts/r30_03_orb.py CELLS` (laptop only: reads the private witnesses through `r29_06_layer.py`, prints numbers).

**6.1 Computed (the 18-ray dictionary and the unique optima).** `check 6`, `check 7`: the 18 functions of round 15 are stabilizer states and are all the normalised symmetric stabilizer functions on $6$ and $7$ qubits (brute force over $5^{n+1}$ weight functions). `dec`: the symmetric decompositions with fewest terms are unique: $(5,2)$: $\frac12E_+-\frac12E_-$; $(6,2)$: $\frac12E_+-\frac12E_--\delta_{1^6}$; $(7,3)$: $\frac12O_+-\frac12O_--\delta_{1^7}$; $(8,4)$: $\frac12E_++\frac12E_--\mathrm{GHZ}_+$; $(6,3)$: $\frac12O_+-\frac12O_-$ ($E_\pm=(\pm1)^{|x|/2}\mathbf 1_E$, $O_\pm$ likewise). Each matches Cor 1.3 and the uniqueness of S0371, and in each the top class (valuation $-2$) is the fully symmetric sieve pair. `dec 7 2 6`: no symmetric decomposition of $\mathbf 1_{\Lambda_2}$ on $7$ qubits with $\le6$ terms (Thm 3.1 says none at all).

**6.2 Computed + Proved: $E_0=2$.** `emax N` for $N=8,9,10,11$: the 18 rays span exactly $511$ distinct closed spans ($\Sigma(V)=$ rays in $V$), with $(\dim,a_{\max})$ histogram $\{(1,0):18,(2,0):93,(2,1):8,(2,2):10,(3,0):132,(3,1):48,(3,2):72,(4,0):20,(4,1):8,(4,2):83,(5,2):18,(6,2):1\}$, identical for the four residues; maximum $a_{\max}=2$ (first at $\mathrm{span}(\mathbf 1,(-1)^{\sigma_2})$). For $n\ge5$ the value table of every symmetric ray on the six reduced atoms ($w=0$, $w=n$, the four interior residues mod 4; duplicated atoms do not change $L_V$ or $L_S$) depends only on $n\bmod4$, so $E_0=2$ for all $n\ge5$. **Consequence (Thm 4.2 with $Y=S_n$):** if every negative piece of a decomposition of $\mathbf 1_{\Lambda_k}$ is a symmetric stabilizer state, then $e^{\min}(V,t)\le2$ and $N\le M\cdot D_k(a_N-1+\lceil5k/2\rceil)$.

**6.3 Computed (orbits in the witness spans of S0726, S0765).** Per cell: number of decompositions in the $S_n$-orbit; top class $W$ (pieces of valuation $-2$) with each piece's defect; joint Young blocks of $W$; joint blocks of all pieces.

| cell | $M$ | orbit of $D$ | $W$ (defects) | joint blocks of $W$ | joint blocks of $D$ |
|---|---|---|---|---|---|
| $(4,2),(5,2),(6,2),(6,3),(7,3),(8,4)$ | 2-3 | 1 | sieve pair (0,0) or empty | $[n]$ | $[n]$ |
| $(7,2)$ six terms | 6 | 105 | (1,1) | $[6,1]$ | $[2,2,2,1]$ |
| $(8,2)$ six terms | 6 | 840 | (1,1) | $[7,1]$ | $[2,2,2,1,1]$ |
| $(8,3)$ six terms | 6 | 105 | (0,0) | $[8]$ | $[2,2,2,2]$ |
| $(8,2)$ seven terms | 7 | 420 | (2,2) | $[6,2]$ | $[2,2,2,2]$ |
| $(9,2)$ eight terms | 8 | 15120 | (5,4,4,5) | $[4,3,2]$ | $[3,2,2,1,1]$ |
| $(10,2)$ nine terms | 9 | 15120 | (5,5,5,5,5,5,3,5) | $[5,2,1,1,1]$ | $[5,2,1,1,1]$ |

Reading. Up to $n=8$ every witness has the shape of S1160: a jointly symmetric sieve pair on top (one block of size $\ge n-2$; Thm 4.2 applies with $\sigma\le18$) and all symmetry breaking in the depth-$0$ part. At $(9,2)$ and $(10,2)$ the top class is no longer jointly symmetric on a large block (largest joint block $4$ resp. $5$, $\sigma(Y_W)=60$ resp. $144\ge|W|$, so Thm 4.2 gives nothing there); at $(10,2)$ the six-piece $2$-cover web $J_2$ of S0765 consists of $[5,3,2]$- and $[7,3]$-symmetric flats and the sieve pair $J_1$ of $[5,5]$-symmetric ones. Every top-class piece of every witness has orbit $\le2520$ rays, i.e. polynomial-looking at this size; Prop 5.1 explains why this carries no information. Small $n$ cannot distinguish "polynomial" from "exponential" orbits, so these tables test the lemmas, not the asymptotic question.


**6.4 Computed (sharpness of Thm 3.1, function-space form).** `uv run --with numpy python scripts/r30_03_junta.py N K C` tests whether $\mathbf 1_{\Lambda_K}\in\sum_{|\Delta|\le C}\mathcal S_\Delta$ (which contains every piece of defect $\le C$; float rank of $0/1$ matrices, a sanity check). Results: $(7,2,0)$ not in; $(11,2,1)$ **in**, $(12,2,1)$ not in; $(12,3,1)$ **in**, $(13,3,1)$ not in; $(12,2,2)$ in ($C=K$). So the threshold $n\ge k+5c+5$ of Thm 3.1 is exactly sharp for the space $\sum_\Delta\mathcal S_\Delta$ at $c=1$, $k=2,3$, and $c\le k-1$ is needed. (Whether the stabilizer states alone reach the layer at $n=k+5c+4$ is not checked.)

## 7. Cards proposed (`cards-03/`, ids S1660 to S1671 used, S1672 to S1679 free)

| id | kind | content | label |
|---|---|---|---|
| S1660 | lemma | $S_n$ equivariance, orbit bound, unique optima symmetric (Sec 1) | Proved |
| S1661 | computation | symmetric dictionary decompositions, witness orbit tables (6.1, 6.3) | Computed |
| S1662 | question | joint symmetry of the top class on a block of size $n-\theta\log_2n$ | Question (parked) |
| S1663 | definition | defect, $\Omega$-symmetric, $V_m$, $\mathcal S_Y$, $\sigma(Y)$, local/global | - |
| S1664 | lemma | Lemmas 2.1, 2.2, 2.4 | Proved |
| S1665 | lemma | Lemma 2.3 (orbit vs defect) | Proved given Dixon-Mortimer 5.2B |
| S1666 | theorem | Thm 3.1, Cor 3.2 (junta exclusion) | Proved; threshold sharpness Computed |
| S1667 | lemma | Lemma 4.1 (top-span exchange) | Proved |
| S1668 | theorem | Thm 4.2, Cor 4.3 (jointly symmetric top class) | Proved |
| S1669 | computation | $E_0=2$ (6.2) | Computed + Proved reduction mod 4 |
| S1670 | proposition | Prop 5.1 (small-orbit pieces invisible to S1120) | Proved |
| S1671 | theorem (reduction) | S1662 implies S0622 | Proved |

## 8. Hand-back

**Status: DONE.** Answer to the route's question: the lemma in the brief's form ("the top class of a cheap rank-attaining decomposition contains a piece with polynomial $S_n$-orbit") is useless even if true, and the form that would be useful is as strong as the goal. Precisely:

1. **Orbit = defect (S1665, S1664).** Polynomial orbit means defect $O(1)$ (Dixon-Mortimer 5.2B; to be checked by a referee). An $\Omega$-symmetric stabilizer state has 4-periodic slices in $|x_\Omega|$ and is either local (dimension $\le c+1$, at most $\binom ck$ layer points) or global (dimension $\ge n-c-1$, layer restriction a $c$-junta). Young-symmetric spans have dimension $\le\sigma(Y)=\prod\min(|B_j|+1,6)$ (round 15's Cor 2 now proved for all $m$).
2. **Obstruction (S1670).** Small-orbit pieces contribute $\le D_k(c+1)$ (local) or $0$ (global, never exempt below depth $\approx2n/k$) to the closure count of S1120/S0620. So one such piece in the top class has no consequence through S0620; it is automatic for block constructions and for the symmetric sieve pair.
3. **The useful form (S1667, S1668, Proved).** For any decomposition, $e^{\min}(V,t)\le a_{\max}(V_W)\le\dim V_W\log_2\dim V_W$ with $V_W$ the span of the negative pieces. If the negative pieces are jointly $Y$-invariant except $|W'|$ of them, $\dim V_W\le\sigma(Y)+|W'|$, so $N\le M\,D_k(a_N-1+\lceil\frac k2(3+d\log_2d)\rceil)$. Joint symmetry on a block of size $n-O(1)$ gives near-dimension rank; with $E_0=2$ exactly for fully symmetric top classes (S1669). Cheap decompositions ($k\ge3$, $M\le n^{2+\epsilon}$) have top classes not jointly symmetric on any block of size $n-(1-\frac{2+\epsilon}k)\log_2n+\log_2\log_2n+C_k$.
4. **Goal strength (S1662, S1671).** "Some rank-attaining decomposition has a jointly symmetric top class with $\le\theta\log_2n$ moving coordinates, $\theta<1-2/k$" implies S0622, hence the goal. A reformulation, parked. Nothing forces termwise symmetry: symmetrising over $\mathrm{Sym}(\Omega)$ costs $2(|\Omega|-s_2(|\Omega|))$ in depth; odd-order groups give no Young symmetry.
5. **Junta exclusion (S1666, Proved).** For $c\le k-1$, $n\ge k+5c+5$, no decomposition of the layer (any length) uses only pieces of defect $\le c$; so every decomposition has a piece of defect $\ge k$ (orbit $\ge\binom nk$). Threshold exactly sharp for the function spaces at $c=1$, $k=2,3$ (Computed). It is about the whole decomposition (the symmetry breaking sits in depth-$0$ pieces in all data), so it does not localise to the top class.
6. **Tests (S1661).** Unique optima at $(5,2),(6,2),(6,3),(7,3),(8,4)$ are the unique shortest symmetric decompositions (sieve pair on top). All witnesses with $n\le8$: top class a jointly symmetric sieve pair on a block of size $\ge n-2$; $(9,2)$, $(10,2)$: joint blocks $[4,3,2]$ and $[5,2,1,1,1]$. Two-strand chains: glued or orbit-summed chains are not rank-attaining (S1142 dimension, orbit factor); they satisfy S1667/S1668, and a chain on $c$ coordinates shows the symmetric constant $E_c$ is at least $2c-2\lceil\log_2c\rceil-4$, so joint symmetry must be asked with $O(\log n)$ moving coordinates (upper bound $6\cdot2^c\log_2(6\cdot2^c)$; a linear bound would widen S1668 to $c\approx n^{1-(2+\epsilon)/k}$).

**Open and next.** (i) A polynomial bound $E_c\le\mathrm{poly}(c)$ on $a_{\max}$ of Young-symmetric spans (they live on $c$ moving coordinates plus six weight atoms; compare S0687): it would make S1668 bite with $c$ up to a power of $n$. (ii) $E_1$ exactly (the $S_{n-1}\times S_1$ dictionary, 180 rays in round 15). (iii) Referee S1665(b)'s use of Dixon-Mortimer 5.2B.

Scripts: `scripts/r30_03_lib.py`, `r30_03_sym.py`, `r30_03_orb.py` (laptop only, private witnesses), `r30_03_junta.py`. Harness deviations: my first `uv run` call was prefixed by `cd <repo> &&` and one call used `;` to chain two runs; `r30_03_orb.py` was written in one 95-line Write. No box use, nothing uploaded.
