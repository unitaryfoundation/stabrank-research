# Route 01: absorption of a 1-qubit magic state by $T^{\otimes m}$

Round 18, pure mathematics only (brief `00-brief.md`). No computation of any kind.

## Question

For a 1-qubit state $\psi$ put $A_m(\psi)=\chi(\psi\otimes T^{\otimes m})$. Trivially $\chi(m)\le A_m(\psi)\le\chi(m+1)$ when $\psi$ is a Clifford image of $T$, and $A_m(\psi)\le2\chi(m)$ in general. Absorption means $A_m(\psi)=\chi(m)$. The README (sections 3–4) needs: is $A_4(\varphi)\ge5$ for
- $\varphi=\ket0+\sqrt2\ket1$ (logical state of $\Pi_{+XX}T^{\otimes2}$),
- $\varphi'=\cos\frac\pi8\ket0+\bar\omega\sin\frac\pi8\ket1\propto\ket0+\bar\omega(\sqrt2-1)\ket1$ (logical state of $\Pi_{\pm ZX}T^{\otimes2}$)?

## Plan

1. Reduce "$A_m(\psi)=\chi(m)$" to a statement about a linear map $M$ between two optimal spans of $T^{\otimes m}$ (the "transfer map").
2. Use the $\mathbb Q(i)$-rationality (Galois span lemma) to pin down $M$ on the plane $\mathrm{span}(\mathrm{cat}_m,D_m)$: it is multiplication by $z$ where $\psi=\ket0+z\ket1$.
3. Find an invariant (norms, determinants, Galois norms, Pauli structure) that $M$ must preserve and that $z=\sqrt2$, $z=\bar\omega(\sqrt2-1)$ violate.
4. If proved: classify cheap Paulis for $T^{\otimes6}$ and attack the four survivors.

## Log

### 2026-09-19, entry 1: the transfer map and the flatness criterion

**Setting.** Let $\Gamma$ be a state on $k$ qubits and suppose $\Psi=\Gamma\otimes T^{\otimes4}=\sum_{j=1}^4c_js_j$ with stabilizer states $s_j$ (normalised). Let $\bra b$ be a stabilizer bra on the $k$ qubits of $\Gamma$ with $\langle b\vert\Gamma\rangle\ne0$. Then $\langle b\vert\Gamma\rangle T^{\otimes4}=\sum_jc_j\,\bra b s_j$, and since $\chi(T^{\otimes4})=4$ all four slices $\bra bs_j$ are nonzero and linearly independent. So every such bra produces an **optimal** decomposition of $T^{\otimes4}$, term by term.

**Lemma 1.1 (slice norms, Proved).** For a stabilizer state $s$ and a stabilizer bra $\bra b$ on a subset of qubits, $\lVert\bra bs\rVert^2$ is either $0$ or $2^{-k}\lvert H_b\cap\pm S_s\rvert$, where $H_b$ is the (unsigned) group of $b$ extended by $I$. So all nonzero slices $\bra{b}R\,s$, $R$ a Pauli on the $\Gamma$-qubits, have the **same** norm.

*Proof.* $\ket b\bra b\otimes I=2^{-k}\sum_{h\in H_b}\sigma_hh$. Its expectation in $s$ is $2^{-k}\sum_{h\in H_b\cap\pm S_s}\sigma_h\langle h\rangle_s$, a character sum over a subgroup, so it is $0$ or $2^{-k}\lvert H_b\cap\pm S_s\rvert$. Replacing $b$ by $bR$ changes only signs. $\square$

**Theorem 1.2 (flatness criterion; Proved modulo the round-10 classification of optimal $T^{\otimes4}$ decompositions).** If $\chi(\Gamma\otimes T^{\otimes4})=4$, then for every stabilizer bra $\bra b$ and every Pauli $R$ on the $\Gamma$-qubits with $\langle b\vert\Gamma\rangle\ne0\ne\langle b\vert R\vert\Gamma\rangle$,
$$\lvert\langle b\vert\Gamma\rangle\rvert=\lvert\langle b\vert R\vert\Gamma\rangle\rvert .$$

*Proof.* The bras $b$ and $bR$ give two optimal decompositions of $T^{\otimes4}$ (normalised terms $\hat s^{(b)}_j$, $\hat s^{(bR)}_j$). By Lemma 1.1 the slice norms $n_j$ agree, so the normalised coefficients satisfy
$$\lvert c^{(bR)}_j\rvert^2=\lvert c^{(b)}_j\rvert^2/\rho,\qquad \rho=\frac{\lvert\langle bR\vert\Gamma\rangle\rvert^2}{\lvert\langle b\vert\Gamma\rangle\rvert^2}\quad\text{for all }j .$$
Round 10 (`attacks/round10-nonpauli/README.md`, exhaustive): every optimal decomposition of $T^{\otimes4}$ has all $\lvert c\rvert^2$ in
$$S=\{\tfrac14,\tfrac38,\tfrac12,\tfrac34,1,\tfrac{3\pm2\sqrt2}4,\tfrac{3\pm2\sqrt2}8\},$$
at least two coefficients equal to $\tfrac14$, and (orbit table) never two coefficients equal to $\tfrac{3+2\sqrt2}4$.
- The two $\tfrac14$'s of the $b$-decomposition give $\tfrac1{4\rho}\in S$, so $\rho\in\{1,\tfrac23,\tfrac12,\tfrac13,\tfrac14,3\mp2\sqrt2,2(3\mp2\sqrt2)\}$.
- The two $\tfrac14$'s of the $bR$-decomposition give $\tfrac\rho4\in S$, so $\rho\in\{1,\tfrac32,2,3,4,3\pm2\sqrt2,\tfrac{3\pm2\sqrt2}2\}$.
- The intersection is $\{1,3+2\sqrt2,3-2\sqrt2\}$. If $\rho=3-2\sqrt2$, the $bR$-decomposition has two coefficients $\tfrac14\cdot(3+2\sqrt2)$; if $\rho=3+2\sqrt2$, the $b$-decomposition does. Neither occurs.

So $\rho=1$. $\square$

**Corollary 1.3 (no single qubit is absorbed by $T^{\otimes4}$).** For every non-stabilizer 1-qubit state $\psi$, $\chi(\psi\otimes T^{\otimes4})\ge5$.

*Proof.* A non-stabilizer $\psi$ has nonzero overlap with all six stabilizer states. Apply 1.2 with $b$ and $R$ running over the $Z$, $X$ and $Y$ bases: $\lvert\langle0\vert\psi\rangle\rvert=\lvert\langle1\vert\psi\rangle\rvert$ and the same for $X$ and $Y$, i.e. the Bloch vector is $0$. Impossible for a pure state. $\square$

In particular $\chi(\varphi\otimes T^{\otimes4})\ge5$ (already the $Z$ basis fails: $\rho=2$) and $\chi(\varphi'\otimes T^{\otimes4})\ge5$ (the $Z$ basis gives $\rho=3-2\sqrt2$, which passes the crude test but not the refined one; the $X$ basis gives $\rho=3$ or $\tfrac13$). **The absorption question of the README is answered: yes, $\ge5$ for both.** Consistency: $\psi=T$ gives $\chi(T^{\otimes5})=6\ge5$; the argument says nothing at $m=1$ or $m=5$, where $T$ really is absorbed (the value sets there are different).

Remark (hand-checkable part): only the three facts about $S$ above are imported; everything else is hand algebra. The "equal slice norm" step is what makes $\{0,1\}$-complementary bras special: for $\bra0,\bra1$ on one qubit it just says $\lVert a\rVert=\lVert Pa\rVert$ for $s=\ket0a+\lambda\ket1Pa$.

### 2026-09-19, entry 2: the round-10 logs already contain a stronger statement

Reading `attacks/round10-nonpauli/t5_step3.log` and `t5_step1.log` (no new computation): the 5-qubit classes with **zero** 4-dimensional stabilizer-spanned subspaces containing $\Pi_{\varepsilon Q}T^{\otimes5}$ (so $\chi\ge5$) are
$$(+,IIIXX),\ IIIXZ,\ IIXXZ,\ (+,IXXXX),\ IXXXZ,\ IXXZZ,\ IXZZZ,\ XXXXZ,\ XXZZZ .$$
The first two are $\varphi\otimes T^{\otimes3}$ and $\varphi'\otimes T^{\otimes3}$. So in fact $\chi(\varphi\otimes T^{\otimes3}),\chi(\varphi'\otimes T^{\otimes3})\ge5$ (computer, round 10), which implies Cor. 1.3 for these two states by contracting one $T$. Nobody had read it this way. The rank-$\le4$ classes of $T^{\otimes5}$ are: weight 1, $(-,XX)$, $ZZ$, $XXX$ ($\pm$), $XZZ$, $ZZZ$, $(-,XXXX)$, $ZZZZ$, $XXXZZ$, $XZZZZ$, $XXXXX$ ($\pm$), $ZZZZZ$ (rank 3). Here $X$ stands for $X$ or $Y$ (the $T$-fixing Clifford $C=XS^\dagger$ maps $X\to Y$, $Z\to-Z$), and the sign matters only for pure $X/Y$ strings.

### 2026-09-19, entry 3: the 4-cheap candidates at $n=6$ and the groups they can hold

**Notation.** A signed Pauli $\sigma Q$ on 6 qubits is typed by its $X/Y$-sites (count $b$) and $Z$-sites (count $a$). It is **4-cheap** if $\chi(\Pi_{-\sigma Q}T^{\otimes6})\le4$. That is the condition on every element of the fixing group of a term whose complement has summed rank $4$: the $T^{\otimes2}$-image and the pairs in $\{4,5,5\}$ and $\{4,4,5\}$, the $T^{\otimes3}$-image in $\{3,5,5\}$, and the $T^{\otimes2}$-image and the pair in $\{4,5,6,6\}$.

**Peeling transfer (Proved).** $\chi(\Pi_{\varepsilon Q}T^{\otimes6})$ is at least the rank of each of the following 5-qubit projections:
- the same $(b,a,\varepsilon)$ class on $T^{\otimes5}$, if $w<6$ (contract a site outside the support);
- the classes $(b-1,a)$ and $(b,a-1)$ **with both signs**, by README Lemma 2.2.

Feeding in the entry-2 table:

**Proposition 3.1 (4-cheap candidates; Proved modulo the round-10 $T^{\otimes5}$ table).** Every 4-cheap signed Pauli on 6 qubits is, up to permutations and the $T$-fixing local Cliffords, one of the following:
- $Z^{\otimes k}$ with $2\le k\le6$ (either sign);
- $+XX$ or $+X^{\otimes4}$, where the term is fixed by $+$ and each $X$ may be a $Y$;
- $\pm X^{\otimes6}$;
- $XZ^{\otimes5}$ (full weight, a single $X/Y$ site).

Every other class has rank $\ge5$. This includes:
- weight 1;
- $-XX$ and $\pm ZX$ (Cor. 1.3);
- all $X/Y$-strings of weight 3 or 5, and $-X^{\otimes4}$ (term side);
- every mixed string (both $Z$- and $X/Y$-sites) except full-weight $XZ^5$.

Check of the kills:
- $XXX$ peels to $(\pm,XX)$, and $(+,XX)$ has rank $\ge5$.
- $XXZ$, $XZZ$ contain or peel to $XZ$ ($\ge5$).
- $X^4Z$, $X^3Z$, $X^2Z^2$, $XZ^3$ are themselves $\ge5$ on $T^{\otimes5}$.
- $X^3Z^2$ peels to $X^2Z^2$, and $XZ^4$ peels to $XZ^3$.
- $X^5$ peels to $(\pm,X^4)$.
- Full weight: $X^5Z$ peels to $X^4Z$, $X^4Z^2$ to $X^4Z$, $X^3Z^3$ and $X^2Z^4$ to $X^2Z^3$.
- $XZ^5$ peels only to $Z^5$ (rank 3) and $XZ^4$ (rank 4), and $X^6$ only to $(\pm,X^5)$ (rank 4), so both stay candidates.

Known exact values among the candidates: $ZZ$, $+XX$ and $+X^4$ give exactly $4$; $Z^6$ gives $3$. The values for $Z^3$, $Z^4$, $Z^5$, $X^6$ and $XZ^5$ lie between $4$ and $6$ and are unknown.

**Theorem 3.2 (structure of candidate groups, Proved given 3.1).** Let $G$ be an isotropic signed group on 6 qubits, $\dim G=d\ge3$, all of whose non-identity elements are 4-cheap candidates. Let $\pi:G\to\mathbb F_2^6$ be the $X$-part (the $X/Y$-support; it is linear), with kernel $K_Z$ (the pure $Z$-strings in $G$). Then:
1. $\pi(G)$ is an **even** code. Every $g\notin K_Z$ is a pure $X/Y$-string of weight $2$, $4$ or $6$. Each site carries one fixed letter in all elements of $G$.
2. Every $k\in K_Z$ has even weight and is supported inside $\mathrm{supp}\,\pi(g)$ for every $g\notin K_Z$. Hence $K_Z=1$ as soon as $\dim\pi(G)\ge2$.
3. For $d=5$ (pairs) there are exactly three types:
   - **(P1)** $G$ is all even $Z$-strings, and the code space is $\mathrm{span}(\ket y,\ket{\bar y})$;
   - **(P2)** $G$ is a 4-dim even $Z$-code plus one full-weight $X/Y$-string, and the code space is spanned by two two-point states $\ket y+\mu\ket{\bar y}$;
   - **(P3)** $G=\{+\prod_{j\in y}L_j:\ y\ \text{even}\}$ with fixed letters $L_j\in\{X,Y\}$ and **all signs $+$** (forced by the $+XX$ rule). The code space is $\mathrm{span}(\ket u,\ket{\bar u})$ with $\ket u=\bigotimes_j(\ket0+c_j\ket1)$, $c_j\in\{1,i\}$, and $\ket{\bar u}=Z^{\otimes6}\ket u$. These are "$X/Y$-GHZ" planes, e.g. $\mathrm{span}(\ket{+}^{\otimes6},\ket{-}^{\otimes6})$ and $\mathrm{span}(\ket{+i}^{\otimes6},\ket{-i}^{\otimes6})$, which contain QPG's $E_6$ and $K_6$.
4. For $d=4$ ($T^{\otimes2}$-images) there are three types:
   - pure $X/Y$ (an even code of dimension 4);
   - one $X/Y$-string of weight 4 or 6 plus a 3-dim even $Z$-code inside its support;
   - a pure $Z$ $[6,4,\ge2]$ code.
5. In all cases $Z^{\otimes6}$ commutes with $G$. So every term's code space is $Z^{\otimes6}$-invariant, and $Z^{\otimes6}$ acts on it as a logical Pauli or as $\pm I$.

*Proof.*
- **(Case $\pi(G)$ contains a weight-1 vector $e_j$.)** The element is $h=X_jZ^{\otimes5}_{\ne j}$. For $k\in K_Z$, $hk$ again has $X$-part $e_j$, so it must again carry $Z$ on all five other sites. That forces $\mathrm{supp}\,k\subseteq\{j\}$, a weight-1 element, which is forbidden. So $K_Z=1$. Every odd vector of $\pi(G)$ has weight 1, and three weight-1 vectors would sum to weight 3. So $\lvert\pi(G)\rvert\le4$ and $d\le2$.
- **(Otherwise, $\pi(G)$ is even.)** An element with even nonzero $X$-part must be an allowed pure $X/Y$-string. Two elements with different letters on a common site multiply to a string with a $Z$ there, which is mixed and forbidden (or pure $Z$, which is excluded by item 2). This gives the fixed letters.
- **(Item 2.)** For $k\in K_Z$ and $g\notin K_Z$, the product $gk$ must have no $Z$-site, so $\mathrm{supp}\,k\subseteq\mathrm{supp}\,\pi(g)$. Commutation then forces $\lvert\mathrm{supp}\,k\rvert$ even. If $x,y,x+y$ are all nonzero, their common intersection is empty.
- **(Counting.)** $d=\dim K_Z+\dim\pi(G)$, and a $Z$-code inside a support of size $s$ with even weights has dimension $\le s-1$. A $[6,5,\ge2]$ code is the even code.
- **(Signs in P3.)** Term-side $+L_iL_j$ is required, so the sign character is trivial on the even code.

(For $d=3$, the $T^{\otimes3}$-image of $\{3,5,5\}$, items 1, 2 and 5 hold unchanged.) $\square$

So the README's heuristic is confirmed: **every 4-constrained term is $Z$/$X$-aligned and "GHZ-like", with $Z^{\otimes6}$ a logical operator.**

### 2026-09-19, entry 4: a support lemma, and what it does to the survivors

**Lemma 4.1 (complement support, Proved, all $n$).** If $T^{\otimes n}=A+R$ and $A$ is fixed by a signed Pauli $g\ne\pm I$, then $\lvert\mathrm{supp}\,R\rvert\ge2^{n-2}$ in the computational basis.

*Proof.*
- $T^{\otimes n}-gT^{\otimes n}=R-gR$, and $g$ permutes basis strings, so $\lvert\mathrm{supp}(R-gR)\rvert\le2\lvert\mathrm{supp}\,R\rvert$.
- On the left, $(gT^{\otimes n})(y)/T^{\otimes n}(y)=\sigma\prod_{j}r_j(y_j)$ with $r_j=(1,1)$ for $I$, $(1,-1)$ for $Z$, $(\omega,\bar\omega)$ for $X$ and $(\bar\omega,\omega)$ for $Y$.
- Fix all coordinates but one non-identity site. The two values of the last factor differ, so the ratio equals $1$ on at most half of the strings.
- Hence the left side has support $\ge2^{n-1}$. $\square$

**Consequences at $n=6$ (Proved given 3.2).** Complements need support $\ge16$. P1 has support 2 and P2 has support 4. The $d=4$ types with a $Z$-code have support 4 or 8.
- $\{4,5,5\}$: the complement of the $T^{\otimes2}$-image is the two pairs, so **at least one pair is of $X/Y$-GHZ type P3**.
- $\{4,4,5\}$: either the pair is P3, or both $T^{\otimes2}$-images are of pure-$X/Y$ type (each $Z$-type image has support $\le8$, and a P1/P2 pair adds at most 4).

**Parity bookkeeping (Proved).** By 3.2(5), each constrained term $A_j=F_j(T^{\otimes m_j})$ splits as $\Pi_\pm A_j=F_j(\Pi_{\pm L_j}T^{\otimes m_j})$, with $L_j$ the logical image of $Z^{\otimes6}$. By the Galois lemma, $\mathrm{cat}_6=\sum_j\Pi_+A_j$ and $\omega D_6=\sum_j\Pi_-A_j$, and each needs rank $\ge3$.
- A pair contributes rank $(1,1)$, or $(2,0)$ if $L=\pm I$.
- A $T^{\otimes2}$-image contributes rank:
  - $(2,0)$ if $L=\pm I$;
  - $(1,1)$ if $L\sim ZZ$;
  - $(1,2)$ if $L\sim XX$;
  - $(2,2)$ if $L$ has weight 1 or is $\sim ZX$.

This does **not** close any survivor. For example $\{4,5,5\}$ with two P3 pairs $(1,1)+(1,1)$ and a $(2,2)$ image passes. It does show the structure a survivor must have. In the even sector it is exactly the QPG shape
$$\mathrm{cat}_6=\underbrace{pE^{(c)}_6+qE^{(c')}_6}_{\text{two P3 pairs}}+\Pi_+A_1,$$
with $E^{(c)}_6=\Pi_+\ket u$ an even-weight linear-phase state. QPG itself realises the even half with $\Pi_+A_1=2(\ket{0^6}-i\ket{1^6})$ (P1-type). So **a $\{4,5,5\}$ identity is precisely "QPG's $\mathrm{cat}_6$ decomposition and a rank-3 decomposition of $D_6$ sharing their two big terms as Pauli pairs, glued to a $T^{\otimes2}$-image"**. For the symmetric choice $c=(1^6)$, $c'=(i^6)$ the odd sector needs $D_6-rO_6-sO'_6$ (with $O_6,O'_6$ the odd-weight analogues of $E_6,K_6$, weight classes $(1,1,1)$ and $(1,-1,1)$ on $w=1,3,5$) to have rank $\le2$. Only $r-s=i$ removes the $D^6_3$ layer, and it leaves $(1-t)D^6_1+(-1-t)D^6_5$. For $t=\pm1$ this is a single Dicke layer $D^6_1$ or $D^6_5$ with $\chi=\lceil6/2\rceil=3$ (W-state theorem). **Heuristic:** no $t$ gives rank $\le2$, so the fully symmetric version of $\{4,5,5\}$ dies. I have not proved rank $\ge3$ for $(1-t)D^6_1-(1+t)D^6_5$ for all $t$, nor treated non-symmetric letter patterns $c\in\{1,i\}^6$.

## Verdict

- **Main result (Proved modulo round 10's exhaustive table of optimal $T^{\otimes4}$ decompositions):** the flatness criterion (Thm 1.2). If $\chi(\Gamma\otimes T^{\otimes4})=4$, then $\Gamma$ has equal-modulus overlaps within every stabilizer basis wherever they are nonzero. **Corollary: $\chi(\psi\otimes T^{\otimes4})\ge5$ for every non-stabilizer 1-qubit $\psi$**, in particular for $\varphi$ and $\varphi'$. This answers the README's absorption question positively. The proof uses only the value set of $\lvert c\rvert^2$, which has at least two $\tfrac14$'s and never two $\tfrac{3+2\sqrt2}4$'s. It is a coefficient-rigidity argument (equal slice norms on complementary bras) and new as a mechanism. Confidence 90% (the risk is the imported table facts and their normalisation; the logic is short).
- **Stronger, already in the repo:** the round-10 logs give $\chi(\varphi\otimes T^{\otimes3}),\chi(\varphi'\otimes T^{\otimes3})\ge5$, plus the full list of rank-$\ge5$ Pauli classes of $T^{\otimes5}$ (entry 2).
- **Proved given that list:**
  - the classification of 4-cheap candidates at $n=6$ (Prop. 3.1);
  - the structure theorem 3.2, with pair groups of types P1, P2 or P3 (the $X/Y$-GHZ planes that contain QPG's $E_6$, $K_6$), and $Z^{\otimes6}$ logical on every constrained term;
  - the support lemma 4.1 (complements of Pauli-fixed terms have support $\ge2^{n-2}$).
- **Consequences:** $\{4,5,5\}$ needs a P3 pair. $\{4,4,5\}$ needs a P3 pair or two pure-$X/Y$ images. Every $\{4,5,5\}$ is a "shared-term QPG" of $\mathrm{cat}_6$ and $D_6$. The survivors are **not** closed.
- **Exponent:** no change. Probability that a survivor exists: under 5% (unchanged). The symmetric version of $\{4,5,5\}$ dies heuristically at the odd sector.
- **Small computations that would settle it** (not run):
  1. the exact ranks of $\Pi T^{\otimes6}$ for the five undetermined candidate classes $Z^3$, $Z^4$, $Z^5$, $X^6$, $XZ^5$ (each class with rank $\ge5$ shrinks 3.2 further);
  2. enumerate the finitely many P1/P2/P3 pairs and $d=4$ images (a few hundred orbits) and test $T^{\otimes6}\in V_1+V_2+V_3$ with the rank constraints, which is linear algebra in dimension $\le8$;
  3. by hand, $\chi\big((1-t)D^6_1-(1+t)D^6_5\big)\ge3$ for all $t$, and the non-symmetric letter patterns.
