# The full Pauli orbit suffices for the configuration bound

**Research note, 15–16 December 2026.** This gives a proposed resolution of CUT (S46744) and a barrier for the exact T exponent goal S43105. Sections 1–3 use only [Li's untwisting lemma, Theorem 2.1](https://arxiv.org/abs/2611.04175) beyond standard spectral properties. Sections 4–5 state the additional, unchecked rectangular exponent inputs they need. Sections 6–7 and the dimension estimates in Section 11 are elementary restrictions on finite degenerations. The best exact lower exponent in the literature remains $0.0656263017\ldots$.

[JOINT.md](JOINT.md) computes the asymptotic cost of the worst stabilizer on a general map. At spectral points with a common center it reduces the search for a better two-input exponent to the full Pauli maps, assuming the square matrix multiplication upper bound. [LIFTS.md](LIFTS.md) treats one input at arbitrary spectral points.

For a three-party spectral point $\phi$ write $t=d_\phi(B,C)$, so $\phi(E_{BC}(m))=m^t$ for the shared label $E_{BC}(m)=\sum_{j=1}^m|j\rangle_B|j\rangle_C$. We use $0\le t\le1$, monotonicity under local maps, multiplicativity and ordinary direct-sum additivity. The last property gives subadditivity for ordinary sums by folding. When the pieces share the $A$ space but have independent direct-sum spaces at $B,C$, Li gives
~~~math
 \phi\left(\boxplus_A T_i\right)^{1/t}\ \ge\ \sum_i\phi(T_i)^{1/t}
 \qquad(t>0).
~~~
This follows already from Theorem 2.1, including when the isomorphisms act on the shared space. For $q$ isomorphic pieces the theorem asymptotically extracts one piece tensored with $E_{BC}(q)$, and spectral points respect asymptotic restriction by multiplicativity. In the general case take the $`N`$th power and project to words of any one type $(n_i)$, $\sum n_i=N$. These pieces are isomorphic by permuting the factors. The theorem gives the lower bound $\binom{N}{(n_i)}^t\prod_i\phi(T_i)^{n_i}$. Raise to $1/t$ and sum over types, paying at most $`(N+1)^{\#\{i\}}`$ on the left. Taking $`N`$th roots gives the displayed inequality. All logarithms are base two.

There is also a written proof of the spectral inequality in [Amanov, van den Berg and Zuiddam, Lemma 4.6](https://arxiv.org/pdf/2610.30054#page=23). It can be used in place of the untwisting lemma here.

## 1. CUT by adding one shared label

Let $G=\mathbb Z_4^b$, $v_g=\bigotimes_{j=1}^b(|0\rangle+i^{g_j}|1\rangle)$ and
$\Theta_S=\sum_{g\in S}v_g\otimes|g\rangle_B|g\rangle_C$ for $\varnothing\ne S\subseteq G$.
The full tensor $\Theta_G$ is isomorphic to $L_T^{\otimes b}$, the full Pauli configuration of $T^{\otimes b}$ (S44023, S46740). Indeed the four single-qubit Pauli images have amplitude ratios $\zeta,-\zeta,\zeta^{-1},-\zeta^{-1}$ for $\zeta=e^{i\pi/4}$. After removing a common diagonal phase these ratios are the four fourth roots of unity. Individual column scalings can be absorbed at $B$.

**Claim (S46744).** At every spectral point,
~~~math
 \phi(\Theta_S)\le\phi(L_T)^b\left(\frac{|S|}{4^b}\right)^t . \tag{1}
~~~

**Proof.** Give both $B$ and $C$ an extra register indexed by $s\in S$. Then
~~~math
\begin{aligned}
 \Theta_G\otimes E_{BC}(|S|)
 &=\sum_{g\in G,\,s\in S}v_g\otimes|g,s\rangle_B|g,s\rangle_C\\[2pt]
 &=\sum_{a\in G}\underbrace{\sum_{s\in S}v_{a+s}
             \otimes|a+s,s\rangle_B|a+s,s\rangle_C}_{T_a}.
\end{aligned}
~~~
The blocks have disjoint basis labels at **both** $B$ and $C$ because $(g,s)$ determines $a=g-s$. Each $T_a$ is locally isomorphic to $\Theta_S$, by relabeling and applying $\bigotimes_j\operatorname{diag}(1,i^{a_j})$ at $A$. Li and multiplicativity give
~~~math
 \phi(\Theta_G)|S|^t\ge |G|^t\phi(\Theta_S).
~~~
If $t=0$, project directly onto the cut. This proves (1). Even the formerly problematic $`S=\{0,1,2\}`$ just uses the twelve pairs $(g,s)$ split into four blocks of three. $\square$

The proof works for any finite group orbit up to projective scalars, and for a multiset if the second label distinguishes occurrences. It removes the packing defect in S46741. In particular, a CONF witness (S43146) would imply FULL (S46743) by S46742, with no tiling assumption. Explicitly, such a witness has $b=2P$, $\log|S|\le Q+37P/32$, and value at least $2^{P(d_{AB}+d_{AC})+Qt}$. Substitution in (1) gives $2\log\phi(L_T)\ge d_{AB}+d_{AC}+(91/32)t$.

## 2. Sharpness of the stabilizer bound in exponential rate

Take **any** $m$ distinct projective $n$-qubit Paulis $P_g$, indexed by $S$. Let $D=2^n$ and
~~~math
 \Lambda_S(\psi)=\sum_{g\in S}(P_g\psi)\otimes|g\rangle_B|g\rangle_C,
 \qquad K_S=\max_{s\ \mathrm{stabilizer}}\phi(\Lambda_S(s)).
~~~
The orbit of a stabilizer lies in an orthonormal basis up to scalars. If the nonempty cosets of its stabilizer Lagrangian have counts $m_j$ in $S$, then $\phi(\Lambda_S(s))=\sum_j m_j^t$ by ordinary direct-sum additivity. There are at most $D$ nonempty cosets. We have
~~~math
 m^t\left(\frac{m(D+1)}{m+D}\right)^{1-t}
 \ \le K_S\le\ m^t\min(D,m)^{1-t}. \tag{2}
~~~

For the upper bound use concavity. For the lower bound take a uniformly random Lagrangian in the binary symplectic space of projective Paulis. Any given nonzero difference belongs to it with probability $(D-1)/(D^2-1)=1/(D+1)$, by transitivity or double counting. Therefore
~~~math
 \mathbb E\sum_j m_j^2=m+\frac{m(m-1)}{D+1}.
~~~
Choose a Lagrangian with at most this many ordered collisions, and any stabilizer state with this Lagrangian. Hölder gives $m^{2-t}\le(\sum_jm_j^t)(\sum_jm_j^2)^{1-t}$, proving (2). The endpoint $t=0$ counts only nonempty classes.

For the three-letter lift, $m=3^n$, the ratio of the upper to lower bound is at most $(1+(2/3)^n)^{1-t}$. Thus improving Jensen on **all** stabilizers cannot improve its exponential rate. This is an existence argument. It does not assert that a decomposition attaining the stabilizer rank must contain such a state.

## 3. Exact optimum of the orbit method

Consider certificates based on linearity and subadditivity of the form
$\chi(T^{\otimes n})\ge \phi(\Lambda_S(T^{\otimes n}))/K_S$.
One can also lower-bound the numerator using any degeneration of the configuration. At a fixed spectral point, define
~~~math
 \gamma_\phi=\log\phi(L_T)-1-t .
~~~
This is nonnegative. Split the four labels of $L_T$ into two pairs of independent vectors. Each pair is a two-term unit tensor of value $2$. Li gives $2^{1+t}$, or use one pair when $t=0$.

For $m\ge D$, (1) and (2) show
~~~math
 \frac{\phi(\Lambda_S(T^{\otimes n}))}{K_S}
 \le 2^{n\gamma_\phi}\left(\frac{m+D}{m(1+1/D)}\right)^{1-t}
 \le 2^{n\gamma_\phi+1-t}.
~~~
For $m<D$, the numerator is at most $m$ by subadditivity, and (2) gives a ratio at most $2^{1-t}$. For the full orbit every stabilizer has exactly $D$ classes of size $D$, so the ratio is exactly $2^{n\gamma_\phi}$.

Thus **even using exact worst-case stabilizer prices**, optimizing over sets of distinct Pauli labels, block sizes increasing to infinity, and spectral points gives asymptotic rate exactly $\sup_\phi \gamma_\phi$. For a fixed small block, an improved denominator at one length cannot simply be raised to a power because the allowed stabilizers at larger lengths can be entangled across blocks. Applying (2) to the Cartesian powers addresses this issue. Using the Jensen denominator of S43147 directly removes the additive bit for every length by (1).

**Repeated labels.** The same asymptotic statement holds for arbitrary multiplicities. Order distinct labels by decreasing multiplicity $a_1\ge\cdots\ge a_M>0$. For $k=1,2,4,\ldots\le M$, consider positions $k$ through $\min(2k-1,M)$. This part of the numerator is a restriction of $k$ distinct labels, each repeated $a_k$ times, by padding with extra labels and then projecting. Its price in multiplicative units is at most $a_k^t$ times the uniform upper bound for a set of size $k$. The full denominator dominates the first $k$ labels repeated $a_k$ times, so is at least $a_k^t$ times the uniform lower bound in (2) at $m=k$. The preceding ratio estimate used only the cardinality, so it applies separately to each group. Summing gives an overall ratio at most $(2n+1)2^{n\gamma_\phi+1-t}$ since $M\le4^n$. This works even if the largest multiplicity grows superexponentially.

To exceed $0.07$ by this method it is necessary and sufficient to exhibit a point with $\phi(L_T)>2^{1+t+0.07}$. An improved price estimate for a cut would yield such an estimate for the full orbit. The argument leaves open other linear maps and the use of special properties of the stabilizers in optimal decompositions.

## 4. Asymmetric prices do not improve the standard three-letter argument

This last claim is about the **particular** degeneration in the [Liu–Zhou appendix](https://arxiv.org/abs/2612.02236). Assume the [upper bound on general rectangular matrix multiplication exponents, Theorem 1.2](https://arxiv.org/abs/2610.30054). Put $u=d_\phi(A,C)$ and $v=d_\phi(A,B)$. Even using Li before the arithmetic-geometric mean step, the resulting exponent
~~~math
 t\log(2^{u/t}+2^{v/t})-1-t\log(3/2)
~~~
is at most $a-1/2+1/(16a)$ for $a=\log(4/3)$. At $t=0$ interpret the first term as $\max(u,v)$.

Indeed, entropy duality writes this expression as the maximum over $p\in[0,1]$ of
~~~math
 pu+(1-p)v+s t-1,\qquad s=h_2(p)-\log(3/2).
~~~
Assume $p\ge q=1-p$ by swapping $u,v$ if necessary. Since $h_2(p)-q\le\log(3/2)$ (maximum at $q=1/3$), we have $s\le q$. If $s\le0$ the expression is nonpositive. Otherwise the wire price bound is $\omega(p,q,s)-1$. For $0<s\le pq$ this is zero. For $pq<s\le q$ the rectangular upper bound gives
~~~math
 \omega(p,q,s)-1\le \frac{(s-pq)^2}{4pqs}.
~~~
Writing $r=s/(pq)>1$ makes the right side $(r-1)^2/(4r)$, increasing in $r$. Finally $h_2(p)\le1-(1-4pq)/(2\ln 2)$ by the second derivative bound on binary entropy. Since $a<1/(2\ln 2)$ this yields $s\le4apq$. Substituting $r=4a$ gives the claimed ceiling. Equality in the optimized route follows under the matching rectangular lower bound at shape $(1,2a,1)$ used by Liu–Zhou.

This rules out two natural optimizations of the three-letter proof. It does not establish the value of the full four-letter tensor.

## 5. The feasible range for the proposed $M_3$ degeneration

Consider the suggestion that the generic $2\times3\times3$ pencil $M_3$ might asymptotically restrict to $\langle\sqrt2,\sqrt2,L\rangle$. The notation means three binary logarithmic wire rates $(1/2,1/2,s)$, with $s=\log L$ on $BC$. Round dimensions subexponentially. We assume the [rectangular lower bound for shape $`(1,k,1)`$, Corollary 2](https://people.csail.mit.edu/virgi/rectangularmultopt.pdf) for both $k>1$ and $k<1$, with the [matching upper bound](https://arxiv.org/abs/2610.30054). This uses more shapes than the single one needed in Liu–Zhou.

**Necessary condition.** $M_3$ has rank three by its three-term diagonal presentation and the $B$ flattening. Thus any such degeneration with $s\ge1$ requires
~~~math
 \log 3 \ \ge\ \omega(1/2,1/2,s)=\tfrac12\omega(1,2s,1)
 =s+\tfrac12+\frac{1}{16s}.
~~~
The proposed $L=3/\sqrt2$ already makes $s+1/2=\log 3$, so the last term rules it out. With $h=\log 3-1/2$ this gives
~~~math
 s\le s_*=\tfrac12\left(h+\sqrt{h^2-1/4}\right)=1.023922739\ldots,
 \quad L\le 2.033440446\ldots .
~~~
This is a constraint on an asymptotic restriction, which must work at **every** spectral point. It does not rule out a better inequality at one selected point.

**What would suffice.** Subtracting the stabilizer cost from the target's log value gives $(u+v)/2+z t-1$ for $z=s-\log(3/2)$. Maximizing over spectral points by Strassen duality gives
~~~math
 \omega(1/2,1/2,z)-1=z-\tfrac12+\frac1{16z}.
~~~
For $1\le s\le s_*$ this increases from $0.06562630\ldots$ to $0.08134215\ldots$. To get strictly past $0.07$ from this target alone requires
~~~math
 s>\log(3/2)+\tfrac12\left(0.57+\sqrt{0.57^2-1/4}\right),
 \qquad L>2.009451591\ldots .
~~~
A convenient sufficient target is **$s=1007/1000$**, which would give $0.07012860\ldots$. Equivalently one can try to extract wires of $500,500,1007$ bits per $1000$ copies of $M_3$ asymptotically. This target passes the rank test. I have no proof of such an extraction.

**Weaker goal at a single point.** For $z=1.007-\log(3/2)$ let $\phi$ expose the shape $(1/2,1/2,z)$. It suffices to show
~~~math
 \log\phi(M_3)\ge (u+v)/2+1.007t
~~~
at that point alone. Equation (1) with the three-label cut gives $\log\phi(L_T)\ge\log\phi(M_3)+t\log(4/3)$, so this would also improve the full-orbit certificate. The implication is one-way. A direct lower bound on $\phi(L_T)$ can succeed even if this cut falls short.

One can even keep the **original Liu–Zhou point**. Put $a=\log(4/3)$ and choose a point attaining $\omega(1/2,1/2,a)$. Its affine function $(u+v)/2+st$ is below $\omega(1/2,1/2,s)$ for every $s$ and touches it at $s=a$. Differentiating the latter there fixes $t=1-1/(16a^2)$ and then $(u+v)/2=1/2+1/(8a)$. The threshold for a rate above $0.07$ is
~~~math
 \log\phi(M_3)>1.07+t\log(3/2)=1.442719504\ldots
~~~
against the current lower bound $(u+v)/2+t=1.438345806\ldots$. A gain of **$0.004374$ bits** suffices. On the full tensor the corresponding threshold is $\log\phi(L_T)>1.07+t=1.707168201\ldots$. These tests concern one point, so they avoid the rank obstruction on universal degenerations in the first part of this section.


## 6. A finite obstruction at the three-letter pencil

Call a piece *full* when it is
~~~math
 W_{p,q}=\sum_{i=1}^p\sum_{j=1}^q a_{ij}\otimes b_i\otimes c_j,
 \qquad pq=D=2^b,
~~~
with each family a basis of the indicated space. The piece is the product of wires $AB$ and $AC$. A target can have $`N`$ such pieces sharing $A$ with independent spaces at $B,C$. Each can use an arbitrary basis at $A$, even if they have different shapes. A wire $E_{BC}(L)$ duplicating a piece counts as $L$ pieces.

**Proposition.** If $\Theta=\sum_{g=1}^k v_g\otimes e_g\otimes e_g$ with $\dim A=D$ degenerates to such a target, then
~~~math
 N \le \min_{0\ne f\in A^*} |\{g:f(v_g)\ne0\}|. \tag{3}
~~~
In particular no finite degeneration of $M_3^{\otimes b}$ to full pieces can give $N>2^b$. More generally, if the columns (with arbitrary repetitions) are drawn from the product of $b$ alphabets of at most three qubit lines apiece, then $N\le (2/3)^b k$.

**Proof.** At any nonzero covector the target slice is a block diagonal matrix with a nonzero matrix in every block, of total rank at least $`N`$. Fix a source covector minimizing (3). A restriction approaching the target must eventually have an invertible map on $A$, since the target has full $A$ flattening rank. Move the covector through this map by inverse transpose and normalize to unit norm. Its slice of the restriction has rank at most the right side of (3) by the original diagonal formula. Take a convergent subsequence of the covectors. At the limit the covector is nonzero and the same rank bound holds by closedness of the determinantal variety.

Pad each alphabet to three lines. Independently at each position choose a uniform line and take a nonzero covector killing it. Their tensor product leaves $(2/3)^bk$ columns alive on average. For the complete three-letter product the minimum is exactly $2^b$. To see the reverse inequality, split a nonzero multilinear functional by the first qubit. At least two of the three resulting functionals on the remaining qubits are nonzero, and induction applies. All triples of distinct qubit lines are projectively equivalent, so this covers any concise three-letter pencil with three distinct eigenvalues. $\square$

The bound is sharp for $M_3^{\otimes b}$. In a basis write its columns as $a_0,a_1,a_0+a_1$. Change basis to the cyclic presentation $\sum_{j\in\mathbb Z_3}(a_0 b_j c_j+a_1 b_j c_{j+1})$ by first mapping the lines to the three cube-root ratios and then Fourier transforming the last two spaces. In this presentation keep the four edges at $j=0$ or at $c_2$. To see the degeneration, give $b_0$ weight $-1$, $c_0,c_1$ weight $1$ and the other vectors weight zero. All other terms have positive weight. The result is the sum of $W_{1,2}$ and $W_{2,1}$ along $A$. Take powers.

At symmetric wire prices this shows that the lower bound from adding the individual full-piece prices by Li cannot improve on the three-letter rate for any such set. Indeed $\log\phi(W_{p,q})=b u$ when $u=v$. The rate charged with the uniform stabilizer bound of S43147 is then $u-1+t(1+b^{-1}\log(N/k))$. Equation (3) limits it to $u-1+t\log(4/3)$. The same count bounds the symmetrized argument using the geometric mean on paired shapes.

In particular, the extraction at $s=1.007$ in Section 5 is impossible at **any single finite block with the entire first space retained**, even with both sides tensored with a shared $BC$ label of the same size. This conclusion has a precise limitation. A loss of first-space dimension, or subexponential overhead in copies of the source, can invalidate (3). The asymptotic preorder in Section 5 allows such losses.

## 7. Arbitrary identifications at two qubits

There is a separate obstruction for $b=2$ that works even with four letters or general columns. It addresses the arbitrary identifications left open in Section 2 of the notes in [the configuration round](../auto-S43146-configuration-tensors/README.md#02-thresholds-and-koszul).

**Proposition.** Every semidirect sum of $`N`$ full pieces with $\dim A=4$ has border rank at least $9N/4$. The same argument at $\dim A=2$ gives $3N/2$. Thus no such one- or two-qubit construction beats the three-letter count, even if the local map on $A$ mixes the qubits arbitrarily.

**Proof.** For $D=2$ add the $B,C$ flattening ranks. Every piece contributes three and a tensor of border rank $k$ contributes at most $2k$.

For $D=4$ let $x$ count the shapes $(1,4),(4,1)$ and $y$ count $(2,2)$. The two flattenings give $5x+4y\le 2k$. Project $A$ generically to $A'$ of dimension three. Apply the Koszul flattening
~~~math
 B^*\otimes A'\longrightarrow C\otimes\wedge^2 A',\qquad
 \beta\otimes z\longmapsto \sum_i\beta(b_i)c_i\otimes(a'_i\wedge z)
~~~
to the projected tensor written as $\sum_i a'_i b_i c_i$. A simple tensor contributes rank at most two. Hence the rank is at most $2k$, again by closedness. It adds across the pieces, since the domain splits at $B$ and the codomain at $C$.

Each skew piece has rank three because its projected vectors span $A'$, and exchanging $B,C$ transposes the matrix up to signs. For a square piece the rank is six. One can arrange the three slices to be $I,X,Z$ (the identity and the two real Pauli matrices). The kernel equations for three two-vectors are $z_2=Xz_1$, $z_3=Zz_1$, $Xz_3=Zz_2$. The commutator $XZ-ZX$ is invertible. Thus the determinant polynomial is nonzero for each square piece, in its own basis. Finitely many nonempty Zariski open conditions on the same projection hold simultaneously.

We obtain $3x+6y\le 2k$. Add a third of this inequality to the first one to get $6(x+y)\le8k/3$, as claimed. The power of the three-letter split in Section 6 meets both inequalities. In particular five square pieces and two skew pieces cost at least $18$ by the Koszul inequality alone, regardless of the seven identifications. $\square$

## 8. Three qubits and the CONF threshold

The [finite block proof](SMALL.md) extends the obstruction through three qubits, allowing each piece to use just part of the first register. It uses a quadratic form that vanishes on the product columns and survives a changing basis. The proof also applies the square Landsberg–Ottaviani bound to rule out the specific witness S43146 through twelve qubits. The [unequal-price estimate](ASYMMETRIC.md) uses the rectangular upper bound of Section 4. It covers all one-, two- and three-qubit configurations with at most $4^b$ labels on $b$ qubits.

## 9. A single test for the exact exponent

At the Liu–Zhou point, improving the full-orbit estimate is equivalent to a strict lower bound for the price of
~~~math
              P_2=a_0b_0c_0+a_1b_0c_1+a_0b_1c_1+a_1b_1c_2.
~~~
The [pencil proof](PENCIL.md) shows that the threshold is $\log_2\phi(P_2)>1.2707486468\ldots$ and a bound of $1.278$ would suffice to exceed $0.07$ per T. It also gives an equivalent test over all $2\times b\times c$ tensors and a finite obstruction to one proposed split of the square of $P_2$. Establishing the strict bound remains open.

Section 4 of that note shows that $\phi(P_2^{\otimes2}\otimes E_{BC}(2))\ge\phi(P_8\otimes E_{AC}(2))$ at this one point would give an exponent above $0.07231488$. The map-pair invariant rules out proving this by an exact degeneration at equal powers, even with a common catalyst. The comparison at one point is open.

The [product formula](PRODUCTS.md) gives another obstruction that permits reductions of the dimensions at the second and third legs. It treats arbitrary products of two pencils at all sizes. For example the projected Koszul ranks in the comparison above are 22 and 24. Even if we change the common input identifications in the two output summands, the second rank stays 24.

## 10. Restrictions valid at all lengths

For the target of S43146 each half of the first register has $P$ qubits. The output basis matters. Averaged over the input labels, the first map must produce Schmidt rank at least $2^{27P/32}$ across these halves in the specified target basis. The [mixed flattening proof](MIXED.md) gives a condition even for pricing sums of stabilizer tensors, with independent Clifford changes on the first leg of every piece. It reduces the simultaneous bounds on all cuts to choosing suitable pairs of binary coordinates.

[Six inputs with a binary output](SIX-BINARY.md) gives a sharp lower bound of 729 on the sum of 64 ranks for the 2 by 32 split. The argument also gives a quantitative bound on the input kernel when a restriction of one output makes the map lose rank. The number of full pieces under the product-column assumption is at most $64m/729$ for this split. The other nontrivial six-input splits are 4 by 16 and 8 by 8.

[All five input qubits](FIVE-INPUTS.md) completes the case of arbitrary five-qubit isomorphisms. The 32 mixed ranks sum to at least 243 for every output split. The new case has output dimensions 4 and 8. The proof gives a simultaneous restriction using polynomial relations and checks a finite list of rank constraints. The main verifier needs a C++17 compiler. A second check uses OR-Tools. For $m$ product columns, even with unrelated identifications on the pieces, the bound is $32m/243$ full pieces on five inputs and $m(2/3)^n$ on products of groups of at most five.

[Five inputs with a qubit output](TRANSFER.md) proves that all 32 mixed ranks sum to at least 243 for the 2 by 16 split. The proof counts the dimensions lost when a generic evaluation misses part of its target. The new inequality on evaluations holds for any number of inputs.

[Four input qubits](FIBERS.md) extends the rank-sum obstruction to arbitrary isomorphisms from up to four qubits to a rectangular matrix space. The 16 mixed ranks on four inputs sum to at least 81. For product columns this gives at most $16m/81$ full pieces, allowing a separate complex identification on every piece. The result multiplies over disjoint groups of up to four inputs.

In the cycle basis there is a different obstruction allowing **arbitrary first maps** at every length. If both other maps are monomial, one can obtain at most $m(2/3)^n$ disjoint full rectangular blocks with independent vectors in each, from a product of cycles with $m$ rows. This gives a sharp bound on three-letter powers. Section 4 of [MIXED.md](MIXED.md) also treats unequal prices and products of paths.

[Every length with one binary output](UNITARY.md) is now covered for unitary maps and permutations with arbitrary nonzero weights. The rank sum is at least $3^n$. Equality forces a single input to go independently to the binary output. In the unitary case the excess is bounded below using the Pauli coefficients on three or more sites.

## 11. Attaching wires to one pencil

[REGISTERS.md](REGISTERS.md) shows that attaching arbitrary matrix wires to a single pencil and splitting it into full rectangular pieces cannot improve the estimate of Section 9 by pricing the pieces separately. This holds for every restriction, including when the two unshared dimensions drop, and for every degeneration keeping all dimensions. Any one of the three legs can be shared.

For example, with the two-slice leg shared, let the original pencil have dimensions $2,b,c$ and add wires of sizes $s,r$ from that leg to the other two. Every full piece uses all $2sr$ coordinates on the shared leg. A degeneration retaining all dimensions forces each output rectangle to have dimensions $(s,2r)$ or $(2s,r)$. The count is at most $(b+c)/3$. This count still holds when the two other dimensions can drop if $\min(b,c)\le9$ or $sr<150$. The strict pencil inequality itself remains open.

## 12. Preparing an intermediate CCZ state

[RECTANGLES.md](RECTANGLES.md) bounds the same method for arbitrary first columns on three to ten qubits, including entangled columns. At four T states per CCZ, the best exponent per T obtainable by splitting and pricing rectangles separately is at most 0.052097612 for one CCZ and 0.064778423 for a pair. This uses the assumed rectangular upper bound of Section 4, the uniform stabilizer denominator and all shapes of rectangles. The estimate for three or more CCZ states leaves the question open.

## Checks and status

Run the checks from the repository root. [FIVE-INPUTS.md](FIVE-INPUTS.md#exhaustion-and-reproduction) and [SIX-BINARY.md](SIX-BINARY.md#reproduction) give instructions for the independent checks.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_small.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_asymmetric.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_pencil.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_registers.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_rectangles.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_products.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_mixed.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_fibers.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_transfer.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_five_inputs.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_six_binary.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_lifts.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_joint.py --all
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_unitary.py --all
~~~

The scripts test the shared-label partition, finite collision counts, the constants by rational intervals and the small flattenings. The analytical proofs do not require numerical optimization. The rectangular exponent formulas above are preprint inputs. No part of Sections 1–3 or 6–7 needs the rectangular formula.
