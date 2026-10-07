# Round 28, route 06: referee report for routes 03 and 02

Status (2026-10-07): DONE. All proved cards of routes 03 and 02 refereed Correct after full re-derivation and independent recomputation (own ray enumeration, own $\Sigma(V)$ and lattice code); minor corrections recorded in the cards' History (S0560 qubit count, S0563 Hermitian reading, S0582 elliptic case, S0583 citation). Referee did not author any card below.

Scripts: `scripts/r28_06_*.py`. Logs: `attacks/round28-amax/data/r28_06_*.log`.

## A. Route 03 (attacks/round28-amax/03-target-relative.md)

### A.0 Plan for the independent recomputation (S0583, S0580)

Independent of `scripts/r26_01_stab.py`: own enumeration of the 4-qubit rays as
$\tau\mathbf 1_A$, $A$ an affine flat of dimension $k$ with chosen basis, exponent
$e(y)=\sum_j l_jy_j+2\sum_{j<k}q_{jk}y_jy_k \bmod 4$, $l\in\mathbb Z_4^k$, $q\in\mathbb F_2^{\binom k2}$;
count check $\sum_k N_k\,2^{k(k+3)/2}=16+480+4480+15360+16384=36720$ distinct rays.
Rank-2 exclusion: images of all rays modulo $\langle a\rangle$ pairwise non-proportional.
3-spans: for every ray $s_1$ covering $0000$ (some piece of every decomposition does),
images modulo $\mathrm{span}(a,s_1)$ over $\mathbb F_p$ ($p\equiv1$ mod 4, $i\mapsto\sqrt{-1}$) as a
filter, projective collisions verified exactly over $\mathbb Z[i]$, $\Sigma(V)$ exact.
Lift test for S0580: all $65^3$ triples $(\mu_jP_ju_j)$ against $b=u'\otimes\delta_{00}$, exact.
Script `scripts/r28_06_spans.py`.

### S0583 two spans of u'^2 (read first: S0580 depends on it)

Statement: $a=u'\otimes u'$ lies in exactly two $3$-dim stabilizer-spanned spaces,
both rigid; the two displayed decompositions; Smith $(0,0,2)$, $e^{\min}(V,a)=2$ in both;
$e^{\min}(a)=2$.

**Lower bound $\chi(a)\ge3$.** Not in S0374 (which only gives $\le3$; the card cites S0374
for "$\chi(a)=3$", a slip in the citation but harmless). My check: a $2$-term
decomposition $a=c_1s_1+c_2s_2$ forces $\bar s_1\propto\bar s_2$ in $\mathbb Q(i)^{16}/\langle a\rangle$;
my script finds $0$ projective collisions among the $36720$ images mod $\langle a\rangle$
(exact filter over $\mathbb F_p$, $p=1048589$, with a full $15$-coordinate canonical form, so a
false negative would need $p$ to divide a nonzero $2\times2$ minor of unit-entry vectors,
impossible since those have norm $\le4$). Also combinatorially (S0180): $|S|=9$ is neither
$2^k-2^j$ nor a symmetric difference size, and $\deg_{\mathbb F_2}\mathbf 1_S=4$. So $\chi(a)\ge3$.

**Exactly two spans (own enumeration, `scripts/r28_06_spans.py`, box log
`data/r28_06_spans.log`).** Own ray enumeration ($307$ flats, $36720$ rays, matching
$2^4\prod_{k\le4}(2^k+1)$); every decomposition has a piece covering $0000$, so $s_1$ runs over
all $25245$ rays covering $0000$; since $\chi(a)=3$, $\mathrm{span}(a,s_1)$ contains no second
ray (asserted in the script for every $s_1$), and $V=\mathrm{span}(a,s_1,s_2)$ is stabilizer-spanned
iff a third ray $s_3$ has the same projective image as $s_2$ modulo $\mathrm{span}(a,s_1)$ with
$\{s_1,s_2,s_3\}$ of rank $3$; collisions are found mod $p$ and verified exactly over
$\mathbb Q(i)$ (real embedding, Fraction elimination), $\Sigma(V)$ computed exactly. Result:
exactly $2$ spaces, $\Sigma(V)$ of size $3$ each: $\{\delta_{1111},\mathbf 1,(-1)^{x_0x_1+x_2x_3}\}$
(exponent pattern `0002000200022220`, i.e. $-1$ exactly at $x\in\{3,7,11,12,13,14\}$, where
$x_0x_1+x_2x_3=1$) and $\{\delta_{1111},(-1)^{x_2x_3},(-1)^{x_0x_1}\}$ (`0000000000002222`,
`0002000200020002`), coefficients $(-1,\frac12,\frac12)$ and $(1,\frac12,\frac12)$: exactly the two
decompositions of the card. Box run: 24 processes, under 2 minutes.

**Verdict S0583: Correct.** (Citation slip: $\chi(a)=3$ is S0374 for $\le3$ plus the rank-2
exclusion, re-done here; the card's Description says so.)

**Lattice data by hand.** Span 1: $g_1=\mathbf 1$, $g_2=(-1)^{x_0x_1+x_2x_3}$, $g_3=\delta_{1111}$;
$\alpha g_1+\beta g_2+\gamma g_3$ is integral iff $\alpha+\beta\in R$ (points with
$x_0x_1=x_2x_3$, excluding $1111$), $\alpha-\beta\in R$, $\alpha+\beta+\gamma\in R$; hence
$\gamma\in R$, $2\alpha\in R$, $\beta\in\alpha+R$: $L_V=L_S+R\cdot\frac12(g_1+g_2)$ and
$L_V/L_S\cong R/2R=R/\varpi^2$, Smith $(0,0,2)$. $a=\frac12(g_1+g_2)-g_3$ has coefficient
$\frac12$ of valuation $-2$ in the (unique) basis $\{g_j\}$ of $V$, so $e^{\min}(V,a)=2$ (Nakayama
S0101: $\varpi a\notin L_S$ since $\varpi/2=1/(1-i)\notin R$). Span 2: $h_1=(-1)^{x_0x_1}$,
$h_2=(-1)^{x_2x_3}$, $h_3=\delta_{1111}$, integrality iff $\alpha\pm\beta\in R$, $\gamma-\alpha-\beta\in R$:
same module, $a=\frac12(h_1+h_2)+h_3$, $e^{\min}=2$. Both identities checked pointwise
(both $0$: $1$; one of $x_0x_1,x_2x_3$ equal to $1$: $0$; both $1$: $0$). Rigidity of both spans
means each has exactly one $3$-term decomposition, so these are the only two. Since every
rank-attaining span has $e^{\min}(V,a)=2$, $e^{\min}(a)=2$.

### S0580 chi(u' x u) = 4

Re-derivation. Qubits of $u'\otimes u$: $(x_0,x_1)$ for $u'$, $(y_1,y_2,y_3)$ for $u$. Slice on
$y_1$ (a qubit permutation is a Clifford, so S0373 applies to any qubit): $u|_{y_1=0}(y_2,y_3)=
\mathbf 1_{\{|(y_2,y_3)|\le1\}}=u'$, $u|_{y_1=1}=\delta_{00}$. So $t=u'\otimes u=|0\rangle a+|1\rangle b$
with $a=u'\otimes u'$ and $b=u'\otimes\delta_{00}=\mathbf 1_{\{0,1,2\}}$ on the four qubits
$(x_0,x_1,y_2,y_3)$ (checked: $b(x)=1$ iff $x_0x_1=0$, $y_2=y_3=0$). $\chi(a)=3$ (S0583 above).
S0373(4) with $r=3$: $\chi(t)=3$ iff some optimal decomposition $a=\sum_{j\le3}c_ju_j$ admits
$\mu_j\in\{0\}\cup\mu_4$, Paulis $P_j$ with $\sum_jc_j\mu_jP_ju_j=b$. The optimal decompositions of
$a$ are in bijection with the pairs ($3$-dim stabilizer-spanned $V\ni a$, ray triple in $V$);
both $V$ are rigid, so there are exactly two decompositions (S0583). Replacing $u_j$ by a
scalar multiple changes $c_j$ inversely and leaves the set $\{c_j\mu_jP_ju_j\}$ unchanged, so
the normalisation of the rays is immaterial. The twist set $\{\mu Pu_j\}$ has $64$ elements
($256$ Paulis modulo the $16$-element stabilizer group of $u_j$, times $4$ phases); my script
enumerates it directly and checks all $65^3$ triples by exact integer hashing (vectors
scaled by $2$): $0$ lifts to $b$ for either decomposition; positive controls ($b=a$ and five
random twisted sums) are found. Hence $\chi(t)\ne3$; $\chi(t)\ge\chi(a)=3$ by S0373(4)/S0378,
and $\chi(t)\le\chi(u')\chi(u)=4$. So $\chi(u'\otimes u)=4$.
Independent confirmation: the route's exhaustive 5-qubit log `data/r28_03_five_upu.log`
(2423520 rays, 2922 orbit representatives meeting the support, `no witness: chi(t) >= 4`);
I did not re-run it, the slice-lemma proof above is complete without it.

**Verdict S0580: Correct.**

### S0581 chi(u x u) = 4 (sieve square)

$u'\otimes u=(u\otimes u)|_{F}$ with $F=\{y_1=0\}\times\mathbb F_2^3$ (first factor sliced; read on
5 qubits), so $\chi(u\otimes u)\ge\chi(u'\otimes u)=4$ by the general clause of S0378
(restriction to a flat never raises $\chi$); $\le4$ by the product of two rank-2
decompositions. S0378's chain $4\ge\chi(t_2^{(n_0)\otimes2})\ge\chi(t_2^{(4)\otimes2})=\chi(u^{\otimes2})$:
I re-checked its two steps: $t_2^{(n_0)}|_{\{x_5=\dots=0\}}=t_2^{(4)}$, and $t_2^{(4)}=\mathbf 1_{|x|=1}$
lives on the odd hyperplane, where in coordinates $(x_2,x_3,x_4)$ it is $\mathbf 1_{|y|\le1}=u$
(weight $0$ or $1$ of $y$ gives $|x|=1$, weights $2,3$ give $|x|=3$); extension by zero makes
this an equality of $\chi$. Last clause: $t_2^{\otimes2}=\frac14\sum_\epsilon s_{\epsilon_1}\otimes s_{\epsilon_2}$
is a $4$-term decomposition, so rank-attaining; its span $V_2^{\otimes2}$ is rigid with
$a_{\max}=4$ by S0125 (cited, `proved`, unrefereed; the $M=4$ value is also machine-verified
in S0421). The card's "depth $4$" means $e^{\min}(V_2^{\otimes2},t_2^{\otimes2})=4$ (S0125).

**Verdict S0581: Correct** (conditional in the ledger sense on S0378, S0125, both `proved`).
### S0582 chi(Q2) = 4 (tensor quadric family)

Hypothesis of S0170 at $d=2$: $q_1,q_2,q_1+q_2$ have alternating rank $2k,2k,4k$, all $>4$
since $k\ge3$. Upper bound: $\mathbf 1_{\{q_j=0\}}=\frac12(\mathbf 1+(-1)^{q_j})$, so $\chi(Q_2)\le4$;
this is the Hadamard decomposition $\frac14\sum_\epsilon(-1)^{\epsilon\cdot q}\mathbf 1$ of S0170, hence
rank-attaining once $\chi(Q_2)=4$; "depth $4$ in a single valuation class" is the coefficient
$\frac14$, $v(1/4)=-4$, as in S0170. Lower bound: in the hyperbolic normal form
$q=\sum_{i\le k}x_{2i-1}x_{2i}$, $b_1=e_1,b_2=e_2,b_3=e_1+e_2+e_3+e_4$ satisfy $q(b_i)=0$ and
$B(b_i,b_j)=1$ for all $i<j$, so $q(\sum y_ib_i)=\sum_{i<j}y_iy_j=e_2(y)$, which vanishes iff
$|y|\le1$: $\mathbf 1_{\{q=0\}}|_F=u$. Restricting both factors (S0378, general clause) gives
$\chi(Q_2)\ge\chi(u\otimes u)=4$ (S0581). The Statement says "quadratic forms of alternating
rank $2k$", not "hyperbolic": a nondegenerate quadratic form on $\mathbb F_2^{2k}$, $k\ge3$, has
Witt index $\ge k-1\ge2$, hence an orthogonal summand $H\perp H$ on which the same $b_1,b_2,b_3$
exist, so the elliptic case follows by the identical computation. The route's proof is
written for the hyperbolic family only (as in round 26 route 01 Lemma 1.2/4.1); the
Statement is nevertheless true as written. Noted in History, no change to the card body.

**Verdict S0582: Correct** (with the one-line extension to elliptic blocks recorded).

### S0584 A01(3) = 2

$A_{01}(3)\ge2$: $u'\otimes u'\in\{0,1\}^{16}$, $\chi=3$, $e^{\min}=2$ (S0583, verified above).
$A_{01}(3)\le A(3)$ (S0585: every rank-attaining span $V$ has $e^{\min}(V,t)\le a_{\max}(V)\le A(3)$)
and $A(3)=2$: $A(3)\le2$ is S0183 ($a_{\max}\le2$ for $\dim V\le3$, `proved`, unrefereed) and
$A(3)\ge2$ is monotonicity from $A(2)=2$ (S0421/S0422), not needed here since the lower
bound is direct. The Statement's last clause "no integral target of rank 3 has $e^{\min}>2$"
is exactly S0183's second sentence. The card honestly flags the dependence on S0183.

**Verdict S0584: Correct** (effective status will be `proved` pending a referee for S0183).

### S0586 lossless restriction never raises emin

Re-derivation. $V$ rank-attaining for $t$, $\dim V=\chi(t)=M$, $V=\mathrm{span}\,\Sigma(V)$.
$\rho$ = restriction to $F$ followed by an affine bijection $F\to\mathbb F_2^{\dim F}$. For
$s=\tau\mathbf 1_A$: $A\cap F$ is empty or a flat, and $\tau|_{A\cap F}$ composed with an affine
bijection is still of the form $i^{\ell}(-1)^q$, so $\rho(s)$ is $0$ or a stabilizer state. Hence
$\rho(V)=\mathrm{span}\,\rho(\Sigma(V))$ is stabilizer-spanned and contains $\rho(t)=t|_F$, so
$\dim\rho(V)\ge\chi(t|_F)=\chi(t)=M\ge\dim\rho(V)$: $\rho|_V$ is injective, $\rho(V)$ is a
rank-attaining span of $t|_F$. $\rho(L_S(V))\subseteq L_S(\rho(V))$ since each generator $s$ goes
to a generator or $0$ (and $R$-linearity). If $\varpi^et\in L_S(V)$ then $\varpi^et|_F\in L_S(\rho(V))$,
so by S0101 $e^{\min}(\rho(V),t|_F)\le e^{\min}(V,t)$; $e^{\min}(t|_F)\le e^{\min}(\rho(V),t|_F)$ by
definition; minimise over $V$. Slice case $F=\{x_n=0\}$. One remark: $\rho(\Sigma(V))$ may be a
proper subset of $\Sigma(\rho(V))$ (new rays may appear), which only helps the inequality.

**Verdict S0586: Correct.**

### S0587 polynomial A01 implies S0112

$D^n_5$ is a positive multiple of $\mathbf 1_{\Lambda_5}$ (S0004/S0041 define the Dicke state and
layer), $\chi$ is scale-invariant, so $\chi(\mathbf 1_{\Lambda_5})=\chi(D^n_5)=:M$ and $\mathbf 1_{\Lambda_5}$ is a
$0/1$ target of rank $M$; by definition of the sup, $e^{\min}(\mathbf 1_{\Lambda_5})\le A_{01}(M)$.
Under $A_{01}(M)\le CM^\theta$ for all $M$, this is literally S0112's inequality for all $n$. The
hypothesis is the positive answer to S0386's first clause; reduction fields
`assumes: [S0386]`, `concludes: [S0112]` are the right form (README "Reductions"), and S0386
is not repeated in `uses`. Trivial but correctly stated and correctly filed.

**Verdict S0587: Correct.**
### S0589 0/1 targets on at most 4 qubits

Own classification `scripts/r28_06_classify.py` (box, 28 processes, log
`data/r28_06_classify.log`): union-find over the $65536$ subsets of $\mathbb F_2^4$ under $16$
generators of $AGL(4,2)$ (translations, transvections) gives **32 orbits**; stabiliser orders
$|AGL(4,2)|/|\text{orbit}|$ match the route's table ($120,48,72,32,48,72,48,192,120,192,576$ for
the eleven $\chi\ge3$ classes). For each class: flat $\Rightarrow\chi=1$ ($5$ classes); otherwise
an exact rank-2 test (projective collisions of all ray images modulo $\langle t\rangle$, exact
verification) decides $\chi=2$ ($16$ classes; I did not use the combinatorial criterion of
S0180/S0181, so this is an independent confirmation of it on 4 qubits); the remaining $11$
classes have sizes $5,7,7,8,9,9,10,11,11,12,13$ as stated, and for each the complete list of
$3$-dimensional stabilizer-spanned spaces containing $t$ was computed (all rays covering a
fixed support point as $s_1$, no symmetry reduction), with $|\Sigma(V)|$, $a_{\max}(V)$ and
$e^{\min}(V,t)$ from my lattice code. Results (full counts, not orbit representatives):
$|S|=5$ frame: $137$ spans, $(3,0,0)^{55},(3,2,2)^{52},(4,0,0)^{30}$, $e^{\min}=0$;
$|S|=7$: $39$ spans ($e^{\min}=0$) and $41$ spans ($e^{\min}=0$, one $5$-ray span);
$|S|=8$: $333$ spans, $e^{\min}=0$; $|S|=9$ $\{0..6,8,9\}$: $18$, $e^{\min}=0$;
$|S|=9$ $u'\otimes u'$: **$2$ spans, both $(3,2,2)$, $e^{\min}=2$**; $|S|=10$: $92$, $e^{\min}=0$;
$|S|=11$ $\{0..10\}$: $7$, all depth $0$ ($\max_Ve=0$); $|S|=11$ $\{|x|\le2\}$: **$1$ span, $(3,2,2)$,
$e^{\min}=2$**; $|S|=12$: $47$ spans, $(3,0,0)^{26},(3,2,2)^{16},(4,0,0)^4,(7,2,2)^1$, $e^{\min}=0$;
$|S|=13$: $7$ spans, $(3,0,0)^6,(5,0,0)^1$, all depth $0$. No class has $\chi\ge4$. The minima and maxima of
$e^{\min}(V,t)$ agree with the route's table in every class computed; every span met has
$e^{\min}(V,t)\le2$ and $|\Sigma(V)|\in\{3,4,5,7\}$ ($7$ in the $|S|=12$ class per the route).
3-qubit clause (by hand): the $10$ $AGL(3,2)$-classes are flats ($|S|=1,2,4,8$), $|S|=3,5,6,7$
(flat differences or $2$-flat $\sqcup$ point, types (N)/(X) of S0180, depth $0$) and the frame
$u=\mathbf 1_{\{x_3=0\}}+(-1)^{[x=110]}\mathbf 1_{\{110,001\}}$ (type (X), depth $0$); so $\chi\le2$ and
$e^{\min}=0$ throughout.

**Verdict S0589: Correct.** Every clause of the Statement is reproduced by an independent
computation (32 classes, 11 with $\chi=3$ and none higher, exactly the two classes
$u'\otimes u'$ and $\{|x|\le2\}$ with $e^{\min}=2$, the latter with a unique rank-attaining span,
all spans of depth $\le2$) plus the hand check of the 3-qubit clause.

## B. Route 02 (attacks/round28-amax/02-bounds.md)

### S0560 multiplicity-3 span with a_max 4

Independent tools: `scripts/r28_06_sigma.py` (own $\Sigma(V)$: flats inside the union of the
supports, $V_A$ detected mod $p$, pivot patterns, exact verification over $\mathbb Q(i)$, own
Clifford test) and `scripts/r28_06_lattice.py` (Smith form over $\mathbb Z$ of the real embedding,
$\varpi$-orders on a saturation basis). Validated on: the two spans of $u'\otimes u'$ and the span
of $\mathbf 1_{|x|\le2}$ (hand values $R/\varpi^2$, $e^{\min}=2$), a Pauli pair ($R/\varpi^2$, $e^{\min}(\mathbf 1)=0$),
two disjoint flats ($0$), the sieve pair $V_2$ on 4 qubits ($e^{\min}(t_2)=2$), and (via the 4-qubit
ray list) $\Sigma(V)$ of the S0564 span. Only the chain *constructor* `build_chain` of
`scripts/r28_02_chain.py` is reused, to rebuild the same random chains.
(i) Dimension-$8$ clause: the explicit five-qubit chain of Computation 2.2, variant 1, rebuilt
by hand from the route's description (`r28_06_route02.py genchain`): $M=8$, multiplicity $3$,
$|\Sigma(V)|=8$, $\mathbb Z_2$-invariants $[2,2]$ with $a_{\max}=4$ (so $L_V/L_S\cong R/\varpi^4$),
$e^{\min}(V,t)=4$. Matches.
(ii) Dimension-$6$ clause: `r28_06_route02.py scan 1 40 1 9 3 4 free 0.0` (the route's run
`r28_02_chain.py 1 40 1 9 3`, log `data/r28_06_scan_L1.log`): $31$ chains, histogram
$(M,a_{\max})$: $(4,0){:}4$, $(6,0){:}9$, $(6,2){:}3$, $(6,4){:}12$, $(8,0){:}3$, identical trial by trial
(also $|\Sigma|$) to the route's routine, which I re-ran locally. The twelve $(6,4)$ chains are
rigid ($|\Sigma|=6$), multiplicity $3$, $e^{\min}(V,t)=4$. **But they live on $n=m+r=4+1=5$
qubits**, not $6$: the title, Statement ("$V\subseteq\mathbb Q(i)^{2^6}$", "$\mathbb F_2^6$") and route
text say $6$ qubits. The Statement is still true: $V\otimes\delta_0$ on $6$ qubits has the same
rays (every ray of $V\otimes\delta_0$ is supported in $\{x_6=0\}$ and restricts to a ray of $V$),
the same multiplicity and isomorphic lattices, hence is rigid with $a_{\max}=4$. Also the
Evidence's "nine of the fifteen $M=6$ trials" should read twelve of twenty-four.

**Verdict S0560: Correct** (Statement true; qubit count of the construction corrected in History).

### S0561 three-level sign chain a_max 6

`r28_06_route02.py one 2 104 52 5 same 0.7` rebuilds trial $52$ of the box run (seed $104$):
structure $T^0=[32]$, $F^0=[8,8]$, $T^1=[8,8]$ ($|Z_1|=10$), $F^1=[2,4,4]$, $T^2=[2,4,4]$
($|Z_2|=4$), $n=7$, $M=12$, multiplicity $3$ (as stated). Own routine (log
`data/r28_06_chain52.log`, $7252$ flats inside the $58$-point union): $|\Sigma(V)|=14$,
$\mathbb Z_2$-invariants $[3,3]$, length $6$, $a_{\max}=6$; length $6$ with exponent $6$ forces
$L_V/L_S\cong R/\varpi^6$; $e^{\min}(V,t)=6$. All twelve pieces verified as stabilizer states
(flat + Clifford exponent) and independent. Matches the card exactly.

**Verdict S0561: Correct.**
### S0562 (definition) sign chains: well-formedness
### S0563 Pauli-symmetric splitting costs 2

Re-derivation (with $P$ Hermitian, $P^2=I$, the reading under which $\frac12(1\pm P)$ are the
eigenprojections and $V=V_+\oplus V_-$). For $s\in\Sigma(V)$: $Ps\in V$ is a stabilizer state.
If $Ps\propto s$ then $Ps=\pm s$ (as $P^2=I$) and $s\pm Ps\in\{2s,0\}$. Otherwise $P$ anticommutes
with some element of the stabilizer group of $s$ (a Pauli commuting with a maximal abelian
group lies in it up to phase), and $\frac{1\pm P}2s$ are the two nonzero post-measurement
stabilizer states, so $s\pm Ps=\lambda_\pm\sigma_\pm$ with $\sigma_\pm\in\Sigma(V)$ (they lie in $V$
because $PV=V$) and $\lambda_\pm\in\mathbb Z[i]$ (Gaussian-integer entries divided by unit
entries); hence $s\pm Ps\in L_S(V)$. $V_\pm=\frac{1\pm P}2\mathrm{span}\,\Sigma(V)$ is spanned by
the $\sigma_\pm$, so it is stabilizer-spanned, $\Sigma(V_\pm)\subseteq\Sigma(V)$, $L_S(V_\pm)\subseteq L_S(V)$,
and $\dim V_++\dim V_-=\dim V$. For $t\in L_V$: $Pt$ is $t$ with coordinates permuted and
multiplied by $\mu_4$-phases, so $Pt\in L_V$ and $t\pm Pt\in L_V\cap V_\pm=L_{V_\pm}$; by the
definition of $a_{\max}$ and S0101, $\varpi^{a_\pm}(t\pm Pt)\in L_S(V_\pm)\subseteq L_S(V)$. With
$a=\max(a_+,a_-)$ and $\varpi^2=2i$: $\varpi^{2+a}t=i\big(\varpi^a(t+Pt)+\varpi^a(t-Pt)\big)\in L_S(V)$.
So $e^{\min}(V,t)\le2+a$ for every $t\in L_V$, i.e. $a_{\max}(V)\le2+a$. (If $V_-=0$ the
corresponding term is $0$.) The example $V_1$, $P=X_2$ shows the $2$ cannot be dropped to $0$.
Precision remark: for a non-Hermitian Pauli ($P=X^\alpha Z^z$ with $\alpha\cdot z$ odd, $P^2=-I$)
the operators $\frac12(1\pm P)$ are invertible, $V_\pm=V$, the inequality is trivially true but the
dimension clause fails; replacing $P$ by the Hermitian $iP$ restores everything. The
Description's usage ("eigenspaces", $P=X_2$) makes the Hermitian reading the intended one.

**Verdict S0563: Correct** (Hermitian reading recorded in History).

### S0562 (definition) sign chains: well-formedness

Checked: the pieces $u'^k_a$, $u^0_a$ are stabilizer states (flat $T^k_a\times\{k\}$, phase
$(-1)^{q}$); $B^k_j$ is a constant-sign indicator of $F^k_j\times\{k\}$ glued to a sign times the
indicator of the disjoint translate $(F^k_j+c_j)\times\{k+1\}$: the union is a flat (direction
$c_j\oplus(k\oplus(k+1))$ added to the direction space of $F^k_j$) and the phase $\pm1$ on the two
halves is a Clifford phase ($(-1)^{\text{affine}}$). Multiplicity $\le3$: a point of level $k$ lies in
at most one $T^k_a$ (two pieces at $k=0$: $u^0_a,u'^0_a$; one for $k\ge1$) plus at most one
$B^k_j$ (the $F^k_j$ are disjoint) plus at most one $B^{k-1}_j$ (the translates are disjoint),
so $\le3$ at every level ($k=0$: $2+1$; $k\ge1$: $1+1+1$). The telescoping identity: on level
$k$, $c_k(u^0\text{-type sum}+\sum_au'^k_a)$ equals $2c_k\epsilon_k\mathbf 1_{Z_k}$ because
$\epsilon_k+(-1)^{q}$ is $2\epsilon_k$ on $Z_k$ and $0$ elsewhere, where for $k\ge1$ the role of the
first summand is played by the virtual protrusion $w_{k-1}=\epsilon_k\mathbf 1_{G_k\times k}$, which
is $\sum_jB^{k-1}_j-\epsilon_{k-1}\mathbf 1_{Z_{k-1}\times(k-1)}$ by construction; with $c_{k+1}=-2c_k$
the level-$k$ terms cancel against $c_{k+1}\sum_jB^k_j$, leaving $t=2c_L\epsilon_L\mathbf 1_{Z_L\times L}$
$=\pm\epsilon_L\mathbf 1_{Z_L\times L}$ since $2c_L=\pm1$. Presented depth $-v(c_0)=-v(2^{-L-1})=2(L+1)$.
$M=2|T^0|+\sum_{k<L}|F^k|+\sum_{k\ge1}|T^k|$ counts the pieces. The definition is consistent and
matches `build_chain`. Well-formed; nothing to referee.

### S0565 (question) well-formedness

$A_{\mathrm{rig}}(M)\le A(M)$ is immediate from the definitions (S0120 rigid, S0392). The
question is precise; `uses` lists the definitions only; no `proofs`. Well-formed.
### S0564 a_max not bounded by rigid subspans

Pieces decoded from the card's encoding (base point, direction basis, $\mathbb Z_4$-linear part,
quadratic pairs; my own `state_from`), each checked to be a flat with a Clifford exponent.
`scripts/r28_06_route02.py gap` (own $\Sigma(V)$ routine `r28_06_sigma.py`: flats inside the
union of supports, $V_A$ mod $p$, pivot-pattern enumeration, exact verification; cross-checked
against exact membership of all $36720$ four-qubit rays: both give $|\Sigma(V)|=6$).
$L_V/L_S(V)$: $\mathbb Z_2$-invariants $[1,1]$ with $a_{\max}=2$, i.e. $R/\varpi^2$ (own Smith form
over $\mathbb Z$ plus $\varpi$-order test). Rigid ray-spanned sub-spaces: all independent subsets
of $\Sigma(V)$ of size $2,3,4$ containing no further ray of $V$: $12+10+3=25$ of them, exponents
$a_{\max}\in\{0,1\}$, maximum $1$ (the sub-spans $\{3,4\},\{4,5\}$ and their extensions have
$R/\varpi$). Matches the card exactly. The statement's quantifier "every rigid sub-space
spanned by stabilizer rays of $V$" is covered: a dependent spanning set of rays gives a
non-rigid sub-space, and dimension $5$ is $V$ itself (six rays, not rigid).

**Verdict S0564: Correct.**
### S0565 (question) well-formedness

## Verdict table

| card | verdict | reason |
|---|---|---|
| S0583 | Correct | two rigid spans reproduced by independent enumeration; lattice data by hand |
| S0580 | Correct | slice lemma re-derived; $65^3$ lift test re-run independently, $0$ lifts |
| S0581 | Correct | restriction chain re-checked; depth clause is S0125 |
| S0582 | Correct | hyperbolic proof re-derived; elliptic blocks covered by Witt index $\ge2$ |
| S0584 | Correct | lower bound S0583, upper bound S0183 (unrefereed, flagged on the card) |
| S0586 | Correct | injectivity and $\rho(L_S)\subseteq L_S(\rho V)$ re-derived |
| S0587 | Correct | one-line reduction, correctly filed with assumes/concludes |
| S0589 | Correct | own 32-orbit classification and full span enumeration reproduce every clause |
| S0560 | Correct | both examples recomputed; construction is on 5 qubits, Statement holds by embedding |
| S0561 | Correct | chain rebuilt and evaluated independently: $14$ rays, $R/\varpi^6$ |
| S0562 | well-formed | definition consistent with `build_chain`; multiplicity and telescoping checked |
| S0563 | Correct | proof re-derived for Hermitian $P$; non-Hermitian reading noted |
| S0564 | Correct | $6$ rays, $R/\varpi^2$, $25$ rigid sub-spans with $a_{\max}\le1$ recomputed |
| S0565 | well-formed | precise question, definitions only |
