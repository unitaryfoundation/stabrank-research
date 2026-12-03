# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44860

## Referee report on S44860

Fresh-context referee, 2026-12-03. Card: `ledger/cards/S44860-stabilizer-lists-with-at-most-L-distinct-Lagrangians-have-polynomial-frames-with-Gram-floor-three-quarters.md`. Proof: `attacks/auto-S43742-few-lagrangians/README.md#01-few-lagrangians`. Cards read: [[S0001]], [[S2301]] (extent $\xi=\Lambda_S^2$, the squared atomic norm over unit stabilizer states), [[S44620]], [[S44101]] (Statement only), dossier of [[S43742]] (first 40 lines).

### Summary

Every step of the proof was re-derived independently and holds. The sector lemma, the cross-block bound from [[S44620]](1), block Gershgorin, the merge invariant, the size recursion $g_r=(2L)^{3^r-1}k^{3^r}$, the final norm bound $\|G_{ij}\|\le1/(4L)$, the eigenvalue interval $(3/4,5/4)$, the extent consequence and the quasi-polynomial clause are all correct. The Remarks example is correct. Small cases $L=1$ and $L=2$ with $n=1,2$ behave as claimed. There are no required fixes. A few optional presentation fixes are listed (the reduction to $L\le k$ is stated without its one-line justification, and the Description's phrase about "product lists over the four letters" should say that each state uses only $\{0,1\}$ or only $\{+,-\}$).

### Step-by-step check

**Notation and $\mathcal B(L)$.** For a Lagrangian $L$, pick independent commuting Hermitian Paulis $R_1,\dots,R_n$ representing a basis of $L$. Products over distinct subsets are Paulis with distinct $\mathbb F_2$-labels, so the generated group contains no $-I$ and each of the $2^n$ joint sign-eigenspaces is one-dimensional. Its generator $\phi$ has stabilizer group $\langle\pm R_r\rangle$, so $L_\phi=L$. Conversely, if $L_\phi=L$, then for each $v\in L$ the phased Pauli $P_v$ with $P_v\phi=\phi$ squares to $I$ on $\phi$, hence is Hermitian and equals $\pm$ the Hermitian representative of $v$; so $\phi$ is a joint eigenvector. Thus $\mathcal B(L)$ is an orthonormal basis of $2^n$ rays. Correct.

**Lemma 1.** $K=L_1\cap L_2$ has dimension $n-d$; with $P_1,\dots,P_{n-d}$ independent, commuting and Hermitian, the same argument gives $2^{n-d}$ joint eigenspaces of dimension $2^n/2^{n-d}=2^d$. The sectors do not depend on the sign choices of the $P_r$ (a sign flip relabels them).
- (a) An element of $\mathcal B(L_j)$ is a $\pm1$ eigenvector of every Hermitian Pauli representing a vector of $L_j\supseteq K$ (previous paragraph), so it lies in the sector given by its signs on the $P_r$, and in only that one since sectors are orthogonal. Correct.
- (b) Extending by $Q_1,\dots,Q_d$ to a basis of $L_1$, the elements of $\mathcal B(L_1)$ in a given sector are the $2^d$ sign patterns that agree with the sector on the $P_r$; they are orthonormal, $2^d$ of them in a space of dimension $2^d$, so they span it. Correct.

**Lemma 2.** For $a\in A\subseteq\mathcal B(L_1)$ and $a'\in A'\subseteq\mathcal B(L_2)$ we have $D(a,a')=n-\dim(L_1\cap L_2)=d$, so by [[S44620]](1) each entry has modulus $0$ or $2^{-d/2}$. Then $\|E\|\le\|E\|_F\le\sqrt{|A||A'|}\,2^{-d/2}$. Correct; the use of S44620(1) matches its Statement exactly (same $D$, unit stabilizer states).

**Lemma 3.** For Hermitian $G$, $|\langle x,(G-I)x\rangle|\le\sum_{i\ne j}\|G_{ij}\|\|x_i\|\|x_j\|\le\beta\,y^{\mathsf T}(J-I)y$ with $y_i=\|x_i\|\ge0$, and $y^{\mathsf T}(J-I)y=(\sum y_i)^2-\|y\|^2\le(m-1)\|y\|^2=(m-1)\|x\|^2$ by Cauchy–Schwarz. So the spectrum of $G-I$ lies in $[-(m-1)\beta,(m-1)\beta]$. Correct, including $m=1$.

**Reduction to $L\le k$.** The number $m$ of distinct Lagrangians satisfies $m\le\min(L,k)$. Running the proof with $m$ in place of $L$ gives items 2 and 4 with $m$, and the bound $(2L)^{3^{L-1}-1}k^{3^{L-1}}$ is nondecreasing in $L$ (base $2L\ge2$, $k\ge1$, exponents nondecreasing), so the statement for $L$ follows. Correct, but the README does not say why; see Optional fixes.

**Initial state.** $A_j$ is the set of rays of the $s_i$ with $L_{s_i}=\Lambda_j$, a subset of $\mathcal B(\Lambda_j)$; $K=\sum_j|A_j|\le k$ (repeated rays collapse). The invariant $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\bigcup_jA_j$ holds trivially.

**Merge step.** Apply Lemma 1 with $L_1=\Lambda_i$, $L_2=\Lambda_j$ ($\Lambda_i\ne\Lambda_j$, so $d\ge1$).
- Invariant: each element of $A_i\cup A_j$ lies in one sector (1a), so $\mathrm{span}(A_i\cup A_j)\subseteq\bigoplus_{\text{met}}\text{sector}=\mathrm{span}A_i^+$ by (1b). Every element of $A_i$ lies in a sector it meets, so $A_i\subseteq A_i^+\subseteq\mathcal B(\Lambda_i)$. The remaining classes keep pairwise distinct Lagrangians. Correct.
- Size: at most $|A_i|+|A_j|$ sectors are met, each holding $2^d$ elements of $\mathcal B(\Lambda_i)$, so $|A_i^+|\le2^d(|A_i|+|A_j|)$. Then $K^+=K-(|A_i|+|A_j|)+|A_i^+|\le K+(2^d-1)(|A_i|+|A_j|)\le2^dK<4L^2K^3$. Correct.

**Recursion.** $g_0=k$; $4L^2g_r^3=(2L)^2(2L)^{3^{r+1}-3}k^{3^{r+1}}=(2L)^{3^{r+1}-1}k^{3^{r+1}}=g_{r+1}$. By induction $K_r\le g_r$: $K_{r+1}<4L^2K_r^3\le4L^2g_r^3$, using that $x\mapsto4L^2x^3$ is increasing. The sequence $g_r$ is nondecreasing ($g_r\ge1$), so after at most $m-1\le L-1$ merges the total is at most $g_{L-1}$, which is item 2.
- The threshold uses the current $K$: the size bound at each merge is $K^+<4L^2K^3$ with the same current $K$ that appears in the merge condition, so the recursion is consistent. At termination no pair satisfies $2^d<4L^2K^2$ for the final $K$, which is exactly what the end of the proof uses. The process terminates since $|J|$ drops by one per merge. Correct.

**End of the proof.** $U=\bigcup_{j\in J}A_j$ with one unit representative per ray.
- A ray determines its Lagrangian, so rays in different classes are distinct; within a class they are distinct rays of the orthonormal basis $\mathcal B(\Lambda_j)$, hence orthonormal. So $G_{ii}=I$. Correct.
- $\sqrt{|A_i||A_j|}\le(|A_i|+|A_j|)/2\le K/2$ and $2^{-d/2}\le1/(2LK)$, so $\|G_{ij}\|\le1/(4L)$. Correct.
- Lemma 3 with $|J|\le L$ blocks: eigenvalues within $(L-1)/(4L)<1/4$ of $1$, so in $(3/4,5/4)$. Item 3 correct. Item 1 is the invariant; item 4 holds since $|J|\le m\le L$. The bound is independent of $n$.

**Extent.** For $v\in\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$ write $v=\sum_uc_uu$; then $\|v\|^2=c^*Gc\ge\lambda_{\min}\|c\|^2$, so $\|c\|^2\le\frac43\|v\|^2$. Since $\xi=\Lambda_S^2$ with $\Lambda_S$ the atomic norm over unit stabilizer states ([[S2301]]), $\xi(v)\le\|c\|_1^2\le|U|\|c\|_2^2\le\frac43|U|\|v\|^2$. Correct. (The README writes $<\frac43\|v\|^2$, which fails only for $v=0$; the Statement has $\le$.)

**Quasi-polynomial clause.** Under $3^{L-1}\le\log_2(2k)$ (preserved when $L$ is replaced by $m\le L$), $|U|\le(2L)^{3^{L-1}-1}k^{3^{L-1}}\le(2Lk)^{3^{L-1}}\le(2k^2)^{3^{L-1}}\le(2k)^{2\cdot3^{L-1}}\le(2k)^{2\log_2(2k)}=2^{2\log_2^2(2k)}$, using $L\le k$ and $2k^2\le(2k)^2$. Correct. In fact the hypothesis already forces $L\le k$ for integer $L$ ($k=1$ gives $L=1$; $1+\log_3\log_2(2k)\le k$ for $k\ge2$). Against [[S44101]] with $A=a=2$: $|U|\le2^{2\log_2^2(2k)}$ and $\lambda_{\min}>3/4\ge2^{-2\log_2^2(2k)}$. The Description's claim is correct.

**Remarks example.** $H^{\otimes n}|y\rangle=2^{-n/2}\sum_x(-1)^{x\cdot y}|x\rangle$, and $\sum_{y\in W^\perp}(-1)^{x\cdot y}=|W^\perp|\,[x\in W]$, so $2^{-(n-r)/2}\sum_{y\in W^\perp}H^{\otimes n}|y\rangle=2^{-(n-r)/2}2^{-n/2}2^{n-r}\sum_{x\in W}|x\rangle=2^{-r/2}\sum_{x\in W}|x\rangle$. The list is therefore linearly dependent, so its Gram matrix is singular. It has two Lagrangians (the $Z$-type and the $X$-type), which meet in $0$, so $D=n$. At $r=n/2$ ($n$ even), $k=2\cdot2^{n/2}=2^{n/2+1}$ and $k^2/4=2^n=2^D$. Correct. The "right scale" sentence is a heuristic remark: it shows that no rule "no merge when $2^D\ge cK^2$" with $c\le1/4$ can give a positive floor for two classes, while the theorem uses $c=4L^2=16$.

**Small cases.**
- $L=1$: no merges; $U$ is the set of distinct rays, orthonormal; $|U|\le k=g_0$. Correct.
- $L=2$, $n=1$, list $|0\rangle,|1\rangle,|{+}\rangle,|{-}\rangle$: $d=1$, $K=4$, $2<4\cdot4\cdot16$, merge; $\Lambda_1\cap\Lambda_2=0$, one sector, the whole space; $A_1^+=\{|0\rangle,|1\rangle\}$, $2\le2\cdot4$; Gram $=I$. Correct.
- $L=2$, $n=2$, list $|00\rangle,|{+}{+}\rangle$: $d=2$, $4<64$, merge; $U$ = computational basis, $4\le2^2\cdot2$ and $\le g_1=128$. Correct.
- $L=2$, $n=2$, $Z$-type $\Lambda_1$ and $\Lambda_2=\langle Z_1,X_2\rangle$, list $|00\rangle,|0{+}\rangle$: $d=1$, $K\cap=\langle Z_1\rangle$, two sectors; only the $Z_1=+1$ sector is met, so $A_1^+=\{|00\rangle,|01\rangle\}$, which spans $|0{+}\rangle$. Correct.

### Issues

#### Required fixes

None.

#### Optional fixes

1. Proof of the Theorem, first sentence: justify "We may assume $L\le k$". Replace $L$ by the number $m\le\min(L,k)$ of distinct Lagrangians; the bound in item 2 is nondecreasing in $L$ and the hypothesis of the Corollary is preserved. (Only the Corollary needs it; the main bound holds for any $L\ge m$ as written.)
2. Extent paragraph: write $\|c\|^2\le\|v\|^2/\lambda_{\min}\le\frac43\|v\|^2$ (the strict inequality fails at $v=0$).
3. Notation: say once that $\mathcal B(L)$ consists of the joint eigenvectors and that every state with $L_\phi=L$ is one of them (both directions are used: in Lemma 1(a) and in the definition of the classes).
4. Card Description and README Remarks, "Not block-product": the $L=2$ lists with the $Z$-type and $X$-type Lagrangians are lists in which each state is a word over $\{0,1\}$ only or over $\{+,-\}$ only. As written ("product lists over the four dependent letters $0,1,+,-$") a reader may think every product list over these letters is covered, which is false: a mixed word such as $|0{+}\rangle$ has a third Lagrangian, and general product lists over the four letters have up to $2^n$ Lagrangians.
5. Remarks, "The merge is needed": say "$n$ even" at $r=n/2$, and phrase the scale sentence as "a no-merge threshold $2^D\ge cK^2$ needs $c>1/4$".

### Verdict

The Statement is proved by the cited proof. All five items and both consequences check, the dependence on [[S44620]](1) and on the definition of extent in [[S2301]] is used exactly as those cards state it, and the small cases behave as claimed. The optional fixes are presentation only and do not affect the truth of the Statement.

Verdict: Correct
