# Referee line 20 (round 52, wave 2): check of line 13 (`13-magic-qubit-W.md`, cards S33120–S33130)

Status: DONE. No Statement of S33120–S33130 is wrong. Correct: S33120 (Lemma 1, Lemma 2, Theorem 3, Corollary 4), S33122–S33128, S33126 (question) and Proposition 7. Correct with fixes outside the Statements: S33121 (operator order $V^{-1}$), S33124/S33125 (sets vs families), S33129 (a necessity claim in the proof of (c) is false; the Statement holds and sharpens, new card S33170), S33130 (define $u_B,w_B,f_B$). New cards S33170 (layer-constant at excess one), S33171 (weighted $W$ with origin term).

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave2.md`; the object `13-magic-qubit-W.md` (all sections) and its cards S33120–S33130.
- `cards-04/S32892` and `08-referee-04.md` Section 1.4 (verdict Correct; the operator order of $V$).
- `cards-03/S32865`, `S32869`; `cards-01/S32802`, `S32804`; `cards-03/S32866`, `S32867`; `cards-04/S32891`, `S32893`; `cards-08/S32981`.
- Ledger S0317, S0311, S0373, S0030, S0031, S0326 (definition of $\mathcal D(a,b)$: the (odd, odd) stabilizer states).
- `writeup/wstate/main.tex`, for (P1), Lemma `lem:xsparse`, (eq:weyl), Proposition `prop:weighted` (Section 1.6 below).

Notation as in the object: $\Psi_b=\phi\otimes W_b$, $B=\lceil b/2\rceil$, $e=|T|-B$, columns $s(\cdot,y)$, $R$-support $\tilde A_s$, $\tilde d_s=\dim\tilde A_s$.

## 1 Verdicts

### 1.1 S33120: Lemma 1 (axis lemma): Correct

Rechecked case by case from [[S0373]] (1), (2), $s=|0\rangle u+|1\rangle v$.
- (P): $s=|x\rangle\otimes r$; axis $Z$, constant label. Fine.
- (EX), $v=\mu X^aZ^zu$, $a\notin D_u$: $\operatorname{supp}v=A+a$ is a coset of $D_u$ different from $A$, hence disjoint; $A\cup(A+a)$ is affine of dimension $k+1$ with $A$ a hyperplane, so $[y\in A+a]$ is affine on it. $r_s=(\langle0|+\langle1|)s=\sqrt2\langle0|Hs$ is a stabilizer state (nonzero: disjoint supports). Fine.
- (EZ, Prod), $a\in D_u$: the stabilizer group of $u$ contains $\omega X^aZ^{z_0}$ with $\omega\in\{\pm1,\pm i\}$ (Hermitian with eigenvalue $1$). Then $X^aZ^zu=X^aZ^{z_0}Z^{z+z_0}u=\pm Z^{z+z_0}X^aZ^{z_0}u=\pm\omega^{-1}Z^{z+z_0}u$, so $v=\nu Z^{z'}u$ with $\nu=\pm\mu\omega^{-1}$, $\nu^4=1$. The column is $u(y)(|0\rangle+\nu(-1)^{z'\cdot y}|1\rangle)$. With $|X,x\rangle=|0\rangle+(-1)^x|1\rangle$, $|Y,x\rangle=|0\rangle+(-1)^xi|1\rangle$ the labels are $z'\cdot y+[\nu=-1]$ (axis $X$) and $z'\cdot y+[\nu=-i]$ (axis $Y$), as stated.
- The card's phrasing "nonzero multiple of the $(-1)^{\lambda_s(y)}$-eigenvector of $\sigma_s$" agrees: $Y(|0\rangle+i|1\rangle)=|0\rangle+i|1\rangle$.
- Uniqueness: a nonzero column is a multiple of exactly one of the six stabilizer states. Product criterion: all nonzero columns proportional iff same axis and same label. In case EX the label takes both values, so EX terms are entangled.

Only $\lambda_s|_{\tilde A_s}$ is unique; the file says so; the card says "an affine $\lambda_s$", which is fine since every affine function on a flat extends.

### 1.2 S33120: Lemma 2 (tests, weighted W): Correct

(i) $(Ct)(\cdot,y)=F_\sigma^{c+l\cdot y}t(\cdot,y)$ for $C=F_\sigma^c\prod_{l_j=1}\Lambda_j(F_\sigma)$, a product of commuting controlled Paulis on the one target qubit $0$, so Clifford. $F_Z=X$, $F_X=F_Y=Z$ shift the label ($Z(|0\rangle\pm i|1\rangle)=|0\rangle\mp i|1\rangle$, etc.), and Hermiticity gives $\langle\sigma,0|F_\sigma^{g}=\langle\sigma,g|$. A one-qubit stabilizer bra after a Clifford sends stabilizer states to stabilizer states or $0$. Fine.

(ii) The point the brief asks about. $(\Lambda_{\sigma,g}\Psi_b)(f_j)=\langle\sigma,g(f_j)|\phi\rangle$ and the image vanishes off the layer. In $\mathbb C^2$ the orthogonal complement of $|\sigma,x\rangle$ is the line of $|\sigma,x+1\rangle$, so $\langle\sigma,x|\phi\rangle=0$ forces $\phi\propto|\sigma,x+1\rangle$, a stabilizer state. Hence for every non-stabilizer $\phi$, every axis and every affine $g$, all $b$ weights are nonzero (two values, one on each side of the hyperplane $g=0$, or one value if $g$ is constant on the layer). Check on $\phi_2$: the six overlaps $1,2,3/\sqrt2,-1/\sqrt2,(1\mp2i)/\sqrt2$ recomputed in `08-referee-04.md` are nonzero.
- Coverage: [[S0317]] at $k=1$ is exactly $\chi(\sum_{i\le m}\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ for nonzero $\alpha_i$, refereed and in Lean (`w_weighted_lower`). [[S0311]] at $k=1$ states the same ("every nowhere-zero weighting of the layer"). Either card covers (ii).
- Remark (2) and Proposition 8 need the form with an extra $\zeta|0^b\rangle$ ($\zeta$ arbitrary). [[S0317]] History F1 says that form "has no card yet"; the Lean lemma `w_weighted_lower` cited in [[S0311]] covers it, and it also follows in one line: the Pauli projector $\frac12(\mathbb 1-Z^{\otimes b})$ kills $|0^b\rangle$, fixes every $|f_j\rangle$, and sends stabilizer states to stabilizer states or $0$. Fix F1 below (cite this, not only `prop:weighted` of the paper).

(iii) From Lemma 1, $(\Lambda_{\sigma,g}s)(y)=r_s(y)\langle\sigma,g(y)|\sigma_s,\lambda_s(y)\rangle$. Off-axis overlaps have modulus $1/\sqrt2$ after normalizing, never $0$; on-axis the bracket vanishes iff $g(y)\ne\lambda_s(y)$. So the kill condition is $\sigma=\sigma_s$ and $g=\lambda_s+1$ on all of $\tilde A_s$. Fine.

(iv) Restriction $\operatorname{Aff}(b)\to\operatorname{Aff}(\tilde A_s)$ is linear and onto, target of dimension $\tilde d_s+1$; one fibre has $2^{(b+1)-(\tilde d_s+1)}=2^{b-\tilde d_s}$ elements, a fraction $2^{-\tilde d_s-1}$ of the $2^{b+1}$ tests on the axis. Fine.

### 1.3 S33120: Theorem 3 (axis charge): Correct

- A test sends $\Psi_b=\sum c_ss$ to $\sum c_s\Lambda s$, a combination of the nonzero images, each a multiple of a stabilizer state; rank at least $B$ forces at least $B$ nonzero images, so at most $e$ kills. Double counting over the $2^{b+1}$ tests of one axis with (iv): $\sum_{\sigma_s=\sigma}2^{b-\tilde d_s}\le2^{b+1}e$. Three axes give $6e$. Correct.
- Products: the constant tests $(\sigma,c)$ are the six one-qubit stabilizer bras; by (iii) $(\sigma,c)$ kills $s$ iff $\sigma=\sigma_s$ and $\lambda_s\equiv c+1$ on $\tilde A_s$, i.e. $s$ is a product with qubit-0 factor $|\sigma,c+1\rangle$. A product has exactly one such pair, so $N_{\rm prod}\le6e$. Correct (this is the 6-bra count of [[S32892]], now for every $\phi$).
- $e\ge1$: $T\ne\emptyset$ and each $s$ is killed by $(\sigma_s,\lambda_s+1)$ (any affine extension). Correct. So $\kappa_\phi(b)\ge B+1$.
- Multisets and repetitions: the argument counts nonzero images only, so Remark (4) holds.

Hand tests (all consistent, two of them tight).
- $b=1$: $\phi\otimes|1\rangle=\alpha|0\rangle|1\rangle+\beta|1\rangle|1\rangle$, $e=1$. Axis $Z$: the four $g\in\operatorname{Aff}(1)$ split $2+2$ by $g(1)$, each killing one term; $\sum_{Z}2^{-\tilde d}=2=2e$. Tight.
- $b=2$: $|0\rangle W_2,|1\rangle W_2$, $e=1$, axis-$Z$ mass $1\le2$.
- $b=3$, $\phi_2$, block decomposition $|+\rangle u_B$, $|1\rangle w_B$, $-|0\rangle f_B$ ($u_B,w_B=W_3\pm|111\rangle$, supports the plane $y_1+y_2+y_3=1$), $e=1$. On axis $Z$, $|1\rangle w_B$ is killed iff $g$ vanishes on that plane ($g=0$ or $g=y_1+y_2+y_3+1$: $2=2^{3-2}$ tests), $|0\rangle f_B$ iff $g(111)=1$ (8 tests); no test kills both ($111$ is on the plane), as $e=1$ requires. The six bras kill one term each, three of them none.
- Corollary 4 (a) by hand: grouping a product decomposition by its six qubit-0 factors $\tau$ with counts $n_\tau$, the bra orthogonal to $\tau_0$ gives $N-n_{\tau_0}\ge B$; summing, $5N\ge6B$. Matches $\frac65B$.

Corollary 4 (b)–(d): rechecked, Correct ((d): $B+1\le\kappa_\phi(b)\le2B$ gives $2,2$ and $\{3,4\}$ at $b=1,2,3$).

Fact 0: Correct. (3) recomputed: $\mathrm{CNOT}_{1\to0}$ turns $\phi|1\rangle_1|0^b\rangle$ into $X\phi|1\rangle_1|0^b\rangle$, and the CNOTs from $R$ into qubit $1$ set qubit $1$ to $|1\rangle$ on the $|0\rangle_1|f_j\rangle$ part.

### 1.4 S33121 (Corollary 5, transfer to $\psi_{3,b}$): Correct with fixes (notation only)

- The map. Recomputed: $\Pi W_3=|100\rangle+|010\rangle+\frac12|001\rangle+\frac12|111\rangle$. Applying $\mathrm{CNOT}_{1\to2}$ first and then $\mathrm{CNOT}_{2\to3}$ gives $(|0\rangle+|1\rangle)_1\otimes(\frac12|0\rangle+|1\rangle)_2\otimes|1\rangle_3$. As an operator this is $U=\mathrm{CNOT}_{2\to3}\mathrm{CNOT}_{1\to2}=V^{-1}$, with $V=\mathrm{CNOT}_{1\to2}\mathrm{CNOT}_{2\to3}$ of [[S32892]] (operator order, as `08-referee-04.md` Section 1.4 fixed it). Applying $V$ itself gives $|110\rangle+|011\rangle+\frac12|001\rangle+\frac12|100\rangle$, not a product. So the file's "$V\Pi W_3=\dots$" and "$M=(\langle+|_1\otimes\langle1|_3)V\Pi$" should read $V^{-1}$ (fix F2). Any Clifford works for the argument, so nothing else changes. Then $\langle+|_1\langle1|_3$ (unnormalized $\langle+|$) gives $M\psi_{3,b}=\phi_2\otimes W_b$.
- Supports. $M$ acts on $L$ only, so $(Ms)(\cdot,y)=M(s(\cdot,y))$ and the $R$-support can only shrink: $\tilde d_{Ms}\le\tilde d_s$. $\Pi$ (Pauli projector), $V^{-1}$ (Clifford) and two one-qubit stabilizer bras send stabilizer states to stabilizer states or $0$.
- Counting. With $T'$ the nonzero images, $e'=e-(\#\text{killed})$, Theorem 3 (Remark 4) on $T'$ and $2^{-\tilde d}\le1$ for killed terms: $\sum_T2^{-\tilde d_s}\le6e'+(e-e')=5e'+e\le6e$. Correct.
- $\mathcal D(3,b)$ is the (odd, odd) dictionary ([[S0326]]): the $L$-projection of $\operatorname{supp}s$ lies in the plane of odd strings (dimension $2$) and the fibres are cosets of $D_s$ ([[S32891]]), so $\dim\operatorname{supp}s\le k_s+2$ and $\tilde d_s\le k_s+2$; $\sum2^{-k_s}\le4\sum2^{-\tilde d_s}\le24e$. Correct.
- Comparisons. [[S32981]] and [[S32802]] use the same excess $|T|-\lceil b/2\rceil$ ($=|T|-\chi(W_b)$), so "improves $67.2e$ to $24e$" and "$14e$ over $T_4$ to $6e$ over all $T$" are like-for-like. It also contains [[S32891]] ($\sum_{T_Z}2^{-k_s}\le24e$) with the same constant over all of $T$. Correct.
- The Description's "$\eta/48$ route" (contract with $\langle e_1|_L$, $\tilde d_s\le\dim s_{e_1}+3$): for $s\in\mathcal D(3,b)$ the slice $s_{e_1}$ has dimension $k_s$, so $2^{-\tilde d_s}\ge\frac14 2^{-\dim s_{e_1}}$ and the constant would be $\eta/24$, not $\eta/48$; for general $T$ (not in $\mathcal D(3,b)$) the $L$-projection has dimension up to $3$ and $\eta/48$ is right. Harmless (a weaker constant than true).

### 1.5 S33127, S33128 and S33122–S33125 (reductions): Correct (S33124, S33125 with a one-line fix)

The common step. $\langle0|\phi\rangle=\alpha\ne0$, so the row $S=\{u_s\ne0\}$ (a family) spans $W_b$, $|S|\le|T|$. For $u_s\ne0$, Lemma 1 gives $\tilde A_s=\operatorname{supp}u_s$ (cases P, EZ) or $\operatorname{supp}u_s\cup(\operatorname{supp}u_s+a)$ (case EX), so $\tilde d_s\le\dim u_s+1$; terms with $u_s=0$ add nonnegative mass. Hence $\sum_T2^{-\tilde d_s}\ge\frac12\sum_S2^{-\dim t}$. Correct.

S33127 (Theorem 6 (a)). If $|T|\le(\frac12+\epsilon)b$ and $b\ge m_0$: $\frac\eta2b\le6e$, so $|T|\ge B+\frac\eta{12}b$. Either way $|T|\ge(\frac12+\min(\epsilon,\frac\eta{12}))b$, uniformly in $\phi$. Then $\gamma(3,b)\ge\kappa_{\phi_2}(b)$ ([[S32892]], refereed Correct) gives $\lambda(3)\ge\frac12+\min(\cdot)$, and [[S0320]] with the split $(3,n-3)$ gives $\liminf\chi(D^n_2)/n\ge\frac12+\min(\cdot)$. `concludes` [[S33126]], [[S32893]], [[S32804]], [[S32867]]: each is implied (the bound is uniform in $\phi$, so the "every $\phi$" question S33126 is answered too). Correct.
- Constants: $\beta2^{-w}/12=\beta/(12\cdot2^w)$ beats the coordinator's $\beta/(11.2+56\cdot2^w)$, and [[S32870]]'s $\beta2^{-w-2}$ is better for R2 alone, as the card says. Correct.

S33128 (Theorem 6 (b)). $|T|\le\frac b2+K$ gives $e\le K$ and row mass $\le12K$; [[S33123]] makes it exceed $12K$ for $b\ge b_K$, so $\kappa_\phi(b)>\frac b2+K$ eventually. $\chi(D^n_2)-\frac n2\ge\gamma(3,n-3)-\frac{n-3}2-\frac32$. Correct; `concludes: [S32866]` is right.

S33122, S33123 (conjectures). Well posed. Calibrations rechecked: pairings $\frac m2\cdot\frac12=\frac m4$; $W_4$-blocks $\frac m4\cdot2\cdot\frac18=\frac m{16}$. S33123's "the minimum exists" is fine; for $K=0$ and odd $m$ the set of families is empty ($\chi(W_m)=\frac{m+1}2$), so the minimum is $+\infty$ by convention. Not an error.

S33124, S33125. [[S32869]], [[S32865]] are stated for sets, [[S33122]], [[S33123]] for families (repetitions, and possibly several scalar multiples of one state). Pass to the set of distinct states (as rays): it still spans $W_m$, has at most $|S|$ elements, and its at least $\beta m$ states of dimension $\le w$ each occur in $S$. So the reductions hold; the cards should say this (fix F3, History only).

Proposition 7 (in S33126's Description): Correct, but note that the converse direction is vacuous (for $\epsilon<\kappa_{\phi,\infty}-\frac12$ no $T$ qualifies), so "equivalent" carries no information beyond "TWM$_\phi$ implies the slope". Not a fix.

### 1.6 S33129 (Proposition 8, two-row peel): Correct with fixes; the Statement holds, one step of the proof is wrong as a necessity claim, and the result sharpens (new card S33170)

Checked against `writeup/wstate/main.tex` (P1), (eq:weyl), Lemma `lem:xsparse`, Proposition `prop:weighted`.
- (a) The formula. Write $q=(a,b)$, $a=(a_0,a_R)$, $a_n=1$, $\bar a=a_R+f_n$. By (eq:weyl), $\sigma_q=\sigma_{(a_0,b_0)}\otimes\sigma_{(a_R,b_R)}$ (the integer exponent $a\cdot b$ splits) and $(\sigma_q\Psi)(\cdot,y)=Q_0\,i^{a_R\cdot b_R}(-1)^{b_R\cdot(y+a_R)}\Psi(\cdot,y+a_R)$. On $y_n=0$ only $y=\bar a$ survives, with factor $\theta=i^{a_R\cdot b_R}(-1)^{b_n}$. So $(\Pi\Psi)|_{y_n=0}=\frac12(\Psi_{n-1}+\epsilon\theta Q_0\phi_n\otimes|\bar a\rangle)$, as stated. The three branches land in $\mathcal T_{n-1}$ ($\bar a=0$, new origin column) or $\mathcal T_{n-2}$, exactly as in `prop:weighted`. The all-points case gives $2n$. Correct.
- (b) Bookkeeping: $\lceil(n-1)/2\rceil=\lceil n/2\rceil-[n\text{ even}]$, $\lceil(n-2)/2\rceil=\lceil n/2\rceil-1$; the end stage $n_f\ge1$ has excess $\ge1$ by Theorem 3 on $\mathcal T_{n_f}$ (with the origin form of the weighted bound, F1). Correct.
- (c) The sufficient conditions are right. Case $\bar a=0$: fine. Case $a_R=f_k+f_n$, $\theta=\pm i$: $\frac1{\sqrt2}(\mathbb 1\pm iQ_0)$ is a Clifford ($e^{\pm i\pi Q_0/4}$) or a scalar, so the merged column is non-stabilizer. Existence of an odd $b_k+b_n$ when $c_k=\pm ic_n$ or $c_k\perp c_n$: I rechecked all three sub-arguments (the forced $Q_0c_n=\pm c_n$; the graph case with $b'\in D^\perp$, $b'_0=1$, $b'_k+b'_n=1$; the $X,Y$ case with $\pm\sigma_s\otimes Z^{z'}\in\operatorname{Stab}(s)$, obtained by conjugating $\sigma_s\otimes\mathbb 1$ through the CZ twist, and $z'_k\ne z'_n$). Correct.
- Error (fix F4). The sentence "So we need $q\in L_s$ with $X$-part $(a_0,f_k+f_n)$ and $b_k+b_n$ odd" is false as a necessity claim. A merged column $\frac12(\mathbb 1+\epsilon\theta Q_0)\phi$ is also non-stabilizer when $\theta=\pm1$, $Q_0=\mathbb 1$ and $\epsilon\theta=+1$: it is then $\phi$ itself. Counterexample to the necessity at $b=2$: $s=|0\rangle\otimes(|10\rangle-|01\rangle)$ has $\sigma_q=X_1X_2$ ($a=(0,1,1)$, $b=0$, $\theta=1$), $X_1X_2s=-s$, so $\epsilon=+1$; $\Pi_{+X_1X_2}$ kills $s$, fixes $\Psi_2$, and $y_2=0$ leaves $\phi\otimes|1\rangle\in\mathcal T_1$. A good step, at a term whose two layer columns $|0\rangle,-|0\rangle$ are equal up to sign. So the Statement of S33129 is true but not the complete criterion, and the card Description's "When $b_k+b_n$ is odd ... (a good step)" should not be read as "only when".
- Consequence for the Remark. "The block decomposition is layer-uniform, so none of its first steps is good" does not follow from (c), which gives only sufficient conditions. The conclusion is still true, by the complete criterion below: its layer columns are all equal (coefficient $+1$), and the junk pairs have directions of weight $6$ ($|\bar a|\ge2$). Fix F4 covers this.

Complete criterion and sharpening (PROVED here; card S33170). Let $s$ be killed through $q\in L_s$ with $a_R=f_k+f_n$, where both columns $c_k=s(\cdot,f_k)$, $c_n=s(\cdot,f_n)$ are nonzero. The kill sign is $\epsilon=-\eta$ with $\sigma_qs=\eta s$, and the column relation reads $\eta c_k=\theta Q_0c_n$; hence $\epsilon\theta Q_0c_n=-c_k$.
1. The step is good iff $\theta=\pm i$, or $\theta=\pm1$, $Q_0=\mathbb 1$ and $\epsilon\theta=1$ (for $\theta=\pm1$, $Q_0\ne\mathbb 1$ the column is a multiple of a $Q_0$-eigenvector, a stabilizer state or $0$).
2. If $c_k=c_n$, no such $q$ is good: $Q_0c_n\propto c_k=c_n$ forces $Q_0c_n=\pm c_n$, so $\theta$ is real, and for $Q_0=\mathbb 1$ the relation gives $\epsilon\theta=-1$ (the column cancels).
3. If $c_k=-c_n$, a good $q$ exists. The labels agree, so $(0,f_k+f_n)$ is a direction of $\operatorname{supp}s$; take $q$ with that $X$-part. If $\sigma_s=Z$ and $b_0=1$, add $(0,b')$ with $b'\in D^\perp$, $b'_0=1$ (exists since $(1,0)\notin D$); this keeps the $X$-part. If $\sigma_s\in\{X,Y\}$, then $b_0=0$ is forced, since $Zc_n\perp c_n$ would contradict $c_k\propto c_n$. So $Q_0=\mathbb 1$, and the relation gives $\theta=-\eta=\epsilon$, so $\epsilon\theta=1$: the merged column is $\phi$.
4. With the file's cases $c_k=\pm ic_n$ and $c_k\perp c_n$: a term with two nonzero layer columns that are not equal admits a good first step. At even $b\ge2$, Theorem 3 on $\mathcal T_{b-1}$ then gives $|T|\ge\frac b2+2$.
So every decomposition of $\phi\otimes W_b$ with $\lceil b/2\rceil+1$ terms at even $b$ is layer-constant: $s(\cdot,f_j)$ is the same vector for all $f_j\in\tilde A_s$. That is stronger than the file's "equal up to sign". The block decomposition is layer-constant.

### 1.7 S33130 (Proposition 4', harmonic classes): Correct with one documentation fix

- The identity. With $u_B=\delta_B+f_B$, $w_B=\delta_B-f_B$ ($\delta_B=W_3$ on block $B$, $f_B=|111\rangle_B$, zeros elsewhere), $X\otimes u_B+Z\otimes w_B=(X+Z)\otimes\delta_B+(X-Z)\otimes f_B$. Both are stabilizer states: support the plane $y_1+y_2+y_3=1$ of the block, phases $1$ and $(-1)^{y_1y_2}$ (which is $-1$ only at $111$). Summing and subtracting the junk gives the display. The junk $(X-Z)\otimes\sum_j|f_{B_j}\rangle$ is a stabilizer qubit times $l$ points, which pair into $\lceil l/2\rceil$ stabilizer states. Correct. Fix F5: [[S0319]] does not define $u_B,w_B,f_B$ by these names (nor does it display them); S33130 and [[S32892]] both point there. Write the definitions into S33130's Description.
- Converse (the scheme with these three block vectors): $(X+Z)\otimes\delta_B+(X-Z+J)\otimes f_B=\phi\otimes\delta_B$ forces $X+Z=\phi$, $J=Z-X$; $X=0$, $Z=0$ or $J=0$ would make $\phi$ a stabilizer state. If $J$ is not a stabilizer multiple, the junk costs up to $2\lceil l/2\rceil$ and the slope is $1$. Correct, for this scheme only; the file says "this block scheme", and the card Statement makes no converse claim.
- Classification. $(X,Z;X+Z,X-Z)$ has cross-ratio $-1$, so harmonic $\phi$ are the harmonic conjugates $h(p,q;r)$ of a stabilizer point $r$ with respect to two others $p,q$. In the ratio coordinate $t$: antipodal $\{0,\infty\}$ gives $h=-t$, a stabilizer point. For the edge $\{0,1\}$: $\frac{t(h-1)}{(t-1)h}=-1$ gives $h=t/(2t-1)$, so $h(\infty)=\frac12$, $h(-1)=\frac13$, $h(\pm i)=\frac{2\mp i}5$. Bloch vectors $\frac1{1+|t|^2}(2\operatorname{Re}t,2\operatorname{Im}t,1-|t|^2)$: $\frac15(4,0,3)$, $\frac15(3,0,4)$, $\frac13(2,\mp1,2)$. Rotations of the octahedron (signed permutations of determinant $1$) act transitively on the $12$ edges, with edge stabilizer of order $2$. The multisets of absolute coordinates $\{\frac45,\frac35,0\}$ and $\{\frac23,\frac23,\frac13\}$ differ, so there are exactly two orbits. Correct.
- Instances, by hand. $\phi_2=|0\rangle+2|1\rangle=(|0\rangle+|1\rangle)+|1\rangle$ with $X-Z=|0\rangle$. For $|0\rangle+(1+i)|1\rangle$, solving $c_1(1,1)+c_2(1,i)=(1,1+i)$ gives $X=\frac{1+i}2(|0\rangle+|1\rangle)$, $Z=\frac{1-i}2(|0\rangle+i|1\rangle)$, $X-Z=i|0\rangle$: harmonic. The file's instance $2|0\rangle+(1-i)(|0\rangle+|1\rangle)$ has ratio $\frac{1-i}{3-i}=\frac{2-i}5$ and $X-Z=(1+i)(|0\rangle+i|1\rangle)$, as stated. The $T$ state (Bloch $\frac1{\sqrt2}(1,1,0)$) is not harmonic.
- $\chi(\phi\otimes W_3)=3$: upper bound from $l=1$, lower bound from Theorem 3. Correct.
- "No construction below $2\lceil b/2\rceil$ for other $\phi$" is a report of what is known, not a theorem. I checked one natural variant: $w_B=\delta_B+cf_B$ is a stabilizer state only for $c=\pm1$ (for $c=\pm i$ the four phases $1,1,1,\pm i$ on a plane fail $a_{00}a_{11}=\pm a_{01}a_{10}$). So this block family gives nothing new. Fine.

### 1.8 Small-$b$ hand tests (summary)

- $b=1,2,3$ for Theorem 3: Section 1.3 ($b=1$ tight on axis $Z$; $b=3$ block decomposition for $\phi_2$; the second harmonic class at $b=3$ has terms on axes $X$, $Y$, $Z$ with axis masses $\frac14,\frac14,1\le2$).
- $b=2$, sharpened peel: a two-term decomposition of $\phi\otimes W_2$ cannot contain $\tau\otimes(|10\rangle-|01\rangle)$. Directly: $\Pi_{+X_1X_2}$ kills that term and fixes $\Psi_2$, so $\Psi_2$ would be a single stabilizer state. This agrees with S33170 ($B+1=2$, the term is not layer-constant).
- $b=2$, sharpened peel, positive side: $\alpha|0\rangle W_2+\beta|1\rangle W_2$ is layer-constant.
- Corollary 5 at $b=3$: $\gamma(3,3)=3$ ([[S0317]] tight), $e=1$, and three terms have mass at most $3\le6$. Not a sharp test, but consistent.
- Theorem 6 calibration: $\phi\otimes W_b$ written row by row with pairings has $2B$ terms of $R$-dimension $\le1$, so mass about $B$, and $e=B$. Theorem 3 needs mass $\le6B$, true. The row $\langle0|$ is a pairing of mass about $\frac b4$, and Theorem 6's inequality (mass of $T$) $\ge\frac12$ (mass of the row) holds.

### 1.9 Other items of the file (not on the brief's list)

- Proposition 9 (one-axis reformulation): Correct; reading off the two components is immediate, and restricting a stabilizer state to an affine hyperplane gives a stabilizer state or $0$ (P2).
- Section 2 (Obstruction) and the statement that a counterexample to S32893 must have all but $o(b)$ terms of unbounded $R$-dimension and entangled: Correct as a consequence of Theorem 3 (both the mass and the product count are $O(e)=o(b)$).
- Remark (2) of Theorem 3 (the class $\mathcal T_b$): Correct with F1.

## 2 Fixes and fix cards

No Statement of S33120–S33130 is wrong, so nothing is superseded. Fixes outside the Statements (for the coordinator to enter in History or Description):
- F1 (S33120 Remark (2) and Description; S33129, whose proof runs in $\mathcal T_n$): the weighted bound with an origin term is needed; cite S33171 (below) instead of only `prop:weighted` of the paper.
- F2 (S33121 Description and Corollary 5 of the file): the map is $M=(\langle+|_1\otimes\langle1|_3)V^{-1}\Pi$, i.e. $\mathrm{CNOT}_{1\to2}$ applied first; $V\Pi W_3$ is not a product (Section 1.4).
- F3 (S33124, S33125): one sentence: pass from the family $S$ to its set of distinct states (rays), which spans $W_m$ and has at most $|S|$ elements; [[S32869]], [[S32865]] are stated for sets.
- F4 (S33129 Description; file Proposition 8 (c) and the Remark after it): the claim "we need ... $b_k+b_n$ odd" is false as a necessity (steps with $Q_0=\mathbb 1$, $\epsilon\theta=1$ are good too; example in Section 1.6). The Remark's "so none of its first steps is good" needs the complete criterion of Section 1.6. Point to S33170, which sharpens "not equal up to sign" to "not equal" and "layer-uniform" to "layer-constant".
- F5 (S33130 Description, also [[S32892]]): [[S0319]] does not define $u_B,w_B,f_B$; state $u_B=\delta_B+f_B$, $w_B=\delta_B-f_B$, $\delta_B=W_3$ on block $B$, $f_B=|111\rangle_B$.
- F6 (optional, S33121 Description): the route through $\langle e_1|_L$ gives $\eta/24$ over $\mathcal D(3,b)$ (enough by [[S0326]]), not only $\eta/48$.

Lemma (PROVED; card S33171). For $m\ge1$, $\zeta\in\mathbb C$ and nonzero $\alpha_1,\dots,\alpha_m$: $\chi(\zeta|0^m\rangle+\sum_i\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$.
Proof. $P=\frac12(\mathbb 1-Z^{\otimes m})$ is a Pauli projector with $P|0^m\rangle=0$ and $P|e_i\rangle=|e_i\rangle$. A decomposition $\sum_jc_js_j$ of the vector maps to $\sum_jc_jPs_j=\sum_i\alpha_i|e_i\rangle$, with each $Ps_j$ a stabilizer state or $0$ ((P1) of `writeup/wstate/main.tex`). So the rank is at least $\chi(\sum_i\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ by [[S0317]] ($k=1$). $\square$

Proposition (PROVED; card S33170). Section 1.6, items 1–4, with the file's Proposition 8 (a) formula and the cases $c_k=\pm ic_n$, $c_k\perp c_n$ of its proof of (c), which I checked.

Cards written in `cards-20/`: S33170, S33171. Ids S33172–S33189 unused.

## Hand-back

File `attacks/round52-first-rungs/20-referee-13.md`; cards `cards-20/` S33170, S33171 (S33172–S33189 unused). No Statement of line 13 is wrong.
- **S33120: Correct.**
  - Lemma 1 (axis lemma): rechecked case by case from [[S0373]].
  - Lemma 2: the weights $\langle\sigma,g(f_j)|\phi\rangle$ are nonzero for every non-stabilizer $\phi$ and every $\sigma,g$ (the orthogonal complement of a stabilizer line is a stabilizer line). [[S0317]] $k=1$ and [[S0311]] $k=1$ both cover nowhere-zero weighted $W$.
  - Kill fraction $2^{-\tilde d_s-1}$, the bounds $6e$, $N_{\rm prod}\le6e$ and $\kappa_\phi\ge B+1$: all Correct; hand tests at $b=1$ (tight) and $b=3$ pass.
  - Fix F1: Remark (2) needs the origin-term form, now card S33171.
- **S33121: Correct with fix F2** (notation): $M$ uses $V^{-1}$; $V\Pi W_3$ is not a product. The $6e$ and $24e$ bounds and the comparisons with S32981 and S32802 (same excess) hold.
- **S33127, S33128: Correct.** **S33122, S33123: well posed.** **S33124, S33125: Correct with fix F3** (pass from families to sets of rays). Proposition 7: Correct but tautological in the converse direction.
- **S33129: Correct with fix F4.** The Statement holds. In the proof of (c), "we need $b_k+b_n$ odd" is false as a necessity: steps with $Q_0=\mathbb 1$, $\epsilon\theta=1$ are good too. Example: $|0\rangle(|10\rangle-|01\rangle)$ at $b=2$. So the Remark's "none of the block decomposition's first steps is good" needs the complete criterion; its conclusion is still true.
- **S33130: Correct with fix F5** (define $u_B=\delta_B+f_B$, $w_B=\delta_B-f_B$; S0319 does not). The identity, the converse for the scheme, and the two classes $\frac15(4,0,3)$, $\frac13(2,2,1)$ are verified; I found explicit $X,Z$ for $|0\rangle+(1+i)|1\rangle$.
- **New S33170 (PROVED):** at even $b$, a term with two nonzero layer columns that are not equal forces $|T|\ge\frac b2+2$. So decompositions with $\frac b2+1$ terms are layer-constant, which is stronger than "layer-uniform".
- **New S33171 (PROVED):** $\chi(\zeta|0^m\rangle+\sum\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$, via the odd projector and [[S0317]].
- Optional F6: the $\langle e_1|_L$ route gives $\eta/24$ over $\mathcal D(3,b)$.
