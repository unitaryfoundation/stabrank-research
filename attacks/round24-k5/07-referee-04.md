# 07 -- Referee report on route 04 (slack)

Status: DONE (2026-09-29). No Gaps and no Wrong mathematics. Lemma 4.1/Thm 4.2/Cor 4.3 Correct, but they give an exact-rank class theorem, not a $T$-bound (the coordinator is confirmed; exact transfer Prop 07.1 proved). Q 4.4: the gap is a method artefact (Props 07.2-07.3). Props 1.2 and 1.1 are Correct after minor fixes. Thm 7.4 is Correct given GPC; GPC is plausible and strong. See Hand-back.

Referee of `04-slack.md` (route 04, round 24). Pure reasoning, Read/Write/Edit only. Labels as in the brief: **Proved**, **Sketch**, **Conjecture**, **Refuted**. Verdicts: **Correct / Correct after fix / Gap / Wrong**.

Notation as in 04: $\varpi=1+i$, $v=v_\varpi$ ($v(2)=2$), $\Lambda=\Lambda_k$, $N=\binom nk$, $D_k(d)=\binom d{\le k}$, $\mathrm{cl}_k$ as in 02 Def 2.0.

## 1. Lemma 4.1 (twisted Gauss sums)

**Verdict: Correct.** The bound is sharp, including the ceiling.

### 1.1 Re-derivation
In affine coordinates $y\in\{0,1\}^{d'}$ the summand is $u\,i^{\ell'(y)}(-1)^{q'(y)}(-1)^{P(y)}$. Here $\ell'(y)=\sum_j\ell'_jy_j$ is an integer-linear form read mod 4, $q'$ is quadratic, $\deg P\le k$, and $u$ is a unit. This uses 42 Lemma 2.1. The $\mathbb Z_4$-linear part is well defined: $i^{y_1\oplus y_2}=i^{y_1+y_2}(-1)^{y_1y_2}$, and the discrepancy is absorbed into $q'$.

For $y\in\{0,1\}^{d'}$, each factor has an integer-polynomial (multilinear) expansion:
- $i^{\ell'_jy_j}=1+(i^{\ell'_j}-1)y_j$, where $v(i^{\ell'_j}-1)\ge1$ (it is $0$, $-2$ or $-1\pm i$);
- for a monomial $m$ of $q'$ or $P$, $(-1)^m=1-2m$.

Expand the product and reduce $y_j^2=y_j$. The coefficient of $y^R$ is a sum of products of chosen factors whose variable sets have union $R$. Two facts give the bound:
- The number of variables counted with multiplicity is at least $\lvert R\rvert$.
- Each chosen factor has valuation at least (rate) $\times$ (its number of variables). The rate is $1$ for the Clifford factors and $2/\deg m\ge2/k$ for the $P$ factors. Degree-0 monomials are units $\pm1$ and are harmless.

So $v(\mathrm{coef}_R)\ge2\lvert R\rvert/k$. Also $\sum_yy^R=2^{d'-\lvert R\rvert}$. Hence every term has valuation
$$\ge\ 2d'-2\lvert R\rvert(1-1/k)\ \ge\ 2d'/k,$$
with the minimum at $\lvert R\rvert=d'$. Since $v$ is integer-valued, the bound is really $v\ge\lceil2d'/k\rceil$. The untwisted case ($P=0$) gives rate $1$ and $v\ge d'$, which is 41 Lemma 4.4. $\square$

### 1.2 Comparison with Ax–Katz / McEliece
- **Untwisted, real case ($\tau=1$).** $S=\sum_{y}(-1)^{P(y)}=2\,\#\{P=0\}-2^{d'}$. Ax's theorem gives $2^{\lceil d'/k\rceil-1}\mid\#\{P=0\}$, so $v_2(S)\ge\lceil d'/k\rceil$ (for $d'\ge1$), i.e. $v(S)\ge2\lceil d'/k\rceil$.
  - Lemma 4.1 gives $v(S)\ge\lceil2d'/k\rceil$. Since $v(S)=2v_2(S)$ is even, this is equivalent to $v_2(S)\ge\lceil d'/k\rceil$, i.e. to Ax's bound.
  - So on the real part Lemma 4.1 **is** Ax/McEliece, and its proof is the standard elementary "$\prod(1-2m)$" proof of Ax–Katz over $\mathbb F_2$.
  - McEliece: the weights of $\mathrm{RM}(k,d')$ have exact 2-divisibility $2^{\lceil d'/k\rceil-1}$, attained. So the untwisted bound is attained.
- **Twisted case.** The Clifford twist can make the valuation odd, and $\lceil2d'/k\rceil$ is attained with odd values.
  - Example: $k=3$, $d'=4$, $\tau=i^{y_4}$, $P=y_1y_2y_3$. The sum is $(1+i)\cdot\sum_{y_1y_2y_3}(-1)^{y_1y_2y_3}=6(1+i)$, with $v=3=\lceil8/3\rceil$.
  - So the bound $\lceil2d'/k\rceil$ is exactly sharp here, not just up to constants.
  - Galois-ring versions (Katz's theorem over $\mathbb Z/4$ / $GR(4,m)$, as in the $\mathbb Z_4$-linear Kerdock/Delsarte–Goethals weight divisibility literature) give the same order $d'/k$ for degree-$k$ phases. I recall this but have not checked it here; nothing in 04 depends on it.
- **The constant $2/k$ in $\varpi$-units is the right one.** It equals $1/k$ in 2-adic units, which is Ax's rate. No improvement is possible for degree-$k$ twists in general.

### 1.3 Small cases by hand
- $k=2$, $d'=1$: $1+i^a(-1)^b\in\{2,0,1\pm i\}$, so $v\ge1=2d'/k$. Attained: $v(1+i)=1$.
- $k=2$, general $d'$: $\tau(-1)^P$ is again a Clifford phase. Its sum is $0$ or of modulus $2^{(d'+r)/2}$ (for the radical dimension $r$) times an 8th root of unity, so $v\ge d'=2d'/2$. Consistent and sharp.
- $k=3$, $d'=3$, $\tau=1$, $P=y_1y_2y_3$: sum $=6$, $v=2=\lceil2\rceil$. Sharp.
- $k=3$, $d'=1$: the bound is $\lceil2/3\rceil=1$. Indeed $1\pm1$ or $1\pm i$ has $v\ge1$. Correct (the ceiling matters).
- $k=5$, $d'=5$, $P=y_1\cdots y_5$: sum $=2^5-2=30$, $v=2$. The bound is $\lceil2\rceil=2$. Sharp.

## 2. Theorem 4.2 and Corollary 4.3

**Verdict on Thm 4.2: Correct.** It needs only a clarifying remark on which $b$ is used.
**Verdict on Cor 4.3: Correct.** The "i.e." in (b) is not an equivalence, but both forms are sufficient; (c) holds with a slightly better constant.

### 2.1 Bookkeeping, line by line
1. **A $\mathbb Q(i)$ solution exists.** The system $\sum_lb_l\,(\tau_l\mathbf 1_{A_l})=\mathbf 1_\Lambda$ has matrix entries in $\{0,\pm1,\pm i\}\subset\mathbb Q(i)$ and a right-hand side in $\mathbb Q$.
   - Solvability over $\mathbb C$ is a rank condition, and rank does not change under field extension. So a $\mathbb C$-solution exists iff a $\mathbb Q(i)$-solution exists.
   - Global phases $e^{i\theta}$ of the stabilizer states are absorbed into $b_l$, since the pieces are normalised to take the value $1$ somewhere (writeup/dicke, Preliminaries). **Correct.**
2. **Which $b$ is used.** If the pieces are dependent, $e_H(T)$ depends on the chosen $\mathbb Q(i)$ solution. The theorem holds for every choice, so the class is "some $\mathbb Q(i)$ solution is shallow".
   - For a **minimal** (rank-attaining) decomposition the pieces are independent, so $b$ is unique and automatically in $\mathbb Q(i)$.
   - So Cor 4.3(c) ("optimal decomposition") is unambiguous. *Remark to add to 04.*
3. **Left side.** $p=p_1p_2$ is $0/1$-valued. It is killed on $\Lambda\cap U$ by $p_1$ and on $(\Lambda\setminus U)\setminus\{y\}$ by $p_2$, and $p(y)=1$. So the left side is $\varpi^e$, with valuation exactly $e$. **Correct.**
4. **Low pieces.** $A_l\subseteq U$ and $p\vert_U=0$, so every low term is $0$ **whatever $b_l$ is**, including $b_l\notin\mathbb Z[i]_{(\varpi)}$ with arbitrary odd or $2$-power denominators. The low coefficients are genuinely unrestricted. **Correct.**
5. **High pieces.**
   - $\{p_2=1\}=\bigcap_j\{\ell_j=1\}$ is empty or a flat of codimension $\le a$. So $A'_l$ is empty (term $0$) or a flat of dimension $d'\ge d_l-a\ge T+1-a$.
   - $\tau_l\vert_{A'_l}$ is a Clifford phase on $A'_l$, and $p_1\vert_{A'_l}$ has degree $\le k$.
   - On $A'_l$, $p=\frac12(1-(-1)^{p_1})$. So the term has valuation $\ge\min(d',\lceil2d'/k\rceil)-2=\lceil2d'/k\rceil-2$.
   - It suffices that $2(T+1-a)/k-2\ge e+1$, i.e. $T\ge a-1+\frac k2(e+3)$. Since $a=\lceil\log_2\lvert\Lambda\setminus U\rvert\rceil\le\lceil\log_2N\rceil$, the stated hypothesis suffices. **Correct.**
   - (Cosmetic: by integrality, $2d'/k>e+2$ already suffices, which saves $k/2$ in the threshold.)
6. **Counting.** $\Lambda\subseteq\mathrm{cl}_k(U)$ gives $N=h_\Lambda(k)\le h_{U\cup\Lambda}(k)=h_U(k)\le\sum_{l\in L}D_k(d_l)$. This is exactly 02 Lemma 2.2's counting step, refereed Correct in 06. $M\ge\lvert L\rvert\ge N/D_k(T)$. **Correct.**

### 2.2 Corollary 4.3 at $k=5$
- **(a)** $v(2^{-j})=-2j$, so $e\le2j$, and $T_0=\lceil\log_2N\rceil-1+\frac52(2j+3)=5\log_2n+O(1)$. Then $M\ge\binom n5/D_5(T_0)=\Omega((n/\log n)^5)$. **Correct.**
- **(b)** A denominator $\le2^{s}$ with $s=(T-\lceil\log_2N\rceil-7)/5$ means $e\le2s=\frac25(T-\lceil\log_2N\rceil)-\frac{14}5$.
  - The "i.e." form is $e\le\frac25(T-\lceil\log_2N\rceil)-3$.
  - The theorem needs $e\le\frac25(T-\lceil\log_2N\rceil+1)-3=\frac25(T-\lceil\log_2N\rceil)-2.6$.
  - Both stated forms imply the needed one, so the corollary is correct; the "i.e." is only not an equivalence.
  - With $T\le n^{3/5-\epsilon}$: $M\ge n^5/(T^5(1+o(1)))\ge n^{2+5\epsilon}(1-o(1))$. **Correct.**
- **(c)** Suppose $\chi\le n^{2+\epsilon}$. For $T\le n^{3/5-\epsilon'}$ with $\epsilon'>\epsilon/5$, the bound $N/D_5(T)>n^{2+\epsilon}$ forces the hypothesis of Thm 4.2 to fail.
  - So $e_H(T)>\frac25(T+1-\lceil\log_2N\rceil)-3$.
  - With $\lceil\log_2N\rceil\le5\log_2n-\log_2120+1$ this reads $\min_Hv(b_l)<-\frac25(T-5\log_2n)+0.24$. That is stronger than the stated $+3$.
  - If $H_T=\emptyset$, then $e_H=0$ and the theorem gives an outright contradiction. So $H_T\ne\emptyset$ as claimed. **Correct.**

### 2.3 The side claims in the "Reading and limits" of §4
- **Exact restricted dependences.** Suppose $\sum_hb_h\tau_h\mathbf 1_{A_h}$ vanishes off $U$, with $\min v=0$.
  - Mod $\varpi$ we have $i\equiv-1\equiv1$, so the reduction is $\mathbf 1_{O_{J_0}}$ over $\mathbb F_2$. Hence $O_{J_0}\subseteq U$.
  - $\mathbf 1_{O_{J_0}}\in\mathrm{RM}(n-T-1,n)$ has minimum weight $2^{T+1}$.
  - **Correct.**
- **Approximate version fails.** This is a correct one-line remark.
- **The (E2) remark** (the determinant bound $\lambda_{\min}\ge2^{-\sum d_h}M^{-M}$) is not re-derived here, and nothing depends on it.

## 3. What class is Theorem 4.2? (Coordinator's question)

**Verdict: the coordinator is right.** Thm 4.2 is an **exact-rank class theorem for $D^n_5$**, not a $T$-bound. There is one refinement: 04's sentence "the $T$-transfer needs only the exact rank" is itself **correct**, and I prove it below. The problem is the next sentence, "counts toward $\chi(\ket T^{\otimes m})$ for its class". That sentence has no content, because the class is not known to contain the images of $T$-decompositions.

### 3.1 The exact transfer (new write-up of a standard fact)
**Proposition 07.1 (exact transfer). Proved.** There is $m=O(n)$ with $\chi(D^n_5)\le\chi(\ket T^{\otimes m})$. More generally, $\chi(\mathbf 1_{\{x:\,g(x)=1\}})\le\chi(\ket T^{\otimes7t})$ for every Boolean $g$ computed by a reversible circuit with $t$ Toffolis.

*Proof.*
1. **The circuit.** Start from $\ket{+}^{\otimes n}\ket{0^r}$. Apply a reversible circuit of $O(n)$ Toffoli/CNOT/X gates that computes the Hamming weight into $O(\log n)$ bits (a tree of adders), writes the flag $[\lvert x\rvert=5]$ into one bit, and uncomputes the weight. Postselect the flag bit on $\ket1$, which is the Pauli projector $\frac12(1-Z)$. The result is $\mathbf 1_{\Lambda_5}\otimes\ket{1}\ket{0^{r-1}}$ exactly.
2. **Toffolis.** Each Toffoli is Clifford$+7T$ exactly.
3. **The $T$ gadget.** Each $T$ gate is realised by the postselected gadget. For $\ket\psi=\alpha\ket0+\beta\ket1$ and $\ket T\propto\ket0+\omega\ket1$, a CNOT from $\psi$ into the magic qubit gives $\alpha\ket0(\ket0+\omega\ket1)+\beta\ket1(\ket1+\omega\ket0)$. Postselecting the magic qubit on $0$ leaves $\alpha\ket0+\omega\beta\ket1=T\ket\psi$.
4. **Rank monotonicity.** So $\mathbf 1_{\Lambda_5}\otimes s_0=c\,\Pi\,C\,(\ket{\mathrm{stab}}\otimes\ket T^{\otimes m})$, with $\Pi$ a product of computational-basis projectors and $C$ Clifford. Clifford maps, tensoring with stabilizer states and Pauli projections do not increase $\chi$, and neither does fixing the ancilla (writeup/dicke (P1), (P2)). $\square$

*Consequences.*
- An **exact** bound $\chi(D^n_5)\ge n^{2+\epsilon}$ gives $\chi(\ket T^{\otimes m})=\Omega(m^{2+\epsilon})$, with no log loss.
- The writeup's §transfer goes through the approximate $T$-count ([BE]+[RS]) and robust rank at $\delta=n^{-O(1)}$. The postselected version shows that exact rank already transfers. The paper could state both. 04's remark "exact is not a detour" is therefore right.

### 3.2 Why this does not make Thm 4.2 a $T$-bound
Let $\ket T^{\otimes m}=\sum_jc_js_j$ be any decomposition. Proposition 07.1 maps it to a decomposition of $\mathbf 1_{\Lambda_5}$ whose pieces are the nonzero $\Pi C(\mathrm{stab}\otimes s_j)$.
- **The depth is fixed by the image, not by the $T$-decomposition.** If the image pieces are independent, $b$ is determined by the pieces alone and lies in $\mathbb Q(i)$, so $e_H$ is a function of the image piece set.
  - Neither the coefficients $c_j$ nor the gadget scalars ($2^{-1/2}$ per postselection, powers of $\omega$) enter.
  - Nothing in the transfer controls the $\varpi$-adic valuations of Cramer quotients of $\{0,\pm1,\pm i\}$-minors of the image.
- **Shallowness is a strong condition in normalised form.** With $c_l=b_l2^{d_l/2}$ (the coefficient of the unit state), $v(b_l)\ge-e$ means $v(c_l)\ge d_l-e$.
  - Take $e\approx\frac25(T-5\log_2n)$. A high piece must then have its normalised coefficient divisible by roughly $2^{(d_l-e)/2}$ 2-adically.
  - Every high piece whose normalised coefficient is a 2-adic unit violates shallowness as soon as $d_l>e$. Examples of such coefficients: $1$, $1/3$, anything of Cramer type with an odd numerator.
  - For a well-conditioned decomposition ($\lvert c_l\rvert\le\mathrm{poly}$), the product formula forces $b_l$ to be small archimedeanly **and** 2-adically bounded. Hence $b_l$ has an odd-prime denominator of height $\ge2^{d_l/2}/\mathrm{poly}$.
  - So in the well-conditioned regime the class consists of decompositions with large odd denominators. There is no reason to expect $T$-images to be of this kind.
- **The class excludes exactly the mechanism a cheap decomposition must use.** By Cor 4.3(c), every decomposition with $\le n^{2+\epsilon}$ terms is deep at every scale up to $n^{3/5}$.
  - Turning the class theorem into a $T$-bound would need the statement "images of $T$-decompositions are shallow at some scale $T\le n^{3/5-\epsilon}$".
  - For images of cheap $T$-decompositions, that statement is equivalent to the conclusion itself. So it is not a reduction.
- **Which known constructions are in the class.** Tile, sieve and mod-4 constructions (writeup/dicke) have unnormalised coefficients $1,\frac12,\frac14$, so they are shallow.
  - However, all their pieces have dimension $O(1)$. The coverage bound (brief: $\lvert A\cap\Lambda\rvert\le\binom d{\le k}$) already handles them.
  - The class is new only for decompositions with high pieces of bounded 2-adic depth. The only natural examples I know are sieves on the whole cube, $\frac14\sum_ji^{-jk}i^{j\lvert x\rvert}$.

**Conclusion.** Thm 4.2 is a genuine, correct, layer-sensitive **exact-rank class theorem**. Its class covers near-full/hyperplane families with shallow coefficients, which addresses agent 01's requirement in that case. It gives no information about $\chi(\ket T^{\otimes m})$. The text in 04 §4 ("counts toward $\chi(\ket T^{\otimes m})$ for its class") and Hand-back item 1 should be reworded to "exact-rank class theorem; transfers to $T$ only via an unconditional exact bound".

## 4. Question 4.4: the $k/2$ gap

**Verdict.**
- The gap is real **for the method**: Lemma 4.1 is sharp (§1.2), and it is sharp exactly for the separators $p_1$ that the closure produces.
- The gap is **not** intrinsic to carving:
  - with no low pieces the full depth is recovered (Prop 07.2);
  - the loss comes only from separators that are XOR-type, not product-type (Prop 07.3).
- Whether the theorem's *conclusion* holds already at depth $\approx T$ is open. By duality it is equivalent to computing the minimal $\varpi$-adic depth exactly, so there is no shortcut.

### 4.1 Examples where depth $\approx d$ is needed
- **Isolating a point on a $d$-flat by Clifford phases on that flat** (41 Lemma 4.4) needs $\min v(b)\le-d$. Summing the identity over the flat gives $1=\sum b_lG_l$ with $v(G_l)\ge d$.
  - Fourier: $\delta_0=2^{-d}\sum_\xi(-1)^{\xi\cdot y}$ has $v=-2d$.
  - Kerdock-dual clusters and the $E(6)\le7$ gadget and its tensor powers: $v\le-6t$ on $6t$-flats.
- **The chain tiling** (04 Prop 3.1) has depth $0$ but uses low pieces. At threshold $T$, $U=F\setminus\{x_0\}$ with $F$ a $(T+1)$-flat, and $x_0\in\mathrm{cl}_k(U)$ for $T\ge k$ (02 sharpness remark). So depth $0$ comes together with closure holding, consistent with Thm 4.2.

**Proposition 07.2 (no low pieces: no loss). Proved.** Suppose $\sum_lb_l\tau_l\mathbf 1_{A_l}=\mathbf 1_Z$ with $Z\ne\emptyset$ and every $d_l>T$. Then $\min_lv(b_l)\le-(T+1-\lceil\log_2\lvert Z\rvert\rceil)$. In particular every exact decomposition of $\mathbf 1_{\Lambda_k}$ into pieces of dimension $>T$ has depth $\ge T+1-\lceil\log_2N\rceil$.
*Proof.* This is the proof of Thm 4.2 with $U=\emptyset$ and $p_1\equiv1$.
- Take $y\in Z$ and $p_2$ isolating $y$ in $Z$ (02 Lemma 2.1), with $a=\lceil\log_2\lvert Z\rvert\rceil$ forms.
- Summing against $p_2$ gives $1=\sum_lb_l\sum_{A_l\cap\{p_2=1\}}\tau_l$.
- Each inner sum is an untwisted Clifford sum on a flat of dimension $\ge d_l-a\ge T+1-a$, with valuation $\ge T+1-a$ (41 Lemma 4.4). $\square$

So the $k/2$ loss is caused entirely by the interaction with the low pieces, through $p_1$.

**Proposition 07.3 (separator-width refinement). Proved.** Keep the setting of Thm 4.2. For $y\in\Lambda\setminus U$, a **Clifford separator of width $w$** is a function
$$p_1=\prod_{j\le r_1}\ell_j\cdot\prod_{j\le r_2}\tfrac12\big(1-(-1)^{q_j}\big),\qquad r_1+2r_2\le w,$$
where the $\ell_j$ are affine forms and the $q_j$ are $\mathbb F_2$-polynomials of degree $\le2$, with $p_1\vert_U=0$ and $p_1(y)=1$.
- If $T\ge\lceil\log_2N\rceil+w+e_H(T)$, then **no** $y\in\Lambda\setminus U$ has a Clifford separator of width $\le w$.
- In particular Thm 4.2's conclusion holds with $\frac k2(e+3)$ replaced by $e+k$ whenever every $y\in\Lambda\setminus U$ outside $\mathrm{cl}_k(U)$ can be separated by a product of affine forms and quadric indicators of total degree $\le k$.

*Proof.* Proceed as in Thm 4.2 with $p=p_1p_2$.
- On the flat $A''=A_l\cap\{p_2=1\}\cap\bigcap_j\{\ell_j=1\}$, of dimension $\ge d_l-a-r_1$, expand
$$\sum_{A_l}\tau_lp=2^{-r_2}\sum_{S\subseteq[r_2]}(-1)^{\lvert S\rvert}\sum_{A''}\tau_l\,(-1)^{\sum_{j\in S}q_j}.$$
- Each inner summand $\tau_l(-1)^{\text{quadratic}}$ is a Clifford phase on $A''$, so each inner sum has $v\ge\dim A''$ (41 Lemma 4.4).
- Hence $v\ge d_l-a-r_1-2r_2\ge T+1-a-w\ge e+1$. The rest is as in Thm 4.2. $\square$

**Why this is not yet an answer to Q 4.4.**
- The set of points without a Clifford separator of width $\le w$ is not the vanishing closure of a *linear* space of functions, because products of quadric indicators are not closed under addition. So the counting step $h_U(k)\le\sum D_k(d_l)$ has no analogue.
- A counting-friendly closure with valuation $\approx d'$ must use test functions that are both a linear space (for counting) and of product type (for valuation). The $0/1$ lifts of $\mathrm{RM}(k)$ are the former but not the latter. The loss sits exactly on XOR-type separators such as $\bigoplus_jy_{3j+1}y_{3j+2}y_{3j+3}$, where Lemma 4.1 is attained.

**Duality remark (Proved, linear algebra over the DVR $\mathbb Z[i]_{(\varpi)}$).** Only exact vanishing on $U$ was used. More precisely, the only requirement is orthogonality to the low pieces, which is weaker. So the optimal test function is:
- any $\mathbb Q(i)$-valued $g$ orthogonal to all low pieces;
- with $\sum_\Lambda g$ a $\varpi$-unit;
- and with $\sum_{A_l}\tau_lg\in\varpi^{e+1}\mathbb Z[i]_{(\varpi)}$ for all high $l$.

Such a $g$ exists iff $\varpi^e\mathbf 1_\Lambda\notin W_H^{R}+W_L$. Here $W_H^R$ is the $R=\mathbb Z[i]_{(\varpi)}$-span of the high pieces and $W_L$ is the $\mathbb Q(i)$-span of the low pieces; in other words, iff no $\mathbb Q(i)$ solution has high depth $\le e$.
- The proof is lattice duality in the quotient $\mathbb Q(i)^{\mathbb F_2^n}/W_L$ over the DVR $R$.
- Given a functional $\lambda$ that is integral on $W_H^R$, zero on $W_L$, and satisfies $v(\lambda(\varpi^e\mathbf 1_\Lambda))=-s<0$, take $g$ representing $\varpi^{e+s}\lambda$. So "the right threshold" in Q 4.4 is the true minimal depth, and any improvement must come from a better *explicit* family of test functions. Prop 07.3 is one such family. The open part is counting for it.

**Quick improvements available now.**
1. The cosmetic integrality saving in §2.1(5).
2. Prop 07.2: no low pieces, full depth.
3. Prop 07.3: product-type separators, full depth.

None of them changes Cor 4.3's exponent bookkeeping in general. They do show that the factor $k/2$ is an artefact of XOR-type degree-$k$ separators.

## 5. The other propositions (task item 2)

### Props 1.1-1.2 (slack dictionary)
**Prop 1.1: Correct after a trivial fix.**
- Re-derived: $1-\delta\le\mathrm{Re}\langle D,f\rangle\le\lVert c\rVert_2(\sum\lvert a_l\rvert^2)^{1/2}$, with $\lVert c\rVert_2^2\le\lVert f\rVert^2/\lambda_{\min}\le(1+\delta)^2/\lambda_{\min}$ and $\lvert a_l\rvert^2\le\min(\rho_k,\lvert A_l\cap\Lambda\rvert^22^{-d_l})/N$. The corollary is $M^{1+\gamma}\ge\frac{(1-\delta)^2}{(1+\delta)^2}N/\rho_k$.
- Re-basing is legitimate: any stabilizer basis of the span (dimension $\le M$) represents the same $f$.
- **Fix:** the split at $T$ uses $\omega(d)\le\omega(T)$ for $d>T$, which holds only past the maximiser of $B_5(d)^22^{-d}$. Either require $T\ge T^\ast=16$ or write $\sup_{d>T}\omega(d)$. (By hand: $B_5(15)=4944$, $B_5(16)=6885$, and $(6885/4944)^2/2=0.97<1$, while the ratio is $>1$ for $d\le15$. So the maximiser is $d=16$, not "$\approx18$".)
- The numerics check out: tensor towers give $5/(1+1.0458)=2.444$, and stars have $\gamma=1$.

**Prop 1.2: Correct after fix.**
- Re-derived. $\lvert\langle D,\phi_L\rangle\rvert\ge(1-\delta)-\lvert\langle D,\phi_H\rangle\rvert\ge(1-\delta)/2$ and $\lvert\langle D,\phi_L\rangle\rvert\le\lVert\phi_L\rVert\sqrt{\mathrm{Cov}/N}$. These give $\lVert\phi_L\rVert\ge\frac{1-\delta}2\sqrt{N/\mathrm{Cov}}$, which is 05 Prop 2.3(A); I re-derived it myself and did not re-read 05.
- **Fixes:**
  - (i) The high-coefficient hypothesis should read $\sum_H\lvert c_l\rvert\,\lvert a_l\rvert<(1-\delta)/2$. As printed ($\lvert c_l\rvert a_l2^{-d_l/2}\sqrt N$) it is dimensionally off; with $a_l$ read as $\lvert A_l\cap\Lambda\rvert$ it is a stronger sufficient condition.
  - (ii) The step $\lVert\phi_L\rVert\ge2(1+\delta)$ needs $\mathrm{Cov}\le N(1-\delta)^2/(16(1+\delta)^2)$. The printed condition omits the factor $(1+\delta)^{-2}$.
- The conclusion is unchanged, with $C=16(1+\delta)^2/(1-\delta)^2$.

**Tolerance table and Remark 1.3: Correct.**
- $k=\lfloor2a\rfloor+1>2a$ as required.
- The claim that tensoring preserves the zoo exponents is fine for the listed families.

### Props 2.1-2.2 (squaring, positivity)
**Prop 2.1: Correct.**
- $s_l\bar s_m$ is a Clifford phase on $A_l\cap A_m$ (a difference of $\mathbb Z_4$-quadratics is $\mathbb Z_4$-quadratic).
- $\lvert\lvert f\rvert^2-\lvert D\rvert^2\rvert\le\lvert f-D\rvert\,\lvert f+D\rvert$ pointwise, then Cauchy–Schwarz, gives $\le\delta(2+\delta)\le3\delta$.
- $N^{-1/2}D=\mathbf 1_\Lambda/N$ gives $R_+(0)\le\chi(D)$.
- Wording: "Refuted as a strategy" should be "barrier: at least as hard as an exact quartic bound". As 04 itself notes, the statement $R_+\ge n^{4+}$ is expected to be true.

**Prop 2.2: Correct.**
- The Steinhaus fourth moment $2(\sum\lvert a\rvert^2)^2-\sum\lvert a\rvert^4$, Hölder with exponents $(3/2,3)$, $\sqrt r\ge\sqrt N\min(r,1/N)$, and the $\ell^1$ identity for probability vectors are all checked. The averaging argument is also checked: $\mathbb E[\lVert F\rVert_{1,\Lambda}-\frac A2(1+\lVert F\rVert^2)]\ge0$, then AM–GM.
- In (b) the proof gives $2\delta'$, better than the stated $2\sqrt2\,\delta'$. This is harmless.

### Props 3.1-3.2 (per-piece statements)
**Prop 3.1: Correct.**
- The first-difference flats partition $\mathbb F_2^n\setminus\{x_0\}$.
- For $j\ge6$ every point of $B_j$ has weight $\ge6$.
- For $j\le5$, $\lvert a_j\rvert^2\le N2^{-(n-5)}$, and the cube contributes $N2^{-n}$. Total $\le161N2^{-n}$.
- So $\Phi(n+1)\ge2^n/(161N^2)$.

**Prop 3.2: Correct.**
- $A\cap\Lambda=\{x_0\}$, and each phase has $\lvert a_l\rvert^2=2^{-6t}/N$.
- $\log_7(64/7)=6/\log_27-1=1.137$.
- It presupposes that the $E(6)$ gadget uses phases of full support on the 6-flat. That is how E(h) is defined in 52/53.

The Warning claim with $\mathbb Z_4$ groups ($\kappa\le p^2M^{3/2}2^{-d}$) and the $\mathbb Z[\zeta_8]$-density remark were not re-derived. The density remark is correct as elementary number theory: $\mathbb Z[i]+2^{-1/2}\mathbb Z[i]$ is dense in $\mathbb C$. Nothing downstream depends on these claims.

### Prop 5.1 (certificates)
**Correct.**
- Lower bound: $1-\delta\le\sum\lvert c_l\rvert\lvert a_l\rvert\le\lVert c\rVert_1\sqrt F$.
- Upper bound: $\lVert c\rVert_1=\sqrt N$ for the point decomposition.
- The certificate $w=D/\sqrt F$ is feasible.
- Duality of extent with its certificate value is standard.
- The conclusion "rank needs conditioning" is exactly $M\ge\lVert c\rVert_1^2/\lVert c\rVert_2^2$.

### Prop 6.1 and Remark 6.2 (restriction)
**Prop 6.1: Correct.**
- $\mathbb E_S\langle\mathbf 1_{C_S}f,D\rangle=q_5\langle f,D\rangle$ holds because $D$ lives on weight $5$.
- The per-$S$ bound uses $\binom m5/N=q_5$.
- Cauchy–Schwarz over $S$, with $q_w\le q_5$ for $w\ge5$.
- $\max_{w<5}q_w/q_5\le(n/(m-4))^5$ gives the stated $\delta$ window.

**"Why it cannot gain" and Remark 6.2 should be labelled Sketch, not Proved.**
- The argument ("every approximant can be accompanied by linear-subspace pieces at no cost") is a heuristic about what restriction can see, not a theorem.
- The tensoring identity $\binom nk^2/\binom{2n}{2k}\to\binom{2k}k4^{-k}$ is correct.

### Theorem 7.1 and Corollary 7.2 (leakage split)
**Thm 7.1: Correct.** Re-derived from scratch, without citing 37.
- For unit $f\in V$: $\sqrt N\lvert\langle f,\psi_\sigma\rangle\rvert\le\sqrt{\lvert\Lambda\cap U\rvert}+\lVert\mathbf 1_{U^c}f\rVert_{1,\Lambda\setminus U}$.
- $\mathbf 1_{U^c}f=\mathbf 1_{U^c}y$ with $y\in V_H\ominus K$, since the low part vanishes off $U$.
- The map $y\mapsto\mathbf 1_{U^c}y$ is injective on $V_H\ominus K$, so $\mathcal L_U<\infty$.
- $\lvert y(x)\rvert=\lvert\langle P_{V_H}\delta_x,y\rangle\rvert\le\sqrt{\Gamma(x)}\lVert y\rVert$ gives both auxiliary bounds. The leakage bound in fact holds on all of $V_H$.

**Cor 7.2: Correct.**
- $\lvert\Lambda\cap U\rvert\le N/16$ and $\mathrm{cap}>1/4$ give $\mathcal L\kappa\ge N/16$.
- With $\kappa\le M^2\mathrm{polylog}$: $\mathcal L\ge n^{1-2\epsilon}/\mathrm{polylog}$ at $k=5$, and nothing at $k=3$.

## 6. Conjecture 7.3 (GPC) and Theorem 7.4 (task item 3)

### 6.1 Theorem 7.4 given GPC
**Verdict: Correct (conditional on GPC($\sigma$)).** Re-derived.
1. **Coverage.** For $t\le n^{3/5-2\epsilon}$ and $M\le n^{2+\epsilon}$: $M\,B_5(t)\le n^{5-9\epsilon}/100\le N/16$.
2. **$H_t\ne\emptyset$.** Otherwise the span consists of functions supported on $U_t$, so $\mathrm{cap}\le\lvert\Lambda\cap U_t\rvert/N\le1/16$.
3. **Applying GPC.** Apply GPC to $H_t$: $\lvert H_t\rvert\le M$ and every dimension is $\ge T'(t)$. This gives $\Gamma\le\gamma=C_0M^\sigma2^{-T'}$, and $\Gamma=0$ off $\bigcup_{H_t}A_h$.
4. **The contradiction.** If the displayed inequality fails, then $\sum_{U_t}\Gamma\le\frac12$, so $\mathcal L\le2$ and $\kappa\le N^2\gamma$.
   - $T'>t\ge t_0$ gives $2N\gamma\le\frac1{16}$.
   - Then Thm 7.1 gives $\sqrt{\mathrm{cap}}\le\frac14+\frac14$, contradicting $\mathrm{cap}>1/4$.
5. **Ladder.** $\lvert U_e\rvert\le M2^e$ gives $e'-e<\log_2(2C_0M^{1+\sigma})=g$.
   - The case "no occupied level in $[t_0,s]$" is handled by the instance at $t=t_0$. So every window of length $g$ in $[t_0,t_1]$ is hit.
   - Hence there are $\ge(t_1-t_0)/g$ distinct dimensions.

The two stated readings also check out: the $k=5$ gain is only the range, and the polynomial slack is unused because GPC makes $\kappa$ tiny. The conclusion is structural (it needs only $\Omega(n^{3/5}/\log n)$ pieces), not a count, and 04 presents it that way.

**Remark 07.4 (what a weaker multi-flat hypothesis gives). Proved, same proof.**
- Suppose only the multi-flat *weak form* $\Gamma_V(x)\le C_0M^a2^{-\epsilon d}$ is assumed, with $\epsilon<1$.
- Then Thm 7.4 holds with $t_0$ replaced by $t_0/\epsilon$.
- The gap bound becomes multiplicative: $\epsilon e'<e+\log_2(2C_0M^{1+a})$.
- So one gets only a **geometric** ladder, with $\Omega(\log(t_1/t_0)/\log(1/\epsilon))=\Omega(\log n)$ levels.
- Why the exponent matters: on one flat, 48b Thm 1.3 bootstraps the weak form to decay rate exactly $2^{-d}$. No multi-flat bootstrapping is known. So GPC with the full rate $2^{-d}$ is genuinely more than the multi-flat weak form, and Thm 7.4's "crowded ladder with additive gaps" needs the full rate.

### 6.2 Is GPC plausible? Does it imply something false?
**Single-flat case: 04's identification is Correct.**
- Fekete (48b Prop 1.5) gives $\log_2A(p)\le\sigma\log_2p$ for $p$ a power of $2$. So $\sigma<\infty$ is exactly single-flat GPC($\sigma$), with $C_0=2^\sigma$ for general $p$ by monotonicity.
- 39's weak form $\Gamma_p(d)\le p^a2^{-\epsilon d}$ gives $\Gamma_p(h_0)\le\frac18$ at $h_0=(a\log_2p+3)/\epsilon$. Then 48b Thm 1.3 gives $\Gamma_p(d)\le2^{h_0-d}=8^{1/\epsilon}p^{a/\epsilon}2^{-d}$, i.e. $\sigma\le a/\epsilon$. Conversely GPC is the weak form with $\epsilon=1$.
- So "single-flat GPC for some finite $\sigma$" $\iff$ 39's weak form $\iff$ 48b's $\sigma<\infty$.
- This is **strictly stronger** than 39 Conj 2.5 ($\log A\le\mathrm{polylog}$), and it implies 47.1($\epsilon$) for every $\epsilon>0$.

**Consistency with data: consistent.**
- GPC asks only for *some* finite $\sigma$. Every finite construction is compatible with it; only an asymptotic family with $\log_2A(p)/\log_2p\to\infty$ could refute it.
- 53's $E(6)\le7$ tensor powers force $\sigma\ge6/\log_27=2.137$.
- Kerdock-dual clusters force $\sigma\ge2$.
- The consequence $E(h)\ge(2^h/C_0)^{1/\sigma}$ is far above the proved $E(h)\ge h/2+1$ (52), but it is **not** contradicted by any known $E$ value.
- For Thm 7.4 any finite $\sigma$ works; $\sigma$ enters only $t_0$ and $g$.

**Multi-flat content: new, and not implied by single-flat.**
- 47 Prop 3.2 puts a codimension-$c$ piece in the span of $2^c$ full-support states. So single-flat GPC implies multi-flat GPC at $d=n-c$ with the weaker bound $C_0M^\sigma2^{(\sigma-1)c}2^{-d}$.
- That loss is polynomial for $c=O(\log n)$ (near-full families, 04's "contains 47.1") and useless at the scales $d\le n^{3/5}$ where Thm 7.4 is applied.
- So the multi-flat extension is a genuine extra hypothesis.

**Tests I ran against multi-flat GPC (all consistent; by hand).**
1. **Truncated chain plus gadget.** The first-difference flats $B_1,\dots,B_{n-d}$ with the cube span $\mathbf 1_F$ for a $d$-flat $F$ (dimensions $\ge d$). Then $E(d)$ phases on $F$ span $\delta_{x_0}$. So $M=n-d+1+E(d)$ and $\Gamma=1$. GPC needs $(n+E(d))^\sigma\ge2^d/C_0$, which is fine iff $E(d)$ is exponential. This is exactly single-flat GPC again. The chain *lowers dimension for free* but cannot go below $d$.
2. **Spreads** ($2^d+1$ $d$-subspaces of $\mathbb F_2^{2d}$ plus the cube) give $\delta_0$ with $M\approx2^d$, so $\sigma\ge1$ suffices.
   - Phases do not help on spreads. If $\delta_x=\sum_jg_j$ with $g_j$ in the span of phases on $F_j$, and the $F_j$ pairwise meet only in $\{x\}$, then each $g_j$ must vanish on $F_j\setminus\{x\}$. So some single flat already spans $\delta_x$.
   - The same argument works for **sunflowers** with kernel $K$: each $g_j$ must be supported on $K$. This reduces to single-flat problems on each $F_j$ (produce a function supported on $K$ from phases on $F_j$, then capture $x$ inside $K$). No multi-flat gain appears. I did not prove a quantitative bound for the first step; it is an $E$-type question in codimension $d-\dim K$.
3. **The $\mathbb Z_4$ ladder** (47 Prop 2.3), **random doubled subcubes**, **padding** and **hyperplane families**: covered by 04's zoo check. For hyperplanes it is exact up to a factor $2$, via 47 Prop 3.2 with $c=1$.
4. **Pieces of dimension $0$** (the chain tiling) make GPC vacuous ($d=0$). This is not a counterexample.

**Does GPC imply something known false or BG-hard?** I found nothing known false.
- Its strongest consequence is exponential $E(h)$. By Hadamard duality this is the statement that spanning $\ket{+^h}$ needs exponentially many stabilizer states whose Lagrangians are transverse to $L_X$.
- I see no reduction of this to Bravyi–Gosset. It is not implied by any known theorem either.
- **Verdict: Conjecture, plausible, strong.** It is stronger than every single-flat conjecture used in round 23. Its multi-flat part is supported only by the zoo and by the spread/sunflower arguments above.

**One caution on the zoo line in 04.** "Chain tiling ... $d=0$ there" is right. But the *truncated* chain (test 1) is the relevant multi-flat test. It shows that a single-flat configuration on a $d$-flat can be embedded among pieces of all dimensions in $[d,n]$ at additive cost $n$. So the natural mixed-dimension families add nothing beyond single-flat $\sigma$ plus $O(n)$. Multi-flat GPC contains single-flat GPC trivially, so any proof of it must prove single-flat $\sigma<\infty$ as well.

## 7. Verdict table

| item | verdict | note |
|---|---|---|
| Lemma 4.1 | **Correct** | This is Ax/McEliece divisibility via the elementary $\prod(1-2m)$ proof. Sharp including the ceiling (twisted example $6(1+i)$ at $k=3$, $d'=4$). |
| Thm 4.2 | **Correct** | Valuations re-derived; low coefficients genuinely unrestricted; a $\mathbb Q(i)$ solution always exists. Remark: $e_H$ refers to the chosen solution, which is unique for minimal decompositions. Cosmetic: $\frac k2(e+2)$ with strict inequality suffices. |
| Cor 4.3 (a)(b)(c) | **Correct** | (b): "i.e." is not an equivalence, but both forms suffice. (c) holds with $+0.24$ in place of $+3$. |
| §4 "counts toward $\chi(T)$ for its class" | **Wrong as phrased** | Exact-rank class theorem only. The exact transfer itself is true (Prop 07.1), but nothing makes $T$-images shallow (§3.2). |
| Q 4.4 ($k/2$ gap) | open; **gap is a method artefact** | No loss without low pieces (Prop 07.2) or with product-type separators (Prop 07.3). The loss sits on XOR-type separators. Counting for non-linear closures is the open step. |
| Restricted-dependence remark (§4) | **Correct** | Reduction mod $\varpi$ and the RM minimum weight. |
| Prop 1.1 | **Correct after fix** | $\omega$ is monotone only for $d\ge16$ (not $\approx18$). |
| Prop 1.2 | **Correct after fix** | Hypotheses: $\sum_H\lvert c_l\rvert\lvert a_l\rvert<(1-\delta)/2$ and $\mathrm{Cov}\le N(1-\delta)^2/(16(1+\delta)^2)$. |
| Tolerance table, Remark 1.3 | **Correct** | |
| Prop 2.1 | **Correct** | "Refuted as a strategy" should be "barrier: as hard as an exact quartic bound". |
| Prop 2.2 | **Correct** | (b) holds with $2\delta'$. |
| Prop 3.1 | **Correct** | |
| Prop 3.2 | **Correct** | Exponent $1.137$ checked. |
| Prop 5.1 | **Correct** | |
| Prop 6.1 | **Correct** | "Why it cannot gain" and Remark 6.2 are Sketch, not Proved. |
| Thm 7.1 | **Correct** | Re-derived without citing 37. |
| Cor 7.2 | **Correct** | |
| Conj 7.3 (GPC) | Conjecture: **plausible, strong** | Single-flat case $\iff\sigma<\infty\iff$ 39 weak form (via 48b Thm 1.3), strictly stronger than 39 Conj 2.5. The multi-flat part is new. No known falsity; consistent with $\sigma\ge2.137$. |
| Thm 7.4 | **Correct (conditional)** | The reduction is exact. The weak multi-flat form gives only a geometric ladder (Remark 07.4). |
| B5, Warning/$\mathbb Z_4$ claim in §3, (E2) determinant bound | not re-derived | Nothing in the verdicts above depends on them. |

No Gaps and nothing Wrong in the mathematics. The one Wrong entry is an interpretive claim about $T$.

## Hand-back

**Main results (labels).**
1. **Lemma 4.1, Thm 4.2, Cor 4.3: Correct.**
   - Lemma 4.1 is exactly Ax–McEliece divisibility in $\varpi$-adic form, and it is sharp.
   - Thm 4.2 is a correct **exact-rank class theorem**. The coordinator's reading is confirmed: it is **not** a $T$-bound, since nothing forces images of $T$-decompositions to be 2-adically shallow.
   - For a well-conditioned decomposition, shallowness even forces odd-prime denominators of height $\ge2^{d/2}/\mathrm{poly}$.
2. **Prop 07.1 (Proved, new write-up):** exact transfer $\chi(D^n_5)\le\chi(\ket T^{\otimes m})$ with $m=O(n)$, by postselected Toffoli weight-counting. So an **exact** $\chi(D^n_5)\ge n^{2+\epsilon}$ already gives $\chi(\ket T^{\otimes m})=\Omega(m^{2+\epsilon})$, with no log loss and no robustness needed. The writeup's §transfer states only the robust route.
3. **Prop 07.2 (Proved):** with no low pieces, exact decompositions of $\mathbf 1_Z$ into pieces of dimension $>T$ have depth $\ge T+1-\lceil\log_2\lvert Z\rvert\rceil$. This is full carving depth, with no $k/2$ loss.
4. **Prop 07.3 (Proved):** the $k/2$ loss disappears for Clifford (product-type) separators of width $w$: threshold $T\ge\lceil\log_2N\rceil+w+e$. The loss comes only from XOR-type degree-$k$ separators. The missing piece is a counting bound for the resulting non-linear closure.
5. **Duality remark (Proved):** the optimal test function in Thm 4.2's method attains the true minimal depth. So Q 4.4 is equivalent to computing minimal $\varpi$-adic depth, and there is no shortcut.
6. **Remark 07.4 (Proved):** Thm 7.4 under the multi-flat *weak form* ($2^{-\epsilon d}$) gives only a geometric ladder with $\Omega(\log n)$ levels. The additive crowded ladder needs the full rate $2^{-d}$, which is known to bootstrap only on one flat (48b Thm 1.3).
7. **Everything else in 04 checked Correct or Correct after fix** (see the table).
   - Two hypothesis fixes in Prop 1.2.
   - The $\omega$ monotonicity threshold in Prop 1.1 is $16$.
   - Relabel "Why it cannot gain"/Remark 6.2 as Sketch.
   - Reword "Refuted as a strategy" in Prop 2.1 and the $T$-sentence in §4 and Hand-back item 1.

**Best exponent at $k=5$ and class.** Unchanged from 04.
- **Exact class** (bounded 2-adic depth of high pieces above $5\log_2n+O(1)$): $\Omega((n/\log n)^5)$.
- **Robust:** nothing unconditional beyond Prop 1.1. Under GPC, non-ladder families need $>n^{2+\epsilon}$.

**GPC assessment.** GPC is plausible and consistent with every known value, including $E(6)\le7$, $\sigma\ge2.137$, Kerdock, spreads and truncated chains. I found no implication that is known false. It is strong: its single-flat part is $\sigma<\infty$, which is stronger than 39 Conj 2.5, and its multi-flat part is new. Thm 7.4's reduction from it is correct.

**Next step.**
- (i) Q 4.4 via a linear family of product-type test functions: for example, the span of $\{\mathbf 1_F\cdot(-1)^{q}\}$ over flats $F$ and quadratics $q$, restricted to functions vanishing on $U$. The needed count is $\dim$ of this family on $U$ against the number of layer points.
- (ii) A multi-flat bootstrapping lemma (a doubling inequality for families of mixed dimension). It would upgrade Remark 07.4's geometric ladder to 04's additive ladder, and it is the natural first step toward multi-flat GPC from single-flat $\sigma<\infty$.

**Needs from other routes.**
- Agent 02 or 06: does 02's mod-$2^r$ closure (Lemma 5.1) give a linear family with twisted-sum valuation $\approx d'$? That would close Q 4.4.
- Coordinator: consider adding Prop 07.1 (the exact transfer) to the paper's §transfer.

