# Route 40: an adversary for the Stabilizer Condition Number Conjecture (SCNC)

Pure reasoning, no computation, no Bash. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

**SCNC** (route 23, `23-hybrid.md` §13–14). Let $s_1,\dots,s_m$ be independent normalised stabilizer states such that no two share a stabilizer with nonzero $X$-part. Then $\lambda_{\min}(G)\ge m^{-O(1)}$. Two readings:
- *weak:* the condition applies only to non-orthogonal pairs, which are then pure-$Z$;
- *strong:* $\mathcal L_k\cap\mathcal L_l$ contains no element with nonzero $X$-part, signs ignored.

Route 23 needs only a weak multi-scale form: no cluster of $\le r$ such states of dimension $O(\sqrt m)$ with $\lambda_{\min}<r^22^{-0.87\sqrt m}$.

## Plan
1. Exact Gram structure under the hypothesis.
2. Candidates: lines (paths, trees, expanders); full-support quadratic families; flat plus points and its compressions; nested flags; iterated sieves.
3. For each, bound $\lambda_{\min}$ by hand.
4. Either a counterexample, or the invariant that seems to force polynomial conditioning.

## Log

### Entry 1. What the hypothesis does to the Gram matrix (Proved)

Write $s_k=2^{-d_k/2}\omega_k\mathbf 1_{A_k}$, $A_k=v_k+L_k$, with $\omega_k=i^{\ell_k}(-1)^{q_k}$.

**Lemma 1.1.**
- If $A_k\cap A_l=\emptyset$, then $G_{kl}=0$.
- Otherwise put $M=L_k\cap L_l$ and let $\rho=\bar\omega_k\omega_l$ restricted to the $m$-flat $A_k\cap A_l$, with $m=\dim M$. Then $G_{kl}=2^{-(d_k+d_l)/2}\sum_{x\in A_k\cap A_l}\rho(x)$.
- The pair shares a signed stabilizer with nonzero $X$-part (weak violation) iff $\rho$ is multiplicative along some $u\in M\setminus0$ with factor $+1$.
- It shares one up to sign (strong violation) iff $\rho(x+u)/\rho(x)$ is constant for some $u\ne0$, i.e. iff the symmetric Hessian of $\rho$ on $M$ is degenerate.
- Under the strong hypothesis the Hessian of $\rho$ is nondegenerate, so $\lvert\sum_{A_k\cap A_l}\rho\rvert=2^{m/2}$ exactly (Gauss sum of a nondegenerate $\mathbb Z_4$-valued quadratic), and
$$\lvert G_{kl}\rvert=2^{-(d_k+d_l-m)/2}=2^{-\dim(L_k+L_l)/2}.$$
- Under the weak hypothesis the same holds for non-orthogonal pairs. Degenerate pairs are then orthogonal: the character sum vanishes when $\rho$ is multiplicative with factor $\ne1$ along the radical.

**Corollary 1.2 (classical shadow).** Under the strong hypothesis, $\lvert G_{kl}\rvert^2=\langle p_k,p_l\rangle$ for all $k,l$, where $p_k=\lvert s_k\rvert^2=2^{-d_k}\mathbf 1_{A_k}$. Indeed $\langle p_k,p_l\rangle=2^{m-d_k-d_l}$ if the supports meet, and $0$ otherwise. So $G\circ\bar G=P$ is the Gram matrix of the nonnegative vectors $p_k$. **All moduli are fixed by the flats; only the phases are free** (route 23's remark, made exact).

**Remark (the relevant scale).**
- Row $k$ has off-diagonal mass $\le(m-1)2^{-d_k/2}$.
- So terms of dimension $>2\log_2m+2$ are Gershgorin-decoupled and never cause ill-conditioning. A counterexample must live at dimension $\le2\log_2m+O(1)$.
- Its union of supports then has $\le m\cdot4m^2=\mathrm{poly}(m)$ points. **Only $\mathrm{poly}(m)$-size local configurations matter.**

### Entry 2. Line families: paths, trees, expanders (Proved/Sketch)

**Setting.** Lines $e=\{p,q\}$ with states $(\delta_p+\omega_e\delta_q)/\sqrt2$.
- Two lines through one common point: $L\cap L'=0$, a pure-$Z$ pair, overlap $\pm\tfrac12$ or $\pm\tfrac i2$.
- Parallel lines share $X^{u}$, which violates the strong form and is allowed by the weak form only if the pair is orthogonal.

So a line family is a graph $\Gamma$ on points with complex unit "gains", and $G=\tfrac12B^*B$, where $B$ is the gain incidence matrix (points $\times$ lines, entries $1,\omega_e$).

**Consequences.**
- $\lambda_{\min}(G)=\tfrac12\lambda_{\min}(B^*B)$. Independence means $B$ has full column rank: each component is a tree, or has exactly one cycle of unbalanced gain.
- For a tree, $\lambda_{\min}(B^*B)$ equals the algebraic connectivity $a(\Gamma)\ge4/(\lvert V\rvert\,\mathrm{diam})\ge4/\lvert V\rvert^2$. For an unbalanced unicyclic component, the gain Laplacian has $\lambda_1\ge h^2/(2\Delta_{\max})$ with frustration Cheeger constant $h\ge$ (cycle gain defect)$/\lvert V\rvert$. The defect is $\lvert1-\prod\omega\rvert\ge\sqrt2$ for units (Sketch; the standard signed-graph Cheeger inequality).
- So **line families have $\lambda_{\min}\ge m^{-3}$ up to constants**. The path attains $\Theta(m^{-2})$ (route 23, Prop 12.1). Expanders are well-conditioned.

**Why the spectrum stays polynomial: amplitude flow.** In a near-null vector $v=\sum c_es_e$, every point $x$ satisfies
$$\Big\lvert\sum_{e\ni x}c_e\,\omega_e(x)\Big\rvert=\sqrt2\,\lvert v(x)\rvert,$$
i.e. the $c_e$ form an approximate flow with gains. A flow in a graph grows at most linearly along paths and doubles only by branching. Branching costs terms, so amplification is polynomial in $m$.

### Entry 3. Full-support quadratic families (Proved)

All $A_k=\mathbb F_2^n$.
- Strong hypothesis: all relative Hessians $\beta_k+\beta_l$ are nondegenerate (a rank-metric code, e.g. Kerdock-type). Then $\lvert G_{kl}\rvert=2^{-n/2}$ and $\lambda_{\min}\ge1-(m-1)2^{-n/2}$. Polynomial ill-conditioning would need $m\gtrsim2^{n/2}$.
- The coordinator's "pairwise **degenerate** but non-shared-$X$ differences": by Lemma 1.1 such a pair is exactly an *orthogonal* pair ($\rho$ multiplicative with factor $\ne1$ along the radical). Those contribute 0 to $G$, so they only help. The Gram matrix is $I+E$ with $E$ supported on the nondegenerate pairs and $\lvert E\rvert\le2^{-n/2}$.
- Mixing full-support terms of different $n$ is the same thing at a smaller $n$.

**No counterexample here.** Well-conditioned unless $m$ is exponential in the dimension.

### Entry 4. Flat plus points, and compressing the points (Proved/Sketch)

**4.1.** Take a flat $E$ of dimension $e$ with $\hat\omega_E$, and points $P\subseteq E$. All pairs are pure-$Z$ (strong form: points have Lagrangian $L_Z$, and the flat shares only $Z$'s with them). Then
$$G=\begin{pmatrix}1&w^*\\ w&I\end{pmatrix},\ \lvert w_p\rvert=2^{-e/2}\ \Rightarrow\ \lambda_{\min}=1-\sqrt{\lvert P\rvert}\,2^{-e/2}.$$
- It is independent iff $\lvert P\rvert<2^e$.
- With $\lvert P\rvert=2^e-j$: $\lambda_{\min}=1-\sqrt{1-j2^{-e}}\ge j2^{-e-1}\ge\frac1{2m}$.
- **Polynomial in $m$.** Exponential ill-conditioning costs $2^e$ terms (route 23 Ex. 13.6).

**4.2 Compressing the points: replace them by pure-$Z$ sub-flats.** For any $F\subseteq E$ pure-$Z$ with $E$, Lemma 1.1 gives $\lvert\langle\hat\omega_E,s_F\rangle\rvert=2^{-\dim(L_E+L_F)/2}=2^{-e/2}$, whatever $\dim F$ is. So:
- Every pure-$Z$ companion of $E$ inside $E$ sees it at the minimal overlap $2^{-e/2}$.
- Let $\mathcal F$ be the companions, $\lambda'=\lambda_{\min}(G_{\mathcal F})$, and $v$ the bottom eigenvector of $\{E\}\cup\mathcal F$, normalised with $c_E=1$ (the $E$-coefficient is not negligible when $\lambda$ is small; see the peeling argument in 4.3). Then
$$1-\sqrt{\lambda(\lvert\mathcal F\rvert+1)}\ \le\ \Big\lvert\langle\hat\omega_E,\textstyle\sum_{\mathcal F}c_ks_k\rangle\Big\rvert\ \le\ 2^{-e/2}\lVert c\rVert_1\ \le\ 2^{-e/2}\sqrt{\lvert\mathcal F\rvert/\lambda'}\ \lVert\textstyle\sum c_ks_k\rVert .$$
- Hence $\lambda'\lesssim\lvert\mathcal F\rvert2^{-e}$. **To make $E$ nearly dependent on few companions, the companions must already be ill-conditioned at level $m2^{-e}$** (route 23 Lemma 11.1, in this form).

This is self-similar: each level down needs an ill-conditioned family at the finer scale, and the recursion bottoms out at points or lines, which cost exponentially many terms (4.1) or give only polynomial conditioning (Entry 2). **No compression found.**

### Entry 5. Nested flags and dimension climbing (Proved + Sketch)

**5.1 The flag.** Take $A_0\subset A_1\subset\dots\subset A_D$ with $\dim A_k=k$ and phases pure-$Z$ pairwise, so relative Hessians are nondegenerate on $A_j$ for $j<k$. Then $\lvert G_{jk}\rvert=2^{-\max(j,k)/2}$.

*Peeling bound (Proved).* Let $v=\sum c_ks_k$, $t_k:=\lvert c_k\rvert2^{-k/2}$ (pointwise amplitude), and $R_k=A_k\setminus A_{k-1}$, a coset of dimension $k-1$. On $R_k$ only $s_k,\dots,s_D$ live, so
$$\lVert v\vert_{R_k}\rVert=\Big\lVert c_ks_k+\sum_{j>k}c_js_j\Big\rVert_{R_k}\ \ge\ t_k\,2^{(k-1)/2}-\Big\lVert\sum_{j>k}c_js_j\vert_{R_k}\Big\rVert .$$
- The subtracted term is itself a combination of $D-k$ states that are pure-$Z$ against $s_k$ on $R_k$.
- By 4.2 it can match $c_ks_k$ on $R_k$ only if $D-k\gtrsim2^{(k-1)}\lambda'$.
- Hence for $k>2\log_2D+O(1)$: $t_k2^{(k-1)/2}\le O(\lVert v\rVert)+O\big(\sum_{j>k}t_j2^{(j-1)/2}\cdot\sqrt{D}\,2^{-(k-1)/2}\big)$. Inductively from the top, $\lvert c_k\rvert\le O(\sqrt D)^{D-k}\lVert v\rVert$ in the worst case.
- This is where an adversary would hope to amplify.

*But amplification needs cancellation, and cancellation needs matching.* Take $k>2\log_2(D)+2$. The sum of the higher terms restricted to $R_k$ has overlap $\le2^{-(k-1)/2}$-scaled with $s_k$ per term (Lemma 1.1 applied to the restriction; the relative Hessian stays nondegenerate on the coset intersection). So it cannot cancel $c_ks_k$ on $R_k$ beyond a factor $1-D2^{-(k-1)}$. Hence at high levels $t_k2^{(k-1)/2}\lesssim\lVert v\rVert$, i.e. **no amplification at dimensions above $2\log_2D$**. Below that, the at most $2\log_2D$ low levels amplify by at most $2^{O(\log D)}\cdot O(1)^{O(\log D)}=D^{O(1)}$. **Flags are polynomially conditioned (Sketch; the constant in the exponent is not tracked).**

**5.2 Climbing down.** An adversary could alternate: climb up to dimension $d$ (coefficient $\lvert c\rvert=t2^{d/2}$ at fixed pointwise amplitude $t$), then cancel at level $d$ with many low-dimensional terms. But cancelling a $d$-flat's amplitude needs $\gtrsim2^d$ low terms, or an ill-conditioned low family (4.2). Each climb therefore buys a factor $2^{d/2}$ in $\lvert c\rvert$ and costs $2^d$ terms, or recursion. **Net: $\lambda\gtrsim m^{-O(1)}$ on every configuration I could assemble.**

### Entry 6. Iterated sieves and nested sieve towers (Proved)

- **Sieve pairs.** $\hat{\mathbf 1}_V$ and $(-1)^{e_2}\hat{\mathbf 1}_V$ on $V=V_{\rm even}(S)$. The relative Hessian of $e_2$ on $V_{\rm even}(S)$ is $x\cdot y$ (as $\lvert x\rvert\lvert y\rvert\equiv0$), whose radical is $V\cap V^\perp\ni1_S$ for even $\lvert S\rvert$. So the pair shares $X^{1_S}$ with opposite signs: orthogonal, and excluded in the strong form. For odd $\lvert S\rvert$ the radical is $0$, the pair is pure-$Z$, and the overlap is $2^{-(\lvert S\rvert-1)/2}$: tiny.
- **Packings (route 23 §14).** Sieves meeting only at $0$: Gram $\tfrac{31}{32}I+\tfrac1{32}uu^*$ plus junk-line coupling of norm $\le\tfrac14$. So $\lambda_{\min}>0.7$.
- **Towers.** Sieves on nested even spaces $V_{\rm even}(S_1)\subset V_{\rm even}(S_2)\subset\cdots$ with $\lvert S_{k+1}\rvert=\lvert S_k\rvert+1$. Consecutive terms meet in $V_{\rm even}(S_k)$ and the relative phase is $e_2(x_{S_k})$ against an $e_2$ on the larger set, i.e. difference $x_{\rm new}\cdot\lvert x_{S_k}\rvert\equiv0$ on the intersection. So the relative Hessian is **zero** there, and the pair shares all $X^u$, $u\in V_{\rm even}(S_k)$. Excluded (strong), or with sign twists orthogonal (weak). Towers either violate the hypothesis or decouple.

### Entry 7. (SUPERSEDED by Entry 8) Heuristic "no counterexample" conclusion

*The flow heuristic below is wrong for hypergraphs. Entry 8 gives a counterexample with dimensions $\le2$.*

Nothing I built is super-polynomially ill-conditioned: lines ($m^{-2}$ to $m^{-3}$), full-support families ($\ge1-m2^{-n/2}$), flat plus points ($\ge1/(2m)$), compressed flats (reduces to a finer ill-conditioned family), flags and climbing chains ($m^{-O(1)}$, Sketch), sieve packings and towers (well-conditioned, or excluded by the hypothesis).

**The invariant that seems to force it (hint for route 23).** Two facts together:
1. **Minimal-overlap rigidity (Lemma 1.1).** Under the hypothesis every nonzero Gram entry has the *smallest* modulus its flats allow, $2^{-\dim(L_k+L_l)/2}$. Equivalently, on every intersection $A_k\cap A_l$ the relative phase is a nondegenerate quadratic. So two terms cancel each other on at most a quadric level set of their intersection, never on a sub-flat of dimension $\ge1$: the zero set of $1+a\rho$ with $\rho$ nondegenerate has at most $2^{m-1}+2^{m/2-1}$ points and contains no line.
2. **Amplitude flow.** In a near-null combination, the pointwise amplitudes $t_k=\lvert c_k\rvert2^{-d_k/2}$ satisfy the flow inequality $t_k\le\sum_{l\ne k,\,A_l\ni x}t_l+\lvert v(x)\rvert\,2^{?}$ at every point of $A_k$. By fact 1, for each pair only a level-set fraction of points can be balanced by that pair alone.

   The coefficients relate as $\lvert c_k\rvert=t_k2^{d_k/2}$, and only dimensions $\le2\log_2m$ matter (Entry 1 remark). So coefficient amplification splits into:
   - a graph-like flow part, polynomially conditioned (Entry 2);
   - a dimension-climbing part, bounded by $2^{(2\log_2m)/2}=m$ per climb, with every climb paid for by $2^{d}$ terms or a recursion (4.2).

**Conjecture 7.1 (quantitative SCNC; my guess).** $\lambda_{\min}\ge c\,m^{-3}$ under the strong hypothesis, and $\lambda_{\min}\ge c\,m^{-4}$ under the weak one. The path gives $m^{-2}$.

**Proof sketch to try.** Induct on the maximum dimension $D\le2\log_2m$. Peel the top-dimension terms using the level-set bound of fact 1: each point of a top term must be covered by a third term on a $\ge\tfrac14$ fraction of its support. Charge the resulting "cancellation hypergraph" by a gain-Laplacian bound. The one missing lemma is:

> **Lemma 7.2 (no small circuits; Conjecture).** Under the strong hypothesis, an exact linear dependency among stabilizer states that includes a term of dimension $d$ has at least $2^{d/2}$ terms.

Lemma 7.2 is what excludes compressed flat-plus-points and would make the recursion in 4.2 terminate. Evidence: flat plus points has circuits of size $2^d+1$, lines have circuits of size equal to cycle lengths (with $d=1$), and I found no circuit of size below $2^{d/2}$.

### Entry 8. COUNTEREXAMPLE: a Fibonacci chain of planes (Proved)

(The coordinator's target is (W): independent families of $\le m$ states of dimension $\le0.86\sqrt m$, every non-orthogonal pair pure-$Z$, should have $\lambda_{\min}\ge4m^22^{-0.86\sqrt m}$.)

**Why graphs are safe and hypergraphs are not.** A line touches 2 points. At a point shared by lines, the amplitude equation is a flow equation, and flows on graphs are polynomially conditioned (Entry 2). A plane touches 4 points. If three of them are points of a chain and the fourth is a private point, the amplitude equation along the chain becomes a **second-order linear recurrence** with unit coefficients. Its characteristic roots can lie off the unit circle, so the null vector grows geometrically. The private points and the two far-end points are then absorbed exactly by point terms.

**Construction.** Fix $N\ge2$. Take $N+2$ linearly independent vectors in $\mathbb F_2^{N+2}$ and call them $s_0,\dots,s_{N-1}$ (the seeds), $z_N$ and $z_{N+1}$. Define downwards
$$z_k:=z_{k+1}+z_{k+2}+s_k\qquad(k=N-1,\dots,0),$$
and put $P_k=\{z_k,z_{k+1},z_{k+2},s_k\}$.
- *Planes.* The four points sum to $0$.
- *Distinctness.* In the seed basis, $z_k$ contains $s_k$, while every $z_{k'}$ with $k'>k$ involves only seeds $s_i$ with $i\ge k'$ (plus $z_N,z_{N+1}$). So all $z$'s are distinct, distinct from the seeds, and $z_{k+1}+z_{k+2}\ne0$. Each $P_k$ is an affine plane (4 distinct points with sum $0$).
- *Incidences.* $z_j$ lies exactly in $P_j,P_{j-1},P_{j-2}$ (those that exist). $s_k$ lies only in $P_k$. $z_N\in P_{N-1},P_{N-2}$ and $z_{N+1}\in P_{N-1}$.

**States.** $\hat P_k=\tfrac12\big(\epsilon_0\delta_{z_k}+\epsilon_1\delta_{z_{k+1}}+\epsilon_2\delta_{z_{k+2}}+\epsilon_3\delta_{s_k}\big)$ with units $\epsilon$ satisfying $\prod\epsilon\in\{\pm1\}$, the plane condition. Add point states $\delta_{s_k}$ ($k<N$), $\delta_{z_N}$ and $\delta_{z_{N+1}}$. That gives **$m=2N+2$ states, all of dimension $\le2$.** Two choices of pattern:
- (A) $\epsilon=(1,-1,-1,\pm1)$;
- (B) $\epsilon=(1,1,i,\pm i)$ (then $\prod\epsilon=i\cdot(\pm i)=\mp1$ ✓).

**Hypothesis check.** Consider every pair.
- $P_k,P_{k+1}$ share the line $\{z_{k+1},z_{k+2}\}$. Their overlap is $\tfrac14(\bar\epsilon_1\epsilon_0+\bar\epsilon_2\epsilon_1)$.
  - (A): $\tfrac14\big((-1)(1)+(-1)(-1)\big)=0$, so the pair is **orthogonal**, which is allowed by the weak form (W).
  - (B): $\tfrac14(1-i)\ne0$. The relative phase on the line has ratio $\epsilon_0\epsilon_2/\epsilon_1^2=i$, so the $1\times1$ relative Hessian is nondegenerate: **pure-$Z$ in the strong sense**. Indeed $u^T(\beta_k+\beta_{k+1})u=1$ for $u=z_{k+1}+z_{k+2}$, so no common element with $X$-part $u$, even up to sign. The overlap modulus is $2^{-3/2}=2^{-\dim(D_k+D_{k+1})/2}$, as Lemma 1.1 predicts.
- $P_k,P_{k+2}$ share exactly $z_{k+2}$. If $u\in D_k\cap D_{k+2}$ were nonzero, $z_{k+2}+u$ would be a second common point. So the pair is pure-$Z$ (strong form).
- $P_k,P_l$ with $\lvert k-l\rvert\ge3$: disjoint, hence orthogonal. In the strong form, $D_k=\{0,\ z_{k+2}+s_k,\ z_{k+1}+s_k,\ z_{k+1}+z_{k+2}\}$. The first two directions contain $s_k$, and the third has lowest seed index $k+1$, so $D_k\cap D_l=0$ for $k\ne l$. **No shared $X$-part, even up to sign.**
- Point versus plane, and point versus point: the point Lagrangian is $L_Z$, so these pairs are pure-$Z$ or disjoint.

So (B) satisfies the **strong** hypothesis and (A) the **weak** hypothesis (W).

**Independence.** Order the rows as $z_0,\dots,z_{N-1}$ then the boundary points $s_k,z_N,z_{N+1}$, and the columns as $P_0,\dots,P_{N-1}$ then the point states. The matrix is block lower triangular: $(z_j,P_k)\ne0$ only for $j\in\{k,k+1,k+2\}$, the diagonal entries are $\tfrac12\epsilon_0$, and the point block is the identity. Its determinant is $\ne0$, so the family is **independent**.

**The near-null vector.** Put $c_0=c_1=1$ and
- (A) $c_j=c_{j-1}+c_{j-2}$ (Fibonacci);
- (B) $c_j=-c_{j-1}-ic_{j-2}$.

Take $v=\sum_{k<N}c_k\hat P_k+(\text{point terms chosen to cancel exactly at } s_k,z_N,z_{N+1})$. Then:
- at $z_j$, $2\le j<N$: $v(z_j)=\tfrac12(\epsilon_0c_j+\epsilon_1c_{j-1}+\epsilon_2c_{j-2})=0$ by the recurrence;
- at $z_1$: $\tfrac12(\epsilon_0c_1+\epsilon_1c_0)=0$ in (A) ($1-1$). In (B) set $c_1=-c_0$ instead;
- at $z_0$: $v=\tfrac12\epsilon_0c_0$.

Hence $\lVert v\rVert=\tfrac12$ while $\lVert c\rVert\ge\lvert c_{N-1}\rvert$.
- (A): $\lvert c_{N-1}\rvert=F_N\approx\varphi^N/\sqrt5$.
- (B): the characteristic polynomial $x^2+x+i$ has roots of modulus $\approx1.443$ and $\approx0.693$ (numerically $-1.30+0.625i$ and $0.30-0.625i$; product $i$, sum $-1$, and they cannot both be unimodular). Generic initial data therefore grow like $1.443^N$; with $c_0=1$, $c_1=-1$ the dominant component is nonzero.

Therefore
$$\lambda_{\min}(G)\ \le\ \frac{\lVert v\rVert^2}{\lVert c\rVert^2}\ \le\ \tfrac54\,\varphi^{-2N}\approx\tfrac54\,\varphi^{-m}\quad\text{(A)},\qquad\lambda_{\min}(G)\le O(1.443^{-m})\quad\text{(B)} .$$

**Theorem 8.1.** For every $m=2N+2$ there is an independent family of $m$ stabilizer states of dimension $\le2$ with $\lambda_{\min}\le\tfrac54\varphi^{-(m-2)}$, in which every non-orthogonal pair is pure-$Z$. Variant (B) satisfies even the strong hypothesis (no two states share a stabilizer with nonzero $X$-part, up to sign), with $\lambda_{\min}=O(1.443^{-m})$.
- **SCNC is FALSE**, in both the weak and the strong form.
- **(W) is FALSE**: $\tfrac54\varphi^{-m}<4m^22^{-0.86\sqrt m}$ for all large $m$, and the dimension constraint $\le0.86\sqrt m$ holds trivially.

**What this does and does not break in route 23.**
- It refutes the stated hypothesis (W), so Cor 7.3 cannot be closed by SCNC or (W).
- Theorem 13.4 actually requires more: at every scale $a$, the ill-conditioned cluster must contain a term of dimension $\ge a+2$, and it must absorb $\mu'>1/4$ of the far part's projection. The Fibonacci chain has dimension $\le2$, so as it stands it is only a residual candidate at scales $a\le0$.
- Lifting it (Sketch, not verified): replace $P_k$ by a $d$-flat containing $z_k,z_{k+1},z_{k+2}$ plus $2^d-3$ private seed points. The recurrence is unchanged and each flat needs $2^d-3$ point terms. At dimension $d\approx\sqrt m$ this costs $2^{\sqrt m}$ terms, so the lift is *not* cheap. **A corrected hypothesis could require the ill-conditioning to be carried by terms of large dimension.** For example: "every cluster whose bottom eigenvector puts weight $\ge\eta$ on terms of dimension $\ge D$ has $\lambda\ge m^{-O(1)}2^{-O(?)}$". I have not tested such a form.

### Entry 9. The Fibonacci chain also refutes the repaired target (W$_5$) (Proved)

(Coordinator update: route 23 refuted (W)/SCNC independently with the dyadic chain, §15–17, which is nested and is killed by R5. The repaired target (W$_5$) asks: non-orthogonal pairs have $X(\mathcal I)=0$, orthogonal pairs have $\dim X(\mathcal I)\le1$, and there is no R5 move, i.e. no Pauli with nonzero $X$-part stabilizes two terms with the same sign. Route 23 §18 excludes nested orthogonal triples and tensor iterations.)

**Claim.** Variant (B) of Entry 8, with $\epsilon=(1,1,i,\pm i)$, satisfies the strongest possible form: **no Pauli with nonzero $X$-part stabilizes two terms of the family, with any signs.** So $X(\mathcal I)=0$ for every pair, and R5 never applies. The family is neither nested nor a product.

*Proof of the claim (hand check, in the seed basis).* Direction spaces:
$$D_k=\{0,\ z_{k+2}+s_k,\ z_{k+1}+s_k,\ z_{k+1}+z_{k+2}\},$$
using $z_k+z_{k+1}=z_{k+2}+s_k$ and $z_k+z_{k+2}=z_{k+1}+s_k$.
- *Lowest-seed bookkeeping.* $z_j$ involves $s_j$ and only seeds of index $>j$ (plus $z_N,z_{N+1}$). So the nonzero elements of $D_k$ have lowest seed index $k$ ($z_{k+2}+s_k$, $z_{k+1}+s_k$) or $k+1$ ($z_{k+1}+z_{k+2}=z_{k+3}+s_{k+1}$). The single exception $z_N+z_{N+1}\in D_{N-1}$ has no seeds and lies in no other $D_l$.
- Hence $D_k\cap D_l=0$ for $\lvert k-l\rvert\ge2$, and $D_k\cap D_{k+1}=\{0,u\}$ with $u=z_{k+1}+z_{k+2}$, the shared line.
- A Hermitian Pauli $P=\omega X^uZ^w$ with $Pf=\sigma f$ on a plane state $f$ containing the line $\{z_{k+1},z_{k+2}\}$ must satisfy $\sigma=\omega(-1)^{w\cdot z_{k+1}}f(z_{k+1})/f(z_{k+2})$. For $f=\hat P_k$ this ratio is $1/i$; for $f=\hat P_{k+1}$ it is $1/1$. So $\sigma_k/\sigma_{k+1}=-i\notin\{\pm1\}$, and **no common signed stabilizer with $X$-part $u$ exists**.
- Point states have Lagrangian $L_Z$, with no $X$-part at all.

So every pair has $X(\mathcal L_k\cap\mathcal L_l)=0$. $\square$

**Theorem 9.1 ((W$_5$) is FALSE).** For $m=2N+2\ge6$, the Entry 8(B) family has these properties:
- $m$ independent stabilizer states of dimension $\le2\le D_m$;
- no two states share a stabilizer with nonzero $X$-part, with any signs;
- $\lambda_{\min}\le C\cdot1.443^{-2N}=C'\,2^{-0.53m}$.

For large $m$ this is far below $4m^22^{-0.86\sqrt m}$. The Kraft deficit is $2^{-\Theta(m)}$ at dimension 2, not $2^{-D}\mathrm{poly}(m)$: much stronger than the coordinator's target.

**Why §18's exclusions miss it.** It is not a star, so Kraft does not apply: no single term overlaps all the others. It is not nested, and it is not a tensor product. The near-dependency is a **chain with a transfer matrix**. The null vector satisfies $c_j=-c_{j-1}-ic_{j-2}$, a unit-coefficient recurrence with a root of modulus $1.443>1$. The exact identity behind it is
$$\tfrac12\epsilon_0c_0\,\delta_{z_0}=\sum_{k<N}c_k\hat P_k+\sum_{k<N}\big(-\tfrac12\epsilon_3c_k\big)\delta_{s_k}+(\text{two boundary point terms at }z_N,z_{N+1}),$$
with $\lvert c_k\rvert\sim1.443^k$.

**What survives for route 23.** Theorem 13.4's residual needs more than (W$_5$): at scale $a$ the ill-conditioned cluster must contain a term of dimension $\ge a+2$, and it must absorb $\mu'>\tfrac14$ of far mass. The chain has dimension $\le2$. Fattening $P_k$ to a $d$-flat with $2^d-3$ private points preserves the recurrence but costs $2^d$ point terms per flat. So the cheapest honest next target is:
> **(W$_6$, suggestion).** Families as in (W$_5$) in which **every** term has dimension $\ge\delta D$ (or: the bottom eigenvector puts weight $\ge\eta$ on terms of dimension $\ge D/2$) have $\lambda_{\min}\ge2^{-D}\mathrm{poly}(m)$.

Whether Theorem 13.4 can be rewritten to need only (W$_6$) I have not checked. The chain shows that any condition-number hypothesis must control low-dimensional terms by something other than the Gram matrix; coverage is the natural candidate, since low terms cover few edges.

## Summary

**(W$_5$) is also FALSE (Theorem 9.1, Proved).** The Fibonacci-type plane chain of Entry 8(B), pattern $(1,1,i,\pm i)$, satisfies the strongest sharing condition: no two of its $m=2N+2$ states share a stabilizer with nonzero $X$-part, even up to sign. So R5 never applies, and it is neither nested nor a product. Yet $\lambda_{\min}=O(1.443^{-2N})=O(2^{-0.53m})$ at dimension $\le2$. It is not a star, so the Kraft picture of route 23 §18 does not see it. The mechanism is a transfer matrix: the null coefficients obey $c_j=-c_{j-1}-ic_{j-2}$, whose dominant root has modulus $1.443$.

**SCNC and the needed form (W) are FALSE (Theorem 8.1, Proved).** The counterexample is a chain of $N$ affine planes $P_k=\{z_k,z_{k+1},z_{k+2},s_k\}$ with $z_k=z_{k+1}+z_{k+2}+s_k$ ($s_k$ independent seeds), together with $N+2$ point states. So $m=2N+2$ states, all of dimension $\le2$.
- The family is independent: its incidence matrix is block triangular.
- Every non-orthogonal pair is pure-$Z$:
  - consecutive planes share a line, and are orthogonal with pattern $(1,-1,-1,\pm1)$, or have relative phase ratio $i$ on the line with pattern $(1,1,i,\pm i)$;
  - planes two apart meet in one point;
  - all other pairs are disjoint, with trivially intersecting direction spaces.
- Pattern $(1,1,i,\pm i)$ even satisfies the strong hypothesis.
- The coefficients $c_j$ obey a unit-coefficient second-order recurrence, Fibonacci or $x^2+x+i$, whose dominant root has modulus $\varphi$ or $1.443$. So $\lambda_{\min}\le\tfrac54\varphi^{-m}$, respectively $O(1.443^{-m})$. This is exponentially small in the number of states at bounded dimension, far below $4m^22^{-0.86\sqrt m}$.

**Mechanism.** Lines give flows (graph Laplacians, polynomial conditioning; the path is extremal at $m^{-2}$). A plane has three incidences along a chain plus one private point, which turns flow conservation into a linear recurrence with a root off the unit circle. So SCNC-type bounds hold for dimension $\le1$ (Entry 2) and fail from dimension 2 on.

**Other candidates** (Entries 2–6, all polynomially conditioned or excluded by the hypothesis): line families ($\gtrsim m^{-3}$); full-support rank-metric families ($\ge1-m2^{-n/2}$); flat plus points ($\ge1/(2m)$); nested flags; sieve packings ($>0.7$) and towers (excluded). **Proved:** Lemma 1.1/Cor 1.2. Under the hypothesis, nonzero Gram moduli are exactly $2^{-\dim(L_k+L_l)/2}$ and $G\circ\bar G$ is the Gram matrix of the classical distributions; only phases are free.

**Consequence for route 23.** Cor 7.3 cannot be closed via SCNC/(W). Its Theorem 13.4 residual still additionally needs high-dimensional terms (dimension $\ge a+2$ at scale $a$) and far-mass absorption $\mu'>\tfrac14$. The Fibonacci chain supplies neither, and lifting it to dimension $d$ costs $\sim2^d$ point terms. A salvage should condition on the ill-conditioning being carried by high-dimensional terms.

---

*Earlier summary (before Entry 8), kept for the record:*

**Result (superseded): no counterexample to SCNC.** Every candidate I computed is polynomially conditioned, or violates the hypothesis:
- **Line families** (paths, trees, expanders, unicyclic): $G=\tfrac12B^*B$ with $B$ a gain incidence matrix, so $\lambda_{\min}\gtrsim m^{-3}$. The path gives $m^{-2}$.
- **Full-support quadratic families:** $\lambda_{\min}\ge1-m2^{-n/2}$. "Degenerate but not shared-$X$" pairs are exactly orthogonal pairs, so they only help.
- **Flat plus points:** $\lambda_{\min}\ge1/(2m)$. Compressing the points into pure-$Z$ sub-flats requires those to be ill-conditioned already at scale $m2^{-e}$, a self-similar recursion with no gain.
- **Nested flags and dimension climbing:** polynomial (Sketch).
- **Iterated sieves:** even-$\lvert S\rvert$ pairs are orthogonal (shared $X^{1_S}$); towers share all of $X^{V_{\rm even}(S_k)}$ and are excluded; packings have $\lambda>0.7$.

**Proved structure (Lemma 1.1, Cor 1.2).** Under the strong hypothesis every nonzero Gram entry has modulus exactly $2^{-\dim(L_k+L_l)/2}$ (nondegenerate Gauss sums), and $G\circ\bar G$ is the Gram matrix of the classical distributions $2^{-d_k}\mathbf 1_{A_k}$. Only phases are free. Terms of dimension $>2\log_2m+2$ are Gershgorin-decoupled, so only $\mathrm{poly}(m)$-point configurations matter.

**Invariant hint for the proof.**
- Nondegenerate relative phases forbid two terms from cancelling on any line of their intersection.
- Near-null vectors are amplitude flows $t_k=\lvert c_k\rvert2^{-d_k/2}$. Flows are polynomially conditioned on graphs, and dimension climbing is capped at a factor $m$ per climb because only dimensions $\le2\log_2m$ matter.
- The missing piece is **Lemma 7.2 (no small circuits):** a dependency containing a $d$-dimensional term has $\ge2^{d/2}$ terms.

**Conjecture 7.1:** $\lambda_{\min}\ge cm^{-3}$ (strong form).

---

# Part 2: the high-dimensional regime (coordinator follow-up)

Question: can chains of $d$-flats, with $d$ growing, give $\lambda_{\min}\le2^{-\Theta(d)}$ with $\mathrm{poly}(m)$ terms rather than $2^d$ per link?

### Entry 10. The dimension condition of Thm 13.4 is free; only $\mu'$ matters (Proved)

**Attach one big flat.** Take the Entry 8(B) chain with $N$ links. Add one flat $E=s_0+W$, where $W$ is a $D$-dimensional space of **fresh** coordinates (so $E\cap U_{\rm chain}=\{s_0\}$), with any phase.
- *Hypotheses.* $D_E\cap D_k=0$ for every plane (fresh coordinates), and against point states $X$-parts are $0$. So the strong no-shared-$X$ condition holds.
- *Independence.* $E$ has points outside every other support.
- *Closeness.* $\lvert\langle\hat E,\delta_{s_0}\rangle\rvert=2^{-D/2}$. At scale $a$ ($\theta_a=2^{-a}/2r$), with $D=a+2$, this is $\ge\theta_a$. So $E$ lies in the cluster $\mathcal C_a$, and $D_a\ge a+2$.
- *Ill-conditioning.* By interlacing, $\lambda_{\min}(\mathcal C_a)\le\lambda_{\min}(\text{chain})=O(2^{-1.06N})<4^{-a-1}$ once $N\ge2a+O(1)$.

So **both scale conditions of Theorem 13.4 ($D_a\ge a+2$, $\lambda_a<4^{-a-1}$) are met with $O(a)$ terms at every scale.** The conditions on dimension and conditioning are therefore not what makes a residual hard. The binding condition is $\mu'>\tfrac14$.

**And this cluster absorbs no far mass (Proved).** $\mathrm{span}(\mathcal C)=\mathbb C^{U}\oplus\mathbb C\hat E'$, where $U$ is the $2N+2$ chain points (the chain block is square invertible) and $\hat E'$ is the normalised component of $\hat E$ off $U$ (it is $\hat E$ up to $O(2^{-D/2})$). Let $\hat s_k$ be far, i.e. overlapping every cluster term by $<\theta$. Its projection has two parts.
- **On $\mathbb C^U$:** it is the mass of $\hat s_k$ on $U$. If $A_k\ni u\in U$, then $\hat s_k$ is non-orthogonal to $\delta_u$ (for a seed or boundary point) or to a plane through $u$. The overlap is $\ge2^{-(d_k+2)/2}$ times a Gauss factor (pure-$Z$, Lemma 1.1), so far-ness forces $2^{-d_k}<4\theta^2$. Hence the mass on $U$ is $\le\lvert U\rvert\cdot4\theta^2$. If $\hat s_k$ is orthogonal to every cluster term, $P\hat s_k=0$ (route 23 Lemma 13.2(ii)).
- **On $\hat E'$:** $\lvert\langle\hat s_k,\hat E'\rangle\rvert^2\le(\theta+O(2^{-D/2}))^2$.

So $\mu'\le\lvert F\rvert(4\lvert U\rvert+2)\theta^2\le5r^2\theta^2=\tfrac54\,4^{-a}<\tfrac14$ for $a\ge1$. **Not a residual.**

**Lesson.** A residual needs far terms to be amplified through $G_{\mathcal C}^{-1}$. That happens only if the **bottom eigenvectors of $G_{\mathcal C}$ carry weight on the terms far states overlap with, and those are high-dimensional terms** (low terms have $\mathbb C^U$-type local spans, as above). The right target is therefore not a condition number but a projection bound:

> **(PC) Projection conjecture.** For an independent (W$_5$) family $\mathcal C$ and states $\hat s_k$ ($k\in F$), each overlapping every member of $\mathcal C$ by $<\theta$ and satisfying the same pair conditions against $\mathcal C$:
> $$\sum_{k\in F}\lVert P_{\mathcal C}\hat s_k\rVert^2\ \le\ \mathrm{poly}(\lvert\mathcal C\rvert,\lvert F\rvert)\,\theta^2 .$$

(PC) is exactly what Thm 13.1 consumes. The dyadic chain violates it, but is killed by R5. The Fibonacci chain (with or without $E$) satisfies it, since its span is local. A counterexample to (PC) needs an ill-conditioned high-dimensional part. That is precisely the coordinator's question, answered below as far as I can.

### Entry 11. Trying to thicken the chain (negative, with reasons)

**11.1 Translation-invariant chains in a ring (Sketch, fails).** The plane chain is an LFSR. In $R=\mathbb F_2[x]/(f)$ put $z_j=x^j$, and let flat $k$ be $x^k\cdot S$, where $S=\{x^i:i\in I\}$ is an affine $d$-flat. Multiplication by $x^k$ is linear and invertible, so every $x^kS$ is a $d$-flat. The incidences are a convolution, and the interior equations become one recurrence of order $w=\max I-\min I$ with $2^d$ unit coefficients. Growth is generic, and boundaries cost $w$ point terms.
- The obstruction is making $S$ flat while keeping $x$ of large order.
- Try the sumset $I=\{0,a_1\}+\dots+\{0,a_d\}$. Then $x^{\sum\epsilon_ka_k}=\prod(1+\epsilon_ku_k)$ with $u_k=1+x^{a_k}$, which is affine in $\epsilon$ iff $u_ku_l=0$ in $R$ for all $k\ne l$, i.e. $f\mid(1+x^{a_k})(1+x^{a_l})$.
- For $d=2$ that is the plane case: it works, e.g. with $f=1+x^2+x^{c-1}+x^c=(1+x)(1+x+x^{c-1})$ when the trinomial is primitive.
- For $d\ge3$, $f$ must divide all three pairwise products. For pairwise coprime $a_k$ the common factors are only powers of $(1+x)$, which makes $R$ tiny and the order of $x$ bounded. For non-coprime $a_k$, $f\mid(1+x^{L})^2$ with $L=\mathrm{lcm}$, so the order of $x$ is at most $2L$. The chain length is then $N\le2L$, while the window is $w\approx\sum a_k$. This leaves room ($L\gg\sum a_k$), but one must also check the pair conditions for $x^kS$ versus $x^lS$ (shared directions $x^k\langle u\rangle\cap x^l\langle u\rangle$). I did not finish this. **Status: open, and the most promising construction direction.**

**11.2 Structured private parts collapse (Proved).** Fatten $P_k$ to a $d$-flat $F_k\supseteq P_k$ and try to cancel $F_k\setminus P_k$ with $O(1)$ extra terms supported in $F_k$.
- A term $Q\subseteq F_k$ with the *same* phase as $F_k$ on $Q$ shares $X^u$ ($u\in D_Q$) with equal signs: R5 kills it.
- So every helper must have a relative phase to $F_k$ that is nondegenerate on its support. Then, by Lemma 1.1, $\lvert\langle\hat F_k,\hat Q\rangle\rvert=2^{-d/2}$ for every helper, whatever its dimension.
- Cancelling the part of $F_k$ outside $P_k$ (norm $\ge\sqrt{1-4\cdot2^{-d}}$) by $t$ helpers with Gram floor $\lambda'$ needs $t\ge\lambda'(1-o(1))\,2^d$ (route 23 Lemma 11.1).

So **either $2^d$ helpers, or helpers that are themselves exponentially ill-conditioned in $d$** — the same question one level down, which is self-similar. The only way out is 11.1: chains whose links are *all* $d$-flats, with no private parts.

**11.3 Kraft cost of representing low objects by high flats (Proved).** Every pure-$Z$ companion $F\supseteq A$ of a $p$-dimensional state $\hat A$ overlaps it by $2^{-\dim(L_A+L_F)/2}=2^{-d_F/2}$. So expressing $\hat A$ through flats of dimension $\ge d$ that are pairwise well-conditioned needs $\ge2^d$ of them (Bessel). This is the quantitative core of "fattening costs $2^d$", which route 42 is trying to prove in general.

### Entry 12. What a high-dimensional counterexample must look like

Combining Entries 10–11, a counterexample to (PC) must be:
- (i) ill-conditioned **among high-dimensional terms themselves** (Entry 10: low-dimensional ill-conditioning has local span and absorbs no far mass);
- (ii) **without private parts**: every point of every $d$-flat must be covered by other cluster terms, since private parts cost $2^d$ (11.2);
- (iii) **pairwise nondegenerate on intersections**, which forbids pairwise cancellation on any line. So every point lies in at least 3 cluster flats, and $\sum_k2^{d_k}\ge3\lvert U\rvert$;
- (iv) with the recurrence consistent across the massively overdetermined point system (about $N2^d/3$ equations for $N$ unknowns). This needs algebraic regularity, i.e. translation invariance as in 11.1.

So the natural candidate is the ring construction 11.1 with $d\ge3$. Its order-versus-flatness tension ($f\mid(1+x^{a_k})(1+x^{a_l})$) is the precise obstacle. I could neither realise it nor rule it out.

## Summary 2

**Asked:** can chains of $d$-flats with growing $d$ give $\lambda_{\min}\le2^{-\Theta(d)}$ with $\mathrm{poly}(m)$ terms?

1. **The dimension and conditioning conditions of Thm 13.4 are trivially satisfiable (Proved, Entry 10).** Attach one fresh $D$-flat at a seed of the Fibonacci chain. The cluster then has a term of dimension $a+2$ and $\lambda<4^{-a-1}$ with $O(a)$ terms, while all no-shared-$X$ conditions hold. But its span is $\mathbb C^U$ plus one vector, so every far state projects $\le O(\lvert U\rvert\theta^2)$ onto it. Hence $\mu'\le5r^2\theta^2<\tfrac14$: **not a residual**. So (W$_6$)-type conditions on dimension are the wrong repair. The right target is the **projection conjecture (PC)**: far states project $\le\mathrm{poly}\cdot\theta^2$ onto the span of any (W$_5$) cluster. Thm 13.1 uses exactly this. The Fibonacci chain satisfies (PC); the dyadic chain violates it but is R5-killable.
2. **Thickening the chain (Entry 11).**
   - Structured private parts collapse. Any helper term inside a $d$-flat either triggers R5 (same phase) or overlaps it by exactly $2^{-d/2}$, so helpers cost $2^d$ or must themselves be ill-conditioned: a self-similar regress (Proved).
   - The Kraft/Bessel form of "fattening costs $2^d$" holds for well-conditioned representing families (Proved). This is the core statement route 42 needs in general.
   - The one live construction is a **translation-invariant ring chain**: links $x^kS$ in $\mathbb F_2[x]/(f)$ with $S$ an affine $d$-flat of powers of $x$. It gives a $2^d$-term recurrence with generic growth and window-size boundary cost. For $d=2$ it is the plane chain. For $d\ge3$ it needs $f\mid(1+x^{a_k})(1+x^{a_l})$ for all pairs while $x$ keeps order much larger than $\sum a_k$, plus pair conditions between translates. **Unresolved.**
3. **Shape of any counterexample to (PC) (Entry 12):**
   - ill-conditioned among high-dimensional terms;
   - no private parts;
   - every point covered at least 3 times;
   - an overdetermined but consistent recurrence, hence algebraic regularity.

   I found none.

**Position in the (W$_6$) debate.** I lean to route 42's side: fattening costs $2^d$ unless a ring chain of type 11.1 exists. The concrete test to run is 11.1 with $d=3$: $f=\mathrm{lcm}$-type divisor of $(1+x^{a})(1+x^{b})(1+x^{c})$ pairwise products, e.g. $a,b,c$ sharing a common factor so that $L=\mathrm{lcm}(a,b,c)\gg a+b+c$. Then check whether the translates $x^kS$ satisfy the no-shared-$X$ pair condition.

---

# Part 3: the $d=3$ ring chain, built and tested

### Entry 13. Construction: it exists as a family of flats (Proved)

Let $p,q,r$ be distinct odd primes and put $a_1=pq$, $a_2=qr$, $a_3=rp$. Over $\mathbb F_2$, $1+x^a=\prod_{e\mid a}\Phi_e$ for odd $a$ (squarefree). So $\Phi_e$ occurs in $P_{kl}:=(1+x^{a_k})(1+x^{a_l})$ with multiplicity $[e\mid a_k]+[e\mid a_l]$. Take
$$G=\gcd(P_{12},P_{13},P_{23})=\Phi_1^2\,\Phi_p\,\Phi_q\,\Phi_r,\qquad R=\mathbb F_2[x]/(G).$$
Here $e=1$ divides all three $a_k$, and $e=q,r,p$ each divide exactly two. In $R$:
- **Flatness.** Put $u_k=1+x^{a_k}$. Then $u_ku_l=0$ for $k\ne l$, since $G\mid P_{kl}$. So $x^{\sum\epsilon_ka_k}=\prod(1+\epsilon_ku_k)=1+\sum_k\epsilon_ku_k$, and $S=\{x^i:i\in I\}$ with $I=\{0,a_1\}+\{0,a_2\}+\{0,a_3\}$ is an affine 3-flat. The $u_k$ are linearly independent: modulo $\Phi_p$ we have $x^{pq}\equiv x^{rp}\equiv1$, so $u_1+u_2+u_3\equiv1+x^{qr}\not\equiv0$ since $p\nmid qr$; the pairs are similar. The 8 exponents in $I$ are distinct integers below $\mathrm{ord}(x)$.
- **Order.** $\mathrm{ord}(x)=\mathrm{lcm}(2,p,q,r)=2pqr$, since $\Phi_1^2\mid1+x^{2}$ and $\Phi_e\mid1+x^e$. So the points $z_j=x^j$ are distinct for $j<2pqr$.
- **Scales.** The window is $w=\max I=pq+qr+rp\approx3p^2$ (for $p\approx q\approx r$). There is room for chain length $N$ up to $2pqr-w\approx2p^3\gg w$, as the coordinator wanted.
- **The chain.** Take flats $F_k=x^kS$ for $0\le k<N$ (linear images of $S$, hence 3-flats) with phases $\phi_k(x^ks)=\epsilon^{(k)}(s)$, where each $\epsilon^{(k)}$ is a quadratic phase on the cube $\{0,1\}^3$. Add point terms at the $w$ right-boundary points. Point $z_j$ lies in the 8 flats $F_{j-i}$, $i\in I$. The system is lower-triangular in $j$ (diagonal flat $F_j$, offset $0$), so the family is independent. The near-null vector solves
$$\sum_{i\in I}\epsilon^{(j-i)}(i)\,c_{j-i}=0\qquad(0<j<N),$$
leaving residual only at $z_0$, while the point terms absorb the right boundary. This is an 8-term, order-$w$ recurrence.

### Entry 14. The obstruction: flatness forces translates to share $X$-directions (Proved), and R5 fires (Sketch)

**Lemma 14.1 (Proved).** $x^{g_k}u_k=u_k$ with $g_1=\gcd(a_2,a_3)=r$, $g_2=p$, $g_3=q$.
*Proof.* $u_1u_2=0$ gives $x^{a_2}u_1=u_1+u_1u_2=u_1$, and likewise $x^{a_3}u_1=u_1$. The annihilator of $u_1$ therefore contains $1+x^{a_2}$ and $1+x^{a_3}$, hence their gcd $1+x^{\gcd(a_2,a_3)}$. $\square$

So $D_k=x^kU=\mathrm{span}(x^{k\bmod r}u_1,\ x^{k\bmod p}u_2,\ x^{k\bmod q}u_3)$. **Flats whose indices agree mod $r$ share the $X$-direction $x^ku_1$**, and likewise mod $p$ and mod $q$. This is forced by flatness itself: $u_1u_2=0$ is the same statement as $u_1$ being invariant under $x^{a_2}$. It holds for every sumset $S$, since $g_k\le\min_{l\ne k}a_l$. There are about $N/r\approx2p^2$ flats in each residue class.

**When a shared direction becomes a shared stabilizer (Proved).** Let $u\in D_F\cap D_{F'}$ with $D_F\cap D_{F'}=\langle u\rangle$. The signed Paulis $\omega X^uZ^w$ stabilizing a flat state $\phi_F$ form a family $\{\omega X^uZ^w:w\in w_F+D_F^\perp\}$, with $\omega^2(-1)^{w\cdot u}=1$. Here $\omega\in\{\pm1\}$ or $\{\pm i\}$ according to the **type** of $\phi_F$ along $u$: whether the step ratio $\phi_F(y+u)/\phi_F(y)$ is real or imaginary. This is the diagonal Hessian entry $\beta_F(u,u)$. The two cosets meet iff $(w_F+w_{F'})\cdot u=0$, iff the types agree, because $D_F^\perp+D_{F'}^\perp=u^\perp$. So **flats of equal type along a shared direction always share a stabilizer up to sign.** The relative sign can be flipped by $v\in(D_F+D_{F'})^\perp$ with $v\cdot(y_F+y_{F'})=1$ whenever the base points are not in a common coset of $D_F+D_{F'}$, and then R5 applies.

**Pigeonhole (Sketch).** A residue class mod $r$ holds $\approx2p^2$ flats, and there are only 2 types. So many flats of equal type share $u=x^ku_1$. Among three of them with a common stabilizer, the three signs cannot be pairwise opposite (the relative signs around a triangle multiply to $1$), so R5 fires. The gap: I did not verify that three equal-type flats always have a *common* stabilizer, rather than only pairwise ones. That needs $w$-coset consistency on $D_1+D_2+D_3$, which holds when the base points $x^k,x^{k+r},x^{k+2r}$ are affinely independent modulo $D_1+D_2+D_3$ (generic, not checked here). Consequence: R5-free chains have at most about 4 flats per residue class, so
$$N\ \lesssim\ 4\min(p,q,r)\ \le\ 4a_{\min}^{1/2}\ll w .$$

**No growth in such short chains (Proved).** The roots $\rho$ of the (reversed) characteristic polynomial $\sum_{e\in\{0,1\}^3}\epsilon_ey^{e\cdot a}$ satisfy $\lvert\rho\rvert^{a_{\min}}\le8$. If $\lvert y\rvert^{a_{\min}}>8$, the top monomial exceeds the other seven combined, since each has a smaller exponent by at least $a_{\min}$. So $\lvert\rho\rvert\le8^{1/a_{\min}}$, and over $N$ steps the transfer growth is $\le8^{N/a_{\min}}\cdot\mathrm{poly}(w)$. With $N\le4\sqrt{a_{\min}}$ this is $\mathrm{poly}(w)$, so the chain's $\lambda_{\min}\ge1/\mathrm{poly}(m)$.

For $k$-varying phases $\epsilon^{(k)}$ the recurrence is not constant-coefficient. The same root bound applies to each frozen window, and the transfer-matrix growth is still $\le8^{N/a_{\min}}\cdot\mathrm{poly}$ by the same dominance argument, per block of $a_{\min}$ steps (Sketch).

**If R5 were not available** (the weak hypothesis of route 39, orthogonal pairs unconstrained), the long chain $N\approx2pqr$ with growth $\rho\approx1+\Theta(1/a_{\min})$ would give $\lambda\approx\exp(-\Theta(N/a_{\min}))=\exp(-\Theta(p))=\exp(-\Theta(m^{1/3}))$, i.e. **super-polynomial ill-conditioning with every term of dimension 3 and no private parts**. So R5 is doing real work here. Note that the dyadic chain was also killed by R5.

**The pure $d=2$ ring chain has the same defect.** For $I=\{0,a\}+\{0,b\}$, $x^bu_1=u_1$, so translates at distance $b$ share directions. My Entry 8 plane chain escapes only because each link carries a **private seed** $s_k$ in fresh coordinates. Every $D_k$ contains $s_k$ (Entry 9), so no two direction spaces meet except along the shared line of consecutive planes, with a nondegenerate relative phase. Private coordinates are exactly what prevents shared directions. In dimension $d$ they cost $2^d-3$ point terms per link (Entry 11.2).

### Entry 15. Verdict on (PC)

- The $d=3$ ring chain **exists as a flat family** (Entry 13), but flatness itself forces translates to share $X$-directions (Lemma 14.1). Under R5 this caps the chain at $O(\sqrt{a_{\min}})$ links (Sketch), and short chains have only polynomial growth (Proved). **So it gives no counterexample to (PC), nor even to a polynomial condition-number bound, in the R5 regime.**
- Mechanism behind the failure: ring flatness $u_ku_l=0$ is equivalent to translation invariance of the directions. Escaping it needs fresh coordinates per link, i.e. private parts, which cost $2^d$. This is exactly the dichotomy route 42 wants to prove: **no private parts forces shared directions, and shared directions trigger R5 or cost exponentially many terms.**

**Evidence for (PC).** Every high-dimensional chain I could build is either
- (a) R5-killable (shared directions: dyadic chain, ring chains),
- (b) cheap only at dimension 2 with private seeds (Fibonacci chain, which satisfies (PC) because its span is local), or
- (c) fattened at cost $2^d$ per link.

**Suggested lemma for route 42 (Conjecture 15.1, "shared-direction lemma").** In an R5-free family, let $\mathcal K$ be a set of $d$-flats with no private points, i.e. every point is covered by at least two others. Then either some two members share a nonzero $X$-direction with equal type (so R5 fires after a sign choice), or $\lvert\mathcal K\rvert\ge2^{\Omega(d)}$. The ring computation is the $d=3$ instance of the first alternative.

## Summary 3

**Asked:** build and test the $d=3$ ring chain.
1. **Built (Proved).** Take $a=(pq,qr,rp)$ for distinct odd primes and $R=\mathbb F_2[x]/(\Phi_1^2\Phi_p\Phi_q\Phi_r)$. Then $S=\{x^i:i\in\{0,pq\}+\{0,qr\}+\{0,rp\}\}$ is an affine 3-flat ($u_ku_l=0$, $u$'s independent), $x$ has order $2pqr$, and the window is $\approx3p^2$. The links $x^kS$ give an 8-term recurrence with $w$ boundary point terms.
2. **Flatness forces shared directions (Lemma 14.1, Proved).** $x^{\gcd(a_l,a_m)}u_k=u_k$, so translates whose indices agree mod $r$, $p$ or $q$ share the $X$-direction $x^ku_k$. Equal-type flats along a shared direction share a stabilizer up to sign. Pigeonhole with sign flipping makes R5 fire within any residue class of at least 3–5 flats (Sketch: common-stabilizer consistency is generic, not checked). So R5-free ring chains have $N=O(\sqrt{a_{\min}})$.
3. **Short chains do not grow (Proved).** Characteristic roots satisfy $\lvert\rho\rvert\le8^{1/a_{\min}}$. With $N=O(\sqrt{a_{\min}})$ the growth is polynomial, so $\lambda_{\min}\ge1/\mathrm{poly}$. **No counterexample to (PC).**
4. **Without R5** the same chain would give $\lambda\approx\exp(-\Theta(m^{1/3}))$ with all terms 3-dimensional. R5 is essential; this is the second high-dimensional ill-conditioned family, after the dyadic chain, that is killed only by R5.
5. **Mechanism and hint.** Ring flatness is translation invariance of directions. Avoiding shared directions needs fresh coordinates per link (private parts), which cost $2^d$. Proposed **shared-direction lemma** (Conjecture 15.1) for route 42: a no-private-part family of $d$-flats either has an equal-type shared direction (so R5 applies) or has $2^{\Omega(d)}$ members. This is evidence for (PC).

---

# Part 4: towards the shared-direction lemma (15.1)

(`52-w6-band.md` does not exist yet, so I framed this against route 47 §4.3–4.4. The open part of (W$_6$) is leakage from the low family into high flats of dimension $d\in(h,h+\log_2m]$.)

### Entry 16. Closing the Sketch step for the ring chain (Proved)

**Lemma 16.1 (gluing).** Let $F_1,\dots,F_t$ be flat states whose direction spaces $D_i$ all contain $u\ne0$. The signed Paulis with $X$-part $u$ that stabilize $\phi_{F_i}$ up to sign are $\omega X^uZ^w$ with $w\vert_{D_i}=\beta_i$, a prescribed linear functional determined by the phase of $F_i$. Here $\beta_i(u)$ records the type (real/imaginary step along $u$), and $\omega^2(-1)^{\beta_i(u)}=1$. A **single** such Pauli stabilizes all $t$ states iff
$$\sum_i\beta_i(d_i)=0\quad\text{for every relation }\textstyle\sum_id_i=0,\ d_i\in D_i .$$
(Standard linear algebra: $w$ exists iff $(\beta_i)$ vanishes on the kernel of $\bigoplus D_i\to\mathbb F_2^n$.)

In particular, suppose
- the $D_i$ pairwise meet exactly in $\langle u\rangle$,
- $\dim(D_1+\dots+D_t)=\sum_i\dim D_i-(t-1)$ (no relations beyond the forced $u=u$), and
- all types agree.

Then a common stabilizer exists. Its $t$ eigenvalues lie in $\{\pm1\}$, so for $t\ge3$ two of them coincide and **R5 fires**. (No sign adjustment is needed: pigeonhole on one Pauli.)

**Verification for the ring chain** (Entry 13, with $p,q,r\ge5$). Take three links $k,k+ir,k+i'r$ in one residue class mod $r$, with $0,i,i'$ distinct mod $p$ and mod $q$ (automatic when $N<r\min(p,q)$). Their direction spaces are spanned by $U=x^ku_1$ (common) and $A_\cdot=x^{k+\cdot r}u_2$, $B_\cdot=x^{k+\cdot r}u_3$.
- In $R=\mathbb F_2[x]/(\Phi_1^2\Phi_p\Phi_q\Phi_r)$ the ideals are $u_1R=(\Phi_1\Phi_p\Phi_q)\cong\mathbb F_2[x]/(1+x^r)$, $u_2R\cong\mathbb F_2[x]/(1+x^p)$ and $u_3R\cong\mathbb F_2[x]/(1+x^q)$. They pairwise intersect in the line $\langle t\rangle$, $t=\Phi_1\Phi_p\Phi_q\Phi_r$ (the lcm of the generators). Under these isomorphisms $t$ is the norm element $1+x+\dots+x^{\ell-1}$ of weight $\ell\in\{r,p,q\}$.
- A relation $\alpha U+\sum\beta A+\sum\gamma B=0$ forces each module component into $\langle t\rangle$. But $U$ is a monomial (weight 1), and $\sum\beta A$, $\sum\gamma B$ have weight $\le3<5\le p,q$. So all coefficients vanish.

Hence the seven vectors are independent: $D$'s pairwise meet in $\langle U\rangle$ with no triple relations. Lemma 16.1 applies with **link-dependent phases** too, because only the types along $U$ must agree.

**Theorem 16.2 (Proved).** In an R5-free ring chain (Entry 13), each residue class mod $r$ contains at most 2 links of each type along $x^ku_1$, i.e. at most 4 links. The same holds mod $p$ and mod $q$. So $N\le4\min(p,q,r)\le4\sqrt{a_{\min}}$. With the growth bound $\lvert\rho\rvert\le8^{1/a_{\min}}$ (Entry 14), the chain has $\lambda_{\min}\ge1/\mathrm{poly}(m)$. **The Sketch in Entry 14 is now Proved** for $p,q,r\ge5$ and constant-in-class phase types. (Link-dependent recurrence growth is still bounded by frozen-window dominance, which is a Sketch.)

### Entry 17. The general shared-direction lemma: what is provable

**Proposition 17.1 (Proved: direction multiplicity in generic position).** Let $\mathcal K$ be an R5-free family of flat states. Call a set of flats $\mathcal T\subseteq\mathcal K$ **$u$-generic** if all contain $u$, pairwise meet in exactly $\langle u\rangle$, and have no relations beyond $u=u$. Then every $u$-generic set has at most 4 members: at most 2 per type, by Lemma 16.1.

**Corollary 17.2 (counting; Proved under genericity).** Suppose all flats of $\mathcal K$ lie in an ambient flat $V$ of dimension $n'$, have dimension $d$, and every direction $u$ is covered by a $u$-generic family, i.e. the flats through $u$ are pairwise generic. Count pairs $(F,u)$ with $u\in D_F\setminus0$ against the directions of $V$:
$$\lvert\mathcal K\rvert\,(2^d-1)\le4\,(2^{n'}-1),\qquad\text{so}\qquad\lvert\mathcal K\rvert\le4\cdot2^{n'-d}(1+o(1)).$$

**Where the genericity can fail, and why that is not an escape (Sketch).** If the flats through $u$ are not generic, then some pair meets in a larger space ($\dim(D_F\cap D_{F'})\ge2$), or some triple has a relation.
- *Pairs meeting in $\ge2$ dimensions.* By Lemma 16.2 of route 23 they must be orthogonal with $\dim X(\mathcal I)\le1$. So their relative Hessian on $D_F\cap D_{F'}$ has corank exactly 1, twisted on the radical. Such pairs still share **all but one** direction as non-stabilizers. Pure counting then gives a bound of the same shape with 4 replaced by $O(1)$ per corank-1 class. Not written out.
- *Triple relations.* These force $\dim(D_1+D_2+D_3)<\sum\dim-2$, i.e. the three flats live in a smaller span. That only strengthens the counting in Corollary 17.2 (smaller $n'$), as long as the relation does not break gluing. When gluing fails, the $\beta$'s are inconsistent on a relation, which is a codimension-1 condition on the phase data. I could not rule out an adversary choosing phases to break gluing on every triple.

**Conjecture 17.3 (shared-direction lemma, band form).** In an R5-free family, any set $\mathcal K$ of flats of dimension $d$ contained in an ambient span of dimension $n'$ satisfies $\lvert\mathcal K\rvert\le C\cdot2^{n'-d}\cdot\mathrm{poly}(d)$.

Corollary 17.2 proves it in generic position. The ring chain shows the constant is sharp up to $O(1)$: there $n'=\deg G\approx3p$, $d=3$, and R5-free chains have $\lesssim4p$ links, so $\lvert\mathcal K\rvert\approx2^{n'-d}$ is far from attained. The binding constraint there is growth, not count.

### Entry 18. What this gives route 52 (the band $d\in(h,h+\log_2m]$)

The leakage question (route 47 §4.4) is whether the low family ($\le m$ terms, dimension $\le h$, support $U_{\rm lo}$ with $\lvert U_{\rm lo}\rvert\le m2^h$) can nearly reproduce the projections of many high flats in the band. Three inputs from here:

1. **Where a leaking high flat must live.** A high flat $F$ with a constant fraction of its mass on $U_{\rm lo}$ has $\lvert F\cap U_{\rm lo}\rvert\ge2^d/\mathrm{poly}$. The low flats meeting $F$ cut out subflats $M_j=F\cap A_j$ of dimension $\le h$, and at least $2^{d-h}/\mathrm{poly}(m)$ of them are needed. Each non-orthogonal pair $(F,j)$ has a nondegenerate relative Hessian on $M_j$ (Lemma 1.1), so $\lvert\langle\hat F,\hat s_j\rangle\rvert=2^{-(d+d_j-\dim M_j)/2}\le2^{-d/2}$ (Proved). Leakage therefore needs amplification by $G_{ll}^{-1}$, i.e. an ill-conditioned low subfamily inside $F$'s support.
2. **Ill-conditioned low subfamilies are chains, and chains inside a flat share directions.** The only exponentially ill-conditioned (W$_5$) families I know are transfer-matrix chains (Entry 8). Chains avoid shared directions only through private fresh coordinates per link. **Inside a fixed $d$-flat $F$ there are only $d$ coordinates**, so a chain of more than about $d$ links inside $F$ must reuse directions. By Proposition 17.1 (in generic position), direction reuse is capped at 4 per direction, since R5 would fire. Hence a chain inside $F$ has $\lesssim4(2^d-1)/(2^{d_j}-1)$ links. For the growth needed, amplification $2^{\Theta(d)}$ at a per-link growth rate $\rho\le8^{1/w}$ with window $w$, the chain needs $\Omega(d\cdot w)$ links. With low links of dimension $d_j$ this is compatible with the count only if $d_j\le\log_2(4\cdot2^d/dw)$. **So the chain inside $F$ must be made of low flats of dimension $\ge$ roughly $d-\log(dw)$, which lies in the band, not below $h$, whenever $d-h>\log_2(dw)+2$.** (Sketch: the growth side uses the frozen-window bound, and genericity is assumed.)
3. **Net statement to hand over (Conjecture, Sketch proof above).** In an R5-free family, leakage into a band flat of dimension $d$ can come only from low terms of dimension $\ge d-O(\log(md))$. Since low terms have dimension $\le h<d$, leakage is impossible once $d-h\ge C\log_2(md)$. Since $C\log_2(md)\ge\log_2m$, this does **not** shrink route 47's band (width $\log_2m$). It only identifies the mechanism a band counterexample must use: an R5-free chain of *band-dimensional* flats reusing directions at most 4 times each. The band edge is where Corollary 17.2's constant and route 42's fattening bound must meet.

## Summary 4

1. **Sketch closed (Theorem 16.2, Proved).** In the ring $\mathbb F_2[x]/(\Phi_1^2\Phi_p\Phi_q\Phi_r)$ with $p,q,r\ge5$:
   - the direction spaces of three links in a residue class meet pairwise exactly in $\langle x^ku_1\rangle$ and have no triple relations. The ideals $u_kR\cong\mathbb F_2[x]/(1+x^{\ell})$ meet only in the weight-$\ell$ norm line, while the relevant combinations have weight $\le3$;
   - so by the gluing Lemma 16.1 a single Pauli stabilizes all three when their types agree, and sign pigeonhole makes R5 fire;
   - hence at most 4 links per residue class, $N\le4\min(p,q,r)$, and polynomial conditioning.

   This holds for link-dependent phases (only types matter).
2. **Gluing lemma (16.1, Proved)** and **direction-multiplicity bound (17.1, Proved in generic position):** in an R5-free family, a $u$-generic set of flats through a common direction has at most 4 members. **Counting (17.2):** $\lvert\mathcal K\rvert\le4\cdot2^{n'-d}$ for $d$-flats in an $n'$-dimensional span, under genericity.
3. **Conjecture 17.3 (band form of 15.1):** $\lvert\mathcal K\rvert\le C2^{n'-d}\mathrm{poly}(d)$ without genericity. The open cases are pairs meeting in $\ge2$ dimensions (corank-1 orthogonal pairs) and phase data chosen adversarially to break gluing on triples.
4. **For route 52 (Entry 18):**
   - leakage into a band flat of dimension $d$ must come through an ill-conditioned low chain inside it;
   - inside a $d$-flat, chains must reuse directions, and under R5 reuse is capped at 4 per direction (generic);
   - with the growth cap $\rho\le8^{1/w}$, the chain's links must have dimension $\ge d-O(\log(md))$.

   So leakage from terms of dimension $\le h$ is impossible once $d-h\ge C\log(md)$ (Sketch: genericity and uniform growth assumed). That is the same order as route 47's band, so **the band is not shrunk**. The gain is a mechanism, not a closure: a band counterexample must be an R5-free chain of band-dimensional flats. Closing the band needs (i) Conjecture 17.3 without genericity and (ii) a uniform transfer-growth bound for link-dependent recurrences.

---

# Part 5: the two missing inputs

(Checked: `52-w6-band.md` still does not exist. `23-hybrid.md` ends at Summary 6 plus addendum; there is no Part VII yet. Route 23 §24 has reduced everything to **no capture** (Conj 24.4) and notes that the determinant route works only for clusters of size $O(\sqrt m/\log m)$, so it needs *localisation*. Input (2) below is a localisation tool of exactly that kind.)

### Entry 19. Input (2): a uniform growth bound, the depth lemma (Proved)

**Setting.** A family of flat states $t_1,\dots,t_M$, with amplitudes $2^{-d_k/2}$ times units, is **triangular with gap $g$** if there are points $p_1,\dots,p_M$ (pivots) with:
- $p_k\in A_k$;
- $p_k\notin A_l$ for $l>k$;
- for $l<k$, $p_k\in A_l$ only if $k-l\ge g$.

Let $K=\max_k\#\{l<k:p_k\in A_l\}$ and $\Delta=\max_{l,k}(d_k-d_l)_+$ over incident pairs.

**Lemma 19.1 (depth lemma).** For every coefficient vector $c$,
$$\lVert c\rVert_\infty\ \le\ \big(K\,2^{\Delta/2}+1\big)^{\lceil M/g\rceil}\cdot2^{d_{\max}/2}\,\Big\lVert\sum_kc_kt_k\Big\rVert_\infty .$$
Hence $\lambda_{\min}\ge M^{-1}\big(K2^{\Delta/2}+1\big)^{-2\lceil M/g\rceil}2^{-d_{\max}}$. The phases may vary from link to link arbitrarily. Only moduli enter, and those are quantised.

*Proof.* Put $v=\sum c_kt_k$ and read it at $p_k$. Only $t_k$ and the $t_l$ with $l<k$, $p_k\in A_l$ contribute there, and those have $l\le k-g$. So
$$2^{-d_k/2}\lvert c_k\rvert\le\lvert v(p_k)\rvert+\sum_{l\le k-g,\,p_k\in A_l}2^{-d_l/2}\lvert c_l\rvert .$$
With $M_k=\max_{l\le k}\lvert c_l\rvert$ this gives $\lvert c_k\rvert\le2^{d_k/2}\lVert v\rVert_\infty+K2^{\Delta/2}M_{k-g}$. Iterate over blocks of length $g$. For $\lambda_{\min}$ use $\lVert c\rVert_2^2\le M\lVert c\rVert_\infty^2$ and $\lVert v\rVert_\infty\le\lVert v\rVert_2$. $\square$

**Applications.**
- **Ring chain (Entries 13–16).** Pivots are $p_k=z_k$ (offset 0), $g=a_{\min}$ (the smallest nonzero element of $I$), $K\le7$, $\Delta=0$. The boundary point terms are pivots of themselves at the end. So $\lambda_{\min}\ge\mathrm{poly}^{-1}\cdot8^{-2N/a_{\min}}$ **for arbitrary link-dependent phases**. With $N\le4\min(p,q,r)$ from Theorem 16.2 this is $\ge1/\mathrm{poly}$. **The last Sketch in the ring-chain analysis is closed.**
- **Fibonacci chain (Entry 8).** $g=1$, $K=2$, so the bound is $3^{-2N}$, against the true $1.44^{-2N}$. The lemma is sharp in form: exponential in the depth $M/g$.
- **Localisation (for route 23 §25).** Lemma 19.1 bounds $\lambda_{\min}$ by the **depth $M/g$ of the pivot order**, not by $\sum d_j$ as the determinant bound does. So any cluster that admits a triangular order with depth $O(\sqrt m/\log(K2^{\Delta/2}))$ has $\lambda_{\min}\ge2^{-O(\sqrt m)}\cdot\mathrm{poly}$. The needed threshold $\approx r^62^{-0.86\sqrt m}$ then holds once the depth constant is small enough. This is the localised determinant route 23 is looking for, in the triangular case.

**Limitations (stated honestly).**
- (a) General independent families need not admit a triangular order with large gap (every term must have a pivot not covered by later terms). Families with no private points (Entry 12(ii)) may have no pivots at all, and for those the lemma says nothing.
- (b) In the band, low terms have dimensions from $0$ to $h$, so $2^{\Delta/2}$ can be as large as $2^{h/2}$, and the bound degrades to depth $\gtrsim d/h\approx1$. The lemma is useful only for dimension-homogeneous chains.

### Entry 20. Input (1): pairs meeting in $\ge2$ dimensions, and adversarial phases

**Proposition 20.1 (stabilizer sharing is at most one direction per pair; Proved).** Let $F,F'$ be flat states in an R5-free family with $M=L_F\cap L_{F'}$ of any dimension $\mu$.
- Non-orthogonal pair: the relative Hessian is nondegenerate on $M$ (Lemma 1.1 plus route 23 Lemma 16.2). For $u\in M$, a common stabilizer with $X$-part $u$ exists iff $u$ lies in the radical, i.e. iff $u=0$. **No shared stabilizer**, although they share $\mu$ directions.
- Orthogonal pair with overlapping supports: the relative Hessian has corank exactly 1 on $M$, with a twisted radical $\langle u_0\rangle$ (route 23 Lemma 16.2 and §16). The common stabilizers have $X$-part in $\langle u_0\rangle$ **only**, with opposite signs.
- Disjoint pair: route 23's Lemma 16.2 caps $\dim X(\mathcal I)\le1$ directly.

So the *stabilizer*-sharing structure is always rank $\le1$ per pair, whatever $\mu$ is. Gluing (Lemma 16.1) applies to the family of flats that pairwise share a stabilizer along the same line $\langle u\rangle$.

**Proposition 20.2 (Conjecture 17.3 is FALSE as a count; Proved).** Take $n'$ even and a Kerdock set of $2^{n'-1}$ quadratic forms on $V=\mathbb F_2^{n'}$ with pairwise nondegenerate differences. The corresponding full-support states ($d=n'$) are pairwise non-orthogonal pure-$Z$ with overlap $2^{-n'/2}$, share no stabilizer, and are R5-free. So $\lvert\mathcal K\rvert=2^{n'-1}\gg C2^{n'-d}\mathrm{poly}(d)=C\,\mathrm{poly}(n')$.

Sharing **directions** is unrestricted. Only sharing **stabilizers** is restricted. Such families are, however, well-conditioned ($\lambda\ge1-\lvert\mathcal K\rvert2^{-n'/2}$ when $\lvert\mathcal K\rvert\ll2^{n'/2}$). This matches the lesson of Entries 13–16: ring-chain ill-conditioning came from *stabilizer* sharing, which R5 caps.

**Corrected statement (Proposition 20.3; Proved in the gluing case).** For a line $\langle u\rangle$, let $\mathcal K_u$ be the flats of an R5-free family that pairwise share a stabilizer with $X$-part $u$. If $\mathcal K_u$ has no triple relations among its direction spaces beyond those forced by pairwise intersections, then $\lvert\mathcal K_u\rvert\le2$. Proof: a common Pauli exists by Lemma 16.1 (pairwise consistency plus no extra relations), and three $\pm1$ signs cannot be pairwise opposite.

**Adversarial phases (partial).** Gluing can fail only on a triple relation $d_1+d_2+d_3=0$ ($d_i\in D_i$ not in the pairwise intersections) with $\beta_1(d_1)+\beta_2(d_2)+\beta_3(d_3)=1$.
- Such a relation forces $\dim(D_1+D_2+D_3)\le\sum\dim D_i-3$.
- The adversary can then indeed choose phases to evade: the $\beta_i$ are free off the pairwise intersections, and one bit decides the relation.
- **So without genericity, $\lvert\mathcal K_u\rvert$ is not bounded by pigeonhole alone. I could not bound it.**
- In the only ill-conditioned constructions known (dyadic, Fibonacci, ring), the stabilizer-sharing families are generic. So the escape needs a genuinely new configuration: several flats pairwise sharing a stabilizer along $u$, with opposite signs pairwise, and with triple relations whose $\beta$-parity is odd.

A small example of the evasion is still missing. Two constraints must hold together: the pairwise-opposite-sign condition, and the requirement that every pair is orthogonal and corank-1 twisted on its full intersection $M$, not just on $u$ (Prop 20.1). Whether both can hold for $\ge3$ flats is exactly the open case.

### Entry 21. Consequences for (PC) / capture

- The capture problem (route 23 Conj 24.4) needs the low family to be super-polynomially ill-conditioned *in the directions meeting a high flat*.
- **Mechanisms of ill-conditioning, classified by what they use:**
  - (i) stabilizer sharing across many terms: dyadic, ring chains. R5 caps this at 2 per shared line in generic position (Prop 20.3); the non-generic case is open (Entry 20).
  - (ii) transfer matrices with pivots (Fibonacci). The depth lemma bounds it by depth. Such chains need private pivot points, hence private parts, which cost $2^d$ in dimension $d$.
  - (iii) no-pivot, no-sharing families: unknown. Kerdock-type sharing of directions without stabilizers is well-conditioned.
- **So a capture counterexample must be of type (iii), or non-generic type (i).** Both are outside every construction I know. This is my current best evidence for (PC).

## Summary 5

1. **Input (2), uniform growth: Proved (depth lemma 19.1).** For a family with a triangular pivot order of gap $g$, at most $K$ earlier incidences per pivot, and dimension spread $\Delta$:
$$\lambda_{\min}\ge M^{-1}\big(K2^{\Delta/2}+1\big)^{-2\lceil M/g\rceil}2^{-d_{\max}},$$
   for **arbitrary link-dependent phases**. This closes the last Sketch in the ring chain: $\lambda_{\min}\ge1/\mathrm{poly}$ under R5, with $N\le4\min(p,q,r)$ and $g=a_{\min}$. It is the localised determinant-type bound route 23 §25 asked for, governed by pivot depth instead of $\sum d_j$. Limitations: it needs pivots, and it degrades when dimensions vary ($2^{\Delta/2}$), so it does not by itself close the band.
2. **Input (1), non-generic intersections: partly done.**
   - **Proved (20.1):** in an R5-free family, any pair shares stabilizers along at most one line, whatever $\dim(L_F\cap L_{F'})$ is. Non-orthogonal pairs share none; orthogonal ones share only the twisted radical, with opposite signs.
   - **Proved (20.2): Conjecture 17.3 is FALSE as a count.** Kerdock families give $2^{n'-1}$ R5-free full flats sharing all directions. They are well-conditioned, so this does not threaten (PC).
   - **Proved (20.3):** the corrected statement, at most 2 flats sharing a stabilizer along a given line, holds when triple gluing is consistent.
   - **Open:** adversarial phases can break gluing only through triple relations of odd $\beta$-parity. Whether $\ge3$ flats can pairwise share along $u$ with pairwise opposite signs, all pairs being orthogonal and corank-1 twisted on their full intersections, is the single open configuration.
3. **(PC) status.** Known ill-conditioning mechanisms are either stabilizer sharing (capped by R5, generic case), pivoted transfer chains (bounded by depth, and needing private parts that cost $2^d$), or absent. A capture counterexample must use the non-generic sharing configuration of Entry 20 or a pivot-free, sharing-free ill-conditioned family, for which I know no example.

---

*Note from route 21 (`21-slope.md` Part IV, §14–15), for routes 23, 40 and 52.* Two lemmas that may be reusable here.
1. **Dimension-window trick (Thm 14.1).** If some window $(T_0,T_0+g]$ with $g=2\log_2r+6$ contains no term's dimension, then the terms above it, $H$, have total mass $\le r^22^{-g}\le1/64$ on the supports of the terms below it, $L$. **No Gram or conditioning information about $L$ is needed.** Route 23's fidelity argument then bounds $\lVert c_H\rVert^2\le2.07\lVert\psi\rVert^2$, and the edges outside $U_L$ force $\lvert H\rvert=\Omega(N^2/\lVert\psi\rVert^2)$. So ill-conditioned low families (Fibonacci, flat+points) are harmless whenever such a gap exists. In route 21's near-tight pair-block case, almost all terms have dimension $\approx m/2$, so a gap exists. This gives $r\ge(\tfrac12+c/\log^2m)m$ there, without (PC).
2. **Cocycle lemma for shared blocks (Lemma 15.1).** For terms sharing a weight-2 block $\mathrm{Even}(B)$, the commutator of killers with $X$-parts $a,a'$ is $a^{\mathsf T}(B_k+B_l)a'$, and $M_{kl}=B_k+B_l$ is a cocycle ($M_{kl}+M_{lj}=M_{kj}$). So among any 3 terms sharing a block of size $\ge3$, two admit commuting killers on a 3-set (rate $2/3$). The surviving pairs have $M_{kl}$ equal to the dot product on $\mathrm{Even}(B)$: exactly sieve pairs.

---

# Part 6: the triple configuration, and pivot-free families

(Checked: `23-hybrid.md` now has Part VII, §26–27: exact component localisation of the Schur complement via Cauchy–Binet volumes, Thm 26.2 and Cor 26.3. There is no Part VIII yet. `52-w6-band.md` is still absent.)

### Entry 22. The open triple configuration EXISTS, and gluing failure is forced (Proved)

**Construction (the frustrated triangle).** In $\mathbb F_2^3$ take $u=e_1$ and three planes containing direction $e_1$:
$$F_1=\{x_3=0\},\qquad F_2=\{x_2=0\},\qquad F_3=\{x_2+x_3=1\}.$$
In the quotient $\mathbb F_2^3/\langle e_1\rangle\cong\mathbb F_2^2$ (coordinates $(x_2,x_3)$) these are three lines of the three different directions, forming a triangle with vertices $q_{12}=(0,0)$, $q_{13}=(1,0)$, $q_{23}=(0,1)$. The point $(1,1)$ is uncovered. Each pair of planes meets in exactly one $e_1$-line, and $D_i\cap D_j=\langle e_1\rangle$.

Phases, written as the value at $x_1=0$ and then $x_1=1$ on each $e_1$-line:
- $F_1$: $(1,1)$ on $q_{12}$ and on $q_{13}$;
- $F_2$: $(1,-1)$ on $q_{12}$, $(1,1)$ on $q_{23}$;
- $F_3$: $(1,-1)$ on $q_{13}$, $(1,-1)$ on $q_{23}$.

Each is $\pm1$-valued on a plane, hence a stabilizer phase.

*Checks.*
- **Pairwise orthogonal.** The overlaps on the intersection lines are $1\cdot1+1\cdot(-1)=0$ for all three pairs.
- **Twisted relative phase.** On each intersection line (the full $M=L_i\cap L_j=\langle e_1\rangle$) the relative phase has step $-1$: the corank-1 twisted form of route 23 Lemma 21.1.
- **Pairwise sharing.** Each pair shares a stabilizer $\pm X^{e_1}Z^w$, since the types agree (all steps real). $D_i+D_j=\mathbb F_2^3$ contains both base points, so the relative sign is fixed, and it is opposite. So the family is **R5-free**.

**Lemma 22.1 (sign frustration forces gluing failure).** Let $s_i(q)=\phi_i(x+e_1)/\phi_i(x)$ be the step of $F_i$ over the quotient point $q$. A common Pauli $\omega X^{e_1}Z^w$ for all three would need $s_i(q)=\sigma_i\,\omega\,\chi(q)$ with $\chi$ an affine character of $\mathbb F_2^2$. Around the triangle, the product of $\chi$-ratios is $1$. But
$$\prod_i\frac{s_i(q)}{s_i(q')}=\frac{s_1(q_{12})}{s_2(q_{12})}\cdot\frac{s_2(q_{23})}{s_3(q_{23})}\cdot\frac{s_3(q_{13})}{s_1(q_{13})}=(-1)^3=-1 .$$
So no common Pauli exists. **More generally, pairwise-opposite sharing along one direction is a sign cocycle with value $-1$ on every triangle.** A common Pauli would give signs $\sigma_1,\sigma_2,\sigma_3$ with pairwise products all equal to $-1$, which is impossible. So in R5-free families, gluing failure on every sharing triangle is **automatic**, not adversarial. This answers the Entry 20 question: Prop 20.3's pigeonhole never applies to R5-free families, because it is already absorbed into R5.

**Is it ill-conditioned?** No: three pairwise orthogonal states, $\lambda_{\min}=1$.

### Entry 23. The key observation: in R5-free families, sharing is invisible to the Gram matrix (Proved)

**Proposition 23.1.** In an R5-free family, $G_{kl}\ne0$ implies that $k,l$ share **no** stabilizer with nonzero $X$-part. Proof: route 23 Lemma 16.2 (non-orthogonal pairs have $X(\mathcal I)=0$). Contrapositive: every pair that shares a stabilizer direction, like the frustrated triangle, is **orthogonal**, so it contributes $0$ to $G$.

**Consequence.** After R5, the Gram matrix is supported on the **non-orthogonality graph $\Gamma$**, whose edges are exactly the pure-$Z$ pairs with nondegenerate relative Hessian on $L_k\cap L_l$ and modulus $\lvert G_{kl}\rvert=2^{-\dim(L_k+L_l)/2}$ (Lemma 1.1).
- Stabilizer sharing, dyadic- or ring-type, cannot create ill-conditioning in an R5-free family *through $G$*. Its only possible role is geometric: which supports overlap.
- So the "mechanism (i)" of Entry 21 is **fully neutralised by R5**. Every R5-free ill-conditioning comes from $\Gamma$: a weighted graph with dyadic edge moduli $2^{-\delta_{kl}/2}$ (with $\delta_{kl}\ge\max(d_k,d_l)$) and free unit phases, subject to PSD realisability.

This matches route 23 Part VII, whose localisation is over the connected components of $\Gamma$.

### Entry 24. Removing pivots: what the $\Gamma$-structure gives

**24.1 Trees of depth 1: stars (route 23 Thm 20.1).** $\lambda_{\min}\ge\tfrac12(1-K)\ge2^{-D_+-1}$ by dyadic quantisation of the Kraft sum. This is pivot-free: a point-centre star in which every satellite point is covered by other satellites is allowed, e.g. the four planes of route 23 §18.1 minus one.

**24.2 General $\Gamma$-trees: leaf-elimination (Proved as a recursion, not a bound).** If $\Gamma$ is a forest, eliminate leaves. The Schur pivot at a vertex $k$ with children $c$ is
$$\pi_k=1-\sum_c\frac{\lvert G_{kc}\rvert^2}{\pi_c},\qquad\lvert G_{kc}\rvert^2=2^{-\delta_{kc}},$$
and $\lambda_{\min}\ge\min_k\pi_k/\mathrm{poly}$ (standard for tree-patterned matrices, via $LDL^*$ with bounded multipliers when $\pi$'s are bounded below).
- With all children leaves ($\pi_c=1$), $\pi_k$ is a positive element of $2^{-D}\mathbb Z$, so it is $\ge2^{-D}$ (Kraft).
- With deep trees the $\pi$'s become non-dyadic rationals and the quantisation is lost.
- But $\pi_k$ tiny needs $\sum_c2^{-\delta_{kc}}/\pi_c\approx1$. If some child has $\pi_c\le\epsilon$, then $2^{-\delta_{kc}}<\pi_c\le\epsilon$, so $\delta_{kc}>\log_2(1/\epsilon)$ and the child has dimension $\ge\log_2(1/\epsilon)$.
- **So in a $\Gamma$-tree, a pivot of size $\epsilon$ at depth $t$ needs dimensions $\gtrsim\log_2(1/\epsilon)$ at depth $t-1$, which caps depth-wise amplification.** Following the recursion down one path gives $\epsilon_{\rm parent}\gtrsim2^{-D}\epsilon_{\rm child}$-type bounds only if no cancellation between siblings occurs. I could not close this, so for trees: **Conjecture 24.1:** $\lambda_{\min}\ge2^{-O(D)}/\mathrm{poly}(m)$.
- For comparison, pivoted Fibonacci chains are $\Gamma$-paths with **cycles through shared points**: consecutive planes and planes two apart are both $\Gamma$-adjacent, so their $\Gamma$ is not a tree. Their exponential ill-conditioning in $m$ at $D=2$ comes from $\Gamma$ being a "thick path" (bandwidth 2) whose near-null vector is governed by a transfer matrix. The depth lemma 19.1 handles such families *when pivots exist*.

**24.3 Can the pivot requirement be dropped? Partial answer (Proved).** For a thick-path $\Gamma$ of bandwidth $b$ (edges only between indices differing by $\le b$), write the near-null condition in the Gram form $(Gc)_k=\lambda c_k$ rather than pointwise. $G$ is banded with unit diagonal and off-diagonal moduli $2^{-\delta/2}$. A banded Hermitian matrix is the Gram matrix of our family, so its null-ish vectors satisfy a transfer recurrence of order $2b$ with coefficients $G_{k,k\pm j}$. Growth per step is bounded by $\max\big(1,\ (\sum_{j}\lvert G_{k,k\pm j}\rvert)/\lvert G_{k,k+b}\rvert\big)$, which can be as large as $2b\,2^{\delta_{\max}/2}$. So:
$$\lambda_{\min}\ \ge\ \mathrm{poly}(m)^{-1}\big(2b\,2^{D/2}\big)^{-2m/b}\qquad(\text{banded }\Gamma\text{, no pivots needed}).$$
- This is exponential in $m$ at bounded $D$. It is **correct but weak**, since Fibonacci attains exponential-in-$m$ decay at $D=2$.
- So for banded $\Gamma$ the pivot-free depth lemma holds with depth $m/b$. What is lost is exactly what the Fibonacci chain uses: bounded dimension does not prevent decay exponential in $m$.
- For (PC) we need decay in $D$, not in $m$: a capturing component must have excess volume $\ge0.86\sqrt m$ (route 23 Cor 26.3). The combination gives: **a capturing component in a banded $\Gamma$ of bandwidth $b$ must have length $\gtrsim b\cdot0.86\sqrt m/(\log_2(2b)+D/2)$.** With $D=O(\log m)$ in the band, that is $\gtrsim b\sqrt m/\log m$ terms, which is allowed ($\le m$). **Not a contradiction.**

### Entry 25. Can a pivot-free, sharing-free ill-conditioned family exist?

- **Exact dependencies: yes.** Route 23 §18.1 (four planes plus $\delta_0$) is pivot-free after adding $\delta_0$, since every point is covered at least twice. Its only $\Gamma$-edges are centre–satellite, and it is Kraft-tight.
- **Super-polynomial ill-conditioning with small $D$: unknown.** The obstruction above is quantisation. A pivot-free family has no point where a single coefficient is read off, so near-null vectors must cancel at every point with at least 2 terms. Under R5 the only non-zero Gram couplings are $\Gamma$-edges of dyadic modulus.
- **Pointwise pairwise cancellation is impossible on lines (Lemma 1.1).** For two non-orthogonal terms the relative phase is nondegenerate on the intersection. So at most a quadric level set of the intersection cancels pairwise, and the rest needs 3 or more terms per point.
- **Heuristic.** A pivot-free near-null vector needs every point covered at least 3 times on at least half of each pairwise intersection. That forces supports to overlap in $\ge2$ dimensions frequently, and such pairs have small moduli $2^{-\dim(L+L')/2}$. The family then looks more like the Kerdock case (well-conditioned) than like a chain.

**Conjecture 25.1 (pivot-free conditioning).** For an R5-free independent family in which every support point lies in at least 2 supports, $\lambda_{\min}\ge2^{-O(D)}/\mathrm{poly}(m)$, where $D$ is the maximum dimension.

With the depth lemma (pivoted parts) and route 23 Cor 26.3 (components need excess volume $\ge0.86\sqrt m$), Conjecture 25.1 would give (PC) in the band, with $D=O(\log m)$. It is consistent with every example: stars attain $2^{-D-1}$, and Fibonacci is pivoted.

## Summary 6

1. **The open triple configuration exists (Entry 22, Proved), and it is harmless.** Three planes $\{x_3=0\},\{x_2=0\},\{x_2+x_3=1\}$ of $\mathbb F_2^3$, all containing direction $e_1$, with $\pm1$ phases whose steps along $e_1$ are opposite on each intersection line:
   - pairwise orthogonal, with twisted corank-1 relative phases;
   - pairwise sharing $\pm X^{e_1}Z^w$ with opposite signs;
   - no common Pauli.

   **Gluing failure is forced (Lemma 22.1):** pairwise-opposite sharing is a sign cocycle equal to $-1$ on every triangle, while a common Pauli would force the triangle product to be $+1$. The triple is orthonormal ($\lambda=1$).
2. **Key observation (Prop 23.1, Proved).** In an R5-free family, every stabilizer-sharing pair is orthogonal, so sharing contributes nothing to the Gram matrix. **All R5-free ill-conditioning lives on the non-orthogonality graph $\Gamma$** of pure-$Z$ pairs with dyadic moduli $2^{-\dim(L+L')/2}$, which is exactly where route 23's Part VII localisation works. Mechanism (i) of Entry 21 is fully neutralised by R5.
3. **Removing pivots (Entry 24).**
   - For stars, route 23's $2^{-D-1}$ is pivot-free.
   - For $\Gamma$-trees, leaf elimination shows that small pivots force high-dimensional children. A bound $2^{-O(D)}$ is conjectured (24.1), not proved.
   - For banded $\Gamma$ (bandwidth $b$), a pivot-free transfer bound $\lambda_{\min}\ge(2b2^{D/2})^{-2m/b}/\mathrm{poly}$ holds (Proved). It is exponential in $m$, consistent with Fibonacci, and combined with route 23 Cor 26.3 it forces capturing components to have length $\gtrsim b\sqrt m/\log m$. That is allowed, so there is no contradiction.
4. **Conjecture 25.1 (pivot-free conditioning):** $\lambda_{\min}\ge2^{-O(D)}/\mathrm{poly}(m)$ when every support point is covered at least twice.

---

# Part 7: $\Gamma$-trees, and framing 25.1 for route 23's Thm 28.3

(Checked: `23-hybrid.md` Part VIII, §28–29. Thm 28.3: private mass or low cover gives $\Lambda\ge\tau=256r^62^{-D_\theta}$. The residual is fully covered band flats with heavy near-duplicate partners (Lemma 29.1–29.2) at 2–4-fold cover.)

### Entry 26. On a $\Gamma$-tree the phases drop out (Proved)

If the non-orthogonality graph $\Gamma$ of an independent family is a forest, conjugating $G$ by a diagonal unitary makes every off-diagonal entry $-w_{kl}$ with $w_{kl}=2^{-\delta_{kl}/2}>0$ and $\delta_{kl}=\dim(L_k+L_l)$ (Lemma 1.1). A tree is bipartite, so the phases along any tree can be absorbed. Hence $G\cong I-A$ with $A\ge0$ the weighted adjacency matrix, and
$$\lambda_{\min}(G)=1-\lambda_{\max}(A)\quad\text{(Perron–Frobenius)}.$$
Conjecture 24.1 thus becomes a statement about weighted trees with **dyadic squared weights** $w^2\in\{2^{-1},2^{-2},\dots,2^{-2D}\}$. Leaf elimination gives Schur pivots $\pi_k=1-\sum_{c}w_{kc}^2/\pi_c$. Every non-root pivot satisfies $\pi_c>w_{\text{parent},c}^2\ge2^{-2D}$ (Proved: otherwise the parent's pivot would be $\le0$).

### Entry 27. Conjecture 24.1 is FALSE at the level of Gram patterns (Proved)

**The pattern.** A path $v_1,v_2,\dots$ with squared edge weights
$$w_1^2=\tfrac12,\qquad(w_2^2,w_3^2,w_4^2,w_5^2)=(\tfrac18,\tfrac12,\tfrac14,\tfrac18),\qquad\text{then period }(\tfrac18,\tfrac18,\tfrac12,\tfrac14)\text{ from }w_5\text{ on},$$
i.e. $\delta$-sequence $1,3,1,2,3,3,1,2,3,3,1,2,\dots$, so all $\delta\le3$ and all dimensions $\le3$.

**Positive definite for every length (Proved).** The pivots are $\pi_1=1$, $\pi_2=\tfrac12$, $\pi_3=1-\tfrac{1/8}{1/2}=\tfrac34$, $\pi_4=1-\tfrac{1/2}{3/4}=\tfrac13$, $\pi_5=1-\tfrac{1/4}{1/3}=\tfrac14$, $\pi_6=1-\tfrac{1/8}{1/4}=\tfrac12$. From then on the cycle $\tfrac12\to\tfrac34\to\tfrac13\to\tfrac14\to\tfrac12$ repeats. All pivots are positive, so every finite section $G_N$ is positive definite.

**Exponentially small $\lambda_{\min}$ (Proved by hand computation).** Solve $(Gc)_k=-w_{k-1}c_{k-1}+c_k-w_kc_{k+1}=0$ from the left, with $c_1=1$:
$$c=(1,\sqrt2,2,\tfrac3{\sqrt2},\sqrt2,\ 1,\sqrt2,\tfrac32,1,\ \tfrac1{\sqrt2},1,\tfrac3{2\sqrt2},\tfrac1{\sqrt2},\ \tfrac12,\dots).$$
Each period of 4 multiplies the block $(1,\sqrt2,\tfrac32,1)$ by $2^{-1/2}$. Checks at $k=6..9$:
- $-\tfrac1{2\sqrt2}\sqrt2+1-\tfrac1{2\sqrt2}\sqrt2=0$;
- $-\tfrac1{2\sqrt2}+\sqrt2-\tfrac1{\sqrt2}\tfrac32=0$;
- $-\tfrac1{\sqrt2}\sqrt2+\tfrac32-\tfrac12=0$;
- $-\tfrac12\tfrac32+1-\tfrac1{2\sqrt2}\tfrac1{\sqrt2}=0$.

So the truncated vector $c^{(N)}$ has $G_Nc^{(N)}=w_Nc_{N+1}e_N$, with $\lvert w_Nc_{N+1}\rvert=O(2^{-N/8})$, while $\lVert c^{(N)}\rVert\ge2$. Hence
$$\lambda_{\min}(G_N)\le O(2^{-N/4}),$$
exponentially small in $N$ at $\delta\le3$. The period transfer matrix has trace $\sqrt2+1/\sqrt2>2$ (eigenvalues $2^{\pm1/2}$). The left boundary lands exactly on the decaying direction; this is an "edge state", possible because all data are rational.

**Consequence.** No bound of the form $2^{-O(D)}/\mathrm{poly}(m)$ follows from "$\Gamma$ is a tree + dyadic moduli + PSD". **A proof of Conj 24.1 (and of 25.1) must use the stabilizer geometry, not just the Gram pattern.** Whether this pattern is realizable by an R5-free family of stabilizer states is the real question.

### Entry 28. Realizability: a geometric obstruction to such paths (Proved lemmas, Sketch conclusion)

**Lemma 28.1 (single-point meetings are non-orthogonal; Proved).** If two flat states' supports meet in exactly one point, their overlap is a single nonzero product of amplitudes. So they are $\Gamma$-adjacent.

**Lemma 28.2 (non-adjacent meetings are twisted flats of dimension $\ge1$; Proved).** In an R5-free family, if $X,Y$ are not $\Gamma$-adjacent but their supports meet, then $A_X\cap A_Y$ is a flat of dimension $\ge1$ on which the relative phase is corank-1 twisted (route 23 Lemma 16.2 plus Lemma 28.1).

**Trying to realize Entry 27 (Sketch).**
- An edge with $\delta=1$ joins two terms of dimension $\le1$: a point on a line, or two lines on the same support with relative step $\pm i$.
- A $\delta=3$ edge joins, for example, a 3-flat and a line inside it (relative step $\pm i$), a plane and a line meeting it in a point, or two planes meeting in a line.
- Non-adjacent terms that meet must, by Lemma 28.2, meet in a line or more with relative step $-1$ (twisted).

I tried the natural block "3-flat $E$ – point – line – line – 3-flat $E'$". It fails at once: the point at distance 3 from $E'$ would lie in $E'$ (forced by the twisted-containment requirement on the line through it), and a point inside a flat is always non-orthogonal to it. The variant with two lines on one support $\ell$ followed by a plane $\Pi\supseteq\ell$ forces $\Pi\subset E$ with corank-1 twisted relative phase (fine). But then $E'$ must contain $\ell$ and be $-1$-twisted against both lines on $\ell$, whose steps differ by $\pm i$, which is impossible. Escaping via planes meeting $E$ in twisted lines is allowed by Lemma 28.2, but I could not close a full period.

**Observation (Sketch).** Every realization attempt fails for the same reason. **Twisted non-adjacency is a sign condition ($-1$ steps), and two terms that are adjacent to a common neighbour with $\pm i$ steps cannot both be $-1$-twisted against a third term along the same line.** This is the same frustration as in Lemma 22.1, now along $\Gamma$-paths. It suggests that realizable $\Gamma$-paths with $\delta=1$ edges are rigid. The edge-state pattern needs $\delta=1$ edges ($w^2=\tfrac12$), because the cycle needs a weight $\ge$ its pivot $\tfrac13$.

**Conjecture 28.3 (realizable $\Gamma$-paths).** Along a $\Gamma$-path in an R5-free family, a $\delta=1$ edge cannot be followed within distance 3 by another term meeting the same line. Consequently the pivot cycle of Entry 27 is not realizable, and realizable $\Gamma$-trees obey $\lambda_{\min}\ge2^{-O(D)}/\mathrm{poly}(m)$. **Open.**

### Entry 29. Conjecture 25.1 framed to plug into route 23's Thm 28.3

Thm 28.3 needs, for each fully covered high flat $F$ with no private point (the residual of Cor 28.4), a substitute for the private mass $\pi_F$. The natural one is the **orthogonal-complement mass**
$$\pi^\perp_F:=\mathrm{dist}^2\big(\hat F,\ \mathrm{span}(\mathcal C\setminus\{F\})\big).$$
Lemma 28.2 of route 23 goes through verbatim with $a_F$ = the component of $\hat F$ orthogonal to the span of the rest. It gives $\Lambda\ge\min(\min_{H_1}\pi^\perp_F,\tfrac12-c_2)$ (Proved: the $a_F$ are orthogonal to the other generators, so the cross terms vanish).

So route 23 needs:

> **(25.1$^\ast$) Heavy-partner deficit.** In an R5-free independent family of $\le r$ terms of dimension $\le D$, every term $F$ of dimension $\ge2\log_2r+2$ has $\pi^\perp_F\ge2^{-O(D)}/\mathrm{poly}(r)$.

This is Conj 25.1 localised to one high term. The pivot-free case is exactly the fully covered case.

**What is known.**
- (25.1$^\ast$) holds when $F$ has a private point ($\pi^\perp_F\ge\pi_F$), by route 23.
- It holds when $F$'s $\Gamma$-neighbourhood is a star of pairwise orthogonal terms (Kraft: $\ge2^{-D-1}$).
- It fails **as a Gram-pattern statement** (Entry 27: the far end of the path is a high-index term with $\pi^\perp\approx\lambda_{\min}$ up to poly).

So its proof needs Conjecture 28.3-type rigidity: realizable heavy-partner structures cannot carry edge states. By Lemma 29.1–29.2 of route 23, heavy partners share $(d-\log r)$-dimensional subflats, i.e. $\delta_{Fk}=d+d_k-\dim M\le d_k+\log_2r$. The relevant $\Gamma$-weights around a band flat are then $\ge2^{-(d_k+\log r)/2}$: **heavy edges**. That is the regime where Entry 27-type edge states would live. So the rigidity question for heavy edges is precisely the residual of Thm 28.3.

## Summary 7

1. **$\Gamma$-trees reduce to weighted trees with dyadic weights (Proved, Entry 26):** $\lambda_{\min}=1-\lambda_{\max}(A)$, the phases are irrelevant, and non-root Schur pivots exceed $2^{-2D}$.
2. **Conjecture 24.1 is FALSE as a Gram-pattern statement (Proved, Entry 27).** A path with squared weights $\tfrac12,\tfrac18,\tfrac12,\tfrac14,\tfrac18$ and then period $(\tfrac18,\tfrac18,\tfrac12,\tfrac14)$ ($\delta\le3$) is positive definite for every length. Its pivots cycle through $\tfrac12,\tfrac34,\tfrac13,\tfrac14$. Yet $\lambda_{\min}(G_N)=O(2^{-N/4})$, because a left-anchored edge state decays by $2^{-1/2}$ per period (checked by hand). So tree structure plus dyadic moduli plus PSD does not give $2^{-O(D)}$. Any proof must use geometry.
3. **Realizability is the crux (Entry 28).**
   - Proved: single-point meetings are always non-orthogonal, and non-adjacent meetings in R5-free families are twisted flats of dimension $\ge1$.
   - Every attempt to realize the edge-state path fails on a sign frustration: $\pm i$ adjacency steps versus $-1$ twisted non-adjacency along the same line.
   - Conjecture 28.3 (rigidity of realizable $\Gamma$-paths with $\delta=1$ edges) would restore 24.1. It is open.
4. **Framing for route 23 (Entry 29).** Replace private mass by the orthogonal-complement mass $\pi^\perp_F$. Route 23's Lemma 28.2 goes through verbatim (Proved), so Thm 28.3 closes the residual under
   - **(25.1\*):** every high term has $\pi^\perp_F\ge2^{-O(D)}/\mathrm{poly}(r)$.

   This holds with a private point or with a star neighbourhood. It fails as a pure Gram-pattern statement. It needs rigidity of *heavy* $\Gamma$-edges around band flats, which is exactly the residual shape of route 23's Cor 28.4 and Lemma 29.1–29.2.

---

# Part 8: rigidity versus realization of the edge-state path

(Read first: `23-hybrid.md` Part IX, whose Conj 32.2 is "no delta capture in a small flat", and `42-scnc-algebraic.md` Part 2: Lemma 8.1 restriction, Cor 8.3 capture needs spread, Thm 9.1/Cor 9.2 coset localisation, Conj 10.1 diverse tilings.)

### Entry 30. Whether or not it is realizable, the edge-state path cannot capture (Proved)

**Proposition 30.1.** Let $\mathcal T$ be any family of $N$ stabilizer states of dimension $\le D_0$, however ill-conditioned. Let $A_h$ be a flat of dimension $d$ with $2^d>4\cdot N2^{D_0}$. Then $\lVert P_{\mathcal T}\hat s_h\rVert^2\le\tfrac14$.

*Proof.* By route 42's Cor 8.3, capture ($\lVert P\hat s_h\rVert^2>\tfrac14$) needs a vector $v\in\mathrm{span}(\Pi_{A_h}\mathcal T)$ supported on $\ge2^d/4$ points of $A_h$. Every such $v$ is supported in $A_h\cap\bigcup_{\mathcal T}A_j$, which has at most $N2^{D_0}$ points. $\square$

**Application.** The Entry 27 path has $D_0\le3$ and $N\le r$. For every band flat, $d\ge\ell+1\ge2\log_2r+2>\log_2(32r)$, so $2^d>32r\ge4N2^{3}$. **So the path, even if realizable and placed inside a band flat of dimension $2$–$3\log_2r$, never captures it.** It violates neither route 23's Conj 32.2 nor route 42's Conj 10.1. Those need pieces of total support $\ge2^d/4$, while the path is a local object: $\le8N$ points.

More generally, **any bounded-dimension ill-conditioning mechanism is irrelevant to (PC)**. That covers the Fibonacci chain, the path, and anything else of dimension $O(1)$. The same holds for dimension $D_0<d-\log_2(4N)$. Only pieces of dimension close to the band flat's own, $\ge d-\log_2(4r)$, can capture. This is route 23 Lemma 29.1's heavy-partner condition, recovered from the spread requirement.

### Entry 31. Towards rigidity (Conj 28.3): what is proved

**Lemma 31.1 (trap lemma; Proved).** Let $E$ be a flat state in an R5-free family, and $Y$ a term with $A_Y\subseteq A_E$ that is not $\Gamma$-adjacent to $E$ (so $Y$ is $-1$-twisted inside $E$).
- (a) Every term $Z$ that meets $A_Y$ and is not $\Gamma$-adjacent to $E$ meets $A_E$ in a flat of dimension $\ge1$ with twisted relative phase (Lemma 28.2).
- (b) No point term lies in $A_E$ unless it is $\Gamma$-adjacent to $E$.
- (c) If $Z$ is a line on the same support as $Y$ with relative step $\pm i$ to $Y$ (a $\delta=1$ edge), then $Z$'s relative step to $E$ is $\mp i$, so the pair $(Z,E)$ is non-orthogonal. Hence **a $\delta=1$ edge whose endpoints both lie inside $A_E$ forces both endpoints to be $\Gamma$-adjacent to $E$.**

*Proof.* (b): a point inside a flat has overlap $2^{-d_E/2}\ne0$. (c): relative steps multiply along the line: $(-1)\cdot(\pm i)=\mp i$, which is nondegenerate on the 1-dimensional intersection. $\square$

**Consequence for paths (Proved).** In a $\Gamma$-path, a vertex $E$ has only 2 neighbours. So at most one $\delta=1$ edge (two endpoints) can sit inside $A_E$, and only if both endpoints are $E$'s neighbours, which is impossible for a path unless $E$ is the middle vertex of a triangle. So **no $\delta=1$ edge of a $\Gamma$-path lies inside the support of a vertex at distance $\ge2$.**

**Realization attempts (Sketch; recorded because they show the mechanism).**
- (i) *Blocks with a 3-flat.* After line $\to$ point $\to$ line, the 3-flat $E$ at distance 2 must contain the line (Lemma 28.2). The next line must lie inside $E$ (a single-point meeting is non-orthogonal). Then the next $\delta=1$ edge is trapped inside $E$, which contradicts the Consequence above.
- (ii) *Blocks of planes, lines and points* (line $a$ $\to$ point $b$ $\to$ plane $c\supseteq a$ $\to$ plane $d$ with $d\cap c=c\setminus a$ $\to$ line $a'$ meeting $d$ in one point $x$ $\to$ point $b'$ $\to$ plane $c'\supseteq a'$ $\to\dots$).
  - The first period is realizable: all distance-$\ge2$ meetings are twisted lines, with phases arranged.
  - In the second period, $c'\supseteq a'\ni x\in d$ forces $c'\cap d$ to be a twisted line $\{x,x+s\}$ with $s\in L_d$. The next plane $d'$ must contain $c'\setminus a'\ni x+s$, so $d'\cap d\ne\emptyset$.
  - Each of the three choices of the second direction of $d'$ inside $L_d$ produces a single-point meeting with $c$ or $d$ at distance 4–5, or $d'=c'$. Fresh directions outside $L_d$ give $d'\cap d=\{x+s\}$, again a single point.
  - So the second period fails.

**The obstruction in words.** Every $\delta=1$ edge (a point on a line, or two lines on one support) together with its $\delta=2$ successor forces the next plane to **contain** the line (twisted containment). That line touches the previous period's plane, so the new plane must meet the old one in a twisted line. The new direction then lies in the old direction space, and fresh coordinates cannot enter. Direction spaces fail to refresh, and within two periods some pair at distance $\ge4$ meets in a single point. That is non-orthogonal, contradicting the path structure. **This is the rigidity phenomenon, but I have a proof only for the two block types tried, not for all realizations.** Conj 28.3 remains open.

### Entry 32. Where this leaves the programme

- For (PC), realizability of Entry 27-type paths is **moot** (Prop 30.1): bounded-dimension structure has too small a support to capture. The only relevant objects are near-tilings of a band flat by pieces of dimension $\ge d-\log_2(4r)$: route 42's Conj 10.1 and route 23's Conj 32.2.
- What *would* matter is a **heavy-piece analogue** of the edge state: a path or tree of pieces of dimension $\approx d-O(\log r)$ inside a band flat $A_h$, covering a quarter of it, with an edge state spread over the whole flat.
  - Heavy pieces inside $A_h$ are pairwise heavy partners of each other, meeting in dimension $\ge d-O(\log r)$.
  - Route 42's Cor 9.2 kills them if they share a common direction space $W$ of dimension $\ge2\log_2(4s)+\rho$.
  - Pieces of dimension $\ge d-\log_2(4r)$ in a $d$-flat pairwise share $\ge d-2\log_2(4r)$ dimensions. So at most about $\log_2(\#\text{pieces})\cdot2\log_2(4r)$ dimensions of $A_h$ are not shared by all of them.
  - **Hence heavy families inside a band flat are automatically near-aligned.** Their common direction space has dimension $\ge d-O(\log r\cdot\log k)$ for $k$ pieces. Cor 9.2 applies once this exceeds $2\log_2(4s)+\rho$, i.e. when $d\gtrsim\log r\log k$. In the band ($d\approx2$–$3\log_2r$) this fails by a $\log k$ factor, a genuine but narrow window.

  (Sketch: pairwise intersections of dimension $\ge d-a$ among $k$ subspaces give a common intersection of dimension $\ge d-a\lceil\log_2k\rceil$ only for nested or laminar families. In general only $\ge d-a(k-1)$ holds. So this is a heuristic.)

## Summary 8

1. **The edge-state path cannot capture, realizable or not (Prop 30.1, Proved).** Capture of a $d$-flat needs support $\ge2^d/4$ (route 42 Cor 8.3), while any family of $N$ states of dimension $\le D_0$ has support $\le N2^{D_0}$. So bounded-dimension ill-conditioning, whether the Fibonacci chain, the path, or anything of dimension $<d-\log_2(4N)$, is irrelevant to (PC). It violates neither route 23's Conj 32.2 nor route 42's Conj 10.1. Only heavy pieces (dimension $\ge d-\log_2(4r)$) can capture, which recovers route 23's heavy-partner condition from the spread requirement.
2. **Rigidity (Conj 28.3) is still unproved.**
   - Proved: the trap lemma. Inside the support of a term $E$, point terms and $\delta=1$ edges must be $\Gamma$-adjacent to $E$. So in a $\Gamma$-path no $\delta=1$ edge lies inside a vertex at distance $\ge2$.
   - Two explicit block designs (with a 3-flat, and with planes/lines/points) fail by the end of the second period. The reason is the same each time: twisted containment forces each new plane to reuse the previous plane's directions, until some pair at distance $\ge4$ meets in a single point. I did not prove that every realization fails.
3. **Net effect.** For (PC) the question has moved from "bounded-dimension ill-conditioning", which is now proved irrelevant, to **heavy-piece near-tilings of a band flat**.
   - Heavy pieces are near-aligned: pairwise intersections of dimension $\ge d-2\log_2(4r)$.
   - Route 42's Cor 9.2 handles them once the common direction space is large.
   - The remaining window is a $\log k$-factor gap between pairwise and common alignment. That is where the edge-state mechanism would have to be realized with heavy pieces, and it is the precise target for route 42's Conj 10.1.

---

# Part 9: the alignment window, and Conj 32.2*

(Read first: `58-referee-chain2.md`. The corrected target is **Conj 32.2\***: for every band flat $F$ ($\ell<d\le\ell+2\log_2r+3$), the projection of $\hat{\mathbf 1}_F$ (relative to $\omega_F$) onto the span of the $\le r$ restricted low pieces is $\le Kr2^{-d}$. Pieces may be nondegenerate **or corank-1 twisted** relative to $\omega_F$. Route 58 also checked that $\lvert g_i\rvert^2:=\lvert\langle e_0|\tau_i\rangle\rvert^2\in\{0,2^{-d}\}$ with no genericity.)

Notation: pieces $\tau_i$ on flats $B_i\subseteq F$ with direction spaces $L'_i=L_i\cap L_F$ and dimension $m_i$; $e_0=\hat s_F$.

### Entry 33. In-flat Gershgorin: capture needs near-parallel clusters (Proved)

**Lemma 33.1 (piece overlaps).** For two pieces, $\lvert\langle\tau_i|\tau_j\rangle\rvert\le2^{-(\dim(L'_i+L'_j)-\mathrm{rad}_{ij})/2}$. Here $\mathrm{rad}_{ij}$ is the radical dimension of the pair's relative phase restricted to $L'_i\cap L'_j$, and
$$\mathrm{rad}_{ij}\ \le\ 1+\dim(L_i\cap L_j)-\dim(L'_i\cap L'_j)\ \le\ 1+(d_i-m_i)+(d_j-m_j).$$
*Proof.* The Gauss sum over $B_i\cap B_j$ has modulus $2^{(\mu+\mathrm{rad})/2}$ with $\mu=\dim(L'_i\cap L'_j)$, normalised by $2^{-(m_i+m_j)/2}$. The pair's form on $L_i\cap L_j$ has radical $\le1$ (post-R5). Restricting to a subspace of codimension $c$ raises the radical by at most $c$ (route 42 Lemma 4.2 argument), and $c\le(d_i-m_i)+(d_j-m_j)$ bounds how far the low terms stick out of $F$. $\square$

**Proposition 33.2 (Gershgorin form of 32.2\*).** If every piece has
$$\sum_{j\ne i}2^{-(\dim(L'_i+L'_j)-\mathrm{rad}_{ij})/2}\le\tfrac12,$$
then $\lVert P\,e_0\rVert^2\le2\sum_i\lvert g_i\rvert^2\le2k2^{-d}\le2r2^{-d}$, which is **Conj 32.2\* with $K=2$**.

*Proof.* $G\succeq\tfrac12I$, then $g^*G^{-1}g\le2\lVert g\rVert^2$. $\square$

**Consequence.** A violation of 32.2\* needs, for some piece $i$, a **cluster** $\mathcal N_i=\{j:\dim(L'_i+L'_j)-\mathrm{rad}_{ij}\le2\log_2(2k)\}$ that is not negligible: $\sum_{j\in\mathcal N_i}2^{-(\cdots)/2}\gtrsim\tfrac14$. So the pieces must contain **near-parallel clusters**, whose direction spaces pairwise sum to dimension at most $s_{ij}:=\min(m_i,m_j)+O(\log k)$ up to radical. This replaces the vague "heavy pieces" of Entry 32 with a precise condition.

### Entry 34. Pairwise alignment does NOT give common alignment (Proved), but the counterexample does not capture (Proved)

**Example 34.1 (hyperplane cluster).** Fix an $s$-dimensional linear space $S\subseteq L_F$ and a point $x_0$. Take pieces $\tau_j$ on the flats $x_0+H_j$, where $H_j$ runs over $N$ distinct hyperplanes of $S$ ($m_j=s-1$). Give the $\tau_j$ quadratic phases whose pairwise relative Hessians on $H_i\cap H_j$ (dimension $s-2$) are nondegenerate. Such phases exist for $N$ up to the size of a symmetric rank-metric code of minimum rank $s-2$, which is exponential in $s$.
- Pairwise: $\dim(H_i+H_j)=s$, so all pairs are near-parallel in the sense of Entry 33 (excess 1 over $m_j$), with $\lvert G_{ij}\rvert=2^{-s/2}$.
- Common intersection: $\bigcap_jH_j$ can be $0$ (e.g. all hyperplanes of $S$, or $s$ of them in general position).

So **the "pairwise $\Rightarrow$ common alignment" heuristic of Entry 32 is FALSE**. Heavy near-parallel families can be completely non-laminar. The $\log k$ bound would need laminarity, and R5 does not force laminarity: this family is R5-free by construction, since all pairwise relative Hessians are nondegenerate.

**Proposition 34.2 (the hyperplane cluster satisfies 32.2\* when $N\le2^{s/2}/2$; Proved).** All pieces live in the coset $x_0+S$. So
$$\lVert Pe_0\rVert^2=2^{s-d}\,\lVert P\,e_0^S\rVert^2,$$
with $e_0^S$ the normalised restriction (only this coset carries piece mass; route 42 Thm 9.1 with $W=S$ and one occupied coset). Inside $x_0+S$ each piece overlaps $e_0^S$ by $\le2^{-s/2}$, and pieces overlap each other by $2^{-s/2}$. Gershgorin inside $S$ with $N2^{-s/2}\le\tfrac12$ gives $\lVert Pe_0^S\rVert^2\le2N2^{-s}$. Hence $\lVert Pe_0\rVert^2\le2N2^{-d}$. $\square$

In the band, $s\ge d-\log_2(4r)$ and $d\ge2\log_2r+2$, so $2^{s/2}/2\ge\sqrt r/2$. **So clusters of up to $\approx\sqrt r/2$ non-laminar near-parallel pieces are harmless.**

### Entry 35. What remains: large clusters, the Kerdock scale

The one uncovered regime: a cluster of $N$ pieces inside an $s$-dimensional coset of $F$ with
$$2^{s/2}/2<N\le r,\qquad\text{pairwise overlaps }2^{-s/2}\text{ (or }2^{-(s-1)/2}\text{ with radical }1\text{)}.$$
Gershgorin fails here. Capture inside the coset then requires the cluster's Gram matrix, $I$ plus entries of modulus $2^{-s/2}$ with free phases, to be ill-conditioned in a direction correlated with $e_0^S$.

**Proposition 35.1 (reduction; Proved).** Let $\mathcal K$ be a cluster of pieces all supported inside one coset $x_0+S$ ($\dim S=s$), each of dimension $\ge s-a$. Then
$$\lVert P_{\mathcal K}e_0\rVert^2\le2^{s-d}\cdot\min\Big(1,\ \frac{2\lvert\mathcal K\rvert2^{-s}}{\max(0,1-\lambda_{\rm def})}\Big),\qquad\lambda_{\rm def}:=\lVert G_{\mathcal K}-I\rVert .$$
So a 32.2\* violation needs $2^{s}\gtrsim Kr$ **and** $\lambda_{\rm def}\ge1-O(\lvert\mathcal K\rvert/(Kr))$. The phases must make $G_{\mathcal K}$ nearly singular.

**The Kerdock obstruction to proving more.** For $N$ full-support ($a=0$) R5-free phases on $S$ (pairwise relative corank $\le1$), rank-metric codes give families of size up to about $2^{2s}/\mathrm{poly}$ with all pairwise overlaps $\le2^{-(s-1)/2}$. Once $N>2^s$ they are **exactly dependent**. So:
- (a) R5-free near-parallel clusters *can* be singular. That needs $N>2^s$, and $2^s\ge2^{d-\log_2(4r)}\ge r/4\cdot2^{d-2\log_2r}$. In the band's lower half ($d\approx2\log_2r$) we have $2^s\approx r/4$, so $N\le r$ **can** exceed $2^s$.
- (b) But a dependency among full-support phases on $S$ does not by itself capture $e_0^S$. Capture needs the near-null combination to correlate with $e_0^S$, i.e. (Prop 32.1) to approximate the trivial-character delta in $S$'s twisted Fourier basis.

**Conjecture 35.2 (Kerdock-scale no-capture).** Let $N$ full-support stabilizer phases on $\mathbb F_2^s$ have pairwise relative Hessians of corank $\le1$, none of them the constant phase $e_0$ (whose own relative phases to all pieces are nondegenerate or twisted). Then the squared projection of $e_0$ onto their span is $\le CN2^{-s}$.

By Prop 35.1 and coset localisation, Conj 35.2 implies 32.2\* for clusters in one coset, with $K=2C$. Evidence and structure:
- It is a statement about **one** MUB-type configuration. By Lemma 8.2 of route 42, every piece is unbiased to $e_0$'s basis.
- A capturing combination must have $\ell^1$-mass $\ge2^{s/2}\cdot\sqrt{\text{target}}$ and concentrate in the Fourier domain at $0$. With $N\le2^{2s}$ unbiased pieces, the Welch/MUB bound on the frame operator suggests $\lVert Pe_0\rVert^2\lesssim N2^{-s}$ exactly when the pieces behave like a random subset of a union of MUBs.
- Adversarial choice is constrained by R5. For example, the pieces cannot contain two elements of the same MUB basis, since those share $X$-stabilizers with equal signs, which is exactly the 2-piece capture mechanism $u-w=ce_0$.

**Proved special case (the 2-piece mechanism).** Two pieces $u,w$ with $u-w\in\mathbb Ce_0$ exist only if the relative phase $\bar u w$ is (constant)$\times$(linear character). Such a pair shares $X^v$ for all $v\in\ker$ with equal signs, so it is R5-killed. More generally, **any capture with a bounded number $t$ of pieces needs $e_0\in\mathrm{span}$ up to error $Kr2^{-d}$.** Route 18's theorem (a sum of $t$ full-support phases with small support needs $3(t-1)\ge s-O(\log)$) forces $t\gtrsim s/3$. So capture needs many pieces, but only logarithmically many. **Open beyond that.**

## Summary 9

1. **Gershgorin form of Conj 32.2\* (Prop 33.2, Proved).** With in-flat piece overlaps $\le2^{-(\dim(L'_i+L'_j)-\mathrm{rad}_{ij})/2}$, where $\mathrm{rad}_{ij}\le1+$(how far the two low terms stick out of $F$) by Lemma 33.1: if every piece's row sum is $\le\tfrac12$, then 32.2\* holds with $K=2$. So a violation needs **near-parallel clusters**, pieces whose direction spaces pairwise sum to only $O(\log k)$ beyond their own dimension.
2. **Pairwise does not imply common alignment (Example 34.1, Proved).** Pieces on the hyperplanes of an $s$-dimensional coset, with pairwise nondegenerate relative phases, are R5-free, pairwise near-parallel, and have common intersection $0$. So the "$\log k$ gap" of Entry 32 cannot be closed by an alignment argument, since R5 does not force laminarity. **But** such clusters live in one coset. Coset localisation plus in-coset Gershgorin gives $\lVert Pe_0\rVert^2\le2N2^{-d}$ for $N\le2^{s/2}/2$, i.e. up to $\approx\sqrt r/2$ pieces (Prop 34.2, Proved).
3. **Remaining regime (Entry 35):** a single cluster of $2^{s/2}/2<N\le r$ near-parallel pieces in one $s$-coset. There the Gram matrix is $I$ plus entries $2^{-s/2}$ with free phases, and R5-free rank-metric families can be exactly dependent once $N>2^s$, which is possible in the lower band. Prop 35.1 reduces 32.2\* for such clusters to **Conj 35.2 (Kerdock-scale no-capture)**: $N$ R5-free full-support phases on $\mathbb F_2^s$ capture the constant phase by at most $CN2^{-s}$.
   - The 2-piece capture ($u-w\propto e_0$) is exactly R5-killed (Proved).
   - Bounded-size captures need $\gtrsim s/3$ pieces (route 18).
4. **Status.** Conj 32.2\* is reduced to Conj 35.2: one MUB-type configuration on one coset of the band flat, with only R5 (pairwise relative corank $\le1$) as structure. No counterexample is known, and there is no proof. It is the cleanest finite form of the whole slope-$\tfrac23$ programme I can reach.

---

# Part 10: the capture threshold $N\approx2^{s/2}$, and the right form of 32.2\*

(Input: route 52 Prop 8.1, the Kerdock–Fourier dual $\mathbf 1_H=2^k\delta_0-\sum_{a\ne0}(-1)^{q_a^\ast}$. It represents a constant on an $s$-flat with about $2^{s/2}$ pairwise-nondegenerate post-R5 phases, so full capture at $N\approx2^{s/2}$ is possible.)

### Entry 36. The threshold is exactly $2^{s/2}$, and it is elementary (Proved)

**Proposition 36.1.** Let $N$ full-support stabilizer phases on an $s$-flat $S$ have pairwise relative Hessians that are nondegenerate or corank-1 twisted (post-R5), and let $e_0$ be the constant phase, with each piece nondegenerate or twisted relative to $e_0$. Then
$$\lVert P\,e_0\rVert^2\ \le\ \min\big(1,\ 4N^2\,2^{-s}\big).$$
In particular, **capture $\ge c$ needs $N\ge\sqrt c\,2^{s/2}/2$**. The constant is not $\mathrm{poly}(s)$; it is absolute.

*Proof.* Pairwise overlaps are $2^{-s/2}$ (nondegenerate, Lemma 1.1) or $0$ (twisted). If $N2^{-s/2}\le\tfrac12$, Gershgorin gives $G\succeq\tfrac12I$, so $\lVert Pe_0\rVert^2\le2\sum\lvert g_i\rvert^2\le2N2^{-s}\le4N^22^{-s}$. Otherwise $4N^22^{-s}\ge1$. $\square$

Route 52's Kerdock–Fourier dual shows the threshold is **sharp up to the constant**. So the "global argument" the coordinator asked for is not needed for the threshold itself. It already follows from $\lvert G_{ij}\rvert=2^{-s/2}$ for every non-orthogonal pair, a consequence of R5 plus Lemma 1.1. The right corrected form of Conj 35.2 is Prop 36.1, and it is proved.

**Proposition 36.2 (bounded codimension inside one coset; Proved).** More generally, let the pieces live inside one $s$-coset of $F$, each of dimension $\ge s-a$, with in-coset radicals $\le\rho$ (Lemma 33.1). Then
$$\lVert P\,e_0\rVert^2\ \le\ 2^{s-d}\min\big(1,\ 4N^2\,2^{a+\rho-s}\big)\ \le\ 4N^2\,2^{a+\rho}\,2^{-d}.$$
*Proof.* As in Prop 36.1, with overlaps $\le2^{-(s-a-\rho)/2}$, times the coset-mass factor $2^{s-d}$ (route 42 Thm 9.1 with one occupied coset). $\square$

### Entry 37. Consequence: Conj 32.2\* (summable, $Kr2^{-d}$) is FALSE, but the chain survives with a larger split

**Proposition 37.1 (32.2\* fails as stated; Proved, given route 52's Prop 8.1).**
- Place a Kerdock–Fourier dual cluster ($N\approx2^{s/2}$ low phases plus one point, all post-R5) on one $s$-coset of a band flat $F$, with $s\le\ell<d$.
- The span contains $\omega_F\mathbf 1_{\rm coset}$, so $\lVert P_{lo}\hat s_F\rVert^2\ge2^{s-d}=N^22^{-d}$.
- With $\sqrt{Kr}<N\le r$ (possible whenever $\ell\ge\log_2(Kr)$) this exceeds $Kr2^{-d}$.
- So the refereed 32.2\* is false for every fixed $K$ once $r$ is large. (I have not re-checked route 52's post-R5 verification of the dual; the conclusion is conditional on it.)

**Proposition 37.2 (the chain survives with $\ell$ raised; Proved).** Replace 32.2\* by
> **(32.2\*\*)** For every high flat $F$ ($d>\ell$), $\lVert P_{lo}\hat s_F\rVert^2\le C\,r^{2}\,2^{\beta}\,2^{-d}$, with $\beta=O(\log r)$ independent of $\ell$.

Summing over $\le r$ high flats gives $\le Cr^32^{\beta}2^{-\ell}\le\tfrac18$ for $\ell\ge3\log_2r+\beta+\log_2(8C)=O(\log r)$. Route 23's Thm 22.1 allows any split $\ell\ge2\log_2r+1$. Its only costs are $\theta=\eta/(r2^\ell)$ and $D_\theta=2(\ell+\log_2r+\log_2(1/\eta))$, still $O(\log r)$. Route 39's reset needs $e(D_\theta)=O(\log^2m)\le\tfrac38(m-1)$, which still holds. So **32.2\*\* implies (H$_{23}$) at the raised split, hence (PC), hence $\tfrac23n-O(\log n)$.** (Route 58's gap 3, extending the range to $d\le\ell+2\log r+3$, is absorbed: flats above the band are handled by the mass bound $r2^{\ell-d}$ each.)

Props 36.1–36.2 prove 32.2\*\* **for single-coset clusters of bounded codimension**, with $\beta=a+\rho$.

### Entry 38. Towards 32.2\*\* in general: the energy identity (Proved), and the remaining multi-coset case

**Lemma 38.1 (energy identity).** For pieces $\tau_i$ in $F$ (flats $B_i$, dimensions $m_i$, in-flat radicals $\le\rho$), let $\mu(x)=\sum_j2^{-m_j}\mathbf 1_{B_j}(x)$ be the piece density. Then
$$\lVert G-I\rVert_F^2=\sum_{i\ne j}\lvert G_{ij}\rvert^2\ \le\ 2^\rho\Big(\sum_{x\in F}\mu(x)^2-\sum_i2^{-m_i}\Big).$$
*Proof.* $\lvert G_{ij}\rvert^2\le2^{\rho}2^{-\dim(L'_i+L'_j)}=2^\rho\lvert B_i\cap B_j\rvert2^{-m_i-m_j}$, and $\sum_{i,j}\lvert B_i\cap B_j\rvert2^{-m_i-m_j}=\sum_x\mu(x)^2$. $\square$

**Corollary 38.2.** If $\sum_x\mu(x)^2-\sum_i2^{-m_i}\le2^{-\rho-2}$ (low **piece energy**), then $\lVert Pe_0\rVert^2\le2N2^{-d}$. So capture above $2N2^{-d}$ needs piece energy $\ge2^{-\rho-2}$. That means some point is covered by pieces whose weights $2^{-m_j}$ add up to $\Omega(2^{-\rho/2})$: many small or many overlapping pieces concentrated at one point, as in the Kerdock dual's $\delta_0$ and flat-plus-points.

**What is still open.** Clusters of high energy spread over **several cosets in several directions**, with no single coset holding them.
- Prop 36.2 needs a single coset.
- The energy identity only locates *where* energy concentrates.
- A multi-coset cluster could in principle achieve capture $\gg N^22^{-d}$ by combining partial captures of many cosets with shared pieces.

The natural decomposition is into the connected components of the graph "$B_i\cap B_j$ large". Each component spans a flat. If that flat has dimension $s'$, Prop 36.2 applies with $a=s'-\min m_i$, but $a$ need not be $O(\log r)$.

**Conjecture 38.3 (32.2\*\* in general).** Under post-R5 pairwise conditions, $N$ pieces of dimension $\le\ell$ capture a $d$-flat's constant phase by at most $\mathrm{poly}(r)\,N^2\,2^{-d}$, with the polynomial independent of $\ell$. It is proved for single-coset clusters of bounded codimension (Prop 36.2) and for low-energy families (Cor 38.2). The multi-coset high-energy case is open.

## Summary 10

1. **The capture threshold is elementary and sharp (Prop 36.1, Proved).** $N$ post-R5 full-support phases on an $s$-flat capture the constant phase by at most $\min(1,4N^22^{-s})$. So capture $\ge c$ needs $N\ge\sqrt c\,2^{s/2}/2$, with an absolute constant (no $\mathrm{poly}(s)$). The proof is Gershgorin with the exact overlap $2^{-s/2}$. Route 52's Kerdock–Fourier dual shows this is sharp. Bounded-codimension version: $\le4N^22^{a+\rho-d}$ inside one coset (Prop 36.2).
2. **Refereed Conj 32.2\* ($Kr2^{-d}$) is FALSE** (Prop 37.1, conditional on route 52's post-R5 check of the dual). A dual cluster with $\sqrt{Kr}<N\le r$ captures $N^22^{-d}$.
3. **The chain survives (Prop 37.2, Proved).** The corrected target **32.2\*\***, capture $\le Cr^22^{\beta}2^{-d}$ with $\beta=O(\log r)$ independent of the split $\ell$, suffices after raising the split to $\ell=3\log_2r+O(\log r)$. Thm 22.1 and route 39's reset tolerate any $\ell=O(\log r)$. 32.2\*\* is proved for single-coset clusters of bounded codimension.
4. **Energy identity (Lemma 38.1, Proved).** $\lVert G-I\rVert_F^2\le2^\rho(\sum_x\mu^2-\sum_i2^{-m_i})$, so low piece energy gives no capture. **Open:** high-energy clusters spread over several cosets (Conj 38.3). That is the remaining finite gap for $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.

---

# Part 11: multi-coset clusters (Conj 38.3)

(Read first: `23-hybrid.md` Parts X–XII. Its Thm 40.1 (transverse fat classes are Gram-separated, Bessel scale $K=2$) and its §41 core (near-aligned, pairwise non-transverse classes with no common fat direction) are the context. Route 23's Thm 40.1 needs each class to be **fat**, with a common direction contained in every member, and **small-multiplicity** ($q2^{-(w-\rho)/2}\le\tfrac14$). It therefore excludes Kerdock-scale classes. The theorem below allows them.)

### Entry 39. Coset-class decomposition: 32.2\*\* for multi-coset families (Proved)

**Definition.** A **coset-class structure** for the pieces inside a band flat $F$ ($\dim d$) with parameters $(a,\rho,\tau)$ consists of:
- cosets $C_1,\dots,C_p\subseteq F$ (not necessarily parallel), with $\dim C_c=s_c$;
- an assignment of each piece $j$ to one class $c(j)$ with $B_j\subseteq C_{c(j)}$ and $m_j\ge s_{c(j)}-a$;

such that:
- **(in-class)** in-coset radicals are $\le\rho$ (Lemma 33.1), so in-class non-orthogonal overlaps are $\le2^{-(s_c-a-\rho)/2}$;
- **(cross-class transversality)** for every piece $j$ and every class $c\ne c(j)$: $B_j\cap C_c=\emptyset$ or $\dim(B_j\cap C_c)\le m_j-\tau$.

**Theorem 39.1.** If a coset-class structure exists with $\tau\ge\rho+2\log_2(8n)$ ($n$ = number of pieces), then
$$\lVert P\,e_0\rVert^2\ \le\ 30\,n^2\,2^{a+\rho}\,2^{-d}.$$
So **Conj 32.2\*\* holds with $C=30$ and $\beta=a+\rho$.**

*Proof.*
- **Split the classes.** Call a class *big* if $N_c>2^{(s_c-a-\rho)/2}/2$, and *small* otherwise. Let $U_{\rm big}=\bigcup_{\rm big}C_c$. Big classes have $2^{s_c}<4N_c^22^{a+\rho}$, so $\lvert U_{\rm big}\rvert\le4n^22^{a+\rho}$.
- **Big part (mass).** $\mathrm{span}(\text{big pieces})\subseteq\ell^2(U_{\rm big})$, so $\lVert P_{\rm big}e_0\rVert^2\le\lvert U_{\rm big}\rvert2^{-d}\le4n^22^{a+\rho}2^{-d}$.
- **Small part (Schur complement).** Put $w_j=P_{\rm big}^\perp\tau_j$ for small-class pieces $j$. Then $\mathrm{span}=\mathrm{span}(\text{big})\oplus\mathrm{span}(w_j)$ orthogonally, and $\mathrm{Gram}(w)=G_{\rm small}-\mathrm{Gram}(P_{\rm big}\tau_j)$.
  - *$G_{\rm small}\succeq\tfrac14I$.* In-class: Gershgorin with $N_c2^{-(s_c-a-\rho)/2}\le\tfrac12$ gives each class block $\succeq\tfrac12I$ (distinct classes' blocks are coupled only through cross pairs). Cross-class pairs: for $i\in c$, $j\notin c$, $\dim(B_i\cap B_j)\le\dim(B_j\cap C_c)\le m_j-\tau$. So $\lvert G_{ij}\rvert\le2^{-(m_i+m_j-(m_j-\tau)-\rho)/2}\le2^{-(\tau-\rho)/2}\le\tfrac1{8n}$, and the cross part has norm $\le n\cdot\tfrac1{8n}=\tfrac18$. Hence $G_{\rm small}\succeq(\tfrac12-\tfrac18)I\succeq\tfrac14I$.
  - *$\mathrm{Gram}(P_{\rm big}\tau_j)$ is small.* $\lVert\mathrm{Gram}(P_{\rm big}\tau)\rVert\le\sum_j\lVert P_{\rm big}\tau_j\rVert^2\le\sum_j\sum_{c\ \rm big}\lvert B_j\cap C_c\rvert2^{-m_j}\le n\cdot n\cdot2^{-\tau}\le\tfrac1{64}$ (cross-class transversality). So $\mathrm{Gram}(w)\succeq\tfrac15I$.
  - *Overlaps with the target.* $\lvert\langle w_j|e_0\rangle\rvert\le\lvert\langle\tau_j|e_0\rangle\rvert+\lVert P_{\rm big}\tau_j\rVert\,\lVert P_{\rm big}e_0\rVert\le2^{-d/2}+2^{-\tau/2}\sqrt n\cdot2n2^{(a+\rho)/2}2^{-d/2}\le2\cdot2^{-d/2}$, using $\tau\ge\rho+2\log_2(8n)$ and $a\le\tau$ (if $a>\tau$, enlarge $\tau$'s requirement accordingly).
  - Hence $\lVert P_{\mathrm{span}(w)}e_0\rVert^2\le5\cdot n\cdot4\cdot2^{-d}=20n2^{-d}$.
- **Total.** $\le(4n^22^{a+\rho}+20n)2^{-d}\le30n^22^{a+\rho}2^{-d}$. $\square$

**What it covers.**
- Route 23's Thm 40.1 (fat, small-multiplicity transverse classes) is the case with no big classes.
- Kerdock-dual clusters (big classes) on any number of mutually transverse cosets. Each costs $\le2^{s_c}\le4N_c^22^{a+\rho}$ points of mass, summable to $n^2$.
- My Prop 36.2 (single coset) is the case $p=1$.
- Example 34.1 hyperplane clusters: each is one class with $a=1$.

**Consequence for the chain.** By Prop 37.2, (H$_{23}$), and hence $\chi(D^n_2)\ge\tfrac23n-O(\log n)$, holds for every configuration in which every covered band flat's pieces admit a coset-class structure with $a+\rho=O(\log r)$ and $\tau\ge\rho+2\log_2(8r)$ (with the split raised to $\ell=3\log_2r+a+\rho+O(1)$). **Proved.**

### Entry 40. What remains: drifting webs (Sketch + precise conjecture)

A family has **no** coset-class structure with $a,\rho=O(\log r)$ and $\tau\ge\rho+2\log_2(8r)$ exactly when some pieces are **near-parallel but not co-coset**:
- pairs with $0<\dim(L_i+L_j)-\max(m_i,m_j)<\tau$;
- chaining such that no $O(\log r)$-codimension coset contains a whole chain.

This is route 23's §41 core. I call it a **drifting web**: a Gram-connected family of heavy pieces in which each consecutive pair spans $\le\max m+\tau$, but the union spans much more.

**Lemma 40.1 (bounded-degree webs are harmless; Proved).** If every piece has at most $\Delta$ non-orthogonal partners and all pieces have dimension $\ge\mu$, then $\lambda_{\min}(G)\ge1-\Delta2^{-(\mu-\rho)/2}$. So capture is $\le2n2^{-d}$ once $\Delta\le2^{(\mu-\rho)/2}/2$.
*Proof.* Each non-orthogonal overlap is $\le2^{-(\dim(L_i+L_j)-\rho)/2}\le2^{-(\mu-\rho)/2}$. Then Gershgorin. $\square$

So a capturing drifting web needs pieces with $\Gamma$-degree $\ge2^{(\mu-\rho)/2}/2$. In the band $\mu\ge d-a$, so the degree must be about $2^{(d-a-\rho)/2}$. That is a **dense** near-parallel web: every piece meets about $2^{(d-a)/2}$ others near-parallel. By the energy identity (Lemma 38.1) this is exactly the high-energy regime.

**Conjecture 40.2 (dense webs localise).** A Gram-connected family of heavy pieces in which every piece has $\ge2^{(\mu-\rho)/2}/2$ near-parallel partners (joint span $\le\mu+\tau$) is contained, up to $O(\log r)$ codimension, in a single coset. It then has a coset-class structure, and Theorem 39.1 applies.

The heuristic is the "dense near-parallel implies common" analogue of the Erdős–Ko–Rado / sunflower phenomenon for subspaces: many $m$-spaces pairwise meeting in codimension $\le\tau$ must mostly lie in a common $(m+O(\tau))$-space or contain a common $(m-O(\tau))$-space. The **second** alternative is the fat case, which route 23's Thm 40.1 and route 42's Cor 9.2 handle; the **first** is the coset case, handled by Theorem 39.1. The "Hilton–Milner-type" exceptions are what the conjecture must exclude, and I did not do that. (For $\tau=1$, the classical result that a family of $m$-spaces pairwise meeting in dimension $m-1$ is either a star or a subset of an $(m+1)$-space gives exactly this dichotomy, so **Conj 40.2 holds for $\tau=1$ with $O(1)$ loss**.)

## Summary 11

1. **Theorem 39.1 (Proved): 32.2\*\* for coset-class structures.** Suppose the pieces inside a band flat split into classes, each contained in a coset $C_c$ with members of codimension $\le a$ and in-coset radical $\le\rho$, and pieces are cross-class transverse ($\dim(B_j\cap C_c)\le m_j-\tau$, $\tau\ge\rho+2\log_2(8n)$). Then capture $\le30n^22^{a+\rho}2^{-d}$.
   - The proof is a block Schur argument. **Big** classes (Kerdock scale, $N_c>2^{(s_c-a-\rho)/2}/2$) are paid by their coset's mass $2^{s_c}\le4N_c^22^{a+\rho}$. **Small** classes are Gershgorin-conditioned in-class and Gram-separated across classes, the separation coming from transversality via pure-$Z$ moduli.
   - It includes route 23's Thm 40.1, my Props 36.1–36.2, Kerdock-dual clusters on several transverse cosets, and hyperplane clusters.
   - With Prop 37.2, **(H$_{23}$) and $\tfrac23n-O(\log n)$ follow for all such configurations.**
2. **Remaining core: dense drifting webs (Entry 40).**
   - Bounded-degree near-parallel webs are harmless (Lemma 40.1).
   - A capturing web must be dense: $\Gamma$-degree $\ge2^{(d-a-\rho)/2}/2$.
   - **Conj 40.2:** dense webs localise to one coset up to $O(\log r)$ codimension, or share a common fat direction. This is a subspace EKR/sunflower dichotomy. It holds for $\tau=1$ by the classical star-or-$(m+1)$-space theorem. For $\tau=O(\log r)$ it is open. It is the last combinatorial input needed, and it is purely about subspaces, with no phases.

---

# Part 12: Conj 40.2, the literature, and what is actually needed

### Entry 41. What the subspace EKR / Hilton–Milner literature says

- **Frankl–Wilson** (J. Combin. Theory Ser. A 43 (1986), "The Erdős–Ko–Rado theorem for vector spaces"). For $t$-intersecting families of $k$-subspaces of $\mathbb F_q^n$ with $n\ge2k-t$, the maximum size is $\max\{\binom{n-t}{k-t}_q,\binom{2k-t}{k}_q\}$. For $n<2k-t$ the whole Grassmannian is $t$-intersecting. *(Statement taken from secondary sources found by search; I did not check the theorem number in the original.)*
- **Blokhuis–Brouwer–Chowdhury–Frankl–Mussche–Patkós–Szőnyi**, "A Hilton–Milner theorem for vector spaces", Electron. J. Combin. 17 (2010) R71. Case $t=1$, with $n\ge2k+1$ and $q\ge3$, or $n\ge2k+2$ and $q=2$. *(Hypotheses from the abstract/search summary only.)*
- **Cao–Lv–Wang–Zhou**, "Non-trivial $t$-intersecting families for vector spaces", arXiv:2007.11767, **Theorem 1.1** (verified from the PDF, p.3). Let $t\le k-2$ and $2k+t+\min\{4,2t\}\le n$. If $\mathcal F$ is a maximal non-trivial $t$-intersecting family with
$$\lvert\mathcal F\rvert\ \ge\ \tbinom{k-t}{1}_q\tbinom{n-t-1}{k-t-1}_q-q\tbinom{k-t}{2}_q\tbinom{n-t-2}{k-t-2}_q,$$
then $\mathcal F=\mathcal H_2(X,M,C)$ or $\mathcal H_3(Z)$. These are explicit families built from a $t$-space $X$, a $k$-space $M$, a $c$-space $C$, or a $(t+2)$-space $Z$. ("Trivial" means all members contain a common $t$-space.)

**Do these apply? No, and they are not needed.** Two reasons.
- (a) **Size.** All the stability theorems need $\lvert\mathcal F\rvert$ comparable to a star, $\binom{n-t-1}{k-t-1}_2\approx2^{(k-t-1)(n-k)}$. That is exponential in $(k-t)(n-k)=\tau\cdot(d-m)$. Our families have $\le r$ members, while $\tau(d-m)$ is $\Theta(\log^2r)$. We are far below every stability threshold.
- (b) **Regime.** Heavy pieces have $m\ge d-a$ with $a=O(\log r)$ and $d\ge2\log_2r+2$, so typically $m>d/2$ and $n=d<2k-t=2m-(m-\tau)$ when $\tau>d-m$. In this regime **any two $m$-subspaces of $\mathbb F_2^d$ meet in dimension $\ge2m-d$**. The dichotomy "star or contained in a $(2m-t)$-space" holds trivially: the containing space is $F$ itself, of codimension $\le a$ above every member.

So Conj 40.2 is trivially true in the relevant regime, with the containing coset $F$ itself. The needed loss is $O(a)=O(\log r)$, which Theorem 39.1 tolerates. This makes the Part 11 detour through webs unnecessary.

### Entry 42. Heavy-only families: 32.2\*\* holds, trivially (Proved)

**Theorem 42.1.** Let all pieces inside a band flat $F$ ($d>\ell$) have codimension $\le A$ in $F$. Then
$$\lVert Pe_0\rVert^2\ \le\ 4N^2\,2^{3A+1}\,2^{-d}.$$
*Proof.*
- **Radicals.** A piece comes from a low term of dimension $\le\ell<d$ and has $m_j\ge d-A$. So the low term sticks out of $F$ by $d_j-m_j\le\ell-(d-A)<A$. Lemma 33.1 then gives in-flat radicals $\rho\le1+2A$.
- **Case $N2^{-(d-A-\rho)/2}\le\tfrac12$.** Gershgorin gives $G\succeq\tfrac12I$ and capture $\le2N2^{-d}$.
- **Otherwise** $4N^22^{A+\rho-d}\ge1\ge$ capture.

So capture $\le4N^22^{A+\rho}2^{-d}\le4N^22^{3A+1}2^{-d}$. $\square$

This is Prop 36.2 with the single coset $F$. **Conj 40.2 is not needed for heavy-only families.**

### Entry 43. Mixed heavy and light pieces: an empty codimension window suffices (Proved)

**Theorem 43.1 (gap version).** For a band flat $F$, suppose there is $A$ such that no piece has codimension in $(A,A+g]$, where $g=2\log_2r+4$. Split the pieces into heavy $H$ (codimension $\le A$) and light $L$ (codimension $>A+g$). Then
$$\lVert Pe_0\rVert^2\ \le\ 2\,\mathrm{cov}_L(F)+6N2^{-d}+4N^22^{3A+1}2^{-d},\qquad\mathrm{cov}_L(F)\le N2^{-(A+g)}.$$
*Proof.*
- **Split.** $\mathrm{span}=\mathrm{span}(L)\oplus\mathrm{span}(w_j)$ with $w_j=P_L^\perp\tau_j$ ($j\in H$), and $\lVert P_Le_0\rVert^2\le\mathrm{cov}_L(F)$ (mass).
- **Light versus heavy.** $\lVert P_L\tau_j\rVert^2\le\lvert U_L\cap B_j\rvert2^{-m_j}\le N2^{d-A-g}\cdot2^{-(d-A)}=N2^{-g}$. So $\lVert\mathrm{Gram}(P_L\tau_H)\rVert\le N^22^{-g}\le\tfrac1{16}$.
- **If $G_H\succeq\tfrac12I$** (Gershgorin as in 42.1): $\mathrm{Gram}(w)\succeq\tfrac38I$. Also $\lvert\langle w_j|e_0\rangle\rvert\le2^{-d/2}+\sqrt{N2^{-g}\,\mathrm{cov}_L}$, so $\lVert P_We_0\rVert^2\le\tfrac83\cdot2N(2^{-d}+N2^{-g}\mathrm{cov}_L)$.
- **Otherwise** the trivial bound $4N^22^{A+\rho-d}\ge1$ applies, as in 42.1.
- Collect terms, using $N^22^{-g}\le\tfrac1{16}$. $\square$

**Corollary 43.2 (the chain under a gap; Proved).** Suppose every covered band flat has an empty codimension window $(A_F,A_F+g]$ with $A_F\le C\log_2r$. Raise the split to $\ell=3C\log_2r+3\log_2r+8$. Summing Theorem 43.1 over the $\le r$ high flats:
- the cover terms give $\le2r\cdot N2^{-g}\le\tfrac18$;
- the rest gives $\le r(6r+8r^22^{3C\log r})2^{-\ell}\le\tfrac1{16}$.

Hence (H$_{23}$) holds. With route 23's Thm 23.1 and route 39's reset, $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.

### Entry 44. The only remaining obstruction: codimension staircases

A configuration escapes Cor 43.2 only if some covered band flat has pieces in **every** codimension window of width $g=2\log_2r+4$ from $0$ up to $C\log_2r$, for every constant $C$. That is a **codimension staircase**, and it is exactly route 42's Cor 5.3 shape (terms in every dimension window) and its Conj 6.3.
- It needs only about $C/2$ pieces per window, so counting does not exclude it.
- The known staircases, the dyadic chain and ring chains, are R5-killed (route 23 Lemma 16.1; route 40 Thm 16.2).
- An R5-free staircase would need heavy capture at each level to feed the next: light pieces capturing heavy pieces, one window down, recursively. The gap version breaks the recursion wherever a window is empty.

**Conjecture 44.1 (no effective staircase).** In an R5-free configuration, the contribution of a codimension staircase to $\lVert P_{lo}\hat s_F\rVert^2$ is $\le\mathrm{poly}(r)2^{-d}$. Equivalently, chaining the per-window dichotomy (Theorem 42.1) across adjacent windows loses at most a $\mathrm{poly}(r)$ factor per window, over $O(1)$ windows.

(Sketch of why a per-window chaining might work: across adjacent windows the interaction term $\lVert P_L\tau_j\rVert^2$ is bounded by the capture of an $m_j$-flat by the next window's pieces. That is the same problem at codimension $g$ lower, so a recursion of depth $d/g=O(1)$ in the band, because $d\le\ell+2\log r+3$ and $g\approx2\log r$. The obstacle is that the recursion needs the bound at each level to be $\le1/(16N)$, not $\mathrm{poly}(r)2^{-m}$. That forces $m_j\ge3\log N+O(A)$ at every level, which fails at the bottom windows. I did not close this.)

## Summary 12

1. **Literature (Entry 41).**
   - Cited: Frankl–Wilson (1986), for which I only have secondary sources; Blokhuis et al., EJC 17 (2010) R71 ($t=1$ Hilton–Milner); Cao–Lv–Wang–Zhou, arXiv:2007.11767 **Thm 1.1**, verified. That theorem assumes $2k+t+\min\{4,2t\}\le n$ and a family size near a star, $\approx2^{(k-t-1)(n-k)}$, and concludes $\mathcal F\in\{\mathcal H_2,\mathcal H_3\}$.
   - **None of them applies.** Our families have $\le r$ members, far below star size, and live in the regime $n<2k-t$ where every pair of heavy pieces automatically meets in dimension $\ge2m-d$. There the "contained in a $(2m-t)$-space" alternative holds trivially, with the band flat $F$ itself as the space.
2. **Conj 40.2 is unnecessary (Theorem 42.1, Proved).** Every family of pieces of codimension $\le A$ in $F$ satisfies 32.2\*\*: capture $\le4N^22^{3A+1}2^{-d}$. This is the elementary Gershgorin dichotomy in the single coset $F$, with radicals $\le2A+1$ because the low terms stick out of $F$ by $<A$.
3. **Mixed families with a gap (Theorem 43.1, Cor 43.2, Proved).** If every covered band flat has an empty codimension window of width $2\log_2r+4$ at height $O(\log r)$, then (H$_{23}$) holds after raising the split to $\ell=O(\log r)$, so $\chi(D^n_2)\ge\tfrac23n-O(\log n)$. Light pieces enter only through their cover, and heavy ones through the dichotomy.
4. **Single remaining obstruction (Entry 44):** R5-free **codimension staircases**, with pieces in every window of width $\approx2\log r$ up to height $C\log r$. This is route 42's Cor 5.3/Conj 6.3 shape. The known staircases (dyadic, ring) are R5-killed. Conj 44.1 asks that R5-free staircases contribute $\mathrm{poly}(r)2^{-d}$. A depth-$O(1)$ recursion across windows almost does it, but fails at the bottom windows. This supersedes the web formulation of Part 11: webs are harmless, and staircases are the real core.

---

# Part 13: the bottom windows of a staircase (Conj 44.1)

(I could not locate route 56's file by name. I use its bound as the coordinator stated it: a near-optimal decomposition has $\le2^{D+1}(\epsilon m+1)$ terms of dimension $\le D$. Route 42 Thm 3.1: families of dimension $\le1$ have $\lambda\ge1/(4(s+1)^2)$.)

### Entry 45. The recursion, made explicit, and exactly where it breaks

Write $\mathrm{cap}_F(\mathcal P)=\lVert P_{\mathrm{span}\,\mathcal P}\hat s_F\rVert^2$. The per-level step of Theorem 43.1, without a gap, reads as follows (Proved, same proof). Split the pieces into an upper class $T$ and a lower class $B$. Then
$$\mathrm{cap}_F(T\cup B)\ \le\ \mathrm{cap}_F(B)+\frac{2}{\lambda_T-\Xi}\sum_{j\in T}\Big(\lvert g_j\rvert^2+\mathrm{cap}_{B_j}(B)\,\mathrm{cap}_F(B)\Big),\qquad\Xi:=\sum_{j\in T}\mathrm{cap}_{B_j}(B).$$
Here $\lambda_T$ is the Gershgorin floor of $T$, and $\mathrm{cap}_{B_j}(B)=\lVert P_B\tau_j\rVert^2$ is the capture of the upper piece $\tau_j$ by the lower class. That is the **same kind of quantity one level down**, since pieces are post-R5 relative to $\tau_j$ as well.

Two ways to bound the lower terms:
- **(Mass.)** $\mathrm{cap}_X(B)\le\lvert U_B\cap X\rvert2^{-\dim X}\le N2^{D_B-\dim X}$, with $D_B$ the top dimension in $B$.
- **(Conditioning.)** $\mathrm{cap}_X(B)\le\dfrac{\sum_{i\in B}\lvert\langle\tau_i|\hat X\rangle\rvert^2}{\lambda_{\min}(G_B)}\le\dfrac{N\,2^{\rho}\,2^{-\dim X}}{\lambda_B}$. Each piece overlaps a flat state $\hat X$ of a higher-dimensional flat by $\le2^{-(\dim X-\rho)/2}$, by Lemma 1.1 with radical $\le\rho$.

**Runaway under mass (Proved observation).** With mass, $\Xi\le\tfrac1{16}$ needs $\dim B_j\ge D_B+2\log_2N+4$ for every upper piece: **a gap of $2\log_2N$** above the lower class. In a staircase the window just above $D_B$ is occupied. Absorbing it into $B$ raises $D_B$ by the window width, and the requirement moves up with it. The recursion runs away to the top, which is exactly the failure noted in Entry 44.

**No runaway under conditioning (Proved).** If the lower class is polynomially conditioned, $\lambda_B\ge N^{-\kappa}$, then $\Xi\le\tfrac1{16}$ needs only $\dim B_j\ge(\kappa+2)\log_2N+\rho+4=:M_0$, an **absolute** threshold with **no gap above $D_B$**. The recursion closes in one step:
$$\mathrm{cap}_F\le\frac{N^{1+\kappa}2^{\rho}}{2^{d}}+\max\Big(8N2^{-d},\ 4N_T^22^{A_T+\rho_T}2^{-d}\Big)\qquad(\text{upper class: Thm 42.1's dichotomy}).$$
All terms are $\mathrm{poly}(r)2^{\beta}2^{-d}$, as 32.2\*\* requires. *Caveat:* $\rho_T$ must be $O(\log r)$ independently of $\ell$. For upper pieces of codimension $\le A_T$ in $F$ this holds ($\rho_T\le2A_T+1$, Entry 42). For the lower-to-upper overlaps, $\rho\le1+\min(\text{stick-out})$, which is $\le1+A_T$ via the upper piece.

**So Conj 44.1 reduces to one statement about the bottom:**
> **(B) Bottom conditioning.** In the R5-free setting, the pieces of dimension $<M_0=O(\log N)$ inside a band flat either have $\lambda_{\min}\ge N^{-\kappa}$, or their ill-conditioned part is **mass-negligible**: its total support is $\le\mathrm{poly}(N)$ points.

### Entry 46. What is proved about the bottom

**46.1 Dimension $\le1$ (Proved; route 42 Thm 3.1).** Points and lines have $\lambda\ge1/(4(s+1)^2)$, i.e. $\kappa=2$. So a bottom made of points and lines satisfies (B) with $\kappa=2$ and needs no mass argument.

**46.2 Bounded dimension $D_0=O(1)$ (Proved; Prop 30.1).** Pieces of dimension $\le D_0$ have total support $\le N2^{D_0}$. So their capture of any $m$-flat is $\le N2^{D_0-m}$, which is the mass branch of (B) with no conditioning needed. **But** for the recursion step, mass needs the upper class to start at $D_0+2\log N+4$. Pieces with dimension in $(D_0,D_0+2\log N+4)$ must then be handled as the next bottom layer, by conditioning, since their mass is already $\mathrm{poly}(N)$.

**46.3 A two-layer bottom closes if the middle layer is polynomially conditioned modulo the tiny layer (Proved).** Take three classes:
- tiny, dimension $\le D_0$, handled by mass;
- middle, dimension in $(D_0,M_0)$;
- upper, dimension $\ge M_0$.

Apply Entry 45 twice: tiny against middle$\cup$upper, then middle against upper.
- The tiny layer needs $\mathrm{cap}_{B_j}(\text{tiny})\le N2^{D_0-\dim B_j}$, summed over middle and upper pieces, to be $\le\tfrac1{16}$. This fails exactly for middle pieces within $2\log N$ of $D_0$. Resolve by **choosing $D_0$ at a gap**. By pigeonhole, among the $\lceil M_0/(2\log N+4)\rceil=O(1)$ windows below $M_0$, one is empty **unless** the bottom itself is a staircase of about $\kappa/2+1$ pieces spanning dimensions $0..M_0$.
- So the true remaining object is a **short bottom staircase**: $O(1)$ R5-free pieces of dimensions spread over $[0,O(\log N)]$ with super-polynomially ill-conditioned Gram matrix.

**46.4 Short staircases are polynomially conditioned (Proved, via the determinant floor).** A family of $s=O(1)$ pieces of dimension $\le M_0=O(\log N)$ has
$$\lambda_{\min}\ \ge\ \det G/e\ \ge\ 2^{-\sum_kd_k}/e\ \ge\ 2^{-s\,M_0}/e=N^{-O(1)}$$
(route 42 Lemma 2.1, integrality). So a **bounded-size** bottom staircase is polynomially conditioned, i.e. (B) holds with $\kappa=O(s)$.

**46.5 Putting 46.1–46.4 together (Proved, with one assumption).**
- Take the bottom range $[0,M_0]$ with $M_0=(\kappa+2)\log N+O(A)$, and split it into windows of width $2\log_2N+4$; there are $w_0=O(1+\kappa)$ of them.
- If one window is empty, apply 46.3.
- If all are occupied **and the occupying pieces number $O(1)$**, apply 46.4: the bottom is polynomially conditioned with $\kappa'=O(w_0)$.
- Consistency of $\kappa$: 46.4 gives $\kappa'\approx\sum d_k/\log N\approx w_0\cdot M_0/\log N=O(\kappa^2)$ for a staircase with one piece per window. But $M_0$ depends on $\kappa$, so the fixed point needs $\kappa'\le\kappa$, which **fails**: $\kappa'$ grows quadratically in $\kappa$. **Not closed.**

The **unbounded** case, many pieces per bottom window, is where the conditioning of an arbitrary family of $\mathrm{poly}(N)$ pieces of dimension $O(\log N)$ is needed. That is SCNC at logarithmic dimension, which is **false** in general (the Fibonacci chain at dimension 2). There the failure is mass-negligible (46.2), but the mass/conditioning hand-off at intermediate dimensions is exactly the unresolved point.

**46.6 Route 56's count does not force emptiness (Proved, as stated).** $\le2^{D+1}(\epsilon m+1)$ terms of dimension $\le D$ gives, for $D=O(\log r)$, $\mathrm{poly}(r)\cdot\epsilon m$ terms. That is not $0$ and not $O(1)$. It **does** bound the bottom windows' population by $\mathrm{poly}(r)\epsilon m$, which only helps if a polynomial number of pieces per window can be handled. That again is SCNC at logarithmic dimension.

## Summary 13

1. **The recursion made explicit (Entry 45, Proved).** The level step bounds the capture by the lower class's capture plus the upper class's dichotomy, provided the total capture of upper pieces by the lower class is $\le\tfrac1{16}$.
   - Using **mass** for the lower class forces a gap of $2\log N$ above it, and in a staircase this runs away to the top. That is the Entry 44 failure, now proved as a mechanism.
   - Using **conditioning** ($\lambda_{\rm lower}\ge N^{-\kappa}$) needs only the absolute threshold $M_0=(\kappa+2)\log N+O(A)$, with no gap. The staircase then closes in one step with a $\mathrm{poly}(r)2^\beta2^{-d}$ bound.
2. **Conj 44.1 reduces to (B), bottom conditioning.** Pieces of dimension $<M_0=O(\log N)$ must be polynomially conditioned, or mass-negligible.
3. **Proved parts of (B):**
   - dimension $\le1$: $\kappa=2$ (route 42's magnetic Laplacian);
   - bounded dimension: mass-negligible (Prop 30.1);
   - bounded-size bottom staircases: $\lambda\ge2^{-sM_0}/e=N^{-O(s)}$ (determinant floor);
   - a bottom with an empty window of width $2\log N$: 46.3.
4. **Not closed:**
   - The fixed point fails: a one-piece-per-window bottom staircase gives $\kappa'=O(\kappa^2)>\kappa$, because the threshold $M_0$ grows with $\kappa$.
   - Bottoms with many pieces per window need SCNC at logarithmic dimension, which is false in general (Fibonacci), so it would have to be combined with mass. The hand-off at intermediate dimensions is the precise remaining gap.
   - Route 56's count bounds the bottom population by $\mathrm{poly}(r)\epsilon m$ but does not force windows empty.

---

# Part 14: the mass/conditioning hand-off, via a hybrid (localised-ill-conditioning) invariant

(Read: `42-scnc-algebraic.md` Parts 5–7. Part 8 is not there yet. Relevant results there: Thm 18.2, the per-cluster charge $4p^22^{-d}$; Thm 21.1, big classes need no transversality; Lemma 23.1, energy anchoring on $\le n^22^{\rho+4}$ heavy points; **Conj 23.2**, the hub lemma.)

### Entry 47. The hybrid capture lemma (Proved)

**Lemma 47.1.** Let $\mathcal B=\{s_k\}$ be any finite family, $X$ any unit vector, and $V$ **any** subspace (not necessarily inside $\mathrm{span}\,\mathcal B$). Put $s_k^\perp=P_V^\perp s_k$ and $h_k=\langle s_k^\perp|X\rangle$. Then
$$\lVert P_{\mathcal B}X\rVert^2\ \le\ \lVert P_VX\rVert^2+h^*\,\mathrm{Gram}(s^\perp)^+\,h\ \le\ \lVert P_VX\rVert^2+\frac{\sum_k\lvert h_k\rvert^2}{\lambda^+_{\min}(\mathrm{Gram}(s^\perp))},$$
where $^+$ is the pseudo-inverse and $\lambda^+_{\min}$ the least **nonzero** eigenvalue. Moreover $\lvert h_k\rvert\le\lvert\langle s_k|X\rangle\rvert+\lVert P_Vs_k\rVert\,\lVert P_VX\rVert$.

*Proof.* $\mathrm{span}\,\mathcal B\subseteq V+\mathrm{span}\{s_k^\perp\}$, and the two summands are orthogonal. The projection onto $\mathrm{span}\{s^\perp\}$ is $g^*\mathrm{Gram}^+g$ in the frame $\{s^\perp\}$. $\square$

Two canonical choices of $V$:
- **Spectral.** $V=\mathrm{Out}(\Lambda_{<\delta})=\{\sum c_ks_k:c\text{ in the spectral subspace of }G_{\mathcal B}\text{ below }\delta\}$. Then the splitting is exact and orthogonal inside $\mathrm{span}\,\mathcal B$, and $\lambda^+\ge\delta$ on the complement.
- **Coordinate.** $V=\ell^2(Q)$ for a point set $Q$. Then $\lVert P_VX\rVert^2=\lvert Q\cap X\rvert2^{-\dim X}$ for a flat state $X$, a pure mass term, and $s^\perp_k=s_k\vert_{Q^c}$.

**How it resolves the hand-off in principle.** Ill-conditioning of $\mathcal B$ that is **localised**, meaning captured by a $V$ of small support, costs only mass on $\mathrm{supp}\,V$. The rest of $\mathcal B$ is used through its conditioning. If $\lvert\mathrm{supp}\,V\rvert\le S$ and $\lambda^+\ge\delta$, then for every flat state $X$ of dimension $m$ with piece overlaps $\le2^{-(m-\rho)/2}$:
$$\mathrm{cap}_X(\mathcal B)\ \le\ S2^{-m}+\frac{2N\,(2^{\rho}+S)\,2^{-m}}{\delta}.\tag{47.2}$$
This has the inductive form $\mathrm{poly}(N,S,1/\delta)\,2^{\rho}2^{-m}$, **with no dependence on the dimensions of the members of $\mathcal B$**. That is exactly what stops the runaway of Entry 45.

### Entry 48. The invariant (L), and the staircase theorem it implies (Proved, conditional on (L))

> **(L) Localisable ill-conditioning.** There are $\kappa,\sigma$ such that every post-R5 family $\mathcal B$ of $N$ low pieces inside a band flat admits a subspace $V$ with $\lvert\mathrm{supp}\,V\rvert\le N^\sigma$ and $\lambda^+_{\min}(\mathrm{Gram}(P_V^\perp s))\ge N^{-\kappa}$.

**Theorem 48.1.** Under (L), Conj 44.1 holds. For every band flat $F$, $\mathrm{cap}_F(\text{all pieces})\le\mathrm{poly}(N)\,2^{O(A)}\,2^{-d}$ with $A=O(\log r)$, so 32.2\*\* holds, and hence so do (H$_{23}$), (PC) and $\tfrac23n-O(\log n)$.

*Proof.*
- Apply (47.2) with $X=\hat s_F$ to the whole piece family. There are no windows and no staircase: (L) replaces the per-level recursion entirely.
- The overlaps $\lvert\langle\tau_k|\hat s_F\rangle\rvert\in\{0,2^{-d/2}\}$ exactly (route 58), so $\rho=0$ for the target overlaps.
- The only other dimension-dependent quantity is $\lVert P_V\tau_k\rVert\le1$, which is harmless.
- So $\mathrm{cap}_F\le N^\sigma2^{-d}+2N(1+N^\sigma)N^{\kappa}2^{-d}$.
- Sum over $\le r$ high flats with $\ell\ge(\sigma+\kappa+3)\log_2r+O(1)$. $\square$

So the hand-off question is **exactly (L)**. The per-window machinery of Parts 12–13 is only needed if (L) is to be proved window by window.

### Entry 49. Status of (L)

**49.1 Proved cases.**
- *Well-conditioned families* ($\lambda\ge N^{-\kappa}$): $V=0$.
- *Dimension $\le1$:* $V=0$ and $\kappa=2$ (route 42 Thm 3.1).
- *Bounded-size families:* $V=0$ by the determinant floor ($\kappa=O(s\cdot\max d/\log N)$), but only when dimensions are $O(\log N)$.
- *Families whose total support is $\mathrm{poly}(N)$:* $V=\ell^2(\bigcup\mathrm{supp})$, $S=\mathrm{poly}(N)$, and nothing left over. This includes every family of dimension $O(\log N)$, since $\lvert\bigcup\mathrm{supp}\rvert\le N2^{\max d}$. **Caution:** this uses $2^{\max d}$, which is $\mathrm{poly}(N)$ only for $\max d\le C\log N$ with a **fixed** $C$. The staircase needs $C$ independent of $\kappa$ (Entry 46.5), and this is where the naive version runs away.

**49.2 The Fibonacci chain satisfies (L) with $S=1$ (Proved).** Take $V=\ell^2(\{z_0\})$. The restricted family $\{s_k\vert_{z_0^c}\}$ has an exact one-dimensional kernel, spanned by the Fibonacci vector, whose output has residual $\tfrac12\delta_{z_0}$, now removed. Its least nonzero eigenvalue comes from the remaining triangular structure. By the depth lemma 19.1 applied to the quotient by the kernel, and because the growing mode is now in the kernel, the complement has growth only through the decaying root ($\lvert r_2\rvert=0.693<1$). So $\lambda^+\ge c>0$ (Sketch for the constant; the mechanism is exact). **So Fibonacci ill-conditioning is localised on one point**, which confirms the coordinator's intuition. By the same argument, any pivoted chain with $b$ hyperbolic modes is localised on $b$ boundary points.

**49.3 Where (L) can fail, and the link to route 42's hub lemma.** Coordinate restriction $s_k\mapsto s_k\vert_{Q^c}$ destroys the Gauss-sum cancellation of pairwise overlaps: route 42 Part 7's objection, "removing points destroys the flat structure". Concretely, two pieces with the same support $B$ and a nondegenerate relative phase have overlap $2^{-m/2}$. After deleting a set $Q\cap B$ that is not a flat, the partial Gauss sum can be as large as $\lvert B\setminus Q\rvert2^{-m}$. So choosing $Q$ is only harmless when $Q\cap B_k$ is a union of cosets of a large subspace of each $L_k$, since Gauss sums over cosets of a subspace on which the form stays nondegenerate still cancel.
- The **spectral** choice of $V$ avoids this entirely, because it does not restrict. But then $\mathrm{supp}\,V$ must be bounded instead, and the support of near-null outputs is exactly what (L) asserts.
- **So (L) is the statement that near-null outputs of post-R5 families have $\mathrm{poly}(N)$ support.** Route 42's Lemma 23.1 shows the Gram *energy* sits on $\le n^22^{\rho+4}$ heavy points. (L) is the corresponding statement for **near-null outputs**. Route 42's hub lemma (Conj 23.2) is a sufficient condition in the class-degree language. My (L) is the output-support formulation of the same thing, and I expect them to be equivalent up to polynomial factors.

**Conjecture 49.4 (near-null outputs are local).** For a post-R5 family of $N$ stabilizer states, the span of the outputs $\sum c_ks_k$ over coefficient vectors $c$ with $\lVert\sum c_ks_k\rVert^2\le N^{-\kappa}\lVert c\rVert^2$ has total support $\le N^{\sigma}$.

Evidence:
- Fibonacci: support 1.
- Flat-plus-points: the near-null output is a single point of the flat.
- Kerdock–Fourier dual: the output is $2^k\delta_0$, one point.
- Dyadic chain (not post-R5): output $\delta_0$.
- Every exponentially ill-conditioned family found in this route has near-null outputs supported on $O(1)$ points.

**Why it is plausible (Sketch).** A near-null output $u=\sum c_ks_k$ with $\lVert u\rVert\ll\lVert c\rVert$ is the result of massive cancellation. At each point $x$ outside $\mathrm{supp}\,u$ the covering terms cancel exactly. By the pointwise-cancellation lemma (Part 6, Entry 25: two non-orthogonal terms cancel on at most a quadric level set of their intersection, never on a line), exact cancellation on large sets forces $\ge3$-fold covers with structured phases. Every such structure found so far is a chain or star whose uncancelled points are its boundary or hub, i.e. $O(\#\text{hyperbolic modes})$ points.

## Summary 14

1. **Hybrid capture lemma (47.1, Proved).** For any subspace $V$, $\mathrm{cap}_X(\mathcal B)\le\lVert P_VX\rVert^2+h^*\mathrm{Gram}(P_V^\perp s)^+h$. With $V$ of support $S$ and residual conditioning $\lambda^+\ge\delta$, the capture of an $m$-flat state is $\le\mathrm{poly}(N,S,1/\delta)2^{\rho-m}$, **independent of the members' dimensions**. That removes the runaway of Entry 45.
2. **Theorem 48.1 (Proved, conditional on (L)).** If near-null structure is localisable ($\lvert\mathrm{supp}\,V\rvert\le N^\sigma$, $\lambda^+\ge N^{-\kappa}$), then Conj 44.1, 32.2\*\*, (H$_{23}$), (PC) and $\chi(D^n_2)\ge\tfrac23n-O(\log n)$ all follow in one step, with no window recursion.
3. **(L) verified** for:
   - well-conditioned families;
   - dimension $\le1$;
   - polynomial-support families;
   - Fibonacci-type pivoted chains: $V=\ell^2(\text{boundary point})$, $S=1$ (49.2; the constant is a Sketch).

   Every exponentially ill-conditioned family found in rounds 21 (dyadic, Fibonacci, flat-plus-points, Kerdock dual) has near-null outputs on $O(1)$ points.
4. **Remaining:** Conj 49.4, near-null outputs are local. It is the output-support form of route 42's hub lemma (Conj 23.2), and the precise obstacle is the same: coordinate restriction breaks Gauss-sum cancellation unless it respects cosets. The spectral choice avoids restriction, but then the output support itself must be bounded, which is Conj 49.4.

---

# Part 15: Conj 49.4 by coset induction, and where it stalls

(Checked: `42-scnc-algebraic.md` Part 8 does not exist yet, so I cannot compare against its hub-lemma work.)

### Entry 50. What Conj 49.4 really says (Proved)

**Proposition 50.1 (large-support near-null outputs $=$ approximate capture of large flats, up to local residue).** Let $\mathcal B$ be a post-R5 family.
- (a) If a flat state $\hat s_F$ of dimension $D$ satisfies $\lVert\hat s_F-P_{\mathcal B}\hat s_F\rVert^2=\epsilon$, then $\{F\}\cup\mathcal B$ has a near-null output $u=\hat s_F-P_{\mathcal B}\hat s_F$ with $\lVert u\rVert^2=\epsilon$ and coefficient norm $\ge1$.
- (b) Conversely, a near-null output $u=\sum c_ks_k$ ($\lVert u\rVert^2\le\delta\lVert c\rVert^2$) whose largest-coefficient term $k_0$ is a $D$-flat gives $\mathrm{dist}^2(\hat s_{k_0},\mathrm{span}(\mathcal B\setminus k_0))\le N\delta$, i.e. near-capture of $\hat s_{k_0}$ by the rest.

*Proof.* (a) by definition. (b) Divide by $c_{k_0}$ with $\lvert c_{k_0}\rvert^2\ge\lVert c\rVert^2/N$. $\square$

**The support of $u$ in (a) can be tiny even when $D$ is large.** In the Kerdock–Fourier dual the residual is $2^k\delta_0$, a single point. So Conj 49.4 is **weaker** than "no capture". Capture with a *local* residual is allowed, and the hybrid lemma pays for it with the mass of that residual. **Conj 49.4 fails exactly when some $D$-flat with $2^D\gg\mathrm{poly}(N)$ is nearly captured with a residual that is spread**, of support $\gg\mathrm{poly}(N)$. That is the precise content. It is strictly weaker than route 58's 32.2\* (which is false), and consistent with every example: all known captures have point or coset residuals.

### Entry 51. The coset induction, and its exact loss (Proved)

**Setup.** Let $\Phi(m)$ be the supremum, over post-R5 families of $\le N$ pieces inside an $m$-flat $X$ and over admissible flat targets $\hat x$ on $X$, of $\mathrm{cap}_X$. The goal would be $\Phi(m)\le N^K2^{-m}$.

**Lemma 51.1 (one level).** Split the pieces into heavy (codimension $\le A$ in $X$) and light. Then
$$\Phi(m)\ \le\ \mathrm{cap}_X(\text{light})+\begin{cases}8N2^{-m}+4N\sum_j\mathrm{cap}_{B_j}(\text{light})\,\mathrm{cap}_X(\text{light}),&\text{if }\sum_{j\,\rm heavy}\mathrm{cap}_{B_j}(\text{light})\le\tfrac1{16},\\ 4N^22^{A+\rho}2^{-m},&\text{otherwise},\end{cases}$$
and $\mathrm{cap}_X(\text{light})\le\mathbb E_C\,\kappa_C^2$ over the cosets $C$ of any $W\subseteq L_X$ (route 42 Thm 12.1). *(Proved: Entries 43/45 plus route 42 Thm 12.1.)*

**The loss (Proved).** Take $W$ of dimension $w=m-A'$.
- Light pieces of dimension $\ge A'$ in general position project **onto** $X/W$, so they meet **every** coset. Hence $N_C\approx N$, local dimensions drop by $A'$, and the normalised local capture is bounded only by $\Phi(w)$.
- Then $\mathrm{cap}_X(\text{light})\le\Phi(m-A')\le N^K2^{A'}2^{-m}$ under the induction hypothesis. That loses a factor $2^{A'}$ per level.
- Over $m/A'$ levels the loss is $2^m$, which is trivial.

**The recursion is multiplicative where it would need to be additive.** It closes only if the averaged coset bound gains the **mass factor** $2^{w-m}$ as well. That happens when the capturing vector is coset-local (one occupied coset, as in route 42 Thm 9.1 and my Prop 36.2), and fails when light pieces meet many cosets coherently. That is again the drifting obstruction, now in the induction.

### Entry 52. The additive recursion under coset sparsity (Proved) and the remaining hypothesis

**Proposition 52.1.** Suppose that, at each level, there is a $W$ ($w=m-A'$) such that every light piece meets at most $M$ cosets of $W$ in which it is **not** coset-parallel (i.e. it meets them in a subflat that is not a full coset of $W$). Then
$$\Phi(m)\ \le\ 2^{-A'}\,\Phi(m-A')\cdot(1+M\,2^{A'-m+\max m_j})+(\text{heavy terms}),$$
and the recursion closes with $\Phi(m)\le N^{K}2^{-m}$ for $K=O(1+\log_2M/\log_2N)$, provided $A'\ge2\log_2(4N)$.

*Sketch of proof.*
- Coset-parallel pieces restrict to full-support local pieces with intact Gauss sums, since they contain the coset.
- On a coset, the target has mass $2^{w-m}$, so its local contribution carries the mass factor.
- Non-parallel meetings are charged by mass: at most $M$ of them per piece, each of size $\le2^{\max m_j}$.

I checked the bookkeeping but not the constants. **Sketch.**

**What coset sparsity means.** A light piece of dimension $m_j$ meets the cosets of $W$ non-parallel iff $L_j\not\supseteq W\cap(\text{something})$, i.e. unless $W\subseteq L_j$ or $L_j\cap W$ is a coset-direction. **Sparsity holds for aligned families** (common $W$ inside all $L_j$: $M=0$). It fails for direction-diverse families. So the recursion closes for aligned staircases and reduces the diverse case to route 42's Conj 10.1 once more.

**Conclusion of the equivalence check (with route 42's Conj 23.2).** In the class-degree language, the hub lemma asks that a small class of class degree $\Delta$ costs $O(\Delta2^{-(\mu-\rho)})$ in operator norm. In my language, a hub is a point or coset where many pieces meet non-parallel, and the hub lemma is the statement that non-parallel meetings cost at most squared (Kraft-type) weight. **Prop 52.1 with $M$ = class degree is exactly the hub lemma's conclusion in the induction.** So (L)/Conj 49.4, the hub lemma, and "coset sparsity up to Kraft charging" are the same statement in three languages. The unproved common core is: **coherent contributions from pieces meeting a coset non-parallel are Kraft-bounded (squared), not Gershgorin-bounded.**

## Summary 15

1. **What Conj 49.4 says (Prop 50.1, Proved).** It fails exactly when a flat of super-polynomial size is nearly captured with a spread residual. This is strictly weaker than "no capture": Kerdock-type captures with point residuals are allowed and paid by mass. All known captures have point or coset residuals.
2. **Coset induction (Lemma 51.1, Proved).** It works level by level but loses a factor $2^{A'}$ per level, because light pieces in general position meet every coset. That is multiplicative, and over $m/A'$ levels it becomes trivial. It would be additive only if captures were coset-local.
3. **Additive recursion under coset sparsity (Prop 52.1, Sketch).** If each light piece meets at most $M$ cosets non-parallel, the recursion closes with $\Phi(m)\le N^{O(1+\log M/\log N)}2^{-m}$. It holds for aligned families ($M=0$) and fails for direction-diverse ones.
4. **Equivalence (as expected).** (L)/Conj 49.4, route 42's hub lemma (Conj 23.2), and coset sparsity with Kraft charging are one statement. **Coherent contributions of non-parallel coset meetings are Kraft-bounded.** That is the single unproved core. I could not prove it; it is where a new idea is needed (a Fourier-uncertainty bound for partial Gauss sums over non-parallel intersections).

---

# Part 16: partial Gauss sums, the target frame, and the spike threshold

(Checked: `66-G2-bipartite.md` ends at Summary 5, so there is no Part 6 yet to coordinate with. I use route 66's statement of CCP (§18) verbatim: pieces $\tau_1,\dots,\tau_N$ are restrictions to the $d$-flat $A$ of a target $\hat s$, and each relative phase on $F_i=A_i\cap A$ has radical $\rho_i\le\rho_0=1$, twisted when the Gauss sum vanishes.)

### Entry 53. The partial Gauss sum in the target frame (Proved)

Identify $A$ with $\mathbb F_2^d$ and write $\hat s=2^{-d/2}\sigma$. Let $\mathcal U=H^{\otimes d}\,\mathrm{diag}(\bar\sigma)$. This is a Clifford unitary on $\ell^2(A)$ with $\mathcal U\hat s=e_0$. I call it the **target frame**.

**Lemma 53.1.** Let $\tau=2^{-f/2}\mathbf 1_{F}\phi$ be a piece on an $f$-subflat $F=a+L$ of $A$, of **any** dimension and in **any** position relative to cosets of any $W$. Let $\psi=\phi\bar\sigma\vert_F$ be its relative phase, with radical $R\subseteq L$ of dimension $\rho$. Then $t:=\mathcal U\tau$ satisfies:
- $\mathrm{supp}\,t=\{\xi:\ \xi\vert_R=\beta\}$, an affine flat of codimension exactly $\rho$ in $\mathbb F_2^d$;
- $\beta=0$, i.e. $0\in\mathrm{supp}\,t$, iff the Gauss sum $\sum_F\psi$ is nonzero, i.e. iff $\tau\not\perp\hat s$;
- $\lvert t(\xi)\rvert=2^{(\rho-d)/2}$ on the support.

*Proof.* $t(\xi)=2^{-d/2}2^{-f/2}\sum_{x\in a+L}\psi(x)(-1)^{\xi\cdot x}$. This depends on $\xi$ only through $\xi\vert_L$, times a sign. It is a Gauss sum of the quadratic phase $\psi\cdot(-1)^{\xi\vert_L}$ over $L$. Such a sum has modulus $2^{(f+\rho)/2}$ when the linear part vanishes on $R$ and is $0$ otherwise. The vanishing condition is one affine condition $\xi\vert_R=\beta$ on $\xi\in\mathbb F_2^d$, where $\beta$ is fixed by the linear part of $\psi$ on $R$; restriction $\mathbb F_2^d\to R^\ast$ is onto. So the support has codimension $\rho$. The modulus is $2^{-d/2}2^{-f/2}2^{(f+\rho)/2}=2^{(\rho-d)/2}$, and the total mass is $2^{d-\rho}\cdot2^{\rho-d}=1$. $\square$

**Consequence (the answer to the $\ell^\infty/\ell^2$ question).** The $\ell^\infty/\ell^2$ ratio of a restricted piece in the target frame is $2^{(\rho-d)/2}$. It depends only on the radical of the restricted relative form: not on $f$, not on whether $F$ is a full coset of some $W$, not on where $F$ sits. **In the target frame the distinction between parallel and non-parallel coset meetings disappears.** Every post-R5 piece becomes a stabilizer state whose support has codimension $\le\rho_0$. Capture becomes
$$\mathrm{cap}=\lVert P_{V}e_0\rVert^2=\max_{0\ne u\in V}\frac{\lvert u(0)\rvert^2}{\lVert u\rVert^2},\qquad V=\mathrm{span}\{t_i\},$$
i.e. $2^{-d}$ times the leverage score of row $0$ in the $2^d\times N$ value matrix $(t_i(x))$.

**CCP restated (equivalent).**
- **CCP$^\sharp$:** $N$ stabilizer states on $\mathbb F_2^d$ whose supports have codimension $\le\rho_0$ span no vector $u$ with $\lvert u(0)\rvert^2>CN^22^{-d}\lVert u\rVert^2$.
- The per-piece bound $\lvert t_i(0)\rvert^2\le2^{\rho_0-d}$ gives only the linear (Gershgorin) cost $\mathrm{cap}\le N2^{\rho_0-d}\lambda_{\min}^{-1}$.
- So "coherent summing costs squared" means exactly: **the leverage of one point is at most $CN$ times the average leverage, without any conditioning assumption.**

**Why a per-piece $\ell^\infty/\ell^2$ bound cannot suffice (Proved).** Take two flat vectors $v_1$, $v_2$ with $v_2=v_1$ except for a sign flip at $0$. Then $v_1-v_2=2v_1(0)e_0$, so capture is $1$ with $N=2$. This pair fails to be a pair of stabilizer states exactly because their relative phase is non-constant on a single point, and relative phases of stabilizer states are quadratic, with level sets of density $\ge2^{-3}$. **Any proof of CCP must therefore use the second-order (pairwise relative-phase) structure, not the flatness of individual partial Gauss sums.** The next entries use it in two ways: level sets (Entry 55) and a product structure (Entry 56).

### Entry 54. Scale reduction: CCP is a threshold statement (Proved)

Let $\mathcal C_{\rho_0}(d)$ be the class of stabilizer states on $\mathbb F_2^d$, unnormalised allowed, whose support has codimension $\le\rho_0$. Let $\Phi_d(N)$ be the supremum of $\lVert P_Ve_0\rVert^2$ over spans $V$ of $N$ members of this class. No pairwise conditions among the pieces are imposed; they are not needed below, and they are not preserved by restriction.

**Lemma 54.1 (closure under restriction).** For a linear subspace $W\le\mathbb F_2^d$ of dimension $w$ and $t\in\mathcal C_{\rho_0}(d)$, the restriction $t\vert_W$ is $0$ or lies in $\mathcal C_{\rho_0}(W)$.
*Proof.* A quadratic phase on a flat restricts to a quadratic phase on a subflat. If $(b+S)\cap W\ne\emptyset$ it equals $b'+(S\cap W)$, and $\dim(S\cap W)\ge\dim S+w-d$, so the codimension in $W$ is $\le$ the codimension of $S$. $\square$

**Theorem 54.2 (scale reduction).** For all $w\le d$ with $\Phi_w(N)<1$,
$$\Phi_d(N)\ \le\ \frac{\Phi_w(N)}{1-\Phi_w(N)}\cdot\frac{2^w-1}{2^d-1}.$$
*Proof.* Take $u\in V$ and a uniformly random $w$-dimensional linear $W$. Each $x\ne0$ lies in $W$ with probability $p=(2^w-1)/(2^d-1)$, so $\mathbb E_W\lVert u\vert_W\rVert^2=\lvert u(0)\rvert^2+p(\lVert u\rVert^2-\lvert u(0)\rvert^2)$. By Lemma 54.1, $u\vert_W$ lies in the span of $\le N$ members of $\mathcal C_{\rho_0}(W)$, so $\lvert u(0)\rvert^2\le\Phi_w(N)\lVert u\vert_W\rVert^2$ for **every** $W$. Averaging gives $\lvert u(0)\rvert^2\le\Phi_w(N)\big(\lvert u(0)\rvert^2+p\lVert u\rVert^2\big)$. Rearrange. $\square$

This is exactly the "restrict and induct on dimension" step of Part 15, done in the target frame. There, restriction to subspaces through the target point **does** preserve the Gauss-sum structure (Lemma 54.1), unlike coordinate restriction in the original frame (Entry 49.3). And the averaging gains the full mass factor $2^{w-d}$, which is what Lemma 51.1 lacked.

**Corollary 54.3 (CCP $\Leftrightarrow$ spike threshold).** Define the **spike threshold** $w_0(N)=\max\{w:\Phi_w(N)>\tfrac12\}$: the largest dimension in which $N$ pieces span a vector with at least half its mass at one point. Then
$$2^{w_0(N)-d}\ \lesssim\ \Phi_d(N)\ \le\ 2^{\,w_0(N)+1-d}\qquad(d>w_0(N)).$$
- The upper bound is Theorem 54.2 with $w=w_0+1$.
- For the lower bound: tensoring an optimal $w_0$-configuration with $\lvert+\rangle^{\otimes(d-w_0)}$ shows the matching order $2^{w_0-d}$.

In particular:
- **CCP (with $N^2$) $\iff w_0(N)\le2\log_2N+O(1)$.**
- **Polynomial CCP**, $\Phi_d(N)\le N^K2^{-d}$, holds iff $w_0(N)\le K\log_2N+O(1)$.

**Polynomial CCP is enough everywhere it is used (Proved).**
- In route 66 Thm 18.1, replace $Cr^22^{-d_k}$ by $Cr^K2^{-d_k}$ and take $\tau=D_0+(K-1)\log_2r+\log_2C+4$. The leakage is then $\le Cr^{K+1}2^{-\tau}\le2^{-6}$. The condition $(\tau+2)^2\le s$ still holds for $s\ge O(K^2\log^2m)$, which is true for huge blocks.
- In my Theorem 48.1, the invariant (L) only needs a polynomial exponent.

So the whole programme needs only: **perfect (half) capture of a point needs exponentially many near-full-support stabilizer states,** $w_0(N)=O(\log N)$.

### Entry 55. The level-set (Chevalley–Warning) bound (Proved)

**Proposition 55.1.** In the target frame, let $u=\sum_{i\le N}c_it_i$ with $t_i\in\mathcal C_{\rho_0}(d)$. Let $\Lambda$ be the span of all linear functionals in the data:
- the equations of the supports;
- the mod-2 linear parts of the phases of the pieces with $0\in\mathrm{supp}$.

Let $\lambda=\dim\Lambda$. Let $h$ be the dimension of the span of the pieces' quadratic parts restricted to $K=\ker\Lambda$, as $\mathbb F_2$-valued quadratic functions. Then
$$\mathrm{cap}\ \le\ 2^{\lambda+2h-d}\ \le\ 2^{(\rho_0+3)N-d}.$$
*Proof.*
- **Setup.** Let $Y=\{x:\ t_i(x)=t_i(0)\text{ for all }i\}$. On $Y$, $u(x)=u(0)$, so $\lVert u\rVert^2\ge\lvert Y\rvert\,\lvert u(0)\rvert^2$ and $\mathrm{cap}\le1/\lvert Y\rvert$.
- **Pieces with $0\in\mathrm{supp}$.** For such a piece, $t_i(x)/t_i(0)=i^{\ell(x)}(-1)^{q(x)}$ on its support, with $\ell(x)=\sum_{j\in T}x_j$ taken in $\mathbb Z$. This equals $1$ iff $\ell(x)$ is even and $e_2(x_T)+q(x)=0$, using $\binom{\ell}{2}\equiv\ell/2\pmod2$ for even $\ell$. On $K$ the first condition holds, and the second is a quadratic condition.
- **Pieces with $0\notin\mathrm{supp}$.** For such a piece the support is $\{\lambda_j(x)=\epsilon_j\}$ with some $\epsilon_j\ne0$. On $K$ every $\lambda_j$ vanishes, so $t_i=0=t_i(0)$ there.
- **Counting.** So $Y\supseteq\{x\in K:\ Q(x)=0\ \forall Q\}$ for a basis of $h$ quadrics. The common zero set is nonempty (it contains $0$), so Warning's second theorem gives $\lvert Y\rvert\ge2^{(d-\lambda)-2h}$.
- **Crude count.** Each piece contributes at most $\rho_0+1$ linear conditions and one quadric. $\square$

**What it gives.**
- Capture is exponentially small in $d$ for any **bounded number** of pieces, of arbitrary dimensions, cosets and conditioning. This is the conditioning-free statement complementary to Prop 30.1, which needed bounded dimension.
- The spike threshold is at most linear: $w_0(N)\le(\rho_0+3)N+1$.
- More usefully, **a spike needs the phase data to be rich**: $\lambda+2h\ge d-1$.

It is far from $O(\log N)$. The level-set argument only uses points where **every** piece repeats its value at $0$, and there are few such points once $N\gg d$. Squared cost needs *approximate* repetition, i.e. an averaged version. Entry 56 does this in a product model.

### Entry 56. A literal Kraft-squared bound: down-closed bit-product families (Proved, sharp)

**Model.** Let $d=2k$, with pairs of coordinates $(x_{2j-1},x_{2j})$. Put $y_j(x)=(1+x_{2j-1})(1+x_{2j})$, so $y_j=1$ only at $(0,0)$, with probability $\tfrac14$. For $S\subseteq[k]$ the piece is $t_S=2^{-k}(-1)^{\sum_{j\in S}y_j(x)}$. This is a full-support stabilizer state (a product of CZ-type phases with linear terms), so $\rho_0=0$. Also $t_S(0)=2^{-k}(-1)^{\lvert S\rvert}$. The configuration with **all** $2^k$ sets $S$ is the tensor power of the $d=2$ identity $\tfrac12(\mathbf 1-(-1)^{y})=e_{0}$. It captures $e_0$ fully with $N=2^{d/2}$, the Kerdock scale.

**Theorem 56.1.** Let $\mathcal F\subseteq2^{[k]}$ be down-closed and $N=\lvert\mathcal F\rvert$. Then
$$\mathrm{cap}\big(\mathrm{span}\{t_S:S\in\mathcal F\}\big)\ =\ 4^{-k}\sum_{A\in\mathcal F}3^{\lvert A\rvert}\ \le\ N^2\,2^{-d},$$
with equality for $\mathcal F=2^{[k]}$.

*Proof.*
- **Reduction to a product measure.** Every function in the span depends on $x$ only through $b=(y_1,\dots,y_k)$. The coordinates of $b$ are i.i.d. Bernoulli($\tfrac14$) under uniform $x$, and $b(0)=\mathbf 1$. So $\mathrm{cap}=\mu(\mathbf 1)\cdot\max_g\lvert g(\mathbf 1)\rvert^2/\mathbb E_\mu\lvert g\rvert^2$ over $g\in\mathrm{span}\{\chi_S\}$, with $\mu$ the product measure and $\mu(\mathbf 1)=4^{-k}$.
- **Change of basis.** Since $\chi_S=\prod_{j\in S}(1-2b_j)$ and $\mathcal F$ is down-closed, this span equals $\mathrm{span}\{\prod_{j\in A}\theta_j:A\in\mathcal F\}$, where $\theta_j=(b_j-\tfrac14)/\sqrt{3/16}$. These products are orthonormal in $L^2(\mu)$.
- **The maximum.** So the maximum is the Christoffel sum $\sum_{A\in\mathcal F}\prod_{j\in A}\theta_j(1)^2=\sum_{A\in\mathcal F}3^{\lvert A\rvert}$, because $\theta_j(1)^2=(3/4)^2/(3/16)=3$.
- **The Kraft step.** $3^{\lvert A\rvert}$ is the number of pairs $(B,C)$ with $B\cup C=A$: each element of $A$ goes to $B$ only, to $C$ only, or to both. Down-closedness puts $B,C\in\mathcal F$. So $\sum_{A\in\mathcal F}3^{\lvert A\rvert}\le\lvert\mathcal F\rvert^2$.
- **Equality.** For $\mathcal F=2^{[k]}$, $\sum_A3^{\lvert A\rvert}=4^k=N^2$. $\square$

**Reading.** This is the Kraft-squared phenomenon in its cleanest form. Coherent capture of the point is the Christoffel sum. Each "coherent unit" $A$ costs $3^{\lvert A\rvert}$, which is exactly the number of **ordered pairs of pieces** it needs. So capture is bounded by the number of pairs, $N^2$, not by $N$ times a conditioning factor. Here the relevant Gram matrix is $M_{ST}=2^{-\lvert S\triangle T\rvert}$, with $\lambda_{\min}=2^{-k}=2^{-d/2}$, so the Gershgorin/linear route would only give $\mathrm{cap}\le N2^{-d/2}$. The squared bound is strictly stronger for all $N<2^{d/2}$.

**Scope (honest).** For families that are not down-closed, the span of $\{\chi_S\}$ is smaller than the span over the down-closure, which can be exponentially larger. I checked single layers $\mathcal F=\{\lvert S\rvert=j\}$ by symmetrisation: the ratio is $\binom kj/\sum_i\binom ji\binom{k-j}i4^{-i}\le N$, so the bound holds. I have not proved the general non-down-closed case (**Conjecture 56.2**). Every restriction of the bit model to a random subspace (Theorem 54.2) leaves the model, so Entry 54 cannot transport this theorem to general families.

### Entry 57. Where this leaves CCP / hub lemma / (L)

**Equivalence chain (Proved, given Part 15's identification).**
$$\text{(L)}\iff\text{hub lemma (42, Conj 23.2)}\iff\text{CCP (66 §18)}\iff\text{CCP}^\sharp\text{ (Entry 53)}\iff w_0(N)\le2\log_2N+O(1)\ \text{(Cor 54.3)}.$$
The polynomial versions ($N^K$ in place of $N^2$, $K\log_2N$ in place of $2\log_2N$) are also equivalent to one another, and suffice for route 66 Thm 18.1 and my Thm 48.1.

**Conjecture 57.1 (spike threshold).** If $N$ stabilizer states on $\mathbb F_2^w$ with supports of codimension $\le1$ span a vector $u$ with $\lvert u(0)\rvert^2\ge\tfrac12\lVert u\rVert^2$, then $N\ge2^{w/K}$ for an absolute $K$. The sharp form is $K=2$.

**Status of Conj 57.1.**

| case | bound on $w_0(N)$ | source |
|---|---|---|
| any family | $\le4N+1$ | Prop 55.1 (Chevalley–Warning) |
| phase data of dimension $\lambda+2h$ | $\le\lambda+2h+1$ | Prop 55.1 |
| Gershgorin-decoupled ($N2^{-r}\le\tfrac12$ off-diagonal) | $\le\log_2N+2$ | per-piece bound, Entry 53 |
| single coset / bounded codimension (original frame) | $\le2\log_2N+O(1)$ | Props 36.1–36.2 |
| down-closed bit-product families | $\le2\log_2N+1$, sharp | Thm 56.1 |

**Why this is progress on the coordinator's question.**
1. The partial-Gauss-sum $\ell^\infty/\ell^2$ control is exactly Lemma 53.1. Non-parallel meetings cost nothing extra **per piece**: they are indistinguishable from full-coset pieces in the target frame.
2. The coherent (Kraft) cost is a leverage/Christoffel statement about one point. It is scale-invariant (Thm 54.2), so it reduces to one threshold. It holds with a literal "pairs of pieces" count in the product model (Thm 56.1).
3. The per-piece information provably cannot give it (Entry 53, two flat vectors).

**What a proof of Conj 57.1 needs.** An *averaged* Chevalley–Warning statement. Prop 55.1 uses the set of points where **all** $N$ pieces repeat their value at $0$. Thm 56.1 effectively uses the *product measure of partial repetitions*: each coordinate $b_j$ repeats with probability $\tfrac14$, and the Christoffel sum counts coherent subsets. The general version would bound the Christoffel function at $0$ of the $N$-dimensional span by the number of pairs $(i,j)$, weighted by how often the relative phase $\bar t_it_j$ repeats its value at $0$. That weight is a level-set density of a quadratic, hence $\ge2^{-3}$ when nonzero. I have not found the inequality that makes this rigorous for non-product families. The Kerdock–Fourier dual, not a product family, is the test case it must also handle.

**Coordination note for route 66 Part 6 (direction-space induction).**
- In the target frame, direction spaces of the original pieces become the **radicals** $R_i$ that cut out the supports (Lemma 53.1).
- Suppose all direction spaces $L_i$ lie in a common proper subspace $U$ of the original frame. Then every piece depends on $\xi$ only through $\xi\vert_U$, so the family is invariant, up to scalars, under the $X$-shifts by $U^\perp$ in the target frame. This gives capture $\le N/2^{\mathrm{codim}\,U}$, which is linear. (Careful: this is "directions inside a common $U$". It is the dual of Part 15's aligned case, "a common $W$ inside all $L_i$", which is handled by coset localisation in the original frame instead.)
- So an induction on the number of distinct direction spaces is an induction on the number of distinct support-hyperplane systems $\{R_i\}$. By Prop 55.1, bounded variety there (small $\lambda$) already gives exponentially small capture **without** conditioning. The hard case for their induction is small $\lambda$ with large quadratic span $h$, i.e. Kerdock-type phase diversity on a common support.

## Summary 16

1. **Partial Gauss sums (Lemma 53.1, Proved).** Move to the target frame $\mathcal U=H^{\otimes d}\mathrm{diag}(\bar\sigma)$, which sends $\hat s\mapsto e_0$. There a restricted post-R5 piece of any dimension, meeting any coset in any subflat, becomes a stabilizer state that is flat of modulus $2^{(\rho-d)/2}$ on a flat of codimension exactly $\rho\le1$. The $\ell^\infty/\ell^2$ control depends only on the radical of the restricted form. **The distinction between parallel and non-parallel coset meetings disappears.** CCP becomes: the leverage of one point in the span of $N$ near-full-support stabilizer states is $\le CN^22^{-d}$. Per-piece flatness alone can never give this: two flat non-stabilizer vectors capture a point.
2. **Scale reduction (Thm 54.2, Cor 54.3, Proved).** Random restriction to subspaces through the target point preserves the class in the target frame and gains the full mass factor. This is the dimension induction of Part 15, now working. Hence $\Phi_d(N)\le2^{w_0(N)+1-d}$, where $w_0(N)$ is the spike threshold. **CCP $\iff w_0(N)\le2\log_2N+O(1)$.** The polynomial version $w_0=O(\log N)$ is equivalent to polynomial CCP and suffices for route 66 Thm 18.1 and my Thm 48.1.
3. **Chevalley–Warning bound (Prop 55.1, Proved).** $\mathrm{cap}\le2^{\lambda+2h-d}\le2^{4N-d}$ with no conditioning assumption. Bounded numbers of pieces, of any dimensions, never capture, and spikes need rich phase data. This gives only $w_0(N)=O(N)$.
4. **Kraft-squared, literally (Thm 56.1, Proved, sharp).** For down-closed bit-product families, $\mathrm{cap}=4^{-k}\sum_{A\in\mathcal F}3^{\lvert A\rvert}\le N^22^{-d}$. Here $3^{\lvert A\rvert}$ counts the pairs $(B,C)$ with $B\cup C=A$, and equality holds at the Kerdock scale $N=2^{d/2}$. The linear/Gershgorin route gives only $N2^{-d/2}$ here.
5. **Remaining (Conj 57.1).** The spike threshold $w_0(N)=O(\log N)$ for general families. It is now the single open statement behind (L), the hub lemma and CCP. It needs an averaged Chevalley–Warning / Christoffel inequality over the pairwise relative phases. I could not prove it beyond the product model. Route 66 Part 6 did not exist when I checked. With the depth lemma for pivoted parts and route 23 Cor 26.3, it would give (PC) in the band. Every example is consistent with it (stars tight, Fibonacci pivoted, Kerdock well-conditioned, the frustrated triangle orthonormal).
