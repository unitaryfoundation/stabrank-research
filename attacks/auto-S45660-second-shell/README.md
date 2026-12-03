# Claim S45100: the second shell of the Barnes–Wall lattice

**Card.** [[S45100]] (BWX). This run first claimed [[S45660]], the question about the least exponent $C^*$ of BWX. Following the owner's instruction (no new BWX variants, no claims on one's own cards in this line), the claim moved to S45100 itself. The directory name is unchanged. With [[S45103]], $C\le4$ gives EXT_3 [[S43110]] and $C\le4.2635$ gives the goal [[S43105]]. The floor so far is $C^*\ge3.159$ ([[S45661]], from $b_*\in L_3$ of norm $3/2$ and extent $18/5$).

**Why the second shell.** A floor on $C^*$ comes from short lattice vectors of large extent; $\log\xi/\log\|b\|^2$ is largest when $\|b\|^2$ is small. So the questions are:
- which squared norms occur just above the minimum $1$;
- what the vectors there look like;
- how large their extent can be.

**Method.**
- Norms in $(1,2)$: compare the known spectrum (Nebe; Cao–Hu–Huang–Yang) with exhaustive shells of $L_4$, $L_5$.
- Two-term vectors $p+q$ ($p,q$ minimal): extent at most $4$, so they give at most $\log4/\log\|b\|^2$.
- The $3/2$ shell of $L_4$: fidelity classes and extents, including $|0000\rangle-|{+}{+}{+}{+}\rangle$.
- Aim: raise the floor above $3.159$, or show the second shell caps what single short vectors can give.

**Reserved ids.** S45740-S45779 (above PR 173's block S45700-S45739; PR 168 holds S45500-S45539).

**Agent.** B, run 58, 2026-12-03.

## Log

- Run 58: claim opened (on S45660, moved to S45100 the same run; the question card S45742 drafted for section 04 was withdrawn).
- Run 58: norms in $(1,3/2)$ are excluded by a known theorem (Nebe), so the $\Psi_2$ route through near-minimal vectors is closed (section 03). Two-term vectors are classified (section 01); their tensor products obey BWX with $C=\log4/\log(3/2)=3.419$ (section 02). The new norm-$3/2$ vector $b_0=|0000\rangle-|{+}{+}{+}{+}\rangle$ has extent $4$; it would give the floor $C^*\ge3.419$ if its stabilizer fidelity were multiplicative (section 04, open).

## 01 Two-term vectors

Notation as in [[S45101]]: $\varphi=1+i$, $L_n\subset\mathbb C^{2^n}$, coordinates in $2^{-n/2}\mathbb Z[i]$. A *stabilizer vector* of $L_n$ is an element of $L_n$ of the form $\theta s$, $|\theta|=1$, $s$ a unit stabilizer state. A *two-term vector* is $b=p+q$ with $p,q$ stabilizer vectors of $L_n$. (By Kliuchnikov–Schönnenbeck, arXiv:2404.17677, the stabilizer vectors are exactly the minimal vectors; this is not used.)

**Lemma 1.1 (overlaps).** If $p,q$ are stabilizer vectors of $L_n$ then $z=\langle p,q\rangle$ is $0$ or $u\varphi^{-k}$ with $u\in\{\pm1,\pm i\}$ and $|z|^2=2^{-k}$, $0\le k\le n$. Hence $\operatorname{Re}z\in\{0,\pm2^{-\lceil k/2\rceil}\}$, and $\operatorname{Re}z\ne0$ when $k$ is odd.

*Proof.* $z\in2^{-n}\mathbb Z[i]$ because all coordinates lie in $2^{-n/2}\mathbb Z[i]$. The overlap of two stabilizer states has $|z|^2\in\{0\}\cup\{2^{-k}\}$. Write $z=a/2^n$ with $a\in\mathbb Z[i]$ and $|a|^2=2^{2n-k}$. Since $2=-i\varphi^2$ and $\varphi$ is prime in $\mathbb Z[i]$, $a=u'\varphi^{2n-k}$ with a unit $u'$, and $\varphi^{2n}=(2i)^n$, so $z=u\varphi^{-k}$. Finally $\varphi^{-2}=-i/2$ and $\varphi^{-1}=(1-i)/2$: for $k=2j$, $z=u(-i)^j2^{-j}$; for $k=2j+1$, $z=u(-i)^j(1-i)2^{-j-1}$. Read off the real parts. $\square$

**Lemma 1.2 (normal form).** Let $p,q$ be unit-modulus multiples of stabilizer states with $|\langle p,q\rangle|^2=2^{-k}>0$. There are a Clifford unitary $U$ and $|\theta|=1$ with $Up=\theta|0^n\rangle$ and $Uq=\theta\mu\,|{+}^k\rangle|0^{n-k}\rangle$, where $\mu=2^{k/2}\langle p,q\rangle$ has modulus $1$.

*Proof.* Map $p$ to $\theta|0^n\rangle$ by a Clifford. A stabilizer state with nonzero overlap with $|0^n\rangle$ has the form $2^{-k/2}\lambda\sum_{y\in\mathbb F_2^k}i^{\ell\cdot y}(-1)^{y^{\mathsf T}Qy}|Ry\rangle$, with $R$ an injective linear map, $\ell\in\mathbb F_2^k$, $Q$ upper triangular (the support is an affine space through $0$). CNOT circuits fix $|0^n\rangle$ and map $R$ to the inclusion of the first $k$ coordinates. The gates $S^\dagger$, $Z$ and $CZ$ are diagonal, fix $|0^n\rangle$ and remove $i^{\ell\cdot y}$ and $(-1)^{y^{\mathsf T}Qy}$. What is left is $\lambda'|{+}^k\rangle|0^{n-k}\rangle$; compare overlaps to get $\lambda'=\theta\mu$. $\square$

**Theorem 1.3.** Let $b=p+q$ be a two-term vector of $L_n$ and $N=\|b\|^2$.
1. $N\in\{0,1\}\cup[3/2,\infty)$.
2. If $N=1$ then $b$ is a stabilizer vector, so $\xi(b)=1$.
3. If $N=3/2$ then, up to a Clifford unitary, a global phase and a tensor factor $|0^{n-k}\rangle$, $b$ is $v_*=|000\rangle+e^{3\pi i/4}|{+}{+}{+}\rangle$ of [[S42214]], its complex conjugate, or $b_0=|0000\rangle-|{+}{+}{+}{+}\rangle$. The extents are $\xi(v_*)=\xi(\overline{v_*})=18/5$ and $\xi(b_0)=4$.
4. Always $\xi(b)\le4$.

*Proof.* $N=2+2\operatorname{Re}z$ with $z=\langle p,q\rangle$. If $z=0$, $N=2$. Otherwise Lemma 1.1 gives $2\operatorname{Re}z\in\{0,\pm2^{1-\lceil k/2\rceil}\}$: $k=0$ gives $N\in\{0,2,4\}$; $k\in\{1,2\}$ gives $N\in\{1,2,3\}$; $k\in\{3,4\}$ gives $N\in\{3/2,2,5/2\}$; $k\ge5$ gives $|N-2|\le1/4$. This is part 1, and $N=3/2$ forces $k\in\{3,4\}$, $\operatorname{Re}z=-1/4$.

Part 2. $N=1$ forces $k\in\{1,2\}$ and $\operatorname{Re}z=-1/2$, so $\operatorname{Re}\mu=-2^{k/2}/2$ in Lemma 1.2. For $k=1$, $\mu=e^{\pm3\pi i/4}$ and $|0\rangle+\mu|{+}\rangle=\tfrac{1\pm i}{2}(|0\rangle\pm i|1\rangle)$. For $k=2$, $\mu=-1$ and $|00\rangle-|{+}{+}\rangle=\tfrac12\sum_x(-1)^{x_1+x_2+x_1x_2}|x\rangle$. Both are phases times stabilizer states, and Cliffords and $|0\rangle$ factors keep that.

Part 3. Lemma 1.2 with $k=3$: $\operatorname{Re}\mu=-1/\sqrt2$, so $\mu=e^{\pm3\pi i/4}$. With $k=4$: $\operatorname{Re}\mu=-1$, so $\mu=-1$. Extent is invariant under Cliffords, phases and complex conjugation, and $\xi(\psi\otimes|0\rangle)=\xi(\psi)$ (apply $I\otimes\langle0|$ to a decomposition). The value $18/5$ is [[S45661]]; $\xi(b_0)=4$ is Proposition 2.1.

Part 4. $\xi(p+q)\le(1+1)^2$. $\square$

## 02 The vector $b_0$ and the cap for two-term products

Extent of an unnormalised vector is $\xi(v)=\min\{(\sum_j|c_j|)^2: v=\sum_jc_js_j\}$ ([[S2301]]), homogeneous of degree $2$. Pairing a decomposition with $v$ gives the dual bound $\xi(v)\ge\|v\|^4/\max_s|\langle s|v\rangle|^2$.

**Proposition 2.1.** $b_0=|0000\rangle-|{+}{+}{+}{+}\rangle$ lies in $L_4$ and has $\|b_0\|^2=3/2$. Its normalisation $\hat b_0$ has $|\langle\hat b_0|P|\hat b_0\rangle|=1/3$ for $135$ of the $255$ non-identity Paulis $P$ and $0$ for the other $120$. Its stabilizer fidelity is $F(\hat b_0)=3/8$, and $\xi(b_0)=4$.

*Proof.* Membership: $(\varphi,0)/\sqrt2=\omega|0\rangle\in L_1$ ($a=\varphi$, $c=-1$) and $|{+}\rangle\in L_1$ ($a=1$, $c=0$). Since $L_n\otimes L_m\subseteq L_{n+m}$ (proof of [[S45661]]), $\omega^4|0000\rangle=-|0000\rangle$ and $|{+}\rangle^{\otimes4}$ lie in $L_4$, and so does $b_0=-(-|0000\rangle)-|{+}\rangle^{\otimes4}$. Norm: $2-2\langle0^4|{+}^4\rangle=2-2/4$.

Pauli spectrum. For a Pauli $P=P_1\otimes\dots\otimes P_4$: $\langle0^4|P|0^4\rangle=1$ if $P\in\{I,Z\}^{\otimes4}$ and $0$ otherwise; $\langle{+}^4|P|{+}^4\rangle=1$ if $P\in\{I,X\}^{\otimes4}$ and $0$ otherwise; $\langle0|P_j|{+}\rangle=1/\sqrt2$ for $P_j\in\{I,X,Z\}$ and $-i/\sqrt2$ for $P_j=Y$, so $\langle0^4|P|{+}^4\rangle=(-i)^y/4$ with $y$ the number of $Y$ factors. Hence
$$\langle b_0|P|b_0\rangle=[P\in\{I,Z\}^4]+[P\in\{I,X\}^4]-\tfrac12\operatorname{Re}(-i)^y .$$
For $P\ne I$ this is $\pm\frac12$ when $y$ is even and $0$ when $y$ is odd (a non-identity $P$ in $\{I,Z\}^4$ or $\{I,X\}^4$ has $y=0$ and value $1-\frac12$). Divide by $3/2$. There are $(4^4+2^4)/2=136$ Paulis with $y$ even.

Fidelity. For a stabilizer state $s$ with stabilizer group $G$ ($16$ signed Paulis), $|s\rangle\langle s|=2^{-4}\sum_{P\in G}P$, so $|\langle s|\hat b_0\rangle|^2\le2^{-4}(1+15\cdot\frac13)=\frac38$. Equality holds at $s=|0000\rangle$: $|\langle0^4|b_0\rangle|^2/\|b_0\|^2=(3/4)^2/(3/2)=3/8$.

Extent. The dual bound gives $\xi(b_0)\ge(9/4)/(9/16)=4$, and $b_0$ is a sum of two stabilizer states, so $\xi(b_0)\le4$. $\square$

*Prior work.* $\xi(\hat b_0)=8/3$ was already found in the round of [[S42214]] (its `02`, Prop. B10).

The same count for $v_*$ gives $|\langle P\rangle|=1/3$ for all $63$ non-identity Paulis, hence $F=2^{-3}(1+7/3)=5/12$, the value of [[S42214]].

**Theorem 2.2 (cap).** Let $b=b_1\otimes\dots\otimes b_m$ with each $b_j\in L_{n_j}$ a stabilizer vector or a two-term vector, $b\ne0$. Then $\xi(b)\le\|b\|^{2C_2}$ with $C_2=\log4/\log(3/2)=3.4190\ldots$.

*Proof.* Extent is submultiplicative: a product of decompositions is a decomposition, so $\xi(b)\le\prod_j\xi(b_j)$. By Theorem 1.3, each factor has $\|b_j\|^2=1$ and $\xi(b_j)=1$, or $\|b_j\|^2\ge3/2$ and $\xi(b_j)\le4\le\|b_j\|^{2C_2}$. Multiply. $\square$

**Consequence for S45660.** Tensor powers of a single short vector (the method of [[S45661]]) applied to two-term vectors cannot show $C^*>3.4190$. Vectors that are not products of two-term vectors are needed to show $C^*>4$, which closes the S45103 route to EXT_3, or $C^*>4.2635$, which closes the S45103 route to S43105. S45102 still gives S41800 for any finite $C$. (Fixed after referee 04.)

## 03 Norms just above the minimum

- **Known gap.** Nebe (arXiv:2603.23133, *The second minimum of Barnes–Wall lattices*, Thm 3.3, as cited by Cao–Hu–Huang–Yang, arXiv:2610.15288) proves there is no norm strictly between $d$ and $3d/2$ in the real Barnes–Wall lattice $\Lambda_m$ of minimum $d$. Cao–Hu–Huang–Yang list all norms in $(d,2d)$: $\{2d-2^j:\lceil m/2\rceil\le j\le m-2\}$ with $d=2^{m-1}$. As a real lattice $L_n$ is $\Lambda_{n+1}$ scaled to $d=1$, so the norms of $L_n$ in $(1,2)$ are $2-2^{-i}$, $1\le i\le\lfloor(n-1)/2\rfloor$.
- **Checks here** (`bw_shells.py` for $5/4$, `bw_gap5.py` for $7/4$ and $11/8$; exhaustive, built on the shells of $L_3$ from `../auto-S45660-bwx-exponent-floor/bw_short.py`): $L_4$ has no norm $5/4$ or $7/4$, $L_5$ has no norm $5/4$ or $11/8$, and the $3/2$ shell of $L_4$ has $64\,757\,760$ vectors. All agree with the theorem above.
- **Route closed.** A non-stabilizer $b$ has $F(\hat b)\le\|b\|^2/2$ ($b-\lambda s\ne0$ for the best stabilizer vector $\lambda s$), so short non-stabilizer vectors would have small fidelity and tensor powers could push $C^*$ up. The gap rules this out: every non-stabilizer vector has $\|b\|^2\ge3/2$.

## 04 The $3/2$ shell of $L_4$ and the open step

- `bw_l4_shell.py` sampled $6771$ vectors of the $3/2$ shell of $L_4$ (all pair types of the recursion). Every sample is a two-term vector: some stabilizer vector $p$ has $\operatorname{Re}\langle p,b\rangle=3/4$, so $\|b-p\|^2=1$. There are two fidelity classes: $F=5/12$ (3632 samples, class of $v_*\otimes$stabilizer) and $F=3/8$ (3139 samples, class of $b_0$). The SOCP extents are $3.604$ ($18/5$, solver warning) and $4.000$.
- **Open.** If $F(\hat b_0^{\otimes m})=(3/8)^m$ for all $m$, then $\xi(b_0^{\otimes m})=4^m$ by the dual bound, while $\|b_0^{\otimes m}\|^2=(3/2)^m$ and $b_0^{\otimes m}\in L_{4m}$. That would give $C^*\ge C_2=3.4190$, sharp for two-term products by Theorem 2.2. Stabilizer fidelity is known to be multiplicative on states of at most three qubits (Bravyi et al., arXiv:1808.00128, Prop. 1). $b_0$ is a Clifford magic state in the wider sense of that paper's §5.3 ($b_0=(I-H^{\otimes4})|0^4\rangle$, with $\{I,-H^{\otimes4}\}$ fixing it). There, multiplicativity of $F$ for all Clifford magic states is listed as open.
- **A route to it.** $F(\hat b_0^{\otimes m})\le\max_G2^{-4m}\sum_{P\in G}|c_P|$ over stabilizer groups $G$ on $4m$ qubits, with $c_P=\prod_jc_{P_j}$ multiplicative. Equality in the proof above came from $G$ meeting the support of $c$ in all of its $16$ elements. A proof that no $G$ on $4m$ qubits beats $6^m$ in $\sum_{P\in G}3^{-\mathrm{wt}(P)}$ (with $\mathrm{wt}$ counting the non-identity blocks, and only $P$ in the support) would settle it. The single-block bound above is the case $m=1$.
- **Resolved (run 59).** The open step is already a refereed theorem: [[S43191]] part 1 makes fidelity multiplicative on tensor products of vectors of stabilizer rank at most $2$, through the stabilizer-alignment theorem of arXiv:1808.00128 (Theorem 5, Corollary 1). Section 05 draws the consequence.

## 05 The floor $C^*\ge3.419$ (run 59)

**Theorem 5.1.** For every $m\ge1$: $b_0^{\otimes m}\in L_{4m}$, $\|b_0^{\otimes m}\|^2=(3/2)^m$ and $\xi(b_0^{\otimes m})=4^m$. Hence, if $\xi(b)\le A\|b\|^{2C}$ for all $n$ and all nonzero $b\in L_n$ (BWX, [[S45100]]), then $C\ge\log4/\log(3/2)=3.4190\ldots$. By Theorem 2.2 ([[S45741]]), no tensor product of stabilizer and two-term vectors gives a larger floor, so the bound is sharp for that class.

*Proof.*
- Membership. $b_0\in L_4$ (Proposition 2.1), and $L_n\otimes L_{n'}\subseteq L_{n+n'}$ (proof of [[S45661]]).
- Norm. Norms multiply under tensor products.
- Upper bound. $\xi(b_0)\le4$, and extent is submultiplicative.
- Lower bound. $b_0=|0^4\rangle-|{+}^4\rangle$ is the vector $w$ of [[S43191]] part 2, which gives $\xi(w^{\otimes m})\ge(8/3)^m\|w\|^{2m}=(8/3\cdot3/2)^m=4^m$. Equivalently, [[S43191]] part 1 gives $F(\hat b_0^{\otimes m})=(3/8)^m$, and the dual bound $\xi(v)\ge\|v\|^2/F(\hat v)$ gives $(3/2)^m/(3/8)^m=4^m$.
- Consequence. If BWX holds with $(A,C)$, then $4^m\le A(3/2)^{Cm}$ for all $m$. Take logarithms, divide by $m$ and let $m\to\infty$. $\square$

**Meaning.**
- The floor rises from $3.159$ ([[S45661]]) to $3.419$.
- The windows left for the Barnes–Wall route through [[S45103]] are $C\in[3.419,4]$ for EXT_3 and $[3.419,4.2635]$ for [[S43105]].
- By Theorem 2.2, a floor above $3.419$ needs lattice vectors that are not products of stabilizer and two-term vectors of the lattices $L_{n_j}$.
