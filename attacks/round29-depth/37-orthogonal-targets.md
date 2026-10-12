# Route 37: orthogonal target families with linear T-count

Status: COMPLETE (2026-10-10). Dicke layers are optimal for the closure method among all targets (S1345); the only orthogonal family the ledger's tools see better is MOD$_3$/majority, where level counting gives $2^{c\sqrt n/2^{D/2}}$ at depth $D$ (S1346), at the price of a logarithmic depth bar (S1348). Round 29, route 37. Cards S1340-S1350 in `cards-37/`.

## 0. Context read
Brief 00, LITERATURE.md (sections 1, 7: Gidney-Fowler catalysis makes $|CCZ\rangle^{\otimes n}$ T-equivalent), cards S0023, S0302, S0303, S0307, S0308, S0221, S0060, S0052, S0620, S1120, S0065, S0340, S0341, S0343, S0346, S0822, S0182, S0403. `attacks/REPORT.md` on main holds only the route-6 review; the round-7 barrier catalogue is quoted in S0023.

## 1. T-count accounting and the transfer

**Principle (Proved, = S0302 Note 0).** If a target $f$ on $n$ qubits is $\Pi(|+\rangle^{\otimes n}\otimes|T\rangle^{\otimes t})$ up to a scalar, with $\Pi$ a composition of Clifford unitaries and postselected Pauli projections, then $\chi(f)\le\chi(T^{\otimes t})$. With $t\le Cn$ and monotonicity of $\chi(T^{\otimes m})$ in $m$: $\chi(f)=\Omega(n^\alpha)$ gives $\chi(T^{\otimes m})=\Omega(m^\alpha)$. Gadgets used below, all from S0302: a Toffoli costs 4 magic states; garbage registers holding any function $g(x)$ are erased by $\langle+|$ (no phase); outputs are fixed by $Z$-postselection.

**Accounting per family** (all Sketch for the stated constant, Proved for $O(n)$ by the S0302 gadgets):
- (a) cubic phase state $(-1)^{q}|+^n\rangle$, $q$ a sum of $s$ cubic monomials (plus any quadratic, which is Clifford): each monomial is a $CCZ$ on $|+\rangle$'s, $CCZ=(I\otimes I\otimes H)\,\mathrm{Toffoli}\,(I\otimes I\otimes H)$, so $t\le4s$. Ring cubic $q_{\rm ring}=\sum_{i\in\mathbb Z_n}x_ix_{i+1}x_{i+2}$: $t\le4n$.
- (b) $\mathbf 1_{\{q=0\}}=\frac12(\mathbf 1+(-1)^q)$, hence $|\chi(\mathbf 1_{q=0})-\chi((-1)^q)|\le1$ (Proved, trivial): (b) is (a) up to $\pm1$. Directly: compute $q$ into an ancilla ($s$ Toffolis into it), postselect it on $0$: $t\le4s$.
- (c) $\mathbf 1_{\{|x|\equiv j\ (2^a)\}}$: the carry-save weight register of S0302 ($n-h(n)$ Toffolis), postselect its low $a$ bits on $j$, erase the rest: $t\le4(n-h(n))$ for every $a$.
- (c') $\mathbf 1_{\{|x|\equiv j\ (q)\}}$, $q$ odd (new, e.g. $q=3$): weight register $w$ ($\lceil\log_2(n+1)\rceil$ bits) as above, then $r=\sum_tw_t(2^t\bmod q)\bmod q$ into a $\lceil\log_2q\rceil$-bit register by controlled modular increments ($O(\log q)$ Toffolis each), postselect $r=j$, erase: $t\le4(n-h(n))+O(\log n\log^2q)$ (S1342).
- (e) threshold/majority $\mathbf 1_{\{|x|\ge\theta\}}$: weight register plus an $O(\log n)$-Toffoli comparator: $t\le4n+O(\log n)$.
- (d) linear codes: $\mathbf 1_C$ is a stabilizer state ($t=0$); $\mathbf 1_{C\cap\Lambda_w}$ is a postselected image of $\mathbf 1_{\Lambda_w}$ (syndrome by CNOTs, postselect $0$), so $\chi(\mathbf 1_{C\cap\Lambda_w})\le\chi(D^n_w)$ (Proved): dominated by Dicke.

**Equivalences (Proved).** (i) Mod 8: $\mathbf 1_{\{|x|\equiv j(8)\}}=\frac18\sum_{t=0}^7\omega^{-tj}\,\big(\mathrm{diag}(1,\omega^t)\big)^{\otimes n}|+\rangle^{\otimes n}2^{n/2}$, $\omega=e^{i\pi/4}$; for odd $t$, $\mathrm{diag}(1,\omega^t)$ is $T$ times a diagonal Clifford, for even $t$ the term is a stabilizer state. Hence $\chi(\mathbf 1_{|x|\equiv j(8)})\le4\chi(T^{\otimes n})+4$, and conversely $T^{\otimes n}=2^{-n/2}\sum_{j<8}\omega^j\mathbf 1_{|x|\equiv j(8)}$ gives $\chi(T^{\otimes n})\le8\max_j\chi(\mathbf 1_{|x|\equiv j(8)})$. Mod-8 classes are $T^{\otimes n}$ in disguise. Mod $2^a$, $a\ge3$: sandwiched between $\chi(T^{\otimes n})/2^a$ and $\chi(T^{\otimes4n})$. (ii) Mod 3: with $R=\mathrm{diag}(1,e^{2\pi i/3})$, $\mathbf 1_{|x|\equiv j(3)}=\frac13\sum_{t<3}\zeta^{-tj}(R^t)^{\otimes n}|+\rangle 2^{n/2}$, so $\chi(\mathbf 1_{\rm mod3})\le1+2\chi(R^{\otimes n}|+\rangle)$ and $\chi(R^{\otimes n}|+\rangle)\le3\max_j\chi(\mathbf 1_{|x|\equiv j(3)})$; by S0307 the exponent of $R|+\rangle$ is within constants of $c_T$. (iii) Ring cubic: postselecting $x_i=0$ on the qubits $i\equiv3,4\pmod5$ leaves $|CCZ\rangle^{\otimes\lfloor n/5\rfloor}$ (each surviving monomial lies in a block $\{5j,5j+1,5j+2\}$), so with Gidney-Fowler catalysis (LITERATURE.md section 7) $\frac12\chi(T^{\otimes(2\lfloor n/5\rfloor+1)})\le\chi((-1)^{q_{\rm ring}})\le\chi(T^{\otimes4n})$.

So every candidate is exponent-equivalent to $T$ (as it must be, S0308); the only question is which one the tools can see.

## 2. The ledger's tools on a general target

Notation: $P_j$ = $\mathbb F_2$-polynomials of degree $\le j$ on $\mathbb F_2^n$; for $S\subseteq\mathbb F_2^n$, $\mathrm{rk}_j(S)=\dim P_j|_S$; $D_j(d)=\sum_{i\le j}\binom di=\dim P_j|_A$ for a $d$-flat $A$.

**Proposition 2.1 (closure for any unit-valued target; Sketch).** Let $f:\mathbb F_2^n\to\mathbb Q(i)$ have support $S$ with $v_\varpi(f(y))=0$ for all $y\in S$; $a=\lceil\log_2|S|\rceil$, $j\ge2$. For every exact decomposition $f=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ ($d_l=\dim A_l$, $\delta_l=\max(0,-v(b_l))$):
$$\mathrm{rk}_j(S)\ \le\ \sum_{l\le M}D_j\big(\min(d_l,\ a-1+\lceil\tfrac j2(3+\delta_l)\rceil)\big).$$
*Proof sketch.* The proof of S1120 verbatim, with two Dicke-specific steps replaced. (1) Isolation: for $y\in S$ there are $\le a$ affine forms, each $=1$ at $y$, whose product vanishes on $S\setminus\{y\}$ (a uniformly random form with value $1$ at $y$ vanishes at each $z\ne y$ with probability $1/2$, so some form kills half of the survivors; $|S|-1<2^a$). (2) Counting: S1120 shows every $p_1\in P_j$ vanishing on $U=\bigcup_{l\in X}A_l$ vanishes on $S\setminus U$ (else pair $f$ with $p_1p_2$: the left side is the unit $f(y)$, the right side has valuation $\ge1$); so $P_j|_S$ is a quotient of $P_j/\{p_1:p_1|_U=0\}$, of dimension $\le\sum_{l\in X}D_j(d_l)$. For $S=\Lambda_k$, $j=k$: $\mathrm{rk}_k(\Lambda_k)=N$ and this is S1120. The valuation step (04 Lemma 4.1) never used $S$. $\square$

**Proposition 2.2 (the layer is optimal for 2.1; Sketch, elementary from 2.1, constants approximate).** For any $S$ and $j$, with uniform depth $\delta_l\le e$ and $c_e=\lceil\frac j2(e+3)\rceil-1$, the bound 2.1 gives $M\ge\mathrm{rk}_j(S)/D_j(a+c_e)$ with $a\ge\log_2\mathrm{rk}_j(S)$ (since $|S|\ge\mathrm{rk}_j(S)$) and $\mathrm{rk}_j(S)\le D_j(n)\le(1+\frac{2j}n)\binom nj$ for $n\ge4j$. For a superquadratic conclusion one needs $\mathrm{rk}_j(S)\ge n^{2+\epsilon}$, so $a\ge(2+\epsilon)\log_2n$, while $\Lambda_j$ has $a\le j\log_2n+1$. Hence for every $S$: bound$(S)\le C_j\cdot$bound$(\Lambda_j)$, with $C_j\to(j/2)^j$ as $n\to\infty$ at fixed $e$, and the crude uniform constant $C_j=2j^{2j}$ proved in card S1345 (for $n\ge4j$, $2\log_2n\ge j$, $\mathrm{rk}_j(S)\ge n^2$). **No target, of any T-count, gets more than a constant factor (depending on $j$) out of the closure method than the Dicke layer of the same degree.** What can differ between targets is only the depth $e$ that their decompositions are forced to, or allowed to, have.

**Corollary 2.3 (full support kills closure; Proved from 2.1).** If $|S|\ge2^{n-c}$ then $a\ge n-c$, the cap in 2.1 is $\ge d_l$ for every piece once $d_l\le n-c$, and 2.1 reads $\mathrm{rk}_j(S)\le\sum_lD_j(d_l)$, which holds with $M=1$, $d_1=n$. So closure says nothing on phase states, cubic zero sets, weight-mod-$q$ classes, majority.

**Level counting (S0346, proved there for every target).** For a decomposition into $r$ primitive stabilizer states of depth $D$: if $D\le1$ then $r\ge\rho_2(\bar f)$; for every $D$, $\bar f$ (the reduction mod $\varpi$ of the right normalisation) is an $\mathbb F_2$-sum of indicators of intersections of at most $2^{\lfloor D/2\rfloor}$ of $4r$ sets (flats, hyperplanes, quadrics). On Dicke $k=2$ this collapses at $D=2$ (S0346(4)). This is the one tool that sees full-support targets.

## 3. Families
### (a) sparse cubic phase states (-1)^q |+^n>
- T-count $\le4s$ ($s$ = number of cubic monomials); ring cubic: $\le4n$, and T-equivalent (section 1 (iii)).
- Closure: dead (Cor 2.3, full support). Shadow: $(-1)^q\equiv1\pmod\varpi$, so $\rho_2=1$.
- Level counting: $(-1)^q=1-2\,[q=1]$, so the first informative digit is $\varpi^2$, where the relation reads "$q$ = an $\mathbb F_2$-sum of flats times polynomials of degree $\le2$, plus carries". Every such bound is $\le$ a cubic-rank count of $q$ (minimal number of products (affine)(quadratic) summing to the cubic part), which is $\le n$ for every cubic and $\le s$ (Proved, trivial). Barrier: linearity-blind cap at $n$ (S0023, PSV), exactly Labib's Problem 6.1 (frank vs rank, LITERATURE.md section 2).
- Literature (what I am sure of): for diagonal tensors ($|CCZ\rangle^{\otimes n}$) exact $\tilde\Omega(n^2)$ follows from Mehraban-Tahmasbi plus Gidney-Fowler catalysis (LITERATURE.md section 7); the linear bounds of Peleg-Shpilka-Volk and Labib apply to cubic phase states of high cubic rank. Not sure: any published exact stabilizer-rank lower bound specific to hypergraph states beyond these; I know of magic-monotone studies of hypergraph states but cannot cite a rank theorem from memory.
- Verdict: **not promising** for the ledger tools (they cap at $O(s)=O(n)$).

### (b) 0/1 zero-set indicators 1_{q=0}
- $\mathbf 1_{q=0}=\frac12(\mathbf 1+(-1)^q)$: rank within $\pm1$ of (a) (Proved). T-count $\le4s$.
- Shadow: $\rho_2(\mathbf 1_{q=0})=\rho_2(1+q)\le s+1$, each monomial being a codimension-3 flat (Proved). Ring cubic: consecutive pairs merge, $x_ix_{i+1}x_{i+2}+x_{i+1}x_{i+2}x_{i+3}=\mathbf 1_{\{x_{i+1}=x_{i+2}=1,\ x_i+x_{i+3}=1\}}$, so $\rho_2(\mathbf 1_{q_{\rm ring}=0})\le\lceil n/2\rceil+1$ (Proved). So the shadow of every sparse cubic is $O(n)$; it cannot grow superlinearly, and the affine-product rank of a cubic with $s$ monomials is $\le s$. (The brief's guess that it might grow superlinearly is refuted at the level of an upper bound; the tensor rank of the cubic form enters only for dense cubics, whose T-count is $\Theta(n^2)$ or more.)
- Lower bound (Sketch): as in S0822's proof, restrict to the complement of a hyperplane through each flat of codimension $\ge3$ in a $K$-term $\mathbb F_2$ decomposition; on the resulting flat of codimension $\le K$ the sum has degree $\le2$, so $K\ge$ the least codimension of a flat on which $q$ becomes quadratic. For $q_{\rm ring}$ this is $\Theta(n)$ (every hitting argument for the $n$ consecutive triples). So $\rho_2=\Theta(n)$.
- Computed (Section 4): $\rho_2(\mathbf 1_{q_{\rm ring}=0})=2,3,3$ for $n=3,4,5$ and $>3$ at $n=6$.
- 0/1 lever (S0925/S0627 apply to 0/1 targets): the support has density $\approx1/2$, so every 0/1-specific counting card that needs a sparse support (rigidity S0065, closure) is void (Cor 2.3).
- Verdict: **not promising** (equivalent to (a), shadow linear).
### (c) weight mod 2^a indicators
- Mod 4: the sieve; $\chi=2$, $e^{\min}=2$ for $n\ge7$ (S0182), unique optimal decomposition (S0403). Dead as a lower-bound target.
- Mod 8 (and every $2^a$, $a\ge3$): $T^{\otimes n}$ in disguise (section 1 (i), Proved), T-count $\le4(n-h(n))$. Full support, so closure is void (Cor 2.3). Shadow: by Lucas, $\mathbf 1_{|x|\equiv j(8)}\bmod2$ is a polynomial in $e_1,e_2,e_4$ of degree $\le7$; Razborov-Smolensky gives nothing for a function of constant degree, and $\rho_2\le\rho_2$ of a degree-7 symmetric polynomial $\le\sum_{d\le7}\binom nd$. So every ledger bound on it is at most polynomial with exponent $\le7$ at depth $\le1$ and collapses at depth $2$ as for Dicke (the mod-4 digit is removed by the sieve pair). For $n\le7$ the classes are unions of $\le1$ layer each (Computed: class $0$ is $\{0\}$ for $n\le7$), so no small-$n$ data is informative.
- Verdict: **not promising**: no tool sees it better than $T^{\otimes n}$ itself.

### (c') weight mod q, q odd (new), and majority (e)
Targets $t_{q,j}=\mathbf 1_{\{|x|\equiv j\ (q)\}}$, $q$ odd prime, and $\mathrm{maj}=\mathbf 1_{\{|x|\ge n/2\}}$. T-count $\le4n+O(\log^2n)$ (section 1); mod 3 is the magic state $R_{2\pi/3}|+\rangle$ in disguise (section 1 (ii)). Full support: closure void (Cor 2.3). But these are the targets on which **level counting does not collapse**.

**Proposition 3.1 (level counting for MOD_q and majority; Sketch).** There are absolute $c_0,C_0>0$ such that for large $n$: if $f\in\{t_{3,0},\mathrm{maj}\}$ has a decomposition into $r$ primitive stabilizer states of depth $D$ (S0346 normal form), then
$$\log_2(4r)\ \ge\ \frac{c_0\sqrt n-C_0}{2^{\lfloor D/2\rfloor}}-2 .$$
*Proof.* (1) S0346(3) holds for every $0/1$ target: its proof (Note 8f, carry lemma, `writeup/series/08f_filtration.tex` l. 276-301) uses only $\bar f=\mathrm{d}_D(\pi^Df)$, true for $0/1$ vectors. So with $m=2^{\lfloor D/2\rfloor}$, $\bar f$ is an $\mathbb F_2$-sum of $L\le(4r)^m$ indicators of intersections of $\le m$ of the sets $A_i,H_i,Q_i,H_i\cap Q_i$. Each such indicator is $\mathbf 1_F\cdot g$ with $F$ a flat and $g$ a product of $\le m$ polynomials of degree $\le2$ (Lemma 1 of Note 8f: $Q_i=\{B_i=1\}\cap A_i$, $\deg B_i\le2$). (2) Razborov: for $F=\{\ell_1=\dots=\ell_c=0\}$, $P=\prod_{t\le s}(1+\sum_{i\in R_t}\ell_i)$ with random $R_t\subseteq[c]$ has degree $\le s$ and $\Pr[P(x)\ne\mathbf 1_F(x)]\le2^{-s}$ for each $x$. Replacing every $\mathbf 1_F$ and averaging gives an $\mathbb F_2$-polynomial of degree $\le s+2m$ agreeing with $\bar f$ outside a fraction $L2^{-s}$. (3) Smolensky (1987) for $t_{3,0}$, Razborov (1987) for maj: degree $\le c_0\sqrt n$ forces disagreement $\ge\epsilon_0$. Take $s=\lceil\log_2L\rceil+\lceil\log_2(2/\epsilon_0)\rceil$: then $m\log_2(4r)+2m+\log_2(2/\epsilon_0)+2\ge c_0\sqrt n$. $\square$ (Sketch only because the constants of Smolensky's theorem are quoted, not re-derived, and the normal form is taken from Note 8f, private, unrefereed.)

Consequences (Sketch, from 3.1): (i) $D\le1$: $r\ge2^{c_0\sqrt n-O(1)}$; in particular $\rho_2(t_{3,0}),\rho_2(\mathrm{maj})\ge2^{c_0\sqrt n-O(1)}$ (folklore: Razborov-Smolensky for $\oplus\circ\wedge\circ\oplus$). Compare Dicke: $\rho_2=\Theta_k((n/\log n)^k)$ (S0060). (ii) Every decomposition with $r\le n^C$ terms has depth $D\ge\log_2n-2\log_2\log_2n-O_C(1)$. (iii) Every decomposition of depth $D\le(1-\delta)\log_2n$ has $r\ge2^{c\,n^{\delta/2}}$: superpolynomial. With S0302-type transfer, a proof that $1_{\rm mod3}$ has a decomposition of size $\le2^{n^{\delta/4}}$ only if it has one of depth $\le(1-\delta)\log_2n$ would give $\chi(T^{\otimes m})=2^{m^{\Omega(1)}}$.

**Obstruction (Proved from known facts).** The universal depth lever cannot feed 3.1: a law $A(M)\le\beta\log_2M$ is needed with $\beta<1/C$ at $M=n^C$, but $A(M)\ge\log_2M$ (brief, S0392/S0426 records; sieve towers reach $2\log_2M$). Even for a superquadratic conclusion, (ii) asks for depth $<\frac1{2+\epsilon}\log_2M$, below every universal law. The $2^{D/2}$ loss is the Lucas carry: digit $D$ of a sum is $e_{2^{D/2}}$ of the summands, which has $\mathbb F_2$-degree exactly $2^{D/2}$; and at $2^{D/2}\approx r$ the top digit can simulate a threshold gate, which computes MOD$_3$ in polynomial size, so no counting argument of this type should survive $D\gtrsim2\log_2r$ (heuristic, not a theorem). So the MOD$_3$ route trades Dicke's polynomial depth allowance ($e\le n^{1-2/k-\delta}$, S0620) for a logarithmic one, in exchange for a superpolynomial payoff.

- Computed (section 4): $\rho_2(t_{3,0})=1,3,4$ ($n=3,4,5$), $\rho_2(t_{3,1})=2,3,3$, $\rho_2(\mathrm{maj})=2,4,4$; small $n$ cannot show $2^{\sqrt n}$; $n=6$ in section 4.
- Verdict: **promising as a second lever, not more accessible**: higher payoff (superpolynomial), stricter depth bar ($\log_2n$ instead of $n^{1-2/k}$).
### (d) Reed-Muller / dual-BCH / k-wise independent targets
- Codeword superpositions of linear codes (Reed-Muller, BCH, their duals, linear $k$-wise independent sets): $\mathbf 1_C$ is a flat, $\chi=1$ (Proved). Dead.
- Fixed-weight codewords $\mathbf 1_{C\cap\Lambda_w}$: postselected images of $\mathbf 1_{\Lambda_w}$, so $\chi\le\chi(D^n_w)$ (Proved): any lower bound on them is a (weaker) Dicke bound, and by Prop 2.2 closure sees them no better than $\Lambda_w$.
- Non-linear small sets (Kerdock, small-bias sets $S=G(\{0,1\}^s)$ with seed length $s=O(\log n)$). T-count: $\sum_z|G(z)\rangle$ is $\langle+|^{\otimes s}$ applied to $\sum_z|z\rangle|G(z)\rangle$ (the $\langle+|$ erasure of S0302 works without uncomputing $z$), so the T-count is $4\times$ the Toffoli count of $G$; for the powering construction this is $O(n\,\mathrm{polylog}\,n)$, not $O(n)$, and the transfer loses a polylog. Kerdock: a union of $2^{m-1}$ cosets of $RM(1,m)$, each a flat, so $\chi\le n/2$ (Proved). Small-bias images: closure gives at most the Dicke bound at the degree $j$ with $\mathrm{rk}_j(S)=|S|$ (Prop 2.2). No new lever; possibly a different depth behaviour (pseudorandom supports contain no large flats), but nothing in the ledger bounds depth from that (S0181 bounds it from below, not above).
- Verdict: **not promising**.

### (e) other
- Majority/threshold: treated with mod $q$ in (c'); same verdict.
- Phase-twisted layers $(-1)^{c(x)}\mathbf 1_{\Lambda_k}$ ($c$ a sparse cubic; T-count $4n+4s$): unit-valued, so Prop 2.1 applies with the same $\mathrm{rk}_k(\Lambda_k)=N$; same bound as the layer, and $\chi$ within the same transfer. No gain, no loss: a robustness check that the closure bound does not need $0/1$ values.
- Unions of layers $\mathbf 1_{\{|x|\le K\}}$ or $\{|x|\in W\}$: Prop 2.1 with $j\le K$ gives $D_j(n)/D_j(K\log_2n+c_e)$, the layer bound at degree $j$ with a $K/j$-times larger logarithm: no gain.
- Conclusion of the survey: **among targets of linear T-count, the closure method is maximised by Dicke layers (Prop 2.2), and the only tool that distinguishes other targets is level counting, which is non-trivial exactly on targets of high approximate $\mathbb F_2$-degree (MOD$_q$, majority).**

## 4. Computations

**Computed 4.1 (exact $\rho_2$, $n\le6$).** Scripts `scripts/r29_37_rho.py` ($n\le5$: complete anchored search, last two levels by a sorted table of all sums of $\le2$ flats; every witness re-verified; cross-checked against the independent search `Rho.le` of `scripts/r29_32_rho.py` at $n\le4$ on every $r$) and `scripts/r29_37_rho6.py` ($n=6$: first anchored flat taken up to the permutations fixing the target and the anchor; leaf table = single flats).

| target | $n=3$ | $4$ | $5$ | $6$ | $\lvert\mathrm{supp}\rvert$ at $n=6$ | ANF degree ($n=3..5$) |
|---|---|---|---|---|---|---|
| $t_{3,0}=[\lvert x\rvert\equiv0\ (3)]$ | 1 | 3 | 4 | 4 | 22 | 2, 4, 5 |
| $t_{3,1}$ | 2 | 3 | 3 | - | - | 3, 4, 4 |
| maj $[2\lvert x\rvert\ge n]$ | 2 | 4 | 4 | $\ge5$ | 42 | 2, 4, 4 |
| ring-cubic zero set | 2 | 3 | 3 | 4 | 46 | 3, 3, 3 |
| layer $\Lambda_2$ (validation) | 2 | 2 | - | - | - | 3, 3 |

Reading. At $n\le6$ every family except majority has $\rho_2\le4$ (majority: $\rho_2(\mathrm{maj}_6)\ge5$, the search for $5$ is out of laptop range at $n=6$); nothing asymptotic is visible, as expected: the Razborov-Smolensky bound $2^{c_0\sqrt n}$ has $c_0\sqrt n<3$ here, and the MOD$_3$ support is still a union of $\le3$ layers. The ring cubic follows $\lceil n/2\rceil+1$ only at $n=6$ ($2,3,3,4$ against the bound $3,3,4,4$): consistent with $\rho_2=\Theta(n)$ (section 3 (b)). Mod 8 classes are single layers for $n\le7$ (class $0$ is $\{0\}$, $\rho_2=1$), so they were not tabulated.

## 5. Comparison table

| family | T-count | closure (Prop 2.1) | depth-$\le1$ shadow | level counting at depth $D$ | barrier | verdict |
|---|---|---|---|---|---|---|
| Dicke $\Lambda_k$ (baseline) | $4(n-h(n))$ | $N/D_k(a_N+\frac k2(e+3))$, optimal among all targets (Prop 2.2) | $\Theta_k((n/\log n)^k)$ (S0060) | collapses at $D=2$ for $k=2$ (S0346(4)) | depth not forced (S0341); needs $e\le n^{1-2/k-\delta}$ | baseline |
| (a) sparse cubic phase | $4s$ ($4n$ ring) | void (full support) | $1$ | $\le$ cubic rank $\le n$ | linearity-blind cap $n$ (S0023) | not promising |
| (b) cubic zero set | $4s$ | void | $\le s+1$; ring $\le\lceil n/2\rceil+1$ | $O(n)$ | same | not promising |
| (c) mod 4 | stabilizer pair | - | - | - | $\chi=2$ (S0182, S0403) | dead |
| (c) mod $2^a$, $a\ge3$ | $4(n-h(n))$ | void | $\le n^7$ | collapses like Dicke | is $T^{\otimes n}$ (Proved) | not promising |
| (c') MOD$_3$, MOD$_q$ | $4n+O(\log^2n)$ | void | $\ge2^{c\sqrt n}$ (R-S) | $\log r\ge c\sqrt n\,2^{-D/2}$ (Prop 3.1) | needs $D\le(1-\delta)\log_2n$; universal $A(M)\ge\log_2M$ | promising, second lever |
| (e) majority | $4n+O(\log n)$ | void | $\ge2^{c\sqrt n}$ | same as MOD$_3$ | same | as MOD$_3$ |
| (d) linear codes | 0 | - | 1 | - | stabilizer | dead |
| (d) $C\cap\Lambda_w$, small-bias images | $4n$; $O(n\,\mathrm{polylog})$ | $\le$ Dicke (Prop 2.2) | Dicke-like | Dicke-like | dominated by Dicke | not promising |

## 6. Commands
- `uv run --with numpy python scripts/r29_37_rho.py 3 4 6 layer 2` (validation)
- `uv run --with numpy python scripts/r29_37_rho.py 3 5 5 mod 3 0`; `... 3 5 6 mod 3 1`; `... 3 5 6 maj`; `... 3 5 6 ring`; `... 3 5 6 mod 8 0`; `... 6 6 3 ring`
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_37_rho6.py 4 TARGET > attacks/round29-depth/logs/r29_37_rho6_TARGET.log 2>&1` for TARGET in `ring`, `mod 3 0` (log `..._mod3.log`), `maj`; logs in `attacks/round29-depth/logs/`.

## 7. Hand-back

Results (cards in `cards-37/`, ids S1340-S1350; S1351-S1359 unused):
1. **Proved** T-count / equivalence bookkeeping: every candidate has linear T-count and is exponent-equivalent to $T$. Mod $2^a$ ($a\ge3$) classes are $T^{\otimes n}$ by a weight Fourier expansion, mod 3 classes are $(R_{2\pi/3}|+\rangle)^{\otimes n}$ (S1341); ring-cubic phase states are sandwiched $\frac12\chi(T^{\otimes(2\lfloor n/5\rfloor+1)})\le\chi\le\chi(T^{\otimes4n})$ and zero sets are within $\pm1$ (S1343). **Sketch**: $\chi(t_{q,j}),\chi(\mathrm{maj}_n)\le\chi(T^{\otimes(4n+O(\log n\log^2q))})$ (S1342). Definitions S1340.
2. **Sketch** S1344: the per-piece 2-adic closure (S1120) holds for every unit-valued target with $\binom nk$ replaced by $\mathrm{rk}_j(S)$ (dimension of degree-$\le j$ polynomials on the support) and $a=\lceil\log_2|S|\rceil$.
3. **Proved** (from the S1344 expression) S1345: the closure bound is within $2j^{2j}$ of the Dicke layer $\Lambda_j$ for every target, and void when $|S|>2^{n-3}$. So no orthogonal target beats Dicke in closure; targets can differ only in depth. Phase states, cubic zero sets, weight classes, majority get nothing from closure.
4. (a)/(b) sparse cubics: **Proved** $\rho_2(z_c)\le\#\text{monomials}+1$, ring $\le\lceil n/2\rceil+1$; level counting caps at the cubic rank $\le n$ (linearity-blind barrier). The brief's hope of superlinear shadow growth is excluded for sparse cubics. Not promising.
5. (c) mod 4 dead (sieve), mod $2^a$ = $T$ in disguise, no tool sees it better than $T$. Not promising. (d) linear codes rank 1; $C\cap\Lambda_w$ and small-bias images dominated by Dicke. Not promising.
6. **Sketch** S1346 (new lever): for $t_{3,0}$ and majority, S0346 item 3 (which holds for every 0/1 target) plus Razborov-Smolensky gives $\log_2(4r)\ge c_0\sqrt n\,2^{-\lfloor D/2\rfloor}-O(1)$ at depth $D$: exponential at bounded depth (Dicke's counting collapses at $D=2$), superpolynomial for $D\le(1-\delta)\log_2n$, and every poly-size decomposition has depth $\ge\log_2n-2\log_2\log_2n-O(1)$.
7. **Computed** S1347: exact $\rho_2$ at $n\le6$: $t_{3,0}$: 1,3,4,4; $t_{3,1}$: 2,3,3; maj: 2,4,4,$\ge5$; ring zero set: 2,3,3,4. Small $n$ cannot show $2^{\sqrt n}$. Consequence: at $n=5,6$ every decomposition of $t_{3,0}$ with $\le3$ terms has depth $\ge2$ (S0346 item 1; $\chi(t_{3,0})\le3$ there).
8. Questions: S1348 (do poly-dimension spans containing $t_{3,0}$ have $e^{\min}\le(1-\delta)\log_2n$? yes gives superpolynomial $\chi(T^{\otimes m})$); S1349 (is the $2^{D/2}$ loss intrinsic, or $\mathrm{poly}(D)$ for $D\le n^c$? the latter would make MOD$_3$ strictly better than every layer); S1350 (exact $\chi$, $e^{\min}$ of $t_{3,0}$, $n\le8$: the next computation).

What it says about the dichotomy: the universal lever cannot serve MOD$_3$ (it needs depth below $\log_2M$, and $A(M)\ge\log_2M$); the layer route keeps the widest depth allowance ($n^{1-2/k}$). So the Dicke choice of target is confirmed for closure, and MOD$_3$ is the one orthogonal target where a target-specific depth theorem would pay superpolynomially.

Labels: weakest links are S1344 (generalisation of S1120, needs a referee re-run with $\Lambda_k\to S$) and S1346 (Smolensky constants quoted; Note 8f carry lemma read in `writeup/series/08f_filtration.tex`, unrefereed). Literature claims: Smolensky 1987 and Razborov 1987 (sure of the theorems, not of the constants); Gidney-Fowler catalysis via LITERATURE.md; no hypergraph-state rank theorem cited (not sure any exists beyond PSV/Labib-type linear bounds).

Needs from other routes: a referee for S1344 and S1346; route 06's tools for S1350.
