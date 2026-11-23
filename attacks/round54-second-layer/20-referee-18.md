# Round 54, line 20: referee of line 18 (`18-rate-one-adversary.md`)

Status: DONE. **S36370, S36372, S36374 Correct; S36371 Correct with fixes** (its title overclaims, and two points of the Statement need clarifying); **S36373, S36375 Correct as conjecture cards**, with fixes to their Descriptions. All the author's priority checks pass: Theorem 2(i) (S36091 at $k=2$, $e\le\sigma$, the projection to $\mathbb F_2^{I_B}$), Theorem 2(ii) ($|Y_t|\ge\frac{15}{16}2^{d_t}$, level-set density $\le\frac34$) and Proposition 4 (the drops are $3,3,\frac52,3$; the threshold $E_3$; $p>\frac{a-6}{10}$). **One PROVED claim is false** (route file only, not in a card): 1.5(a), "rate-tight decompositions exist, but only without high-dimensional terms". A giant term plus the point states of its support is a rate-tight decomposition of $W_a\otimes W_b$ whose term has any dimension (it has exponential size). As worded, the Status line, Section 2(1) and hand-back item 1 are false too. The obstruction is the size of the decomposition, not the dimension of its terms. I found no counterexample to LC, and I wrote no new cards.

Referee of line 18. I did not write the work I checked. Pure reasoning: no Bash, no numerics, nothing 2-adic. "Re-derived" means I redid the step myself.

## 0 Inputs read

- `00-brief.md`, `00-brief-wave3.md`; `18-rate-one-adversary.md` in full; the six cards `cards-18/S36370`-`S36375`.
- `12-past-three-quarters.md` in full (Lemma 0, Theorem 1 = S36170, Theorem 2 = S36171, Proposition 3 = S36172, Proposition 4 = S36173); `16-referee-10.md` in full (S36091 refereed there).
- Cards `cards-10/S36091`, `cards-10/S36092`, `cards-12/S36172`, `cards-06/S35970`; ledger [[S2303]], [[S4440]].
- INDEX rows S0301-S0348 (incl. [[S0316]], [[S0318]], [[S0320]], [[S0338]], [[S0339]]), [[S1125]], S4420-S4464 (incl. [[S4456]]) and [[S33171]], [[S33193]]; from `03-adversary.md`, the Status line, Section 2 and the hand-back (for S35863 = QJ, S35866, S35867 = $\chi(D^n_2)/n\to\infty$).
- Not read: the card `cards-12/S36171` (its proof is in file 12, which I read); `09-referee-03.md`, so the deficiency claim for "block webs" in 1.5(c) is unchecked; [[S34250]], which I take as refereed (files 12 and 16).

## 1 Checks

### 1.1 S36370: Lemma 1, the half lemma (re-derived, Correct)

Elements of $H$ are commuting Hermitian Paulis with $Q^2=I$, so $H$ is elementary abelian and has $2^{\mathrm{rank}H}$ characters. $N_s$ is a subgroup and $\lambda_s(Q)\in\{\pm1\}$ ($Qs=\lambda_s(Q)s$) is a character of it. The term $s$ lies in $T_{H,\varepsilon}$ iff some $Q\in N_s$ has $\lambda_s(Q)=-\varepsilon(Q)$; for $Q\notin N_s$ the condition $Qs=-\varepsilon(Q)s$ cannot hold. So $s$ survives iff $\varepsilon|_{N_s}=\lambda_s$, and exactly $|H/N_s|$ characters of $H$ extend $\lambda_s$. Averaging gives $\sum_s(1-2^{-\mathrm{rank}N_s})$, and each $s$ with $N_s\ne\{I\}$ contributes at least $\frac12$. The two consequences follow (an average at most $|P|$ in one direction, some $\varepsilon$ above $|P|$ in the other). The hypothesis on $P$ is not used; it only makes the moves admissible for [[S36172]]. Hand check: the pair decomposition at $Q=X_{p_1}X_{p_2}$ has $\frac b2$ eigen-terms, all with eigenvalue $+1$; the average kill is $\frac b4$ and $\varepsilon(Q)=-1$ kills all $\frac b2$, as the Reading says.

*Cosmetic.* The card's sentence "The factor $2$ is real: the padding ..." uses an example that shows something else: a decomposition can have at most $2|P|$ eigen-terms and still fail RT. The bound "RT $\Rightarrow$ at most $2|P|$ eigen-terms" is sharp for a different reason: two $+1$ and two $-1$ eigenvectors of one $Q$, with $|P|=2$, have $|T_{H,\varepsilon}|=2$ for both characters. RT is sandwiched between "at most $|P|$" and "at most $2|P|$" eigen-terms, and the padding and this example show that both ends occur.

**Verdict: Correct.**

### 1.2 S36371: Theorem 2, aligned cleaning (author's priority 1 and 2; re-derived)

**(i) The use of S36091 (Correct).** Take $u\ne u'$ in $R_t$. Both meet $Y_t\subseteq A_t$, so $F_u,F_{u'}\ne\emptyset$, as S36091 requires. By S34250(a), $I_u=\mathrm{Inv}\,\psi_u$. S36091 at $k=2$ gives $\dim J\ge d_t-\sigma_u-\sigma_{u'}-(e_u+e_{u'}-\max)=d_t-\sigma_u-\sigma_{u'}-\min(e_u,e_{u'})$, and every $v\in J$ is the $X$-part of a Hermitian Pauli with eigenvalue $+1$ on $t$, $u$ and $u'$. Next, $V_{F_u}=V_t\cap V_u$ (a nonempty intersection of flats), and $\mathrm{Inv}\,\psi_u\subseteq V_{F_u}$, so $e_u=d_u-\dim(V_t\cap V_u)\le d_u-\iota_u\le d_t-\iota_u=\sigma_u$. The last step is local maximality, the same step as in referee 16, 1.2. The coordinates of $I_B$ are independent linear functionals on $V_t$, so $\pi_{I_B}:V_t\to\mathbb F_2^{I_B}$ is onto with kernel of dimension $d_t-p$. Hence $\dim\pi_{I_B}(J)\ge p-\sigma_u-\sigma_{u'}-\min(\sigma_u,\sigma_{u'})$. By Lemma 0 of file 12, a $2$-dimensional image contains a vector of weight $\ge2$ on $I_B\subseteq B$; its preimage in $J$ violates $M_2$. Now suppose $\sigma_u,\sigma_{u'}\le s-1$. Then $\sigma_u+\sigma_{u'}+\min\le3(s-1)\le p-2$, because $3\lceil\frac{p-1}3\rceil\le p+1$. So at most one cleaner has $\sigma<s$, equivalently $\iota>d_t-s$. Finally $\delta_u=f_u-\iota_u\ge(d_t-\mathrm{cd}_u)-(d_t-s)$. (The pair inequality is stronger than what (i) states: every other cleaner satisfies $\sigma_u\ge p-1-2\sigma_{u_1}$ when $\sigma_{u_1}\le\sigma_u$. Not needed.)

**(ii) Covering (Correct).** On $Y_t$ the terms outside $R_t$ vanish by definition, so $c_t+\sum_{R_t}c_u\psi_u\mathbf 1_{F_u}=0$ there, and every $y\in Z$ lies in some $F_u$ with $u\ne u_1$ (as $c_t\ne0$). The map $A_t\to\mathbb F_2^{I_B}$ is affine and onto with fibres of size $2^{d_t-p}$, so $|Y_t|=2^{d_t}(1-(p+1)2^{-p})\ge\frac{15}{16}2^{d_t}$, with equality at $p=7$. Case $F_{u_1}\ne A_t$: a proper subflat has at most $2^{d_t-1}$ points. Case $F_{u_1}=A_t$: then $A_{u_1}\supseteq A_t$, and $d_{u_1}\le d_t$ gives equality. The ratio of two stabilizer functions on one flat is $\kappa i^{L}(-1)^q$, using $i^{-L}=i^L(-1)^L$ and $i^{L_1}i^{L_2}=i^{L_1\oplus L_2}(-1)^{L_1L_2}$. If $L$ is non-constant, $\psi^2=\kappa^2(-1)^L$ makes every level set lie in a hyperplane, so its density is $\le\frac12$. If $L$ is constant, $\psi=\kappa'(-1)^q$ with $q$ non-constant, and the complement of a level set is the support of a nonzero codeword of $\mathrm{RM}(2,d_t)$, of weight $\ge2^{d_t-2}$ (here $d_t\ge p\ge7$). In both cases $|Z|\ge(\frac{15}{16}-\frac34)2^{d_t}=\frac3{16}2^{d_t}\ge2^{d_t-3}$, so $\sum_{u\ne u_1}2^{f_u}\ge2^{d_t-3}$. The proof of (ii) works for **any** choice of $u_1\in R_t$. And $R_t\ne\emptyset$: otherwise $c_t=0$ on $Y_t\ne\emptyset$.

**(iii) (Correct).** For $u\ne u_1$ with $\delta_u\le\delta_0$: $f_u=\iota_u+\delta_u\le d_t-s+\delta_0$. Split the sum in (ii). Both "in particular" clauses check, including $|R_t|\ge1+2^{s-\delta_0-3}$ (the $+1$ is $u_1$).

**The proof is local.** It uses the vanishing only on $Y_t$ and the cleaners only through $R_t$. So it applies verbatim to the configurations of LC (S36373), where the combination vanishes only on $A_t\cap\{|x_B|\ge2\}\supseteq Y_t$. That is the use made in S36373 and S36372.

**Relation to S36092 (Correct).** A cut partner has $\sigma\le4$ (referee 16, 1.3(b)). At $p\ge14$, $s=\lceil\frac{13}3\rceil=5>4$, so at most one cut partner is allowed, while S36092(a) forces two. **Lifted triple (Correct):** $\sigma_{u_j}=1$, $e_{u_j}=D$, $\delta_{u_j}=0$; maximality fails ($d_{u_j}=2D-1>D$).

**Card S36371, the Statement (true; two clarifications for History).** (a) "$\iota_u=\dim\{v:\psi_u(x+v)=\psi_u(x)\ \forall x\in F_u\}$" should read $v\in V_{F_u}$ (or take $\psi_u$ to be $0$ off $F_u$); otherwise $\psi_u(x+v)$ is undefined. (b) When no element has $\iota>d-s$, "$u_1$" in (ii)-(iii) is undefined. The Statement is true when $u_1$ is "that element if it exists, an arbitrary element of $R$ otherwise", and the $+1$ in the last clause needs this reading. **Title (overclaim):** "pieces of deficiency at most delta_0 number at least $2^{(p-1)/3-\delta_0-3}$" holds only when *all* cleaners have deficiency $\le\delta_0$. In general (iii) allows zero such pieces if deficient cleaners cover. The hand-back item 3 has the same wording ("cleaners of deficiency $\le\delta_0$ number $\ge2^{s-\delta_0-3}$").

**Verdict: Correct with fixes** (title; clarifications (a), (b) recorded in History).

### 1.3 S36372: Corollary 3, sieve-type partners (re-derived, Correct)

*Bound on $p$.* For block reach on $B_2$, swap the roles: $\sum_u(d^{B_2}_u+1)\ge b\lceil a/2\rceil$. Some term has $d_u\ge d^{B_j}_u\ge(\cdot)/K-1$, and $d_t\ge d_u$. Since $A_t\to\pi_{B_1}(A_t)\times\pi_{B_2}(A_t)$ is injective ($B_1\sqcup B_2=[n]$), $d_t\le2p$.

*Partner.* "No Pauli with two $X$-ones in $B$ fixes three terms" implies $M_2(t,B)$, and $t$ is maximal, hence locally maximal. Take $\delta_0=s-4-\lceil\log_2K\rceil\ge0$. Then $|R_t|\le K-1<2^{\lceil\log_2K\rceil}=2^{s-\delta_0-4}$, so (iii) gives $\sum_{\delta_u>\delta_0}2^{-\mathrm{cd}_u}\ge\frac1{16}$ over fewer than $K$ cleaners. One of them has $\mathrm{cd}_u\le\log_2K+4$ and $\delta_u\ge\delta_0+1=s-3-\lceil\log_2K\rceil>s-\log_2K-4$. *Case $a=b=m$, $K\le Cm$:* $p\ge\frac m{4C}-\frac12$ and $s\ge\frac m{12C}-\frac12$; the stated bounds follow, and $p\ge7$, $s\ge\lceil\log_2K\rceil+4$ hold for $m\ge m_0(C)$. Failure of the hypothesis is a rate-$\frac32$ move ([[S36172]], $H=\{I,Q\}$, $\varepsilon(Q)=-1$, $P$ two coordinates of $X(Q)\cap B$).

*Description and route-file Reading.* (1) "Its local form is false (the sieve pair)" refers to the "local form" of S4440 (and the hand-back item 4 lists it under PROVED). That local form is never stated. S4440 is about *optimal* decompositions of $D^n_k$ ($k$ odd), and its own Description already records that the overlap laws fail without optimality. What *is* true and checked: the sieve pair of [[S35860]] (a non-optimal decomposition of $W_m$) has a full overlap with relative phase $i^{|x|}$, whose quadratic part $(-1)^{e_2}$ has linear rank. This is a remark (an illustration), not a PROVED result. (2) The Reading of 1.3 says "no single Pauli fixes three terms". The hypothesis is "no Pauli *with two $X$-ones in $B$*"; the card Statement has it right.

**Verdict: Correct** (Description fix (1)).

### 1.4 S36373: LC, the linear cleaning conjecture

**Well posed, not vacuous (checked).** All quantities are defined, and the hypotheses are finitely checkable conditions on one configuration $(t,B,R)$. The point configuration ($R$ = the point states $\delta_y$, $y\in A_t$, $|y_B|\ge2$, with coefficients $-c_tt(y)$) satisfies them. A Pauli fixing a point state has $X$-part $0$, so $M_2$ holds; and $|R|\ge\frac{15}{16}2^{d_t}$, consistent with LC.

**Not a restatement (checked).** LC is local. Its failure (one cheap configuration $(t,R)$) contradicts none of [[S0338]], [[S1125]], [[S0339]], so they do not imply it. It does not mention a target, so it is not a size form of "no giant webs" (S35864). *Layer-1 content (my remark, not a defect):* take $\phi=W_m$, $B=[m]$ and $t=\frac12\mathbf 1_{\rm Odd}$ ($p=m-1$). Then LC says that every giant web of the [[S35860]] shape (the sieve pair plus pieces of dimension $\le m-1$ cancelling $J_m$), in which no Hermitian Pauli of $X$-weight $\ge2$ fixes $\mathbf 1_{\rm Odd}$ and two of its cleaners (the sieve partner included), has $\ge\kappa(m-1)$ pieces. Pieces avoiding $\Lambda_1$ automatically have dimension $\le m-1$. So an $O(m)$ answer to QJ (S35863) with $M_2$ at $\mathbf 1_{\rm Odd}$ and fewer than $25m$ pieces would refute LC. This is the cheapest place to look for a counterexample.

**Special case 1, aligned cleaners (Correct).** By 1.2 (local proof), if every cleaner meeting $Y_t$ has $\delta\le\delta_0$ and $p\ge7$, then $|R|\ge1+2^{s-\delta_0-3}$. This beats $\kappa p$ only for $\delta_0\le\frac{p-1}3-\log_2(\kappa p)-3$; "with $2^{s-\delta_0-3}$ in place of $\kappa p$" is accurate.

**Special case 2, full support (re-derived, Correct, NORM-BASED).** If every $u\in R$ meeting $A_t$ has $A_u\supseteq A_t$, then $A_u=A_t$ ($d_u\le d_t$). Then $g=c_t+\sum c_u\psi_u$ is a combination of $|R|+1$ $\mathbb Z_4$-quadratic phases in affine coordinates on $A_t$, and its support lies in $A_t\cap\{|x_{I_B}|\le1\}$, which has $(p+1)2^{d_t-p}$ points. If $g\not\equiv0$, [[S2303]](2) gives $\mathcal B(|R|+1)\ge2^p/(p+1)$, i.e. $12\sqrt{s'\log_2 2s'}\ge p-\log_2(p+1)$ with $s'=|R|+1$, hence $|R|\ge cp^2/\log p$. $M_2$ is not used. The **zero-sum case** ($g\equiv0$ on $A_t$) is open, as the card says. In Fourier form it asks for a decomposition of $\delta_0$ into few stabilizer states $\hat\psi_j$, none $\propto\delta_0$, such that for $j\ne k$ the annihilator of $\mathrm{span}(\mathrm{supp}\,\hat\psi_j\cup\mathrm{supp}\,\hat\psi_k)$, which is $\mathrm{Inv}\,\psi_j\cap\mathrm{Inv}\,\psi_k$, contains no vector with two ones in $B$. I found no cheap one: the tensor families of 1.5(d) and Kerdock-type dependencies ([[S4456]], $2^m+1$ phases) are far too large.

**Description (fix).** "A counterexample must contain ... a second family cleaning the residual weight class that symmetric phases leave (the mod-4 wall), with $O(p)$ members, not of product form (products are eigen-concentrated, S36370), and at most one aligned member." Only the first clause, sieve-type partners, is proved: by the argument of S36372 applied locally, a configuration with $|R|<\kappa p$ and $p$ large has a cleaner with $\mathrm{cd}\le\log_2(\kappa p)+4$ and $\delta\ge s-\log_2(\kappa p)-4$. "At most one aligned member" is S36371(i) (correct). The mod-4 residual applies only if the sieve partners are $\mathbb Z_4$-symmetric, and route-file 1.5(e) labels it SKETCH. "Products are eigen-concentrated" is shown for one family (1.5(d)) and does not follow from S36370. Mark these clauses SKETCH.

**Verdict: Correct as a conjecture card** (Description fix). No counterexample found.

### 1.5 S36374: Proposition 4, LC implies slope 5/4 (author's priority 3; re-derived)

*Set-up.* Fix $m$. The induction runs on $a+b$ over $\{1\le a,b\le m,\ \min>E_3\}$, a finite set. At a minimal counterexample, with $a\ge b$ by symmetry, $K=\gamma(a,b)<\Phi(a,b)\le a+\frac32b-C_3<\frac52a$.

*Unbalanced, $a\ge b+2$ (Correct).* If every term had $d^{B_1}\le D_1(K)$, block reach would give $a\lceil b/2\rceil\le K(D_1(K)+1)<\frac52a(D_1(\frac52a)+1)$ ($D_1$ increasing). Then $b\le2\lceil b/2\rceil<5(D_1(\frac52m)+1)\le E_3$, a contradiction. So [[S36170]] ($J=B_1$) gives a $B_1$-partner, and [[S35821]] gives $K\ge2+\gamma(a-2,b)$. The cell $(a-2,b)$ has $\min=b>E_3$, so it is in the domain, and $\Phi$ drops by exactly $2$.

*Balanced, $a\in\{b,b+1\}$ (Correct).* Some $u$ has $d^{B_1}_u\ge a\lceil b/2\rceil/K-1>\frac25\lceil b/2\rceil-1\ge\frac b5-1\ge\frac{a-6}5$. Then $d_t\ge d_u$, and $p=\max_jd^{B_j}_t\ge d_t/2>\frac{a-6}{10}\ge p_0$ (as $a>E_3\ge10p_0+6$). The LC hypotheses hold for $(t,B,R'_t)$, with the coefficients of $T$: pairwise non-proportional, $d_u\le d_t$, and vanishing on $A_t\cap\{|x_B|\ge2\}$, because $W_a\otimes W_b$ vanishes there and the terms outside $R'_t$ vanish there by definition. If $M_2$ held, then $K-1\ge|R'_t|\ge\kappa p>\kappa\frac{a-6}{10}\ge\frac52a$; the last step is $(\kappa-25)a\ge6\kappa$, true since $a>E_3>\frac{6\kappa}{\kappa-25}$. That contradicts $K<\frac52a$. So some $Q$ with $|X(Q)\cap B|\ge2$ fixes $t,u,u'$. [[S36172]], applied to the block $B$ (for $B=B_2$ by symmetry), gives $K\ge3+\gamma(a',b')$.

*Drops (the four cases, re-derived), for $\Phi=a+b+\frac12\min(a,b)-C_3$:*

| cell | move in | new cell | $\Phi(a,b)-\Phi(a',b')$ |
|---|---|---|---|
| $(b,b)$ | $B_1$ | $(b-2,b)$ | $2+1=3$ |
| $(b,b)$ | $B_2$ | $(b,b-2)$ | $3$ |
| $(b+1,b)$ | $B_1$ | $(b-1,b)$ | $2+\frac12=\frac52$ |
| $(b+1,b)$ | $B_2$ | $(b+1,b-2)$ | $2+1=3$ |

*Exit.* If $\min(a',b')\le E_3$, then $b-2\le E_3$, and $\Phi(a,b)\le(E_3+3)+(E_3+2)+\frac{E_3+2}2-C_3=-2<0$. The file's bound $\frac52(E_3+3)-C_3=-\frac12$ is also fine. Otherwise induction gives $K\ge3+\Phi(a,b)-3$. Both contradict $K<\Phi$.

*Consequences (Correct).* $E_3=O(\sqrt{m\log m})$ because $D_1(\frac52m)$ dominates; $\gamma(m,m)\ge\frac52m-C_3$. By [[S0320]] with $m=\lceil n/2\rceil$, $\chi(D^n_2)\ge n+\frac12\lfloor n/2\rfloor-C_3\ge\frac54n-O(\sqrt{n\log n})$. Frontmatter: `assumes: [S36373]`, `concludes: [S36375]`; both clauses of S36375 follow, so the edge is proved. No open card is in `uses`; S36170, S36172 and S35821 are refereed according to the wave-3 brief.

*Bookkeeping remark.* Its first part (rate above $1$ is needed only at $|a-b|\le1$, in either block) is the proof above: PROVED. The last sentence, "a rate-$(1+\eta)$ version ... gives $a+b+\eta\min$ ($|P|$ bounded)", is not written out. The drop check does go through ($|P|+\eta(\text{drop of }\min)\le(1+\eta)|P|$), but the hypothesis ("moves with ... at balanced cells") is not stated precisely, and the existence step with $K<(2+\eta)a$ needs a new threshold. **Label it SKETCH.**

**Verdict: Correct.**

### 1.6 S36375: slope 5/4 (conjecture)

The Statement is well posed, and it lies strictly between [[S36171]] and [[S0338]]. **Description (fix):** "implied by [[S35867]], [[S1125]] and [[S0338]]". S35867 ($\chi(D^n_2)/n\to\infty$) and S1125 ($n^{1+\epsilon}$) are about $\chi(D^n_2)$, so they imply only the first clause. A lower bound on $\chi(D^{2m}_2)$ gives none on $\gamma(m,m)$: [[S0320]] gives $\chi(D^{2m}_2)\le2\chi(D^m_2)+\gamma(m,m)$, and $\chi(D^m_2)$ may be large. Only S0338 ($\gamma(m,m)=\Omega(m^2)$) implies both clauses. Odd $n$ also follows from the second clause, by monotonicity of $\chi(D^n_2)$ in $n$ (restrict one qubit to $0$).

**Verdict: Correct as a conjecture card** (Description fix).

### 1.7 Route file, Section 1.5 (side claims)

**1.5(a): false as stated (counterexample).** The claim is "Rate-tight decompositions exist, but only without high-dimensional terms (PROVED, trivial)". Take any stabilizer state $t$, e.g. $t=\mathbf 1_{\mathrm{Odd}_a\times\mathrm{Odd}_b}$ ($d_t=a+b-2$, $p=a-1$). Put $T=\{t\}\cup\{\delta_x:\ x\in A_t\cup(\Lambda_1\times\Lambda_1),\ w(x)\ne t(x)\}$, where $w$ is the target and $\delta_x$ has coefficient $w(x)-t(x)$. Then $t+\sum(w-t)(x)\delta_x=W_a\otimes W_b$ pointwise. The terms are pairwise non-proportional with nonzero coefficients, so $T$ is a decomposition. A point state is an eigenvector of $Q$ only if $X(Q)=0$, while every $Q\ne I$ in an admissible $H$ has $|X(Q)\cap P|\ge2$. So $T_{H,\varepsilon}\subseteq\{t\}$ and $|T_{H,\varepsilon}|\le1<|P|$: **$T$ is rate-tight, and its top term has the largest possible dimension.** Its size, $\approx2^{a+b-2}$, is consistent with Theorem 2(iii): points have $\delta=0$, $\mathrm{cd}=d_t$. Consequences:
- The Status line ("No rate-tight decomposition with a high-dimensional term ... found"), Section 2(1) ("Rate-tight decompositions exist only trivially (low-dimensional terms, 1.5(a))", "the one rate-tight partial configuration known, the lifted triple") and hand-back item 1 ("Rate-tight decompositions exist only with low-dimensional terms") are false as worded.
- What is true: no rate-tight decomposition with a term of block projection $p$ and $2^{o(p)}$ terms was found, and Theorem 2 forbids such decompositions with aligned cleaners below $2^{(p-1)/3-\delta_0-3}$ terms.
- "So 'every decomposition has a move of rate $>1$' is false without a hypothesis on size or dimension" should read "without a hypothesis on size": no dimension hypothesis alone suffices. Q12 and LC are not affected; Q12 has a size hypothesis, and for LC the point configuration is the "not vacuous" example.

**1.5(b) (Correct)**, with "with few cleaners" kept. **1.5(c) (Correct for cuts, padding, staircases and plain flat partitions; block webs not checked).** Cut partners have $\delta\le4$ (from $\sigma\le4$), and padding and flat pieces $t\mathbf 1_F$ have $\delta=0$; Theorem 2 with $\delta_0=4$ gives $2^{s-7}$. *Clarify:* in the S35860 web, $J_m=\sum_F\frac12(\mathbf 1_F-i\,i^{|x|}\mathbf 1_F)$, so half its pieces are $S$-twisted and highly deficient relative to $\mathbf 1_{\rm Odd}$. That web is excluded because it fails $M_2$ (referee 16, test 1), not by deficiency. **1.5(d) (re-derived, Correct).** $\frac12((-1)^{z_1z_2}+(-1)^{z_1+z_2})=\delta_{00}$; division by $g_\emptyset$ gives $2^{-k}\sum_Sg_S=\delta_0$, $\delta(g_S)=2|S|$, and $X_{2l-1}X_{2l}$ fixes $2^{k-1}$ terms. "Products are always eigen-concentrated" goes beyond this family and is a heuristic: label it SKETCH. **1.5(e) facts (re-derived, Correct).** $D_v(i^{|x|})=i^{|v|}(-1)^{x\cdot v}$ is constant on Odd iff $v\in\{0,\mathbf 1\}$, so even common *eigen*-Paulis (any eigenvalues) have $X$-part in $\{0,\mathbf 1\}$; $\delta\ge m-2$, $\mathrm{cd}=0$. The conclusion is labelled SKETCH, rightly.

**1.5(f)(1), sign twists (re-derived, Correct).** $\prod CZ_{ij}^{B_{ij}}$ times $S^{\ell_i}$ on $B_1$ and $S^{\ell'_j}$ on $B_2$ ($Z=S^2$) is a diagonal Clifford, so it preserves stabilizer rank exactly. It sends $|e_i\rangle|e_j\rangle$ to $(-1)^{B_{ij}}i^{\ell_i+\ell'_j}|e_i\rangle|e_j\rangle$: every twisted core has rank $\gamma(a,b)$.

**1.5(f)(2), full terms are products (re-derived, Correct).** A stabilizer state with support $\mathrm{Odd}_a\times\mathrm{Odd}_b$ has phase $i^f$, $f$ a general $\mathbb Z_4$-quadratic as written; diagonal terms of $q,q'$ can be absorbed into $c,c'$. Constancy on $\Lambda_1\times\Lambda_1$ gives $c_i+c'_j+2B_{ij}\equiv K\pmod4$. Reducing mod $2$, the $c_i$ share one parity and so do the $c'_j$; write $c_i=c_1+2u_i$, $c'_j=c'_1+2v_j$. Then $B_{ij}\equiv\mathrm{const}+u_i+v_j$, and absorbing the constant into $u$ gives $B=u\mathbf 1^{\mathsf T}+\mathbf 1v^{\mathsf T}$. On odd vectors $x^{\mathsf T}By=u\cdot x+v\cdot y$, so $f$ splits and the term is a product. Each factor is a scalar times $(-1)^{e_G}$: on Odd, $i^{|x|}=i(-1)^{e_2(x)}$, and constancy on $\Lambda_1$ forces the linear part to be constant on Odd. *Scope (fix).* (f)(2) is about **one** full term that is constant on $\Lambda_1\times\Lambda_1$. It does not cover combinations of full terms whose individual cores are twisted ($(-1)^{x^{\mathsf T}By}$ with $B$ not of the form $u\mathbf 1^{\mathsf T}+\mathbf 1v^{\mathsf T}$) but add up to the constant core. It also does not cover full terms mixed with partial cleaners, and [[S35866]] treats only decompositions with every term giant. So the closing sentence "the cheap layer-1 mechanism does not tensor" is SKETCH, not PROVED. The same holds for "giant terms carrying the core" in Section 2(2), unless it is read as "each giant term that carries the core on its own".

**1.6, the class $\mathcal C(a,b)$ (Correct as a remark).** Checked, for S36171 and Proposition 4 on $\mathcal C$:
- $\phi$ vanishes off $\Lambda_{\le1}\times\Lambda_{\le1}$, which is all that the faces and S36170 use;
- $\langle e_i|_{B_1}\phi$ is a weighted W with an origin term, of rank $\ge\lceil b/2\rceil$ ([[S33171]]), which is all that block reach and the base case use;
- for $Q\ne I$ the $P$-part of $\mathrm{supp}\,Q\phi$ is nonzero (weight $\le1$ plus weight $\ge2$), so $\langle0_P|\Pi_\varepsilon\phi=|H|^{-1}\langle0_P|\phi\in\mathcal C(a-|P|,b)$: the rows $i\in P$ are dropped and row $0$ is kept.

The null-set argument is right; it even gives generic rank $(a+1)(b+1)$, more than the stated $ab$. The Question $\Gamma(m,m)=O(m)$ is open and correctly not carded.

**1.7 of the route file (checked).** At layer 1, Theorem 2 gives $2^{s-\delta_0-3}\le\lceil m/2\rceil-1$, hence $p\le3\log_2m+3\delta_0+7$; the file's $+13$ is weaker and true. The other items are consistency remarks with no claims to check beyond the cited cards.

### 1.8 PROVED labels

The full proof is in the route file for Lemma 1, Theorem 2, Corollary 3, Proposition 4, 1.5(b), (d), (e) facts, (f)(1)-(2), the 1.6 transfer, and the full-support case of LC (two lines, checked in 1.4). Three changes are needed:
- **1.5(a):** keep "the basis decomposition is rate-tight". The clause "only without high-dimensional terms" is **false** (1.7 above).
- **Downgrade to SKETCH:** the rate-$(1+\eta)$ sentence of the bookkeeping remark (1.5); the closing sentence of 1.5(f); "products are always eigen-concentrated" (1.5(d)); and "the local form of S4440 is false" in 1.3 and hand-back item 4. The last is informal, since the local form is never stated; the sieve-pair facts behind it are proved.
- **Not checked:** the block-web case of 1.5(c), which needs `09-referee-03.md` R3.

## 2 Verdicts per card

- **S36370** (half lemma): **Correct.** Re-derived; RT is sandwiched between "at most $|P|$" and "at most $2|P|$" eigen-terms. Cosmetic: the padding example in the Description shows that eigen-sparsity does not imply RT; it does not show that the factor $2$ is sharp. The sharp example is $2+2$ eigenvectors of one $Q$.
- **S36371** (aligned cleaning): **Correct with fixes.** (i)-(iii) re-derived line by line; the proof is local (vanishing on $Y$ only). Fixes: (a) $\iota_u$ is over $v\in V_{F_u}$; (b) $u_1$ is arbitrary when no element has $\iota>d-s$ (needed for the "$+1$"). Record both in History, since the Statement is immutable and true under these readings. The title must say "if all cleaners have deficiency $\le\delta_0$".
- **S36372** (sieve-type partners): **Correct.** Fix to the Description: "the local form of S4440 is false" is an illustration (the sieve pair in the non-optimal S35860 web), not a result; S4440 already records that the overlap laws fail without optimality.
- **S36373** (LC): **Correct as a conjecture card.** It is well posed, not vacuous, not a restatement, and has layer-1 content (an $M_2$-respecting web for $W_m$ with fewer than $25m$ pieces would refute it). Both proved special cases are re-derived; the full-support zero-sum case is open, as stated. Fix to the Description: the necessary conditions beyond "a sieve-type partner" and "at most one aligned cleaner" (the mod-4 second family, "not of product form") are SKETCH.
- **S36374** (LC implies slope 5/4): **Correct.** The four drops ($3,3,\frac52,3$), the existence step under $K<\frac52a$, $p>\frac{a-6}{10}\ge p_0$, $\kappa p\ge\frac52a$ for $a>\frac{6\kappa}{\kappa-25}$, and the exit are all re-derived; the edge S36373 $\to$ S36375 is proved.
- **S36375** (slope 5/4): **Correct as a conjecture card.** Fix to the Description: S35867 and S1125 imply only the $\chi(D^n_2)$ clause; only S0338 implies the $\gamma(m,m)$ clause.

## 3 Fixes

- **F1 (route file 1.5(a), Status line, Section 2(1), hand-back item 1; false).** Replace "rate-tight decompositions exist only with (or: only without ...) low-dimensional terms" and "no rate-tight decomposition with a high-dimensional term found". New wording: "a giant term plus the point states of its support is rate-tight at every dimension; no rate-tight decomposition with a term of block projection $p$ and $2^{o(p)}$ terms was found". Likewise "without a hypothesis on size or dimension" becomes "without a hypothesis on size", and "the one rate-tight partial configuration known" becomes "the one known with few cleaners".
- **F2 (S36371 title; hand-back item 3).** Add "if all cleaners have deficiency $\le\delta_0$" to the count $2^{s-\delta_0-3}$.
- **F3 (S36371 History).** Clarifications (a), (b) of 1.2.
- **F4 (S36372 Description; route-file 1.3 Reading; hand-back item 4).** Make "the local form of S4440 is false" a remark, and in the Reading write "no Pauli with two $X$-ones in $B$".
- **F5 (S36373 Description).** Label the second-family, mod-4 and product clauses SKETCH. Optionally add the layer-1 content of LC (1.4).
- **F6 (S36375 Description).** "Implied by [[S0338]]; [[S35867]] and [[S1125]] imply the first clause only."
- **F7 (route-file 1.4, bookkeeping remark).** Label the rate-$(1+\eta)$ sentence SKETCH.
- **F8 (route-file 1.5(f), Section 2(2), hand-back item 1).** (f)(2) covers one full term constant on the core. "The cheap layer-1 mechanism does not tensor" is SKETCH: combinations of full terms with twisted cores, and full terms mixed with partial cleaners, are not covered.
- **F9 (route-file 1.5(c), 1.5(d)).** In the S35860 web half the pieces are $S$-twisted; that web is excluded by the failure of $M_2$, not by deficiency. "Products are always eigen-concentrated" is SKETCH.
- **F10 (S36370 Description, cosmetic).** Use the $2+2$ example for the sharpness of the factor $2$.

## Hand-back

Referee of line 18: `attacks/round54-second-layer/20-referee-18.md`. No new cards; the referee ids S36440-S36469 are unused. No Bash, pure reasoning, nothing 2-adic.
1. **S36371 Correct with fixes** (priority 1-2). Theorem 2(i) checks: S36091 at $k=2$, $e_u\le\sigma_u$ by local maximality, $\pi_{I_B}$ onto with a kernel of dimension $d_t-p$, Lemma 0; two cleaners with $\sigma\le s-1$ give $3(s-1)\le p-2$. Theorem 2(ii) checks: $|Y_t|=2^{d_t}(1-(p+1)2^{-p})$, level sets have density $\le\frac12$ (when $L\ne$ const) or $\le\frac34$ (Reed-Muller distance), $\frac{15}{16}-\frac34\ge\frac18$. The proof uses the vanishing only on $Y_t$, so it applies to LC configurations. Fixes: the title count holds only if all cleaners have deficiency $\le\delta_0$ (hand-back item 3 too); $\iota_u$ is over $v\in V_{F_u}$; $u_1$ is arbitrary when no aligned cleaner exists.
2. **S36374 Correct** (priority 3). The drops are $3,3,\frac52,3$; the existence step works under $K<\frac52a$ with $E_3\ge5(D_1(\frac52m)+1)$; $p>\frac{a-6}{10}$; $\kappa\frac{a-6}{10}\ge\frac52a$ iff $a\ge\frac{6\kappa}{\kappa-25}$. The edge S36373 $\to$ S36375 is proved. The rate-$(1+\eta)$ sentence of the bookkeeping remark is SKETCH.
3. **S36370 Correct** (re-derived). **S36372 Correct**: the phrase "local form of S4440 is false" is an informal remark, not a result.
4. **S36373 (LC) Correct as a conjecture card**: well posed, not vacuous, not a restatement. Both special cases are re-derived (aligned; full support with $cp^2/\log p$, NORM-BASED, the zero-sum case open). It has layer-1 content: an $M_2$-respecting giant web for $W_m$ with fewer than $25m$ pieces (an $O(m)$ answer to QJ, S35863) would refute it. The Description's mod-4 and product clauses are SKETCH. No counterexample found.
5. **S36375 Correct as a conjecture card**: S35867 and S1125 imply only its $\chi(D^n_2)$ clause; only S0338 implies the $\gamma(m,m)$ clause.
6. **False PROVED claim (route file 1.5(a), Status line, Section 2(1), hand-back item 1)**: "rate-tight decompositions exist only with low-dimensional terms". Counterexample: $T=\{t\}\cup\{\delta_x\}$, with $t$ any giant term (e.g. $\mathbf 1_{\rm Odd\times Odd}$) and point states cleaning it. Only $t$ can die, so $T$ is rate-tight with a top term of dimension $a+b-2$, at size about $2^{a+b}$. The obstruction is size, not dimension (fix F1).
7. Side claims: the sign twists (exact rank $\gamma$) and "a full Odd x Odd term constant on the core is a product $\phi_G\otimes\phi_{G'}$" are re-derived and Correct. "The cheap layer-1 mechanism does not tensor" is SKETCH: combinations of full terms with twisted cores are not covered.
8. Fixes F1-F10 are in Section 3 of the file.
