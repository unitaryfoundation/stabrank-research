# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 04-referee-s46220

#### 04 - Referee report on S46220

Fresh-context referee, 2026-12-04. Card S46220, proof `README.md#03-split-barrier`.

**Verdict: Correct with minor fixes.**

The Statement (items 1 to 4 and the definitions) is proved by the proof file. The required fixes concern the Description and the remarks of the proof file only; the Statement needs no change.

### Required fixes

1. **Citation of S45701 (card Description, second bullet; proof file, "What it says", second bullet).** S45701's Statement assumes HF_qp^n on *all* lists of at most $k$ states on at most $(k-1)M\log_2^b(2k)$ qubits; it says nothing about cohesive lists. The restriction to cohesive lists is true but comes from elsewhere: either from S45300 (only cohesive lists need frames) or from the proof of S45701 (each class of the threshold-$T$ merge is $T$-cohesive: for a partition $\{A,B\}$ of a class, a minimal merge splitting it joins $P_1\subseteq A$, $P_2\subseteq B$, and $a(K_A,K_B)\le a(K_{P_1},K_{P_2})<T$). Neither card states the combination. Replace, in the card,
   > With $b=1$, [[S45701]] turns frames of size $(2nk)^C$ on cohesive lists with $n\le(k-1)M\log_2(2k)$ into HF.

   by
   > With $b=1$, [[S45701]] turns frames of size $(2nk)^C$ (Gram floor $(2nk)^{-C}$) on all lists of $k$ states on $n\le(k-1)M\log_2(2k)$ qubits into HF, and by [[S45300]] only cohesive lists need framing.

   and make the same change in the proof file ("S45701 needs frames of size at most $(2nk)^C$ on cohesive lists with ..." becomes "S45701 needs frames of size at most $(2nk)^C$ on all lists with ..., and by S45300 only cohesive ones need them"). The barrier conclusion is unaffected: the lists of item 4 are $\tau$-cohesive for every $\tau\ge2$ (so for $\tau_{k^+}$ and for any merge threshold $T\ge2$), and lie on $m\le k^+-1\le(k^+-1)M\log_2(2k^+)$ qubits since $M\ge2$.

2. **Justify $m<k^+$ (card Description, second bullet; proof file, "What it says", second bullet).** It is asserted without proof, and $k^+$ is only bounded from above in the proof (prefixes of distinct codewords can coincide, and the coordinate order is unspecified). Add after "have $m<k^+$" in the proof file:
   > (every coordinate $p$ is nonconstant on $C$, and a prefix whose last $1$ is at coordinate $p$ exists for each $p$; prefixes with different last coordinates are distinct, so $k^+\ge m+1$)

   Alternatively use $k^+\ge t2^{r-1}+1=2^{2r-1}+1$ (the $s+1$ prefixes of one nonzero word), which gives $m<4^r\le2(k^+-1)$, enough for the qubit bound of S45701.

### Optional remarks

1. Card Description, proof bullet 2: "puncturing keeps dimension $r$ at distance $\delta-1$" should read "at least distance $\delta-1$", and "$C_b$ has dimension $r-1$ at distance $\delta$" should read "at distance at least $\delta$" (as in the proof file).
2. Scope. The lower bound is for single-qubit splits in the given product coordinates. In the S45300/S45701 route a class is first moved to its logical qubits by an encoding Clifford; for the lists of item 4 the common code is $K=\{0\}$ (every coordinate carries both $X_q$ and $Z_q$ among the Lagrangians), so the identity is an admissible encoding, but a method free to choose another Clifford is a method with multi-qubit Pauli splits. The "Not covered" line already excludes these; one could add "or single-qubit splits after a non-product encoding Clifford" there.
3. S44100 on these lists. It may be worth saying that the S44100 construction itself is a split frame on the lists of item 4: adjacent prefixes differ on one block, so the clustering merges the whole list into one cluster whose active blocks are all $m$ coordinates, and S43860 is then run on all of them. So item 4 bounds the S44100 frame of these lists from below directly, with $\log_2|U|\ge\frac29\log_2^2k^+-o(\log^2k^+)$ against the upper bound $24\log_2(2k)\log_2(6k\log_2(2k))$.
4. Evidence. The exact computations come from `codebound.py` in a session scratchpad, not committed. The card's Evidence line cannot be reproduced from the repository. The proof does not depend on it; either commit a short script or mark the line as unreproduced. I checked the six lower-bound values ($3,10,21,36,20,120$) and confirmed $F=7$ for $(r,t)=(2,1)$ by hand: a $Z$-split of the even-weight code of length $3$ gives $F(S_{\mathbb F_2^2})+F(S_{\{01,10\}})=4+3$.
5. "Matches" in the first Description bullet is up to the constant in the exponent: the upper bound has $d_1(k)=\lfloor\log_{6/5}k\rfloor\approx3.8\log_2k$, the lower bound exponent is $\log_2k$ with base $n/(4\log_2k)$, which is $n^{\Omega(1)}$ only once $n\ge(\log k)^{1+\Omega(1)}$ (true for $n\ge2k$ and $k$ large). "$n^{\Theta(\log k)}$" is fine as an asymptotic statement.

### What I verified

- **Split trees and frames.** Children of product stabilizer states are product stabilizer states or zero. Frame vectors of one leaf are orthonormal by the leaf condition; vectors of two different leaves are orthogonal because their paths diverge at a node where they carry $|e_+\rangle$ and $|e_-\rangle$ on the same qubit. The span contains $S$ by $s=\sum_c|e_c\rangle\otimes(\langle e_c|_q\otimes I)s$ and induction down the tree. Frames exist (split every qubit), and $F(S)\ge1$ for $S\ne\emptyset$. For $b=1$ the recursion of S43860 is a split tree (its Clifford is single-qubit, its leaves have one ray), so its frames have size at least $F(S)$.
- **Lemma 1.** The child ray of a ray depends only on that ray and the split, so running a tree for $S$ on $T$ gives subsets at every node; subsets of pairwise orthogonal sets are pairwise orthogonal, empty nodes contribute nothing.
- **Lemma 2.** $\langle0|0\rangle=1$, $\langle0|{+}\rangle=\langle1|{+}\rangle=\langle{-}|0\rangle=2^{-1/2}$, $\langle1|0\rangle=\langle{-}|{+}\rangle=0$, $|\langle{\pm}i|0\rangle|=|\langle{\pm}i|{+}\rangle|=2^{-1/2}$. So $Z$ gives $S_{C\setminus q},S_{C_1\setminus q}$, $X$ gives $S_{C\setminus q},S_{C_0\setminus q}$, $Y$ gives $S_{C\setminus q}$ twice; merged words merge rays. Overlaps $2^{-|w\oplus v|/2}>0$ forbid leaves with two or more rays.
- **Inequality $(\ast)$.** The root of an optimal tree for $S_C$, $|C|\ge2$, is internal; the frame is the disjoint union of the lifted child frames, each of size at least $F$ of the child set. The $Y$ case uses Lemma 1 with $C_b\setminus q\subseteq C\setminus q$; $F(\emptyset)=0$.
- **Theorem 1.** Base cases $r=0$ or $\delta=1$ give $1$; $r\ge1$ forces $m\ge1$. Constant coordinate: one $C_b$ is empty and $C\setminus q$ is affine of dimension $r$ with the same distances. Nonconstant coordinate, $C=a+L$: $l\mapsto l_q$ is nonzero on $L$, so $C_0,C_1$ are nonempty cosets of a hyperplane of $L$; puncturing is injective since $\delta\ge2$, distances drop by at most $1$; $C_b\setminus q$ keeps distances $\ge\delta$. Pascal: $\binom{r+\delta-2}r+\binom{r+\delta-2}{r-1}=\binom{r+\delta-1}r$. Correct for all $(r,\delta)$ at once by induction on $m$.
- **Item 3.** Repeated simplex code: linear, weight $t2^{r-1}$ for $x\ne0$, injective. $\binom ar\ge(a/r)^r$ for $a\ge r$, with $a=r+\delta-1\ge\delta$. With $t=\lfloor n/(k-1)\rfloor\ge2$, $m=t(k-1)\le n$, zero padding keeps distances, and $\delta=tk/2\ge\frac{(n-k+1)k}{2(k-1)}\ge\frac{n-k+1}2\ge\frac n4$ since $n\ge2k-2$. Hence $F\ge(n/(4\log_2k))^{\log_2k}$; checked $k=2$ separately ($F\ge n$).
- **Item 4.** $C\subseteq C^+$ and Lemma 1. $k^+\le1+(2^r-1)t2^{r-1}=1+2^{r-1}m$. $L_{\psi_w}=\langle X_q\,(w_q=1),Z_q\,(w_q=0)\rangle$ and, the Lagrangians being direct sums over qubits, $D=|w\oplus v|$; distinct words give distinct Lagrangians. The distance-$1$ graph on $C^+$ is connected through $0$, so a partition with two classes has a crossing edge $\Lambda\in P$, $\Lambda'\in P'$. $K_P\subseteq\Lambda$, $K_{P'}\subseteq\Lambda'$, restriction does not raise the rank of a bilinear form, and for Lagrangians the left kernel of the pairing is $\Lambda\cap\Lambda'^\perp=\Lambda\cap\Lambda'$, so $a(\Lambda,\Lambda')=D=1<\tau$. With $t=2^r$: $m=4^r-2^r<4^r$, $k^+\le2^{3r-1}-2^{2r-1}+1\le8^r$, $\delta=4^r/2$, $F\ge(4^r/(2r))^r=2^{2r^2-r\log_2(2r)}$; $r\ge\frac13\log_2k^+$ and $r\le\log_2k^+$ give the final bound.
- **Description.** S43860 (upper bound $\sum_{i\le d_1(k)}\binom ni$) and S44380 (two letters $|0\rangle,|{+}\rangle$ of overlap $2^{-1/2}\le\frac34$, Gram floor $k^{-2}$) are cited accurately; the S44100 exponent $2$ refers to $\log_2|U|=O(\log^2k)$ for $b=1$, correct. The S45701 citation needs fix 1. The use of "pairing rank of two Lagrangians equals their distance" matches S45940's Description.
