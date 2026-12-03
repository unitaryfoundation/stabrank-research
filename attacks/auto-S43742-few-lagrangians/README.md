# auto-S43742-few-lagrangians (agent E, run 36, 2026-12-03)

**Card.** [[S43742]] (Conj HF): every span of $t$ stabilizer states lies in the span of at most $At^C$ unit stabilizer states with Gram $\lambda_{\min}\ge1/(At^C)$.

**Ids reserved.** S44860-S44899.

**Why this card.** HF reaches the goal through S43743 → S42120 → [[S41800]]; its quasi-polynomial form [[S44101]] reaches it through [[S44102]] → [[S39565]]. Known cases are all block-product: product lists ([[S44100]], quasi-polynomial), bounded block entanglement ([[S44180]]), and independent letters ([[S44460]], S44820 in PR 151). This round treats a class that is not block-product: lists whose states have at most $L$ distinct stabilizer groups modulo phases.

**Method.** Each class of states sharing a Lagrangian is part of an orthonormal stabilizer basis. Two classes at Lagrangian distance $D$ ([[S44620]]) have cross Gram entries $0$ or $2^{-D/2}$, so they are nearly orthogonal once $2^D\gg k^2$, which is an uncertainty principle. When two classes are close, merge them: replace both by the full basis of the first class on every sector of their common stabilizer group that they touch. This costs a factor $2^D<4L^2K^2$. At most $L-1$ merges are needed, and at the end block Gershgorin gives $\lambda_{\min}>3/4$.

**Expected result.** Polynomial HF for $L$-Lagrangian lists: frame size at most $(2L)^{3^{L-1}-1}k^{3^{L-1}}$ and Gram floor $3/4$, uniformly in $n$.

## 01-few-lagrangians

**Notation.**
- For a unit stabilizer state $\phi$ on $n$ qubits, $L_\phi\subset\mathbb F_2^{2n}$ is its stabilizer group modulo phases, a Lagrangian subspace.
- For Lagrangians $L,L'$ put $D(L,L')=n-\dim(L\cap L')$. By [[S44620]](1), unit stabilizer states have $|\langle\phi|\psi\rangle|^2\in\{0,2^{-D(L_\phi,L_\psi)}\}$.
- For a Lagrangian $L$, $\mathcal B(L)$ is the set of rays of unit stabilizer states $\phi$ with $L_\phi=L$. It is an orthonormal basis of $(\mathbb C^2)^{\otimes n}$: its elements are the $2^n$ joint eigenvectors of a set of commuting Hermitian Paulis representing a basis of $L$. Conversely, every unit stabilizer state $\phi$ with $L_\phi=L$ is one of these joint eigenvectors.

**Theorem.** Let $s_1,\dots,s_k$ be unit stabilizer states on $n$ qubits ($k\ge1$) such that the set $\{L_{s_1},\dots,L_{s_k}\}$ has at most $L$ elements. Then there is a set $U$ of unit stabilizer states with:
1. $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$;
2. $|U|\le(2L)^{3^{L-1}-1}k^{3^{L-1}}$;
3. the Gram matrix of $U$ has all eigenvalues in $(3/4,5/4)$;
4. $U$ meets at most $L$ Lagrangians, so its elements again have at most $L$ distinct stabilizer groups.

As a consequence, every $v\in\mathrm{span}\{s_i\}$ has $\xi(v)\le\frac43|U|\,\|v\|^2$ (NORM-BASED).

**Lemma 1 (sectors).** Let $L_1\ne L_2$ be Lagrangians with $d=D(L_1,L_2)$, and $K=L_1\cap L_2$. Choose commuting Hermitian Paulis $P_1,\dots,P_{n-d}$ representing a basis of $K$. A *sector* is a joint eigenspace of $P_1,\dots,P_{n-d}$; there are $2^{n-d}$ sectors, each of dimension $2^d$.
- (a) Every element of $\mathcal B(L_1)\cup\mathcal B(L_2)$ lies in exactly one sector.
- (b) Each sector is spanned by the $2^d$ elements of $\mathcal B(L_1)$ that it contains, which are orthonormal.

*Proof.* An element $\phi$ of $\mathcal B(L_j)$ is stabilized, up to sign, by every Pauli of $L_j\supseteq K$, so it is a joint eigenvector of the $P_r$: this is (a). For (b), extend $P_1,\dots,P_{n-d}$ by $Q_1,\dots,Q_d$ to commuting Hermitian Paulis representing a basis of $L_1$. Then $\mathcal B(L_1)$ is the set of joint eigenvectors of all $n$ of them, one for each sign pattern. Those in a given sector are the $2^d$ sign patterns that agree with that sector on the $P_r$. They are orthonormal and lie in a space of dimension $2^d$, so they span it. $\square$

**Lemma 2 (two far classes).** Let $A\subseteq\mathcal B(L_1)$ and $A'\subseteq\mathcal B(L_2)$ with $D(L_1,L_2)=d$. The cross Gram block $E=(\langle a|a'\rangle)_{a\in A,a'\in A'}$ has $\|E\|\le\sqrt{|A||A'|}\,2^{-d/2}$.

*Proof.* Each entry has modulus $0$ or $2^{-d/2}$ by [[S44620]](1), since $L_a=L_1$ and $L_{a'}=L_2$. Bound the operator norm by the Frobenius norm. $\square$

**Lemma 3 (block Gershgorin).** Let $G$ be a Hermitian matrix in blocks $G_{ij}$, $1\le i,j\le m$, with $G_{ii}=I$ and $\|G_{ij}\|\le\beta$ for $i\ne j$. Then every eigenvalue of $G$ lies in $[1-(m-1)\beta,1+(m-1)\beta]$.

*Proof.* For $x=(x_i)$ we have $|\langle x,(G-I)x\rangle|\le\sum_{i\ne j}\beta\|x_i\|\|x_j\|$. This is $\beta$ times a quadratic form of the matrix $J-I$ evaluated at $(\|x_i\|)_i$, and $\|J-I\|=m-1$. $\square$

**Proof of the Theorem.** We may assume $L\le k$: replace $L$ by the number $m\le\min(L,k)$ of distinct Lagrangians. The bound of item 2 is nondecreasing in $L$, and the hypothesis of the Corollary is preserved. Let $\Lambda_1,\dots,\Lambda_m$ ($m\le L$) be the distinct Lagrangians among the $L_{s_i}$, and let $A_j\subseteq\mathcal B(\Lambda_j)$ be the set of rays of the $s_i$ with $L_{s_i}=\Lambda_j$. Put $K=\sum_j|A_j|\le k$. We keep a family of classes $A_j\subseteq\mathcal B(\Lambda_j)$, indexed by a set $J$ of indices with pairwise distinct $\Lambda_j$, and the invariant $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\bigcup_jA_j$.

*Merge step.* Suppose some $i\ne j$ in $J$ has $d=D(\Lambda_i,\Lambda_j)$ with $2^d<4L^2K^2$. Replace $A_i$ by the set $A_i^+$ of elements of $\mathcal B(\Lambda_i)$ lying in a sector of $\Lambda_i\cap\Lambda_j$ (Lemma 1) that meets $A_i\cup A_j$, and delete $j$ from $J$.
- By Lemma 1(a), $A_i\cup A_j$ lies in the sum of the sectors it meets, and by Lemma 1(b) that sum is $\mathrm{span}\,A_i^+$. So the invariant is kept, and $A_i\subseteq A_i^+$.
- At most $|A_i|+|A_j|$ sectors are met, each containing $2^d$ elements of $\mathcal B(\Lambda_i)$. So $|A_i^+|\le2^d(|A_i|+|A_j|)$, and the new total is $K^+\le2^dK<4L^2K^3$.

Each merge removes one index, so there are at most $m-1\le L-1$ merges. Put $g_0=k$ and $g_{r+1}=4L^2g_r^3$, so that $g_r=(2L)^{3^r-1}k^{3^r}$ (induction: $4L^2(2L)^{3^{r+1}-3}=(2L)^{3^{r+1}-1}$). Since $K\mapsto4L^2K^3$ is increasing, after $r$ merges $K\le g_r$. So the final total is at most $g_{L-1}$, which is item 2.

*At the end.* Let $U=\bigcup_{j\in J}A_j$, taking one unit representative per ray. Item 1 is the invariant, and item 4 holds because $|J|\le L$.
- Rays in different classes are distinct, because $\phi$ determines $L_\phi$. So the Gram matrix of $U$ has blocks $G_{ij}$, with $G_{ii}=I$ since each $A_i$ is part of an orthonormal basis.
- No merge applies, so $2^{D(\Lambda_i,\Lambda_j)}\ge4L^2K^2$ for all $i\ne j$ in $J$. By Lemma 2 and $\sqrt{|A_i||A_j|}\le K/2$, we get $\|G_{ij}\|\le\frac K2\cdot\frac1{2LK}=\frac1{4L}$.
- By Lemma 3 with $|J|\le L$, every eigenvalue lies within $\frac{L-1}{4L}<\frac14$ of $1$. This is item 3.

*Extent.* Write $v=\sum_{u\in U}c_uu$. Then $\|c\|^2\le\|v\|^2/\lambda_{\min}\le\frac43\|v\|^2$ and $\xi(v)\le\|c\|_1^2\le|U|\,\|c\|^2$, by the definition of extent ([[S2301]]). $\square$

**Corollary (quasi-polynomial regime).** If $3^{L-1}\le\log_2(2k)$, then $|U|\le(2Lk)^{3^{L-1}}\le(2k)^{2\log_2(2k)}=2^{2\log_2^2(2k)}$, using $L\le k$. So the conclusion of HF_qp ([[S44101]]) holds with $A=a=2$ for lists with at most $1+\log_3\log_2(2k)$ distinct Lagrangians.

**Remarks.**
- *The merge is needed.* Let $W\le\mathbb F_2^n$ have dimension $r$. Then $2^{-r/2}\sum_{x\in W}|x\rangle=2^{-(n-r)/2}\sum_{y\in W^\perp}H^{\otimes n}|y\rangle$. So the list $\{|x\rangle:x\in W\}\cup\{H^{\otimes n}|y\rangle:y\in W^\perp\}$, with $L=2$ and $D=n$, is linearly dependent, and is not its own frame. At $r=n/2$ ($n$ even) it has $k=2^{n/2+1}$, so $2^D=k^2/4$. So a no-merge threshold $2^D\ge cK^2$ needs $c>1/4$: the scale $2^D\gtrsim k^2$ of the merge rule is the right one, up to the factor $L^2$.
- *Not block-product.* For $L=2$ with $\Lambda_1$ the $Z$-type and $\Lambda_2$ the $X$-type Lagrangian, each state of the list is a word over $\{0,1\}$ only or over $\{+,-\}$ only. Such lists use the four dependent letters $0,1,+,-$ on a qubit. A mixed word such as $|0{+}\rangle$ has a third Lagrangian, so general product lists over these letters are not covered. Neither [[S44460]] nor S44820 (PR 151, pending) covers this, and [[S44100]] gives only a quasi-polynomial frame. The theorem never uses a product structure: it needs only the number of distinct Lagrangians.
- *Growth in $L$.* The exponent $3^{L-1}$ comes from iterating $K\mapsto K\cdot2^d$ with $2^d<4L^2K^2$. General lists have $L$ up to $k$, where the theorem says nothing.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 Theorem, Corollary and Remarks written (section 01); card S44860.
- 2026-12-03 tried to let $L$ grow by merging all classes of one distance scale at once, with a scale gap chosen by pigeonhole among the at most $L-1$ merge heights. Inside a cluster the cost per element is $2^{(L-1)s_r}$ at scale $s_r$, and the next scale must satisfy $s_{r+1}\ge2(L-1)s_r+2\log_2k+O(\log L)$. This gives exponent about $(2L)^{L-1}$, worse than sequential merging. Stalled.
- 2026-12-03 referee `referees.md#02-referee-s44860`: Correct, no required fixes. Optional fixes 1-5 applied here and in the card's Description. S44860 refereed.
