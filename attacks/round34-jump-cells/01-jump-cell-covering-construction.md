# Route 01 (round 34): the jump 4-cell covering number is at most $n^{\lceil k/4\rceil}$

Answers [[S3568]] in the negative. Pure reasoning; the only computation is exact arithmetic for the constants (Section 4). Written 2026-10-29 by the coordinator (Claude) at Farrokh's request. Card: [[S3569]].

## 1. Setting (from S3568)

Fix $k\ge3$. For integers $T_4\le T_3$ and a family $\mathcal F=(A_1,\dots,A_M)$ of affine flats of $\mathbb F_2^n$ write $A_S=\bigcap_{l\in S}A_l$. A $4$-subset $T$ is a *jump cell* if $\dim A_S>T_3$ for every $3$-subset $S\subset T$ and $A_T\ne\emptyset$ with $\dim A_T\le T_4$. Then $\mathrm{cov}_4(\mathcal F;k)=|\Lambda_k\cap\bigcup_{T\text{ jump}}A_T|$ and $J_k(n,\delta;T_3,T_4)$ is the least $M$ for which some family of $M$ flats has $\mathrm{cov}_4\ge(1-\delta)\binom nk$. S3568 asks whether $J_7(n,\delta;T_3,T_4)\ge n^{7/3+\epsilon}$ for some fixed $\delta\in(0,1)$, $\epsilon>0$ and all thresholds $T_4\le T_3\le C\log_2n$.

## 2. Theorem

Let $k\ge3$, $j=\lceil k/4\rceil$, and
$$q_k=\Pr\big[\max_iY_i\le j\big]=4^{-k}\sum_{\substack{a_1+\dots+a_4=k\\ a_i\le j}}\binom{k}{a_1,a_2,a_3,a_4}>0,\qquad(Y_1,\dots,Y_4)\sim\mathrm{Mult}(k;\tfrac14,\tfrac14,\tfrac14,\tfrac14).$$
Let $n\ge8k(k+1)$, $T_4\ge0$ and $T_3<\lfloor n/4\rfloor$. Then for every $\delta\in(0,1)$
$$J_k(n,\delta;T_3,T_4)\ \le\ 4\Big\lceil\frac{2\ln(1/\delta)}{q_k}\Big\rceil\Big(\frac n4+2\Big)^{j},\qquad J_k(n,0;T_3,T_4)\ \le\ 4\Big\lceil\frac{2\ln\binom nk}{q_k}\Big\rceil\Big(\frac n4+2\Big)^{j},$$
and if $T_4\ge4j$, with $b=\lfloor T_4/(4j)\rfloor$, also $J_k(n,\delta;T_3,T_4)\le4\lceil2\ln(1/\delta)/q_k\rceil\,(n/(4b)+3)^j$.

For $k=7$: $j=2$, $q_7=315/2048$, $2/q_7=4096/315<13.01$, so
$$J_7(n,\delta;T_3,T_4)\le4\lceil13.01\ln(1/\delta)\rceil\Big(\frac n4+2\Big)^2=O\big(n^2\log(1/\delta)\big),\qquad J_7(n,0;T_3,T_4)=O(n^2\log n),$$
for all $n\ge448$ and all $T_3<\lfloor n/4\rfloor$ (in particular all $T_3\le C\log_2n$). Hence the answer to S3568 is **no**, for every $\delta\in(0,1)$ and every $\epsilon>0$; already $\epsilon=-1/3+o(1)$ fails.

## 3. Proof

**Construction.** Fix a balanced partition $\pi=(Q_1,Q_2,Q_3,Q_4)$ of $[n]$ into parts of sizes $\lfloor n/4\rfloor$ or $\lceil n/4\rceil$. For $i\in[4]$ and $x\subseteq Q_i$ with $|x|\le j$ let
$$A^\pi_{i,x}=\{y\in\mathbb F_2^n:\ y_c=[c\in x]\ \text{for all }c\in Q_i\},$$
the affine coordinate subcube that fixes the quarter $Q_i$ to the pattern $x$ and leaves the other three quarters free; $\dim A^\pi_{i,x}=n-|Q_i|\ge\lfloor3n/4\rfloor$. Let $\mathcal F_\pi=\{A^\pi_{i,x}\}$. Since $D_j(m)=\sum_{a\le j}\binom ma\le(m+1)^j$, $|\mathcal F_\pi|=\sum_iD_j(|Q_i|)\le4(\lceil n/4\rceil+1)^j\le4(n/4+2)^j$.

**Claim 1 (one flat per quarter is a jump cell).** Let $x_i\subseteq Q_i$, $|x_i|\le j$, and $T=\{A^\pi_{1,x_1},\dots,A^\pi_{4,x_4}\}$. The four flats fix the four disjoint coordinate sets $Q_1,\dots,Q_4$, so $A_T=\{1_{x_1\cup x_2\cup x_3\cup x_4}\}$ is a single point ($\dim A_T=0\le T_4$), and for $S=T\setminus\{A^\pi_{i,x_i}\}$ the flat $A_S$ fixes the three quarters other than $Q_i$ and leaves $Q_i$ free: $\dim A_S=|Q_i|\ge\lfloor n/4\rfloor>T_3$. $\square$

**Claim 2 (coverage of one partition).** If $X\in\binom{[n]}k$ has $|X\cap Q_i|\le j$ for all $i$, then $1_X$ is the core of the cell of Claim 1 with $x_i=X\cap Q_i$. Hence $\mathrm{cov}_4(\mathcal F_\pi;k)\ge\#\{X:|X\cap Q_i|\le j\ \forall i\}$. $\square$

**Claim 3 (probability).** For a uniformly random $X\in\binom{[n]}k$ and the fixed balanced partition,
$$P_{n,k}:=\Pr\big[|X\cap Q_i|\le j\ \forall i\big]\ \ge\ q_k\Big(1-\frac{4k(k+1)}n\Big).$$
Proof. $P_{n,k}=\sum_a\prod_i\binom{|Q_i|}{a_i}\big/\binom nk$ over $a=(a_1,\dots,a_4)$ with $a_i\le j$, $\sum a_i=k$. With $m_i=|Q_i|\ge n/4-1$ we have $\binom{m_i}{a_i}\ge(m_i-a_i)^{a_i}/a_i!\ge(n/4-1-a_i)^{a_i}/a_i!$ and $\binom nk\le n^k/k!$, so the term for $a$ is at least
$$\frac{k!}{\prod_ia_i!}\,4^{-k}\prod_i\Big(1-\frac{4(1+a_i)}n\Big)^{a_i}\ \ge\ \binom{k}{a}4^{-k}\Big(1-\frac{4(k+1)}n\Big)^{k}\ \ge\ \binom ka4^{-k}\Big(1-\frac{4k(k+1)}n\Big),$$
by $a_i\le k$, $\sum_ia_i=k$ and Bernoulli's inequality (valid as $4(k+1)\le n$). Summing over $a$ gives the claim. In particular $P_{n,k}\ge q_k/2$ for $n\ge8k(k+1)$. $\square$

**Claim 4 (several partitions).** Let $\pi^{(1)},\dots,\pi^{(p)}$ be independent uniformly random balanced partitions and $\mathcal F=\bigcup_t\mathcal F_{\pi^{(t)}}$, so $|\mathcal F|\le4p(n/4+2)^j$. A jump cell of some $\mathcal F_{\pi^{(t)}}$ is a jump cell of $\mathcal F$, because the definition involves only the four flats of the cell. Fix $X\in\binom{[n]}k$. By symmetry, the law of $(|X\cap Q^{(t)}_i|)_i$ for a random balanced partition and fixed $X$ equals the law for a fixed partition and random $X$, so by Claims 2 and 3 each event "$X$ is covered through $\pi^{(t)}$" has probability $\ge q_k/2$, and these events are independent over $t$. Hence $\Pr[1_X\notin\bigcup_{T\text{ jump}}A_T]\le(1-q_k/2)^p\le e^{-pq_k/2}$, and $\mathbb E\,|\Lambda_k\setminus\bigcup_{T\text{ jump}}A_T|\le e^{-pq_k/2}\binom nk$; some choice of the $p$ partitions attains at most the expectation. With $p=\lceil2\ln(1/\delta)/q_k\rceil$ the uncovered fraction is $\le\delta$; with $p=\lceil2\ln\binom nk/q_k\rceil$ it is $<1/\binom nk\cdot\binom nk=1$, hence $0$. $\square$

This proves the first two bounds. **Refinement for $T_4\ge4j$.** Let $b=\lfloor T_4/(4j)\rfloor\ge1$ and partition each $Q_i$ into at most $\lceil|Q_i|/b\rceil\le n/(4b)+2$ blocks of size $\le b$. For each union $R$ of at most $j$ blocks of $Q_i$ take $A^\pi_{i,R}=\{y:\ y_c=0\ \forall c\in Q_i\setminus R\}$. One flat per quarter gives $A_T=\mathbb F_2^{R_1\cup\dots\cup R_4}$ (nonempty, $\dim\le4jb\le T_4$) and triples of dimension $\ge\lfloor n/4\rfloor>T_3$; the core contains $1_X$ for every $X$ with $X\cap Q_i\subseteq R_i$, and every $X$ with $|X\cap Q_i|\le j$ for all $i$ is of this form (choose $R_i$ as the union of the at most $j$ blocks that $X\cap Q_i$ meets). The number of flats per quarter is $D_j(\#\text{blocks})\le(n/(4b)+3)^j$, and Claims 3 and 4 apply unchanged. $\square$

## 4. Constants and a sanity check

$q_4=3/32$, $q_5=75/128$, $q_7=315/2048\approx0.1538$, $q_8=315/8192$, $q_9=3045/8192$. For $k=7$ the exact one-partition probabilities are $P_{16,7}=0.3021$, $P_{28,7}=0.2190$, $P_{100,7}=0.1687$, $P_{448,7}=0.1569$, $P_{1000,7}=0.1552$, $P_{10000,7}=0.1539$ (exact rational arithmetic from the formula in Claim 3); they decrease to $q_7$ from above, so Claim 3 is far from tight and $p=\lceil\ln(1/\delta)/\ln(1/(1-P_{n,7}))\rceil$ partitions suffice in practice ($p=5$ for $\delta=1/2$ at $n=100$). On the $16$-qubit instance (quarters of size $4$, $T_3=3$, $T_4=0$) the family has $44$ flats; all $11^4=14641$ one-per-quarter cells satisfy the jump conditions by direct rank computation, and their cores are exactly the $3456$ weight-$7$ points with at most two points per quarter, out of $\binom{16}7=11440$. These checks were run in a throwaway script and are reproducible from the formulas above; no files are kept.

## 5. Lower bound and tightness

Every jump core has dimension $\le T_4$ and so at most $D_k(T_4)$ layer points ([[S0065]]), and there are at most $\binom M4$ cells, so $J_k(n,\delta;T_3,T_4)\ge\big(24(1-\delta)\binom nk/D_k(T_4)\big)^{1/4}=n^{k/4-o(1)}$ whenever $T_4=O(\log n)$. Thus the exponent of $J_k$ lies in $[k/4,\lceil k/4\rceil]$ for every fixed $\delta$, and the theorem is tight up to the constant and the logarithm when $4\mid k$. For $k=7$ the exponent is in $[7/4,2]$; closing this gap is not needed for the program, since both ends are below $7/3$.

## 6. Consequences for the $k=7$ route

1. [[S3568]] is answered: $J_7(n,\delta)=O(n^2\log(1/\delta))$ and $J_7(n,0)=O(n^2\log n)$, far below $n^{7/3}$. The description of S3568 estimated $J_7(n,0)=n^{7-o(1)}$ in the subcube model; that estimate used a single partition. With $O(\log n)$ random partitions the same subcubes cover everything.
2. The jump-cell residual of [[S3271]] (its item 2) cannot be bounded by any argument that sees only the supports of the deep hubs: $O(n^2\log n)$ coordinate subcubes of dimension about $3n/4$, each fixing one quarter of the coordinates to a pattern of weight at most $2$, form jump cells (with every triple of dimension about $n/4$ and every core a single point) whose cores exhaust $\Lambda_7$. Any proof of [[S3273]] or [[S3103]] must therefore charge the fourth piece arithmetically (coefficients, valuation shells, or the web condition), as the leader-pair absorption [[S3106]] does, or must show that such families cannot be the deep-hub supports of an exact decomposition with $M\le n^{7/3}/\mathrm{polylog}$. The flats of the construction have free cones of size about $3n/4$ and protrude into $2^{3n/4}$ outside-layer points each, so the protrusion and Kraft rules ([[S2240]]) are the natural place for that arithmetic; counting layer points in cells is not.
3. The same construction with $j=\lceil k/4\rceil$ gives $J_k(n,\delta)=O_{k,\delta}(n^{\lceil k/4\rceil})$ for every $k\ge3$, which is below the $n^{k/3+\epsilon}$ that the fixed-$k$ slicing route needs ([[S3102]], [[S3104]], [[S3105]]) for every $k\ge4$. So the obstruction is not special to $k=7$.
