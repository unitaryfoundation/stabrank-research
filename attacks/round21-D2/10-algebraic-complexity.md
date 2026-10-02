# Round 21, route 10: transplanting the algebraic-complexity template to $\chi(D^n_2)$

**Plan.** (1) Read Cottier–Chabaud (arXiv 2604.00766) and record the exact mechanism: which algebraic model a rank-$r$ coherent decomposition yields, which hardness result. (2) Identify the analogous model for stabilizer decompositions (quadratic $\mathbb Z_4$-phases on affine subspaces) and ask which complexity measure is small on a single stabilizer state. (3) Confront the key issue: the target $\mathbf 1_{\Lambda_2}$ / $e_2$ is algebraically simple. (4) Test candidate measures (partial derivatives, shifted partials, evaluation dimension, degree over $\mathbb Z[i][x]/(x_j^2-x_j)$, restricted flattenings); for each either a lower bound or a proof of a cap. (5) Summary.

Pure reasoning only; no computation.

## 1. The Cottier–Chabaud mechanism (arXiv 2604.00766)

Read via arXiv abstract + html (fetched 2026-09-26; details of their Lemma 4 / Thm 5 / Thm 10 from the html summary, the derivation below is my reconstruction and agrees with it).

- Coherent product state $\lvert\alpha\rangle=\bigotimes_k\lvert\alpha_k\rangle$, $\langle 1\vert\beta\rangle=e^{-\lvert\beta\rvert^2/2}\beta$. Passive linear optics $U$ maps $\lvert\alpha\rangle\mapsto\lvert U\alpha\rangle$ (**coherent states are closed under a continuous group**). Hence $\langle 1^n\vert U\vert\alpha\rangle=e^{-\lvert\alpha\rvert^2/2}\prod_{i=1}^n(U\alpha)_i$: a **product of $n$ linear forms** in the entries of $U$ (one per row).
- Target: $\langle 1^n\vert U\vert 1^n\rangle=\mathrm{Per}(U)$ (Scheel).
- So $\lvert 1\rangle^{\otimes n}\approx\sum_{j\le r}c_j\lvert\alpha_j\rangle$ gives $\mathrm{Per}(U)\approx\sum_j c_j'\prod_i\ell_{ij}(U)$ uniformly on $U(n)$: a set-multilinear $\Sigma\Pi\Sigma$ (hence multilinear) formula of size $r n^2$. Their Thm 5 extends Raz's $n^{\Omega(\log n)}$ multilinear-formula lower bound for $\mathrm{Per}$ to limits of formulas; Thm 10: $\kappa(\lvert1\rangle^{\otimes n})=n^{\Omega(\log n)}$.

**Two ingredients**, both needed: (I) the building blocks are *algebraically trivial* (rank-one tensors; their orbit functions are products of linear forms); (II) a *continuous* symmetry group of the block family turns the (itself trivial, product!) target into a hard polynomial family ($\mathrm{Per}$) in the group parameters.

**Side remark (Sketch).** If $\kappa$ is the $\varepsilon\to0$ (border) notion, then uniform convergence on $U(n)$ implies coefficient convergence (bounded degree; $U(n)$ is a uniqueness set for holomorphic polynomials in the entries), so $\mathrm{Per}_n$ lies in the closure of $r$-term sums of rank-one set-multilinear tensors, and the row-flattening already gives $r\ge\mathrm{rk}\,\mathrm{flat}_{S\mid S^c}(\mathrm{Per}_n)=\binom{n}{n/2}$ (block for each $n/2$-subset $T$ of columns is an all-ones block). So in the coherent world even a plain rank method gives an exponential bound; Raz is needed only for their fixed-$\varepsilon$ variant if any. The point for us: **in the coherent world rank methods work because blocks are product states.** Stabilizer states are not.

## 2. Ingredient (II) has no stabilizer analogue

**Proposition 2.1 (Proved).** Let $G\subseteq GL(\mathbb C^{2^n})$ be a connected algebraic (or Lie) group mapping the set $\mathcal S$ of stabilizer lines to itself. Then $G$ consists of scalars.

*Proof.* $\mathcal S$ is finite, so $G\to\mathrm{Sym}(\mathcal S)$ is a continuous homomorphism to a finite group; $G$ connected implies it is trivial, so each $g$ fixes every stabilizer line. Fixing each line $\mathbb C\delta_x$ forces $g$ diagonal, $g=\mathrm{diag}(\lambda_x)$. Fixing the line of $\delta_x+\delta_y$ (a stabilizer state for all $x\ne y$) forces $\lambda_x=\lambda_y$. $\square$

So the only orbit trick available is the Clifford group, which is finite, and $C\mapsto\langle\phi\vert C\vert\psi\rangle$ carries no polynomial structure: it is a family of linear functionals of $\psi$, and the stabilizer overlap map $\psi\mapsto(\langle s\vert\psi\rangle)_{s}$ is injective, so "complexity of the overlap function" is just a re-encoding of $\psi$.

**Enlarging the block family to regain a continuous group.** One can lower-bound $\chi$ by the rank w.r.t. any family $\mathcal F\supseteq\mathcal S$. The natural algebraic hulls:

(a) $\mathcal F_{\rm loc}$ = orbit of $\mathcal S$ under local operators $\bigotimes_i T_i$, $T_i\in\mathrm{End}(\mathbb C^2)$ (the group for which formula size / partial derivatives of the set-multilinear polynomial $F_f(y)=\sum_x f(x)\prod_i y_{i,x_i}$ behave). Contains all product states.

(b) $\mathcal F_{\rm tor}$ = orbit of $\mathcal S$ under the diagonal torus $\mathrm{diag}(1,z_i)^{\otimes}$; contains $\bigotimes(\lvert0\rangle+z_i\lvert1\rangle)$.

(c) $\mathcal F_{\mathbb C}=\{e^{Q(x)}\mathbf 1_A(x)\}$, $Q$ a complex quadratic polynomial on $\{0,1\}^n$, $A$ affine: the complexification of $i^{q}\mathbf 1_A$ (full-support stabilizer states are exactly its points with $e^{\text{coeffs}}$ 4-torsion, $\pm1$ on quadratic coefficients). It is closed under the torus in (b).

**Proposition 2.2 (Proved).** $\mathrm{rk}_{\mathcal F}(D^n_2)\le n+1$ for $\mathcal F=\mathcal F_{\rm loc},\mathcal F_{\rm tor}$; border rank $\le3$. For $\mathcal F_{\mathbb C}$ the border rank of $D^n_2$ (and of $W_n$, and of every $D^n_k$) is $1$.

*Proof.* $P_t:=(\lvert0\rangle+t\lvert1\rangle)^{\otimes n}=\sum_k t^kD^n_k\in\mathcal F_{\rm tor}$; $n+1$ distinct $t$ and Vandermonde inversion give $D^n_2$ exactly; $(P_\varepsilon+P_{-\varepsilon}-2P_0)/(2\varepsilon^2)=D^n_2+O(\varepsilon^2)$ gives border $3$. For $\mathcal F_{\mathbb C}$: on the cube $e_1(x)^2=e_1(x)+2e_2(x)$ is quadratic, so $g_B(x)=e^{-B(e_1(x)-k)^2}\in\mathcal F_{\mathbb C}$ and $g_B\to\mathbf 1_{\{\lvert x\rvert=k\}}$ pointwise as $B\to+\infty$. $\square$

**Consequence.** Any lower-bound functional that is (i) subadditive and scale invariant, (ii) lower semicontinuous (e.g. the rank of a matrix depending linearly on $f$, any "border" algebraic-complexity measure), and (iii) $\le1$ on $\mathcal F_{\mathbb C}$ (i.e. torsion-blind: it does not use that phases are 4th roots of unity) certifies at most $\chi(D^n_2)\ge1$. The same holds for $W_n$, so the true bound $\chi(W_n)=\lceil n/2\rceil$ is invisible to such functionals: **every successful lower bound for $W$/Dicke must use the torsion (quantisation) of stabilizer phases.** Algebraic-complexity measures over $\mathbb C$ are by design torsion-blind unless tailored to a finite set.

## 3. Ingredient (I) fails too: in every local/algebraic measure the target is easier than the blocks

Encode $f$ as the set-multilinear polynomial $F_f(y)=\sum_x f(x)\prod_iy_{i,x_i}$, or (dehomogenised, $y_{i,0}=1,y_{i,1}=z_i$) the multilinear $P_f(z)=\sum_xf(x)z^x$. Then $P_{D^n_2}=e_2(z)$.

**Proposition 3.1 (Proved).** For every $S\subseteq[n]$ and every vector $v\in(\mathbb C^2)^{\otimes S}$, the contraction $\langle v\vert_S D^n_2\in\mathrm{span}\{D^{S^c}_2,W_{S^c},\delta_0^{S^c}\}$. Hence the partial-derivative space (all orders), every flattening, the evaluation dimension, and the shifted-partials space of $D^n_2$ have dimension $\le3$ (resp. $\le3\cdot$(number of shift monomials)).

*Proof.* $D^n_2=D^S_2\otimes\delta_0+W_S\otimes W_{S^c}+\delta_0\otimes D^{S^c}_2$ (split by how many of the two ones lie in $S$). Contract. $\square$

By contrast, for a graph state $s_G=(-1)^{x^TGx}$ (a stabilizer state) the $S\mid S^c$ flattening has rank $2^{\mathrm{rk}_{\mathbb F_2}G[S,S^c]}$, up to $2^{\min(\lvert S\rvert,n-\lvert S\rvert)}$. So in all Nisan–Wigderson / Raz / shifted-partial measures the **blocks are exponentially harder than the target**.

**Formula size (Sketch).** $e_2$ has multilinear formulas of size $O(n\log n)$ ($e_2(A\sqcup B)=e_2(A)+e_1(A)e_1(B)+e_2(B)$, $L_2(n)=2L_2(n/2)+O(n)$). A graph state whose balanced cut-ranks are $\ge m-m^{1/8}$ for most balanced partitions (a uniformly random graph, whp, since a random $m\times m$ $\mathbb F_2$-matrix has corank $O(1)$ whp) has, by Raz's theorem, multilinear formula size $n^{\Omega(\log n)}$. The template inequality $L(\psi)\le\chi(\psi)\max_sL(s)+\chi(\psi)$ is therefore vacuous; even with the best possible normalisation (each block needs $\ge n$ leaves) it yields at most $\chi\ge O(n\log n)/n=O(\log n)$.

**Proposition 3.2 (Proved; formal version of the brief's flattening barrier).** Let $\mu$ be subadditive, scale-invariant, non-increasing under all local operators $\bigotimes_iT_i$, and $\mu\le1$ on product states (e.g. on $\lvert+\rangle^{\otimes n}$ plus monotonicity). Then $\mu(\psi)\le$ tensor rank of $\psi$; for every symmetric $\psi$ (all $D^n_k$) $\mu(\psi)\le n+1$; if moreover $\mu$ is lower semicontinuous, $\mu(D^n_2)\le3$, $\mu(W_n)\le2$.

*Proof.* Prop. 2.2 (every product state is a local image of $\lvert+\rangle^{\otimes n}$); for general symmetric $\psi$ the $n+1$ states $P_t$ span the symmetric subspace. For $W_n$: $(P_\varepsilon-P_0)/\varepsilon\to W_n$. $\square$

Since $\chi(D^n_2)\ge\lceil(n-1)/2\rceil$ is already known, no local-monotone measure (flattenings, Young flattenings, Koszul–Young, partial derivatives, shifted partials of $F_f$, set-multilinear formula/ABP complexity viewed as measures) can even reach the known bound, let alone $n^{1+\epsilon}$.

## 4. Torsion-aware candidates

Sections 2–3 say: the measure must (A) be non-monotone under local operators and under the diagonal torus, and (B) exploit that stabilizer amplitudes are quantised. Candidates:

### 4.1 Rank methods relative to the finite set $\mathcal S$; Clifford averaging

A rank method: linear $M:\mathbb C^{2^n}\to\mathrm{Mat}$, bound $\chi(\psi)\ge\mathrm{rk}M_\psi/\max_{s\in\mathcal S}\mathrm{rk}M_s$.

**Lemma 4.1 (Proved).** Replacing $M$ by $M'=\bigoplus_{C\in\mathcal C_n}M\circ C$ ($\mathcal C_n$ the Clifford group mod phases) gives $\chi(\psi)\ge\mathbb E_C\,\mathrm{rk}M_{C\psi}\,/\,\mathbb E_{s\in\mathcal S}\mathrm{rk}M_s$, i.e. the normaliser may be taken to be the **average** over stabilizer states instead of the max.

*Proof.* $\mathrm{rk}M'_f=\sum_C\mathrm{rk}M_{Cf}$ is subadditive; $\mathcal C_n$ acts transitively on $\mathcal S$ with equal stabiliser sizes, so $\mathrm{rk}M'_s=\lvert\mathcal C_n\rvert\,\mathbb E_{s'}\mathrm{rk}M_{s'}$ for every $s$. $\square$

This is the only structural gain I found; it does not by itself beat the barriers: for $M$ = a fixed balanced flattening, $\mathbb E_s\mathrm{rk}M_s=\Theta(2^{n/2})$ (random stabilizer states are near-maximally entangled across a fixed cut) and $\mathbb E_C\mathrm{rk}M_{CD^n_2}\le2^{n/2}$, ratio $O(1)$. More generally, if $M$ is local-monotone, Prop. 3.2 applies to $M'$ as well only if $M'$ is local-monotone, which it is not; so Lemma 4.1 moves rank methods out of the class killed by Prop. 3.2, but I have no candidate $M$ with $\mathbb E_C\mathrm{rk}M_{C\psi}\gg\mathbb E_s\mathrm{rk}M_s$.

**Remark (Sketch).** Rank methods are *not* automatically torsion-blind: $\mathcal S$ is a finite, hence Zariski-closed, set. Dimension count: forms of degree $d$ on $\mathbb C^{2^n}$ form a space of dimension $\binom{2^n+d-1}{d}\approx2^{nd}/d!$, while $\lvert\mathcal S\rvert=2^{n^2/2+O(n)}$, so for $d\approx n/2+O(1)$ there are nonzero degree-$d$ forms vanishing on all of $\mathcal S$. A rank method whose $(R+1)$-minors lie in the ideal of $\mathcal S$ is thus not excluded by dimension; but no such determinantal structure is known, and the explicit low-degree identities of $\mathcal S$ (Gowers $U^3$ / Gross–Nezami–Walter 4th-moment identities, degree 4 in $f$) only yield rank methods on $\psi^{\otimes4}$, with bound $\chi(\psi)\ge(\mathrm{rk}M_{\psi^{\otimes4}}/R_4)^{1/4}$: a quadratic bound would need a 4-copy method certifying $n^8$. Worse, $\psi^{\otimes4}=\sum c_{j_1}\cdots c_{j_4}s_{j_1}\otimes\cdots\otimes s_{j_4}$ contains mixed terms, which do **not** satisfy the 4th-moment identities (those hold for $s^{\otimes4}$ only), so $R_4$ must be the max over arbitrary 4-fold products of stabilizer states and the identities buy nothing (polarisation kills them). **False** as a route, in this naive form.

### 4.2 Algebraic structure over $\mathbb Z[i]$: reductions and the $(1-i)$-adic graded symbol

**Lemma 4.2 (Proved).** If $\psi$ has entries in $\mathbb Q(i)$ and $\chi(\psi)=r$, there is an $r$-term decomposition $\sum_ja_js_j=N\psi$ with $s_j=i^{q_j}\mathbf 1_{A_j}$ (entries in $\mathbb Z[i]$), $a_j,N\in\mathbb Z[i]$, $\gcd(a_1,\dots,a_r,N)=1$.

*Proof.* In a minimal decomposition the $s_j$ are linearly independent (else drop one), so the coefficient vector is the unique solution of a linear system over $\mathbb Q(i)$; clear denominators in the PID $\mathbb Z[i]$. $\square$

**Proposition 4.3 (Proved, fixed $n$).** For all but finitely many primes $\pi$ of $\mathbb Z[i]$, the rank over the residue field, $\chi_{\mathbb F_\pi}(\psi)$ (stabilizer states reduced mod $\pi$), equals $\chi(\psi)$. The only prime whose reduction changes the structure is $\pi=1+i$, where $i\equiv1$ and $s_j\mapsto\mathbf 1_{A_j}$ (the $\mathbb F_2$-shadow, capped at $n/2$ per the brief; and it gives nothing at all when $(1+i)\mid N$).

*Proof.* "$\chi\le r$" is a finite disjunction, over $r$-tuples of stabilizer states, of "the rank of a fixed $\mathbb Z[i]$-matrix equals the rank of it augmented by $\psi$"; each such rank statement is preserved under reduction mod $\pi$ for $\pi$ not dividing finitely many nonzero minors. $\square$

So finite-field versions of the problem are **the same problem** for odd characteristic (no char-$p$ polynomial-method gain is possible for fixed $n$ except via $n$-uniformity), and characteristic 2 collapses the phases.

**The graded symbol (Proved computation; curiosity).** For $f:\{0,1\}^n\to\mathbb Z[i]$ with multilinear coefficients $\hat f_S$, let $v$ be the $(1-i)$-adic valuation and $w(f)=\max_S(\lvert S\rvert-v(\hat f_S))$. Then $w(fg)\le w(f)+w(g)$, and the top symbol $\mathrm{gr}(f)=\sum_{\lvert S\rvert-v(\hat f_S)=w}\overline{\hat f_S/(1-i)^{\lvert S\rvert-w}}\,x^S$ is multiplicative into the square-zero algebra $\mathbb F_2[x]/(x_1^2,\dots,x_n^2)$ (overlapping supports lose valuation). Factor by factor ($i^{x_j}=1+(i-1)x_j$, $(-1)^{x_ix_j}=1-2x_ix_j$, $v(2)=2$): $w(i^{q})=0$ and
$$\mathrm{gr}(i^{q})=\sum_{S}\det\nolimits_{\mathbb F_2}B[S]\,x^S,$$
where $B$ is the symmetric $\mathbb F_2$-matrix with diagonal $a_j\bmod2$ (linear $\mathbb Z_4$-coefficients) and off-diagonal $b_{ij}$ (because the coefficient counts, mod 2, covers of $S$ by loops and edges, i.e. involutions, and non-involutive permutations cancel in pairs in $\det$ over $\mathbb F_2$). So the associated graded of a quadratic phase is the **principal-minor polynomial** of a symmetric $\mathbb F_2$-matrix. Also $w(\mathbf 1_A)\le\mathrm{codim}A$, $w(\delta_y)=n$, $\mathrm{gr}(\delta_0)=x^{[n]}$, and for $n\equiv2,3\pmod4$, $w(\mathbf 1_{\Lambda_2})=n$ with $\mathrm{gr}=x^{[n]}$ (coefficients $(-1)^k\binom k2$).

Why it does not count terms: from $\sum a_js_j=N\psi$ one gets only $w(\psi)-v(N)\le\max_j(w(s_j)-v(a_j))$, plus, if no top-layer cancellation, $\mathrm{gr}$ identities that a single basis state already satisfies. Top-layer cancellations can recur at every level, which is exactly the amplitude-accounting / conditioning barrier (route 6). **Capped** (one-term information), as the brief's $\mathbb F_2$-shadow.

### 4.3 Continuous families that are not groups

Substitute for (II): Pauli rotations $R_P(\theta)=\cos\theta\,I+i\sin\theta\,P$ map a stabilizer state to a sum of $\le2$ stabilizer states, so $\theta\mapsto\langle\phi\vert R_{P_1}(\theta_1)\cdots R_{P_k}(\theta_k)\vert s\rangle$ is a multilinear polynomial in $(\cos\theta_l,\sin\theta_l)$ with $\le2^k$ terms. **(Proved, trivial.)** Its coefficients are $\langle\phi\vert P_{T}\vert\psi\rangle$ ($P_T$ ordered products over $T\subseteq[k]$), i.e. a fixed linear image of $\psi$; so any complexity measure of this polynomial family is a measure of $\psi$ precomposed with a linear map, and the dichotomy of §§2–3 reapplies (either torsion-blind and closed, or local-type and capped, or not algebraic at all). No hard polynomial like $\mathrm{Per}$ can appear because the block family has no parameters: unlike $\lvert\alpha\rangle$, a stabilizer state has no continuous moduli.

## 5. What a genuine transplant would need

Reformulation (**Proved**, definitional): $\chi(D^n_2)$ is the minimal top fan-in of an exact depth-2 representation
$$\mathbf 1_{\{\lvert x\rvert=2\}}=\sum_{j\le r}c_j\,i^{q_j(x)}\,\mathbf 1_{A_j}(x),\qquad c_j\in\mathbb C,$$
i.e. a weighted-SUM of "$\mathbb Z_4$-quadratic phase $\times$ AND-of-parities" gates. In Boolean-circuit language this is an exact $\mathrm{SUM}\circ(\mathrm{MOD}_4\circ\mathrm{AND}_2\cdot\mathrm{AND}\circ\mathrm{XOR})$ representation with unbounded complex weights. Lower bounds for exact weighted sums of degree-2 (non-classical) phases computing an explicit symmetric function are, as far as I know, open beyond linear; the degree-1 analogue (Fourier sparsity, $\mathbf 1_{\Lambda_2}$ has $\approx2^n$ nonzero coefficients since the Krawtchouk value $K_2(k)=((n-2k)^2-n)/2$ vanishes for at most two $k$) is trivial via a *rank* (support size) argument, and the step from degree 1 to degree 2 is precisely where every rank method loses (§3, §4.1): the Fourier support of a quadratic phase is full. The known way past rank methods for weighted sums is correlation + $\ell_1$ control of weights, which is the amplitude/conditioning barrier.

Hence a transplant needs a measure that is simultaneously (A) not monotone under local operators or the diagonal torus (Prop. 2.2, 3.2), (B) not lower semicontinuous on the complexification $\mathcal F_{\mathbb C}$ (Prop. 2.2: border rank 1), (C) not a single-prime reduction (Prop. 4.3). Algebraic-complexity lower-bound technology (partial derivatives, shifted partials, Raz's partition rank, evaluation dimension, formula size) fails (A) or (B) by construction. **Conjecture (weak, heuristic):** every "algebraic" (Zariski-closed, $\mathbb C$-linear-rank) measure $\mu$ whose normaliser is invariant under the Clifford group certifies at most $O(n)$ for $D^n_2$. I could not prove it; the obstruction is the dimension count of §4.1 (degree-$\approx n/2$ forms vanishing on $\mathcal S$ exist), which leaves room in principle.

## Summary

**Mechanism of Cottier–Chabaud (read, reconstructed).** Coherent states are rank-one tensors closed under the continuous group of passive linear optics; $\langle1^n\vert U\vert\alpha\rangle\propto\prod_i(U\alpha)_i$, and $\langle1^n\vert U\vert1^n\rangle=\mathrm{Per}(U)$. So an $r$-term decomposition gives a $\Sigma\Pi\Sigma$ multilinear formula of size $rn^2$ for (a limit of) $\mathrm{Per}$; a border version of Raz's multilinear-formula bound gives $n^{\Omega(\log n)}$. Two ingredients are used: (I) the blocks are algebraically trivial; (II) a continuous symmetry turns the trivial target into $\mathrm{Per}$. (Side remark, Sketch: if $\kappa$ is the border notion, the row-flattening already gives $\binom{n}{n/2}$.)

**Results.**
- Prop. 2.1 (**Proved**): no connected group other than scalars preserves the stabilizer set, so ingredient (II) has no analogue; §4.3 (**Proved**, trivial): Pauli-rotation families only re-encode $\psi$ linearly.
- Prop. 2.2 (**Proved**): with the natural algebraic hulls of $\mathcal S$ (local orbit, torus orbit, complex quadratic exponentials $e^{Q}\mathbf 1_A$), $D^n_2$ has rank $\le n+1$ and border rank $\le3$, resp. **border rank 1** ($e^{-B(e_1-2)^2}\to\mathbf 1_{\Lambda_2}$). So every lower-semicontinuous torsion-blind measure certifies nothing, even for $W_n$. Any lower bound must use the quantisation of the phases.
- Prop. 3.1 (**Proved**): all contractions of $D^n_2$ lie in a 3-dimensional space, so partial derivatives, flattenings, evaluation dimension and shifted partials of $D^n_2$ are $O(1)$, while graph states reach $2^{n/2}$. Multilinear formula size: $e_2$ is $O(n\log n)$, random graph states are $n^{\Omega(\log n)}$ (**Sketch**, via Raz). The target is easier than the blocks: the template goes the wrong way.
- Prop. 3.2 (**Proved**): every subadditive, local-operator-monotone measure normalised on product states is at most the tensor rank ($\le n+1$ for every symmetric state; $\le3$ for $D^n_2$ if lower semicontinuous). This is a precise form of the brief's flattening barrier, and it is below the known $\lceil(n-1)/2\rceil$.
- Lemma 4.1 (**Proved**): rank methods may be Clifford-averaged, so they can be normalised by the *average* stabilizer rank rather than the max. This is the only positive structural statement; I found no $M$ that exploits it.
- Lemma 4.2 / Prop. 4.3 (**Proved**): coefficients can be taken in $\mathbb Q(i)$. For fixed $n$, reducing mod an odd prime gives the same problem; mod $1+i$ gives the $\mathbb F_2$-shadow (capped).
- Graded symbol (**Proved** computation): the $(1-i)$-adic associated graded of $i^{q}$ is the principal-minor polynomial $\sum_S\det_{\mathbb F_2}B[S]x^S$ in $\mathbb F_2[x]/(x_j^2)$. It gives only one-term (valuation) information, and cancellations are exactly the amplitude-accounting barrier: **capped**.
- 4th-moment/GNW identities as rank methods on $\psi^{\otimes4}$: **False** as a route. The mixed terms $s_{j_1}\otimes\cdots\otimes s_{j_4}$ do not satisfy the identities, and there is a 4th-root loss.

**Verdict.** The algebraic-complexity template does not transplant. Both of its ingredients fail provably, and all standard algebraic measures are capped at $O(1)$ (lower-semicontinuous ones) or $n+1$ (local-monotone ones) on $D^n_2$, which is below what is already known. $e_2$ being easy is not a technicality. In every $\mathbb C$-algebraic model, $D^n_2$ is simpler than a typical stabilizer state. The only complexity of $D^n_2$ is relative to the $\mathbb Z_4$-torsion of stabilizer phases.

**Most promising next step (if any).** A non-closed, torsion-sensitive rank method: a linear $M$ whose $(R+1)$-minors lie in the ideal of the finite set $\mathcal S$, but not in that of its complexification. Such $M$ are not excluded by dimension count (§4.1 remark), and Lemma 4.1 allows Clifford-averaged normalisation. Proving the weak Conjecture of §5 (Clifford-invariant closed rank methods give $O(n)$) would close the route completely.


