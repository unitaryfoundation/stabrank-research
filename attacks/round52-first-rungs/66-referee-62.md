# Line 66 (round 52): referee of line 62 (collective rigidity)

Status: DONE. All proved claims of line 62 are Correct. S34555 and S34557 are well posed and open, with Description fixes. Bullet 2 after Proposition 1.9 (SKETCH) is wrong for $\varphi=1$. Three fix cards: S34670 (CR's shared-Pauli clause is never used; CR is the quadratic bound restated), S34671 (odd flats avoiding weight 3 can hold a constant fraction of weight 7), S34672 (E-free decompositions are cubic).

Object: `62-collective-rigidity.md` (with uncarded Proposition 1.9) and `cards-62/` S34550–S34557. Fix-card ids S34670–S34699 in `cards-66/`.

## 0 Inputs read

- `00-brief.md`; `62-collective-rigidity.md` in full; `cards-62/` S34550–S34557 in full.
- Cards: S34101 (and its verdict, Correct, in `51-referee-46.md` Section 1.2), S34104, S34220, S34221, S34223, S33951, S33281, S33563, S33565, S34250, S34256, S34490, S34131, S34132, S34372, S33800; ledger S0302, S0312, S0064, S0351.
- `46-skip-states-and-TD.md` Section 1.6 (tile packings); grep of `51-referee-46.md` for the S34101 / TD$^\star$ verdicts.

Conventions as in line 62: $f(n)=\chi(D^n_3)$, $\Delta_5(n)=f(n)-f(n-5)$, $M$, $E$, $\Lambda_w$, $e_2$, $S=S^{\otimes n}$, $T_{Q,\lambda}=\{s\in T:Qs=\lambda s\}$. Everything below is by hand. No 2-adic arguments; nothing NORM-BASED.

## 1 Verdicts

### 1.1 S34556 (CR implies quadratic; converse) and S34555 (CR well-posed, non-trivial)

**S34556 (a): Correct.** Base: $C=c'(n_0+5)^2$ makes $c'n^2-C\le0\le f(n)$ for $n<n_0+5$. Step $n\ge n_0+5$ ($\ge5$, so [[S34101]] applies; referee 51 found S34101 Correct).
- If $\Delta_5(n)<\epsilon n$: S34101(a) at $e=0$ gives $|T_{Q,\lambda}|\le\Delta_5(n)<\epsilon n$ for every optimal $T$ and every non-diagonal Hermitian $(Q,\lambda)$, so the conclusion of CR fails for every optimal $T$; optimal $T$ exist, so CR's hypothesis fails: $f(n)\ge cn^2\ge c'n^2$.
- If $\Delta_5(n)\ge\epsilon n$: $f(n)\ge c'(n-5)^2-C+\epsilon n=c'n^2-C+(\epsilon-10c')n+25c'\ge c'n^2-C$, with the induction (or base) hypothesis at $n-5\ge n_0$.
Transfer: $n=\lfloor M/4\rfloor+1$ gives $4n-4\le M$, so $f(n)\le\chi(T^{\otimes(4n-4)})\le\chi(T^{\otimes M})$ ([[S0302]]; $\langle0|$ on one copy gives monotonicity), and $n\ge M/4$ gives $\frac{c'}{16}M^2-C$. Checked.

**S34556 (b), the $n^{1+\delta}$ form: Correct.** Same induction. Mean value theorem: $n^{1+\delta}-(n-5)^{1+\delta}=5(1+\delta)\xi^\delta\le10n^\delta$ for $\xi\in(n-5,n)$, and $10c''n^\delta\le\epsilon n^\delta\le\epsilon n$. The conclusion $\chi(D^n_3)\ge c''n^{1+\delta}-O(1)$ gives [[S33281]] for any exponent below $1+\delta$, as `concludes` says.

**S34556 (c), the converse and W$_\epsilon$: Correct.** If $f(n)\ge cn^2$ for $n\ge n_1$, then CR$(c',\epsilon')$ holds vacuously for $c'\le c$, every $\epsilon'$, with $n_0=n_1$. If $f(n)\ge cn^2-C$, use $c'<c$. [[S34221]] gives $f(n)\ge\frac\epsilon{10}n^2-O(n)$ from W$_\epsilon$, hence CR$(c',\epsilon')$ for every $c'<\frac\epsilon{10}$. "CR for some constants $\Leftrightarrow$ quadratic third layer" holds as an equivalence of existential statements. A fixed pair $(c,\epsilon)$ is not equivalent to it: if $f\sim c_0n^2$ with $c_0<c$, CR$(c,\epsilon)$ is a real structural claim. The route file states this correctly ("for some $c,\epsilon$").

**S34555 (CR): well posed; non-trivial only in the sense that it is exactly as hard as the target. Correct with fixes (Description).**
- Well posed. "Optimal" means $|T|=f(n)$. $Qs=\lambda s$ is scale-invariant. The Pauli class is the same object as in S34101(a) and S34104.
- Not trivially true. Pigeonhole over the $\approx4^n$ non-diagonal Paulis forces nothing, and no small decomposition is known.
- Not trivially false. The best known decompositions are cubic: $(\frac1{14}+o(1))\binom n3$ terms ([[S0064]]); the tile packings of [[S0312]] give $\frac1{12}$. So no known decomposition has fewer than $cn^2$ terms. The lower bounds are linear, so CR is open.
- The main point: the structural clause is decorative, exactly as referee 51 found for TD$^\star$. By S34101(a), at every $n$ with $\Delta_5(n)<\epsilon n$ the conclusion of CR is impossible, so there CR says only $f(n)\ge cn^2$. At $n$ with $\Delta_5(n)\ge\epsilon n$ its clause is never used. So the content of CR that S34556 uses is the numerical disjunction

  CR$^{\rm num}(c,\epsilon)$: for all $n\ge n_0$, $f(n)\ge cn^2$ or $\Delta_5(n)\ge\epsilon n$.

  CR $\Rightarrow$ CR$^{\rm num}$ (S34101(a)) $\Rightarrow$ quadratic (the induction above) $\Rightarrow$ CR for smaller $c$. Any proof of CR must, at slow steps, rule out small optimal decompositions outright (by deriving a shared class and contradicting S34101(a)). CR is therefore a proof template for the quadratic bound, not a weakening of it, and "the cleanest form of the step that W$_\epsilon$ is missing" should be read that way. Fix card S34670 records CR$^{\rm num}$ and the equivalence.
- Description fix. "The fractional odd-Hamming system of [[S33951]] is diverse at weight $n-2$, so CR cannot be proved from covering, restriction and sharing constraints" needs the scaled system. A proof of CR that feeds in quadratic floors $f(j)\ge c_0j^2$ by induction excludes weight $n-2$. The right witness is the scaled system $\bar T_W$ at $W=c_0(n-1)^2$ ([[S33951]], [[S34223]]): weight $<cn^2$ for $c_0\le c$, classes $\le\frac{2W}{n+1}<2c_0n<\epsilon n$ for $c_0<\frac\epsilon2$, and $W-F(n-5)=c_0(8n-24)<\epsilon n$ for $c_0<\frac\epsilon8$. So the barrier holds for $c_0<\min(c,\frac\epsilon8)$, consistent with the induction constant $\min(c,\frac\epsilon{10})$. With that change the sentence is right.

**Tests against the known families.**
- Tile packings ([[S0312]]; line 46, Section 1.6) have $(1+o(1))\binom n3/12\gg cn^2$ terms, so CR says nothing about them. Their anchored classes $T_{X_aX_b,+1}$ have about $\frac n5$ terms, so they satisfy CR's conclusion for $\epsilon<\frac15$ anyway. They neither confirm nor threaten CR.
- The integral Hamming families ([[S33563]]) are not known to be decompositions (large sets plus junk cancellation; open). With constant phases, a large set is provably not one: Section 1.5, Bullet 2. One with $n-2$ terms and all classes below $\epsilon n$ would refute CR, and equally the quadratic bound. So they do not separate CR from the target.
- Summary: CR is consistent with every known family. No family tests its structural clause, because no decomposition with $o(n^3)$ terms is known.

### 1.2 S34550 (cancellation on E propagates to M): Correct

Lemma 1.1, checked step by step.
- Normal forms. A stabilizer state is $\kappa i^{\ell}(-1)^q$ on its support flat ($\ell$ affine, $q$ quadratic), and the extensions restrict to $F$ with the same degrees. The bit identity $i^ai^{-b}=i^{a\oplus b}(-1)^{ab+b}$ holds in all four cases. So $s/s_0=\kappa'i^{L_s}(-1)^{Q_s}$ on $A_s\cap F$, with $L_s=\ell_s\oplus\ell_0$ affine and $Q_s=q_s+q_0+\ell_s\ell_0+\ell_0$ of degree $\le2$.
- $m_s=[x\in A_s]$ on $F$. $A_s\cap F$ is nonempty by hypothesis, so it is a flat of codimension $c'_s$ in $F$, and $m_s$ is a product of $c'_s$ affine indicators. Where $m_s=0$ the term vanishes, so the formula for $f/s_0$ is right on all of $F$.
- $[f\ne0]$ is a Boolean function $B$ of the $3(|S|-1)$ bits. In its algebraic normal form each monomial uses each bit at most once, so $\deg_F[f\ne0]\le\sum_{s\ne s_0}(c'_s+1+2)$.
- $[x\in M]=e_2(x)=\sum_{i<j}x_ix_j$ on odd $x$: $\binom{2t+1}2=t(2t+1)\equiv t$. It has degree $\le2$, so $\deg h\le\kappa$.
- $h$ is supported in $F\cap\Lambda_3$ because $f=0$ on $F\cap E$. For $\kappa\le D$, $\mathrm{RM}(\kappa,D)$ has minimum distance $2^{D-\kappa}$. For $\kappa>D$ the hypothesis forces $F\cap\Lambda_3=\emptyset$. Either way $h\equiv0$.
- With all $c'_s=0$, $\kappa=2+3(|S|-1)=3|S|-1$.

Corollary 1.2(a): Correct. At $z\in F\cap E$ only $s,s'$ are nonzero and $\delta_{n,3}(z)=0$. $F\subseteq A_s$ is odd because the terms are odd.
- Information-set count: project $F$ bijectively onto $D$ coordinates. A weight-3 point maps to a word of weight $\le3$, so $|F\cap\Lambda_3|\le\sum_{j\le3}\binom Dj$. At $D=14$ this is $470<512=2^9$. At $D=13$ it is $378>256$, so 14 is the threshold of this count. The ratio $p(D+1)/p(D)<2$ for $D\ge14$, so the count keeps holding.
- Face: $\mathbf 1_\tau$ is the only weight-3 point of $F_\tau$, and $1<2^{D-5}$ iff $D\ge6$.

Corollary 1.2(b): Correct. Every term nonzero at a point of $G\cap E$ is in $S_E$, so $f=\sum_{S_E\cup\{s\}}c\,s'$ vanishes on $G\cap E$. Also $|G\cap\Lambda_3|=1<2^{D-\kappa}$ iff $\kappa\le D-1$, and $\mathbf 1_\tau\in G\cap M$. If $G\cap E=\emptyset$ then $S_E=\emptyset$, $\kappa=2$, and the Lemma would give $s(\mathbf 1_\tau)=0$ once $D\ge3$, which is absurd. This is consistent with [[S34131]], since $G\cap E\ne\emptyset$ for $D\ge3$. So $s\in S_E$ whenever the hypothesis can hold, and the statement is not vacuous.

Reading (2) ("one term meeting $G\cap E$ in a point has $c'=D$") is right. The Lemma is a degree argument, and line 62 uses it only for flats inside every relevant support. No fix.

### 1.3 S34551 (constancy on M): Correct. S34552 (E-simple pairs): Correct

**Standing facts.** $e_2(x+y)=e_2(x)+e_2(y)+|x||y|+x\cdot y$, so the polar form of $e_2$ on $V_F$ (even vectors) is $u\cdot w$. It is alternating ($u\cdot u=|u|=0$), so its rank is even, $2h$. On odd $x$, $i^{|x|}=i(-1)^{e_2}$. Checked.

**Lemma 1.3, step by step.**
- $|F\cap M|\ge2^{D-1}-2^{D-1-h}>0$: $e_2$ has polar rank $\ge6$, so it is not affine and its weight is not $0$ or $2^D$.
- (i) Spanning. A degree-$\le2$ function vanishing on $\{y_1=0\}$ is $y_1\ell(y')$, of polar rank $\le2$. So if $F\cap M$ lay in a hyperplane, $e_2$ would have rank $\le2$. This step needs only rank $\ge4$.
- (ii) $i^L(-1)^q$ lies in $\{\pm1\}$ iff $L=0$, so $L$ is constant on $F\cap M$, hence on $F$ by (i). Then $q+b\le P$ pointwise, with $P=1+e_2$, so $\operatorname{supp}P=\operatorname{supp}(q+b)\sqcup\operatorname{supp}(P+q+b)$.
- Weight split. Nonzero degree-$\le2$ weights are $\ge2^{D-2}$.
  - Sum $2^{D-1}-2^{D-1-h}$: below $2\cdot2^{D-2}$. Impossible.
  - Sum $2^{D-1}$: both weights are $2^{D-2}$, which is attained only at polar rank 2 ($h'=1$ in $2^{D-1}-2^{D-1-h'}$). Polar forms add, so $P$ would have rank $\le4$. Contradiction.
  - Sum $2^{D-1}+2^{D-1-h}$: each part is $\le2^{D-2}+2^{D-1-h}<2^{D-1}$ (as $h\ge2$), so each part is $2^{D-1}-2^{D-1-j}$. That gives $2^{D-1-j}+2^{D-1-j'}=2^{D-1-h}(2^h-1)$: at most two binary ones on the left, exactly $h\ge3$ on the right. Contradiction.
- So $q+b\in\{0,P\}$, i.e. $\psi$ is constant or $\psi\propto(-1)^{e_2}\propto i^{|x|}$. The converse holds because $i^{|x|}=-i$ on $M$. The ratio of two phase functions on $F$ is a phase function by the bit identity.

Threshold. At $h=2$ the last case has the solution $j=1$, $j'=2$, so the argument genuinely needs $h\ge3$. Whether the lemma itself fails at rank 4 is undetermined, as the file says. The example $\frac12\mathbf 1_{\rm odd}-\frac i2S\mathbf 1_{\rm odd}=\mathbf 1_{\{|x|\equiv1\,(4)\}}$ is right.

**Theorem 1.4.** (a) is Corollary 1.2(a). (b):
- In case (A), $s'=\mu s$ on $F$ and $c_s+c_{s'}\mu=0$ (read off at a point of $F\cap M$), so the pair vanishes on $F$.
- In case (S), $s'=\lambda i^{|x|}s$, and $c_s-ic_{s'}\lambda=0$ gives $c_{s'}\lambda=-ic_s$. At $|x|\equiv1$ the pair is $(c_s+(-ic_s)i)s=2c_ss$.
- The two cases are exclusive because $F$ meets both residues: $|F\setminus M|=|\operatorname{supp}P|>0$.
- (c) [[S34250]](a),(b) with $\rho=0$. $S$ preserves supports, so $(Ss,s')$ has the same $F$, $d_s$, $d_{s'}$, hence the same count $2^{n-d_s-d_{s'}+D_F}(2^{D_F}-1)$. $SX^vZ^wS^\dagger=\pm i^{|v|}X^vZ^{v+w}$.
- If $F\cap E=\emptyset$, (a) is consistent: then $e_2\equiv0$ on $F$, since a nonzero $e_2$ would have $\ge2^{D-2}>|F\cap\Lambda_3|$ points.

All checked.

**Corollary 1.5 (in S34552(d)).**
- "0 or 2": a point of $E$ in exactly one support would give $c_ss(z)=0$.
- (a) The face flat $A_s\cap A_{s'}\cap F_\tau\ni y$ is a flat whose $E$-points lie in two supports. Corollary 1.2(a) applies with the face count.
- (b) A triangle gives $g_1=0$, which contradicts $y\in A_{s_1}$ and $c_{s_1}\ne0$.
- (c) $\dim H_s\ge d_s-3\ge\frac{n+3}2$ inside $\{v_\tau=0\}$ of dimension $n-3$. Two such meet in dimension $\ge6$, and both flats contain $\mathbf 1_\tau$, so the face intersection is $\mathbf 1_\tau+(H_s\cap H_{s'})$. Three such terms would form a triangle. (Remark, no fix: $H_s$ also consists of even vectors, so $n-4$ may replace $n-3$, and the threshold improves to $d_s\ge\frac{n+8}2$.)
- (d) Correct. E-simplicity is the hypothesis of Theorem 1.4 on $F\cap E$.
- (e) A covering term has $e_2\not\equiv0$ on $A_s$, so $|A_s\cap M|\ge2^{d_s-2}$ (trivially true for $d_s<2$). Then $|A_s\cap E|\ge2^{d_s-2}-t_3(s)$, and each $E$-point is counted at most twice.

The card's (d) lists the route's (a), (b), (c), (e); the route's (d) is the card's (b). Consistent.

The "Reading" after Corollary 1.5 is right. The tile's point $1^70\in E$ lies in three supports ($\mathbf 1_A$, $S\mathbf 1_A$, the correction). For $n=2^m-1$, $m\ge3$, $\mathbf 1\in E$ lies in every odd Hamming half, since $\sum_{g\ne0}g=0$. So neither family is E-simple.

### 1.4 S34553 (pieces share one Pauli): Correct. S34554 (sandwich): Correct

**Proposition 1.6.**
- (a) $(gf)(x)=c(x)f(x+v)$ with $|c|=1$. For $s'=\lambda s\mathbf 1_{A_{s'}}$ and $v\in V_{s'}$: $(gs')(x)=\lambda(gs)(x)\mathbf 1_{A_{s'}}(x+v)=\lambda s(x)\mathbf 1_{A_{s'}}(x)$. The same works for $Ss$ and $SgS^\dagger$, which still has $X$-part $v$. A Pauli with a $+1$ eigenvector has $g^2=I$, so it is Hermitian.
- (b) $V_{s'}\subseteq V_s$ for a piece, so $v\in V_s$, and some $g\in\mathrm{Stab}(s)$ has $X$-part $v$. Then $s$ plus $K$ aligned pieces through $v$ would be $K+1$ elements of $T_{g,1}$. Sieve pieces: $SgS^\dagger$ need not fix $s$, so the bound is $K$. Codimension clause: $\dim\bigcap_jV_{s_j}\ge d_s-\sum_j(d_s-d_{s_j})\ge1$. Sum clause: count pairs $(s',v)$, each $v\in V_s\setminus0$ used $\le K-1$ times.
- (c) $U=\{u\in V_s:u_\tau=0\}$ is linear. Its information-set coordinates avoid $\tau$, since $u_\tau=0$ on $U$. $C_i$ is a coset of $W_i=\{u\in U:u_{p_1}=\dots=u_{p_i}=0\}$. The vector $b$ with $b_{p_1}=\dots=b_{p_{D-1}}=0\ne b_{p_D}$ lies in $W_1,\dots,W_{D-1}$. So $s$ and the $D-1$ pieces $C_1,\dots,C_{D-1}$ lie in one class, which gives $D\le K$. The pieces are aligned: $s\mathbf 1_{C_i}=s$ on $C_i\subseteq A_s$.
- The W$_\epsilon$ clause uses (F1) of line 46, Proposition 5 (Correct, referee 51): $|T_{Q,\lambda}|<e+\epsilon n$, so $D<e+\epsilon n$. This concerns $T$ containing all $D$ pieces; partial use of the identity is not covered, as stated.

Inheritance paragraph. For $F=A_s\cap A_{s'}$ aligned ($\rho=0$), each $v\in V_F$ carries $2^{n-d_s-d_{s'}+D_F}$ common stabilizers out of $2^{n-d_s}$ ([[S34250]](b)), so the fraction is $2^{D_F-d_{s'}}$. Also $d_{s'}-D_F=\dim(V_s+V_{s'})-d_s\le n-d_s$. So pigeonhole forces a common Pauli for $s$ and $K$ partners once $k>(K-1)2^{n-d_s}$. "Only when" is a statement about this pigeonhole, not a theorem that sharing cannot otherwise be forced. Wording only.

**Proposition 1.7.**
- Left inequality: trivial.
- Right inequality: $\frac12(1-Z^{\otimes n})s$ is a Pauli projection of a stabilizer state, hence a stabilizer state or $0$, and it is unchanged on odd $x$. For odd $s$, $\frac12(1+i\cdot i^{|x|})$ is $1$ at $|x|\equiv3$ and $0$ at $|x|\equiv1$, so $s\mathbf 1_M=\frac12s+\frac i2Ss$. Then $\sum c_ss\mathbf 1_M=\delta_{n,3}\mathbf 1_M=\delta_{n,3}$, with at most $2|T|$ terms.
- Remark, no fix: "Lemma 1.1, Theorem 1.4 and Proposition 1.6 are statements about the $M$-problem" is loose for Proposition 1.6, which concerns stabilizer classes, not values on $M$. Interpretive only.

### 1.5 S34557 (E-simple question) and Proposition 1.9

**S34557: well posed and open; Correct with fixes (Description).**
- The class is nonempty. The trivial decomposition into $\binom n3$ basis states lies in it.
- The class also contains cheaper decompositions. On a 6-set $B$ the odd vectors have weights $1,3,5$, so by [[S34132]] $\frac12\mathbf 1_{A_B}+\frac i2S\mathbf 1_{A_B}=\mathbf 1_{\binom B3}$, two terms with supports inside weight $\le6$. A near-complete packing of 6-sets meeting pairwise in $\le2$ points (Rödl's theorem), plus $o(n^3)$ leftover basis states, gives $(\frac1{10}+o(1))\binom n3$ terms, and no support meets $E$.
- Such E-free decompositions are always cubic (PROVED, fix card S34672). If $A_s\cap E=\emptyset$ and $A_s$ (odd, dimension $d$) covers a triple, then $A_s\cap M=A_s\cap\Lambda_3$. So $2^{d-2}\le|A_s\cap M|\le\sum_{j\le3}\binom dj$, which forces $d\le9$ and $t_3(s)\le130$. Hence $|T|\ge\binom n3/130$. A term with even points is handled the same way after passing to the odd half of its support, of dimension $d-1$. So S34557 concerns only the E-points of multiplicity exactly 2. This is the regime of Corollary 1.5, and it is consistent with the file.
- Fix (Description). The sentence "an $O(n^4)$ bound on the number of weight-7 points of an odd flat avoiding weight 3 would make it $\Omega(n^3)$" rests on a false premise. Take a partition $[n]=B_1\sqcup\dots\sqcup B_5$ and $F=\{x:\sum_{i\in B_j}x_i=1,\ j\le5\}$. $F$ is a flat (codimension 5) of odd vectors of weight $\ge5$, so it avoids $\Lambda_1\cup\Lambda_3$. With $|B_j|=b=\frac n5$, $|F\cap\Lambda_7|=5\binom b3b^4=(\frac{5}{6\cdot5^7}+o(1))n^7=(\frac{4200}{78125}+o(1))|\Lambda_7|$, about $5.4\%$ of $\Lambda_7$ (fix card S34671). So the uncarded sub-question has the answer $\Theta(n^7)$, a constant fraction, and the counting route to $\Omega(n^3)$ for the "$\mathbf 1_{\rm odd}$ plus partners" construction is void. Whether that construction can be made $o(n^3)$ is open: it needs a partition of the $E$-points by $\Lambda_3$-avoiding flats whose other junk can be cancelled without touching $E$. I did not settle it. "I know no E-simple decomposition with $o(n^3)$ terms" stands as a statement of ignorance.
- "A positive answer is W$_\epsilon$-strength (indeed quadratic) for this class" should read "a positive answer is the quadratic bound restricted to this class". W$_\epsilon$ is a window statement about $\chi(D^n_3)$ and does not restrict to a class.

**Proposition 1.9 (PROVED part): Correct.**
- $\varphi(x)/\varphi(x+v)$ is a constant times $(-1)^{w\cdot x}$, since $L(x)-L(x+v)$ and $q(x)+q(x+v)$ are constant and affine respectively. So $U_v$ is a scalar times a Pauli with $X$-part $v$.
- $U_v\varphi=\varphi$, so $U_v^2=I$ and $U_v$ is Hermitian. Also $U_v(\varphi\mathbf 1_A)=\varphi\mathbf 1_{A+v}$, so $T_{U_v,+1}=\{s:v\in V_s\}$.
- Conversely, $Qs=\lambda s$ with $X$-part $v$ forces $A_s+v=A_s$. So every class lies in $\{s:v\in V_s\}$.
- $S\varphi=i^{|x|}\varphi$ is again a phase function ($i^{|x|}=i^{x_1\oplus\dots\oplus x_n}(-1)^{e_2}$ on all of $\mathbb F_2^n$), and $SU_vS^\dagger$ has $X$-part $v$. The $2K$ converse is the union bound.

**Bullet 1 (tile packings coherent up to the sieve): Correct.** $-\frac12(-1)^{e_2}\mathbf 1_A=\frac i2S\mathbf 1_A$ on odd vectors. The multiplicity $\approx\frac n5$ inherits line 46's near-complete-packing SKETCH.

**Bullet 2 (SKETCH): wrong as written for $\varphi=1$; fix.**
- In a large set each triple lies in exactly one $A_\pi$. So $\sum_\pi c_\pi\mathbf 1_{A_\pi}=\delta_{n,3}$ forces every $c_\pi=1$, and the value at $\mathbf 1\in E$ is $n-2\ne0$. A $\varphi=1$ coherent large set of Hamming halves is therefore never a decomposition, and it is excluded by one linear equation at one point of $E$. That is the opposite of "far outside the range of the local tools". For general $\varphi$, $\varphi$ must be constant on every block's triple set $A_\pi\cap\Lambda_3$, which is very restrictive.
- Fix: replace the bullet by "the integral Hamming families meet the direction-multiplicity condition, so diversity alone does not exclude them; in the coherent class with $\varphi=1$ a large set is excluded at once by the equation at $\mathbf 1$, and whether coherent families with repeated coverage can decompose $\delta_{n,3}$ with $O(n)$ terms is a restricted case of HW ([[S33565]])". The "Barrier status" paragraph after it is unaffected for the non-coherent Hamming families.

## 2 Fix cards

In `cards-66/`, ids S34670–S34672 used, S34673–S34699 unused.
- **S34670** (proposition, PROVED). At a slow step ($\Delta_5(n)<\epsilon n$), CR at $n$ is equivalent to $f(n)\ge cn^2$. The numerical disjunction "$f(n)\ge cn^2$ or $\Delta_5(n)\ge\epsilon n$" already gives $\min(c,\frac\epsilon{10})n^2-C$. So CR (some constants), the disjunction, and the quadratic third layer are equivalent, and the shared-Pauli clause of CR is never used positively. Also records the scaled-system barrier for CR.
- **S34671** (proposition, PROVED). Five-block parity flats are odd, avoid $\Lambda_1\cup\Lambda_3$, and contain $(\frac{4200}{78125}+o(1))\binom n7$ weight-7 points. This answers line 62's uncarded sub-question ($\Theta(n^7)$, not $O(n^4)$).
- **S34672** (proposition, PROVED). If no support meets $E$, every covering term has odd part of dimension $\le9$ and $\le130$ triples, so $|T|\ge\binom n3/130$. The E-free class is $\Theta(n^3)$ (upper bound $(\frac1{10}+o(1))\binom n3$ via 6-set sieve blocks and Rödl packings, Description).

Text fixes for the coordinator (Descriptions only; no Statement changes):
- S34555 Description. Add the reading of S34670. Replace "the fractional odd-Hamming system of [[S33951]] is diverse at weight $n-2$" by the scaled system $\bar T_W$, $W=c_0(n-1)^2$, $c_0<\min(c,\frac\epsilon8)$ ([[S33951]], [[S34223]]).
- S34557 Description. Delete "an $O(n^4)$ bound on the number of weight-7 points ... would make it $\Omega(n^3)$" (false premise, S34671). Replace "W$_\epsilon$-strength (indeed quadratic)" by "the quadratic bound in this class". Cite S34672 (the E-free subclass is cubic).
- Route file, Proposition 1.9, Bullet 2. Replace as in Section 1.5. A $\varphi=1$ coherent large set is excluded by the single equation at $\mathbf 1$.
- Optional. S34552(d) holds with $\frac{n+8}2$ in place of $\frac{n+9}2$ ($H_s$ consists of even vectors). S34553's "only when" refers to the pigeonhole bound only.

## Hand-back

Referee line 66 on line 62 (collective rigidity). By hand; no 2-adic, nothing NORM-BASED.
- S34556 (CR $\Rightarrow$ quadratic, $n^{1+\delta}$ form, W$_\epsilon\Rightarrow$ CR, converse): **Correct**.
- S34555 (CR): **well posed, open, equivalent to the quadratic bound; Correct with fixes (Description)**. By S34101(a) its clause is impossible at every slow step, so its used content is "$f(n)\ge cn^2$ or $\Delta_5(n)\ge\epsilon n$" (S34670). It is a proof template, not a weakening. Barrier needs the scaled system. Tile packings are cubic (out of scope); Hamming families are not known decompositions.
- S34550 (Lemma 1.1, Corollary 1.2): **Correct**.
- S34551 (Lemma 1.3; Dickson weights, binary-digit count): **Correct**. The argument needs $h\ge3$.
- S34552 (Theorem 1.4, Corollary 1.5 incl. (d)): **Correct** ($\frac{n+8}2$ also works).
- S34553 (Proposition 1.6; fraction $2^{\dim F-d_{s'}}$): **Correct**.
- S34554 (sandwich $\chi_M\le\chi\le2\chi_M$): **Correct**.
- S34557 (E-simple question): **well posed, open; Correct with fixes (Description)**. The $O(n^4)$ premise is false: five-block flats hold $\approx5.4\%$ of $\Lambda_7$ (S34671). E-free decompositions are cubic, $\ge\binom n3/130$ (S34672).
- Proposition 1.9: **PROVED part Correct**; Bullet 1 Correct. **Bullet 2 (SKETCH) wrong for $\varphi=1$**: a coherent Hamming large set has all $c_\pi=1$ and fails at $\mathbf 1$. Fix text in Section 1.5.
- Fix cards in `cards-66/`: S34670, S34671, S34672 (S34673–S34699 unused).
