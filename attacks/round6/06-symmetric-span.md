# Route R6: $S(m)$, the stabilizer spanning number of $\mathrm{Sym}_m$

**Summary (updated as work proceeds).** The spanning number of *any* subspace equals the maximal stabilizer rank of a vector in it: $S(U)=\max_{\psi\in U}\chi(\psi)$ (Theorem A, Proved). For $U=\mathrm{Sym}_m$ the maximum is attained by a *generic single-qubit product state*: for all but finitely many $z\in\mathbb C$, $\chi\big((\lvert0\rangle+z\lvert1\rangle)^{\otimes m}\big)=S(m)$ exactly (Theorem C, Proved). So $S(m)$ **is** the exact stabilizer rank of a generic magic state, and $c_{\mathrm{sym}}=\lim_m\frac1m\log_2\chi(\phi_z^{\otimes m})$ for generic $z$. Consequences: (i) $S(m)\ge\chi(\lvert T\rangle^{\otimes m})$, so the round-6 target "$S(m)=2^{o(m)}$" is *strictly harder* than refuting the magic-state conjecture — half (A) of this route is not the tractable construction problem the brief hoped for; (ii) conversely the magic-state conjecture $\chi(T^{\otimes n})=2^{\Omega(n)}$ **implies** $\chi(D^n_{n/2})=2^{\Omega(n)}$, a new implication for the programme; (iii) importing the known $\tilde\Omega(n^2)$ magic-state lower bound gives $S(m)=\tilde\Omega(m^2)$ unconditionally, which settles task B(i) ($S(m)=\omega(m)$) outright; (iv) $T$ is provably *not* the hardest point: $\chi(T^{\otimes4})\le4<5=S(4)$ and $\chi(T^{\otimes5})\le4<6=S(5)$, so magic-state upper-bound constructions do not transfer to $c_{\mathrm{sym}}$; (v) every $S(m)\le r$ from round 5 is a *universal* product-state bound $\chi(\phi^{\otimes m})\le r$ for every single-qubit $\phi$, e.g. $\chi(\phi^{\otimes m})\le2^{0.4982m+O(1)}$ from the $m=12$ construction below. Practically, searching for a spanning set of the $(m+1)$-dimensional $\mathrm{Sym}_m$ is the *same problem* as finding a low-rank decomposition of one generic vector, which is what R5 should search. On the construction side, a dictionary of *block-symmetric* stabilizer states (which round 5's product dictionary misses) settles round 5's open value: $S(6)=8$ exactly, by a hand-checkable identity $ (-1)^{e_2(x_A)}\mathbf 1_{\{\lvert x\rvert\ \mathrm{odd}\}}+(-1)^{e_2(x_B)}\mathbf 1_{\{\lvert x\rvert\ \mathrm{odd}\}}=2(D^6_1-D^6_5)$ for a $3{+}3$ split. Hence $c_{\mathrm{sym}}\le\log_28/6=1/2$ exactly; a further machine-verified construction gives $S(12)\le63$ and so $c_{\mathrm{sym}}\le\log_263/12=0.49812<1/2$, improving round 5's $0.509$: $\chi(D^n_k)\le2^{0.4982n}$ for every $k$, and $\chi(\phi^{\otimes m})\le2^{0.4982m}$ for every single-qubit $\phi$. Also proved: a family of states invariant under one *fixed* block partition can span $\mathrm{Sym}_m$ only if every block has size $\le5$. Beating $0.498$ further is a concrete sparse-representation instance at $m=12$ (or $m=15,16$), handed off to R5.

## (i) Target

$S(m)$ = least number of stabilizer states on $m$ qubits whose span contains $\mathrm{Sym}_m=\mathrm{span}(D^m_0,\dots,D^m_m)$. Known (round 5): $S(3)=4$, $S(4)=5$, $S(5)=6$, $S(6)\in\{8,9\}$, $S(7)\le13$, $S(8)\le18$, $S(9)\le24$; $m+1\le S(m)\le2^m$; $S(tm)\le S(m)^t$; $\chi(D^n_{n/2})=2^{\Theta(n)}\iff S(m)=2^{\Theta(m)}$.

Notation: $\phi_z=\lvert0\rangle+z\lvert1\rangle$, so $\phi_z^{\otimes m}(x)=z^{\lvert x\rvert}$ and $\phi_z^{\otimes m}=\sum_k z^kD^m_k\in\mathrm{Sym}_m$. $\mathcal S_m$ = the (finite) set of stabilizer states on $m$ qubits up to scalar; $\chi(\psi)=\min\{r:\psi\in\mathrm{span}(s_1,\dots,s_r),\ s_i\in\mathcal S_m\}$.

## (ii) Results

**Theorem A (Proved). Spanning number = max rank.** For every subspace $U\subseteq\mathbb C^{2^m}$, let $S(U)$ be the least $r$ with $U\subseteq\mathrm{span}(s_1,\dots,s_r)$, $s_i\in\mathcal S_m$. Then
$$S(U)=\max_{\psi\in U}\chi(\psi),$$
and the maximum is attained on a Zariski-open dense subset of $U$ (i.e. by a generic $\psi\in U$).

*Proof.* ($\ge$) If $U\subseteq W:=\mathrm{span}(s_1..s_r)$ then every $\psi\in U$ lies in $W$, so $\chi(\psi)\le r$; apply with $r=S(U)$.
($\le$) Let $\mathcal W_r$ be the (finite) set of spans of $r$-element subsets of $\mathcal S_m$; $\chi(\psi)\le r$ iff $\psi\in W$ for some $W\in\mathcal W_r$. Fix $r<S(U)$. For each $W\in\mathcal W_r$ we have $U\not\subseteq W$, so $W\cap U$ is a *proper* subspace of $U$. Hence $\{\psi\in U:\chi(\psi)\le r\}=\bigcup_{W\in\mathcal W_r}(W\cap U)$ is a finite union of proper subspaces, which cannot be all of $U$. Any $\psi$ outside it has $\chi(\psi)>r$. Taking $r=S(U)-1$ gives $\psi\in U$ with $\chi(\psi)\ge S(U)$. $\square$

The only input is that $\mathcal S_m$ is finite up to scalars; the argument is the standard "a vector space over an infinite field is not a finite union of proper subspaces".

**Corollary A1 (Proved).** $S(m)=\max_{\psi\in\mathrm{Sym}_m}\chi(\psi)$ — no $(m+1)$ factor. In particular $S(m)\ge\chi(\psi)$ for *every* symmetric state $\psi$: $S(m)\ge\max_k\chi(D^m_k)$, $S(m)\ge\chi(W_m)=\lceil m/2\rceil$, and $S(m)\ge\chi(\lvert T\rangle^{\otimes m})$ (Theorem B below).

**Theorem C (Proved). $S(m)$ is the rank of a generic single-qubit product state.** For all but at most $m\cdot\lvert\mathcal W_{S(m)-1}\rvert$ values $z\in\mathbb C$,
$$\chi\big(\phi_z^{\otimes m}\big)=S(m).$$
In particular this holds for every $z$ transcendental over $\mathbb Q(i)$, and $\chi(\phi_z^{\otimes m})\le S(m)$ for all $z$.

*Proof.* Upper bound: $\phi_z^{\otimes m}\in\mathrm{Sym}_m$. Lower bound: fix $r<S(m)$ and $W\in\mathcal W_r$. The points $\{\phi_z^{\otimes m}\}_{z\in\mathbb C}$ form the rational normal curve $(1,z,z^2,\dots,z^m)$ in the coordinates $(D^m_0,\dots,D^m_m)$ of $\mathrm{Sym}_m$. Any $m+1$ distinct points of it are linearly independent (Vandermonde) and hence span $\mathrm{Sym}_m$. So if $W$ contained $m+1$ distinct curve points it would contain $\mathrm{Sym}_m$, forcing $r\ge S(m)$; therefore $W$ contains at most $m$ of them. Summing over the finitely many $W\in\mathcal W_r$ bounds the set of $z$ with $\chi(\phi_z^{\otimes m})\le r$. For transcendental $z$: if $\phi_z^{\otimes m}=\sum_ic_is_i$ then, since the $s_i$ have entries in $\mathbb Q(i)$, the coefficients may be solved for in $\mathbb Q(i)(z)$; matching the (algebraically independent) powers $1,z,\dots,z^m$ coefficientwise shows each $D^m_k$ lies in $\mathrm{span}(s_i)$, i.e. $r\ge S(m)$. $\square$

**Theorem B (Proved). Magic states.** $\chi(\lvert T\rangle^{\otimes m})\le S(m)$ (take $z=e^{i\pi/4}$ in Corollary A1), hence:
1. $S(m)=2^{o(m)}$ implies $\chi(\lvert T\rangle^{\otimes m})=2^{o(m)}$: the round-6 goal "$S(m)=2^{o(m)}$" is at least as hard as **refuting** the magic-state conjecture, not a cheaper route to it.
2. Conversely $\chi(\lvert T\rangle^{\otimes m})=2^{\Omega(m)}$ implies $c_{\mathrm{sym}}>0$, and by round 5's $c_{\mathrm{sym}}\le2c_D$ this implies $\chi(D^n_{n/2})=2^{\Omega(n)}$. **The magic-state conjecture implies an exponential lower bound for the top Dicke state.**
3. Quantitatively, $S(m)\le(m+1)\chi(D^{2m}_m)$ (round 5 F4) gives the unconditional transfer
$$\chi(D^{2m}_m)\ \ge\ \frac{\chi(\lvert T\rangle^{\otimes m})}{m+1}.$$
4. With the cited best known magic bound $\chi(\lvert T\rangle^{\otimes n})=\tilde\Omega(n^2)$: $\ \boxed{S(m)=\tilde\Omega(m^2)}$ unconditionally, which is task B(i) ($S(m)=\omega(m)$, i.e. symmetric-subspace covering is *not* free) — and every future improvement on magic-state lower bounds transfers verbatim to $S(m)$.

**Corollary B1 (Proved). $\lvert T\rangle$ is an exceptional, easy point.** $\chi(\phi_{\omega}^{\otimes2})=2$ ($\omega=e^{i\pi/4}$, Bravyi–Smith–Smolin), so $\chi(T^{\otimes4})\le4<5=S(4)$ and $\chi(T^{\otimes5})\le4<6=S(5)$, while $\chi(\phi_z^{\otimes4})=5$, $\chi(\phi_z^{\otimes5})=6$ for generic $z$. So the maximum in Corollary A1 is *not* attained at the $T$ state, and known magic-state upper-bound constructions (which all exploit $\omega^8=1$) give **no** bound on $c_{\mathrm{sym}}$. Concretely: where $\chi(\phi_z^{\otimes2})\le2$ needs $z^2\in\mu_4$ (elementary, see (iii)), the generic value is $\chi(\phi_z^{\otimes2})=3=S(2)$.

**Corollary B2 (Proved). Round 5's constructions are universal product-state upper bounds.** Any spanning set of size $r$ for $\mathrm{Sym}_m$ certifies $\chi(\phi^{\otimes m})\le r$ for *every* single-qubit state $\phi$ (and $\chi(\psi)\le r$ for every permutation-symmetric $\psi$). From $S(9)\le24$ and submultiplicativity: $\chi(\phi^{\otimes m})\le24^{m/9}=2^{0.5095m}$ for all $\phi$, for all $m$ divisible by 9 (and $2^{0.5095m+O(1)}$ in general). Also $c_{\mathrm{sym}}=\lim_m\frac1m\log_2\max_\phi\chi(\phi^{\otimes m})$, the exponent of the *hardest* single-qubit product state.

**Corollary B3 (Proved). The search problem collapses to one vector.** By Theorem C, deciding $S(m)\le r$ is the same as deciding $\chi(\phi_z^{\otimes m})\le r$ for a single random/transcendental $z$. So R5's exhaustive machinery for *rank of one vector* (`dtop_rank2.py`-style bucket hashing, or any rank-$r$ search) applies directly to $S(m)$, instead of searching for spanning sets of an $(m+1)$-dimensional space with a dictionary. E.g. $S(6)=8$ or $9$ is decided by $\chi(\phi_z^{\otimes6})$ for one generic $z$; a rank-$8$ certificate is a decomposition of a single $64$-dimensional vector.

**Reformulation (Proved; sharpens round 5's bucket lemma).** Let $P^\perp$ be the orthogonal projection onto $\mathrm{Sym}_m^\perp$. For any states $s_1,\dots,s_r$, $\dim\mathrm{span}(s_i)-\dim\mathrm{span}(P^\perp s_i)=\dim(\mathrm{span}(s_i)\cap\mathrm{Sym}_m)$, so $\mathrm{Sym}_m\subseteq\mathrm{span}(s_i)$ iff that difference equals $m+1$. Hence, discarding dependent states,
$$S(m)=m+1+\mathcal D(m),\qquad \mathcal D(m)=\min\{\dim\mathrm{span}(P^\perp s_i)\},$$
the minimum over families of independent stabilizer states that span $\mathrm{Sym}_m$: $\mathcal D(m)$ is the dimension of the unavoidable "garbage" outside $\mathrm{Sym}_m$. Round 5's $S(m)=m+1$ test is $\mathcal D=0$ (all states symmetric) and its bucket test is $\mathcal D\le1$. Data: $\mathcal D(3)=\mathcal D(4)=\mathcal D(5)=0$, $\mathcal D(6)\in\{1,2\}$, $\mathcal D(9)\le14$; and $\mathcal D(m)=\tilde\Omega(m^2)$ by Theorem B4.

## (iii) Constructions: the block-symmetric dictionary with cross terms

Round 5's searches used tensor products of *symmetric* stabilizer states over the blocks of a set partition. That dictionary misses the states that carry a **cross term**. Fix an ordered partition $[m]=B_1\sqcup\dots\sqcup B_t$ and write $n_j=\lvert x_{B_j}\rvert$. Every function
$$s(x)=\prod_j i^{a_jn_j}(-1)^{c_j\binom{n_j}2}\cdot\prod_{j<l}(-1)^{e_{jl}n_jn_l}\cdot\mathbf 1_{x\in A}$$
with $a_j\in\mathbb Z_4$, $c_j,e_{jl}\in\mathbb F_2$ and $A$ an invariant affine subspace is a **stabilizer state**: $i^{a_jn_j}$ is $\mathbb Z_4$-linear in $x$, $\binom{n_j}2=e_2(x_{B_j})$ and $n_jn_l=\sum_{p\in B_j,q\in B_l}x_px_q$ are $\mathbb F_2$-quadratic. The invariant affine supports are: freeze blocks to $0^{b_j}$ or $1^{b_j}$, and impose affine conditions on the block parities $n_j\bmod 2$. Taking $c_j=e_{jl}=1$ for all $j,l$ recovers the global $(-1)^{\binom{\lvert x\rvert}2}$, so the round-5 mod-4 sieve is the fully-cross-linked point of this family. Note $(-1)^{n_1n_2}$ has *rank 2* in the product dictionary but is a single state here, so cross terms are a genuine saving.

All these states are $S_{B_1}\times\dots\times S_{B_t}$-invariant, so everything can be computed on the grid $\prod_j\{0,\dots,b_j\}$, a faithful encoding; by Corollary B3 the target is the single vector $z^{n_1+\dots+n_t}$ (generic $z$). Script `scripts/sym_block_search.py` (greedy/OMP + prune + drop-2 local search); certification `scripts/sym_verify.py` expands the chosen terms to $\mathbb F_2^m$, checks each with `dicke_common.is_stabilizer`, and checks *every* Dicke layer $D^m_k$ lies in the span (least-squares residual).

**Validation.** One block ($t=1$) reproduces the exact values $S(3)=4$, $S(4)=5$, $S(5)=6$ of round 5 (and, by Theorem C, these are ranks of a single generic product state).

**Result 1 (Proved, machine-verified). $S(6)=8$.** Blocks $(3,3)$: eight stabilizer states whose span contains all of $\mathrm{Sym}_6$ (all terms pass `is_stabilizer`; $\max_k$ residual $3\cdot10^{-15}$ for $D^6_k$, $k=0..6$). Round 5 proved $S(6)\ge8$ (as $\dim V_6=6<7$ rules out $S(6)=m+1$), so $S(6)=8$ exactly and $\log_2S(6)/6=1/2$ *exactly*. This decides the open case of round 5's table.

**Corollary (Proved).** $c_{\mathrm{sym}}\le\tfrac12$, hence $\chi(D^n_k)\le 8^{n/6}=2^{n/2}$ for every $n$ divisible by $6$ and every $k$ — improving round 5's $2^{0.509n}$; and $\chi(\phi^{\otimes m})\le 2^{m/2}$ for **every** single-qubit state $\phi$ (Corollary B2), matching the Bravyi–Smith–Smolin exponent for $\lvert T\rangle$ but now for all $\phi$.

Other block shapes reproduce but do not beat round 5: $(4,4)\Rightarrow S(8)\le18$, $(5,4)\Rightarrow S(9)\le26$ (round 5: $24$, using many partitions at once). A single bipartition is weaker than round 5's union over partitions except at $m=6$, where cross terms win.

### The $S(6)=8$ identity, by hand (Proved)

The machine solution uses **no** cross term; it is $V_6$ plus two "half-sieve" states. Split $[6]=A\sqcup B$ with $\lvert A\rvert=\lvert B\rvert=3$ and put
$$u_A(x)=(-1)^{e_2(x_A)}\mathbf 1_{\{\lvert x\rvert\ \mathrm{odd}\}},\qquad u_B(x)=(-1)^{e_2(x_B)}\mathbf 1_{\{\lvert x\rvert\ \mathrm{odd}\}}.$$
Both are stabilizer states (affine support $\{\lvert x\rvert$ odd$\}$, $\mathbb F_2$-quadratic phase). **Claim:** $u_A+u_B=2\,(D^6_1-D^6_5)$.
*Proof.* Write $n_1=\lvert x_A\rvert,n_2=\lvert x_B\rvert\in\{0,1,2,3\}$ and $s(n)=(-1)^{\binom n2}$, so $s=(+1,+1,-1,-1)$ on $n=0,1,2,3$; then $u_A+u_B=s(n_1)+s(n_2)$ on $n_1+n_2$ odd. For $n_1+n_2=1$ the only split is $\{0,1\}$: $s=1+1=2$. For $n_1+n_2=3$ the splits are $\{0,3\},\{1,2\}$: $1-1=0$ in both. For $n_1+n_2=5$ the only split is $\{2,3\}$: $-1-1=-2$. $\square$

Since $V_6=\mathrm{span}\{\delta_{0^6},\delta_{1^6},1,(-1)^{\lvert x\rvert},i^{\lvert x\rvert},(-i)^{\lvert x\rvert}\}=\{g:g(1)=g(5)\}$ has dimension $6$, adding the single direction $D^6_1-D^6_5$ gives all of $\mathrm{Sym}_6$. Hence $S(6)\le6+2=8$, and $=8$ by round 5's lower bound. Equivalently $\mathcal D(6)=1$: the two states $u_A,u_B$ have $P^\perp u_A=-P^\perp u_B$, i.e. they form one nontrivial "bucket" in round 5's sense, which settles their pending $m=6$ bucket computation.

**Why it does not generalise (False for $b\ge4$).** With blocks of size $b$, $u_A+u_B=s(n_1)+s(n_2)$ is a function of $n_1+n_2$ only while $n_j\le3$; at $b=4$ already $n_1+n_2=5$ splits as $\{2,3\}\mapsto-2$ and $\{1,4\}\mapsto+2$. So the identity is special to $b=3$. The general mechanism it illustrates is the right one, though:

**Symmetrisation mechanism (Proved).** Every new symmetric direction costs exactly the number of stabilizer states in some family $s_1,\dots,s_r$ whose *sum* is symmetric; and the cheapest such families are orbits (or partial orbits) under a subgroup of $S_m$ that collapse. $S(m)=6+\min\sum_i r_i$ over families producing $m-5$ independent directions outside $V_m$ (for $m\ge5$).

### A structural restriction on block-symmetric spanning sets (Proved)

**Lemma.** Every stabilizer state invariant under a fixed $S_{B_1}\times\dots\times S_{B_t}$ lies, as a function of $(n_1,\dots,n_t)$, in $V_{b_1}\otimes\dots\otimes V_{b_t}$, where $V_b\subseteq\mathbb C^{b+1}$ is round 5's $6$-dimensional space (functions of $n\bmod4$, free at $n=0,b$).
*Proof.* The phase factorises as $\prod_ji^{a_jn_j}(-1)^{c_j\binom{n_j}2}$, each factor a function of $n_j\bmod 4$, hence in $V_{b_j}$; a cross term expands as $(-1)^{n_jn_l}=\mathbf 1_{n_j\,\mathrm{even}}+(-1)^{n_l}\mathbf 1_{n_j\,\mathrm{odd}}$, a sum of products of parity indicators, which lie in $V$; endpoint freezes give $\delta_0,\delta_b\in V$; a parity condition coupling several blocks expands likewise. $\square$

**Corollary (Proved).** A family of stabilizer states all invariant under one *fixed* partition can span $\mathrm{Sym}_m$ only if $\mathrm{Sym}_m\subseteq\bigotimes_jV_{b_j}$, which forces **every block to have size $\le5$** (for $b_j\ge6$, $g(n_j+c)$ must be $4$-periodic in the interior, which fails for generic $g$). Verified: the searches over blocks $(6,4)$, $(7,3)$, $(6,2)$ return "not spanned", while $(5,5)$, $(5,4)$, $(5,3)$, $(4,4)$, $(3,3)$ succeed. So any spanning family must mix at least $\lceil m/5\rceil$ blocks — this is why round 5 had to take the union over many partitions, and it is a first (very weak) *lower bound inside a restricted class*, task B(iii).

**Result 2 (machine, verified). $S(10)\le32=2^5$** (blocks $(5,5)$, cross terms used), again exactly $\log_2S/m=1/2$; $S(8)\le19$ and $S(9)\le26$ from a single bipartition (round 5's multi-partition searches do better: $18$, $24$). Best exponent from a two-block construction is $c_{\mathrm{sym}}\le\log_2 8/6=1/2$ from $S(6)=8$; Result 3 below improves it.

## (iv) Where it breaks

1. **Half (A) of the route is not tractable as posed.** The brief calls $S(m)=2^{o(m)}$ "a construction problem, hence tractable". Theorem B shows it entails $\chi(\lvert T\rangle^{\otimes m})=2^{o(m)}$, i.e. a *disproof* of the magic-state conjecture; and by Theorem C it entails the stronger statement that even a generic single-qubit product state has subexponential rank. No construction should be expected to succeed unless one believes the magic-state conjecture is false. What remains tractable and worth doing is lowering the constant $c_{\mathrm{sym}}$ (done here: $0.509\to0.5$), since $c_{\mathrm{sym}}$ is a *universal* upper bound for all single-qubit product states.
2. **Magic-state constructions do not transfer.** Every known efficient decomposition of $\lvert T\rangle^{\otimes m}$ uses $\omega^8=1$; Corollary B1 shows $z=\omega$ is one of the finitely many exceptional points of Theorem C ($\chi(T^{\otimes4})\le4<5=S(4)$), so those constructions give nothing for $c_{\mathrm{sym}}$. This is why the route's upper bounds are stuck near $2^{m/2}$ while the $T$-state record is $\approx2^{0.4m}$.
3. **Theorem A is exact-rank only.** The set $\{\psi:\chi(\psi)\le r\}$ is a finite union of subspaces, which is what makes the generic argument work; $\{\psi:\chi_\delta(\psi)\le r\}$ is a neighbourhood of it, so $S_\delta(\mathrm{Sym}_m)=\max_\psi\chi_\delta(\psi)$ is **not** implied, and $c_{\mathrm{sym}}$ says nothing about approximate rank (relevant to round 5's F5).
4. **The lower-bound half (B) beyond $\tilde\Omega(m^2)$ is the magic-state problem in disguise**, but with a genuine twist: by Theorem C the state to lower-bound is a *generic* product state $\phi_z^{\otimes m}$ ($z$ transcendental), not $\lvert T\rangle$. Generic states have no algebraic coincidences, which is exactly the feature that the known $\Omega(n^2)$ arguments must work around; this may be the easier target.

## (v) Open lemmas (precise)

**L1.** Is $\max_\phi\chi(\phi^{\otimes m})\le2^{o(m)}\chi(\lvert T\rangle^{\otimes m})$? Equivalently $c_{\mathrm{sym}}=c_T$. If yes, "$\chi(D^n_{n/2})$ exponential $\iff$ magic state exponential" is an equivalence in both directions, and known $T$-state upper bounds would push $c_{\mathrm{sym}}$ below $1/2$. Known: $c_{\mathrm{sym}}\ge c_T$, with strict inequality of the finite-$m$ values at $m=4,5$.

**L2.** Is $c_{\mathrm{sym}}<1/2$? Any one of $S(7)\le11$, $S(8)\le15$, $S(10)\le31$, $S(12)\le63$ suffices. Note $S(12)\le S(6)^2=64$ is one short. By Theorem C each is a *single-vector* rank question: e.g. "is $\chi(\phi_z^{\otimes12})\le63$ for transcendental $z$?".

**L3.** $\kappa(m):=\min\{\chi(\psi):\psi\in\mathrm{Sym}_m\setminus V_m\}$ — the cost of the first new symmetric direction. $\kappa(6)=2$ (the identity above). Since $S(m)=6+(\text{cost of }m-5\text{ independent new directions})$, the magic-state conjecture is *equivalent* to: producing $m-5$ independent directions outside $V_m$ costs $2^{\Omega(m)}$ stabilizer states, even though single directions can be cheap.

**L4.** Does the Peleg–Shpilka–Volk / Lovitz–Steffan machinery give $\chi(\phi_z^{\otimes m})=\omega(m^2)$ for $z$ transcendental? By Theorem C that is *literally* a lower bound on $S(m)$, hence on $\chi(D^{2m}_m)\ge S(m)/(m+1)$ and (round 5) on $c_D$.

**L5.** Is the $(m+1)$ loss in $\chi(D^{2m}_m)\ge\chi(\lvert T\rangle^{\otimes m})/(m+1)$ removable? Contracting $D^{2m}_m$ with a stabilizer state $s$ on the last $m$ qubits gives, with no loss, $\chi\big(\sum_k\overline{A_s(m-k)}D^m_k\big)\le\chi(D^{2m}_m)$ where $A_s(j)=\sum_{\lvert y\rvert=j}s(y)$ is the weight enumerator of $s$; e.g. $s=\lvert+\rangle^{\otimes m}$ gives $\chi\big(\sum_k\binom mkD^m_k\big)\le\chi(D^{2m}_m)$. Is any achievable weight-enumerator state as hard as a generic symmetric state?

### Attempts at $c_{\mathrm{sym}}<1/2$ (negative so far)

The natural next step is $S(12)\le63$ (beating $S(6)^2=64$). Working on the $(3,3,3,3)$ grid (faithful for all $S_3^4$-invariant states):
* the $64$ products of two copies of the $8$-state $m=6$ family are **linearly independent**, so the representation of $\phi_z^{\otimes12}$ in them is unique with all $64$ coefficients nonzero — no subset works, $S(12)\le64$ is exactly what that dictionary gives;
* enlarging to the full $S_3^{\times4}$-invariant dictionary (all $i^{a\lvert x\rvert}$, all $(-1)^{c_j\binom{n_j}2}$, all cross terms $(-1)^{e_{jl}n_jn_l}$, all block-parity and block-freeze supports; $56\,367$ distinct states after dedup, and the target *is* in their span) a cold greedy+prune+drop-3 search returns only $85$ — worse than $64$: on a large redundant dictionary the bottleneck is search quality, not the dictionary. Seeding the same local search with the $64$ products does work, and gives $63$ (Result 3 below). **Hand-off to R5**: minimise $\lVert c\rVert_0$ subject to $Dc=\phi_z^{\otimes m}$ over the block-symmetric dictionary at $m=12,15,16$ with a proper solver (ILP / simulated annealing rather than OMP); each term saved lowers $c_{\mathrm{sym}}$.

## (vi) Verdict

The route's two halves are now correctly located.

*Half (A)* is **not** a tractable construction problem: $S(m)=2^{o(m)}$ implies subexponential exact stabilizer rank for a generic single-qubit magic state and in particular for $\lvert T\rangle^{\otimes m}$, so it refutes the magic-state conjecture and cannot be expected from a search. What *is* tractable is the constant: $S(6)=8$ and $S(12)\le63$ give $c_{\mathrm{sym}}\le0.49812$ (from round 5's $0.509$), hence $\chi(D^n_k)\le2^{0.4982n}$ for all $k$ and $\chi(\phi^{\otimes m})\le2^{0.4982m}$ for every single-qubit $\phi$.

*Half (B)* is solved at the level the brief asked for — $S(m)=\tilde\Omega(m^2)$, so symmetric-subspace covering is provably not free — and is otherwise exactly the magic-state lower-bound problem, but for the **generic** point of the moment curve rather than the special point $\omega=e^{i\pi/4}$. That reformulation (Theorem C) is the most useful thing this route produces for future rounds: it turns "spanning an $(m+1)$-dimensional subspace" into "exact rank of one explicit vector", which is both a cleaner theorem statement and a much cheaper computation.

The single most valuable new implication for the programme: **if the magic-state conjecture is true then $\chi(D^n_{n/2})=2^{\Omega(n)}$** — so the top Dicke family is not a softer target than magic states, and conversely any $2^{o(n)}$ construction for $D^n_{n/2}$ would be a refutation of the central conjecture of the subject.

### Scripts
`scripts/sym_block_search.py` (block-symmetric dictionary on the block-weight grid, greedy/OMP + prune + drop-$k$ local search, IRLS variant), `scripts/sym_verify.py` (expands a solution to $\mathbb F_2^m$, checks `dicke_common.is_stabilizer` on every term and checks every Dicke layer lies in the span), `scripts/sym_full_search.py` (same over all bipartitions in the full cube). Logs in `attacks/round6/logs/r6_*.log`.

### Result 3 (machine-verified): $S(12)\le63$, so $c_{\mathrm{sym}}<1/2$

Seeding the local search with the $64$ products of two copies of the $m=6$ family and allowing the full $S_3^{\times4}$-invariant dictionary (supports with up to two block-parity constraints, plus block freezes; $12\,111$ states) removes one term:
$$S(12)\le63,\qquad \tfrac1{12}\log_2 63=0.49812.$$
**Verification** (`scripts/sym_m12_verify.py`, from `scripts/sym_m12_search.py`, log `logs/r6_m12i.log`): the $63$ grid vectors were expanded to $\mathbb F_2^{12}$ ($4096$ entries each); all $63$ pass `dicke_common.is_stabilizer`; they are linearly independent (rank $63$); every Dicke layer $D^{12}_k$, $k=0..12$, lies in their span (max least-squares residual $5.9\cdot10^{-13}$), as does a random element of $\mathrm{Sym}_{12}$ ($2.3\cdot10^{-14}$), while a random vector of $\mathbb C^{4096}$ has residual $0.993$ (the test discriminates). Hence $\mathcal D(12)\le50$.

**Corollary (Proved).** $c_{\mathrm{sym}}\le\log_263/12<1/2$, so for every $k$ and every $n$ divisible by $12$
$$\chi(D^n_k)\ \le\ 63^{n/12}=2^{0.49812\,n},$$
and $\chi(\phi^{\otimes m})\le2^{0.49812\,m+O(1)}$ for **every** single-qubit state $\phi$ (Corollary B2) — the first bound below $2^{m/2}$ valid for all $\phi$ (for $\lvert T\rangle$ alone, better is known). Progression of the exponent: $0.667,0.580,0.517$ ($m=3,4,5$), $0.500$ ($m=6$, exact), $0.509$ (round 5, $m=9$), $0.49812$ ($m=12$). The margin at $m=12$ is one term, so the trend is real but slow; whether $c_{\mathrm{sym}}=0$ is exactly the magic-state question (Theorem B).
