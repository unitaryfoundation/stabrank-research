# Route 05 (round 19): overlapping symmetric blocks, decided?

Started 2026-09-19. Pure math, no computation (hand estimates only).

**Plan.** (1) Re-derive route 13's reduction and rate formula. (2) Find the cleanest normal form. (3) Try to prove a cap (potentials, apolarity, inclusion-matrix ranks). (4) Try constructions (designs, symmetric families). (5) Record what is proved, what is a barrier, what stays open.

## Entry 1 (2026-09-19): the reduction is correct; two cleaner normal forms

**1.1 Weight-function form (Proved).** Work in the computational basis and divide by $T^{\otimes v}(x)=\omega^{\lvert x\rvert}$. The six rays $p^{\otimes A}$ become the functions of $w=\lvert x\cap A\rvert$
$$\delta_0(w),\quad \omega^{-a}\delta_a(w),\quad \chi_7=\omega^{-w}\ (\lvert+\rangle),\quad \chi_3=\omega^{3w}\ (\lvert-\rangle),\quad \chi_1=\omega^{w}\ (\lvert{+i}\rangle),\quad \chi_5=\omega^{5w}\ (\lvert{-i}\rangle).$$
So the model identity $T^{\otimes v}=\sum_jT^{\otimes\Delta_j}\otimes w_j$, $w_j\in V_{A_j}$, is equivalent to
$$\sum_j h_j(\lvert x\cap A_j\rvert)=1\quad\forall x\in\{0,1\}^v,\qquad h_j\in\mathcal H_{a_j}:=\{h:\{0..a\}\to\mathbb C:\ h(w)+h(w+4)=0\ \ (1\le w\le a-5)\}.$$
($\mathcal H_a$ is spanned by the four odd characters of $\mathbb Z_8$, which are exactly the 4-antiperiodic functions, plus $\delta_0,\delta_a$; dimension $6$ for $a\ge5$.) Pairs: $Z=\{\delta_0,\delta_a\}$, $X=\{\chi_7,\chi_3\}$, $Y=\{\chi_1,\chi_5\}$. Check: QPG is $v=a=5$, $h\equiv1$, which needs no antiperiodicity; $h=u+2\delta_0+2\delta_5$ with $u$ antiperiodic, $u(0..3)=(-1,1,1,1)$, all six components nonzero. So **the magic of the model is exactly "4-antiperiodic in the interior of each block"**, and $T^{\otimes a}\notin V_a$ for $a\ge6$ is the statement that $1\notin\mathcal H_a$.

**1.2 $T$-centred form (Proved).** Use the basis $e_0=\lvert T\rangle$, $e_1=\lvert T^\perp\rangle$. No stabilizer ray is $\propto T^\perp$, so every $p\propto e_0+t_pe_1$ with $t_p$ finite and nonzero. On the Bloch sphere $T$ sits at $(1,1,0)/\sqrt2$; $\pm z$ are at $90^\circ$ from it, $+x,+y$ at $45^\circ$, $-x,-y$ at $135^\circ$. Stereographic coordinates from the $T$ axis give
$$t_{\pm z}=\pm i,\quad t_{+x}=\sqrt2-1,\ t_{+y}=-(\sqrt2-1),\quad t_{-x}=-(\sqrt2+1),\ t_{-y}=\sqrt2+1,$$
the six roots of $\Psi(t)=(t^2+1)(t^4-6t^2+1)=t^6-5t^4-5t^2+1$. (The overall phase of the coordinate is a free choice; only the configuration matters.) The model becomes
$$\sum_{j}\sum_{p=1}^{6}c_{jp}\prod_{i\in A_j}(1+t_pz_i)=1 ,$$
with **all six points on an equal footing** (route 13 had one point at infinity). In coefficients, with $\eta_j(k)=\sum_pc_{jp}t_p^k$:
$$(\star\star)\qquad \sum_{j:\,A_j\supseteq S}\eta_j(\lvert S\rvert)=[S=\emptyset]\quad\forall S,\qquad \eta_j(k+6)=5\eta_j(k+4)+5\eta_j(k+2)-\eta_j(k).$$
Consequences used below:
- A block with $c$ live points has $\eta_j$ a combination of $c$ geometric sequences, so it cannot vanish at $c$ consecutive indices unless it is $0$.
- If $A_j$ is a block of maximal size and not duplicated, $S=A_j$ gives $\eta_j(a_j)=0$.

**1.3 Diagonal-line form (Proved).** Substituting $z_i=z$ on $U$ and $z_i=0$ off $U$ (i.e. contracting $U^c$ with the dual of $e_0$) gives $D_U(z)=\sum_{j,p}c_{jp}(1+t_pz)^{\lvert A_j\cap U\rvert}$. The coefficient of $z^{\lvert U\rvert}$ in $D_U$ is $\Theta(U):=\sum_{j\supseteq U}\eta_j(\lvert U\rvert)$. Hence **the identity holds iff $D_U\equiv1$ for every $U\subseteq[v]$**. Every "restriction + apolarity" test of route 13 is one of these lines (with some coordinates coloured, see 3.3).

**1.4 Dual form (Proved).** By linear duality the block system (with prescribed live points) has **no** solution iff there is a multilinear polynomial $\Phi$ on $\mathbb C^v$ with
$$\Phi(0)=1,\qquad \Phi(t_p\mathbf 1_{A_j})=0\ \text{ for every live }(j,p).$$
(Pairing a multilinear $\Phi=\sum_S\hat\phi(S)z^S$ with $\prod_{i\in A}(1+tz_i)$ gives $\sum_{S\subseteq A}\hat\phi(S)t^{\lvert S\rvert}=\Phi(t\mathbf 1_A)$.) So a cap is an interpolation statement: separate the origin from the $\le6N$ "diagonal points" $t_p\mathbf 1_{A_j}$ by a multilinear polynomial. Products $\Phi=\prod_r\Phi_r(z_{G_r})$ over a partition of $[v]$ are always admissible. Singleton groups with $\Phi_r=1-z_i/t_{\kappa(i)}$ give the polychromatic test.

**1.5 Rate formula (Proved, with one correction).** Each block splits as $w_j=\sum_P\mathrm{Enc}_P(\lambda_{jP})$ ($a_j\ge5$), and Prop 1.1 applies. The weight of a component is:

| logical $\lambda_{jP}$ | terms | saving | weight |
|---|---|---|---|
| $T$-type (coefficient ratio in $\omega\mu_4$ after normalising) | 1 | $a_j-1$ | $3^{-(a_j-1)/4}$ |
| stabilizer (one point, or ratio in $\mu_4$) | 1 | $a_j$ | $3^{-a_j/4}$ |
| any other | 2 | $a_j$ | $2\cdot3^{-a_j/4}$ |

Route 13 listed only the first two rows. The third row is dearer than the first, so the winning criterion "$\sum3^{-s/4}<1$" is correct as stated for rows 1–2 and needs the factor 2 for row 3. For $a\le4$, $V_A=\mathrm{Sym}^a$, and the block is at best one term per nonzero stabilizer summand of $w_j$.

**Erratum to route 13's "a winner needs a block of size $\ge14$".** That count assumed three $T$-type logicals on every block. Correct version (Proved). Suppose a maximal block $A$ has $c$ live points. Then $\eta_A(a)=0$ and $\eta_A\ne0$, so $\eta_A(k)\ne0$ for some $k\in[a-c+1,a-1]$. So every $k$-subset of $A$ lies in another block, and the hitting argument gives $\ge a-c+2$ other blocks, i.e. $N\ge a-c+3$.
- With one $T$-type pair per block ($c=2$), $N\ge a+1$ and the cost is $\ge(a+1)3^{-(a-1)/4}$. This is $<1$ first at $a=10$ ($11<3^{9/4}\approx11.8$).
- So the counting excludes $a\le9$ for single-logical blocks and $a\le13$ for three-logical blocks. It does not exclude $a\ge10$ in general.

## Entry 2 (2026-09-19): a clean potential inequality, and why potentials stop there

**Theorem 2.1 (Proved).** Every solution of the model satisfies
$$\sum_{(j,p)\ \text{live}}\Big(\tfrac56\Big)^{a_j}\ \ge\ 1 .$$
(Live means $c_{jp}\ne0$ after merging equal (block, point) pairs.)

*Proof.* Induction on $v$. For $v=0$ every block is empty and $\sum c=1$, so some pair is live, with weight $1$. For $v\ge1$, fix any coordinate $i$ and a colour $q\in\{1..6\}$, uniformly at random. Substitute $z_i=-1/t_q$ in the $T$-centred form. The right side stays $1$. A term with $i\notin A_j$ is unchanged. A term with $i\in A_j$ is multiplied by $1-t_p/t_q$, which is $0$ iff $p=q$ (the $t_p$ are distinct and nonzero), and its block becomes $A_j\setminus i$. The result is a model identity on $v-1$ coordinates. For a term with $i\in A_j$ the expected new weight is $\tfrac56\cdot(\tfrac56)^{a_j-1}=(\tfrac56)^{a_j}$; other terms keep their weight. Merging can only lower the potential. So the potential before is $\ge\mathbb E[\text{potential after}]\ge1$. $\square$

This is the polychromatic-colouring test of route 13 turned into a weighted inequality with an exact constant. For $N$ blocks of size $a$ with six points it gives $N\ge(6/5)^a/6$. It does **not** reach QPG: a $T$-type pair costs $3^{-(a-1)/4}$ but counts $2(5/6)^a$ here, and $5/6>3^{-1/4}$.

**Proposition 2.2 (barrier, Proved).** No argument of this kind reaches $\lambda>6/5$. By "this kind" I mean: a point potential $\sum\lambda^{-a_j}$, and restriction by bras (possibly entangled) on a set $R$ chosen obliviously, followed by induction.

*Proof.* Restrict a set $R$ by a bra $\beta$ with $\langle\beta\vert T^{\otimes R}\rangle\ne0$. Consider a block meeting $R$ in the single coordinate $i$. Its terms are $p_i\otimes T^{\otimes(R\setminus i)}$, and $\beta$ kills one of them iff the one-qubit bra $\beta_i=\langle\beta\vert(\,\cdot\,\otimes T^{\otimes(R\setminus i)})$ annihilates $p$. Now $\beta_i\ne0$, because $\beta_i(T)\ne0$, so it kills at most one of the six $p$. The induction needs, for every $p$, $\Pr[\text{kill}]\ge1-\lambda^{-1}$. Summing over $p$ gives $6(1-\lambda^{-1})\le1$. $\square$

The same computation shows random **pair descents** (route 05 of round 18, $\langle00\vert\mp\langle11\vert$ or $\langle01\vert$ on $\{i,i'\}$) increase the recursion weight in expectation: $\tfrac23\sqrt3>1$ on blocks containing both, and $\lambda_0>1$ on blocks containing one. In the block model these descents stay inside the model. They lower savings by $\lvert A_j\cap\{i,i'\}\rvert$, not by $2$, and they kill the $P$-components of the blocks containing both points. So the minimal-counterexample descent needs an adapted pair (twins, which a winner need not have).

**Moral.** Everything oblivious (colourings, random lines $D_U$, random descents) caps at $6/5$ per coordinate, i.e. at "$N\ge1.2^a$". A cap at QPG ($N\gtrsim1.316^a$ for $T$-type blocks) must use the **global linear algebra**: the recurrence in $(\star\star)$ linking levels, together with inclusion-matrix ranks.

## Entry 3 (2026-09-19): what linear algebra does prove

**Theorem 3.1 (small ground set, Proved).** Suppose every block has size exactly $a\ge6$ and all blocks lie in a set of size $u<2a-4$. This covers **any** subfamily of $\binom{[u]}a$, not just the complete cluster. Then there is no solution.

*Proof.* For $k\in[u-a,a]$ the columns of the inclusion matrix $W_{k,a}$ of $[u]$ are linearly independent. Under complementation it becomes $W_{u-a,u-k}$, which has full row rank $\binom u{u-a}$ by Gottlieb–Kantor, since $u-a\le u-k\le a$. Any subset of the columns is still independent. So $(\star\star)$ at level $k$ gives $\eta_j(k)=0$ for all $j$ and all $k\in[u-a,a]$. That is $2a-u+1\ge6$ consecutive zeros, so $\eta_j=0$ for every $j$, contradicting level $0$. $\square$

With the diagonal test (uniform size $\ge6$ is dead on $F=[v]$) this says: a uniform-size **cluster** is dead in every way. A winner needs several sizes **and** spread-out supports.

**Theorem 3.2 (single-orbit symmetric systems, Proved).** Suppose a group $G\le S_v$ is transitive on the blocks, all blocks share the same sequence $\eta$ (e.g. the $G$-average of any solution with $G$-invariant block set), and $a\ge6$. Then there is no solution.

*Proof.* For $S\subseteq$ some block, $(\star\star)$ reads $\eta(\lvert S\rvert)\cdot\#\{j:A_j\supseteq S\}=0$. The count is positive, so $\eta(k)=0$ for $1\le k\le a$. That is $a\ge6$ consecutive zeros, so $\eta=0$. $\square$

So every symmetric construction needs $\ge2$ block orbits.

For two orbits with sizes $a>b$ and invariant sequences $\eta_a,\eta_b$, $(\star\star)$ forces three things:
- $\eta_a(k)=0$ for $k\in(b,a]$ unless two $a$-blocks share $>b$ points;
- the ratio $\lambda_a(S)/\lambda_b(S)$ of containing-block counts must depend on $\lvert S\rvert$ only, at every level where both $\eta$'s are nonzero;
- the diagonal test gives $6(a-b+1)>a$.

In the simplest instance (the $a$-orbit an antichain with pairwise intersections $\le b$) this forces $a-b\le5$ and $\eta_a(b)\neq0$. Then every $b$-subset of every $a$-block is a $b$-block, so $N_b\ge\binom a5$, and the cost is $\ge\binom a5\,3^{-(b-1)/4}\ge\binom a5\,3^{-(a-6)/4}\gg1$ for $a\ge14$. (**Sketch**: I did not treat two-orbit systems whose $a$-blocks overlap in more than $b$ points.)

**Star clusters (Sketch).** Take a block $A'$ of size $a'$ with all its $(a'-1)$-subsets, using the symmetric ansatz. Then $\eta(k)=-\eta'(k)/(a'-k)$ must satisfy the order-6 recurrence on $1..a'-1$. That is $a'-7$ linear conditions on the 5-dimensional space $\{\eta':\eta'(a')=0\}$, so generically there is no solution for $a'\ge12$. Route 13's $v=7$ example is inside the solvable range. This is the general tension: **combinatorial multiplicities are polynomial in $k$ (binomials), the $\eta_j$ are exponential polynomials with the six fixed bases $t_p$**, and one relation holding on many consecutive levels forces the components to vanish. I could not turn this into a proof for arbitrary (asymmetric) block systems, where $(\star\star)$ is one equation per set rather than per level.

**Proposition 3.3 (transversal diagonal test, Proved).** Colour disjoint sets $C_q$ with colour $q$ ($z_i=-1/t_q$), put $z_i=z$ on $F$ and $z_i=0$ elsewhere. A pair $(j,p)$ survives iff $A_j\cap C_p=\emptyset$. It becomes $\mathrm{const}\cdot(1+t_pz)^{\lvert A_j\cap F\rvert}$. By binary-form apolarity (route 13's check, now with all six points finite) the system is dead if
$$\sum_{p\ \text{surviving}}\big(M-d_p+1\big)\le M,\qquad M=\max_j\lvert A_j\cap F\rvert,\ d_p=\min_{(j,p)\ \text{surv}}\lvert A_j\cap F\rvert .$$
With $6-s-1$ colour classes that are transversals (they meet every block), $s+1$ point classes survive, and death follows once all $\lvert A_j\cap F\rvert\in[\tfrac{s}{s+1}M+1,M]$. For example, 4 transversals plus a free set on which all blocks meet within a factor 2.

**Heuristic 3.4.** Random choices of $(C_q,F)$ cannot make these tests bite on $e^{\nu a}$ blocks with $\nu\approx\ln3^{1/4}\approx0.275$. Transversality needs colour density $\pi\gtrsim1-e^{-\nu}\approx0.24$ per class. The extremes of $\lvert A_j\cap F\rvert$ over $e^{\nu a}$ blocks then spread by a factor $\gg2$; by Chernoff, at $f=0.28$ the minimum and maximum are about $0.01fa$ and $0.64a$. So the restriction tests, like Theorem 2.1, are capped at the oblivious level, and a winner (if one exists) would have to hide exactly in the "adapted $F$" regime.

## Entry 4 (2026-09-19): constructions tried

- **Steiner systems / designs with small $\lambda$.** A $k$-set lying in a single block forces that block's $\eta_j(k)=0$ (unique-subset lemma). In an $S(t,a,u)$ that gives $\eta_j(k)=0$ for all $k\ge t$, so a live block needs $t\ge a-c+1\ge a-5$. But then the $(a-5)$-sets must each lie in $\ge2$ blocks (entry 1), which contradicts $\lambda=1$. Designs with $\lambda\ge2$ at level $a-5$ have $\ge\binom{u}{(a-5)/2}$ blocks (Ray-Chaudhuri–Wilson), which is far too many. **Dead (Proved for Steiner systems, Sketch for the RCW step).**
- **Projective planes / lines as blocks.** Two lines meet in one point, so $a-5\le1$, i.e. $a\le6$. And $a=6$ is uniform size, which is dead by the diagonal test. **Dead (Proved).**
- **Intervals / cyclic families.** The endpoints of an interval lie only in that interval. **Dead (route 13).**
- **Johnson clusters.** Uniform size is dead by Theorem 3.1 and the diagonal test. Stars need $a'\lesssim11$ (Sketch) and are expensive. Two symmetric orbits are dead in the antichain case (3.2, Sketch).

No candidate survived long enough to set up a linear solve by hand.

## Verdict

**Lead 3 is not decided.** I could neither prove a cap at QPG nor construct a winner. What changed:

1. **Reduction and rate formula checked (Proved).** Two cleaner equivalent forms:
   - weight-function form: $\sum_jh_j(\lvert x\cap A_j\rvert)=1$ with each $h_j$ 4-antiperiodic in the interior of its block;
   - $T$-centred form: six finite points, the roots of $t^6-5t^4-5t^2+1$, with block sequences obeying one order-6 recurrence.

   Plus the diagonal-line and multilinear-interpolation dual characterisations.
   - Corrections: generic logicals cost $2\cdot3^{-a/4}$.
   - Route 13's "block $\ge14$" holds only for three-logical blocks. Single-logical blocks escape the neighbour count from $a=10$.
2. **New proved caps.**
   - $\sum_{\rm live}(5/6)^{a_j}\ge1$ for every solution (Thm 2.1).
   - Any uniform-size subfamily inside a ground set of size $<2a-4$ is dead (3.1).
   - Single-orbit symmetric systems are dead (3.2).
   - Transversal apolarity test (3.3).
   - Steiner systems and projective planes are dead.
3. **Barrier (Proved).** Oblivious restriction/potential arguments, which include colourings, random diagonal lines and random pair descents, cannot exceed $6/5$ per coordinate (Prop 2.2), while QPG needs $3^{1/4}$. A cap must use the cross-level recurrence plus inclusion-matrix ranks on adapted sets. That is a Gottlieb–Kantor/Ray-Chaudhuri–Wilson statement for mixed-size families, which I could not prove.

**Confidence.**
- Proved items: 90%. For Thm 2.1: 95%.
- That no winner exists: I keep route 13's ~80%. Every structured family I tried dies to the polynomial-vs-exponential tension of entry 3.
- A winner found by hand: under 5%.

**What would settle it.** Either a mixed-size Gottlieb–Kantor lemma, "the vectors $1_{\binom{A_j}k}$, $k\in[a-5,a]$, weighted by recurrence sequences, are independent unless $N\ge c\cdot1.32^a$", or the linear solve route 13 proposed.
