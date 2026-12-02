# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s37940

## Referee of S37940 (spread product decompositions, corrected S37783)

### 1 Verdict

Verdict: Correct

Every clause (a)-(d) of the Statement, read literally, holds, and I re-proved each from the definitions: the squares and boxes partition the grid, the term counts are $m^2/4$ and $m^3/8$, the pair-multiplicity claims hold, the drop bounds hold for every single-block Pauli projector, and the pigeonhole bound $K/(2m^2)\ge m/16$ holds. The only defects are wording points (an undefined phrase "phased pair", the meaning of "product", and an orientation convention the source proofs need when they count the Paulis in (d)); none changes a statement.

Sources read: the card, the deprecated card S37783, S0001, S0004, S0337; `attacks/round57-layer-three/04-layer-three-adversary.md` Section 1.4 (Lemma D0, Proposition D (a)-(d)); `attacks/round57-layer-three/09-referee-04.md` Section 1.1. Every step below was redone by me; I did not rely on either file's verdict.

### 2 Definitions fixed

- Vectors are unnormalised. A block is a set of $m$ qubits indexed by $G=\mathbb F_2^r$; $|e_x\rangle$ is the $m$-bit string with a single one at $x\in G$. $W_m=\sum_{x\in G}|e_x\rangle$ (S0004, unnormalised), so $W_m^{\otimes k}=\sum_{(x_1,\dots,x_k)\in G^k}|e_{x_1}\rangle\cdots|e_{x_k}\rangle$; its support is the set of $m^k$ "cells".
- Stabilizer state, rank: S0001. $\pi_{\{x,x'\}}=|e_x\rangle+|e_{x'}\rangle$ ($x\ne x'$) has uniform amplitude on the affine line $\{e_x,e_{x'}\}$, so it is a stabilizer state; tensor products of stabilizer states are stabilizer states.
- "Product" (in (a), (b)): a tensor product across the blocks, one factor per block. Each factor is entangled inside its block (a Bell-type state on qubits $x,x'$); the card means product with respect to the block partition only.
- Support of a vector: the set of basis strings with nonzero amplitude. "Disjoint supports": pairwise disjoint as sets of strings.
- The pair of a term in block $B$: for a product term $\bigotimes_B\pi_{P_B}$, the 2-set $P_B\subset G$.
- Hermitian Pauli: $Q=\lambda X^uZ^v$, $|\lambda|=1$, $Q=Q^\dagger$, hence $Q^2=I$; its $X$-part is $u$. For a basis string $z$: $(Qt)(z)=\lambda(-1)^{v\cdot(z+u)}t(z+u)$, a phase times $t(z+u)$.
- Drop (S0337, Statement): for a finite set $T$ of vectors and $\Pi=\frac12(I+\epsilon Q)$, $\mathrm{drop}_T(\Pi)=|T|-\dim\operatorname{span}\{\Pi t:t\in T\}$. Here $T$ is the set of the $m^2/4$ (resp. $m^3/8$) term vectors of (a) (resp. (b)); scaling a term does not change the span, so coefficients are irrelevant. S0337 states the definition for $\psi_{a,b}$; the card uses the same formula for $W_m^{\otimes3}$, which is the only sensible reading.
- "$Q$ fixes $t$": $Qt=t$ (as in the source file's notation section).
- "Phased pair" (in (d), undefined in the Statement): a vector $|e_a\rangle+\omega|e_{a'}\rangle$ with $a\ne a'$, $\omega\in\{\pm1,\pm i\}$; "basis state": a computational basis string of the block. The proof of (d) only uses that such a factor has support of size $\le2$.

### 3 Clauses

#### 3.0 Preamble: the rainbow matching

Identify $G=\mathbb F_2^r$ with $\mathbb F_{2^{r-1}}\times\mathbb F_2$ as $\mathbb F_2$-spaces. An $\omega\in\mathbb F_{2^{r-1}}\setminus\{0,1\}$ exists iff $2^{r-1}\ge3$ iff $r\ge3$. Put $P_u=\{(u,0),(\omega u,1)\}$, $u\in\mathbb F_{2^{r-1}}$.
- Cover and disjointness: elements with second coordinate $0$ are the $(u,0)$, one per $u$; elements with second coordinate $1$ are the $(\omega u,1)$, one per $u$ since $u\mapsto\omega u$ is a bijection ($\omega\ne0$). So the $2^{r-1}=m/2$ sets $P_u$ partition $G$, each of size $2$.
- Differences: $d_u=(u+\omega u,1)=((1+\omega)u,1)$. Nonzero (second coordinate $1$), and pairwise distinct because $1+\omega\ne0$ ($\omega\ne1$).
Both hypotheses on $\omega$ are needed: $\omega=0$ gives no partition, $\omega=1$ gives all $d_u=(0,1)$. Writing $P_u=\{s_l,s_l+d_l\}$ leaves the choice of $s_l$ inside the pair free; I check below that every object in (a), (b) is invariant under $s_l\mapsto s_l+d_l$, so the Statement is unambiguous. Correct.

#### 3.1 Clause (a)

Fix $l$, write $s=s_l$, $d=d_l$, and for $x\in G$ let $S_{l,x}=\{x,x+d\}\times\{s+x,s+x+d\}\subset G^2$, the support of $t_{l,x}=\pi_{\{x,x+d\}}\otimes\pi_{\{s+x,s+x+d\}}$.
1. Well defined on $G/\langle d\rangle$: $x\mapsto x+d$ gives the same two pairs, so $t_{l,x+d}=t_{l,x}$. Invariant under $s\mapsto s+d$: the second pair is unchanged. Each pair has two distinct elements ($d\ne0$), so $t_{l,x}$ is a product of two stabilizer states, a stabilizer state, with all four amplitudes equal to $1$ on the four cells of $S_{l,x}$.
2. Cell sums: the cells of $S_{l,x}$ are $(x,s+x),(x+d,s+x+d)$ with sum $s$, and $(x,s+x+d),(x+d,s+x)$ with sum $s+d$. So $S_{l,x}\subset\Sigma_l:=\{(a,b):a+b\in\{s_l,s_l+d_l\}\}$.
3. Partition: by 3.0 the sets $\Sigma_l$ partition $G^2$. Given $(a,b)\in\Sigma_l$, $b\in\{s+a,s+a+d\}$, so $(a,b)\in S_{l,a}$. If $(a,b)\in S_{l,x}$ then $a\in\{x,x+d\}$, so $x\equiv a\pmod{\langle d\rangle}$: the square of class $l$ containing $(a,b)$ is unique. Hence $\{S_{l,x}\}$ partitions $G^2$.
4. Sum and count: by 1-3, $\sum_l\sum_{x\in G/\langle d_l\rangle}t_{l,x}$ has amplitude exactly $1$ on every cell of $G^2$ and $0$ elsewhere, which is $W_m\otimes W_m$. There are $m/2$ classes and $|G/\langle d_l\rangle|=m/2$ cosets each: $m^2/4$ terms, pairwise disjoint supports by 3. Distinct $x$-cosets give distinct squares (step 3), so no term repeats.
5. Distinct first-block pairs: the pair $\{x,x+d_l\}$ has difference $d_l$, which determines $l$ (3.0); inside class $l$ the pair is the coset $x+\langle d_l\rangle$, which determines the term. Distinct second-block pairs: $\{s_l+x,s_l+x+d_l\}$ has difference $d_l$, and the coset $s_l+x+\langle d_l\rangle$ determines $x+\langle d_l\rangle$. Correct.

Clause (a) is correct.

#### 3.2 Clause (b)

With $s=s_l$, $d=d_l$ let $B_{l,x,y}=\{x,x+d\}\times\{y,y+d\}\times\{s+x+y,s+x+y+d\}$, the support of $t_{l,x,y}=\pi_{\{x,x+d\}}\otimes\pi_{\{y,y+d\}}\otimes\pi_{\{s+x+y,s+x+y+d\}}$.
1. Well defined on $(G/\langle d\rangle)^2$: $x\mapsto x+d$ (or $y\mapsto y+d$) keeps the first (second) pair and maps the third pair to itself. Invariant under $s\mapsto s+d$. Three two-element pairs: a product stabilizer state with amplitude $1$ on the $8$ cells of $B_{l,x,y}$.
2. Cell sums: a cell is $(x+\alpha d,y+\beta d,s+x+y+\gamma d)$, $\alpha,\beta,\gamma\in\mathbb F_2$, with sum $s+(\alpha+\beta+\gamma)d\in\{s,s+d\}$. So $B_{l,x,y}\subset\Sigma^3_l:=\{(a,b,c):a+b+c\in\{s_l,s_l+d_l\}\}$, and the $\Sigma^3_l$ partition $G^3$.
3. Partition: for $(a,b,c)\in\Sigma^3_l$, $c=(a+b+c)+a+b\in\{s+a+b,s+a+b+d\}$, so $(a,b,c)\in B_{l,a,b}$. If $(a,b,c)\in B_{l,x,y}$ then $x\equiv a$, $y\equiv b\pmod{\langle d\rangle}$: unique box of class $l$.
4. Sum and count: amplitude $1$ on every cell of $G^3$, so the sum is $W_m^{\otimes3}$; $(m/2)\cdot(m/2)^2=m^3/8$ terms with pairwise disjoint supports.
5. Pair multiplicities. A 2-set $P=\{p,p'\}\subset G$ has difference $p+p'\ne0$. Block 1: $P$ is the block-1 pair of a box of class $l'$ only if $p+p'=d_{l'}$, so at most one class $l$ is possible, and none if $p+p'\notin\{d_l\}$ (only $m/2$ of the $m-1$ nonzero differences occur). If $p+p'=d_l$, $P=\{x,x+d_l\}$ is the block-1 pair of exactly the boxes $(l,\bar x,\bar y)$, $\bar y\in G/\langle d_l\rangle$: $m/2$ terms. Block 2: the same with the roles of $x,y$ exchanged. Block 3: if $P=\{z,z+d_l\}$, the box $(l,\bar x,\bar y)$ has block-3 pair $P$ iff $s_l+x+y\in z+\langle d_l\rangle$, i.e. $\bar y=\overline{s_l+z}+\bar x$ in $G/\langle d_l\rangle$; one $\bar y$ for each of the $m/2$ values of $\bar x$: $m/2$ terms. So every pair of every block occurs in exactly $0$ or $m/2$ terms.

Clause (b) is correct.

#### 3.3 Clause (c)

Let $T$ be the term set of (a) or (b), $Q=\lambda X^uZ^v$ Hermitian with $|u\cap B|\ge2$ for a block $B$, $\epsilon=\pm1$, $\Pi=\frac12(I+\epsilon Q)$. Pick $i\ne j$ in $u\cap B$ and let $\rho=\langle0|_i\langle0|_j$ (contraction of qubits $i,j$; on amplitudes it is restriction to strings with $z_i=z_j=0$, followed by deleting those two coordinates, which is injective on such strings).
1. $\rho Qt=0$ for every $t\in T$: for $z_i=z_j=0$, $(Qt)(z)$ is a phase times $t(z+u)$, and $z+u$ has ones at $i$ and $j$, i.e. weight $\ge2$ in block $B$; every term is supported on strings of weight exactly one in each block, so $t(z+u)=0$. This uses nothing about the $Z$-part, the phase, or the other blocks of $u$.
2. Hence $\rho\Pi t=\frac12\rho t$, and since a linear map does not raise dimension, $\dim\operatorname{span}\{\Pi t\}\ge\dim\rho(\operatorname{span}\{\Pi t\})=\dim\operatorname{span}\{\rho t\}$.
3. The vectors $\rho t$ have pairwise disjoint supports (images of subsets of the disjoint supports of the $t$ under an injective relabelling), so the nonzero ones are linearly independent and $\dim\operatorname{span}\{\rho t\}=|\{t:\rho t\ne0\}|$.
4. All amplitudes of $t$ on its support are $1$, and a support string of $t$ has block-$B$ part $e_p$, $p\in P_B(t)$, so it satisfies $z_i=z_j=0$ iff $p\notin\{i,j\}$. Thus $\rho t=0$ iff $P_B(t)\subseteq\{i,j\}$ iff $P_B(t)=\{i,j\}$.
5. Therefore $\mathrm{drop}_T(\Pi)\le|\{t\in T:P_B(t)=\{i,j\}\}|$, which is $\le1$ in (a) (distinct pairs in each block, 3.1 step 5) and $\le m/2$ in (b) (3.2 step 5).
6. Fixed terms: if $Qt=\mu t$ with $\mu=\pm1$, then $\mu\rho t=\rho Qt=0$, so $P_B(t)=\{i,j\}$. So the terms that $Q$ fixes (even counting both eigenvalues together) number $\le1$, resp. $\le m/2$. (Equivalently: fixed terms are killed by $\frac12(I-Q)$, and the kill count is at most the drop.)
The bounds are attained: $Q=X_iX_j$ with $\{i,j\}$ a block-1 pair of some term, $\epsilon=-1$, kills that term (resp. the $m/2$ terms with that pair), so the drop is exactly $1$, resp. $m/2$. Not claimed, but it shows nothing is lost.

Clause (c) is correct for every single-block Pauli projector, not only for the examples in the sources.

#### 3.4 Clause (d)

Let $m\ge2$ and $W_m^{\otimes3}=\sum_{k=1}^Kc_kt_k$ with $t_k=\alpha_k\otimes\beta_k\otimes\phi_k$, $\phi_k=|e_{z}\rangle+\omega'|e_{z'}\rangle$, $z\ne z'$ in block $C$, $\omega'\in\{\pm1,\pm i\}$.
1. Orientation. Fixing is invariant under scaling, and $\phi_k=\omega'(|e_{z'}\rangle+\omega'^{-1}|e_z\rangle)$ with $\omega'^{-1}\in\{\pm1,\pm i\}$. Fix a total order on $G$ and rewrite every $\phi_k$, up to a scalar, as $|e_a\rangle+\omega|e_b\rangle$ with $a<b$, $\omega\in\{\pm1,\pm i\}$.
2. One Pauli per term. Computed directly: $X_aX_b|e_a\rangle=|e_b\rangle$, $X_aX_b|e_b\rangle=|e_a\rangle$; $X_aY_b|e_a\rangle=i|e_b\rangle$, $X_aY_b|e_b\rangle=-i|e_a\rangle$ ($Y|0\rangle=i|1\rangle$, $Y|1\rangle=-i|0\rangle$). Hence $X_aX_b(|e_a\rangle+\omega|e_b\rangle)=\omega|e_a\rangle+|e_b\rangle$, equal to $\pm$ the vector iff $\omega=\pm1$; and $X_aY_b(|e_a\rangle+\omega|e_b\rangle)=-i\omega|e_a\rangle+i|e_b\rangle$, equal to $\mu$ times the vector iff $\mu=-i\omega$ and $\mu\omega=i$, i.e. $\omega^2=-1$, $\mu=1$ at $\omega=i$, $\mu=-1$ at $\omega=-i$. So exactly one of $X_aX_b,-X_aX_b,X_aY_b,-X_aY_b$ (identity on all other qubits of all blocks) fixes $\phi_k$, hence fixes $t_k=\alpha_k\otimes\beta_k\otimes\phi_k$. Each of these is Hermitian ($X_a$, $Y_b$ commute, act on different qubits) and has $X$-part $e_a+e_b$: exactly two $X$-ones, both in block $C$.
3. Pigeonhole: the family $\{\pm X_aX_b,\pm X_aY_b:a<b\}$ has $4\binom m2=2m(m-1)\le2m^2$ members, each $t_k$ is fixed by one of them, so some member fixes at least $K/(2m(m-1))\ge K/(2m^2)$ terms (counted over the index set $k$; if the decomposition repeats a state, the repeats are counted, which is the natural reading of "a decomposition into $K$ states").
4. Second part. If every $\alpha_k$ and $\beta_k$ is a phased pair or a basis state, $|\mathrm{supp}\,t_k|\le2\cdot2\cdot2=8$. Every one of the $m^3$ cells of $\mathrm{supp}\,W_m^{\otimes3}$ (amplitude $1$) lies in the support of some $t_k$, otherwise the sum vanishes there. So $8K\ge m^3$, $K\ge m^3/8$, and $K/(2m^2)\ge m/16$.
5. The hypothesis $z\ne z'$ is needed (the correction over S37783): with $z=z'$ or $\omega'=0$ the $m^3$ basis states form a decomposition of the required shape, and no Pauli with two $X$-ones in block $C$ fixes a basis state (it maps $|w\rangle$ to a multiple of $|w+u\rangle\ne|w\rangle$). I confirm that S37783(d) as written is false and that S37940(d) is the right repair. The restriction $\omega'\in\{\pm1,\pm i\}$ is automatic when $t_k$ is a stabilizer state: contracting blocks $A,B$ with a basis bra on which $\alpha_k\otimes\beta_k$ is nonzero shows $\phi_k$ is a stabilizer state, and a stabilizer state on two support points has amplitude ratio in $\{\pm1,\pm i\}$ (S0001 Description).

Clause (d) is correct. Its meaning for the title ("pair products of $W_m^{\otimes3}$ always share $m/16$"): in every decomposition of $W_m^{\otimes3}$ into products whose block-$C$ factor is a phased pair and whose block-$A$, $B$ factors are phased pairs or basis states, one signed Pauli $\pm X_aX_b$ or $\pm X_aY_b$ in block $C$ is a $+1$ eigen-operator of at least $m/16$ terms. "Share" = are fixed by a common block-$C$ Pauli. Note the bound is for block $C$ only, and the hypothesis requires every term's $C$-factor to be a pair.

#### 3.5 The case $m=8$

$r=3$, $\mathbb F_4=\{0,1,\omega,\omega^2\}$, $\omega^2=\omega+1$; $\alpha+\beta\omega\leftrightarrow(\alpha\beta)$, $G\ni(\alpha\beta\gamma)\leftrightarrow4\alpha+2\beta+\gamma$, addition XOR. Pairs: $u=0$: $\{000,001\}=\{0,1\}$; $u=1$: $\{100,(\omega,1)=011\}=\{4,3\}$; $u=\omega$: $\{010,(\omega^2,1)=111\}=\{2,7\}$; $u=\omega^2$: $\{110,(1,1)=101\}=\{6,5\}$. Differences $1,7,5,3$, distinct, matching $((1+\omega)u,1)=(\omega^2u,1)$: $u=1\mapsto111=7$, $u=\omega\mapsto(1,1)=5$, $u=\omega^2\mapsto(\omega,1)=3$. Take $(s_l,d_l)=(0,1),(4,7),(2,5),(6,3)$.
(a) Cosets and squares $\{x,x+d\}\times\{s+x,s+x+d\}$, recomputed:
- $l=1$ ($s=4,d=7$; cosets $07,16,25,34$): $07{\times}34$, $16{\times}25$, $25{\times}16$, $34{\times}07$ (e.g. $x=1$: $\{1,6\}\times\{5,2\}$).
- $l=2$ ($s=2,d=5$; cosets $05,14,27,36$): $05{\times}27$, $14{\times}36$, $27{\times}05$, $36{\times}14$.
- $l=3$ ($s=6,d=3$; cosets $03,12,47,56$): $03{\times}56$, $12{\times}47$, $47{\times}12$, $56{\times}03$.
- $l=0$: $01{\times}01$, $23{\times}23$, $45{\times}45$, $67{\times}67$.
All agree with the card's Description. The 16 row pairs $01,23,45,67,07,16,25,34,05,14,27,36,03,12,47,56$ are distinct, and so are the 16 column pairs. Spot checks of coverage: $(0,4)$: sum $4$, class 1, in $07{\times}34$; $(6,1)$: sum $7$, class 2, row coset of $6$ is $36$, square $36{\times}14$; $(5,6)$: sum $3$, class 1, square $25{\times}16$; $(7,1)$: sum $6$, class 3, square $47{\times}12$. Sum classes $\{0,1\},\{3,4\},\{2,7\},\{5,6\}$ each contain $16$ cells, $4$ squares of $4$ cells.
(c) at $m=8$: $Q=X_0X_1$ (block 1), $\epsilon=-1$: kills $01{\times}01$; the other $15$ terms have row pair $\ne\{0,1\}$ and keep a nonzero restriction to $z_0=z_1=0$, e.g. $07{\times}34$ restricts to $|e_7\rangle\otimes\pi_{\{3,4\}}$. Drop exactly $1$.
(b) at $m=8$: class 1, box $(0,0)=\{0,7\}\times\{0,7\}\times\{4,3\}$, cell sums $(0,0,4)\mapsto4$, $(7,0,4)\mapsto3$, $(7,7,3)\mapsto3$, $(0,7,3)\mapsto4$; box $(1,2)=\{1,6\}\times\{2,5\}\times\{7,0\}$, $(1,2,7)\mapsto4$, $(6,5,0)\mapsto3$. Block-3 pair $\{3,4\}$: boxes with $\bar y=\overline{4+3}+\bar x=\bar x$ mod $\langle7\rangle$, i.e. $(0,0),(1,1),(2,2),(3,3)$: $4=m/2$ boxes, each with third pair $\{4+x+x,\dots\}=\{4,3\}$. Total $64=m^3/8$ boxes.

### 4 Problems found

No fatal problem and no gap in the Statement. Wording issues only:

1. **Wording issue: orientation in the Pauli count of (d)'s proof.** The sources count "$4\binom m2\le2m^2$ signed Paulis $\pm X_zX_{z'},\pm X_zY_{z'}$" while $z,z'$ are taken as written in each term. If ordered pairs were allowed, the family $\{\pm X_zX_{z'}\}\cup\{\pm X_zY_{z'}:z\ne z'\}$ has $3m(m-1)$ members, which exceeds $2m^2$ for $m\ge4$. The count is right only after normalising each term to $|e_a\rangle+\omega|e_b\rangle$ with $a<b$ (possible since fixing is scale-invariant, 3.4 step 1). Fix: add "write each third factor, up to a scalar, with $z<z'$" to the proof sketch in the Description.
2. **Wording issue: "phased pair" is undefined in the Statement.** Fix: "a phased pair, i.e. $|e_a\rangle+\omega|e_{a'}\rangle$ with $a\ne a'$ (any vector with at most two support points suffices)".
3. **Wording issue: "product".** The terms of (a), (b) are products across blocks only; each block factor is an entangled two-qubit Bell-type state. Harmless; could say "block-product".
4. **Wording issue (title only, not Statement):** "pair products of $W_m^{\otimes3}$ always share $m/16$" omits that the sharing Pauli lives in the block whose factors are all pairs, and that block-$A$, $B$ factors may also be basis states. The Statement (d) is precise; the title is a fair abbreviation.
5. **Observation, not a defect:** the Description's sentences on S0364, S0339, S37103, S37170 are not part of the Statement and were not refereed here.

Recommendation: set S37940 to `refereed` with this file as its referee, optionally applying fixes 1 and 2 to the Description and Statement respectively (2 would require a new card if done in the Statement; it is not needed for correctness, so a Description note suffices).

# 02-referee-s37941

Verdict: Correct

## Referee of S37941: existence-form move-drop descent for $\Phi\otimes W_c$

### 1 Verdict

The move lemma $\chi(\psi_c)-\chi(\psi_{c-r})\ge\mathrm{drop}_T(M)\ge rg$ holds for any optimal $T$ and admissible $M$, and the descent from $c=a$ stays in $[\lceil a/2\rceil,a]$, uses the hypothesis only at points of $[\lceil a/2\rceil+2,a]$, and ends at $c_f\in\{\lceil a/2\rceil,\lceil a/2\rceil+1\}$ after total length $a-c_f\ge\lfloor a/2\rfloor-1$, so telescoping with $g\ge0$ and $\chi\ge0$ gives the claim. The existence form suffices because each step compares only the numbers $\chi(\psi_c)$ and $\chi(\psi_{c-r})$; the only problems are wording and citation issues (Section 5), none affecting the Statement.

Referee: independent of the author of `attacks/round57-layer-three/09-referee-04.md`. Pure reasoning, no shell, no numerics. Inputs: the card S37941 (Statement and Description), `09-referee-04.md` lines 12 (conventions) and Section 1.4 (S37786 and the ESM paragraph), cards S0001, S0004 (via its object index), S0337, S35821.

### 2 Definitions fixed

- $\chi$ (S0001): least number of stabilizer states whose linear span contains the vector; invariant under nonzero scaling and under relabelling of qubits (a permutation of tensor factors is a Clifford and maps stabilizer states to stabilizer states).
- $W_n=D^n_1\propto\sum_{|x|=1}|x\rangle$ (S0004); normalisation is irrelevant (absorbed in $\kappa$). $W_n\ne0$ for $n\ge1$; $W_0$ never occurs below (all $c$ used are $\ge\lceil a/2\rceil\ge2$).
- $\psi_c=\Phi\otimes W_c$ on $S\cup C$, $|C|=c$, $\Phi\ne0$, so $\psi_c\ne0$ and $\chi(\psi_c)\ge1$.
- Optimal decomposition $T$ of $\psi_c$ (convention of S0337 and of `09-referee-04.md` line 12): a finite set of stabilizer states with $\psi_c\in\operatorname{span}T$ and $|T|=\chi(\psi_c)$. The card's Statement does not define the term; this is the only reading under which it is used anywhere in round 57, and it is the one I referee.
- Drop (S0337, generalised in `09-referee-04.md` line 12): $\mathrm{drop}_T(M)=|T|-\dim\operatorname{span}\{Mt:t\in T\}$ for any linear $M$. The Statement writes this quantity out explicitly, so no external definition is needed.
- Admissible move of length $r$ at $c$: $M$ a finite composition of $\frac12(I\pm Q)$ ($Q$ a Hermitian Pauli, signs allowed, $\pm I$ allowed) and $\langle b|_i$; $M\psi_c=\kappa\psi_{c-r}$, $\kappa\ne0$, after a bijection $\sigma$ of the uncontracted qubits onto $S\cup C'$, $|C'|=c-r$. Counting qubits, $M$ contains exactly $r$ contractions; $\sigma$ may mix $S$ and $C$ qubits, which is harmless.

### 3 The proof, step by step

**Step 1 (each elementary map sends a stabilizer state to a multiple of a stabilizer state or to $0$).** Let $t$ be an $n$-qubit stabilizer state with stabilizer group $G$ ($|G|=2^n$, Hermitian elements, $-I\notin G$), and $\Pi=\frac12(I+\epsilon Q)$.
- If $\epsilon Q\in G$ then $\Pi t=t$; if $-\epsilon Q\in G$ then $\Pi t=0$.
- If $\pm Q\notin G$: $Q$ cannot commute with all of $G$ (the commutant of a maximal stabilizer group in the Pauli group is $\langle G,iI\rangle$, and $\pm iQ$ is not Hermitian), so $Qg=-gQ$ for some $g\in G$. Then $\Pi t$ is stabilized by $\epsilon Q$ and by the subgroup of $G$ commuting with $Q$ (index $2$), a maximal group, and $\|\Pi t\|^2=\langle t|\Pi|t\rangle=\frac12(1+\epsilon\langle t|Q|t\rangle)=\frac12$ since $\langle t|Q|t\rangle=\langle t|Qg|t\rangle=-\langle t|gQ|t\rangle=-\langle t|Q|t\rangle$. So $\Pi t$ is a nonzero stabilizer state up to scale. ($Q=\pm I$ is the first case.)
- $\langle b|_i t=\langle b|_i\Pi_{i,b}t$ with $\Pi_{i,b}=\frac12(I+(-1)^bZ_i)$; by the previous item $\Pi_{i,b}t$ is $0$ or a stabilizer state stabilized by $(-1)^bZ_i$, hence of the form $t'\otimes|b\rangle_i$ with $t'$ a stabilizer state on the other $n-1$ qubits (reduce the generators so only $(-1)^bZ_i$ acts on qubit $i$). So $\langle b|_it\in\{0\}\cup\mathbb C^\times\cdot\mathrm{Stab}_{n-1}$.
- Relabelling ($\sigma$) is a permutation of factors and preserves stabilizer states.
By induction on the length of the composition, $\sigma Mt$ is $0$ or a nonzero multiple of a stabilizer state on $S\cup C'$. This is the standard fact the Description cites; S0337 and S35821 use it only for their specific moves, so I record the general proof here.

**Step 2 (move lemma).** Let $T$ be optimal for $\psi_c$, $\psi_c=\sum_{t\in T}\alpha_tt$. Then $\kappa\psi_{c-r}=\sigma M\psi_c=\sum_t\alpha_t\,\sigma Mt$, so $\psi_{c-r}\in V:=\operatorname{span}\{\sigma Mt:t\in T\}$ ($\kappa\ne0$). $\dim V=\dim\operatorname{span}\{Mt\}$ ($\sigma$ is an isomorphism). A basis of $V$ can be chosen among the nonzero $\sigma Mt$, each a multiple of a stabilizer state (Step 1). Hence
$$\chi(\psi_{c-r})\le\dim V=|T|-\mathrm{drop}_T(M)=\chi(\psi_c)-\mathrm{drop}_T(M).$$
The last equality is where optimality of $T$ enters. With the hypothesis $\mathrm{drop}_T(M)\ge rg$:
$$\chi(\psi_c)-\chi(\psi_{c-r})\ge rg.\qquad(\ast)$$
So the drop inequality is exactly the brief's form; it is a statement about the two numbers $\chi(\psi_c)$, $\chi(\psi_{c-r})$ only, and does not refer to any decomposition of $\psi_{c-r}$.

**Step 3 (the walk).** Put $L=\lceil a/2\rceil$, $H=[L+2,a]\cap\mathbb Z$. $H\ne\emptyset$ iff $a-L\ge2$ iff $\lfloor a/2\rfloor\ge2$ iff $a\ge4$, which the Statement assumes. Define $c_0=a$; while $c_k\ge L+2$: $c_k\le a$ (the sequence decreases), so $c_k\in H$; the hypothesis at $c_k$ gives $r_k$ with $1\le r_k\le c_k-L$ and $(\ast)$ with $c=c_k$, $r=r_k$; set $c_{k+1}=c_k-r_k$. Then $L\le c_{k+1}<c_k$. Since $c_0=a\ge L+2$, at least one step is taken; the walk strictly decreases, so it stops at some $c_f$ with $L\le c_f\le L+1$. Every point where the hypothesis is invoked lies in $H$; every endpoint lies in $[L,a]$, so no $W_0$ and no $c$ outside the range ever appear.

**Step 4 (telescoping with variable $r$).** Summing $(\ast)$ over the steps:
$$\chi(\psi_a)-\chi(\psi_{c_f})\ge g\sum_kr_k=g\,(a-c_f)\ge g\,(a-L-1)=g\,(\lfloor a/2\rfloor-1),$$
using $\sum_kr_k=c_0-c_f$ (telescoping of the $c$'s, any mixture of lengths), $c_f\le L+1$, $a-\lceil a/2\rceil=\lfloor a/2\rfloor$, and $g\ge0$ (needed to replace $a-c_f$ by the smaller $\lfloor a/2\rfloor-1$). Finally $\chi(\psi_{c_f})\ge0$ (indeed $\ge1$ since $\psi_{c_f}\ne0$) gives $\chi(\Phi\otimes W_a)\ge(\lfloor a/2\rfloor-1)g$. $\square$

**Step 5 (existence form).** The hypothesis at $c$ supplies one optimal $T$ and one move; Step 2 turns it into $(\ast)$, a relation between $\chi$-values. The next step at $c-r$ uses whatever optimal decomposition the hypothesis supplies there, unrelated to $\{Mt\}$. Nothing requires $\{\sigma Mt\}$ (or a basis extracted from it) to be optimal for $\psi_{c-r}$. So "some optimal decomposition at each $c$" is enough. Optimality is necessary for $(\ast)$: for non-optimal $T$, Step 2 gives only $\chi(\psi_{c-r})\le|T|-rg$, which says nothing about $\chi(\psi_c)$.

### 4 Edge cases

Hand runs of the walk, listing every admissible choice of lengths ($L=\lceil a/2\rceil$, target $\lfloor a/2\rfloor-1$):

| $a$ | $L$ | $H$ | possible walks $c_0\to\cdots\to c_f$ | $\sum r=a-c_f$ | target |
|---|---|---|---|---|---|
| $4$ | $2$ | $\{4\}$ | $4\to3$; $4\to2$ | $1$; $2$ | $1$ |
| $5$ | $3$ | $\{5\}$ | $5\to4$; $5\to3$ | $1$; $2$ | $1$ |
| $6$ | $3$ | $\{5,6\}$ | $6\to5\to4$; $6\to5\to3$; $6\to4$; $6\to3$ | $2$; $3$; $2$; $3$ | $2$ |
| $7$ | $4$ | $\{6,7\}$ | $7\to6\to5$; $7\to6\to4$; $7\to5$; $7\to4$ | $2$; $3$; $2$; $3$ | $2$ |
| $8$ | $4$ | $\{6,7,8\}$ | e.g. $8\to7\to6\to5$; $8\to6\to4$; $8\to4$ | $3$; $4$; $4$ | $3$ |

In every case the minimum of $\sum r$ is attained by stopping at $c_f=L+1$, and equals the target. Hence the bound is tight for this argument (the walk $c\mapsto c-1$ realises it).

- **$a$ odd vs even.** $a=2k$: $L=k$, $H=[k+2,2k]$ ($k-1$ points), target $k-1$. $a=2k+1$: $L=k+1$, $H=[k+3,2k+1]$ ($k-1$ points), target $k-1$. Both handled by $a-\lceil a/2\rceil=\lfloor a/2\rfloor$.
- **Small $a$.** $a=4,5$: $H$ is a single point, one step, bound $g$. $a\le3$ is excluded; there $H=\emptyset$ and the conclusion would be $\chi\ge(\lfloor a/2\rfloor-1)g\le0$, trivially true anyway, so the restriction $a\ge4$ costs nothing.
- **$r$ larger than the remaining room.** Excluded by the hypothesis $r\le c-L$; the walk never goes below $L\ge2$. (Were overshooting allowed down to $c-r\ge1$, the sum would only grow and the argument would still hold; at $c-r=0$, $\psi_0=\Phi\otimes W_0=0$ would make $\kappa\psi_0=0$ and the move condition degenerate. The Statement avoids this.)
- **$r$ maximal at the first step.** $r=a-L$ jumps straight to $c_f=L$: one step, $\sum r=\lfloor a/2\rfloor$, fine.
- **$g=0$.** Conclusion $\chi\ge0$, trivial; hypothesis trivially satisfiable when a move exists. **$g$ non-integer.** No integrality used.
- **$\Phi$ on $|S|=0$** (a nonzero scalar): $\psi_c$ is a multiple of $W_c$; nothing changes.
- **The bijection $\sigma$.** It may send qubits of $S$ into $C'$ and conversely; $\chi$ is permutation invariant, so the target is $\chi(\psi_{c-r})$ regardless.
- **Degenerate moves.** If some factor $\frac12(I\pm Q)$ kills $\psi_c$ along the way then $M\psi_c=0\ne\kappa\psi_{c-r}$, so such $M$ is not admissible; no issue.

### 5 Problems found

No fatal problem and no gap. All items below are wording or citation issues; none touches the Statement's truth.

1. **Wording issue: "optimal decomposition" is not defined in the Statement.** The proof needs $|T|=\chi(\psi_c)$ and $\psi_c\in\operatorname{span}T$ (Step 2). This is the ledger's standing convention (S0337, `09-referee-04.md` line 12), so the reading is unambiguous. Fix (Description or History, since the Statement is immutable): "an optimal decomposition of $\psi$ is a set $T$ of $\chi(\psi)$ stabilizer states with $\psi\in\operatorname{span}T$".
2. **Citation issue: the move lemma is attributed to S0337 and S35821.** Those cards prove it only for their specific moves (one projector plus two contractions on $W$-blocks). The general fact (Pauli projectors, basis contractions and relabellings send stabilizer states to multiples of stabilizer states or $0$; a vector in the span of a set has a decomposition by a basis drawn from it) is standard and is proved in Section 3, Steps 1-2 above. Fix: cite this file for the general move lemma, keep S0337/S35821 in `uses` as the prototypes.
3. **Proof pointer is thin.** `proofs` points to `09-referee-04.md`, whose Section 1.4 proves the case $r=2$, $\Phi=W_m\otimes W_m$ (S37786) in detail and asserts the general case "by the same telescoping"; the general proof with variable lengths sits in the card's own Description. The Description's proof is complete and correct (checked line by line in Section 3), so this is not a gap. Fix: add this report to `referees` and, optionally, to `proofs`.
4. **Wording issue in the Description's last step.** It ends with $\chi(\psi_a)\ge\chi(\psi_{c_f})+(\lfloor a/2\rfloor-1)g$ and leaves $\chi(\psi_{c_f})\ge0$ implicit; also the passage from $(a-c_f)g$ to $(\lfloor a/2\rfloor-1)g$ uses $g\ge0$ without saying so. Both are trivial. Optional remark: $\chi(\psi_{c_f})\ge1$ gives the bound $+1$.

Side checks of the Description's special cases (not part of the Statement, recorded for the coordinator): ESh with $M=\langle0|_i\langle0|_j\Pi$, $r=2$, $g=\frac12m^{1+\epsilon}$ fits (range $[\lceil m/2\rceil+2,m]\subset[m/2,m]$; $r=2\le c-\lceil m/2\rceil$; $\mathrm{drop}(\rho\Pi)\ge\mathrm{drop}(\Pi)$; $\rho\Pi\psi_c=\frac12\psi_{c-2}$ as in `09-referee-04.md` 1.4). SM fits with $g=m^{1+\epsilon}$ (kill $\le$ drop; integer $r\le c-m/2$ iff $r\le c-\lceil m/2\rceil$). Line 01's SH fits with $r=2$, $M=\langle00|_{ij}$ or $\langle00|_{ij}\frac12(I-\lambda Q)$, $g=\frac{c_0}2a^{\theta-1}\chi(D^b_2)$, since $c\ge\lceil a/2\rceil+2\ge4$ and $c^{\theta-1}\ge a^{\theta-1}$ for $c\le a$, $\theta\le1$. The split-decomposition remark is right: $\langle00|_{ij}$ kills the $\pi_{\{i,j\}}$ group and maps the other group to an optimal, hence independent, decomposition of $\psi_{c-2}$, so the drop is $\chi(\psi_c)-\chi(\psi_{c-2})$ when the split is optimal.

Recommendation: status may move to `refereed` with this file in `referees`; add fixes 1-3 as a History line.
