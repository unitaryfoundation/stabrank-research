# Route 08: lifts that are cheap on a restricted family

Plan.
1. Formalise "family lift": a family $\mathcal F_n$ of stabilizer states, maps $E_i$ with cost $\kappa_i$ on $\mathcal F$; rate formula. Identify the right invariant ($\mathcal F$-rank $\rho_n$) and what the recursion really needs (closure $E_i(\mathcal F_n)\subseteq\mathrm{span}_{\le\kappa_i}\mathcal F_{n+b}$).
2. One-qubit non-Pauli maps $E\ket0=a$, $E\ket1=b$: cost on pure vs mixed terms; which families keep the lifted qubit pure.
3. Parity maps on $Z^{\otimes n}$-eigenstates.
4. Maps cheap on symmetric states.
5. Try to prove a general obstruction: family lifts reduce to uniform lifts (or to something with a computable cap).

## Progress

### 2026-09-19, step 1: the right formalism (bond types) — Proved (definitions + bookkeeping)

Every one-qubit lift in the route statement is a contraction with a $(b+2)$-qubit tensor. Write the old last qubit as the *bond*. Given maps $E_i$ with $E_i\ket0=a_i$, $E_i\ket1=b_i$ (arbitrary vectors on $b+1$ qubits) and $\sum_ic_iE_i\ket T\propto T^{\otimes(b+1)}$, set
$$
B=\sum_ic_i\big(\ket0\otimes a_i+\ket1\otimes b_i\big),\qquad B_\beta:=(\bra\beta\otimes I)B,\qquad B_0+\omega B_1\propto T^{\otimes(b+1)} .
$$
Then $T^{\otimes(n+b)}=\sum_\beta(\bra\beta_{n}T^{\otimes n})\otimes B_\beta$ is the contraction of the bond of $T^{\otimes n}$ with the *in-bond* (first qubit) of $B$; the last qubit of $B$ is the new bond (*out-bond*). Fix a stabilizer decomposition $B=\sum_kc_ks_k$ (a non-Pauli pair $\ket0a+\ket1b$ is simply two terms $\ket0a$, $\ket1b$). For a term $s$ of $T^{\otimes n}$ and a term $s_k$ of $B$ the contraction is a stabilizer state or $0$, so
$$
\rho_{n+b}\le\#\{(j,k):\mathrm{contr}(s_j,s_k)\ne0\}.
$$
**Bond type** of a stabilizer state on a designated qubit: *pure* ($\ket0,\ket1,\ket\pm,\ket{\pm i}$, six types) or *mixed* (maximally mixed marginal; by the fibre lemma these are exactly the states $t\ket0+\lambda Pt\ket1$, i.e. Pauli pairs across the bond). A contraction is $0$ iff both bond types are pure and "opposite" (for the Bell contraction: $\ket0/\ket1$, $\ket+/\ket-$, $\ket{+i}/\ket{+i}$); a mixed partner is never killed (the norm of $\bra\phi_{\rm in}s$ is $\tfrac12$). So the whole mechanism of "cheap on a family" is: **zeros between pure bond types**, plus the fact that a Pauli pair across the bond costs one term instead of two.

The route's quantities in this language: a non-Pauli map $E$ ($a,b$ not Pauli related) = two pure-in terms $\ket0a,\ket1b$; a Pauli-pair map = one mixed-in term; "cost 1 on pure, 2 on mixed" = "a $Z$-pure input is killed by one of the two terms". A family $\mathcal F_n$ defined by bond types ("last qubit pure", "$Z^{\otimes n}$-eigenstate" = pure on a virtual parity qubit after CNOTs) is a set of allowed types. The recursion is a multi-type branching process; its rate is $\log_2\lambda/b$ with $\lambda$ the Perron root of the type-transfer matrix $N_{\gamma\tau}$ = number of terms of type $\gamma$ produced from one input term of type $\tau$.

Remark (**Proved**, trivial but important). Asymptotically the mechanism is fully general: $L$ steps of the chain are one uniform lift by $B^{(L)}$ (contraction of $L$ copies), with $\chi(B^{(L)})\le$ number of nonzero paths $\approx\lambda^L$; conversely every sequence of decompositions is of this form. So **no obstruction for all families can exist** without deciding the exponent; what can be proved is that *specific shapes* of families reduce to one-step quantities.

### 2026-09-19, step 2: non-Pauli one-qubit maps can never help — Proved

**Lemma 1 (pure-in lifts).** Suppose every term of $B$ is pure on the in-bond in the $Z$ basis, i.e. $B=\ket0\otimes A_0+\ket1\otimes A_1$ with $A_\beta$ decomposed separately ($r_\beta$ terms), $A_0+\omega A_1\propto T^{\otimes(b+1)}$. This is exactly the situation "sum of arbitrary one-qubit maps $E_i\ket0=a_i$, $E_i\ket1=b_i$ with stabilizer $a_i,b_i$, applied termwise" (the pairing $i$ is irrelevant: only the two lists matter). Then for every input decomposition, the rate of the recursion satisfies
$$
\lambda\ \ge\ \chi(T^{\otimes b}),\qquad\text{so}\qquad \frac{\log_2\lambda}{b}\ \ge\ \frac{\log_2\chi(T^{\otimes b})}{b}\ \ge\ \alpha_{\rm true}.
$$
In words: such a lift is never better than sub-multiplicativity on the $b$-qubit block, hence can never improve any exponent already available.

*Proof.* Types of input terms: $Z0$, $Z1$, and $O$ (anything else: mixed, or pure in the $X/Y$ basis). A $Z\beta$ input $t\otimes\ket\beta$ contracts to $t\otimes a$ for the terms $a$ of $A_\beta$ and to $0$ for those of $A_{1-\beta}$. An $O$ input $t\ket0+\lambda u\ket1$ ($u=Pt$, or $u\propto t$ for $X/Y$-pure) contracts to $t\otimes a$ ($a\in A_0$) and $\lambda u\otimes a'$ ($a'\in A_1$): $r_0+r_1$ terms, and as a multiset of output types it is exactly the union of the outputs of a $Z0$ and a $Z1$ input. Hence type $O$ is equivalent to "$Z0+Z1$" for all future counting, and the process reduces to the $2\times2$ matrix
$$
N_{\gamma\beta}=\#\{\text{terms }a\text{ of }A_\beta\text{ with }\bra\gamma_{\rm out}a\ne0\},\qquad\gamma,\beta\in\{0,1\}
$$
(an output of type $O$ is counted in both rows). The terms of $A_\beta$ counted in row $\gamma$ span $\bra\gamma_{\rm out}A_\beta=:A_{\beta\gamma}$, so row $\gamma$ has sum $\ge\chi(A_{0\gamma})+\chi(A_{1\gamma})\ge\chi(A_{0\gamma}+\omega A_{1\gamma})=\chi(\bra\gamma T\rangle\,T^{\otimes b})=\chi(T^{\otimes b})$. For a nonnegative matrix the Perron root is at least the minimal row sum. $\square$

**Corollary 1 ($Z^{\otimes n}$-parity families and parity-controlled maps).** The family of $Z^{\otimes n}$-eigenstates is, after the Clifford that computes the parity into a qubit, the family "pure on the bond", and any map of the form $\ket x\mapsto\ket x\otimes f_i(\lvert x\rvert\bmod2)$ is a pure-in contraction on that virtual bond. By Lemma 1 (same proof with $\Psi_n=$ the Clifford image) the rate is at least that of splitting into $\pm$ parts: explicitly $\rho_n=2\chi(\mathrm{cat}_n)$ in this family and the parity-controlled step gives $\rho_{n+b}\ge$ (min row sum) $\cdot\rho_n$ with row sums $\ge2\chi(\mathrm{cat}_b)$ — strictly worse than gluing, which uses terms *mixed* on the parity (e.g. $E_6$ restricted to five qubits is $\sum_y\ket y$, not a parity eigenstate). **Proved.** The lead "on $Z^{\otimes n}$-eigenstates the parity map is cheap" is therefore a dead end: cheapness on pure types is paid for exactly by the cost of making the input pure.

Sanity check by hand ($b=1$): $\chi(T)=2$; pure-in $B$ gives $\lambda\ge2$, i.e. rate $1$ per qubit, while the Pauli-pair lift $T\otimes T=\ket0 T+\omega\ket1 T$ also gives $2$; consistent.

**Lemma 1' (any bond width).** The same proof works when $E$ consumes $w$ qubits (bond $\{0,1\}^w$) and all terms of $B$ are computational-basis pure on the $w$-qubit in-bond: an input whose bond marginal is not $Z$-pure is $\sum_{\beta\in A}t_\beta\otimes\ket\beta$ ($A$ affine), and its outputs are the union of the outputs of the $Z$-pure inputs $\beta\in A$; row $\gamma\in\{0,1\}^w$ of the reduced matrix has sum $\ge\sum_\beta\chi(A_{\beta\gamma})\ge\chi(\sum_\beta\omega^{\lvert\beta\rvert}A_{\beta\gamma})=\chi(T^{\otimes b})$. **Proved.**

### 2026-09-19, step 3: pure-out lifts — Proved

**Lemma 2.** If every term of $B$ is $Z$-pure on the out-bond (in-types arbitrary: $Z0,Z1$, mixed, $X/Y$-pure), then $\lambda\ge\chi(T^{\otimes b})$.

*Proof.* After one step every input is $Z$-pure. Let $N_{\gamma\beta}$ = number of terms with out-type $Z\gamma$ not killed by the input $\ket\beta$. The terms with out-type $Z\gamma$ are exactly those contributing to $\bra\gamma_{\rm out}\bra T_{\rm in}B\propto T^{\otimes b}$, and each such term with a nonzero contribution is seen by at least one of $\ket0,\ket1$ (since $\bra T=\bra0+\omega\bra1$). A term that is $Z$-pure on in is seen by one $\beta$ and contributes a stabilizer state; any other term is seen by both $\beta$ and contributes a unit ($\chi\le2$). So row sum $\ge\chi(T^{\otimes b})$. $\square$

So "family = pure on the lifted qubit" is self-defeating in both directions: if the *old* bond is pure in all terms of $B$ (Lemma 1) or the *new* bond is pure in all terms (Lemma 2), the recursion is no better than the product bound on the block. Any gain must come from terms that are mixed across the bond, i.e. from Pauli pairs, exactly as in the uniform lift.

### 2026-09-19, step 4: the general one-qubit bound $\lambda\ge\nu(T^{\otimes b})$ — Proved

Call $B$ **$Z$-compatible** if no term has a stabilizer of the form $P_{\rm in}\otimes I\otimes Z_{\rm out}^{e}$ with $P\in\{X,Y\}$, $e\in\{0,1\}$ (no $X/Y$-pure in-types, no $X/Y$-in / $Z$-out correlations). QPG's $B=\mathrm{cat}_6$ is $Z$-compatible (its three terms are GHZ states in the $Z$, $X$, $Y$ bases, with correlations $Z_1Z_6$, $X_1X_6$, $Y_1Y_6$).

**Lemma 3.** For $Z$-compatible $B$ with any decomposition, $\lambda\ge\min\big(\rho(X),\ \min_\gamma y_\gamma\big)\ge\nu(T^{\otimes b})$, where $x_{\beta\gamma}=\#\{k:\bra\beta_{\rm in}\bra\gamma_{\rm out}s_k\ne0\}$, $X=(x_{\beta\gamma})$, $y_\gamma=\#\{k:\bra\gamma_{\rm out}s_k\ne0\}$.

*Proof.* Types: $Z0,Z1,O$ ($O$ = mixed or $X/Y$-pure). By $Z$-compatibility, $\bra\gamma_{\rm out}s_k$ is $0$, mixed on in, or $Z$-pure on in, so an $O$ input never kills it: the $O$ input produces exactly $y_\gamma$ outputs with nonzero $\gamma$-slice. A $Z\beta$ input produces $x_{\beta\gamma}$ such outputs. Give an output weight $a[\bra0_{\rm out}o\ne0]+a'[\bra1_{\rm out}o\ne0]$, i.e. weights $a,a',a+a'$ to types $Z0,Z1,O$, with $(a,a')\ge0$ the Perron vector of $X$. The weighted output of an $O$ input is $ay_0+a'y_1\ge\min_\gamma y_\gamma\,(a+a')$; of a $Z\beta$ input it is $(X(a,a')^T)_\beta=\rho(X)\cdot(a,a')_\beta$. So $w^TN\ge c\,w^T$ with $c=\min(\rho(X),\min y_\gamma)$, whence $\lambda\ge c$ (iterate: $w^TN^k\ge c^kw^T$). Finally the column sums of $X$ are $x_{0\gamma}+x_{1\gamma}\ge\chi(B_{0\gamma})+\chi(B_{1\gamma})\ge\chi(T^{\otimes b})$, so $\rho(X)\ge\chi(T^{\otimes b})$, and the terms counted in $y_\gamma$ contract under $\bra T_{\rm in}$ to units spanning $T^{\otimes b}$, so $y_\gamma\ge\nu(T^{\otimes b})$; since $\nu\le\chi$, $c\ge\nu(T^{\otimes b})$. $\square$

**Corollary.** A $Z$-compatible one-qubit family lift at block $b$ beats $\log_23/4$ only if $\nu(T^{\otimes b})<3^{b/4}$. Compare the uniform lift, which needs $\nu(T^{\otimes(b+1)})<3^{b/4}$: *the family mechanism can gain at most one qubit of block length over Pauli pairs*. With $\nu(T^{\otimes n})=1,2,2,3,3,[5,6],6$ this excludes $b=2$ and $b=4$ outright; $b=1,3,5,6,7$ are not excluded by Lemma 3 alone (handled for the natural patterns in step 5). Sanity: QPG has $\lambda=3=\nu(T^{\otimes4})$, so Lemma 3 is tight at $b=4$.

Gap (**open**): $B$ with $X$-pure in-types (several killing bases). The potential needs a common weight for all six pure types; I did not find one.

### 2026-09-19, step 5: the classical/wired/unwired mechanism — a genuinely new rate formula (Proved as a formula; realizability open)

Lemmas 1–3 leave exactly one way to gain: mix terms that are pure on the bond with Pauli pairs across it. In the $Z$-compatible world the natural symmetric pattern has three kinds of terms of $B$:

| kind | term of $B$ | as a lift map | $Z\beta$ input gives | $O$ input gives | contributes to $\gamma$-slice of $\bra TB$ | to $\bra TB$ |
|---|---|---|---|---|---|---|
| classical ($p$ per $\beta$) | $\ket\beta_{\rm in}\,a\,\ket\beta_{\rm out}$ | non-Pauli map $\ket\beta\mapsto a_\beta\ket\beta$ | 1 term, type $Z\beta$ (0 for the other $\beta$) | 2 terms, types $Z0,Z1$ | 1 stabilizer | 2 stabilizers |
| wired ($w$) | $\ket0x\ket0+\mu\ket1P'x\ket1$ (stabilizer $\pm Z_{\rm in}Z_{\rm out}$) | Pauli-pair map, $Z$-diagonal on new bond | 1 term, type $Z$ | 1 term, $O$ | 1 stabilizer | 1 pair |
| unwired ($m$) | mixed on in and out, no $Z_{\rm in}Z_{\rm out}$ | Pauli-pair map with a fresh new bond | 1 term, $O$ | 1 term, $O$ | 1 pair | 1 pair |

QPG's $\mathrm{cat}_6$ is $(p,m,w)=(0,2,1)$: $\mathrm{GHZ}_Z$ wired, $\mathrm{GHZ}_X$, $\mathrm{GHZ}_Y$ unwired.

**Rate formula (Proved).** Lumping $Z0,Z1$ (the matrix is symmetric under $0\leftrightarrow1$), the transfer matrix on (types $Z$, $O$) is
$$
N=\begin{pmatrix}p+w&2p\\ m&w+m\end{pmatrix},\qquad
\lambda(p,m,w)=w+\frac{p+m+\sqrt{p^2+6pm+m^2}}{2}.
$$
(Check: $(0,2,1)\mapsto3$, QPG; $(1,2,0)$, i.e. QPG with its GHZ term split into $\ket{0^6}$ and $\ket{1^6}$, $\mapsto(3+\sqrt{17})/2\approx3.56$, worse, as it must be.) Note $\lambda<2p+m+w=\lvert B\rvert$ whenever $pm>0$: $Z$-pure inputs do not see the other $\beta$'s classical terms, and the classical terms keep producing $Z$-pure inputs. This is the precise version of the route's lead "non-Pauli maps cost 1 on pure terms, so keep most terms pure".

**Necessary conditions (Proved).** Slicing $\bra T_{\rm in}B$ on the out-bond and contracting:
- (S-$\nu$) $p+m+w\ge\nu(T^{\otimes b})$, more precisely $T^{\otimes b}$ = ($p+w$ stabilizer rays) + ($m$ units);
- (S-$\chi$) $p+w+2m\ge\chi(T^{\otimes b})$;
- (F-$\nu$) $2p+w+m\ge\nu(T^{\otimes(b+1)})$, more precisely $T^{\otimes(b+1)}$ = ($2p$ stabilizer rays $Z$-pure on the last qubit) + ($w+m$ pair units);
- (F-$\chi$) $2(p+m+w)\ge\chi(T^{\otimes(b+1)})$.

Since $\lambda\ge p+m+w$, with equality iff $pm=0$, and $pm=0$ is either the uniform lift ($\lambda=m+w\ge\nu(T^{\otimes(b+1)})$) or pure ($\lambda=p+w\ge\chi(T^{\otimes b})$), a gain over both needs $pm\ge1$ and costs the "interaction" $\tfrac12(\sqrt{s^2+4pm}-s)$, $s=p+m$.

**Exclusion for $b\le6$ (Proved, using the known values).** Targets $3^{b/4}=1.32,1.73,2.28,3,3.95,5.20$.
- $b=1$: $\lambda<1.32$ forces $p+m+w=1$, $pm=0$; each of $(1,0,0),(0,0,1)$ violates S-$\chi$ ($1<2$), $(0,1,0)$ violates F-$\nu$ ($1<\nu(T^{\otimes2})=2$).
- $b=2,4$: Lemma 3.
- $b=3$: $\lambda<2.28$ forces $s'=p+m+w=2$, $pm=0$, $\lambda=2$: pure patterns violate S-$\chi$ ($2<3$), uniform ones F-$\nu$ ($2<\nu(T^{\otimes4})=3$).
- $b=5$: $\lambda<3.95$ forces $s'=3$; F-$\nu$ gives $3+p\ge\nu(T^{\otimes6})\ge5$, so $p\ge2$; S-$\chi$ gives $3+m\ge6$, so $m\ge3$; contradiction.
- $b=6$: $s'\ge\nu(T^{\otimes6})\ge5$ and $\lambda<5.20$ force $s'=5$; F-$\nu$: $5+p\ge6$, S-$\chi$: $5+m\ge6$, so $p,m\ge1$ and the interaction is $\ge(\sqrt8-2)/2=0.414>0.20$.

So the $(p,m,w)$ patterns, like Pauli pairs, cannot beat QPG with blocks $b\le6$ (see step 6: allowing projection-type terms opens exactly one candidate at $b=6$).

**Aside (Sketch; relies on the computer classification of $n=3$ in note.tex Sec. 5).** At $b=3$ the pattern $(1,1,0)$ ($\lambda=1+\sqrt2$, which would beat both $\nu(T^{\otimes4})=3$ and $\chi(T^{\otimes3})=3$ on the same block) needs $T^{\otimes3}$ = stabilizer + one unit. This is impossible: that would be a rank-3 decomposition containing a Pauli pair $t,\,Pt$, but every rank-3 decomposition of $T^{\otimes3}$ is {product state, GHZ-type, 1-uniform}, and a Pauli maps a product state to a product state; the GHZ term and the third term cannot be Pauli related either, since then $T^{\otimes3}-\alpha p$ ($p=\bigotimes_j(\ket0+\theta_j\ket1)$, $\theta_j\in\{\pm1,\pm i\}$) would vanish outside two antipodal pairs, i.e. $\omega^{\lvert x\rvert}=\alpha\prod_{j\in x}\theta_j$ on four points $\{y,\bar y,z,\bar z\}$; if $000$ is among them then $\alpha=1$ and $\prod_j\theta_j=\omega^3$, impossible; otherwise $y=e_i$, $z=e_j$ and $\alpha\theta_i=\omega$, $\alpha\theta_j\theta_k=i$ give $\theta_j\theta_k/\theta_i=\omega$, impossible. (By hand I also rebuilt one such decomposition: $T^{\otimes3}=\alpha(\ket0+i\ket1)^{\otimes3}+s+\gamma(\ket{000}+\ket{111})$ with $\alpha=-i(1+\omega)/2$, $s(x)=s_0\,i^{\lvert x\rvert}(-1)^{\binom{\lvert x\rvert}2}$, $s_0=-i(\omega-i\alpha)$, $\gamma=1-\alpha-s_0$; I checked all four weight classes, the $w=3$ class giving $\gamma$ again, so the GHZ term is a stabilizer state. It contains no pair, as predicted.)

### 2026-09-19, step 6: adding "singleton" terms — a candidate at $b=6$ that would beat QPG (conditional; Proved as a conditional)

**Correction to step 5.** The exclusion there covers the $(p,m,w)$ patterns only. There are two more $Z$-compatible kinds: **$d$-terms** $\ket\beta_{\rm in}\otimes s$ with $s$ mixed on out (the one-qubit map $\ket\beta\mapsto s$, $\ket{1-\beta}\mapsto0$: a projection-type map; seen only by $Z\beta$ and $O$ inputs, output $O$; contributes one stabilizer to each slice and one to $\bra TB$), and **$v$-terms** (mixed in, $Z$-pure out). With $D=d_0+d_1$, symmetric $v_0=v_1=v$, the lumped matrix is $\begin{pmatrix}p+w+2v&2p+2v\\ d+m&2d+w+m\end{pmatrix}$ and a short computation gives
$$
\lambda=s''+\tfrac12\Big(\sqrt{Y^2+4(p+v)(v+m)}-Y\Big),\qquad s''=p+D+v+w+m,\quad Y=p+D+m,
$$
(checked directly on the $3\times3$ unlumped matrices for the asymmetric splits $(d_0,d_1)=(1,2),(0,3),(3,0)$ in the case below: characteristic polynomial $(\lambda-1)(\lambda^2-5\lambda-1)$ or $\lambda(\lambda^2-5\lambda-1)$). Constraints: (S-$\nu$) $s''\ge\nu(T^{\otimes b})$; (S-$\chi$) $s''+v+m\ge\chi(T^{\otimes b})$; (F-$\nu$) $s''+p+v\ge\nu(T^{\otimes(b+1)})$; (F-$\chi$) $2p+D+2(2v+w+m)\ge\chi(T^{\otimes(b+1)})$.

Redoing the case analysis: $b=5$ still excluded ($s''=3$ forces $p=D=w=0$, $v+m=3$, $v\ge2$, $\lambda\ge5$). **At $b=6$ exactly one pattern survives:** $s''=5$, $(p+v)(v+m)\ge1$, and the interaction must be $<3^{3/2}-5=0.19615$; the only solution is
$$
(p,D,m,v,w)=(1,3,1,0,0),\qquad \lambda^2-5\lambda-1=0,\qquad \lambda=\tfrac{5+\sqrt{29}}2=5.19258<3^{3/2}=5.19615,
$$
rate $\log_2\lambda/6=0.396075$ versus QPG $0.396241$. All four constraints are tight: it needs $\nu(T^{\otimes6})=5$, $\chi(T^{\otimes6})=6$ (true), $\nu(T^{\otimes7})=6$ (true), $\chi(T^{\otimes7})\le7$. Neither open fact beats QPG on its own ($\log_25/5=0.46$, $\log_27/7=0.40$).

**Proposition 6 (Proved, conditional).** Suppose
$$
T^{\otimes7}=c_0\,a_0\otimes\ket0_q+c_1\,a_1\otimes\ket1_q+\sum_{j=1}^3e_js_j+e\,(t+\zeta Pt),\qquad\zeta\in\omega\{\pm1,\pm i\},
$$
with $a_\beta$ six-qubit stabilizer states, $s_j,t$ seven-qubit stabilizer states, $P$ a Pauli, and $s_j,t,Pt$ all mixed on the qubit $q$ (and, to be safe, $Pt\not\propto Z_qt$). Then $\alpha\le\log_2\frac{5+\sqrt{29}}2/6\approx0.39608$.

*Proof.* Put $B=\ket0_{\rm in}a_0\ket0_{\rm out}c_0+\ket1_{\rm in}a_1\ket1_{\rm out}c_1\omega^{-1}+\sum_j\ket{0}_{\rm in}s_je_j+e(\ket0t+\mu\ket1Pt)$ with $\omega\mu=\zeta$ (out $=q$); then $\bra T_{\rm in}B=T^{\otimes7}$ (up to the $\omega$ vs $\bar\omega$ convention of the contraction, absorbed in the coefficients and in $\mu$). Contracting $T^{\otimes n}=T^{\otimes(n-1)}\otimes T$ termwise: a $Z0$ input gives $1$ term of type $Z0$ and $3+1$ of type $O$; $Z1$ gives $1$ of type $Z1$ and $1$ of type $O$; an $O$ input (mixed, or $X/Y$-pure) gives $Z0,Z1$ and $4$ of type $O$ (the pair contracts to the single stabilizer state $t'\otimes t+\lambda\mu P't'\otimes Pt$). The transfer matrix has characteristic polynomial $(\lambda-1)(\lambda^2-5\lambda-1)$, so $\chi(T^{\otimes(n+6L)})=O(\lambda^L)$. $\square$

**Necessary conditions (Proved).** Slicing the hypothesis on $q$: $T^{\otimes6}=a_\gamma+\sum_j\bra\gamma s_j+(\bra\gamma t+\zeta\bra\gamma Pt)$, and $\bra\gamma Pt$ is a Pauli image of $\bra\gamma t$ (if $P$ is $X/Y$ on $q$, use the fibre lemma $\bra{1}t=\lambda P''\bra0t$), with ratio still in $\omega\{\pm1,\pm i\}$. So:
- **(R1)** $T^{\otimes6}$ has a rank-6 decomposition containing an odd-ratio Pauli pair (four stabilizer terms plus one pair). In particular $\nu(T^{\otimes6})=5$.
- **(R2)** $\chi(T^{\otimes7})=7$ realised by a lift of the weight-one slice $Q=Z_q$ with one killed term on each side, i.e. equation (lift) of note.tex with $p=6$ and a *stabilizer* residual, with the extra Pauli-pair condition.

Facts by hand towards (R1) (**Proved**): since $\chi(T^{\otimes5})=\chi(T^{\otimes6})=6$, no weight-one signed Pauli is cheap for rank 6 ($\Pi_{\pm Z_i},\Pi_{\pm X_i},\Pi_{\pm Y_i}$ all give $\chi(T^{\otimes5})=6$), so by the projection lemma **every term of every rank-6 decomposition of $T^{\otimes6}$ is 1-uniform**. The natural "GHZ pair" (agreement group = the even-weight $Z$ group, which does consist of 4-cheap Paulis: $Z_iZ_j$ gives stabilizer$\otimes T^{\otimes4}$, $Z^{\otimes4}$ gives $\mathrm{cat}_4$ or its odd part ($\chi=2$) $\otimes T^{\otimes2}$, $Z^{\otimes6}$ gives $\mathrm{cat}_6$) is excluded: then $t=\ket x+\epsilon\ket{\bar x}$, $Pt$ has the same support, so $t+\zeta Pt=\alpha\ket x+\beta\ket{\bar x}$ and $\Pi_{Z_1}$ leaves five terms for $\ket{x_1}\otimes T^{\otimes5}$, contradicting $\chi(T^{\otimes5})=6$. The weight-two signed projections of $T^{\otimes6}$ that give (stabilizer)$\otimes T^{\otimes4}$ (hence are 4-cheap) are exactly $Z_iZ_j$ (both signs) and the $-1$ eigenspaces of $X_iX_j$, $Y_iY_j$, $X_iY_j$; the others give (non-stabilizer qubit)$\otimes T^{\otimes4}$, whose rank I did not determine (I computed $T\otimes T$ in the product eigenbases: the $+1$ spaces carry amplitude ratio of modulus $\cot^2(\pi/8)$, the $-1$ spaces ratio $\pm1$; $Z_iX_j$, $Z_iY_j$ have moduli $\tan(\pi/8)$ and $\cot(\pi/8)$, never 1; the ratio test is exact because a 2-qubit vector supported on two points is stabilizer iff the ratio is in $\{\pm1,\pm i\}$). Whether a 5-dimensional agreement group of 4-cheap Paulis exists needs the weight-$\ge3$ cheap set: a computation.

Evidence against (**Heuristic**): note.tex reports that none of the stored rank-6 decompositions of $T^{\otimes6}$ contains an odd-ratio Pauli pair; I checked by hand that QPG's own rank-6 decomposition ($\mathrm{cat}_6$ plus its image under $S_1X_1$) contains none either ($\mathrm{GHZ}$ vs $S_1X_1\mathrm{GHZ}$ are Pauli related only with relative phase $\pm i$ between $\ket{0^6}$ and $\ket{1^6}$ images, $E_6$/$K_6$ vs $S_1X_1E_6=\sum_{\rm odd}i^{x_1}\ket x$ not at all).

### 2026-09-19, step 7: block $b=7$, what is left, and what would settle it

**$b=7$ ($(p,m,w)$ patterns, Proved as a list of necessary conditions).** Target $\lambda<3^{7/4}=6.8385$; $s'=p+m+w=6=\nu(T^{\otimes7})$ is forced, so the slice $T^{\otimes7}$ = ($p+w$ stabilizers) + ($m$ units) must be a $\nu$-optimal decomposition containing $p+w\ge1$ stabilizer singletons. F-$\chi$ ($12\ge\chi(T^{\otimes8})$) is automatic.

| $(p,m,w)$ | $\lambda$ | rate | needs $\chi(T^{\otimes7})\le$ | needs $\nu(T^{\otimes8})\le$ |
|---|---|---|---|---|
| $(1,1,4)$ | $5+\sqrt2=6.414$ | 0.3830 | 7 | 7 |
| $(1,2,3)$ | $6.562$ | 0.3877 | 8 | 7 |
| $(2,1,3)$ | $6.562$ | 0.3877 | 7 | 8 |
| $(1,3,2)$ | $4+\sqrt7=6.646$ | 0.3904 | (9, known) | 7 |
| $(3,1,2)$ | $6.646$ | 0.3904 | 7 | (9, known) |
| $(1,4,1)$, $(4,1,1)$ | $6.702$ | 0.3921 | 10 resp. 7 | 7 resp. 10 |
| $(1,5,0)$, $(5,1,0)$ | $3+\sqrt{14}=6.742$ | 0.3933 | 11 resp. 7 | 7 resp. 11 |
| $(2,2,2)$ | $4+2\sqrt2=6.828$ | 0.3959 | 8 | 8 |

None of the required facts beats QPG by itself ($\chi(T^{\otimes7})\le7$ or $\nu(T^{\otimes8})\le7$ give $\log_27/7=0.401$, the value $8$ gives $0.43$), so each row is a genuinely new route: the family mechanism converts a near miss into a beat. With projection-type terms ($D>0$) the list grows, but those rows also lower F-$\chi$ to $12-D$ and quickly require $\chi(T^{\otimes8})\le8$, which beats QPG on its own (dominated); e.g. $(p,D,m,w)=(1,3,2,0)$, $\lambda=3+\sqrt{11}=6.317$, needs $\chi(T^{\otimes7})\le8$, $\nu(T^{\otimes8})\le7$, $\chi(T^{\otimes8})\le9$ (not dominated: $9$ gives exactly $0.3962$). Rows with $v>0$ were not enumerated.

**Other leads of the route (status).**
- Parity / $Z^{\otimes n}$-eigenstate families, parity-controlled maps: dead (Corollary 1).
- Non-Pauli one-qubit maps alone: dead (Lemma 1); useful only mixed with Pauli pairs (steps 5–6).
- "Last-qubit slice of type (i)/(ii) vs (iii)": this *is* the bond-type bookkeeping; covered.
- CSS / graph / Lagrangian-type families: for a one-qubit bond only the bond type of each term matters, so they reduce to the above. For wide bonds ($w$ qubits) Lemma 1' kills computational-basis-pure families; the analogue of Lemma 3 (the "$Z$-compatible" bound) for wide bonds, and the symmetric-block families (18 symmetric rays on a $5$-block as bond types), are **not done**.
- $X/Y$-pure in-types in a one-qubit bond (non-$Z$-compatible $B$): Lemma 3 not proved there (**open gap**).

**Computations that would settle the concrete candidates** (not run, per the rules):
1. (R1) Does $T^{\otimes6}$ have a rank-6 decomposition containing an odd-ratio Pauli pair? Round-13 style: agreement subgroups of dimension 5 inside the 4-cheap set of $T^{\otimes6}$ (5-qubit picture), then a span test with four 1-uniform stabilizer singletons. NO kills the $b=6$ candidate.
2. (R2) The weight-one-slice lift of $T^{\otimes7}$ at rank 7 ($k=1$ killed per side, stabilizer residual) with a Pauli pair among the lifted terms: the fibre annealer of round 11 with $Q=Z_7$.
3. For $b=7$: whether $T^{\otimes7}$ has a 6-unit decomposition with a stabilizer singleton, and $\nu(T^{\otimes8})\le7$ / $\chi(T^{\otimes7})\le7$.

## Verdict

- **Proved.** One-qubit family lifts are contractions with a tensor $B$, and the family only matters through the *bond types* of the terms (pure or mixed on the bond qubit). (i) Non-Pauli one-qubit maps, parity-controlled maps on $Z^{\otimes n}$-eigenstate families, and more generally any $B$ whose terms are all pure on the in-bond (any bond width) or all $Z$-pure on the out-bond, give $\lambda\ge\chi(T^{\otimes b})$: never better than the product bound on the block. (ii) For every $Z$-compatible $B$ (which includes QPG's), $\lambda\ge\nu(T^{\otimes b})$, i.e. at most one qubit of block length is gained over Pauli pairs; this excludes $b=2,4$, and is tight for QPG.
- **Proved (new mechanism).** Mixing non-Pauli "classical" maps, projection-type maps and Pauli pairs gives the rate formula $\lambda=s''+\tfrac12(\sqrt{Y^2+4(p+v)(v+m)}-Y)$. On paper it can beat both the uniform lift and the product bound of the same block (no instance with $pm\ge1$ that beats both is realised yet; the first one, $b=3$, $(1,1,0)$, is impossible because $T^{\otimes3}$ is not a stabilizer plus a unit). Within the symmetric patterns nothing beats QPG for $b\le5$, and at $b=6$ exactly one pattern does.
- **Conditional (Proved implication; hypothesis open, Heuristic evidence against).** If $T^{\otimes7}$ = five stabilizer states + one odd-ratio Pauli pair, with a qubit on which two of the stabilizers are $\ket0$ and $\ket1$ and all the other terms are mixed, then $\alpha\le\log_2\frac{5+\sqrt{29}}2/6=0.39608<0.39624$. At $b=7$ several rows need only $\nu(T^{\otimes8})\le7$ or $\chi(T^{\otimes7})\le7$ (plus structure), down to rate $0.383$.
- Confidence: lemmas (i), (ii) and the rate formula are correct, 85%. The $b=6$ hypothesis holds, about 10% (the stored rank-6 decompositions of $T^{\otimes6}$ contain no such pair). That this route actually beats the exponent, about 5%. That it shows the gap between family lifts and Pauli pairs is at most one qubit (for $Z$-compatible one-qubit bonds), 85%.
