# Line 37: referee of line 32 (two-sided products), round 52 wave 3

Status (2026-11-22, complete): no card of line 32 is Wrong. S33590, S33591, S33592, S33594 Correct; S33593 Correct with fixes (the main form is one-sided L-functional counting and lies under the cap S33440 (2), contrary to its Description; the batch form needs the peels to be the constructed ones); S33595 well-posed after the same precision fix; S33596 well-posed. Fix cards S33740, S33741 in `cards-37/`. All checks by hand; `ledger/` untouched.

Object: `32-two-sided-products.md`, `cards-32/S33590`–`S33596`. Referee did not write them.

## 0 Inputs read

`00-brief.md`, `00-brief-wave3.md`; `32-two-sided-products.md` (all); `cards-32/S33590`–`S33596` (all); `cards-18/S33372`, `S33373`, `S33375`; `cards-26/S33440`; `cards-04/S32894`; `cards-06/S32941`; `26-referee-18.md` (Section 1.6 heading and verdict line only); ledger `S0030`, `S0317`, `S0319`, titles of `S0314`, `S0318`, `S0321`, `S0323`, `S0324`, `S0366`, `S0372`, `S0373` and of every card whose title has "gamma(" in it; `ledger/TEMPLATE.md`. Not reread: `18-theorem-A-general-a.md`, `cards-12/S33090` (cited only in passages I do not rule on).

## 1 S33593 basis theorem

Checked line by line against `32-two-sided-products.md` Section 1.3 (Theorem 4, Corollary 5, tightness checks).

**Setting.** $A=\lceil a/2\rceil=\chi(W_a)$, $B=\lceil b/2\rceil=\chi(W_b)$ ([[S0030]]). Grouping (G): $r_k=\sum_{j:u_j\propto\lambda_k}c_j(u_j/\lambda_k)v_j$, so $\sum_k\lambda_k\otimes r_k=W_a\otimes W_b$. Fine.

**Step 1 (linear algebra on $L$).** $W_a\in\operatorname{span}\Lambda$: apply any $R$-functional $\psi$ with $\psi(W_b)\ne0$ to (G). (The file uses this implicitly when it writes $W_a=\sum_{k\notin I}\alpha_k\lambda_k$; it is true.) Substituting $\lambda_i=\sum_{k\notin I}G_{ik}\lambda_k$ and applying the dual functionals $\phi_k$ of the basis $\Lambda'$ (extended arbitrarily off $\operatorname{span}\Lambda$) gives $r_k+\sum_{i\in I}G_{ik}r_i=\alpha_kW_b$, $\alpha_k=\phi_k(W_a)$. Correct.

**Step 2 ($A$ nonzero coefficients).** $W_a=\sum_{\alpha_k\ne0}\alpha_k\lambda_k$ is a stabilizer decomposition of $W_a$, so at least $\chi(W_a)=A$ of the $\alpha_k$ are nonzero. Correct.

**Step 3 (peels on $R$).** The iterated peel (S33592, checked in Section 2 below) kills the $s$ vectors $v_j$ with $u_j\propto\lambda_i$, $i\in I$, so $\Phi r_i=0$ and $\Phi r_k=\alpha_k\Phi W_b$ for $k\notin I$. $\Phi$ acts on $R$ only, and sends each $v_j$ to $0$ or a stabilizer multiple (last clause of S33592, which needs the $v_j$ to be $Z_R$-odd: this is why the hypothesis is there). So for each of the $\ge A$ indices with $\alpha_k\ne0$, $\Phi W_b$ is a combination of the $\le m(\lambda_k)$ nonzero $\Phi v_j$, giving $m(\lambda_k)\ge\chi(\Phi W_b)\ge B-s$. If $B-s\le0$ the inequality is trivial. Correct.

**Step 4 (algebra).** $m\ge A(B-|T|+m)\iff A|T|\ge AB+(A-1)m\iff|T|\ge B+(1-\frac1A)m$. Correct, including $A=1$.

**Remark on "uses no bras".** False as worded: the dual functionals $\phi_k$ are $L$-bras (not stabilizer bras, chosen after seeing $T$). The proof is "contract with $\phi_k$ on $L$, then kill the extra survivors with $R$-peels before counting". **The peels are not needed for the main form (PROVED here).** Apply $\phi_k\otimes\mathbb 1$ to the identity itself: $\sum_jc_j\phi_k(u_j)v_j=\alpha_kW_b$. The surviving terms are those with $u_j\propto\lambda_k$ ($\phi_k(\lambda_k)=1$, $\phi_k(\lambda_l)=0$ for the other basis factors) and outside terms with $u_j\propto\lambda_i$, $G_{ik}\ne0$. They are at most $m(\lambda_k)+s$ stabilizer states and decompose $\alpha_kW_b\ne0$, so $m(\lambda_k)+s\ge B$: exactly the per-$k$ inequality of Theorem 4, with no peel and no parity hypothesis. Equivalently, it is the one-sided hyperplane constraint of [[S33440]] (last paragraph) applied to $H_k=\ker\phi_k$, a hyperplane avoiding $W_a$: at least $B$ terms have $L$-part outside $H_k$, and at most $m(\lambda_k)+s$ do.

Consequences.
- The main form of S33593, Corollary 5 (a), (b), (c) and (e) are consequences of one-sided $L$-functional counting. The file's sentence "with $\Lambda'$ but no peel one only has $\alpha_kW_b\in r_k+\operatorname{span}(r_I)$" is false (counting the terms of $r_k+\sum_iG_{ik}r_i$ already gives the bound), and "It uses no bras, so it escapes S33373/S33440" is wrong: the $\phi_k$ are $L$-bras chosen after seeing $T$, and the inequality is implied by the hyperplane constraints that [[S33440]] (2) shows are satisfiable by a multiset of fewer than $2B+N_{a-1}$ odd-sector states. So the main form, used with the one-sided constraints only, is subject to that cap: at fixed $a$ it cannot certify slope above $1$.
- No contradiction with Corollary 5 (a): the cap is about all decompositions; (a) is a class statement (independent factors), and the fake of S33440 (2) has heavily dependent factors.
- The genuinely two-sided content is the batch form, Corollary 5 (d), and only where one peel kills several distinct outside $R$-factors. When $s^*$ is just the number of distinct outside $R$-factors, merging equal $R$-factors among the survivors of $\phi_k$ gives the same bound without peels.
- The theorem is still correct and useful; its tightness checks are unaffected. Fix card S33740 records the one-sided derivation and the corrected framing.

**Batch form (Corollary 5 (d), last sentence of the S33593 Statement).** The proof is right when each of the $s^*$ maps is a peel *as constructed* in S33592, i.e. a map that sends the current image of $W_b$, a weighted $W$ of width $f$, to a weighted $W$ of width $\ge f-2$. The card says "a composition of $s^*$ maps of [[S33592]]", and S33592 describes its maps only by their shape (Pauli projector $\frac12(\mathbb 1-\sigma)$ with $[\sigma,Z^{\otimes b}]=0$, or $\mathbb 1$, then one or two restrictions). Under that reading the batch form is false. Counterexample: the block decomposition of $\psi_{3,3l}$, $l\ge4$ even ([[S0319]] with $k=1$; [[S32894]]): $|T|=2l+\frac l2$, $B=\frac{3l}2$, $L$-factors $u,w$ (multiplicity $l$) and $|111\rangle$ (multiplicity $\frac l2$). Take $\Lambda'=\{u,w\}$, $s=\frac l2$. The single map $\frac12(\mathbb 1+Z^{\otimes b})$ ($\sigma=-Z^{\otimes b}$) followed by one restriction kills every $Z_R$-odd vector, so $s^*=1$ in the loose sense, and the formula would give $|T|\ge\frac l2+2(\frac{3l}2-1)=\frac{7l}2-2>\frac{5l}2$. (At $l=4$: $12>10$.) The width of $\Phi W_b$ is $0$ there.

Fix (S33741): state the batch form for any linear map $\Phi$ on $R$ that sends stabilizer states to $0$ or stabilizer multiples, kills the outside $v_j$, and has $\chi(\Phi W_b)\ge B-s^*$; compositions of $s^*$ peels in the sense of S33592 (the constructed maps, width loss $\le2$ each) are one instance. The same fix applies to the words "maps of [[S33592]]" in [[S33595]].

**Corollaries.**
- (a) $s=0$, so $m(\Lambda')=|T|\ge AB$. Correct (one-sided, see above).
- (b) $|T|=m+s\ge A(B-s)+s=AB-(A-1)s\ge B(1-c+cA)\ge cAB$. Correct.
- (c) From $|T|\ge AB-(A-1)s$: $s\ge\frac{AB-|T|}{A-1}>\frac{(1-c)AB}{A-1}$, and symmetrically $>\frac{(1-c)AB}{B-1}>(1-c)A$ on $R$ (needs $A,B\ge2$). With multiplicities $1$, $s=|\Lambda|-\operatorname{rank}\Lambda$ is the dimension of the relation space. Correct.
- (d) Correct with the fix above. "$s^*\le$ number of distinct outside $R$-factors": correct for constructed peels (peel distinct factors one at a time; a peel kills every multiple of the current image).
- (e) $A=2$, leave out the factor of least multiplicity: $|T|\ge B+\frac12(|T|-m_\lambda)$, i.e. $|T|\ge2B-\min m$. Both coefficients of $W_3$ in any basis of a two-dimensional span are nonzero (else $W_3$ would be a stabilizer state). Correct. Wording: this is the *multiplicity* form; [[S32894]] gives the stronger $2B-\chi(F)$ for the $uwh$ family (there $m_{111}\ge\chi(F)$, and its proof also gives $2B-\min(\chi(W\pm F),\chi(F))$), so for $\{u,w,|111\rangle\}$ (e) is implied by S32894; the new content is only the extension to other triples spanning two dimensions.

**Tightness checks (redone by hand).**
- Pair products: $A$ pair states with disjoint supports, independent, $s=0$, bound $AB=|T|$. Correct.
- $\psi_{3,3}$: $\frac12(u\otimes u+w\otimes w)=W_3\otimes W_3+|111\rangle|111\rangle$, so the identity holds; $u$ (uniform on the odd strings) and $w$ (phase $(-1)^{x_1x_2+x_1x_3+x_2x_3}$ on them) are stabilizer states; rank $2$, $m(\Lambda')=2$, $s=1$, bound $2+\frac12\cdot2=3$. Correct.
- $\psi_{3,5}$: five terms ($3$ from the $(3,3)$ identity on $R$-qubits $1$–$3$, then $\pi_{12}\otimes\pi'_{45}$, $|e_3\rangle\otimes\pi'_{45}$); $L$-span $=\operatorname{span}\{\pi_{12},|e_3\rangle,|111\rangle\}$, all multiplicities $1$, $m(\Lambda')=3$, $s=2$, bound $3+\frac32=4.5$, so $\ge5$. Correct.
- $\psi_{9,9}$: $18$ outer terms ($u_{A_i},w_{A_i}$, multiplicity $3$ each) and $3$ inner terms ($F_A\pm|1^9\rangle$, $|1^9\rangle$); the six outer factors span $\{W_{A_i},f_{A_i}\}$ (disjoint supports, dimension $6$), $|1^9\rangle$ is new, $F_A\pm|1^9\rangle$ lie in the span: rank $7$, best $m(\Lambda')=18+1=19$, $s=2$, $A=B=5$, bound $5+\frac45\cdot19=20.2$, so $\ge21=|T|$. Correct, and $19$ is the maximum weight of a basis.
- $\psi_{27,27}$: rank $18+4=22$, best weight $162+9+1=172$, $s=11$, bound $14+\frac{13}{14}\cdot172=173.71$ against $183$. Correct. ("Within $5\%$": the gap is $5.1\%$ of $173.7$, $4.9\%$ after rounding to $174$; harmless.)
- "Exact" means: the bound evaluated on that decomposition, rounded up, equals its size. It does not certify $P_0(9,9)=21$ (other decompositions could be smaller). The file uses it in this sense.

**Verdict S33593: Correct with fixes.** Mathematics of the main form, (a)–(c), (e) and all tightness numbers correct. Fixes: (F1) the batch form must use constructed peels or the general $\Phi$ of S33741, else false; (F2) the main form is one-sided (S33740) and lies under the S33440 (2) cap: delete "uses no bras / escapes S33373, S33440 / genuinely two-sided" from the Description, the Status line, Section 1.3 ("Which side is used where") and Section 2, and restrict the two-sided claim to the batch form; (F3) (e) is the multiplicity form of S32894.



## 2 S33592 peel lemma

**Rank of a weighted $W$.** Restricting the qubits outside $F$ to $0$ leaves the same vector on $F$; [[S0317]] at $k=1$ is exactly $\chi(\sum_{i\le f}\alpha_i|e_i\rangle)\ge\lceil f/2\rceil$ for nonzero $\alpha_i$ (no $|0\rangle$ component, which is the case here). Correct.

**Last clause.** $\frac12(\mathbb 1-\sigma)$ sends a stabilizer state to itself, $0$, or $2^{-1/2}$ times a stabilizer state; restriction to $\langle0|_k$ sends it to $0$ or a stabilizer multiple ([[S0373]] (1)). $[\sigma,Z^{\otimes m}]=0$ keeps the odd sector; restricting a qubit to $0$ keeps the parity of the rest. Correct.

**Case (i)**, $s=|y\rangle$, $y$ odd: restrict a coordinate with $y_k=1$; $\omega$ loses at most $e_k$. Correct.

**Case (ii)**, $|\operatorname{supp}s|\ge2$: the support is $y_0+D$ with $D$ the space of $X$-parts of the stabilizer group, so every $u\in D\setminus0$ is the $X$-part of some $\sigma=\epsilon X^uZ^v$ with $\sigma s=s$; $\sigma$ is Hermitian (element of a stabilizer group); $u$ is even because the support lies in the odd strings, so $[\sigma,Z^{\otimes m}]=0$. $\frac12(\mathbb 1-\sigma)s=0$. With $\sigma|e_i\rangle=\epsilon(-1)^{v_i}|e_i+u\rangle$:
- (ii-a) $u=e_k+e_l$, restrict $k$: $|e_i\rangle$ survives iff $i\ne k$; $|e_i+u\rangle$ survives iff $(e_i+u)_k=0$ iff $i=k$, giving $|e_l\rangle$. So $\Phi\omega=\frac12(\sum_{i\in F\setminus k}\alpha_i|e_i\rangle-\epsilon(-1)^{v_k}\alpha_k|e_l\rangle)$. If $l\in F$ the coefficient $\frac12(\alpha_l-\epsilon(-1)^{v_k}\alpha_k)$ may vanish; then the width is $f-2$. In all cases width $\ge f-2$ and all surviving coefficients nonzero by definition of width. Correct.
- (ii-b) $|u|\ge4$, restrict $k\ne k'$ in $\operatorname{supp}u$: $(e_i+u)_k=1$ for $i\ne k$, and $(e_k+u)_{k'}=1$; so all translates die and $\Phi\omega=\frac12\sum_{F\setminus\{k,k'\}}\alpha_i|e_i\rangle$. Correct.

**Iteration.** Each step is applied to the current image of the next unkilled $s_i$, which by the last clause is a $Z$-odd stabilizer multiple on the remaining qubits, so the lemma applies; width $\ge m-2N$, rank $\ge\lceil(m-2N)/2\rceil=\lceil m/2\rceil-N$ (trivial when nonpositive). Correct.

Precision remark (same as F1 above): the width guarantee belongs to the constructed map, not to every map of the displayed shape ($\frac12(\mathbb 1+Z_1Z_2Z_3Z_4)$ on $W_6$ already loses width $4$; $\frac12(\mathbb 1+Z^{\otimes m})$ kills $W_m$). The Statement is worded as an existence claim, so it is correct as written; cards that cite "maps of S33592" (S33593 batch form, S33595) must mean the constructed peels.

Role: by Section 1, S33592 is not needed for the main form of S33593, only for the batch form. Novelty: it is the restriction-peel of [[S0030]]/[[S0031]] (Lemma B) written for an arbitrary chosen odd stabilizer state; no claim of novelty is made, fine.

**Verdict S33592: Correct.**


## 3 S33590 reductions

- **Symmetry.** Swapping $L,R$ maps $\psi_{a,b}$ to $\psi_{b,a}$; Schmidt rank is symmetric. Correct.
- **Monotonicity.** $\langle0|$ on one $R$-qubit maps $W_b\mapsto W_{b-1}$, is local on $R$ (Schmidt rank cannot rise), and sends stabilizer states to $0$ or stabilizer multiples. Correct.
- **Subadditivity.** $W_{b+b'}=W_b|0^{b'}\rangle+|0^b\rangle W_{b'}$; padding $R$ with $|0\rangle$'s keeps products and Schmidt rank. Correct. Fekete then gives $\lambda_0(a)=\lim=\inf$. Correct.
- **$\gamma\le P_j\le P_0\le2^jP_j$.** The first two: inclusion of classes. The third: the $L$-range of a stabilizer state is a stabilizer code $V_s$; with an *orthonormal* stabilizer basis $\lambda_i$ of $V_s$, $s=\sum_i\lambda_i\otimes(\langle\lambda_i|\otimes\mathbb 1)s$ and each contraction is $0$ or a stabilizer multiple. Correct.
- **Precision fix (Section 1.5 of the file, and the S33590 Description).** The file's parenthesis "any basis may be chosen" is false; the card's "a stabilizer basis" must read "an orthonormal stabilizer basis". For a non-orthogonal stabilizer basis the coefficient vectors are dual-basis contractions, which need not be stabilizer. Example: on two qubits, the basis $|00\rangle,|{+}{+}\rangle,c,|01\rangle$ with $c=\frac12(|00\rangle+|01\rangle+i|10\rangle-i|11\rangle)=\frac1{\sqrt2}(|0\rangle|{+}\rangle+i|1\rangle|{-}\rangle)$. The functional dual to $|01\rangle$ is $\langle v|$ with $v\perp|00\rangle,|{+}{+}\rangle,c$: $v_{00}=0$, $v_{01}+v_{10}+v_{11}=0$, $v_{01}-iv_{10}+iv_{11}=0$, so $v=(0,-(1+i),i,1)$, with unequal moduli: not a stabilizer state. For $s=\sum_x|x\rangle_L|x\rangle_R$ the expansion in this basis is unique and its fourth $R$-vector is $\propto\bar v$, not stabilizer. What is true, and enough for "aligning": any one stabilizer state $\lambda\in V_s$ lies in an orthonormal stabilizer basis of $V_s$ (its stabilizer group contains that of $V_s$; flip signs of the extra generators). Not used in any card Statement.
- **(2)** $\lambda_0(a)\ge ca$ gives $P_0(a,b)\ge\lambda_0(a)b\ge cab$ (inf form); the converse by taking limits. Correct.
- **(3)** $P_0(1,b)=P_0(2,b)=B$: $W_1,W_2$ are stabilizer states, and $\gamma(1,b),\gamma(2,b)\ge B$ ([[S0317]]). Lower bounds: [[S32941]] ($|T|\ge\frac{14}{11}\chi(\phi)$ for products, after making terms $Z_L$-odd by Lemma 1 (b)) gives $\frac7{11}$; [[S33372]] gives $|T|\ge\frac3{2+9/(4a)}B\ge\frac{3b}{4+9/(2a)}$; monotonicity in $a$ carries $\frac7{11}$ to $a\ge3$. Upper: $P_0(3,6)\le5$ (the $(3,6)$ block is all products: $|111000\rangle+|000111\rangle$ is a stabilizer state) gives $\frac56$; the pair product gives $\frac A2$. Correct, relative to S32941 and S33372, which are both unrefereed (`proved`).
- **(4)** In [[S0319]] the terms are $\frac12u_{A_i}\otimes u_{B_j}$, $\frac12w_{A_i}\otimes w_{B_j}$ and the image of a decomposition of $W_k\otimes W_l$ under the encodings $|x\rangle\mapsto|x_1x_1x_1\cdots\rangle$ on each side (local isometries made of ancillas and CNOTs), so products in, products out: $P_0(3k,3l)\le2kl+P_0(k,l)$. With $x_0=1$, $x_i=2\cdot9^{i-1}+x_{i-1}$ gives $x_i=\frac{9^i+3}4$ ($3,21,183$). Correct.
- Remark (not an error): the recursion also gives $\lambda_0(3k)\le\frac{2k+\lambda_0(k)}3$, e.g. $\lambda_0(9)\le\frac{41}{18}<\frac52$, so $\frac A2$ is not the best known upper bound at $a=9$; asymptotically both are $\approx\frac a4$.

**Verdict S33590: Correct** (with the "orthonormal" precision in the Description; (3) is relative to the unrefereed S32941, S33372).


## 4 S33591 frame coverage

$(\langle e_i|\otimes\mathbb 1)$ sends $W_a\otimes W_b$ to $W_b$ and term $j$ to $c_ju_j(e_i)v_j$, nonzero iff $e_i\in\operatorname{supp}u_j$; the survivors are a stabilizer decomposition of $W_b$, so at least $B$ of them ([[S0030]]). Summing over $i\in L$: $aB\le\sum_jt_j\le t|T|$. No parity hypothesis is needed. $\{e_1,\dots,e_a\}$ is affinely independent over $\mathbb F_2$ (the $e_i-e_1$ are independent), so a $d$-dimensional flat contains at most $d+1$ of them. Junk count: the affine hull of $t$ frame points is the $2^{t-1}$ odd sums, of which $t$ have weight one. Block decompositions of [[S0319]]: the outer factors $u_{A_i},w_{A_i}$ have $t=3$, the encoded inner factors are supported on sums of block indicators ($t=0$), so $|T|\ge aB/3\ge ab/6$. All correct.

Context: this is one-sided frame-bra counting restricted to a class (bounded $t$), so it does not conflict with the caps [[S33373]], [[S33440]]; the file calls it "the one-sided version", correctly.

**Verdict S33591: Correct.**

## 5 S33594 small cells; S33595, S33596

**S33594.** Upper bounds checked term by term:
- $(1,b),(2,b)$: pairing of $W_b$ times the stabilizer state $W_1$ or $W_2$: $B$.
- $(3,3)$: the identity of Section 1 ($3$). $(3,4)$, $(4,4)$: pair products $2\cdot2$. $(4,6)$: $2\cdot3=6$.
- $(3,5)$: $3+2=5$ (Section 1). $(3,6)$: $4$ outer terms plus $-|111\rangle\otimes(|f_{B_1}\rangle+|f_{B_2}\rangle)$, a product of stabilizer states: $5$.
- $(4,5)$: $P_0(4,3)+P_0(4,2)=4+2=6$. $(5,5)$: $3+2+2+1=8$. $(3,7)$: $3+4$; $(3,8)$: $5+2$. $(9,9)$: $21$.

Lower bounds $P_0\ge\gamma$: $a\le2$ and $(3,3)$ by hand from [[S0317]] ($\lceil a/2\rceil+\lceil b/2\rceil-1$); $(3,4),(4,4)$ from [[S0372]]; $(3,5),(3,6)$ from [[S0323]]; $(4,5)\ge5$ from [[S0324]]; $(4,6)\ge5$ by monotonicity of $P_0$ (S33590) from $(4,5)$ (the card should say so; its table writes "$\gamma\ge5$" without source); $(5,5)\ge5$ from S0317; $\gamma(3,7),\gamma(3,8)\ge6$ from [[S0366]] (differences $\ge1$ over $\gamma(3,5)=\gamma(3,6)=5$). The ledger has no further exact $\gamma$ values (searched card titles), so "$P_0=\gamma$ wherever $\gamma$ is known" is correct. The Description's line "the basis theorem is exact on the attaining decompositions" is correct in the sense of Section 1 (evaluation on those decompositions).

**Verdict S33594: Correct** (lower bounds at $(3,4)$–$(4,5)$ are as good as the computation cards S0372, S0323, S0324; add the monotonicity source for $(4,6)$).

**S33595 (well-posedness).** With "peel" meaning the constructed map of S33592 (or the general $\Phi$ of S33741), the implication is right: a yes gives $s^*\le(1-4c)B$, so $|T|\ge s+A(B-s^*)\ge4cAB\ge cab$, contradicting $|T|<cab$; so a yes for $c$ is Q18 ([[S33375]]) at $j=0$ with $c$, and with $2^{-j}c$ at Schmidt rank $\le2^j$ (S33590). Q18 with $c$ makes it vacuous, so it is equivalent to Q18 with the same $c$, as the card says. Under the loose reading ("any map of the displayed shape") it becomes trivially true (one map $\frac12(\mathbb 1+Z^{\otimes b})$ kills everything) and implies nothing. **Verdict: well-posed after fix F1** (replace "maps of [[S33592]]" by "peels as constructed in S33592, each lowering the width of the current image of $W_b$ by at most $2$", or by the $\Phi$ of S33741). By S33740 the per-$k$ count can also be sharpened (only outside terms with $G_{ik}\ne0$ need killing for row $k$); not needed for the question.

**S33596 (well-posedness).** Well-posed ($\lambda_0$ exists by S33590; nondecreasing in $a$, so "for some $a$" = "for all large $a$"; $\lambda_0(3)\le\frac56$ forces $a\ge4$). Description checked: from Corollary 5 (c), $|T|\le(2+2\varepsilon)B$ gives $s\ge\frac{AB-|T|}{A-1}\ge\frac{A-2-2\varepsilon}{A-1}B$; a no ($\lambda_0(a)\le1$ for all $a$) refutes Q18. Correct. Addition from S33740: the main form of S33593 is itself one of the one-sided arguments capped by [[S33440]] (2), so it cannot answer S33596 alone; any yes must use the $R$-factors (e.g. the batch form) or coefficients. **Verdict: well-posed; Description correct.**

## Hand-back

Referee line 37 on line 32 (ids S33740–S33741 used, S33742–S33769 free). Everything checked by hand; `ledger/` untouched.
- **S33593 (basis theorem): Correct with fixes.** Steps (G), dual functionals, $\ge A$ nonzero $\alpha_k$ via S0030, iterated peel, and the algebra are all right. Corollaries (a)–(c), (e) are right. The tightness numbers are right: pair products; $\psi_{3,3}$ ($3$); $\psi_{3,5}$ ($4.5\to5$); $\psi_{9,9}$ (rank $7$, $m(\Lambda')=19$, $20.2\to21$); $\psi_{27,27}$ ($173.7$ vs $183$). Three fixes:
  - F1: the batch form is false if "maps of S33592" means any map of that shape. Counterexample: $\frac12(\mathbb 1+Z^{\otimes b})$ on the $\psi_{3,3l}$ block would force $|T|\ge\frac{7l}2-2>\frac{5l}2$. It must use the constructed peels, or a general $\Phi$ (S33741).
  - F2: the peels are not needed for the main form. Contracting with the dual functional already gives $m(\lambda_k)+s\ge B$ (S33740). So the main form and (a)–(c), (e) are one-sided hyperplane counting and lie under the cap S33440 (2). The claims "uses no bras", "escapes S33373/S33440" and "genuinely two-sided" must be removed from the Description, the Status line, Section 1.3 and Section 2. Only the batch form uses the $R$-side.
  - F3: (e) is the multiplicity form of S32894, which it implies for $\{u,w,|111\rangle\}$.
- **S33592 (peel lemma): Correct.** All cases check, including a possible cancellation at $e_l$ in (ii-a), which gives width $f-2$. The width guarantee belongs to the constructed map, not to the shape.
- **S33590: Correct.** Symmetry, monotonicity, subadditivity, Fekete, $\gamma\le P_j\le P_0\le2^jP_j$, the slope bounds, and $(9^i+3)/4$ all check. The slope bounds hold relative to S32941 and S33372, which are unrefereed. Precision: the splitting needs an *orthonormal* stabilizer basis. The file's "any basis may be chosen" (Section 1.5) is false; two-qubit counterexample in Section 3.
- **S33591: Correct.** It needs no parity hypothesis. It gives $\approx ab/6$ on the S0319 blocks.
- **S33594: Correct.** Every upper bound is verified term by term. The lower bounds rest on S0317, S0372, S0323, S0324 and S0366, and no other exact $\gamma$ is in the ledger. For $P_0(4,6)\ge5$, cite monotonicity from $(4,5)$.
- **S33595: well-posed after F1.** It is equivalent to Q18 with the same $c$, as stated. Under the loose reading it is trivially true and empty.
- **S33596: well-posed, Description correct.** By S33740, the main form of S33593 cannot answer it alone.
- Fix cards (`cards-37/`):
  - S33740 (proved): the main form of S33593 is one-sided, with the sharpened form $m(\mu)+s_\mu\ge B$, and lies under the S33440 cap.
  - S33741 (proved): the precise batch form, $|T|\ge s+A\,\chi(\Phi W_b)$, with the loose-reading counterexample.
