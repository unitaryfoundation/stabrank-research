# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46500

## Referee of proposed S46500 (Lemma W3, Corollary W3', with W1 and W2)

Referee: independent, fresh context (I did not write `README.md#01-agent-witness`). Date 2026-12-07. Source: `README.md#01-agent-witness`, Sections 0 and 1, and the hand-back.

### What was checked

- (F1) $|\langle s|s'\rangle|\in\{0,2^{-d(L(s),L(s'))/2}\}$: this is [[S44620]](1), refereed. (F3), the triangle inequality: the proof's dimension count is right, since $L_1\cap L_2$ and $L_2\cap L_3$ are subspaces of the $n$-dimensional $L_2$, so their intersection has dimension at least $\dim(L_1\cap L_2)+\dim(L_2\cap L_3)-n$. Also [[S44620]](1).
- (F2) $B_L$ is an orthonormal basis of $2^n$ joint eigenvectors. Standard.
- (F4) Every $b\in B_L$ has $L(b)=L$, so by (F1) each coefficient of $s'$ in $B_L$ has modulus $0$ or $2^{-d/2}$, $d=d(L,L(s'))$. Parseval gives $\sum_b|\langle b|s'\rangle|^2=1$, so exactly $2^d$ are nonzero. Correct. This is the lemma in the proof of [[S45420]] (stated in its Description).
- W1. $\|T^*v\|^2=\sum_j|\langle t_j|v\rangle|^2\le K\max_j|\langle t_j|v\rangle|^2$. With $v=Ta$: $T^*v=G_Ta$, $1=a^*G_Ta$, and $a^*G_T^2a=(G_T^{1/2}a)^*G_T(G_T^{1/2}a)\ge\lambda_{\min}\|G_T^{1/2}a\|^2=\lambda_{\min}$. Correct. The remark $F\ge\|c\|_1^{-2}$ follows from $1=\langle v|v\rangle=\sum_i\bar c_i\langle s_i|v\rangle\le\|c\|_1\max_i|\langle s_i|v\rangle|$. Correct.
- W2. Signed independent commuting generators (with $-I$ not in the group, since $\mathcal C\ne0$) span an $r$-dimensional isotropic subspace. It extends to a Lagrangian $L$, and a generating set of $L$ can contain the $r$ generators. The $2^{n-r}$ elements of $B_L$ with the code's signs on them are orthonormal and lie in $\mathcal C$, which has dimension $2^{n-r}$, so they form a basis. Then $\theta\le\sum_b|\langle b|v\rangle|^2\le D\,F(v)$. Correct. W3 does not use W1 or W2.
- W3. $\langle b|v\rangle=\sum_ic_i\langle b|s_i\rangle$, so $\mathrm{supp}_{B_L}v\subseteq\bigcup_i\mathrm{supp}_{B_L}s_i$. By (F4) the union has at most $\sum_i2^{d(L,L_i)}$ elements. Then $\|v\|^2=\sum_{b\in\mathrm{supp}}|\langle b|v\rangle|^2\le|\mathrm{supp}|\,F(v)$. Correct for every Lagrangian $L$ and every decomposition, minimal or not.
- W3'. If $d(L,L_i)\le2\log_2k+a$ for all $i$, then $\sum_i2^{d(L,L_i)}\le k\cdot2^ak^2=2^ak^3$, so $F(v)\ge2^{-a}k^{-3}$ for unit $v$. The arithmetic is correct.
- Sanity checks. $k=1$ with $L=L_1$ gives $F=1$, which is right. For $v=|0\rangle+|1\rangle$ (normalised) with $L=Z$: the support is $2$ and $F=\frac12$, but $F(v)=1$, so the bound holds and is not sharp. For $v\propto|0\rangle+|+\rangle$ with $L=Z$: the bound is $\frac12$, and the true $F=\cos^2(\pi/8)\approx0.854$.

### Errors and gaps

None in the mathematics. Trivially fixable points of wording:

1. **The FID_3 clause of W3' (Section 1, and hand-back item W3).** FID_3 ([[S43106]]) is a bound in $\chi(v)$. W3' gives $F(v)\ge2^{-a}k^{-3}$ with $k$ the length of the given decomposition. That is FID_3's bound only when $k=\chi(v)$, that is, when the decomposition is minimal; for longer decompositions it is weaker. The card should say "every unit $v$ that has a decomposition of length $\chi(v)$ with Lagrangian radius at most $2\log_2\chi(v)+a$", or else state the bound in $k$ only.
2. "Lagrangian radius" is not defined. Define it as $\min_L\max_id(L,L_i)$ over all Lagrangians $L$.
3. The Setup fixes $\|v\|=1$, but W3 is stated with $\|v\|^2$. Either drop $\|v\|^2$ or define $F(v)=\max_s|\langle s|v\rangle|^2$ for every $v$ (then W3 is homogeneous of degree 2 on both sides).
4. The `uses` list of the proposed card (S0001, S0040) should add [[S44620]] for (F1) and (F3), and [[S45420]] for (F4).

### Novelty

- **[[S45420]] (refereed): the radius form of W3' is an immediate corollary.** Take $\mathcal S=\{L\}$ and $d=\max_id(L,L_i)$. Item 2 with $L=1$ gives an orthonormal $U$ of at most $k2^d$ stabilizer states with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$. Every unit $v$ in the span then has $F(v)\ge1/|U|\ge1/(k2^d)$, by the pigeonhole step (W1 with $G=I$). At $d\le2\log_2k+a$ this is exactly W3'. The sum form $\sum_i2^{d(L,L_i)}$ of W3 is not in S45420's Statement, but it is the lemma in its proof ("exactly $2^d$ nonzero coefficients"), read off before taking the maximum. So W3 is a two-line corollary of S45420 together with its proof, and in substance it is not new. A card is still reasonable as a convenient fidelity form, provided it cites S45420.
- **[[S42229]] (refereed): an analogue, not a source.** S42229 counts Pauli support pair by pair ($N(f)\le\sum_{i\le j}2^{n+d_{ij}}$) and bounds $\Psi_q$, not $F$. To reach $F$ from it you would need the inverse theorem [[S43020]], $F\ge\Psi_2^{C_0}$, which loses a power. So W3 does not follow from S42229 at the same degree. The two are parallel support counts in different bases (Pauli versus $B_L$). Note also that W3 uses one reference Lagrangian, so its radius is at most S42229's diameter $D$. S42229's Description also records the near-orthogonal case $F\ge1/(6s)$, which belongs with SC (S46501).
- **[[S44860]], [[S44620]], [[S44621]]: none of these contains W3.** S44620 supplies (F1) and (F3) only. S44860 builds frames for lists with at most $L$ distinct Lagrangians; at one Lagrangian the list is already orthonormal, and nothing about a reference Lagrangian away from the list is stated. S44621 is an $n$-independent Gram floor for independent lists (doubly exponential) and is unrelated to W3.
- W1 and W2 are elementary, and the proposal does not card them. W2 is the fidelity counterpart of the code floor $\Psi_q\ge1/D$ of S41400(3).

### Conclusion

The proof of W3 and W3' is complete and correct. The FID_3 clause needs the decomposition to have length $\chi(v)$ (fix 1). W3 is not new: it duplicates S45420 (Statement item 2 at $L=1$, plus the coefficient lemma in its proof) up to a pigeonhole step. It is not a corollary of S42229, S44860, S44620 or S44621.

Verdict: Correct

# 03-referee-s46501

## Referee of proposed S46501 (Theorem SC and Corollary SC')

Referee: independent, fresh context (I did not write `README.md#01-agent-witness`). Date 2026-12-07. Source: `README.md#01-agent-witness`, Section 2, with the facts (F1)-(F4) and Lemma W1 of Sections 0 and 1. Those are checked in `referees.md#02-referee-s46500`, and all are correct.

### What was checked, step by step

- **Size.** $T_a=\bigcup_{i\in C_a}\mathrm{supp}_{B_{\Lambda_a}}s_i$. By (F4) and $d(\Lambda_a,L_i)\le R$, each $s_i$ contributes at most $2^R$ elements, so $|T_a|\le|C_a|2^R$ and $K\le k2^R$. Each $s_i$, $i\in C_a$, is a combination of its $B_{\Lambda_a}$-support, so $V\subseteq\mathrm{span}\,T$. Correct.
- **Disjointness.** The hypothesis gives $2^{D/2}\ge2k2^R\ge2$, so $D\ge2$ and $\Lambda_a\ne\Lambda_b$. Elements of $T_a$ and $T_b$ have different Lagrangians and are therefore different rays. So $T$ is a list without repeats. Correct.
- **Gram entries.** Inside a block, $G_T$ is the identity, since $T_a\subseteq B_{\Lambda_a}$ is orthonormal (F2). Across blocks, $b\in T_a$ has $L(b)=\Lambda_a$ and $b'\in T_b$ has $L(b')=\Lambda_b$, so by (F1) $|\langle b|b'\rangle|\le2^{-d(\Lambda_a,\Lambda_b)/2}\le2^{-D/2}$. Correct. Only the centres' Lagrangians enter, which supports the remark that non-centre members of different clusters may be close.
- **Gershgorin.** Each row has fewer than $K$ nonzero off-diagonal entries, each at most $2^{-D/2}$. So $\lambda_{\min}(G_T)\ge1-K2^{-D/2}\ge1-k2^R/(2k2^R)=\frac12$, and $G_T\succ0$. Correct.
- **Fidelity.** W1 applies: $T$ is a stabilizer list, $G_T\succ0$ and $v\in\mathrm{span}\,T$. It gives $F(v)\ge\lambda_{\min}/K\ge1/(2K)\ge1/(2k2^R)$. Correct.
- **Extent.** $v=Ta$ gives $1=a^*G_Ta\ge\frac12\|a\|_2^2$, so $\|a\|_2^2\le2$. Then $\xi(v)\le\|a\|_1^2\le K\|a\|_2^2\le2K\le2k2^R$, with $\xi$ the squared atomic norm over unit stabilizer states ([[S2301]]). Correct.
- **Corollary SC'.** $R\le2\log_2k+a$ gives $2^R\le2^ak^2$, so $F\ge2^{-a-1}k^{-3}$ and $\xi\le2^{a+1}k^3$. The separation $D\ge2R+2\log_2k+2$ is exactly $2^{D/2}\ge2k2^R$. Correct.
- **Sanity check, $R=0$.** Every cluster is a set of states with one Lagrangian, and $T$ is the list itself. SC then says that $k$ states whose distinct Lagrangians are pairwise at distance $D$ with $2^{D/2}\ge2k$ have Gram floor $\frac12$. That matches the near-orthogonal case recorded in [[S42229]]'s Description ($F\ge1/(6s)$ at minimum distance $2\log_2s+O(1)$).

### Errors and gaps

None in the proof. Trivially fixable points of wording:

1. **The FID_3/EXT_3 clause of SC' (and hand-back item SC).** As for W3': [[S43106]] and [[S43110]] are bounds in $\chi(v)$, while SC' bounds in $k$, the length of the list. Vectors of $V$ can have $\chi(v)$ much smaller than $k$. "FID_3 and EXT_3 hold on this class" is right only when the class is defined by lists of length $\chi(v)$, that is, by minimal decompositions of $v$. The card should say so, or state the bounds in $k$ only.
2. The hypothesis $i_a\in C_a$ is not needed. Any Lagrangian $\Lambda_a$ within distance $R$ of every member of $C_a$ works, with the same proof. Optional.
3. The `uses` list (S0040, S2301) should add [[S44620]] for (F1) and [[S45420]] for (F4) and the thickening step.

### Novelty

- **[[S44620]](1) does not prove SC.** It is only the overlap law and the triangle inequality, that is, (F1) and (F3). It contains no frame or clustering statement. (Its part 3 and [[S44621]] are Gram floors for independent lists, of a different kind.)
- **[[S44860]] does not prove SC as stated, but its proof contains the main step.**
  - S44860's Statement concerns lists with at most $L$ distinct Lagrangians, with size $(2L)^{3^{L-1}-1}k^{3^{L-1}}$. SC's input list has up to $k$ Lagrangians, so the Statement does not apply to it directly.
  - Apply S44860 instead to the thickened list $Y=T$, which has $p$ Lagrangians, namely the centres. In the case where every pair of classes is already far, $2^D\ge4p^2K^2$, its proof performs no merge and returns $Y$ itself with Gram window $(\frac34,\frac54)$.
  - That is SC with a worse threshold. SC's entrywise Gershgorin needs only $2^D\ge4K^2$, independent of the number of clusters, at the cost of floor $\frac12$ instead of $\frac34$.
- **[[S45420]](1) (refereed) is the thickening step of SC.** With $\mathcal S=\{\Lambda_1,\dots,\Lambda_p\}$ and $d=R$, it produces exactly the list $Y=T$ of at most $k2^R$ states on the centre Lagrangians, with $V\subseteq\mathrm{span}\,Y$. Its item 2 frames $Y$ without any separation, but at size $N(16p^2N^2)^{p-1}$, $N=k2^R$. SC trades separation for size $N$.
- **[[S45300]] (refereed) also covers SC, with a worse threshold.** For single Lagrangians the pairing rank is $a(\Lambda_a,\Lambda_b)=n-\dim(\Lambda_a\cap\Lambda_b)=D$. So singleton classes at $D\ge\log_2(64K^5)$ form a far partition, and gluing (its Lemma 3) frames them additively.
- **Finding.** SC is not a card statement. It is an immediate combination of [[S45420]](1) with one entrywise Gershgorin bound, and that bound is the far-pair step of S44860's proof, also of S45180 and S45300. The new content is small: the threshold $2^{D/2}\ge2K$ with no dependence on the number of clusters, and separation required of the centres only. The multi-scale stall in the Remarks matches the S43742 attempt line ([[S44860]], few Lagrangians, single-scale merging), as the author says. A card is acceptable if it cites S45420 and S44860 and is described as their one-scale corollary; it should not be described as new.

### Conclusion

The proof of SC and SC' is complete and correct. The FID_3/EXT_3 clause needs lists of length $\chi(v)$ (fix 1). SC is not literally proved in S44620(1) or S44860. It is an immediate corollary of S45420(1) plus Gershgorin, the far-pair step of S44860's proof, with a slightly better threshold.

Verdict: Correct

# 04-referee-s46502

## Referee report on S46502 (R3): $\chi(v)\le 3\Rightarrow F(v)>0.0466$

Referee: independent (did not write the proof). Source: `README.md#01-agent-witness`, Section 0 (facts F1-F4), Section 1 (W1, W3), Section 3 (Theorem R3). Cards opened: S43190, S2305, S44620, S44860 (and the INDEX rows of S43191, S44980, S45022).

### 1. Statement checked

Every unit $v\in(\mathbb C^2)^{\otimes n}$ with $\chi(v)\le3$ has $F(v)>0.0466$, for every $n$. Here $F(v)=\max_s|\langle s|v\rangle|^2$ over stabilizer states.

### 2. Lemmas used (W1, W3)

- **W1.** $v=Ta$ with $G_T\succ0$ gives $T^*v=G_Ta$, $1=a^*G_Ta$, and $\|T^*v\|^2=a^*G_T^2a\ge\lambda_{\min}(G_T)\,a^*G_Ta$ (write $b=G_T^{1/2}a$). Also $\max_j|\langle t_j|v\rangle|^2\ge\|T^*v\|^2/K$ is averaging. Correct.
- **W3.** By (F4), $s_i$ has exactly $2^{d(L,L_i)}$ nonzero coordinates in the orthonormal basis $B_L$, so $|\mathrm{supp}_{B_L}v|\le\sum_i2^{d(L,L_i)}$, and $\|v\|^2=\sum_{b\in\mathrm{supp}}|\langle b|v\rangle|^2\le|\mathrm{supp}|\,F(v)$ since each $b\in B_L$ is a stabilizer state. Correct; minimality is not needed.

### 3. Overlap facts for stabilizer states

- (F1) and the triangle inequality (F3) are exactly S44620(1) (refereed): $|\langle\phi|\psi\rangle|^2\in\{0,2^{-D}\}$ with $D=n-\dim(L_\phi\cap L_\psi)$, the same convention as $d_{ij}$ here. S44860 uses the same definition of $L_\phi$ and cites S44620 for it.
- (F2): the $2^n$ sign assignments on a fixed Lagrangian give the joint eigenbasis of $2^n$ commuting Paulis, hence an orthonormal basis; two distinct rays with the same Lagrangian differ in some sign and are orthogonal. Standard and correct.
- (F4): all $b\in B_L$ have the same Lagrangian, so all overlaps with $s'$ have squared modulus in $\{0,2^{-d}\}$; they sum to $1$, so exactly $2^d$ are nonzero. Correct.
- Consequence used in R3: for distinct rays, $|G_{ij}|=0$ if $d_{ij}=0$ and $|G_{ij}|\le2^{-d_{ij}/2}\le2^{-1/2}$ otherwise. Correct.

### 4. Case split and exhaustiveness

- $\chi(v)=0$ is impossible for a unit vector. $\chi(v)\in\{1,2\}$: S43190 (refereed) gives $F\ge3/8$ for rank at most 2 on any $n$ (rank 1 gives $F=1$ anyway). Correct.
- $\chi(v)=3$: a 3-term decomposition is minimal. If the terms were dependent, one is in the span of the other two and $v$ would have rank $\le2$; so the terms are independent, in particular pairwise distinct rays, and $G\succ0$. Dependent triples therefore never reach the rank-3 branch. Correct.
- Repeated Lagrangians ($d_{ij}=0$): the two states are orthogonal by (F2), $G_{ij}=0$, and $i\sim j$ in the close graph. Case 1 counts them with $2^0=1$; Case 2 uses only $|G_{12}|\le2^{-1/2}$, which holds. Covered.
- Graphs on 3 vertices: connected means at least 2 edges, so some vertex has degree 2 (path or triangle). Disconnected means 0 or 1 edge, so some vertex is isolated; relabel it as 3 (with one edge, that edge is then $\{1,2\}$). The split is exhaustive.

### 5. Connected case

W3 with $L=L_j$, $j$ adjacent to both others: $\sum_i2^{d(L_j,L_i)}\le1+2^3+2^3=17$, so $F\ge1/17\approx0.0588$. Correct.

### 6. Disconnected case

- $d_{13},d_{23}\ge4$ gives $|y|,|z|\le2^{-2}=1/4$; $|x|\le2^{-1/2}$.
- Characteristic polynomial of $H_0=\begin{pmatrix}0&x&y\\\bar x&0&z\\\bar y&\bar z&0\end{pmatrix}$: $\det(tI-H_0)=t^3-pt-q$ with $p=|x|^2+|y|^2+|z|^2$ (minus the sum of principal $2\times2$ minors) and $q=\det H_0=xz\bar y+\bar x\bar zy=2\,\mathrm{Re}(xz\bar y)$. Recomputed; correct.
- $p\le\frac12+\frac1{16}+\frac1{16}=0.625$. $|q|\le2|x||y||z|\le2\cdot2^{-1/2}\cdot\frac1{16}=\sqrt2/16=0.0883883\ldots<0.08839$. Correct.
- $\sqrt{0.625/3}=0.45644$, so $f(t)=t^3-0.625t-0.08839$ is increasing on $[0.86,\infty)$. $0.86^3=0.636056$, $0.625\cdot0.86=0.5375$, $f(0.86)=0.010166>0$. Recomputed; correct. For $t\ge0.86>0$, $t^3-pt-q\ge f(t)>0$. Hence $\lambda_{\max}(H_0)<0.86$.
- **Slip (location: Section 3, Case 2, bullet "So $\lambda_{\max}(H_0)<0.86$ and $\lambda_{\min}(G)>0.14$").** $\lambda_{\min}(G)=1+\lambda_{\min}(H_0)=1-\lambda_{\max}(-H_0)$, so the conclusion needs $\lambda_{\max}(-H_0)<0.86$, not $\lambda_{\max}(H_0)<0.86$. As written, the preceding bullet bounds $q$ only from above ("$q\le\ldots$"), which controls $\lambda_{\max}(H_0)$ alone. Fix (one line, no new idea): the estimate actually proved is $|q|\le2|x||y||z|<0.08839$; $-H_0$ has characteristic polynomial $t^3-pt+q$, the same form with $q\to-q$, so the identical computation gives $\lambda_{\max}(-H_0)<0.86$, hence $\lambda_{\min}(G)>0.14$. The text should read "$|q|\le\ldots$" and "the same holds for $-H_0$".
- Sharpness of the relaxed bound: at $p=0.625$, $q=-0.0883883$, the root of $t^3-0.625t+0.0883883$ lies between $-0.854$ (value $-0.0007$) and $-0.853$ (value $+0.0009$), so the relaxed worst case is $\lambda_{\min}(G)\approx0.1465>0.14$. Consistent.
- W1 with $T=\{s_1,s_2,s_3\}$ ($G\succ0$, $v\in\mathrm{span}\,T$): $F>0.14/3=0.04667>0.0466$. Correct, strict.

### 7. Constants recomputed; consistency with S43190, S2305

- $1/17=0.0588$, $0.14/3=0.04667$, $1/22=0.04545$: both cases exceed $0.0466>1/22$. Correct.
- S43190: rank $\le2$ floor $3/8\ge0.0466$, so the R3 statement holds on rank $\le2$ as well; no tension. S43191's $(|0000\rangle-|{+}{+}{+}{+}\rangle)^{\otimes L}$ has rank up to 4 at $L=2$, so it does not test rank 3.
- S2305(2) at $k=3$: $2^{-12\sqrt{3\log_26}}$; $3\log_26=7.755$, root $2.785$, exponent $33.4$, about $2^{-33.4}$, matching the remark "$\approx2^{-33}$". R3 strictly improves it; no contradiction.
- S44860 at $L=3$ also gives an $n$-uniform rank-3 floor, $F\ge\frac34|U|^{-1}$ with $|U|\le6^8\cdot3^9$; far weaker, consistent. The $0.349$ from the S43021 search is evidence in a remark, not used in the proof.

### 8. Errors and gaps

1. Sign slip in Case 2 (Section 6 above): $\lambda_{\min}(G)>0.14$ is inferred from a bound on $\lambda_{\max}(H_0)$. Trivially fixed by stating the bound for $|q|$ and applying it to $-H_0$; all constants unchanged.
2. Card hygiene, not a gap: the proposed card lists `uses: S43190, S0040`; it should also cite S44620 for (F1)/(F3), used for $|G_{ij}|\le2^{-d_{ij}/2}$ and, via (F4), in W3. It should cite S46500 for W3 or note that W1 and W3 are proved in Section 1 of the same file (they are).
3. Cosmetic: the letter $H$ denotes both the close graph and (in $H_0$) the off-diagonal Gram part; harmless.

No other error. Exhaustiveness, overlap facts, W1, W3 and all numerical constants check out.

Verdict: Correct
