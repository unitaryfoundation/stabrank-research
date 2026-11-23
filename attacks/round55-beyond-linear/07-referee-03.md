# Referee 07: line 03 (superlinear adversary), round 55

Status: DONE. **S36553 Correct; S36551 Correct with fixes (NORM-BASED); S36552 Correct as a conjecture card; S36550 Correct with fixes, and its reading overclaims.** The halved carving is line 01's $r=2$ padding. Its coefficients are forced and the three terms collapse to the single state $X^wt$, so it never occurs in an optimal decomposition. It caps only arguments that use linear independence and not minimality. Nothing leaves the linear regime unconditionally. No cards written.

Referee of line 03. I did not write the line. Pure reasoning: no Bash, no numerics, nothing 2-adic. "Re-derived" means I redid the step myself.

## 0 Inputs read

- `00-brief.md`; `03-superlinear-adversary.md` in full; the four cards `cards-03/S36550`-`S36553` in full.
- Line 01: `01-unbounded-rate.md` in full; Statements of `cards-01/S36475`, `S36476`.
- R54: `03-adversary.md` §1.1-1.5 and hand-back (S35860, S35865, S35866, S35867 = $\chi(D^n_2)/n\to\infty$); `18-rate-one-adversary.md` status line; `20-referee-18.md` §1.1-1.2; card `cards-02/S35821` (Statement).
- R53: `13-giant-web-adversary.md` §1.1-1.4 (padding, lift S35655, flat dichotomy S35660).
- Ledger: [[S2303]], [[S4103]] (cards read in full).
- Not read: R54 `10-bounded-multiplicity.md` (S36090, S36091, S36092) and `12-past-three-quarters.md`. I re-derived directly every fact the line takes from them (the carving extension is a stabilizer state, Lemma 0, block reach), so nothing below depends on them.

## 1 Checks

### 1.1 S36551: Theorem 1.3 and Corollary 1.4 (priority 1; re-derived)

**Optimal implies independent (Correct).** If $\sum_u\beta_uu=0$ with $\beta_v\ne0$, substitute $v=-\sum_{u\ne v}(\beta_u/\beta_v)u$. This gives a decomposition with $\le K-1$ terms (merging only lowers the count).

**$G\ne0$ (Correct).** $G=\sum_{T_{\rm f}}c_uu$ is a combination of members of the independent set $T$ whose coefficient vector is nonzero ($c_t\ne0$), so $G\ne0$ as a vector. All of $T_{\rm f}$ is supported on $A_t$, so $G$ is a nonzero function on $A_t$. Maximality is used only to say that a term with $A_u\supseteq A_t$ meeting $Y$ has $A_u=A_t$. Without it, $\Phi_{A_t}$ in the sense of [[S35660]] would contain restrictions of larger terms, and their restricted sum can vanish without any dependence. That is exactly the alternative left open in round 53.

**Support count (Correct).** Terms outside $T_{\rm f}\cup T_{\rm p}$ vanish on $Y$, so $G=-\sum_{T_{\rm p}}c_uu$ on $Y$ and $\mathrm{supp}\,G\subseteq(A_t\setminus Y)\cup\bigcup_{T_{\rm p}}(A_u\cap A_t)$. The map $A_t\to\mathbb F_2^I$ is affine with surjective linear part (the $p$ functionals are independent on $V_t$), so its fibres all have size $2^{d_t-p}$ and $|A_t\setminus Y|=\binom p{\le r}2^{d_t-p}$. In affine coordinates on $A_t$ each $u\in T_{\rm f}$ is $\lambda_u i^{\ell_u}(-1)^{q_u}$, a full-support $\mathbb Z_4$-quadratic phase; affine changes of coordinates preserve this class (R53 §1.4). [[S2303]](2) applies with $s=|T_{\rm f}|$ and gives $|\mathrm{supp}\,G|\ge2^{d_t}/\mathcal B(|T_{\rm f}|)$. Rearranging gives the display. Clause (a): $T_{\rm p}=\emptyset$ gives $\mathcal B(|T_{\rm f}|)\ge2^p/\binom p{\le r}$, and $\mathcal B$ is increasing. If $Y=\emptyset$ ($p\le r$) everything is trivially true.

**Corollary 1.4(a) (Correct).** Block reach, re-derived. For $f=e_j\in\Lambda_1(B_2)$, $\langle f|_{B_2}$ sends $W_a\otimes W_b$ to $W_a$, and each term to $0$ unless $f\in\pi_{B_2}(A_u)$, so at least $\chi(W_a)=\lceil a/2\rceil$ terms contain $f$ in their $B_2$-projection ([[S0030]]). The $e_j$ are linearly, hence affinely, independent. So a flat of dimension $d^{B_2}_u$ contains at most $d^{B_2}_u+1$ of them, and $\sum_u(d^{B_2}_u+1)\ge b\lceil a/2\rceil\ge ab/2$. Some $u$ has $d_u\ge d^{B_2}_u\ge ab/(2K)-1$, so the same holds for a maximal $t$. $A_t\hookrightarrow\pi_{B_1}(A_t)\times\pi_{B_2}(A_t)$ gives $\max_Bd^B_t\ge d_t/2$. The target vanishes where $|x_{I_B}|\ge2$, $r=1$, $\binom p{\le1}=p+1\le a+b+1$, which gives the display. For $a=b=m$: if $K\le m^{4/3}$ the right side is $\ge m^2/(8K)$ for large $m$, so $K^{3/2}\log^{1/2}K\gtrsim m^2$, i.e. $K\ge c\,m^{4/3}/\log^{1/3}m$.

**Corollary 1.4(b) (Correct).** $\frac12(I-Z_{B_1})$ keeps the points with $|x_{B_1}|$ odd. On $\Lambda_2$ that means $|x_{B_1}|=|x_{B_2}|=1$, so $\delta_{n,2}\mapsto W_{B_1}\otimes W_{B_2}$. A term goes to $0$ or to a stabilizer state on $A_u\cap\{|x_{B_1}|\text{ odd}\}$, of dimension $\le d_u$. Block reach needs no merging and no independence, so some $u\in T$ has $d_u\ge\lfloor n/2\rfloor\lceil n/2\rceil/(2K)-1\ge(n^2-1)/(8K)-1$. With $I$ an information set ($p=d_t$, $r=2$): $\delta_{n,2}=0$ where $|x_I|\ge3$, and $\binom d{\le2}=1+d+\binom d2\le(d+1)^2$. The exponent is as in (a). The projection step is [[S0320]] and should be cited.

**What is new (answer to the brief).** The inequality of Theorem 1.3 is [[S4103]](3)(b), with the zero set $Y$ in place of $A\setminus\Lambda_k$. Equivalently, it is [[S35660]](i) at $W=A_t$. Its "face-full" special case is the last sentence of S4103(3)(b): no other flat meets $A\setminus\Lambda_k$ there, and here none meets $Y\subseteq A_t\setminus\Lambda_2$ (slightly weaker). Both older cards *assume* $g_A\not\equiv0$. [[S35866]] made the same observation as line 03 for sector-full terms ("a zero sub-sum of full terms is padding and can be deleted"). The new content is therefore: (1) at a locally maximal term of an independent decomposition, $g_A\ne0$ is automatic (one line); (2) combining this with block reach gives the size bound $K\ge c\,m^{4/3}/\log^{1/3}m$ (resp. $c\,n^{4/3}/\log^{1/3}n$) for the class. As far as I can see, (2) is not on record, but it is elementary given S4103 and block reach. The card's "extends S4103(3)(b) and S35866" is fair. "What independence adds" should say plainly that the nonvanishing is the only new step.

**Which class, and is it a real restriction.** Covered: linearly independent (in particular optimal) decompositions with a term $t$ of maximal dimension, a block $B$ with $d^B_t\ge d_t/2$ and some $I_B$, such that every term meeting $A_t\cap\{|x_{I_B}|\ge2\}$ has support exactly $A_t$. Any maximal $t$ and any $I_B$ will do. The restriction is real and strong: one cleaner with a different support (a cut, a carving half, a staircase piece) takes $t$ out of the class. It is also not robust under independent padding. Splitting one $T_{\rm f}$-term as $u=u\mathbf 1_{\{h=0\}}+u\mathbf 1_{\{h=1\}}$ costs one term, keeps independence in general, and destroys face-fullness. In optimal decompositions that escape is closed (equal coefficients merge back), so the class is meaningful there. Read contrapositively, the corollary says: an optimal decomposition with $K=o(m^{4/3}/\log^{1/3}m)$ has, at every maximal term, a cleaner of different support meeting $Y$. That is a weak structural statement. **Nothing here leaves the linear regime unconditionally.**

**Partial form (Correct, but weaker than the Reading suggests).** "The partial cleaners cover a $\mathcal B(K)^{-1}$-fraction" is true up to the subtracted term $\binom p{\le r}2^{-p}$. A single cleaner of codimension $1$ already covers half of $A_t$, so the partial form constrains only cleaners of codimension $\gtrsim\sqrt{K\log K}$. The comparison with [[S36372]] should say this.

**Verdict S36551: Correct with fixes** (novelty sentence, partial-form sentence, cite [[S0320]] in (c); NORM-BASED is marked in the title and tags).

### 1.2 S36550: Proposition 1.1 (priority 2; re-derived)

Conventions: $(X^vf)(x)=f(x+v)$ and $(Z^zf)(x)=(-1)^{z\cdot x}f(x)$.

**(i) (Correct).** $u=t+X^wt$. Since $w\notin V_t$, the cosets $A_t$ and $A_t+w$ are disjoint, so $u=t$ on $A_t$ and $u(x+w)=t(x)$. Pick $z'\in V_t^\perp$ with $z'\cdot w=1$. Then $\pm Z^{z'}\in S_t$ anticommutes with $X^w$, and $X^w\notin\pm S_t$, so $\frac12(I+X^w)t$ is a stabilizer state. In coordinates $A'\cong A_t\times\mathbb F_2$ it is $t$ extended constantly. $h$ is affine on $A_t$ and non-constant, because $x_{k_1}+x_{k_2}+x_{k_3}$ is a nonzero combination of functionals independent on $V_t$. $\tilde h(x+\epsilon w)=h(x)$ is affine on $A'$. So $\{\tilde h=j\}$ is a hyperplane of $A'$ and $u_j$ is a stabilizer state of dimension $d$. $A'\subseteq\Omega$ since $w\in V_\Omega$. For $W_a\otimes W_b$: $A_t\subsetneq\Omega$ forces $V_t\subsetneq V_\Omega$, so $w$ exists.

**(ii), (iii) (Correct).** On $(A_t+w)\cap\{\tilde h=0\}$ only $u_0$ is nonzero, and this set is nonempty; similarly for $u_1$, and then $t$. $u_0+u_1=u=t+X^wt$.

**(iv) (Correct).** On $V_t\cap\ker x_k\cap\ker x_l$ the linear part of $h$ is nonzero. Otherwise $e^*_{k_1}+e^*_{k_2}+e^*_{k_3}$ would lie in $\mathrm{span}(e^*_k,e^*_l)$ inside the independent family $\{e^*_i|_{V_t}\}_{i\in I_B}$, which is impossible for a sum of three distinct members. So both halves of $W_{kl}$ are nonempty. On $W_{kl}\cap\{h=1-j\}$ we have $u_j=0\ne t$. Within the configuration every face is cancelled ($t-u_0-u_1=0$ on $A_t$) and none by a single partner.

**(v), the $Z$-part (Correct).** For $Q=\omega X^vZ^z\in S_t$, $v\in V_t$, and $y\in A_t$: $(Qu)(y)=\omega(-1)^{z\cdot(y+v)}t(y+v)=(Qt)(y)=u(y)$. Also $(Qu)(y+w)=\omega(-1)^{z\cdot(y+w+v)}u(y+v+w)=(-1)^{z\cdot w}(Qt)(y)=(-1)^{z\cdot w}u(y+w)$. So $Qu=u$ iff $z\cdot w=0$; otherwise $Qu=t-X^wt$. The X-parts of $S_t$ are exactly $V_t$, and multiplying by $\pm Z^{z'}$ toggles $z\cdot w$ inside $S_t$ (abelian, Hermitian elements). If $\bar h(v)=0$, translation by $v$ preserves $\{\tilde h=j\}$, so $Qu_j=(Qu)\mathbf 1_{\{\tilde h=j\}}=u_j$. $\pi_{I_B}(V_t\cap\ker\bar h)=\{y:y_{k_1}+y_{k_2}+y_{k_3}=0\}$ contains $e_{k_1}+e_{k_2}$. So $Q$ has two $X$-ones in $B$ and fixes all three states. "No Pauli has more than three" is trivial (three states). Rate exactly $\frac32$ inside the configuration: Correct.

**(vi) (Correct).** $F_{u_j}=A_t\cap\{h=j\}$, $u_j/t\equiv1$ there, $V_{u_j}=(V_t\cap\ker\bar h)\oplus\langle w\rangle$, $V_t+V_{u_j}=V_t\oplus\langle w\rangle$. So $\iota=d-1$, $\sigma=e=\mathrm{cd}=1$, $\delta=0$.

### 1.3 Corollary 1.2 against line 01 (priority 2)

**The halved carving is a padding with $r=2$ in line 01's sense.** $P=\{u_0,u_1\}\subseteq R$ with $c_tt+c_0u_0+c_1u_1\equiv0$ on $A_t$ for $c_0=c_1=-c_t$. $F_{u_0},F_{u_1}$ are complementary hyperplanes of $A_t$ with $e=1$ each. This is the first sub-case of [[S36474]](b) (line 01, Proposition 6(b)).

**It never sits in an optimal decomposition as the cleaning data of $t$ (re-derived).** Let $T$ be any decomposition in which the terms meeting $Y_t$ are exactly $u_0,u_1$. On $W_{kl}\cap\{h=j\}\ne\emptyset$ (by (iv)) the vanishing gives $c_t+c_j=0$. So the coefficients are forced equal to $-c_t$, and $c_tt+c_0u_0+c_1u_1=-c_tX^wt$. Replacing the three terms by the single state $X^wt$ gives a decomposition with $\le|T|-2$ terms. More generally, whenever $\{u_0,u_1\}$ is a padding of $t$ inside a larger $R$, the same replacement applies. If $c_0\ne c_1$ the pair is not a padding, more cleaners are needed, and "two cleaners" is lost. Optimality excludes the configuration; even the 3-for-1 exchange test excludes it.

**No contradiction between the lines, but Corollary 1.2 overclaims.** Line 03 works with linearly independent configurations, line 01 with optimal ones. Corollary 1.2 is true as written, because its list of "cleaning data" contains independence but not minimality. Its readings are not:
- "escape 1 is false as a local statement";
- "aligned G1 at a maximal term certifies rate $\frac32$ and nothing more";
- the card title "cleaning data of one top term never certify rate above $\frac32$".

A local certificate may use the exchange condition $\chi(\sum_{u\in S}c_uu)=|S|$ for $S\subseteq\{t\}\cup R$. That condition reads only $t$, $R$ and their coefficients, it holds in every optimal decomposition, and the halved carving fails it ($\chi=1<3$). For optimal decompositions, line 01 (Corollary 5 with Proposition 6(b)) certifies rate $\ge2$ at a maximal term whose cleaners all have deficiency $\le\delta_0$, once $p-1\ge27(\log_2K+\delta_0+2)$. I re-derived 6(b) at $r=2$ (both sub-cases). Corollary 5 I did not referee. The correct reading: **the halved carving caps local arguments that use only independence at rate $\frac32$; against optimal decompositions it is void, and the live local cap is line 01's padding with $r\ge3$ (rate $\frac{r+1}2\ge2$).**

**Aside for line 01's referee (not my line).** In [[S36474]](d) with $\phi_2=\phi_3=1$ the overhang is $h=-\mathbf 1_{\{y=(1,0)\}}-\mathbf 1_{\{y_2=1,\,y_1+z_1=1\}}$, two states, re-derived pointwise over the four values of $(z_1,z_2)$. So that instance trades 4 terms for 2 and is not optimal either. For generic $\phi_2,\phi_3$ the overhang does not visibly merge, and "OPEN" stands. The general bound $\chi(h)\le\sum e$ is only an upper bound.

### 1.4 Carving chains, 1.3(d) (re-derived, Correct)

$t_{i-1}=u^{(i)}_0+u^{(i)}_1-t_i$ telescopes to the stated identity, and all $2k+1$ terms have dimension $d_t$. Take $Q\in S_t$ with $X$-part $v$ and $Z$-part $z$. It fixes $t_i=(\text{twist})\,X^{w_1+\dots+w_i}t$ iff $z\cdot(w_1+\dots+w_i)=0$ and each twist $\ell_j$ has $\ell_j(v)=0$ (use $QX^s=(-1)^{z\cdot s}X^sQ$ and $QZ^\lambda=(-1)^{\lambda\cdot v}Z^\lambda Q$). It preserves the halves iff $\bar h_i(v)=0$. The map $V_t^\perp\to\mathbb F_2^k$, $z'\mapsto(z'\cdot w_i)_i$, is onto because the $w_i$ are independent mod $V_t$, so the $Z$-parts can be fixed. The admissible $v$ form a subspace of codimension $\le2k$ in $V_t$. Its image in $\mathbb F_2^{I_B}$ has dimension $\ge p-2k\ge2$, hence a weight-$\ge2$ vector (Lemma 0). Rate $\frac{2k+1}2$: Correct. Remark: such a chain, as the full cleaning data, is again non-optimal (the $2k+1$ terms sum to $\pm t_k$).

### 1.5 S36553: Proposition 2.1 (priority 3; re-derived, constants checked)

[[S35821]] gives $|T|\ge|T_{Q,\lambda}|+\gamma(a,b-2)$ for either eigenvalue $\lambda$, so replacing $Q$ by $-Q$ is not even needed. Base: $\min(a,b)\le E$ makes the bound $\le0$. Since $E\ge4\kappa\ge4$, every inductive case has $a,b\ge5$, so the move never reaches $W_0$.

Case (i). $K\ge k+\gamma(a',b')\ge k+\kappa(\min(a,b)-2-E)=\kappa(\min-E)+(k-2\kappa)$. Here $k=\lceil2\kappa\rceil+1>2\kappa$. Removing two coordinates from the block chosen by $t$ lowers $\min$ by at most $2$ whichever block it is. Correct.

Case (ii). The hypotheses of LC$_2$ hold for an optimal $T$: it is independent, has nonzero coefficients, $t$ is of maximal dimension, $g=W_a\otimes W_b$ vanishes where $|x_B|\ge2$, and no block-$B$ Pauli has $k$ terms in an eigenspace. So $K\ge f_k(p)$. If $K<\kappa\min$, then $p\ge\frac{ab}{4K}-\frac12>\frac{\max(a,b)}{4\kappa}-\frac12>\frac E{4\kappa}-\frac12=p_1+\frac12$. Then $K\ge f_k(p)\ge4\kappa^2(p+1)>\kappa\max\ge\kappa\min>K$, a contradiction. Correct. Transfer: $\chi(D^{2m}_2)\ge\gamma(m,m)$ ([[S0320]]), and $\langle0|$ on one qubit gives $\chi(D^{n+1}_2)\ge\chi(D^n_2)$. The conclusion is [[S35867]] ($\chi(D^n_2)/n\to\infty$, R54 `03` hand-back item 8). `uses` contains no open card; LC$_2$ sits in `assumes`.

Polynomial clause (SKETCH, outside the Statement; plausible). With $f_k(p)\ge cp^{1+\epsilon}k^{-A}$ one gets $p_1\approx\kappa^{(2+A)/\epsilon}$ and $E\approx\kappa^{1+(2+A)/\epsilon}$. $\kappa=m^\eta$ with $\eta<\epsilon/(\epsilon+2+A)$ keeps $E\le m/2$, and the induction runs for fixed $\kappa$. **Verdict S36553: Correct.**

### 1.6 S36552: LC$_2$ (priority 3)

**Well posed (yes).** Independence and $c_u\ne0$ force $g\ne0$. A single term cannot be $g$ with $p\ge2$, because a flat inside $\{|x_B|\le1\}$ projects to a flat of weight-$\le1$ points, which has dimension $\le1$ (four points of a 2-flat sum to $0$). The rate hypothesis is invariant under diagonal Cliffords and under CNOTs from $B$ to the other qubits: both preserve $X$-parts on $B$, the $B$-projections and the vanishing set. So the layer-1 reading ($g$ supported on $\{|x_B|\le1\}$, terms living on $B$) is canonical.

**Not a restatement (agree).** LC$_2$ already for $g=W_2\otimes W_b$ (rank $\lceil b/2\rceil$) is a layer-1 statement about rate-bounded decompositions of $W_b$ with a giant term. No lower bound on $\gamma$ or $\chi(D^n_2)$ implies it.

**Not refuted by the listed mechanisms (re-derived where marked).**
- Halved carving: $g=-X^wt$ has pair faces, so it is not an LC$_2$ configuration.
- Open carving chains end in an uncleaned translate. *Closed chains* ($w_1+\dots+w_k\in V_t$, so $t_k$ is a twist of $t$ on $A_t$) are excluded. On each intermediate coset the four half-indicators must cancel on the pair region, which forces the telescoping coefficients. On $A_t$ one is left with $\alpha t+\beta t_k$, where $t_k/t$ is a non-constant linear phase. Vanishing on $Y$ forces $\alpha=\beta=0$, i.e. a linear dependence (re-derived).
- Chains of length $\ge(k-1)/2$, staircases (rate $\frac{p-1}2$) and single cut partners (rate $\Theta(p)$, line 01 Proposition 2) all violate the rate hypothesis.
- Full cleaners are superlinear by S36551.
- Diagonal-Clifford twists do not change rates.
- Webs of pure flat indicators are aligned (deficiency $0$). Rate-boundedness gives $\dim\bigcap_{i\in S}V_{P_i}\le1$ for every $k$-set $S$ of pieces $P_i=F_i\cap A_t$. Hence all pieces except the $k-1$ largest have codimension $\ge(d-1)/k$ in $A_t$. If $j$ proper subflats do not cover a $d$-flat, the uncovered set has $\ge2^{d-j}$ points. (Re-derived by induction: take $u$ uncovered and a hyperplane $H\supseteq P_j$ missing $u$, then recurse on $H^c$.) So for $p-k\ge\log_2(p+1)$ (then $|A_t\setminus Y|\le2^{d-k}$), either the $k-1$ largest pieces cover all of $A_t$ (padding type; LC$_2$ must still clean the overhangs), or $\ge2^{(d-1)/k-k}$ further pieces are needed. This is the $\delta_0=0$ case of line 01's Corollary 5, and it does not refute LC$_2$.

So a counterexample needs phased (unaligned) pieces, or paddings whose overhangs are cleaned cheaply: the same gaps as line 01's UC and NP. Paddings with $r\ge3$ are not excluded by independence, but LC$_2$ makes their overhangs part of the problem. I found no counterexample.

**Relation to line 01 (S36475 UC, S36476 NP, S36477).** Neither implies the other.
- LC$_2$ does not give NP: NP is about profile-minimal optimal decompositions, and a padding with $r+1<k$ is not forbidden by LC$_2$.
- LC$_2$ does not give UC: UC is a residual statement on one flat $C$, with no global vanishing and no rate hypothesis.
- UC+NP do not give LC$_2$: NP speaks only of optimal decompositions of $W_a\otimes W_b$.

One implication does hold (SKETCH, conditional on line 01's Theorem 4 = [[S36473]], which I did not referee). UC implies LC$_2$ for configurations in which $t$ has no padding by $\le k-1$ cleaners, with $f_k(p)=\nu(\lfloor(p-1)/3^k\rfloor)$. Proof: in Theorem 4 with this $k$,
- (A) is a block Pauli fixing $k+1$ terms, against the rate hypothesis;
- (B) is excluded by assumption;
- (C) meets UC's hypotheses on $C$, with $I=I_B$, $\dim\pi_{I_B}(V_C)\ge\frac p2+1\ge G_k$ and invariance $\le\dim C-G_k$, so $|T|>\nu(G_k)$.

So **LC$_2$ = UC + "paddings of top terms are paid for downstream"**, while line 01 splits off the padding part as NP for optimal decompositions. Recommendation: **do not merge**. Keep both routes and cross-reference them: add S36474-S36477 to S36552 `related`, and S36552 to S36477 `related`. A weaker form that still feeds S36553 verbatim (only optimal $T$ is used there) is LC$_2^{\rm opt}$: the same statement with "$T$ is an optimal decomposition of $g$" in place of "linearly independent". It is more likely true, kills the independent-only paddings (halved carving, closed chains) outright, and is still not a restatement (the case $W_2\otimes W_b$ again). Not carded; the coordinator's choice.

**Verdict S36552: Correct as a conjecture card**, with fixes to its Description (1.8 below).

### 1.7 Uncarded small facts (priority 4)

**(b) Sieve-junk-free flats (Correct).**
- Both identities hold: $\frac12(\mathbf 1_A-S^{\otimes n}\mathbf 1_A)=\mathbf 1_{M^{(2)}}\mathbf 1_A$, and on even $x$, $i^{|x|}=(-1)^{|x|/2}=(-1)^{\binom{|x|}2}=(-1)^{e_2(x)}$.
- $Z=A\cap M^{(2)}$ is the support of the degree-$\le2$ polynomial $e_2|_A$. So $Z$ is empty, all of $A$, or of size $\ge2^{D-2}$.
- $Z=A$ means $A\subseteq\Lambda_2$, and then $|A|\le4$ (re-derived). An affine plane inside $\Lambda_2$ is a 4-cycle of edges. In a 3-flat any three points would form a path, so the flat lies in $\{e,f\}$ plus the four edges joining a disjoint pair $e,f$, which is at most 6 points.
- Otherwise $2^{D-2}\le|A\cap\Lambda_2|\le\binom D{\le2}$ by the information-set map. This gives $D\le6$ ($16\le22$; $32>29$ at $D=7$), hence $\le22$ points.
- The count $\binom n2/22$ holds (in fact $2\binom n2/22$ terms, two per flat).

**(c) Staircase (Correct with fix).** The faces $W_{kl}$ with $p\in\{k,l\}$ *do* have a single partner. $F'_p=\{z_p=1\}\supseteq W_{kp}$, so $t-\mathbf 1_{F'_p}\equiv0$ on $W_{kp}$, a cut partner serving the star at $p$, as line 01's Lemma 1 predicts. "No face has a single partner" holds only for the faces with $p\notin\{k,l\}$. $X^{e_1+e_2}$ fixes $t$ and the $p-2$ pieces $F'_j$ with $j\ge3$: $p-1$ terms, rate $\frac{p-1}2$ (not $\frac p2$). The conclusion "G1 is compatible with huge rate" stands.

**(d) Chains:** Correct (1.4). **(e) Remarks (Correct with fix):** "$W_a\otimes W_b$ is fixed by no Pauli with nonzero $X$-part" needs $a,b\ge3$, since $W_2$ is fixed by $X\otimes X$. "Projecting by an abelian Pauli group cannot merge terms beyond the odd projection" is stated without proof; it is a remark, not a claim. **(a)** is a pointer to [[S35865]]/[[S35540]], no new claim.

### 1.8 Cards against the file

- **S36550.** Statement (i)-(v) = Proposition 1.1(i)-(v) with (ii) shortened. True. `uses` [S0001, S0316, S36090]: no open card ([[S36090]] is a round-54 card, adopt first). The title and Description carry the overclaim of 1.3 ("never certify rate above $\frac32$", "aligned G1 certifies exactly rate $\frac32$"). They must be qualified to linearly independent configurations and must say that the configuration is an $r=2$ padding, excluded from optimal decompositions ([[S36474]](b)). The proof sketch's (v) is right.
- **S36551.** Statement = Theorem 1.3 + Corollary 1.4. True. NORM-BASED is in the title and tags; `uses` [S0001, S0004, S0030, S2303]; add [[S0320]] for (c). Description: novelty and partial-form sentences per 1.1.
- **S36552.** Statement = the file's LC$_2$. `kind: conjecture`, `status: stated`, `uses` [S0001] only. Description: "Possible overlap with line 01: coordinator to merge" should be replaced by the relation of 1.6. Add [[S36474]]-[[S36477]] to `related`. The special-case sentence "If every term meeting the pair faces of $t$ contains $A_t$, it holds with $f(p)\ge cp^2/\log p$" is right, but it means "then $|T|\ge cp^2/\log p$ without the rate hypothesis".
- **S36553.** Statement = Proposition 2.1 plus the two consequences. `assumes` [S36552], `concludes` [S35867], `uses` closed cards only. The polynomial clause is SKETCH and outside the Statement. Honest.
- **Labels in the file.** PROVED items are proved in the file, except Corollary 1.2's *interpretation* (see 1.3). The status line's "escape 1 ... false as a local statement" and hand-back item 2 ("no statement about the cleaning data of one top term (G1 included) certifies rate $>\frac32$") need the qualifier "using linear independence only". Hand-back item 3's "Beyond linear for a named class" is accurate. **Nothing in line 03 leaves the linear regime unconditionally**; the file says so.

## 2 Verdicts per card

| card | verdict | one-line reason |
|---|---|---|
| S36550 (halved carving) | **Correct with fixes** | (i)-(vi) re-derived, including $z\cdot w=0$ and every face G1. The barrier holds only against arguments that use independence alone: the configuration is an $r=2$ padding, with coefficients forced and three terms collapsing to $X^wt$, so it is never in an optimal decomposition. Title and Description overclaim. |
| S36551 (face-full, NORM-BASED) | **Correct with fixes** | $G\ne0$ from independence plus local maximality; [[S2303]](2), block reach and both exponents re-derived. New: the automatic nonvanishing and the $m^{4/3}/\log^{1/3}m$ class bound; the inequality itself is [[S4103]](3)(b)/[[S35660]](i). The class is narrow (one partial cleaner escapes). |
| S36552 (LC$_2$) | **Correct as a conjecture card**, Description fixes | Well posed; not a restatement (contains a layer-1 question); survives padding, carving chains (open and closed), cuts, staircases, flat webs and twists. Not equivalent to line 01's UC+NP; UC implies the padding-free part (SKETCH via [[S36473]]). |
| S36553 (LC$_2\Rightarrow$ S35867) | **Correct** | Induction, block choice, the drop of $\min$ by $\le2$, $k>2\kappa$, and $p>p_1+\frac12$ re-derived; transfer by [[S0320]] and monotonicity. |

Uncarded: 1.3(b) Correct; 1.3(c) Correct with fix (the star at $p$ has a single partner; rate $\frac{p-1}2$); 1.3(d) Correct; 1.3(e) needs $a,b\ge3$.

**Do lines 01 and 03 contradict each other?** No. Line 03's barrier lives in independent configurations; line 01's Proposition 6(b) excludes it from optimal ones. They do disagree on readings: line 03's "aligned G1 certifies rate $\frac32$ and nothing more" against line 01's Corollary 5 (rate $\to\infty$ unless padded, $r\ge3$ in optimal decompositions). Line 01 is right for optimal decompositions, modulo its own referee.

## 3 Fixes

1. **S36550 title** (not the Statement): replace "so cleaning data of one top term never certify rate above 3/2" by "so arguments using only linear independence of the cleaning data certify at most rate 3/2; the configuration is an r=2 padding and never occurs in an optimal decomposition (S36474(b))".
2. **S36550 Description and file 1.1/Corollary 1.2/status/hand-back item 2.** Add the qualifier "using linear independence only (not minimality)". Add: with $R=\{u_0,u_1\}$ the coefficients are forced to $-c_t$, and the three terms equal $-c_tX^wt$. State that against optimal decompositions the live local cap is line 01's padding with $r\ge3$ (rate $\ge2$). Add [[S36474]] to `related`.
3. **S36551 Description.** Say plainly that the inequality is [[S4103]](3)(b) at $A=A_t$ with $Y$ for $A\setminus\Lambda_k$ (= [[S35660]](i) at $W=A_t$), and that the new steps are the automatic $g_A\ne0$ and the block-reach corollary. The partial form gives a $(\mathcal B(|T_{\rm f}|)^{-1}-\binom p{\le r}2^{-p})$-fraction, met by one codimension-1 cleaner. Add [[S0320]] to `uses` for (c).
4. **S36552 Description.** Replace "coordinator to merge" by: no implication either way with [[S36475]]+[[S36476]]; UC implies LC$_2$ for top terms without padding by $<k$ cleaners, with $f_k(p)=\nu(\lfloor(p-1)/3^k\rfloor)$ (SKETCH, via [[S36473]]); do not merge. Add [[S36474]]-[[S36477]] to `related`. Optional: record LC$_2^{\rm opt}$ (optimal $T$ in place of independent), which suffices for [[S36553]] verbatim.
5. **File 1.3(c), (e).** (c): faces $W_{kp}$ are served by the cut $\mathbf 1_{F'_p}$; rate $\frac{p-1}2$. (e): $a,b\ge3$.
6. **For line 01's referee (aside).** The instance $\phi_2=\phi_3=1$ of [[S36474]](d) has overhang rank $2<4$, so it is not optimal. Only generic $\phi$'s keep "OPEN".

No corrected or new cards are needed: every Statement is true as written, and all fixes are to titles, Descriptions, `uses`/`related` and the route file. I wrote no cards; `cards-07/` is empty.

## Hand-back

Referee 07 of line 03 (`07-referee-03.md`). No cards written (ids S36690-S36719 unused).
- S36550 **Correct with fixes**. Proposition 1.1 (i)-(vi) re-derived, including $z\cdot w=0$, all faces G1 and rate $\frac32$; chains have rate $\frac{2k+1}2$. But the halved carving is line 01's $r=2$ padding. Its coefficients are forced, $t-u_0-u_1=-X^wt$ collapses three terms to one, so it never occurs in an optimal decomposition. The barrier caps only arguments using independence alone, and the title and Description must say so. No contradiction with line 01: different hypotheses.
- S36551 **Correct with fixes** (NORM-BASED). $G\ne0$ from independence plus local maximality; the $m^{4/3}/\log^{1/3}m$ and $n^{4/3}/\log^{1/3}n$ class bounds re-derived. The inequality is S4103(3)(b)/S35660(i); new are the automatic nonvanishing and the block-reach size bound. Face-full is a real but narrow class: one partial cleaner escapes it.
- S36552 **Correct as conjecture**. Well posed, not a restatement, unrefuted by all listed mechanisms (closed carving chains are dependent, re-derived). Not equivalent to UC+NP; UC implies its padding-free part (SKETCH). Keep both, cross-reference.
- S36553 **Correct**; constants re-derived.
- Small facts: (b), (d) Correct; (c) the star at $p$ has a single partner, rate $\frac{p-1}2$; (e) needs $a,b\ge3$.
- Nothing leaves the linear regime unconditionally.
