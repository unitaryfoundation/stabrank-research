# Route 02: constructing a mixed-unit decomposition of $T^{\otimes6}$ (pure math)

Started 2026-09-19. No computation; hand work only.

**Target.** Build (or kill) one of the open $n=6$ patterns of `README.md` §3:
$\{4,5,5\}$ ($T^{\otimes6}=F_1(T^{\otimes2})+F_2(T)+F_3(T)$, $\alpha\approx0.342$), $\{4,4,5\}$, $\{3,5,5\}$, $\{4,5,6,6\}$.

**Plan.**
1. Rewrite QPG's $\{4,4,4\}$ decomposition of $T^{\otimes6}$ explicitly in the weight/parity picture: which three $T^{\otimes2}$-images, which ancilla stabilizers.
2. Ask whether two images can be merged/refined into (image of $T^{\otimes 2}$) + (Pauli pair).
3. Write down what a pair and a $T^{\otimes2}$-image look like under symmetry ansatze ($S_2\times S_4$, $S_3\times S_3$, cyclic) and do amplitude bookkeeping.
4. Record any impossibility sub-cases.

## Entry 1 (2026-09-19): unit accounting kills $\{4,5,5\}$ and $\{3,5,5\}$ outright

**Lemma 1.1 (unit accounting, Proved).** A stabilizer map sends units (stabilizer rays and Pauli pairs $a+\omega\mu Pa$) to units or $0$. Hence $\nu(F(T^{\otimes m}))\le\nu(T^{\otimes m})$, and any heterogeneous identity $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$ gives
$$\nu(T^{\otimes n})\ \le\ \sum_j\nu(T^{\otimes m_j}),\qquad \nu(T^{\otimes m})=1,2,2,3,3\ (m=1..5).$$

*Proof.* Normal form $F=C_{\rm out}\circ(\cdot\otimes\ket{0\cdots0})\circ\bra{0^k}\circ C_{\rm in}$. Cliffords map pairs to pairs ($C(a+\omega\mu Pa)=Ca+\omega\mu(CPC^\dagger)Ca$). A Pauli projector maps a pair to a unit or $0$: if $Q\in\pm L_a$ this is clear (both halves survive with a common $P$, or one is killed). If $Q\notin\pm L_a$ pick $R\in L_a$ anticommuting with $Q$, $Ra=\rho a$; then $\Pi_{\mp Q}a=\rho R\,\Pi_{\pm Q}a$, and $\Pi_{-Q}Pa$ equals $P\Pi_{-Q}a$ or $P\Pi_{+Q}a=\rho PR\,\Pi_{-Q}a$, a Pauli (commuting with $Q$) times $\Pi_{-Q}a$. Projecting onto $\bra{0^k}$ is a product of $Z$-projections followed by deleting qubits in a fixed state. $\square$

Here $\nu(T)=1$, $\nu(T^{\otimes2})=2$ ($T^{\otimes 2}=\phi_0+\omega\phi_1$, $\phi_0=\ket{00}+i\ket{11}$, $\phi_1=\ket{01}+\ket{10}$), $\nu(T^{\otimes3})=2$ ($T\otimes\phi_0+\omega\,T\otimes\phi_1$, two pairs; $\ge2$ since $\chi(T^{\otimes3})=3>2$).

**Corollary 1.2 (Proved, input: $\nu(T^{\otimes6})\ge5$, round 13 exact).**
- $\{4,5,5\}$: $\nu\le2+1+1=4<5$. **Impossible.**
- $\{3,5,5\}$: $\nu\le2+1+1=4<5$. **Impossible.**
- $\{4,4,5\}$ and $\{4,5,6,6\}$: $\nu\le5$, so unit accounting is exactly tight and does not decide them.

(The README killed only the all-pair patterns with $\nu(T^{\otimes6})\ge5$. The point is that an image of $T^{\otimes2}$ or $T^{\otimes3}$ costs only 2 units, not more.)

So the constructive question is now only about $\{4,4,5\}$ ($\alpha\approx0.368$) and $\{4,5,6,6\}$ ($\alpha\approx0.385$), and both must be **$\nu$-tight**: they would be 5-unit decompositions of $T^{\otimes6}$ with $\nu(T^{\otimes6})=5$.

## Entry 2 (2026-09-19): QPG's $\{4,4,4\}$ in the stabilizer-group picture, and the merge attempt

**QPG at $n=6$ (Proved, from note Thm recursion).** $T^{\otimes6}=T_1\otimes T^{\otimes5}$ and $T^{\otimes5}=\sum_jc_jp_j$ with the three pairs $p_j=B^{(j)}_0+\bar\omega B^{(j)}_1$ read off from the first-qubit slices of the three terms of $\mathrm{cat}_6$. So the three $T^{\otimes2}$-images are $G_j=T\otimes p_j$ (each $=E_j(T\otimes T)$, two stabilizer rays). Their stabilizer groups, on qubits $2..6$:

| term of $\mathrm{cat}_6$ | slices $(B_0,B_1)$ | agreement group of $p_j$ = stabilizer group of $G_j$ |
|---|---|---|
| $\ket{0^6}-i\ket{1^6}$ | $(\ket{0^5},-i\ket{1^5})$ | $\langle Z_iZ_j\rangle$: even-weight $Z$-type, dim 4 |
| $E_6$ | $(E_5,O_5=X_2E_5)$ | $\langle X_iX_j\rangle$: even-weight $X$-type, dim 4 |
| $K_6$ | $(K_5,\ \sum_{\lvert y\rvert\ \rm odd}(-1)^{(\lvert y\rvert+1)/2}\ket y)$ | $\langle Y_iY_j\rangle$: even-weight $Y$-type, dim 4 |

(Check for $K_6$: $Y_iY_j$ maps $\ket{..00..}\mapsto-\ket{..11..}$, $\ket{..11..}\mapsto-\ket{..00..}$ and fixes the mixed pairs, so it sends amplitude $(-1)^{w/2}$ at weight $w$ to $-(-1)^{w/2}=(-1)^{(w\pm2)/2}$ at weight $w\pm2$: $Y_iY_jK_6=K_6$. Together with $Z^{\otimes6}$ this is the Lagrangian of $K_6$; the elements trivial on qubit 1 fix both slices with the same sign.)

So QPG's three $T^{\otimes2}$-images are **aligned**: each is fixed by a CSS-like group of one Pauli type (the three types $Z,X,Y$). Each group contains weight-4 elements ($Z^{\otimes4}$, $X^{\otimes4}$, $Y^{\otimes4}\sim_KX^{\otimes4}$).

**Merge attempt.** Keep one image, say $G_A=T\otimes p_A$, and try to rewrite $G_E+G_K=G'+p$ with $G'$ a $T^{\otimes2}$-image and $p$ a pair (this is exactly $\{4,4,5\}$). The complement of $G_A$ would then have $\nu\le3$, so every $Q\in S_{G_A}$ would need $\nu(\Pi_{-Q}T^{\otimes6})\le3$. But $S_{G_A}\ni Z_2Z_3Z_4Z_5$, and $\Pi_{Z^{\otimes4}}T^{\otimes6}\cong\mathrm{cat}_4\otimes T^{\otimes2}$ (or $D_4\otimes T^{\otimes 2}$) has $\nu=4$: round 13, `t6_k4.log`, class `-IIZZZZ` False (upper bound $\chi(\mathrm{cat}_4)\nu(T^{\otimes2})=4$). Keeping $G_E$ or $G_K$ instead fails in the same way at $X^{\otimes4}$ (classes `+IIXXXX`, `-IIXXXX`, not in the 3-cheap set, Entry 3). **So no merge of two of QPG's images into (image + pair) exists (Proved, computer input from round 13).** QPG's $\{4,4,4\}$ is itself $\nu$-tight: the complement of each image has $\nu\le4$, and the weight-4 projections need exactly 4.

This suggested the general mechanism, which is Entry 3: a $T^{\otimes2}$-image has a stabilizer group of dimension $\ge4$. Such a group always contains an element whose projection is too expensive for a complement of 3 units.

## Entry 3 (2026-09-19): the 3-cheap set of $T^{\otimes6}$ is aligned, and $\{4,4,5\}$ and $\{4,5,6,6\}$ die

**Data (computer, round 13; read from the logs, not recomputed).** Let $C_3=\{(Q,\sigma):\nu(\Pi_{-\sigma Q}T^{\otimes6})\le3\}$, the signed Paulis that are cheap for a complement of 3 units. Class names follow the round-13 "term sign" convention.
- `t6_k4_cpp.log` (exact C++ solver): $\lvert C_3\rvert=524$.
- `t6_k4.log` (Python, 23 of the 33 classes) lists these classes as True:
  - weight 1: `-IIIIIZ` (12), `+IIIIIX` (12), `-IIIIIX` (12);
  - `-IIIIZZ` (30), `-IZZZZZ` (12), `-ZZZZZZ` (2), `+IIIIXX` (60).

  These sum to 140. All other classes it decided are False: $Z^3$, $Z^4$, every mixed $Z/X$ class up to `-IZZXXX`, `-IIIIXX` (the $+XX$ projection, logical $\ket0+\sqrt2\ket1$), and $\pm X^3$.
- The classes `+IXXXXX` and `-IXXXXX` (192 each) are True by hand: $\Pi_{\pm X_2\cdots X_6}T^{\otimes6}=T_1\otimes\Pi_{\pm X^{\otimes5}}T^{\otimes5}$. The second factor has $\chi=3$ (note, proof of Thm T5), and $T\otimes$(stabilizer) is a pair.
- $140+384=524$, so these are **all** of $C_3$. The other undecided classes are `-ZZZXXX` (320), `+IIXXXX` and `-IIXXXX` (240 each), `-IZXXXX` (960), `-ZZXXXX` (480), `-ZXXXXX` (384) and `+XXXXXX`, `-XXXXXX` (64 each). None of them fits into the remaining count of 0.

  Soundness needs only two things. First, the C++ set must **contain** the true $C_3$, which holds if it is exact or a superset. Second, the 524 must be accounted for by classes that are **provably** cheap. They are, each by hand from known values:
  - weight 1: $\nu(T^{\otimes5})=3$;
  - $ZZ$ and $-XX$: $\nu(T^{\otimes4})=3$;
  - $Z^5$: $T\otimes\mathrm{cat}_5$ with $\chi(\mathrm{cat}_5)=3$;
  - $Z^6$: $\chi(\mathrm{cat}_6)=3$;
  - $X^5$: as above.

  So true $C_3$ = exactly these classes.

So, unsigned, $C_3\setminus\{\text{weight }1\}\subseteq\mathcal A_6$, where
$$\mathcal A_6=\{Q\ Z\text{-type},\ \lvert\mathrm{supp}\,Q\rvert\in\{2,5,6\}\}\ \cup\ \{Q:\ \mathrm{supp}\,z(Q)\subseteq\mathrm{supp}\,x(Q),\ \lvert\mathrm{supp}\,x(Q)\rvert\in\{2,5\}\}.$$
Here $Q\leftrightarrow(x,z)\in\mathbb F_2^{12}$. The second set consists of "$X/Y$-only" Paulis, with no bare $Z$ site. Call these Paulis **aligned**.

**Lemma 3.1 (aligned groups are small, Proved by hand).** Every $\mathbb F_2$-subspace $V\subseteq\mathbb F_2^{12}$ with $V\setminus0\subseteq\mathcal A_6$ has $\dim V\le3$.

*Proof.* Let $x:V\to\mathbb F_2^6$ be the $X$-part.
1. **The image has dimension at most 2.** Its nonzero vectors have weight 2 or 5. Two weight-2 vectors in a subspace must share exactly one site, since a sum of weight 4 is not allowed. So the weight-2 vectors number 0, 1 or 3 (a triangle): a star $\{ab,ac,ad\}$ would force $bc$ and $ad$, which are disjoint. Two weight-5 vectors (missing sites $m\ne m'$) sum to the weight-2 vector $\{m,m'\}$. So $k$ weight-5 vectors force $\binom k2\le3$ weight-2 vectors, hence $k\le3$. A 3-dimensional subspace would need $7\le3+3$ nonzero vectors, which is impossible.
2. **The kernel has dimension at most 2.** The kernel is the $Z$-type part, with weights in $\{2,5,6\}$. If $1^6$ is in it, every other nonzero $w$ gives $w+1^6$ of weight 4 or 1, so the kernel is $\{0,1^6\}$. Otherwise all weights are in $\{2,5\}$ and part 1 applies.
3. **If the image has dimension 2, the kernel is 0.** Take $g_a,g_b,g_{a+b}\in V$ with $X$-parts $a,b,a+b$, and $k$ in the kernel. Then $g_ck\in V$ has $X$-part $c\neq0$, so $\mathrm{supp}\,z(g_ck)\subseteq\mathrm{supp}\,c$. Since $\mathrm{supp}\,z(g_c)\subseteq\mathrm{supp}\,c$ as well, $\mathrm{supp}\,z(k)\subseteq\mathrm{supp}\,c$. So $\mathrm{supp}\,z(k)\subseteq\mathrm{supp}\,a\cap\mathrm{supp}\,b\cap\mathrm{supp}(a+b)=\emptyset$.
4. **Conclusion.** $\dim V\le\max(2+0,\ 1+2,\ 0+2)=3$. $\square$

(The bound is attained, e.g. by $\langle Z_1Z_2,Z_1Z_3,X_1X_2X_3X_4X_5\rangle$.)

**Theorem 3.2 (Proved; computer input: the round-13 class data above, and $\chi(T^{\otimes5})=6$).** There is no identity
$$T^{\otimes6}=G+R,$$
where:
- $G$ is fixed by a signed isotropic group of dimension $\ge4$. This holds for every image $F(T^{\otimes m})$ with $m\le2$, including the degenerate $2\to1$ images such as the logical $\ket0+\sqrt2\ket1$.
- $R$ has $\chi(R)\le4$ and $\nu(R)\le3$.

*Proof.* Let $S$ be a 4-dimensional subgroup of $G$'s stabilizer group. For $(Q,\sigma)\in S$ we have $\Pi_{-\sigma Q}T^{\otimes6}=\Pi_{-\sigma Q}R$, so $\chi\le4$ and $\nu\le3$ (Pauli projections do not increase $\chi$ or $\nu$, by Lemma 1.1).
- $\chi\le4$ excludes weight 1, because there $\Pi T^{\otimes6}\cong\ket p\otimes T^{\otimes5}$ has rank 6.
- $\nu\le3$ puts $(Q,\sigma)$ in $C_3$.

So $S\setminus I\subseteq\mathcal A_6$, which contradicts Lemma 3.1. $\square$

**Corollary 3.3.**
- $\{4,4,5\}$ is **impossible**: $R=G_2+p$ has $\chi\le4$ and $\nu\le2+1$.
- $\{4,5,6,6\}$ is **impossible**: $R=p+s+s'$ has $\chi\le4$ and $\nu\le3$.
- It also re-kills $\{4,5,5\}$ and, with $G$ = the pair, several others.

**Independent cross-check for $\{4,4,5\}$ (Proved, different computer input).** Round 13 states that for **every** signed $Q$, $A_Q=\Pi_{-\sigma Q}T^{\otimes6}$ has at most one signed 5-qubit Pauli $R$ with $\nu(\Pi_{-R}A_Q)\le1$; the only one is the killer of the stabilizer factor in the $ZZ$ and $-XX$ classes (note, proof of Thm nopairs).

Take $Q\in S_{G_1}$. Then $A_Q=G'+u$ in the 5-qubit picture, with $G'=\Pi G_2$ and $u=\Pi p$ a unit.
- If $G'=0$, then $\nu(A_Q)\le1$, a contradiction.
- Otherwise the image of $S_{G_2}\cap Q^\perp$ modulo $Q$ has dimension $\ge3$ (it is $\ge4-1$ in both cases $Q\in S_{G_2}$ and $Q\notin S_{G_2}$) and fixes $G'$. Its 7 nonidentity signed elements $R$ give $\Pi_{-R}A_Q=\Pi_{-R}u$, a unit or $0$. Since $7>1$, this is a contradiction.

The same argument gives, more generally (**Theorem B**): $T^{\otimes6}\ne Y+X+u$ whenever $Y$ has a nontrivial signed stabilizer, $X$ has a stabilizer group of dimension $\ge3$, and $u$ is a unit.

**Status of the $n=6$ table.** Every pattern at $n=6$ that beats QPG and passes the counting test is now dead:

| pattern | killed by |
|---|---|
| $\{2,4\}$, $\{1,6\}$, $\{2,6,6\}$, $\{3,4,6\}$, $\{3,5,6\}$ | complement bound (README §2–3) |
| $\{5,5,5\}$, $\{5,5,6,6\}$, $\{5,5,5,6\}$ | $\nu(T^{\otimes6})\ge5$ (README) |
| $\{4,5,5\}$, $\{3,5,5\}$ | $\nu(T^{\otimes6})\ge5$ via unit accounting (Cor 1.2) |
| $\{4,4,5\}$, $\{4,5,6,6\}$ | aligned-group lemma (Thm 3.2); $\{4,4,5\}$ also by Theorem B |

**Theorem 3.4 (Proved; computer inputs are the round-13 data and $\chi(T^{\otimes5})=6$; relies on the README's hand enumeration of the winning patterns).** No heterogeneous identity at size 6, $T^{\otimes6}=\sum_jF_j(T^{\otimes m_j})$ with $m_j<6$, has a pattern that beats $\alpha=\log_23/4$.

## Entry 4 (2026-09-19): completeness of the $n=6$ table, and structural remarks

**Completeness check of README §1 (hand enumeration, redone).** Weights: $\lambda_0^{-d}=.760,.577,.439,.333,.253,.192$ for $d=1..6$. Costs: $\chi(6-d)=6,4,3,2,2,1$.

Listing every multiset with weight $<1$ and cost $\ge6$ gives the README's 12 patterns plus three it omits:
- $\{1\}$ (weight $.760$, cost 6): this would make $T^{\otimes6}$ an image of $T^{\otimes5}$, hence fixed by a Pauli. Impossible (the complement is $0$).
- $\{2,5\}$ (weight $.830$, cost $4+2$) and $\{3,3\}$ (weight $.878$, cost $3+3$): two-term patterns with both $d\ge2$, dead by README Cor 3.4 (a complement of $2$ or $3$ is below $\chi(4)=4$).

So Theorem 3.4 stands with these three added.

**Galois pairing (Proved, structural).** In any identity $T^{\otimes n}=\sum_jc_jF_j(T^{\otimes m_j})$ with $\sum_j\chi(T^{\otimes m_j})=\chi(T^{\otimes n})$, concatenating optimal decompositions of the $T^{\otimes m_j}$ gives an **optimal** decomposition of $T^{\otimes n}$:
- its terms are linearly independent;
- after scaling to $\mathbb Z[i]$-vectors, its coefficients lie in $\mathbb Q(\omega)$;
- within each image block the coefficient ratios are forced (ratio $\omega\mu$ for a pair $(a,\mu Pa)$, ratio $\omega$ for $(F\phi_0,F\phi_1)$).

At $n=6$, $\{4,4,5\}$ and $\{4,5,6,6\}$ would therefore have been rank-6 decompositions of $T^{\otimes6}$ with three forced ratios. The QPG decomposition $T\otimes(p_A+p_E+p_K)$ is of this form with three $T^{\otimes2}$-blocks. Theorem 3.2 shows that no block structure with a unit block works. (I planned a symmetric ansatz, $S_2\times S_4$ or $S_3\times S_3$, to build one by hand. It became unnecessary once Theorem 3.2 closed both cases.)

**Why the kill works (Heuristic, the mechanism).** A term with $d=n-m$ has a stabilizer group of dimension $\ge d$. If its complement costs only $k$ units, every element of that group must lie in the $k$-cheap set $C_k(T^{\otimes n})$. At the budgets that matter, the exact data show the cheap sets are **aligned**:
- at $n=6$, $C_3$ outside weight 1 = $\{ZZ,Z^5,Z^6,+PP,(X/Y)^5\}$;
- at $n=7$, $C_4=\{ZZ,+PP,Z^6,Z^4,+(X/Y)^4,\pm(X/Y)^6\}$ and $C_3=\{ZZ,+PP,Z^6\}$ (round 13 README).

This matches the XX-contraction (README Lemma 3.1): $X$-type pairs and $Z$-type pairs contract cleanly, and mixed ones do not. Aligned subspaces are small when the allowed weights are sparse, as at $n=6$ with weights $\{2,5,6\}$. That is Lemma 3.1.

**Conjecture A (aligned cheap sets).** For every $n$ and every budget $k\le\nu(T^{\otimes n})-1$, every Pauli in $C_k(T^{\otimes n})$ of weight $\ge2$ is aligned: either $Z$-type, or with $\mathrm{supp}\,z\subseteq\mathrm{supp}\,x$. This holds in all exact data ($n=6$, $k=2,3$; $n=7$, $k=2,3,4$). If true, every tight term of a heterogeneous recursion is fixed by an aligned (CSS-like, GHZ-like or $X$-even-code-like) group. That is the regime where the symmetric weight-mod-4 obstructions of round 15 act.

## Entry 5 (2026-09-19): outlook for $n=7$ (Sketch; where a construction could still live)

The same tests at $n=7$ use:
- counting: $\sum\chi(7-d_j)\ge\chi(7)\ge7$;
- unit accounting: $\sum\nu(T^{\otimes(7-d_j)})\ge\nu(T^{\otimes7})=6$;
- the complement bound: every $d\ge2$ term needs complement $\ge\chi(5)=6$.

My hand enumeration (weights $\lambda_0^{-7}=.146$) leaves exactly these winners:

| pattern at $n=7$ | $\sum\chi$ | $\sum\nu$ | weight | $\alpha$ (approx.) | needs |
|---|---|---|---|---|---|
| $\{5,5,6,6\}$ | 8 | 6 | .890 | .366 | $\chi(T^{\otimes7})\le8$ |
| $\{5,5,5,6\}$ | 8 | 7 | .951 | .383 | $\chi(T^{\otimes7})\le8$ |
| $\{4,5,6,6\}$ | 9 | 6 | .970 | .389 | |
| $\{5,6,6,6,7\}$ | 9 | 6 | .975 | .391 | |
| $\{5,6,6,7,7\}$ | 8 | 6 | .930 | .379 | $\chi(T^{\otimes7})\le8$ |
| $\{5,5,6,7,7\}$ | 8 | 7 | .992 | .394 | $\chi(T^{\otimes7})\le8$ |

Dead by the complement bound: $\{4,5,5\}$, $\{5,5,5,7\}$, $\{5,5,6,7\}$, $\{4,5,5,7\}$, $\{4,5,6,7\}$, $\{4,5,7,7\}$, $\{5,6,7,7,7\}$, $\{5,5,7,7,7\}$, $\{3,5,5\}$, $\{3,5,6\}$ and all $d\le2$ patterns. Dead by $\nu$: $\{5,6,6,6\}$, $\{4,6,6,6\}$. Dead by counting: $\{5,5,5\}$.

**The aligned-group lemma does not kill them at $n=7$.** For $\{5,5,6,6\}$, each $T^{\otimes2}$-image needs a 5-dimensional stabilizer group inside $C_4(T^{\otimes7})$. Weight 1 is excluded since $\nu(T^{\otimes6})\ge5$. But $C_4$ allows all even weights $\{2,4,6\}$, and three kinds of 5-dimensional aligned groups exist:
- pure $Z$ even-code groups;
- pure $X/Y$ even-code groups with $+$ signs on weights 2 and 4;
- GHZ$_6$-like groups $\langle X^{\otimes6},Z_iZ_j\rangle$.

So at $n=7$ a construction, if one exists, uses $T^{\otimes2}$-images fixed by such groups. Deciding them needs the exact 4-cheap data with $\chi$ attached ($\chi(\Pi_{Z^4}T^{\otimes7})$, $\chi(\Pi_{X^4}T^{\otimes7})$, $\chi(\Pi_{X^6}T^{\otimes7})$ vs $6$). It also needs $\chi(T^{\otimes7})\le8$ for the two best rows, which the note leaves open ("a rank-2 residual over a rank-6 decomposition of $\mathrm{cat}_7$ ... has not been excluded").

## Small computations that would settle things (not done; no computing this round)
1. For $n=7$: list the 5-dimensional signed aligned groups inside $C_4(T^{\otimes7})\cap\{\chi(A_Q)\le6\}$ up to symmetry. If none exist, $\{5,5,6,6\}$, $\{5,6,6,6,7\}$ and $\{5,6,6,7,7\}$ die, since each has a $T^{\otimes2}$-image with complement $\nu\le4$ and $\chi\le6$. $\{5,5,5,6\}$ and $\{5,5,6,7,7\}$ have complement $\nu\le5$, so they need the 5-cheap set $C_5(T^{\otimes7})$, which is not yet computed. $\{4,5,6,6\}$ needs the analogous 4-dimensional test for its $T^{\otimes3}$-image.
2. Conjecture A at $n=8$, $k\le5$ (the classes are already enumerated by `nu_exact2`).

## Verdict

- **Main result (Proved, with round-13 exact data as input): no heterogeneous recursion at $n=6$ beats QPG.** All four open patterns of README §3 are dead:
  - $\{4,5,5\}$ and $\{3,5,5\}$ by unit accounting, $\nu(T^{\otimes6})\le\sum\nu(T^{\otimes m_j})=4<5$;
  - $\{4,4,5\}$ and $\{4,5,6,6\}$ by Theorem 3.2: a term fixed by a $\ge4$-dimensional group cannot have a complement with $\chi\le4$ and $\nu\le3$. The proof combines the exact 3-cheap set of $T^{\otimes6}$ (all aligned) with a hand lemma: aligned subspaces with weights in $\{2,5,6\}$ have dimension $\le3$.
  - $\{4,4,5\}$ is killed a second, independent way (Theorem B, from round 13's "at most one unit projection").
  - Three patterns missing from the README table, $\{1\}$, $\{2,5\}$ and $\{3,3\}$, are dead by the complement bound.
- **Construction attempts (negative, Proved):** QPG's three $T^{\otimes2}$-images are aligned, with stabilizer groups the even $Z$-, $X$- and $Y$-codes on 5 qubits. No two of them can be merged into (image + pair), because each group contains a weight-4 element with projection $\nu=4$.
- **New tools:** Lemma 1.1 (unit accounting), Lemma 3.1 (aligned groups), Theorem 3.2 (tight-complement test), Theorem B, and Conjecture A (cheap sets are aligned).
- **Outlook:** at $n=7$ the lemma no longer kills. Six winning patterns survive the coarse tests, the best being $\{5,5,6,6\}$ ($\alpha\approx0.366$, needs $\chi(T^{\otimes7})\le8$). They require $T^{\otimes2}$-images with aligned 5-dimensional stabilizer groups.
- **Confidence:**
  - Lemma 1.1 and Lemma 3.1: 95%.
  - Theorem 3.2 and the $n=6$ kills: 90%. The residual risk is in my reading of the round-13 logs (class conventions, and the 524 decomposition) and in the soundness of that computation.
  - That something at $n=7$ beats QPG: under 5%.
