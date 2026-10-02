# Route 13 (round 18): global, non-recursive constructions

Started 2026-09-19. Pure math, no computation.

**Plan.**
1. Read route 13 (orbit sums, $H(1/6)$) and route 19 (Dicke transfer, $S(m)$) of round 16.
2. (a) Code-family sums: write $\omega^{\lvert x\rvert}$ as a combination of indicator/phase functions attached to codes, using mod-8 weight identities. Count terms.
3. (b) Moebius / inclusion-exclusion over subspace lattices, each term a stabilizer state.
4. (c) Dimension-count existence arguments over structured families.
5. Orbit sums under smaller groups $G<S_m$: can $\lvert\text{orbit}\rvert$ be $2^{\alpha m}$ with $\alpha<0.396$?
6. Where possible, prove a cap for the class instead.

## Entry 1 (2026-09-19): what "global" can mean. Three reductions and a cap

**1.1 Collapse lemma (Proved, trivial).** Suppose the scheme is a sum over auxiliary data $y\in\mathbb F_2^k$, $T^{\otimes n}(x)=\sum_yc_y\,s(x,y)$, where $s$ is a stabilizer state on $n+k$ qubits. Examples are sums over a code family indexed linearly, Gauss-sum averages, and "hidden variable" identities. Then $T^{\otimes n}=(\langle\bar c\rvert\otimes I)\,s=F(c)$ with $F$ a stabilizer map, and $\chi(T^{\otimes n})\le\chi(c)$. If $c$ is itself a stabilizer vector, the whole sum is one stabilizer state (Gaussian sums close). So a global identity with a stabilizer kernel is a resource conversion $R\to T^{\otimes n}$. The only freedom left is the choice of a cheap resource $R$. The known cheap resources (cats, code states) reduce to cat gluing (round 16, routes 03/10). Gluing cats along a graph with cycles is never better than a tree: a $\langle\mathrm{cat}_2\rvert$ bond inside one cat gives $2\,\mathrm{cat}_{a-2}$, which I checked from $\bra{00}-i\bra{11}$ on $x_1x_2\in\{00,11\}$ (both branches give $i^{\lvert x'\rvert/2}$). A cycle therefore spends one edge and gains nothing.

**1.2 Counting and existence arguments cannot give exact upper bounds by themselves (Proved, trivial).** The set $\{\chi\le r\}$ is a finite union of $r$-dimensional subspaces. So a random or counting argument over a finite structured family $\mathcal F$ proves $T^{\otimes n}\in\mathrm{span}\,\mathcal F'$ for a small $\mathcal F'$ only through an algebraic reason. In particular, "a random subset of size $2^{\alpha n}$ of $\mathcal F$ spans $T^{\otimes n}$" has probability $0$ unless $\mathrm{span}\,\mathcal F$ itself is small. Route (c) is therefore always of the form: find a stabilizer-spanned $W\ni T^{\otimes n}$ with $\dim W=2^{\alpha n}$. Since $\chi=\min\dim W$, this is the problem itself. Useful counting enters only as a *necessary-condition* test, as in entry 2 below.

**1.3 Cap for faithful Möbius / partition-of-unity schemes (Proved).** Call a term $s_j$ *faithful* if on its affine support $A_j$ it equals $T^{\otimes n}$ times a Clifford-diagonal phase, $s_j=g_j\cdot1_{A_j}\cdot T^{\otimes n}$ with $g_j=i^{\ell}(-1)^q$. This covers inclusion–exclusion or Möbius inversion over subcubes and subspaces, and coset splittings.

*Claim.* Every decomposition of $T^{\otimes n}$ into faithful terms (any signed coefficients, overlapping supports allowed) has at least $2^{n/2}$ terms.

*Proof.* Write $A_j=a+C$ with $C$ spanned by $c_1,\dots,c_k$, and $z=\sum_ky_kc_k$. For 0/1 integer vectors, $\lvert a\oplus z\rvert=\lvert a\rvert+\lvert z\rvert-2\lvert a\wedge z\rvert$, and
$$\lvert z\rvert=\sum_ky_k\lvert c_k\rvert-2\sum_{k<l}y_ky_l\lvert c_kc_l\rvert+4\sum_{k<l<m}y_ky_ly_m\lvert c_kc_lc_m\rvert-8(\dots).$$
Expanding $\lvert a\wedge z\rvert$ in the same way gives only terms $2\cdot(\text{linear})$ and $4\cdot(\text{quadratic})$ mod 8. So $\omega^{\lvert x\rvert}$ on $A_j$ equals $\mu_8$-constant $\cdot\,\omega^{\sum y_k\lvert c_k\rvert}\,i^{-\sum y_ky_l\lvert c_kc_l\rvert}(-1)^{\sum yyy\lvert c_kc_lc_m\rvert}\cdot(\text{Clifford})$. It is a stabilizer function of $y$ iff every $\lvert c_k\rvert$, $\lvert c_kc_l\rvert$ and $\lvert c_kc_lc_m\rvert$ is even. The cubic term is independent from the quadratic/linear part: its coefficient is the $\mathbb F_2$-trilinear form, and a nonzero cubic is not quadratic. Multiplying by $g_j$ does not change this, because $g_j$ is Clifford-diagonal. So $C$ is self-orthogonal and $\lvert A_j\rvert\le2^{n/2}$. Every $x$ lies in some $A_j$, since the sum of the terms at $x$ is $\omega^{\lvert x\rvert}\ne0$. Hence at least $2^n/2^{n/2}$ terms are needed. $\square$

Tight: pair codes give $2^{n/2}$. This extends route 15's coset-splitting cap from partitions to arbitrary signed covers. QPG's terms are **not** faithful: $E_6$ has ratio $i^{-w/2}$ to $\mathrm{cat}_6$, which is $\mu_4$-valued but not Clifford-diagonal. **Moral: a global scheme must use terms whose ratio to $T^{\otimes n}$ is a non-Clifford $\mu_4$-valued function**, i.e. genuine cancellation.

**1.4 Doubly-even self-dual codes (Proved; a construction with a rate formula, no win).** Let $C$ be doubly-even self-dual. On each coset $a+C$, $\omega^{\lvert x\rvert}$ equals a coset-dependent Clifford phase times $\Gamma_C(y)=(-1)^{\kappa(y)}$, with $\kappa(y)=\sum y_k\lvert c_k\rvert/4+\sum_{k<l}y_ky_l\lvert c_kc_l\rvert/2+\sum y_ky_ly_m\lvert c_kc_lc_m\rvert$ mod 2. The **same cubic** appears for all $2^{n/2}$ cosets. So $\chi(T^{\otimes n})\le2^{n/2}\chi(\Gamma_C)$, rate $\tfrac12+\tfrac1n\log_2\chi(\Gamma_C)$. Example: extended Hamming $[8,4,4]$ gives $(-1)^{|c|/4}=-1+2\cdot1[c\in\{0,\mathbf1\}]$, rank 2, so $32$ against $\chi(T^{\otimes8})\le12$. Beating $1/2$ needs sharing across cosets, which is the whole problem again.

(Remark on 1.3. Every function $\mathbb F_2^k\to\mathbb Z_8$ has a unique multilinear integer expansion mod 8. Stabilizer means: degree-1 coefficients even, degree-2 coefficients $\equiv0\pmod4$, higher coefficients $\equiv0\pmod8$. The $\lvert a\wedge z\rvert$ part shifts these by $2,4,8$ respectively, so the conditions do not depend on the coset.)

## Entry 2 (2026-09-19): orbit sums under a smaller group $G$

**Proposition 2.1 (Proved, modulo Dixon–Mortimer Thm 5.2B as used in round 16 route 13).** Let $G\le S_n$ contain $\mathrm{Alt}(B)$, acting on a set $B$ with $\lvert B\rvert=b$ large and fixing $[n]\setminus B$ pointwise. Then every decomposition of $T^{\otimes n}$ whose set of rays is $G$-closed has at least $\binom b{\lfloor b/6\rfloor}=2^{(H(1/6)-o(1))b}$ terms.

*Proof.* Put $r=\lfloor b/6\rfloor$. If there are fewer terms, every ray has an $\mathrm{Alt}(B)$-orbit of size $<\binom br$. By DM 5.2B its stabiliser contains $\mathrm{Alt}(B\setminus\Delta)$ with $\lvert\Delta\rvert<r$. As in route 13, the term is then $S_{B\setminus\Delta}$-invariant, so it lies in $(\mathbb C^2)^{\otimes(\Delta\cup B^c)}\otimes V_{B\setminus\Delta}$. Contract $B^c$ with any bra $f$ satisfying $f(T^{\otimes B^c})\ne0$. This gives $T^{\otimes b}\in\sum_{\lvert\Delta\rvert<r}(\mathbb C^2)^{\otimes\Delta}\otimes V_{B\setminus\Delta}$, and Theorem A of route 13 then forces $b\le6(r-1)+5<b$. $\square$

**Corollary 2.2.** A $G$-closed decomposition beats QPG only if every such pointwise alternating section has $H(1/6)\,b<0.3963\,n$, i.e. $b<0.61n$.

**What remains below that threshold.**
- If $G$ has polynomial order, closure is free, and the question is the general one.
- For $G=S_a^{\,b}$ or $S_a\wr S_b$ with $a\le5$, closure is again free for termwise-invariant decompositions. QPG is one: every term is invariant under $S_5$ on the newest block. The problem is then route 18's Young model.
- For $a\ge6$, Theorem A (Young version) forces terms to carry only *sub*-blocks of codimension $d\ge\lceil(a-5)/6\rceil$. Per block this costs at least $\binom a{a/6}$, and a product over blocks gives rate $\ge\sim0.6$.

So, to the prompt's question "can orbit sums over a smaller $G$ reach $2^{\alpha n}$ with $\alpha<0.396$": **not through the orbit-size mechanism**. The orbit count is either free (small $G$), and then carries no information, or it is $2^{\ge0.65b}$. A win would have to come from the *seeds*, not from orbit counting. The one structurally new idea I found is the multi-block model of entry 3. It is a global generalisation of the $\mathrm{cat}_6$ mechanism in which the symmetric blocks overlap.

## Entry 3 (2026-09-19): a new global model. Overlapping symmetric blocks

**3.1 The model.** $\mathrm{cat}_6$ works because $T^{\otimes5}\in V_5$, with one symmetric block and three repetition codes. Globalise it: allow **many overlapping blocks** $A_j\subseteq[v]$ and look for an identity
$$T^{\otimes v}=\sum_jT^{\otimes([v]\setminus A_j)}\otimes w_j,\qquad w_j\in V_{A_j}=\mathrm{span}\{p^{\otimes A_j}:p\in\Sigma_6\}.$$
For $\lvert A_j\rvert\ge5$, $V_{A_j}=\bigoplus_{P\in\{X,Y,Z\}}\mathrm{Enc}_P(\mathbb C^2)$ (route 18). So each block contributes at most 3 terms $T^{\otimes\Delta_j}\otimes\mathrm{Enc}_P(\lambda_{jP})$. Each of these is a stabilizer-map image of $T^{\otimes(\lvert\Delta_j\rvert+1)}$ when $\lambda_{jP}$ is $T$-type, and of $T^{\otimes\lvert\Delta_j\rvert}$ when $\lambda_{jP}$ is a stabilizer state. By Prop. 1.1 of the README this is a heterogeneous recursion with savings $a_j-1$ (or $a_j$), where $a_j=\lvert A_j\rvert$.

**Rate criterion.** The identity beats QPG iff $\sum_{j,P}\lambda_0^{-s_{jP}}<1$, with $\lambda_0=3^{1/4}$ and $s_{jP}\in\{a_j-1,a_j\}$. QPG itself is one block with $a=5$ and three $T$-type logicals, which gives exactly $1$. A block with $a_j\le5$ and three $T$-type logicals already costs $\ge1$. So a winner must consist essentially of **large** blocks, with about $N<3^{(a-5)/4}$ blocks of size about $a$.

**3.2 Polynomial form (Proved).** On every qubit use the basis $e_0=\ket T$, $e_1=p_6$ (a fixed stabilizer point). Every other $p\in\Sigma_6$ is $\propto e_0+t_pe_1$, with $t_1,\dots,t_5$ nonzero and distinct. With $\ell_p(z)=1+t_pz$ for $p\le5$ and $\ell_6(z)=z$, the identity is equivalent to the multilinear polynomial identity
$$\sum_j\sum_{p=1}^6c_{jp}\prod_{i\in A_j}\ell_p(z_i)=1 .$$
In coefficients, with $\beta_{j,k}=\sum_{p\le5}c_{jp}t_p^k+c_{j6}[k=a_j]$ (sequences in a 6-dimensional space $\mathcal V_{a_j}$), the condition is
$$\sum_{j:\,A_j\supseteq S}\beta_{j,\lvert S\rvert}=[S=\emptyset]\qquad\text{for all }S\subseteq[v].$$

**3.3 Necessary tests (all Proved).**

(i) **Window lemma.** For $a_j\ge6$: if $\beta_{j,k}=0$ for all $k\in(\kappa,a_j]$ with $a_j-\kappa\ge6$, then $\beta_j=0$. (Five consecutive zeros give an invertible scaled Vandermonde in $t_1..t_5$, and then $c_{j6}=\beta_{j,a_j}=0$.)

(ii) **Unique-subset lemma.** If $\emptyset\ne S\subseteq A_j$ lies in no other block, then $\beta_{j,\lvert S\rvert}=0$. The set $\{k:\text{every }k\text{-subset of }A_j\text{ lies in another block}\}$ is an interval $[1,\kappa_j]$. With (i), a live block of maximal size $a\ge6$ needs $\kappa_j\ge a-5$. So every 5-subset of $A_j$ must contain some $R=A_j\setminus A_{j'}$. A hitting argument (drop one point of each $R$; if there are $\le a-5$ of them, a 5-set survives) gives **at least $a-4$ other blocks meeting $A_j$ in $\ge a-5$ points**. Hence $N\ge a-3$. In particular, sunflowers and sparse (Erdős-random) block systems are dead.

(iii) **Complete clusters are dead.** For all $a$-subsets of a $u$-set, the Gottlieb–Kantor full-rank theorem forces $\beta_{\cdot,k}=0$ for $k\in[u-a,a]$. By (i) this needs $u\ge2a-4$, so $N\ge\binom{2a-4}a\approx4^a$. Hopeless.

(iv) **Restriction-plus-apolarity test $\mathcal T(\kappa,F)$.** It contains both route 13's Theorem A and a polychromatic-colouring test. Choose a partial colouring $\kappa$ that sets $z_i=-1/t_{\kappa(i)}$ (or $z_i=0$, which kills $p_6$), and put $z_i=z$ on the free set $F$. The pair $(j,p)$ survives iff $c_{jp}\ne0$ and no coordinate of $A_j$ kills $p$, and it then becomes $\mathrm{const}\cdot\ell_p(z)^{\lvert A_j\cap F\rvert}$. Let $N_F$ be the largest surviving degree and $d_p$ the smallest surviving degree at $p$. Binary-form apolarity (7th point $=\ket T$) gives the requirement
$$\sum_{p\ \text{surviving}}\big(N_F-d_p+1\big)\ >\ N_F .$$
Special cases:
- $F=[v]$ with all $a_j$ equal to $a\ge6$ gives $6>a$, false: **uniform block sizes $\ge6$ are impossible**. More generally, the live sizes must spread below $\tfrac56a+1$.
- $F=\emptyset$ with a full colouring requires the block hypergraph **not to be 6-polychromatic**. An $a$-uniform hypergraph with fewer than about $(6/5)^a/6$ edges is polychromatic (random colouring), and random hypergraphs with about $a^2(6/5)^a$ edges are not (Erdős-type, Sketch).
- So the colouring test alone would allow $N\approx(6/5)^{a}$, i.e. rates down to $\log_2\frac65\approx0.263$. **Counting alone does not cap this model.** The caps must come from (i)–(iii), which force heavy local overlaps.

**3.4 The model is not empty (Sketch).** On $v=7$, take the full block plus the seven 6-subsets, with a symmetric ansatz. The conditions are $\beta_{F,7}=0$, $\beta_{F,k}+(7-k)\beta_k=0$ for $1\le k\le6$, $\beta_{F,0}+7\beta_0=1$, plus the single hyperplane condition $\beta\in\mathcal V_6$, which is $\sum_{k\le5}g_k\beta_k=0$ with $g=\prod_{p\le5}(x-t_p)$. The linear part in $\beta_F$ is $h(t)=\int_0^1s^6g(t/s)\,ds$ evaluated on geometric sequences, and it is generically nonzero. So a solution exists with all blocks of size $\ge6$ (I have not checked the specific $t_p$ by hand). It costs $\gtrsim3+21$ against $\chi(T^{\otimes7})\le9$, so it has no value except as proof that the model is non-degenerate.

**3.5 Status.** Open: does any block system with max size $a\ge14$ satisfy the linear system with $\sum_{j,P}3^{-s_{jP}/4}<1$? The bound $N\ge a-3$ together with contribution $\ge3^{1-(a-1)/4}$ per $T$-type block excludes $a\le13$ when all logicals are $T$-type ($a-3<3^{(a-5)/4}$ first holds at $a=14$). With stabilizer logicals ($s=a$) the neighbour bound excludes nothing. **Heuristic:** (ii) and (iii) push towards dense clusters, and dense clusters die by Gottlieb–Kantor. I expect every solution to have cost $\ge$ QPG (confidence about 80%), but I have no proof. The natural proof route is a Gottlieb–Kantor-type rank bound for the inclusion matrix restricted to the "live" layers $k\in[a_j-5,a_j]$ of an arbitrary block system.

(Check of 3.3(iv). The surviving terms at $p$ lie in $\ell_p^{d_p}\cdot S_{N_F-d_p}$ after homogenising to degree $N_F$. The target $1=z_0^{N_F}$ is the power of the point $t=0$, i.e. of $\ket T$ itself. A degree-$N_F$ form vanishing to order $N_F-d_p+1$ at each surviving $p$ and nonzero at $t=0$ exists iff $\sum_p(N_F-d_p+1)\le N_F$. Cancellations among the terms do not matter, because this is a span statement.)

## Verdict

- **Best outcome: a new global mechanism with a rate formula, not a win.** The overlapping-block model (entry 3) globalises the $\mathrm{cat}_6$ mechanism: $T^{\otimes v}=\sum_jT^{\otimes\Delta_j}\otimes w_j$ with $w_j\in V_{A_j}$. It is equivalent to the multilinear identity $\sum_{j,p}c_{jp}\prod_{i\in A_j}\ell_p(z_i)=1$ and beats QPG iff $\sum_{j,P}3^{-s_{jP}/4}<1$.
  - **Proved necessary conditions:** the window lemma; at least $a-4$ heavy neighbours per maximal block, so $N\ge a-3$; complete clusters are dead (Gottlieb–Kantor); the colouring-plus-apolarity test, which kills uniform block sizes $\ge6$ and forces non-6-polychromatic block systems.
  - The polychromatic test alone would allow rates down to $0.263$, so the model is **not** capped by counting.
  - With $T$-type logicals, a winner needs a block of size $\ge14$. Open. Heuristically capped (80%).
- **Caps (Proved):**
  - Faithful Möbius / partition-of-unity schemes (terms equal to $T^{\otimes n}$ times a Clifford phase on an affine support, signed and overlapping allowed) need $\ge2^{n/2}$ terms. The key step is that a coset where $\omega^{\lvert x\rvert}$ is stabilizer has self-orthogonal direction.
  - Doubly-even self-dual coset schemes have rate $\tfrac12+\tfrac1n\log_2\chi(\Gamma_C)$.
  - $G$-closed decompositions with $G\supseteq\mathrm{Alt}(B)$ need $\binom b{b/6}$ terms. So orbit counting under any smaller $G$ is either free (and says nothing) or costs $\ge2^{0.65b}$.
  - Sums with a stabilizer kernel collapse to stabilizer maps of the coefficient state; cat graphs with cycles lose to trees; pure existence/counting arguments cannot certify exact rank.
- **Confidence:** caps 90%. Model tests 85%. That the model beats QPG: under 10%.

**Computation that would settle 3.5 (not run):** for block systems on $v\le24$ drawn from Johnson-scheme clusters (all $a$-subsets of a $u$-set, and unions of such), solve the linear system of 3.2 over $\mathbb Q(\omega)$, then minimise $\sum_{j,P}3^{-s_{jP}/4}$ over the solution space's supports.
