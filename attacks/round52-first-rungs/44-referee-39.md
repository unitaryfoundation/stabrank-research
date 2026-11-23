# Referee line 44 (round 52, wave 4): review of line 39

Status: DONE. Every proved claim of line 39 checks (S33800, S33801, S33802, S33804, S33805, Lemma 1.5); TD (S33803) is well posed and not trivially false. Two cards in `cards-44/`: S33950 sharpens the skip state of S33801(iv) to a character twist and reduces SK to $2(\lfloor N/2\rfloor+1)$ explicit states; S33951 scales the Hamming barrier so that it blocks TD even with quadratic floors (the card's own reading of S33805 overreaches as written). No 2-adic arguments, no computation.

Object: `39-twist-rigidity.md`, cards `cards-39/` S33800–S33805, and the uncarded Lemma 1.5 (skip-state bounds). Fix cards (if any) in `cards-44/`, ids S33950–S33979.

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave4.md`; line 39 in full; its cards S33800–S33805.
- Background: line 31 in full, its referee `36-referee-31.md` in full; cards S33561, S33563 (`cards-31/`), S33710 (`cards-36/`), S33286, S33292, S33281 (`cards-15/`), S33421 (`cards-25/`).
- Ledger: [[S0316]], [[S0373]], [[S0302]], [[S0312]], [[S0311]], `TEMPLATE.md`. INDEX grepped for stabilizer-sharing statements (none).

Everything below is checked by hand, independently of the author's text; no computation. Notation of line 39: $f_k(n)=\chi(D^n_k)$, $\iota(m)=f_3(m+1)-f_3(m)$, $\Delta_j(n)=f_3(n)-f_3(n-j)$.

## 1 S33804 (TD implies the quadratic third layer) and S33803 (TD)

### 1.1 S33804: Correct

The only input from line 39 is S33801(ii) at $k=3$, checked in Section 2.1 below: for $T$ decomposing $\delta_{n,3}$ and $Q$ Hermitian of $X$-weight $\ge4$, $|T_{Q,\lambda}|\le|T|-f_3(n-4)$.

Dichotomy. Let $T$ be optimal for $\delta_{m+1,3}$, $|T|=f_3(m+1)$.
- Not $\epsilon m$-diverse: some $(Q,\lambda)$, $X$-weight $\ge4$, has $|T_{Q,\lambda}|>\epsilon m$. Then $\epsilon m<f_3(m+1)-f_3(m-3)=\sum_{j=0}^{3}\iota(m-j)$. Checked (the telescoping has exactly the four increments $\iota(m),\dots,\iota(m-3)$).
- $\epsilon m$-diverse: S33803 applies to $T$ itself and gives $f_3(m+1)\ge f_3(m)+\epsilon m$, i.e. $\iota(m)\ge\epsilon m$; since all $\iota\ge0$ ([[S0314]], restriction), the four-term sum is $\ge\epsilon m$.

Summation. For $m_1\le m\le n-1$ add $\sum_{j\le3}\iota(m-j)\ge\epsilon m$. On the left each $\iota(l)$, $m_1-3\le l\le n-1$, occurs at most four times, and $\sum_{l=m_1-3}^{n-1}\iota(l)=f_3(n)-f_3(m_1-3)\le f_3(n)$. On the right $\epsilon\big(\binom n2-\binom{m_1}2\big)$. So $f_3(n)\ge\frac\epsilon8n(n-1)-O(1)=\frac\epsilon8n^2-O(n)$, with the $O$ depending only on $\epsilon,m_1$. Checked.

Transfer. Given $M$, put $n=\lfloor M/4\rfloor+1$, so $4n-4\le M<4n$. [[S0302]] gives $\chi(T^{\otimes(4n-4)})\ge f_3(n)$; monotonicity of $\chi(T^{\otimes M})$ in $M$ holds because $\langle0|T\rangle\ne0$, so applying $\langle0|$ to one copy (a stabilizer map) sends a decomposition of $T^{\otimes M}$ to one of a nonzero multiple of $T^{\otimes(M-1)}$. With $n\ge M/4$: $\chi(T^{\otimes M})\ge\frac\epsilon8\cdot\frac{M^2}{16}-O(M)=\frac\epsilon{128}M^2-O(M)$. Checked; the constant $\frac\epsilon{128}$ is right. `concludes: [S33281]` is right ($\Omega(n^2)$ is superlinear).

Remarks (no fix needed). (a) Same $\epsilon$ in hypothesis and conclusion is no loss: TD$_\epsilon$ implies TD$_{\epsilon'}$ for $\epsilon'<\epsilon$ (a smaller sharing bound is a stronger hypothesis, a smaller increment a weaker conclusion). (b) The proof uses TD only at those $m$ where the optimal decomposition is diverse, and only through the sum; a version of TD for a set of $m$ of positive lower density in every $[N/2,N]$ would still give $\Omega(n^2)$. (c) Novelty against the published $\Omega(M^2/\log M)$ is as stated; the reduction itself is two lines on top of S33801(ii).

### 1.2 S33803 (TD): well posed and not trivially false

Well-posedness. Every quantity is defined: Hermitian Paulis with $X$-weight (positions with $X$ or $Y$), the sets $T_{Q,\lambda}$, and $f_3(m)$. The class of $\epsilon m$-diverse decompositions is nonempty for every $m$ (the $\binom{m+1}3$ basis states have no non-diagonal stabilizer). The statement is monotone in $\epsilon$ as in 1.1(a), so "there is $\epsilon>0$" is the right quantifier.

Relation to IL3. If [[S33292]] holds with $\epsilon_0$, then every $T$ has $|T|\ge f_3(m+1)\ge f_3(m)+\epsilon_0f_2(m)\ge f_3(m)+\frac{\epsilon_0}3m$ for $m\ge3$ ([[S0311]]: $f_2(m)\ge\frac{m-1}2$), so TD$_{\epsilon_0/3}$ holds. TD is strictly about one Pascal step and makes no claim on non-diverse decompositions, so it is weaker than IL3. Checked.

Tests (hand checks).
- $m=5$ (plateau). $f_3(6)=f_3(5)=2$, so $\iota(5)=0$ and TD's conclusion fails for every 2-term decomposition $T$ of $\delta_{6,3}$. The hypothesis excludes them: $X^{\otimes6}\delta_{6,3}=\delta_{6,3}$, so by [[S0316]] (Lean `symmetry_terms_eq`: the sign of each term is the sign of the target) both terms satisfy $X^{\otimes6}s=s$, and $|T_{X^{\otimes6},+1}|=2>5\epsilon$ for $\epsilon<\frac25$. This is also a tight instance of S33801(ii): $2\le\Delta_4(6)=f_3(6)-f_3(2)=2$.
- $m=6$. The tile $\delta_{7,3}=\frac12\mathbf 1_{O_7}-\frac12(-1)^{\binom{|x|}2}\mathbf 1_{O_7}-|1^7\rangle$ ([[S0312]] without the pendant edge; weights $1,3,5,7$ get $0,1,0,1$). It is $1$-diverse (Section 6.1) and has $3=f_3(6)+1$ terms, so TD holds at $m=6$ iff $\epsilon\le\frac16$. No conflict, TD is asymptotic.
- Tile packings. A packing of $K^{(3)}_{m+1}$ by $36$-edge tiles plus leftover basis states is $1$-diverse at $X$-weight $\ge4$ (Section 6.1), so it lies in TD's class. It has $|T|=3t+r\ge\frac1{12}\binom{m+1}3$ terms ($36t+r=\binom{m+1}3$). It violates TD at $m$ only if $f_3(m)>|T|-\epsilon m$, i.e. only if $f_3(m+1)-f_3(m)<\epsilon m$ while $f_3(m+1)$ is within $\epsilon m$ of the packing value, cubic. Nothing known gives or excludes this, so packings neither refute TD nor test it sharply.
- No construction refutes TD: a refutation at $m$ needs a diverse decomposition of $\delta_{m+1,3}$ with fewer than $f_3(m)+\epsilon m$ terms. With the proved lower bound $f_3(m)\ge\lceil m/2\rceil$ ([[S33280]]), a certified refutation would need an upper bound $f_3(m+1)<(\frac12+\epsilon)m+1$, far below every construction (cubic, [[S0312]]).
- Symmetries do not trivialize the hypothesis: the Clifford symmetries of $\delta_{n,3}$ that I found (permutations, $Z^{\otimes n}$, $G=\prod_{a<b}CZ_{ab}$ and $S^{\otimes n}$, the last two up to a phase) conjugate Paulis without changing $X$-weight, so they keep sharing numbers. Splitting a term $s=\Pi^+_{Z_i}s+\Pi^-_{Z_i}s$ at $i\in$ supp$_X(Q)$ removes it from $T_{Q,\lambda}$ but costs one term each, so diversifying a non-diverse optimal $T$ costs up to $\Delta_4$ terms. No cheap reduction of the non-diverse case to the diverse one exists along these lines, which is consistent with the dichotomy.

Verdict S33803: **well posed**, not trivially false, implied by IL3, open. Recommended Description addition: "TD can fail at isolated $m$ without affecting S33804 if the optimal decomposition there is non-diverse; at $m=5$ the plateau decomposition shares $X^{\otimes6}$."

## 2 S33801 (stabilizer-sharing bound) and S33802 (few twists)

### 2.1 S33801: Correct (one refinement, card S33950)

Main inequality. $\Pi=\frac12(I-\lambda Q)$ is a Pauli projector: on a stabilizer state $s$ it gives $0$ ($Qs=\lambda s$), $s$ ($Qs=-\lambda s$), or $\frac1{\sqrt2}$ times a stabilizer state ($Q$ anticommutes with an element of Stab$(s)$). So $\Pi\delta=\sum_{s\notin T_{Q,\lambda}}c_s\Pi s$ and $\chi(\Pi\delta)\le|T|-|T_{Q,\lambda}|$. Checked.

Write $Q=\omega X^SZ^z$, so $Q|x\rangle=\omega(-1)^{z\cdot x}|x+S\rangle$ and $Q\delta_{n,k}$ is supported on $\Lambda_k+S$.
- (i) $w$ odd: $\Lambda_k+S$ has the other parity; the sector projector $\frac12(I+(-1)^kZ^{\otimes n})$ maps $\Pi^\pm_Q\delta$ to $\frac12\delta$. So $\chi\ge f_k(n)$. Checked. (This is the projection lemma plus parity; "this case is [[S0316]]" is right in substance: for optimal $T$ it is S0316's parity clause.)
- (ii) $w\ge k+1$, $S'\subseteq S$, $|S'|=k+1$: a point $y=x+S$ with $y_{S'}=0$ has $x_{S'}=\mathbf 1$, impossible for $|x|=k$. So $\langle0_{S'}|\Pi^\pm_Q\delta=\frac12\delta_{n-k-1,k}$ and $\chi\ge f_k(n-k-1)$ (zero when $n-k-1<k$). Checked. Consistency: at $n=6$, $k=3$, $Q=X^{\otimes6}$ fixes $\delta_{6,3}$ and the restriction is $\delta_{2,3}=0$, as it must be (Section 1.2, first test).
- (iii) $w=k$ even: $\langle0_S|Q\delta=\omega(-1)^{z\cdot1_S}|0\rangle$, the image of $x=\mathbf 1_S$ only; so $\chi\ge f_k(n-k)-1$. Checked.
- (iv) $w$ even, $2\le w<k$: $\langle0_S|Q\delta$ comes from $x=\mathbf 1_S+y$, $y$ of weight $k-w$ off $S$, with phase $\omega(-1)^{z\cdot1_S}(-1)^{z'\cdot y}$, $z'=z|_{[n]\setminus S}$. So the skip state is $\frac12(\delta_{n-w,k}\pm c\,Z^{z'}\delta_{n-w,k-w})$ with $c=\omega(-1)^{z\cdot1_S}\in\{\pm1,\pm i\}$. Checked, and sharper than stated: $\gamma$ is not an arbitrary unimodular weighting of $\Lambda_{k-w}$ but a constant times a $Z$-character. Card **S33950** records this and its consequence for SK (Section 5).

Layer-3 consequence: $|T_{Q,\lambda}|\le e+f_3(n)-f_3(n-4)$ for $X$-weight $\ge4$ (case (ii); for odd $X$-weight $\ge5$ case (i) gives $\le e$). No term of an optimal decomposition is stabilized by a Pauli of odd $X$-weight: case (i) at $e=0$. Layer-2 consequence: odd $w$ gives $\le e$, $w=2$ gives $\le e+\Delta^{(2)}_2(n)+1$, $w\ge3$ gives $\le e+\Delta^{(2)}_3(n)$; all are $\le e+\Delta^{(2)}_3(n)+1$. Checked. Novelty: no ledger card states a sharing bound for non-diagonal stabilizers (INDEX grep); the content is the projection lemma evaluated at four restrictions, which is a small step, but the statement is new and correct.

Description of S33801, wording: the Lemma 1.5 bound quoted there omits the third term $f_2(N-1)-1$; add it, and cite S33950 for the character form of $\gamma$.

### 2.2 S33802: Correct

Partition: a term with $u_s=0$ has $x_0\equiv1$ ($T''$), one with $v_s=0$ has $x_0\equiv0$ ($T'_0$), all others are straddlers and lie in some $T_{Q_g,\lambda_g}$ by hypothesis. Bounds: $\langle0|_0$ kills exactly $T''$ and maps $\delta_{m+1,3}$ to $\delta_{m,3}$, so $|T''|\le|T|-f_3(m)$; $\langle1|_0$ kills $T'_0$ and gives $\delta_{m,2}$, so $|T'_0|\le|T|-f_2(m)$; S33801(ii) at $n=m+1$ gives $|T_{Q_g,\lambda_g}|\le|T|-f_3(m-3)$. The union bound (overlaps only help) gives $|T|\le(p+2)|T|-f_3(m)-f_2(m)-pf_3(m-3)$. Checked. At $|T|=f_3(m+1)$: $(p+1)f_3(m+1)-f_3(m)-pf_3(m-3)=(p+1)\iota(m)+p\Delta_3(m)$, $\Delta_3(m)=\sum_{l=1}^3\iota(m-l)$. Checked. $p=0$ is the plain Pascal bound $f_3(m+1)\ge f_3(m)+f_2(m)$ for decompositions without straddlers, as it should be.

Corollary 1.3. (a) $p\le P$ and $\iota,\Delta_3\ge0$ give $(P+1)\iota(m)+P\Delta_3(m)\ge f_2(m)$. Summing over $m_0\le m<n$: $\sum\iota\le f_3(n)$, $\sum\Delta_3\le3f_3(n)$, so $(4P+1)f_3(n)\ge\sum_{m=m_0}^{n-1}f_2(m)$; the terms $m<m_0$ of IIL3's sum are a constant, absorbed into $C$. With $f_2(m)\ge\frac{m-1}2$: $\sum_{m=m_0}^{n-1}\frac{m-1}2=\frac{(n-m_0)(n+m_0-3)}4$. Checked, constants right. "$P=o(n)$ gives superlinear": with $P=\max_{m<n}p(m)=o(n)$ the bound is $\gtrsim n^2/(16P)$. Checked. (b) $\sum_{m<N}(\iota+\Delta_3)\le4f_3(N)\le4\Lambda N$, so fewer than $N/2$ values of $m$ have $\iota+\Delta_3>8\Lambda$; at the others $f_2(m)\le(p+1)(\iota+\Delta_3)\le8\Lambda(p+1)$. Checked ($p(m)=\infty$ is allowed when no admissible cover exists, e.g. when some straddler has no stabilizer of $X$-weight $\ge4$; the statements stay true).

Description of S33802, wording: "the classes are co-twisted families" holds only for $Q_g$ with $X$ or $Y$ at the sliced qubit; the theorem allows any $Q_g$ of $X$-weight $\ge4$ (for instance $I\otimes g$ or $Z\otimes g$ inherited from a shared stabilizer $g$ of the slice terms). Recommended: "for instance co-twisted families ...". `uses` lists [[S0311]], which only the consequences need; harmless.

## 3 S33800 (twists are shared stabilizers): Correct

(a) With $\sigma_\mu=\mu|1\rangle\langle0|+\mu^{-1}|0\rangle\langle1|$: $\sigma_1=X$, $\sigma_{-1}=-X$, $\sigma_i=i|1\rangle\langle0|-i|0\rangle\langle1|=Y$, $\sigma_{-i}=-Y$. Checked. $(\sigma_\mu\otimes P)(|0\rangle u+|1\rangle v)=\mu^{-1}|0\rangle Pv+\mu|1\rangle Pu$; equality with $s$ is $v=\mu Pu$ together with $u=\mu^{-1}Pv$, and the second follows from the first since $P^2=I$. So the equivalence needs only $P$ Hermitian. Checked directly, without the controlled-Pauli conjugation (which I also checked: $C_P(|1\rangle\langle0|\otimes I)C_P^\dagger=|1\rangle\langle0|\otimes P$, $C_P(|0\rangle\langle1|\otimes I)C_P^\dagger=|0\rangle\langle1|\otimes P^\dagger$). Conversely every $g\in\mathrm{Stab}(s)$ with $X$ or $Y$ at $0$ has this form: $g$ is Hermitian (it has eigenvalue $1$), so $g=\pm X\otimes P$ or $\pm Y\otimes P$ with $P$ Hermitian, i.e. $\sigma_\mu\otimes P$. Coset count: the elements with $I$ or $Z$ at $0$ form the kernel of "$X$-part at $0$", of index $2$ because $V_s$ has a vector with $v_0=1$ ($u,v\ne0$); so $2^{n-1}$ elements in each. Checked. Note: $(\mu,P)$ and $(-\mu,-P)$ give the same operator and the same $v$, so pairs map $2$-to-$1$ onto the coset if signed $P$ are counted; harmless.

(b) The $X$-parts of Stab$(s)$ are exactly $V_s$ (an element with $X$-part $v$ maps $A_s$ to $A_s+v$; conversely $|\mathrm{Stab}(s)|=2^n=|V_s|\,|V_s^\perp|$ and the diagonal elements are $\pm Z^z$, $z\in V_s^\perp$, so each $v\in V_s$ occurs). Weight $2$ with $v_0=1$ is $e_0+e_i$, i.e. equal column labels (line 31, Lemma 1.2(i)). Even and distance $\ge3$ give $d_0\ge4$. For $A_H$: given $0$, choose $a\ne0$ and $b\notin\{0,a\}$ off the line through $0,a$; then $g_c=g_0+g_a+g_b$ is nonzero and $c\notin\{0,a,b\}$, so $e_0+e_a+e_b+e_c\in V_H$ and $d_0=4$. Checked ($n\ge7$).

(c) $x+x'\in V_s$, $(x+x')_0=1$, $|x+x'|\le6$. Checked. The contrapositive in the route file uses "$\ge8$"; for odd terms (even $X$-weights) this is the same as "$\ge7$", which is the general contrapositive. Fine.

Novelty: (a) is [[S0373]](2)–(3) read as a statement about stabilizer groups; it is a reformulation, correct and useful. Kind "lemma" is right.

## 4 S33805 (the fractional Hamming system is diverse)

### 4.1 Statement: Correct

Uniform weight over distinct relabelings is the push-forward of the uniform measure on $S_n$ (the automorphism group $GL(k,2)$ of the Hamming code preserves its odd half), so weights are $(n-2)\Pr_\pi[\cdot]$.
- $Q$ can stabilize $\pi(s_H)$ only if its $X$-support $S$ lies in $\pi(V_H)$, $V_H=C\cap E_n$ the even Hamming subcode (distance $4$, even). So odd $X$-weight and $X$-weight $2$ give $0$. Checked. For $S\in\pi(V_H)$ a fixed $Q$ stabilizes only if its $Z$-part is in one coset of $\pi(V_H)^\perp$, so $\Pr[S\in\pi(V_H)]$ is an upper bound, which is all that is claimed.
- Weight enumerator. MacWilliams from the simplex code ($n$ words of weight $\frac{n+1}2$): $W_C=\frac1{n+1}\big[(x+y)^n+n(x+y)^{(n-1)/2}(x-y)^{(n+1)/2}\big]$, which is the file's form since $(x-y)^{(n+1)/2}(x+y)^{(n-1)/2}=(x-y)(x^2-y^2)^{(n-1)/2}$. The coefficient of $y^w$, $w$ even, is $A_w=\frac1{n+1}\big[\binom nw+(-1)^{w/2}n\binom h{w/2}\big]$, $h=\frac{n-1}2$. Checked; sanity at $n=15$: $A_4=\frac{1365+15\cdot21}{16}=105$ and (odd formula) $A_3=\frac{455+15\cdot7}{16}=35$, the known values.
- Bound. $\binom h{w/2}^2\le\binom{2h}w=\binom{n-1}w$ (one term of Vandermonde), $\binom nw=\frac n{n-w}\binom{n-1}w$, so $n\binom h{w/2}\le\binom nw$ iff $(n-w)^2\le\binom{n-1}w$ suffices. $n$ odd, $w$ even, so $w\in\{n-1,n-3\}$ or $4\le w\le n-5$: $w=n-1$ gives $1\le1$; $w=n-3$ gives $\binom{n-1}2\ge9$; otherwise $\binom{n-1}w\ge\binom{n-1}4\ge(n-4)^2$ (unimodality; $1001\ge121$ at $n=15$, and the ratio grows). Checked. So $A_w/\binom nw\le\frac2{n+1}$ and the weight is $\le\frac{2(n-2)}{n+1}<2$. ($A_{n-1}=0$ since $h$ is odd; consistent.)
- Diagonal: $V_H^\perp$ = simplex code $+\langle\mathbf 1\rangle$, nonzero weights $\frac{n\pm1}2$ and $n$, minimum $\frac{n-1}2\ge7>3$. Checked; at $n=7$ the lines are dual words, so $n\ge15$ is needed and stated.

### 4.2 Description and route-file reading: Correct with a scope fix (card S33951)

Correct: with floors $F\le n-4$ the system satisfies every sharing constraint of S33801 together with the covering and slice constraints of line 31 at total weight $n-2$, so these constraints give no absolute lower bound above $n-2$ (at $n=2^k-1$; at other lengths S33710's shortening gives the same with weight $<2n$, and the shortened copies are still diverse: $X$-supports must lie in $\pi(V_H)$, so the sharing weight is still $\le\frac{2(2^k-3)}{2^k}<2$).

Overreach: "TD, like HW, cannot be proved from these linear constraints" does not follow from the statement as written. TD's conclusion is relative, $|T|\ge f_3(m)+\epsilon m$, and an argument may feed in the true floors $f_3(m)$, $f_3(m-3)$, possibly superlinear by induction. Then $\bar T$ (weight $n-2$) violates the restriction floor $|T|\ge f_3(m)$ as soon as $f_3(m)>n-2$ and is excluded for trivial reasons; with floors $\le n-4$, on the other hand, TD's conclusion $f_3(m)+\epsilon m$ exceeds the weight $n-2=m-1$ of $\bar T$ only if $f_3(m)>(1-\epsilon)m-1$. So the literal barrier bites TD only in the window $(1-\epsilon)m-1<f_3(m)\le m-3$.

The fix (PROVED here, card S33951) is to scale. Let $W\ge n-2$ and $\bar T_W=\frac W{n-2}\bar T$. Then (a) every target point has cover weight $\frac W{n-2}\ge1$; (b) every copy meets every subcube $\{x_J=\beta\}$ with $|J|\le\frac{n-3}2$ (the coordinate functionals on $J$ are independent on $V_H$, since $V_H^\perp$ has no nonzero word of weight $\le\frac{n-3}2$, so $A_H\to\mathbb F_2^J$ is onto); so no restriction of codimension $\le\frac{n-3}2$ kills any copy; (c) sharing weights scale: $0$ (odd, $2$, diagonal of weight $\le3$) and $\le\frac{2W}{n+1}$ ($X$-weight $\ge4$). Take $m=n-1$ and $W=f_3(m)$. Then $\bar T_W$ satisfies covering, every restriction floor $\le W$ (these are $f_3(m)$, $f_3(m+1-|J|)$, $f_2(m)$, $f_1(m-1)$, $1$, the pair-cut floor $f_3(m-1)$), and every sharing constraint at $X$-weight $\ge4$ with floor $f_3(m-3)$ provided $\Delta_3(m)\ge\frac2{n+1}f_3(m)$; it is $\epsilon m$-diverse provided $f_3(m)\le\frac\epsilon2(n^2-1)$; and its weight is $f_3(m)<f_3(m)+\epsilon m$. The side conditions ($f_2(m)\le f_3(m)$, $\Delta_3(m)\ge\frac{2}{n+1}f_3(m)$, $f_3(m)\le\frac\epsilon2(n^2-1)$) hold in every smooth scenario $f_3(j)\approx cj^2$ with $c<\frac\epsilon2$, which is consistent with the conclusion of S33804 itself. So covering, slice and sharing constraints cannot prove TD$_\epsilon$ even when quadratic floors are fed in by induction. This is the precise form of the line's reading, and it is stronger than what the card states.

Recommended wording for the S33805 Description: replace "So no combination of these linear constraints proves more than $n-2$ terms ... TD, like HW, needs a junk argument" by "So these constraints give no absolute bound above $n-2$; scaled to any weight $W$ the system stays feasible and $\frac{2W}{n+1}$-diverse (S33951), so they cannot prove TD even with quadratic floors; TD needs a junk argument."

## 5 Lemma 1.5 (skip-state bounds): Correct

$\sigma(N)=\min_\gamma\chi(\delta_{N,3}+\gamma)$ over $\gamma$ with $\gamma(e_a)\in\{\pm1,\pm i\}$ for every $a$ (full support on $\Lambda_1$), which is the shape produced by S33801(iv) at $k=3$, $w=2$, $N=n-2$.
- Upper bound and $f_3(N)-\lceil N/2\rceil$: $\gamma_a|e_a\rangle+\gamma_b|e_b\rangle$ with ratio a fourth root of unity is a multiple of a stabilizer state, so $\chi(\gamma)\le\lceil N/2\rceil$ (and $=$, by the weighted $W$ bound [[S0311]] at $k=1$); subadditivity both ways. Checked.
- $f_2(N-1)-1$: $\langle1|_a$ maps $\delta_{N,3}+\gamma$ to $\delta_{N-1,2}+\gamma_a|0^{N-1}\rangle$. Checked.
- $\frac12f_3(N)$: $G=\prod_{a<b}CZ_{ab}$ multiplies $|x\rangle$ by $(-1)^{\binom{|x|}2}$, which is $+1$ on $\Lambda_1$ and $-1$ on $\Lambda_3$, for every $\gamma$; $\frac12(\psi-G\psi)=\delta_{N,3}$ and each term $u$ becomes $\frac12(u-Gu)$, at most two stabilizer states. Checked. $\frac12(I-G)$ is not a Pauli projector, so the factor $2$ is genuine for this argument (a diagonal Pauli $Z^z$ equal to $+1$ on all of $\Lambda_1$ is $I$, so no Pauli projector does the separation).
- "SK follows from IL3 in its $\epsilon m$ form": $\Delta_c(N)\ge c\epsilon(N-c)\ge\lceil N/2\rceil$ for large $N$ once $c\epsilon>\frac12$; the file's $c\ge\frac1\epsilon+1$ is more than enough. Then $\sigma(N)\ge f_3(N)-\lceil N/2\rceil\ge f_3(N-c)$. Checked. "Under SK, S33802 and S33804 extend to all non-diagonal Paulis with $\Delta_{c+2}$": $|T_{Q,\lambda}|\le e+f_3(n)-\sigma(n-2)\le e+\Delta_{c+2}(n)$ at $X$-weight $2$. Checked.

Refinement (PROVED here, card **S33950**). By 2.1(iv) the skip states that actually occur are $\psi_{c,z}=\delta_{N,3}+c\,Z^{z}\delta_{N,1}$, $c\in\{\pm1,\pm i\}$, $z\in\mathbb F_2^N$ (with $c$ real iff $Q$ has equal $Z$-parts at its two $X$-positions, i.e. $Q\in\pm\{X_aX_b,Y_aY_b\}Z^{z'}$). Three Clifford equivalences preserve $\chi$: permutations (only $j=|z|$ matters); $G$, which sends $\psi_{c,z}$ to $-\psi_{-c,z}$ ($G$ commutes with $Z^z$, fixes $\Lambda_1$, negates $\Lambda_3$); and $Z^{z+\mathbf 1}\delta_{N,1}=-Z^z\delta_{N,1}$, so $\psi_{c,z+\mathbf 1}=\psi_{-c,z}$. Hence the anchored classes are controlled by
$$\sigma^\ast(N)=\min\{\chi(\delta_{N,3}+c\,Z^{z_j}\delta_{N,1}):c\in\{1,i\},\ 0\le j\le\lfloor N/2\rfloor\},\qquad z_j=e_1+\dots+e_j,$$
and $\sigma(N)\le\sigma^\ast(N)$, so every bound of Lemma 1.5 holds for $\sigma^\ast$ and SK need only be proved for these $2(\lfloor N/2\rfloor+1)$ explicit states. I found no better lower bound for them: restricting to $x_{\mathrm{supp}\,z}=0$ gives the symmetric skip state $\delta_{N-j,3}+c\,\delta_{N-j,1}$, which loses half the length. The general layer-$k$ form is $\delta_{n-w,k}+cZ^{z'}\delta_{n-w,k-w}$.

## 6 Other claims

### 6.1 Section 1.7 (tile packings, SKETCH): the checks pass, and a little more holds

- $\frac12\mathbf 1_{A_B}$ ($A_B$ the odd vectors inside $B$, $|B|=7$) has direction space $E(B)$, so it is stabilized by $X^S$ for all even $S\subseteq B$, including $X_aX_b$. Checked.
- $G_BX_aG_B^\dagger=X_aZ_{B\setminus a}$, so $G_BX_aX_bG_B^\dagger=X_aZ_{B\setminus a}X_bZ_{B\setminus b}=-X_aX_bZ_aZ_b=Y_aY_b$ (using $XZ=-iY$). Checked. More generally $G_BX^SG_B^\dagger=\pm X^SZ^S$ for even $S\subseteq B$, since $\sum_{a\in S}(\mathbf 1_B+e_a)=\mathbf 1_S$.
- The two terms of one block share no Pauli of $X$-weight $\ge4$: their stabilizers with $X$-part $S$ are $\pm X^SZ^{z}$ and $\pm X^SZ^{S+z}$, $z\in E(B)^\perp=\langle\mathbf 1_B\rangle\oplus\mathbb F_2^{[n]\setminus B}$, and $\mathbf 1_S\notin E(B)^\perp$ for even $S$ with $0<|S|<7$. A correction term $|f\rangle-|\mathbf 1_B\rangle$ has $X$-part $f+\mathbf 1_B$ of weight $6$ with five points in $B$ and one outside, so it shares with no block term of another block (that would need $|B\cap B'|\ge5$). Basis states have no non-diagonal stabilizer. So packings with blocks meeting in $\le2$ points are $1$-diverse at $X$-weight $\ge4$, not only $O(1)$-diverse.
- The anchored class $T_{X_aX_b,+1}$ contains one term from each block through $\{a,b\}$, at most $\frac{n-2}5$ of them, about that many in a near-complete packing. Checked.

### 6.2 Smaller items, all Correct

- Section 1.4, "for free": $\langle0|_i$ kills the terms with $x_i\equiv1$ and leaves $\delta_{n-1,3}$; $\Pi^+_{Z_iZ_j}$ kills those with $x_i+x_j\equiv1$ and leaves $|00\rangle\delta_{n-2,3}+|11\rangle\delta_{n-2,1}$, whose $\langle0|_i$-restriction is $\delta_{n-2,3}$. So $\le e+\Delta_1(n)$ and $\le e+\Delta_2(n)$. Checked; the S33803 Description has the same bounds with $n=m+1$.
- Section 1.3, Reading: $q$ killable classes covering $T$ give $|T|\le q|T|-\sum_cR_c$. Checked. "At a linear third layer no Pauli of $X$-weight $\ge4$ is shared by more than $O(\Lambda)$ terms" for half of the $m$: that is S33801 with $\Delta_4(m+1)\le8\Lambda$ there. Checked.
- Section 2, item 1: $p\ge\frac{f_2(m)-\iota}{\iota+\Delta_3(m)}$ is S33802 rearranged. Checked.
- Section 2, item 5: $X^{\otimes5}\delta_{5,3}=\delta_{5,2}$, so the common twist $X\otimes X^{\otimes5}=X^{\otimes6}$ has defect $0$, matching $f_3(6)=f_3(5)$ and Section 1.2's first test. Checked.
- Section 1.6, last paragraph: an integral large set of odd Hamming terms with cancelling junk gives $f_3(2^k-1)\le2^k-3$, hence by monotonicity $f_3(n)<2n$ on $[2^{k-1},2^k-1]$. Checked.
- Section 1.4, last paragraph, and the Hand-back's novelty line: I found no ledger card bounding non-diagonal stabilizer sharing (INDEX grep for sharing/common stabilizer); TD and the dichotomy are new. As 1.1(c) says, the reduction is short once S33801(ii) is in hand.

## Hand-back

Referee 44 on line 39 (S33800–S33805, Lemma 1.5). All by hand; no 2-adic arguments, no numerics.
- **S33804** (TD implies $\chi(D^n_3)\ge\frac\epsilon8n^2-O(n)$, $\chi(T^{\otimes M})\ge\frac\epsilon{128}M^2-O(M)$): **Correct.** The dichotomy is right (non-diverse optimal: $\epsilon m<\Delta_4(m+1)=\iota(m)+\dots+\iota(m-3)$ by S33801(ii); diverse: $\iota(m)\ge\epsilon m$). Summing gives $4f_3(n)\ge\epsilon\binom n2-O(1)$. The transfer through S0302 with $n=\lfloor M/4\rfloor+1$ and monotonicity in $M$ is right, and so are both constants.
- **S33803** (TD): **well posed and not trivially false**; implied by IL3 (as TD$_{\epsilon_0/3}$); open. Tests: the $m=5$ plateau ($f_3(6)=f_3(5)=2$) is excluded by the hypothesis, since both terms share $X^{\otimes6}$ (S0316), which is also a tight case of S33801(ii). The $m=6$ tile is 1-diverse and needs $\epsilon\le\frac16$. Tile packings are 1-diverse, and they violate TD only if they are within $\epsilon m$ of optimal across one step. A certified refutation would need $f_3(m+1)<(\frac12+\epsilon)m+1$.
- **S33801** (sharing bound, cases (i)–(iv)): **Correct.** Case (iv) is sharper than stated: $\gamma=cZ^{z'}\delta_{n-w,k-w}$, a constant times a $Z$-character. Card **S33950**. Description: the quoted Lemma 1.5 bound omits $f_2(N-1)-1$.
- **S33802** ($(p+1)|T|\ge f_3(m)+f_2(m)+pf_3(m-3)$, Corollary 1.3: IIL3 with $\epsilon=\frac1{4P+1}$, $P=o(n)$ superlinear, $p(m)\ge\frac{m-1}{16\Lambda}-1$): **Correct**, constants included. Wording: the classes are co-twisted families only when $Q_g$ has $X$ or $Y$ at the slice.
- **S33800** (twists are shared stabilizers, $d_0$, anchored = column classes, $X$-weight $\le6$ transfer): **Correct.** It is a reformulation of S0373(2)–(3).
- **S33805** (fractional Hamming system diverse): **Statement Correct** (weight enumerator, $A_4=105$, $A_3=35$ at $n=15$; Vandermonde with cases $n-1$, $n-3$, $\le n-5$; dual minimum $\frac{n-1}2$). **Barrier reading: Correct with a scope fix.** At weight $n-2$ it bites TD only for floors $\le n-4$, since TD is relative and the floors could be large. Scaled to weight $W=f_3(m)$, the system stays feasible and $\frac{2W}{n+1}$-diverse (card **S33951**), so the linear constraints cannot prove TD even with quadratic floors.
- **Lemma 1.5** (skip-state bounds): **Correct**, all four bounds. With S33950, SK only has to be checked on the states $\delta_{N,3}+cZ^{e_1+\dots+e_j}\delta_{N,1}$, $c\in\{1,i\}$, $j\le\lfloor N/2\rfloor$.
- Section 1.7 (SKETCH): the checks pass ($Y_aY_b$ conjugation, $\frac{n-2}5$ anchored class). The two terms of a block share no $X$-weight-$\ge4$ Pauli, so packings are 1-diverse.
- Fix cards: `cards-44/S33950`, `cards-44/S33951` (S33952–S33979 unused). File: `attacks/round52-first-rungs/44-referee-39.md`.
