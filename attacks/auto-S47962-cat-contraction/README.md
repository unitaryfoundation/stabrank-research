# A smaller exact upper bound from a magic cat decomposition

**Proposed proof, 15–16 December 2026.** **$c_T<0.394553642332$ and $c_{\rm sym}<0.39513629$** follow from the two identities in Section 1 and Sections 8–25 and 27–38, including the [common price argument](PRICES.md), the [product of two savings](QUADRATIC.md), the [two projections](OPEN.md), the [prefix corrections](PREFIX.md), the [change of control coefficients](BALANCE.md), the [44 masks](MASKS23.md), the [choice of correction on each word](CROSS.md), the [grouping at the last site](LAST.md), the [second count of surviving words](OFFSETS.md), the [factorization of the remaining grids](BOTH.md), the [grouping of corrections with a common direction](CONTROLS.md) and the [general directions and exact overlap count](MIXED_MASKS.md). Sections 16.1 and 19.1 prove **$c_F\le(\log_2 3945)/32<0.37330655$** for the face state independently. For the short proof of $c_{\rm sym}<0.3957$, read just Section 13.1 and Sections 15.1–15.4. Section 9 already gives $c_T<0.394965$ without a search. Section 12 gives $c_T<0.3946513$ with a single table and no use of masks or symmetric-state bounds.

The construction uses the six-qubit decomposition of [Qassim, Pashayan and Gosset](https://arxiv.org/abs/2106.07740) (QPG). It saves 682,417,152 terms out of $3^{27}$ in their expansion of the magic cat on 110 qubits. In particular,
~~~math
\begin{aligned}
 &\chi(\mathrm{cat}_{110})\le 7\,624\,915\,067\,835,\\[2pt]
 &c_T\le\frac{\log_2(7\,624\,915\,067\,835)}{108}
 =0.39623942968939\ldots <\frac{\log_2 3}{4}.
\end{aligned}
~~~
Here $c_T$ is the exact complex stabilizer rank exponent of $T^{\otimes n}$. This argument uses only stabilizer operations, a quadratic phase identity on five bits, and a binomial count.

The point of the construction is that one summand of $\mathrm{cat}_{22}$ ties all 22 input bits together. On that summand, the expansion on the other 110 bits is a sum of two tensor powers distinguished by one bit. We subtract a different product on each value of that bit. They cancel the same words and preserve the relative phase between the two coefficients of every surviving word.

## 1. The tree of contractions

We ignore nonzero overall scalars. Put $\zeta=e^{i\pi/4}$, $T=|0\rangle+\zeta|1\rangle$ and write
~~~math
 C_s=\sum_{|x|\ {\rm even}}\zeta^{|x|}|x\rangle
~~~
for the magic cat (S0002). A contraction between one qubit of $C_s$ and one of $C_t$ with $\langle00|-i\langle11|$ gives $C_{s+t-2}$. Indeed the remaining bits on the two sides must have the same parity $z$. This uniquely fixes the contracted bits and their extra phase cancels since $(-i)^z\zeta^{2z}=1$. The bra is proportional to a stabilizer bra. It takes a product of stabilizer states to a scaled stabilizer or zero.

Use the following unnormalized version of QPG's three terms (S0007):
~~~math
 C_6=2A+\alpha B+\bar\alpha K,\qquad \alpha=(-1+i)/2 ,
~~~
where
~~~math
 A=|0^6\rangle-i|1^6\rangle,\qquad
 B=\sum_{|x|\ {\rm even}}|x\rangle,\qquad
 K=\sum_{|x|\ {\rm even}}(-1)^{|x|/2}|x\rangle .
~~~
The identity follows at weights $0,2,4,6$. All three states are stabilizers. For $K$ use $\binom{|x|}2\equiv |x|/2\pmod2$ on even strings.

Contract five $C_6$ states along a path to get $C_{22}$. In its $3^5$-term expansion, choosing $`A`$ at all five vertices gives, up to the coefficient $2^5$,
~~~math
 |0^{22}\rangle+\lambda|1^{22}\rangle,\qquad
 \lambda=(-i)^{5+4}=-i .
~~~
Each of the four edges enforces equality and contributes $-i$ on ones. Attach a fresh $C_6$ to each of the 22 remaining bits using the same bra. The resulting state is $C_{110}$. The $3^5-1$ other path terms cost at most $(3^5-1)3^{22}$ stabilizers altogether. We now handle the all-$`A`$ term.

## 2. The two slices

For a leaf attached to a bit $z$, the five output bits $y$ have parity $z$, with amplitude $\zeta^{|y|-z}$. Write $y=x+z1^5$ over $\mathbb F_2$, so $x$ is in the even subspace $V\subseteq\mathbb F_2^5$. Define the vector $g$ on $V$ by $g(x)=i^{|x|/2}$. The amplitude is $g(x)$ for $z=0$, and $-\overline{g(x)}$ for $z=1$. There are 22 leaves, so the minus signs cancel. It suffices to decompose
~~~math
 |0\rangle g^{\otimes22}+\lambda |1\rangle\bar g^{\otimes22}. \tag{1}
~~~
The output map $|z\rangle|x_1,\ldots,x_{22}\rangle\mapsto|x_1+z1^5,\ldots,x_{22}+z1^5\rangle$ on this subspace is a stabilizer isometry. Apply CNOTs from $z$ to all data bits. Then XOR the parity of the first output into $z$ to reset it to zero. Discard this fixed qubit.

Consider three real unnormalized stabilizers on $V$, extended by zero elsewhere:
~~~math
 s_0(x)=[x=0],\qquad s_1(x)=1,\qquad s_2(x)=(-1)^{q(x)},\qquad
 q(x)=\sum_{i<j}x_i x_j .
~~~
For $a=(2,\alpha,\bar\alpha)$ we have $g=\sum_{j=0}^2 a_j s_j$ by the values at weights $0,2,4$. Put $d_j=\bar a_j/a_j$, so $d=(1,i,-i)$. For a word $`t\in\{0,1,2\}^{22}`$ write $s_t=\bigotimes_i s_{t_i}$, $a_t=\prod_i a_{t_i}$ and $d_t=\prod_i d_{t_i}$. Thus (1) expands as
~~~math
 \sum_t a_t (|0\rangle+\lambda d_t |1\rangle)s_t . \tag{2}
~~~
Every summand uses one stabilizer because $\lambda d_t$ is a fourth root of unity.

## 3. A second expansion with the same relative phases

For a coefficient triple $v$ put $L(v)=\sum_j v_j s_j$. Write $b=(4,-1,-1)$ and use coordinatewise products and quotients. The key identity is
~~~math
 L(b)(x)=(-1)^{r(x)}+(-1)^{r(x)+q(x)},\qquad
 r(x)=x_1x_2+x_2x_3+x_3x_4+x_4x_5+x_5x_1 . \tag{3}
~~~
Indeed both sides are 2 at zero and vanish at weight two. At weight four the four occupied vertices induce a three-edge path in the five-cycle, so both sides equal $-2$. The right side uses two stabilizers on $V$.

Define
~~~math
 \begin{aligned}
 P_0&=L(b)^{\otimes11}\otimes L(b/d)^{\otimes11},\\[2pt]
 P_1&=L(bd)^{\otimes11}\otimes L(b)^{\otimes11}.
 \end{aligned}
~~~
Each costs at most $2^{11}3^{11}=6^{11}$ terms, using (3) on one half and the three original stabilizers on the other. On expanding in the original $s_t$, the coefficient $h_t$ of $P_0$ is nonzero and the coefficient of $P_1$ is $d_t h_t$. This follows coordinate by coordinate, since both $b\mapsto bd$ and $b/d\mapsto b$ multiply the coefficient indexed by $j$ by $d_j$.

Consequently for any complex $\mu$ we can rewrite (2) exactly as
~~~math
 \mu\bigl(|0\rangle P_0+\lambda |1\rangle P_1\bigr)
 +\sum_t(a_t-\mu h_t)(|0\rangle+\lambda d_t |1\rangle)s_t . \tag{4}
~~~
The two terms inside the first parentheses may be decomposed separately. In the sum, the entire scalar $a_t-\mu h_t$ sits outside the one-qubit stabilizer. This placement is essential. Simply subtracting the same tensor from the two slices could spoil the fourth-root ratio of a surviving word.

## 4. Counting the zeros

On the first eleven coordinates the three possibilities for $2a_j/b_j$ are $1,1-i,1+i$. On the last eleven the ratios $2a_j/(b_j/d_j)$ give the same list with the last two entries interchanged. Thus the multiset of the $2^{22}a_t/h_t$ consists of all length-22 products from $`\{1,1-i,1+i\}`$, with multiplicities.

Choose $\mu=2^{-22}\cdot128(1-i)$. A matching product has exactly 15 non-unit choices by absolute value. If $j$ of them equal $1+i$, its argument is $(2j-15)\pi/4$, so $j\equiv3\bmod4$. Hence the number of zeros in (4) is
~~~math
 N=\binom{22}{15}\left[\binom{15}3+\binom{15}7+\binom{15}{11}+\binom{15}{15}\right]
 =1\,408\,011\,264 .
~~~
The first part of (4) costs at most $`2\cdot6^{11}=725\,594\,112`$. Adding the other path terms gives
~~~math
\begin{aligned}
 \chi(C_{110})&\le (3^5-1)3^{22}+(3^{22}-N)+2\cdot6^{11}\\[2pt]
 &=3^{27}-682\,417\,152
 =7\,624\,915\,067\,835 .
\end{aligned}
~~~

## 5. From one cat to the exponent

For every $n\ge1$, contracting the last qubit of $T^{\otimes n}$ and one qubit of $C_{110}$ with the same bra gives $T^{\otimes(n+108)}$. The cat's other 109 bits fix the contracted value $z$ by parity, and $(-i)^z\zeta^{2z}=1$ again. Thus
~~~math
 \chi(T^{\otimes(n+108)})\le 7\,624\,915\,067\,835\ \chi(T^{\otimes n}).
~~~
Iterate on each residue class modulo 108. Since $`7\,624\,915\,067\,835<3^{27}`$, the exponent is strictly below $\log_2(3)/4$ without any decimal comparison.

## 6. A stronger bound from five copies

We can make the saving larger by handling several copies of the same term together. We will prove
~~~math
 \boxed{\displaystyle c_T\le
 \frac{\log_2(1458+(191\,163\,085\,434\,553)^{1/5})}{28}
 =0.39598693759285\ldots < 0.396.}
~~~
Only the identities in Sections 1–3 are needed from the first argument.

Take **one** $C_6$ in the center and attach six fresh $C_6$ leaves to get $C_{30}$. Expanding only the center gives three branches. The $B$ and $K$ branches cost at most $2\cdot3^6=1458$ terms together. By Section 2 the $`A`$ branch, up to a scalar and a Clifford isometry, is
~~~math
 F=|0\rangle g^{\otimes6}-i|1\rangle\bar g^{\otimes6}.
~~~
We claim $`\chi(F^{\otimes5})\le H=191\,163\,085\,434\,553`$. The following two steps give the saving.

### 6.1 Cancel three classes of words at once

There are 30 leaf positions in five groups of six. Use $a,b,d,s_j$ from Sections 2–3. For a word $t$ of length 30 put
~~~math
 D_z(t)=\prod_{j=1}^5 \prod_{p\text{ in group }j} d_{t_p}^{z_j},\qquad
 R_t=\sum_{z\in\{0,1\}^5}(-i)^{|z|}D_z(t)|z\rangle .
~~~
Here $R_t$ is a product of five one-qubit stabilizers and $F^{\otimes5}=\sum_t a_t R_t\otimes s_t$. Let $d_t=D_{1^5}(t)$. In **each** group take coefficients $b$ on the first three positions and $b/d$ on the last three. Let $h_t$ be their product on $t$. Set
~~~math
 \mu=2^{-21}(1+i),\qquad
 f_t=\mu h_t+\bar\mu\,\bar h_t/d_t,\qquad
 Y=\sum_t f_t R_t\otimes s_t .
~~~
Then
~~~math
 F^{\otimes5}=Y+\sum_t(a_t-f_t)R_t\otimes s_t. \tag{5}
~~~
We count the vanishing coefficients before bounding the cost of $Y$.

Let $Z=a_t/h_t$. Since $d_t=\bar a_t/a_t$, equality $a_t=f_t$ means
~~~math
 1=\frac{\mu}{Z}+\frac{\bar\mu}{\bar Z}.
~~~
As in Section 4, $2^{30} Z$ is a product of 30 choices from $1,1+i,1-i$, with every ordered choice occurring once. Write $p$ for the number of non-unit choices and $j$ for the number of $1+i$ choices. Put $D=2j-p\bmod 8$. Thus $Z=2^{p/2-30}\zeta^D$. Substitution shows that cancellation is equivalent to
~~~math
 2^{p/2-10}=\cos(D\pi/4)+\sin(D\pi/4).
~~~
The only possible pairs $(p,D)$ are $(20,0),(20,2),(21,1)$. Together they cancel
~~~math
 N=\sum_{(p,D)}\binom{30}p\sum_{\substack{0\le j\le p\\2j-p\equiv D\bmod 8}}\binom pj
 =23\,276\,016\,192\,000
~~~
words. The second term in (5) therefore costs at most $3^{30}-N$.

### 6.2 Pair the two corrections on complementary bit strings

For a fixed $z$ write $P_z=\sum_t h_t D_z(t)s_t$. With $\bar z=1^5-z$ for the complementary bit string, the equality $\overline{D_{\bar z}(t)}=D_z(t)/d_t$ gives
~~~math
 Y=\sum_z\left(
 \mu(-i)^{|z|}|z\rangle P_z+
 \bar\mu(-i)^{|\bar z|}|\bar z\rangle \overline{P_z}
 \right). \tag{6}
~~~
This is a sum over all 32 choices of $z$. The second term in each pair comes from the second summand of $f_t$ after changing the index from $z$ to $\bar z$.

We will use decompositions of $P_z$ into **real** stabilizers with coefficients $c$ satisfying $`\bar c/c\in\{1,i,-1,-i\}`$ for each nonzero $c$. Such a term and its conjugate cost just one stabilizer in (6). Indeed the relative phase on $|z\rangle,|\bar z\rangle$ is
~~~math
 \frac{\bar\mu}{\mu}(-i)^{|\bar z|-|z|}\frac{\bar c}{c},
~~~
a fourth root of unity. Two distinct bit strings with equal magnitudes and such a phase give a stabilizer by CNOTs, translations and a phase gate.

In each group, three factors of $P_z$ equal $L(b)$ and the other three equal either $L(bd)$ or $L(b/d)$. Section 3 handles the fifteen $L(b)$ factors with $2^{15}$ real terms. For the other fifteen we give an explicit bound of $`8\,151\,979`$ terms with the required phases.

### 6.3 A fifteen-factor calculation

Split the fifteen positions into seven and eight in any fixed order. After taking out the real factors $b_{t_p}$, each letter contributes one of $1,i,-i$, all three exactly once in some order. If their products in the two groups are $i^r$ and $i^s$, respectively, with $`r,s\in\{0,1,2,3\}`$, write
~~~math
 i^{r+s}=u_r+v_s+e_{rs},\qquad
 u=(-1,i,-1,-i),\quad v=(0,1+i,0,1-i).
~~~
By subtraction,
~~~math
 (e_{rs})=
 \begin{pmatrix}
 2&0&0&0\\[2pt]
 0&-2-2i&-2i&0\\[2pt]
 0&-2i&2&2i\\[2pt]
 0&0&2i&-2+2i
 \end{pmatrix}.
~~~
All nonzero entries of $u,v,e$ are real, imaginary, or on a diagonal of the complex plane. They have the required ratio to their conjugate. The numbers of words giving each product in the two groups are
~~~math
 M=(547,547,546,547),\qquad Q=(1641,1640,1640,1640),
~~~
by convolution modulo four of the exponents $0,1,3$.

* For $u_r$, enumerate the first seven letters. Sum the other eight using $L(b)^{\otimes8}$, at cost $`3^7 2^8=559\,872`$.
* For $v_s$, enumerate the last eight letters where $s=1$ or $3$. This costs $`(Q_1+Q_3)2^7=419\,840`$.
* For $e_{rs}$, enumerate the individual words with nonzero entry. This costs $`\sum_{e_{rs}\ne0} M_r Q_s=7\,172\,267`$.

All omitted coefficients $b_{t_p}$ are real, as are the two terms of (3). The total is $`8\,151\,979`$. Equations (5) and (6) now give
~~~math
 \chi(F^{\otimes5})\le 3^{30}-N+2^5\,2^{15}\cdot8\,151\,979
 = 191\,163\,085\,434\,553=H . \tag{7}
~~~

### 6.4 Passing to the exponent

Expand $C_{30}^{\otimes n}$ by the choice of the central term in each copy. If the $`A`$ branch occurs $j$ times, handle it in groups of five by (7). Use the original $3^6$ terms for each of at most four remaining $`A`$ branches. Summing over the other two branches gives
~~~math
 \chi(C_{30}^{\otimes n})\le
 (3^6)^4\sum_{j=0}^n\binom nj1458^{n-j} H^{j/5}
 =(3^6)^4(1458+H^{1/5})^n .
~~~
One may contract these $n$ cats successively into one copy of $T$ as in Section 5. Even if a stabilizer in the joint decomposition is entangled across copies, all the contractions together take a stabilizer to a scaled stabilizer or zero. Hence $\chi(T^{\otimes(28n+1)})\le 2\chi(C_{30}^{\otimes n})$. Monotonicity by restriction of the extra bits to zero covers the other lengths. Taking the limit gives the claimed upper exponent. For a short rational comparison use
~~~math
 2^5 H < 1437^5,\qquad
 4353^{125}<2^{1511}.
~~~
These imply $1458+H^{1/5}<4353/2<2^{1386/125}=2^{28\cdot0.396}$.

## 7. A path of centers

In Section 6, one center controlled six leaves. A chain of centers allows long runs of the same summand to share a single bit. A run of two centers and a run of three centers also admit a cheaper joint expansion. The bound will be
~~~math
 c_T\le\frac{\log_2(3^5\lambda)}{20}
 =0.39595983588152\ldots,\qquad \lambda=\frac{996115}{10^6}. \tag{8}
~~~

### 7.1 Groups of different sizes

Write $F_m=|0\rangle g^{\otimes m}-i|1\rangle\bar g^{\otimes m}$. Changing the relative phase $-i$ to any fourth root is a Clifford operation. Consider $n$ groups with even sizes $m_1,\ldots,m_n$ and $k=\sum m_j$. Use the same $R_t,D_z(t),h_t$ as in Section 6, with $n$ bits and $k$ letters. In each group use $b$ on the first half and $b/d$ on the second half. Again $2^k Z=2^k a_t/h_t$ runs through products of $k$ factors in $`\{1,1+i,1-i\}`$. Equations (5) and (6) apply unchanged.

Let $p$ be even. We use two choices for $\mu$, specified by the second column. Write $2^k Z=2^{h/2}\zeta^D$.

| choice | $2^k\mu$ | cancelled pairs $(h,D)$ |
|---|---|---|
| diagonal | $2^{p/2-1}(1+i)$ | $(p,0),(p,2),(p+1,1)$ |
| real | $2^{p/2-1}$ | $(p,0),(p-1,1),(p-1,7)$ |

Indeed cancellation requires $2^{(h-p)/2}=\cos(D\pi/4)+e\sin(D\pi/4)$ with $e=1,0$, respectively. For either row put
~~~math
 N=\sum_{(h,D)}\binom{k}{h}\sum_{\substack{0\le j\le h\\2j-h\equiv D\bmod8}}\binom hj.
~~~

To improve Section 6.3, observe that $u_r=-1+v_r$. Thus
~~~math
 i^{r+s}=-1+v_r+v_s+e_{rs}.
~~~
On two halves of size $a$ with histogram $M$ on each half, the cost is at most
~~~math
 R_{2a}=2^{2a}+2(M_1+M_3)2^a+
 \sum_{e_{rs}\ne0}M_rM_s .
~~~
The constant term uses (3) everywhere. In the two $v$ terms enumerate only odd classes on one half and use (3) on the other. The residual table is unchanged. The coefficients still satisfy the fourth-root condition. This gives
~~~math
 R_8=4777,\qquad R_{10}=38235,\qquad R_{12}=316045,\qquad R_{36}=316045^3,
~~~
where the last entry takes three products of the twelve-factor construction. The same bounds hold for mixtures of $L(bd)$ and $L(b/d)$ since their multipliers have identical histograms. Section 6.2 now gives
~~~math
 \chi\left(\bigotimes_{i=1}^n F_{m_i}\right)
 \le 3^k-N+2^{n+k/2}R_{k/2}. \tag{9}
~~~

### 7.2 Run costs

Join $M$ copies of $C_6$ in a path. Attach four additional $C_6$ leaves to each center, leaving the two ends of the path open. This is $C_{20M+2}$ by Section 1. Expand just the $M$ centers into $A,B,K$.

Consider a maximal run of $j$ consecutive $`A`$ terms. The internal contractions require all $j$ bits to agree on $z$. The relative phase from the centers and the $j-1$ path joins is $(-i)^{2j-1}$. Each of the $4j$ leaves has the two slices from Section 2, with an even number of minus signs in total. **Before** connecting either end of the run to its neighbors, its tensor is thus a Clifford image of $F_{4j}$ up to scale. Keep the bit for one end leg, copy it to a fresh zero qubit for the other, add it to the five bits of each leaf and adjust its phase. This also applies at an open end of the path. A center of type $B$ or $K$ with four leaves costs at most $3^4$ for that choice. All later joins are stabilizer contractions.

Measure cost relative to $3^k$ on $k$ leaves. The following rational factors $a_j$ upper-bound the cost per run when batching $n$ runs of length $j$. Specifically the right side of (9) divided by $3^k$ is at most $a_j^n$.

| $j$ | $n$ | $k=4jn$ | $p$ | choice | $a_j$ |
|---:|---:|---:|---:|---|---:|
| 1 | 18 | 72 | 48 | diagonal | 0.99722729 |
| 2 | 3 | 24 | 16 | diagonal | 0.96929755 |
| 3 | 2 | 24 | 16 | diagonal | 0.94464679 |
| 4 | 1 | 16 | 12 | real | 0.90501707 |
| 5 | 1 | 20 | 14 | real | 0.88372682 |
| 6 | 1 | 24 | 16 | diagonal | 0.88319051 |

For $j=7$ use $a_7=a_3a_4$, and for every $j\ge8$ use $a_j=a_4^2$. To split a run, prepare the groups separately and project their bits onto equality with CNOTs and zero postselection. A phase gate fixes the relative phase. Additional leaves beyond 32 use three terms each as in (2). For $j=7$ keep the group of size 12 in a separate batch from the original length-three runs.

Finally, one length-two run and one length-three run together have $n=2,k=20$. Take $p=14$ and the real choice in (9). Their relative cost is at most
~~~math
 a_2a_3\beta,\qquad \beta=0.98966930 .
~~~
For a given center expansion with $N_j$ runs of length $j$, pair as many of the two kinds as possible. Use the table on what remains. Unfilled batches cost only a constant factor $C$ independent of $M$, since they have bounded total size and can use (2). The cost of this expansion is bounded by
~~~math
 C\,3^{4M}\left(\prod_{j\ge1}a_j^{N_j}\right)
 \beta^{\min(N_2,N_3)} . \tag{10}
~~~
A batch can involve distant parts of the path. This is allowed because we perform all joins between the chosen runs and the rest of the path after decomposing their joint tensor.

### 7.3 Summing all paths

For $t=2,3$ let $w_0=1$ and $w_j=a_j\beta^{[j=t]}$ for $j\ge1$. Write $Z_M^{(t)}$ for the mean of $\prod_j w_j^{N_j}$ over uniform words of length $M$ on $`\{A,B,K\}`$. Since $\beta^{\min(N_2,N_3)}$ is the larger of the two powers, summing (10) gives
~~~math
 \chi(C_{20M+2})\le C\,3^{5M}\bigl(Z_M^{(2)}+Z_M^{(3)}\bigr).
~~~
Condition on the first non-$`A`$ letter or the absence of such a letter. For each $t$, suppressing the superscript,
~~~math
 Z_M=3^{-M}w_M+\sum_{j=0}^{M-1}2\cdot3^{-j-1}w_j Z_{M-j-1},\qquad Z_0=1 .
~~~
Set $z=1/(3\lambda)$. For both choices, the verifier checks the strict rational inequality
~~~math
 S_t=2\left(\sum_{j=0}^{7} w_j z^{j+1}+
 \frac{a_4^2 z^9}{1-z}\right)<1 .
~~~
Induction gives $Z_M\le \lambda^M/(1-S_t)$ because $z^Mw_M\le1$. Thus the entire cat costs $O((3^5\lambda)^M)$. Joining it to a $T$ produces $T^{\otimes(20M+1)}$. The same restriction argument as before proves (8). Finally $(3^5\lambda)^{1250}<2^{9899}$ verifies the strict bound $c_T<0.39596$ using integers.

## 8. An alternating path

This proof is independent of Sections 2–7. Use just the notation $A,B,K$, the triple $a=(2,\alpha,\bar\alpha)$ and the contraction from Section 1. On a path of $k=38$ six-qubit cats it gives
~~~math
 \chi(C_{154})\le 1\,256\,131\,143\,487\,044\,953 =: R,\qquad
 c_T\le\frac{\log_2 R}{152}=0.39555061053504\ldots <0.395551. \tag{11}
~~~

### 8.1. A term that fixes four bits

Define the antilinear map $Jv=-iX^{\otimes6}\bar v$, with conjugation in the computational basis. It sends $A,B,K$ to $A,-iB,iK$ respectively, so it fixes each of $2A,\alpha B,\bar\alpha K$. Put
~~~math
 H_+=4A-B-K,\qquad H_-=JH_+=4A+iB-iK .
~~~
Choose the first two bits for the edges of the path. Let $U$ be the diagonal Clifford with entries $(-1)^{ef+e+f}$, where $e,f$ are the last two bits. Then
~~~math
 H_+=UB+UK-4|1111\rangle(|00\rangle+i|11\rangle). \tag{12}
~~~
At weight zero both sides are 2. At weight four the first two terms on the right sum to $-2$, except at $111100$ where $2-4=-2$. At weight six only the last term contributes and gives $-4i$. Both sides vanish elsewhere. Each term is proportional to a stabilizer.

The last term fixes both edge bits to one. Its image under $J$ fixes them to zero. When the $H$ signs alternate along the path, the contraction kills every word with two consecutive last terms. The count $P_k$ of remaining words has
~~~math
 P_0=1,\quad P_1=3,\qquad P_k=2P_{k-1}+2P_{k-2}\quad(k\ge2).
~~~
A word either ends with an ordinary term or ends with an ordinary term followed by the last term.

### 8.2. Pairing the two orientations

Let $H=H_+\otimes H_-\otimes H_+\otimes\cdots$ with $k$ factors and $J_kv=(-i)^k X^{\otimes6k}\bar v$. For $\mu=2^{-26}$, contract the correction
~~~math
 Y=\mu H+\mu J_kH
~~~
along the path. It costs at most $P_k$ stabilizers. To see this, expand $H$ by (12) and its $J$ image. Pair each product term $v$ with $J_kv$ **before** contraction. A product with consecutive last terms dies in both orientations.

For every other product, $v+J_kv$ is a scaled stabilizer or zero. In (12) conjugation fixes the first two terms and acts by a $Z$ on the last bit of the third. On their $J$ images the same statement holds up to a fourth root of unity. Hence $J_kv=\gamma P v$ for a Pauli $P$ and a fourth root $\gamma$. Prepare $|0\rangle+\gamma|1\rangle$, apply controlled $P$ to $v$ and postselect the control on $|+\rangle$. These are stabilizer operations. The path contraction preserves the bound.

### 8.3. Which coefficients vanish?

Compare $C_6^{\otimes k}$ and $Y$ before contraction in the product expansion on $A,B,K$. For a word $t$ let $a_t$ be its coefficient in the former and $h_t$ its coefficient in $H$. Since $J$ fixes each weighted term in $C_6$, the residual coefficient divided by $a_t$ is
~~~math
 1-2\operatorname{Re}\left(\mu\,h_t/a_t\right).
~~~
The three one-site values of twice the coefficient ratio $a_j/h_j$ are $1,1+i,1-i$ in some order for either orientation. Let $h$ count the nonunit choices and $j$ count $1+i$ among them. Then
~~~math
 \frac{a_t}{h_t}=2^{h/2-k}\zeta^{2j-h}.
~~~
The zero condition is $2^{(26-h)/2}\cos(\pi(2j-h)/4)=1$. The allowed pairs $(h,2j-h\bmod8)$ are $(26,0),(25,1),(25,7)$. This removes
~~~math
 N=\sum_{(h,d)}\binom{38}{h}\sum_{\substack{0\le j\le h\\2j-h\equiv d\bmod8}}
 \binom hj=136\,304\,955\,572\,502\,528
~~~
terms. The estimate needs no independence of the contracted vectors, since every remaining product word costs at most one stabilizer.

The correction adds $`P_{38}=41\,584\,381\,386\,555\,392`$ terms. Thus $R=3^{38}-N+P_{38}$. Joining $m$ copies of $C_{154}$ gives $C_{152m+2}$ at cost $R^m$. Joining one more $T$ gives $T^{\otimes(152m+1)}$. Projecting extra qubits onto $\langle0|$ handles intermediate lengths. The integer comparison $R^{125000}<2^{19\cdot395551}$ proves (11).

## 9. Using the bit fixed at the preceding site

A projected $H$ can sometimes be expanded more cheaply. This reduces the length from 38 to 24 sites and gives a stronger bound,
~~~math
 \chi(C_{98})\le259\,436\,314\,306=:R',\qquad
 c_T\le\frac{\log_2 R'}{96}=0.39496447371978\ldots <0.394965 . \tag{13}
~~~

Use the alternating product of Section 8. Expand from left to right. At a free site use (12) or its mirror. Its first two terms leave the next site free. Its last term fixes the incoming bit of the next site to 0 if the next tensor is $H_+$ and to 1 if it is $H_-$. A diagonal edge bra lets us restrict to this slice before continuing.

Suppose $H_+$ has incoming bit zero. Label its five other bits $1,\dots,5$ with bit 1 the outgoing one, write $v_j=1^5+e_j$ over $\mathbb F_2$ and set $w=e_1+e_2$. From the weight values in Section 8.1,
~~~math
 \begin{aligned}
 \tfrac12\langle0|_{\rm in}H_+
 &=|0^5\rangle-\sum_{j=1}^5|v_j\rangle\\[2pt]
 &=\bigl(|0^5\rangle-|v_1\rangle-|v_2\rangle+|w\rangle\bigr)\\[2pt]
 &\quad-\bigl(|v_3\rangle+|v_4\rangle+|v_5\rangle+|w\rangle\bigr).
 \end{aligned} \tag{14}
~~~
The first bracket is a character on a binary plane since $w=v_1+v_2$. The second is constant on an affine plane since $w=v_3+v_4+v_5$. Both are stabilizers. In the second bracket bit 1 is always one, so it fixes the next input. For $H_-$ with input one apply $J$ to the formula with its fixed input bit reinserted. The second bracket now gives output zero.

Let $f_j,g_j$ count branches leaving the next site free or fixed after $j$ steps. At the last site just designate a spare bit as the outgoing one for this count. Then
~~~math
 (f_0,g_0)=(1,0),\qquad
 (f_{j+1},g_{j+1})=(2f_j+g_j,f_j+g_j).
~~~
At every step a restricted slice is reinserted with its fixed input bit. This is an equality **after** edge contraction. We may keep all the bras unevaluated and apply them at the end. Mirroring the entire procedure gives a valid expansion for the other orientation because the support condition on each bra is equality of the two bits. Each new bracket is real, so Section 8.2 still pairs each product $v$ with $J_kv$ for the price of one stabilizer. Take $Y=\mu H+\bar\mu J_kH$ with $\mu=2^{-17}(1+i)$, for which $\bar\mu/\mu=-i$ is a fourth root.

Now $k=24$. The computation of Section 8.3 gives
~~~math
 2\operatorname{Re}(\mu h_t/a_t)
 =2^{(16-h)/2}(\cos\theta+\sin\theta),\qquad
 \theta=(2j-h)\pi/4 .
~~~
It equals one exactly for $(h,2j-h\bmod8)=(16,0),(16,2),(17,1)$. The binomial sum gives $`N'=35\,579\,491\,200`$. The recurrence gives $`f_{24}+g_{24}=12\,586\,269\,025`$. Hence $R'=3^{24}-N'+f_{24}+g_{24}$, and the same joining argument proves (13) since $(R')^{6250}<2^{3\cdot78993}$.

## Verification

Run from the repository root

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify.py
~~~

The verifier checks the six-bit expansion, the contraction phases, the two slices, (3), the two coefficient ratios, the cancellation count and the final integer inequality. It groups words by counts on each half, so it need not store $3^{22}$ terms. A separate calculation checks (4) on all inputs with two leaves. For Section 6 the verifier also checks the two correction formulas on small instances, the histogram calculation, the residual matrix, the phase condition and both integer comparisons. For Section 7 it checks the revised phase costs, all batches of runs, the mixed pair of runs, both infinite series via their geometric tails and the power comparison for (8). Section 8 has separate checks of all 64 entries of (12) and its mirror, the fixed bits, the recurrence, the cancellation count and the final comparison in (11). Section 9 adds checks of (14), its mirror, the affine planes and the branch counts in (13).

The baseline is [QPG, Quantum 5, 606 (2021)](https://arxiv.org/abs/2106.07740), S0006 and S0007. I checked the ledger through S47921 and searched for subsequent exact T upper exponents and magic cat decompositions on 15 December 2026. This round reserves S47962–S48001 after the separate fixed-error PR. Its proof is awaiting independent review.

## 10. Correcting words with many copies of A

The first correction cancels words with 16 or 17 non-$`A`$ letters. On words with more $`A`$ letters its coefficient can be too large by a factor of four. We can adjust it on selected sets of words at a lower cost.

Number the 24 sites from 0. For a set $S$ of six sites, define $Y_S$ as in Section 9 but replace the local tensor in $H$ by $4A$ at those sites. Leave all the other signs unchanged and take the mirror as before. Use the following 30 sets $\mathcal F$, written in hexadecimal with bit $i$ selecting site $i$.

~~~text
000636 0018c3 001b18 00618c 00c01b 0181b0
01b600 03006c 030303 063006 06c0c0 0c0360
0c6c00 1800d8 18c300 1b1800 303030 318006
360600 600c60 636000 6c000c 800c0d 806061
8d8001 b00181 c006c0 c0d800 c60030 d80006
~~~

For each $S$ the signs at the 18 remaining sites alternate in path order. Each $4A$ uses one stabilizer. If its incoming bit is fixed, it transmits that bit to the outgoing port. If the input is free we may leave both bits free. These steps also work in the mirror, since $JA=A$ and $\bar A$ is a Pauli translate of $`A`$. Thus the recurrence of Section 9 runs for 18 steps instead of 24 and each $Y_S$ costs at most $`39\,088\,169`$ stabilizers after the joins.

Subtract
~~~math
 Y-\tfrac34\sum_{S\in\mathcal F}Y_S .
~~~
If $Z$ is the set of positions where word $t$ has letter $`A`$, let $m(Z)$ count members of $\mathcal F$ contained in $Z$. The coefficient of $t$ in $Y_S$ is the one in $Y$ if $S\subseteq Z$ and is zero otherwise. Its coefficient in the combined correction therefore gains a factor $1-3m(Z)/4$.

For $h=24-|Z|$ put $z_j=(1+i)^j(1-i)^{h-j}$. Both $1+i$ and $1-i$ occur once at each non-$`A`$ site in the ratio alphabet of Section 8.3. By that section the number of cancellations with this $Z$ is
~~~math
 b_h(m)=\sum_{j=0}^h\binom hj
 \mathbf 1\!\left[64(4-3m)(\operatorname{Re} z_j+\operatorname{Im} z_j)=2^h\right],
 \qquad m=m(Z).
~~~
Summing $b_{24-|Z|}(m(Z))$ over all subsets $Z$ gives $`36\,992\,271\,712`$. To reproduce the count, start at $m=0$ for every set. For each mask, enumerate all subsets of the 18 other sites and increment $m$ on their unions with the mask. This counts overlaps exactly.

The resulting bound is
~~~math
 \begin{aligned}
 \chi(C_{98})&\le 3^{24}-36\,992\,271\,712+12\,586\,269\,025
                    +30\cdot39\,088\,169\\[2pt]
              &=259\,196\,178\,864=:R'',\\[2pt]
 c_T&\le\log_2(R'')/96=0.39495055722461\ldots <0.394951 .
 \end{aligned} \tag{15}
~~~
The last comparison uses $(R'')^{31250}<2^{3\cdot394951}$.


## 11. Eight sets and their rotations

Use Section 10 with a new family $\mathcal F$. Take the following eight masks and all their rotations by $0,6,12,18$ sites, modulo 24.
~~~text
01806c  006303  031803  0006c6  006c0c  0018d8  00c630  036060
~~~
These give 32 distinct sets. Each consists of three disjoint adjacent pairs on the cycle. Deleting them leaves the remaining path signs alternating. Thus every extra correction again costs at most $`39\,088\,169`$.

Here is a second way to check the cancellation count. Let $N_{j,s}$ be the number of $j$-element subfamilies whose union has size $s$. We only need the following nonzero entries with $s\le12$.

| $j$ | $s=0$ | $6$ | $9$ | $10$ | $11$ | $12$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 32 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 8 | 258 | 132 | 98 |
| 3 | 0 | 0 | 0 | 0 | 16 | 216 |
| 4 | 0 | 0 | 0 | 0 | 0 | 2 |

To compute it, start with the empty family and add masks in increasing order of their indices. Stop a branch as soon as the union exceeds size 12. In fact $b_h(m)=0$ for $h<12$. In Section 10 the nonzero absolute values of $\operatorname{Re}z_j+\operatorname{Im} z_j$ equal $2^{\lceil h/2\rceil}$, and $|4-3m|\ge1$.

Write $\Delta b_h(m)=b_h(m+1)-b_h(m)$. Expand $b_h(m)$ as $\sum_j\binom mj\Delta^j b_h(0)$. For each $j$ masks contained in $Z$, the $h$ non-$`A`$ letters must lie outside their union. Therefore the cancellation count is
~~~math
 \sum_{j,s} N_{j,s}\sum_{h=12}^{24-s}\binom{24-s}h\Delta^j b_h(0)
 =37\,071\,830\,016 .
~~~
The verifier checks this against the direct subset count in Section 10. Consequently
~~~math
 \begin{aligned}
 \chi(C_{98}) &\le 3^{24}-37\,071\,830\,016+12\,586\,269\,025+32\cdot39\,088\,169\\[2pt]
 &=259\,194\,796\,898=:R_*,\\[2pt]
 c_T&\le\frac{\log_2 R_*}{96}=0.39495047709865\ldots <0.3949505 .
 \end{aligned} \tag{16}
~~~
For the strict bound one has $R_*^{62500}<2^{3\cdot789901}$.

## 12. Coupling two paths

Use a path with 48 sites and split its words into two blocks of 24. A single correction for a whole block cancels about one word in eight. We can do better by choosing the correction on each block according to the word on the other block. Counting the resulting cancellations gives
~~~math
\begin{aligned}
 &\chi(C_{194})\le 64559542556453036356356=:R_{48},\\[2pt]
 &c_T\le\frac{\log_2 R_{48}}{192}=0.39465129397814\ldots<0.3946513.
\end{aligned}
~~~
This construction starts from Sections 8 and 9. It uses no masks.

### 12.1. The coefficient of a word

For $n$ sites let $H^{(n)}=H_+\otimes H_-\otimes H_+\otimes\cdots$. Denote the cost from Section 9 by $P_n=f_n+g_n$. The contribution from
~~~math
 \mu H^{(n)}+\bar\mu J_nH^{(n)}
~~~
after the internal joins costs at most $P_n$ whenever $\mu\ne0$ and $`\bar\mu/\mu\in\{1,-1,i,-i\}`$. In the pairing argument, this ratio just multiplies the fourth root on the control. If $\mu=0$ the cost is zero.

For each 24-letter word $t$, let $a_t$ and $h_t$ be its coefficients in the products of $C_6$ and $H^{(24)}$, respectively. Identify complex numbers with pairs of real coordinates and define
~~~math
 z(t)=2^{-16}h_t/a_t.
~~~
Start at 256 and multiply for each letter by one of $1,(1+i)/2,(1-i)/2$. These are the normalized ratios, with the last two interchanged between orientations. A vector $(p,q)$ is allowed if $pq=0$ or $|p|=|q|$. With $\mu=2^{-17}(p-iq)$ the coefficient of the correction on $t$, divided by $a_t$, is
~~~math
 2\operatorname{Re}(\mu h_t/a_t)=(p,q)\cdot z(t).
~~~
The allowed directions are exactly the ones for which the pairing above works, including zero.

### 12.2. Three kinds of correction

Write $z=(x,y)=z(t)$ and $w=(u,v)=z(s)$ for the two words. Use a function $f$ taking values in the allowed directions. Subtract the following contributions. We describe each coefficient divided by $a_t a_s$.

1. One correction on all 48 sites, with $\mu=2^{-33}(1-i)$, gives $\operatorname{Re}((1-i)zw)=x(u+v)+y(u-v)$. This costs $P_{48}$ because the first block has even length, so the concatenation is still alternating.
2. For each fixed first word $t$, keep that product of stabilizers with coefficient $a_t$ and use the 24-site correction with direction $f(z)$ on the second block. This gives $f(z)\cdot w$ and costs $P_{24}$ per word with $f(z)\ne0$.
3. Reverse the two blocks for $z\cdot f(w)$ at the same total cost as in item 2.

All these coefficient comparisons take place in the formal word expansion before joining. In items 2 and 3 one may perform the internal joins of the corrected block before the joining bra at the cut. This is why Section 9 applies even with a fixed word on the other side. Each remaining original word costs at most one. No independence of the joined states is needed.

### 12.3. The rule and the count

Put $a=1-x-y$. The default is $f(x,y)=(a,a)$ for $y=0$ and $(a,-a)$ otherwise. The table lists all exceptions. Both the keys and the values in this table are multiplied by eight.

| $8z$ | $8f(z)$ | $8z$ | $8f(z)$ | $8z$ | $8f(z)$ |
|---|---|---|---|---|---|
| $(-16,0)$ | $(24,0)$ | $(0,-4)$ | $(0,0)$ | $(2,0)$ | $(-12,0)$ |
| $(-8,-8)$ | $(0,0)$ | $(0,-2)$ | $(-8,0)$ | $(4,-4)$ | $(8,0)$ |
| $(-8,0)$ | $(0,16)$ | $(0,2)$ | $(-6,6)$ | $(4,0)$ | $(0,4)$ |
| $(-8,8)$ | $(8,0)$ | $(0,4)$ | $(4,0)$ | $(16,0)$ | $(0,-8)$ |
| $(-4,0)$ | $(12,-12)$ | $(0,16)$ | $(-8,0)$ | $(16,16)$ | $(-24,0)$ |
| $(-2,0)$ | $(10,-10)$ | $(0,32)$ | $(-24,0)$ | $(32,0)$ | $(0,-48)$ |
| $(0,-16)$ | $(48,0)$ | $(1,-1)$ | $(-10,0)$ | $(32,32)$ | $(-80,0)$ |
| $(0,-8)$ | $(16,0)$ | $(2,-2)$ | $(-12,0)$ | | |

For reproducibility, we found the table by alternating between the blocks. Holding the choices on one side fixed, each label on the other side can try all four directions. Each word pair either determines a scalar on that direction, works for every scalar or never works. Sum the multiplicities at each candidate scalar and charge $P_{24}$ for a nonzero choice. The proof uses only the displayed choices.

Compute the multiplicities $m_z$ by the three multipliers in Section 12.1, counting equal labels together. Then
~~~math
\begin{aligned}
 L&=\sum_{f(z)\ne0}m_z=227401769313,\\[2pt]
 N&=\sum_{z,w}m_zm_w\,\mathbf1[x(u+v)+y(u-v)+f(z)\cdot w+z\cdot f(w)=1]\\[2pt]
 &=21066482063432995112704 .
\end{aligned}
~~~
We obtain
~~~math
\begin{aligned}
 &R_{48}=3^{48}-N+2L P_{24}+P_{48},\\[2pt]
 &P_{24}=12586269025,\quad P_{48}=135301852344706746049 .
\end{aligned}
~~~
The same joins as in Section 8.3 now give $C_{192m+2}$ at cost $R_{48}^m$. The verifier scales every label by 16 to use integer operations and checks $R_{48}^{156250}<2^{11839539}$.

## 13. Charging one-qubit controls across copies

We now allow arbitrary real directions in Section 12. For some of them the control qubit is no longer a stabilizer. The cost can be bounded when many identical controls occur. With $\gamma=3^{1/4}$ we get
~~~math
 c_T \ \le\ \frac{\log_2(R_0+\gamma R_1)}{192}
   =0.3945999940526\ldots<0.3946,
~~~
where
~~~math
 R_0=62092830844559293555843,\qquad R_1=1540529742949037530176.
~~~
The price $R_0+\gamma R_1$ applies in the exponent. Section 12 remains the better bound here for one $C_{194}$.

### 13.1. How the control is charged

For any nonzero $\mu$ the argument of Section 8.2 still pairs a branch and its mirror, at the cost of one copy of
~~~math
 |0\rangle+(\bar\mu/\mu)|1\rangle .
~~~
Absorb any additional fourth root on this qubit by a Clifford phase. Apply the controlled Pauli and postselect the control on $|+\rangle$. A direction $(p,q)$ sets $\mu$ proportional to $p-iq$ by a real factor. Its charge is 0 at zero, 1 when $pq=0$ or $|p|=|q|$ and $\gamma$ otherwise. More explicitly, a term of charge $\gamma$ is the image of one single-qubit state under a stabilizer operation, up to scale. The input state depends only on the direction, and the list of directions is finite.

To recall the bound on these inputs (S0330 and S0362), write $u=|0\rangle+t|1\rangle$. Let $V$ send $|b\rangle$ to $|b^5\rangle$ and use $H_2$ for the normalized Hadamard. Put $E=4H_2^{\otimes5}VH_2$ and let $K_5$ be the product of all ten controlled $Z$ gates. Then
~~~math
 u^{\otimes5}
 =\tfrac{t(1+t^2)}{2}EXu
  +\tfrac{t(1-t^2)}{2}K_5EXZu+(1-t^4)VZu .
~~~
Indeed $E|0\rangle,E|1\rangle$ sum the even, respectively odd, basis vectors with unit amplitudes. At weight $j$, $K_5$ gives the sign $(-1)^{\binom j2}$. Substitution yields $t^j$ at all six weights. The three maps are scaled Clifford isometries. Replacing a single copy by five therefore gives $\chi(u^{\otimes m})\le3\chi(u^{\otimes(m-4)})$ for $m\ge5$, hence at most $16\gamma^m$ by the computational basis on up to four qubits.

Suppose one block has $R_0$ ordinary terms and $R_1$ terms each needing one such input. In a product of $`l`$ blocks, group identical inputs in each branch. If $j$ inputs occur, their joint rank is at most $16^D\gamma^j$, where $D$ is the fixed number of input types. Reorder them, apply the branch operations and join the blocks. Summing the costs gives
~~~math
 \chi(C_{192l+2})\le 16^D(R_0+\gamma R_1)^l.
~~~
The prefactor disappears on taking the exponent. Joining one more $T$ and projecting as before proves the claimed bound once the two counts are established.

### 13.2. A 23-site block followed by a 25-site block

For each block start the alternating product at $H_+$ when computing its label. Use
~~~math
 z=2^{-15}h_t/a_t=x+iy,\qquad w=2^{-16}h_s/a_s=u+iv .
~~~
Thus the initial values in the multiplier rule of Section 12.1 are 256 and 512. For the whole 48-site correction use $\mu=2^{-33}(1-i)$ again. Now the first block has odd length. The second block in the whole correction starts at $H_-$, hence contributes the conjugate ratio. Its contribution together with the first is
~~~math
 \tfrac12\operatorname{Re}((1-i)z\bar w)=\tfrac12[x(u-v)+y(u+v)].
~~~
For the two shorter corrections use $F(z)$ on the second block and $G(w)$ on the first. As in Section 12.2, retain each corresponding fixed word on the opposite block. A direction $(p,q)$ on the first block uses $\mu=2^{-16}(p-iq)$, on the second $\mu=2^{-17}(p-iq)$. Default to
~~~math
 F(x,y)=\big((1-y)/2,(1-y)/2\big),\qquad G(u,v)=(1-u,0).
~~~
The complete exceptions are the dictionaries **F23** and **G25** in [verify.py](verify.py). Both the input and output pairs in these dictionaries are multiplied by 16. The verifier then evaluates all directions at scale 32, so even the defaults on the smallest labels are integral. There are 35 exceptions for $F$ and 27 for $G$. They were found by the search of Section 12.3, also trying intersections of two lines of candidate directions and charging the more general inputs as in Section 13.1.

| Block supplying the fixed word | Labels | Words charging 1 | Words charging $\gamma$ | Branches per correction |
| --- | ---: | ---: | ---: | ---: |
| first | 90 | 60344131979 | 21749089984 | $P_{25}$ |
| second | 98 | 573132686883 | 171370725760 | $P_{23}$ |

Without any masks this cancels 22545014234940976461696 words and gives exponent $0.39460089248\ldots$.

### 13.3. A last adjustment on four labels

Number the sites of each block starting at 0. A seed $(r,s)$ denotes the set $`\{0,1,r,r+1,s,s+1\}`$ and all its cyclic shifts within the block. For the first block use $(3,10)$. For the second use $(3,10)$ and $(5,13)$. At each mask replace the six selected factors by $4A$ as in Section 10. This costs $P_{17}$ on the first block and $P_{19}$ on the second. The alternating signs persist even when a dimer straddles the ends. The initial sign can be either one.

Use the following extra corrections on **every** mask of the indicated block, only for words of the specified label in the opposite block. All pairs here are unscaled.

| Fixed label | Block corrected | Direction per mask |
| --- | --- | --- |
| $w=(-1/2,1/2)$ | first | $(0,15/8)$ |
| $z=(-2,2)$ | second | $(3/4,0)$ |
| $z=(2,0)$ | second | $(3/4,-3/4)$ |
| $z=(0,-4)$ | second | $(0,-15/4)$ |

Call the first-block direction $B(w)$ and the second-block direction $A'(z)$, zero off the table. If $i,j$ are the numbers of masks contained in the respective sets of positions carrying the letter $`A`$, cancellation is precisely
~~~math
 \tfrac12[x(u-v)+y(u+v)]+F(z)\cdot w+G(w)\cdot z
      +iB(w)\cdot z+jA'(z)\cdot w=1 .
~~~
In particular the count includes interactions between adjustments in opposite blocks.

For each block of length $n$ the verifier counts sets of $`A`$ positions by their size $n-h$ and mask count. For each such set and $0\le d\le h$, the label is the initial value times $2^{-h/2}\exp(i(2d-h)\pi/4)$ with multiplicity $\binom hd$. Summing multiplicities of pairs satisfying the last display gives $N=22596916902967614592896$. The masks cost $J=44235570121255497600$ ordinary terms. The two branch counts are
~~~math
\begin{aligned}
 R_0&=3^{48}-N+J+P_{48}+60344131979P_{25}+573132686883P_{23},\\[2pt]
 R_1&=21749089984P_{25}+171370725760P_{23}.
\end{aligned}
~~~
For $q=13160741/10^7$, direct integer arithmetic gives $q^4>3$ and $(R_0+qR_1)^{625}<2^{47352}$. Since $47352/(625\cdot192)=0.3946$, this proves the strict bound.

## 14. Pairing terms across copies

We obtain
~~~math
                        c_T<0.3945875 .
~~~
The two blocks again have 23 and 25 sites. Section 13 grouped only the control qubits across copies. We now group entire 25-site states. Use the tables $F,G$ in Section 13.2 and **omit all masks in Section 13.3**. This section concerns the exponent.

### 14.1. Weighted sums

Charge a direction $a$ the amount $p(a)$ from Section 13.1, using $q=13160741/10^7>\gamma$ for a general direction. A 25-site correction $H(a)$ with relative coefficient $a\cdot w$ costs $P_{25}p(a)$. A product of corrections can use the product of their prices. These prices count ordinary branches with a factor $q$ for each control that is not a stabilizer. At the end of the expansion, Section 13.1 bounds the true rank by the weighted count times a fixed constant. Every construction below uses a fixed finite list of directions.

Suppose two alternatives of one expansion have weights $a,b>0$, and a copy of each together can instead be made for $c<ab$. Write $\lambda=c/(ab)$. When those alternatives occur $i,j$ times in a product, pair as many as possible. Their cost is at most
~~~math
 a^i b^j\lambda^{\min(i,j)}
 \le (\lambda a)^i b^j+a^i(\lambda b)^j .
~~~
For $d$ disjoint pairs apply this inequality independently. After expanding $`l`$ copies there are at most $2^d$ ways to choose which weights get the factors $\lambda$. For any one choice the sum of weights over the products is the $`l`$th power of the modified sum of single-copy weights. Thus if $B$ was the original sum we can use
~~~math
  2^d \left(B-\sum_{\text{pairs}}(1-\lambda)\min(a,b)\right)^l .
~~~
The argument includes all multiplicities, even zero. The paired factors may lie arbitrarily far apart. Prepare them with their two end ports open and join the path only after all preparations. No permutation of the final path is needed.

### 14.2. Which alternatives are paired?

Let $m_z,n_w$ count the words with labels $z=(x,y)$ in the first block and $w=(u,v)$ in the second. Write $L(f)$ for the 25-site expansion with coefficient $a_s f(w(s))$ on each original word $s$, followed by the internal joins. In this notation $H(a)=L(w\mapsto a\cdot w)$. Define
~~~math
\begin{aligned}
 &r_z(w)=1-\tfrac12[x(u-v)+y(u+v)]-F(z)\cdot w-z\cdot G(w),\\[2pt]
 &V_z=L(r_z)+H(F(z)).
\end{aligned}
~~~
Keep the whole-path correction and the first-block corrections $G(w)$ unchanged. For every first word of label $z$, the second block then needs exactly $V_z$. The fixed first word is a scaled stabilizer or zero. We can combine all first words of that label into one alternative costing
~~~math
 a_z=m_z b_z,\qquad b_z=\sum_{w:r_z(w)\ne0}n_w+P_{25}p(F(z)).
~~~
The initial total $B$ is
~~~math
\begin{aligned}
 &P_{48}+P_{23}\sum_w n_w p(G(w))+\sum_z a_z\\[2pt]
 &=62100497942464676189443+1540529742949037530176q .
\end{aligned}
~~~

For each pair $(z,t)$ the verifier gives two tables $D,E$ of directions on 25-site labels. To prepare $V_z\otimes V_t$ do the following, with $w,v$ now denoting the two **labels**.

* Keep $H(F(z))\otimes H(F(t))$.
* For every fixed first word of label $w$ use the correction on the other factor with direction $r_z(w)F(t)+D(w)$. Reverse the roles with direction $r_t(v)F(z)+E(v)$ for every fixed second word of label $v$. Include the original coefficient of each fixed word.
* Keep each product of original words with its original coefficient times
~~~math
     r_z(w)r_t(v)-D(w)\cdot v-E(v)\cdot w .
~~~

Adding the four contributions gives exactly $(r_z(w)+F(z)\cdot w)(r_t(v)+F(t)\cdot v)$ as required. If $J_{zt}$ is the resulting cost, the joint price of the two alternatives is $m_z m_t J_{zt}$, so $\lambda=J_{zt}/(b_z b_t)$. The verifier counts the last line by testing all $98^2$ label pairs. We found the directions by alternately changing $D$ and $E$, as in Section 12.3.

### 14.3. Certificate

The 14 disjoint pairs and all changes appear in **COUPLINGS** in [verify.py](verify.py). All labels are multiplied by 16 and all direction changes by 512. Missing changes are zero. The verifier checks $0<\lambda<1$ for every pair. In units of $3^{48}/10^8$, the respective savings $(1-\lambda)\min(a_z,a_t)$ rounded down are

~~~text
43028 26507 13418 12250 10310 10863 11937 4477 1977 2214 2358 1974 2406 1930
~~~

Their sum is 145649. Hence we can use
~~~math
  B'=B-145649\cdot 3^{48}/10^8,\qquad
  c_T\le \frac{\log_2 B'}{192}=0.3945872671543\ldots .
~~~
Indeed, the path of $`l`$ blocks gives $C_{192l+2}$ at cost at most a fixed constant times $(B')^l$ by Section 14.1. Use the final contraction with $T$ as before. The verifier checks $(B')^{1250}<2^{94701}$ by integer arithmetic.

## 15. A smaller upper bound for the whole symmetric subspace

Let $S(n)$ be the least size of a set of stabilizers whose span contains $`\mathrm{Sym}_n`$, and put $`c=\lim_{n\to\infty}n^{-1}\log_2 S(n)`$ (S0300). The limit follows by submultiplicativity since $\mathrm{Sym}_{n+m}\subseteq\mathrm{Sym}_n\otimes\mathrm{Sym}_m$. We obtain
~~~math
 c<0.3955521,\qquad c_T<0.39458716 .
~~~
The earlier bound for $c$ in S0362 is $(\log_2 3)/4=0.396240625\ldots$. The improvement applies to every symmetric vector, including every Dicke state. It leaves open whether $c_T<c$.

There is a short proof of **$c<0.3957$** independent of the magic cat bounds. It uses just the five-output identity in Section 13.1 (S0330) and [Bevins's upper bound](https://arxiv.org/abs/2610.17500) $c_F\le3/8$ for the face state (S4315). We give that proof first.

### 15.1. Interpolating at several qubit states

For a line $[v]$ in $\mathbb C^2$, choose $w$ independent of $v$. Write $J_n(v,m)$ for the span of the coefficients of $s^0,\ldots,s^m$ in $(v+sw)^{\otimes n}$. This subspace is independent of $w$ because changing $w$ gives an invertible triangular change of coefficients. Rescaling $v$ also preserves it. We take $0\le m\le n$.

For distinct lines $[v_i]$ the spaces $J_n(v_i,m_i)$ span $`\mathrm{Sym}_n`$ if
~~~math
                         \sum_i (m_i+1)>n . \tag{17}
~~~
Indeed, a linear functional on $`\mathrm{Sym}_n`$ gives a homogeneous polynomial of degree $n$ on $\mathbb C^2$ by evaluation on tensor powers. A functional vanishing on the indicated coefficients gives a polynomial divisible by the linear form vanishing at each $[v_i]$ to power $m_i+1$. The degree forces the polynomial to vanish identically. Its coefficients are the values of the functional on the Dicke basis, so the functional is zero. This includes the line at infinity.

A Clifford acting on every qubit maps the coefficient spaces to those for the transformed line. We will use the following disjoint sets of lines, described by their Bloch vectors.

* Six stabilizer lines are the signed coordinate axes.
* The eight lines in the face-state orbit are the directions $(\pm1,\pm1,\pm1)/\sqrt3$ (one line per direction).
* The twelve lines in the T orbit have one zero coordinate and two coordinates $\pm1/\sqrt2$.

These are individual orbits because the single-qubit Clifford gates give the orientation-preserving signed permutations of the three axes. In each case the count follows directly from the coordinates.

### 15.2. Coefficients at a stabilizer line

For a space $U$ write $S(U)$ for its stabilizer spanning number. Fix $\alpha>0$ and $0<r<1$. At a stabilizer line,
~~~math
 \limsup_{n\to\infty}\frac1n\log_2 S(J_n(v,\lfloor\alpha n\rfloor))
 \ \le\ \tfrac14\log_2(1+2r)-\alpha\log_2 r . \tag{18}
~~~
Here and below we use $\alpha<1$. Take $v=|0\rangle$, $w=|1\rangle$ and $n=4k+h$ with $1\le h\le4$. Use Section 13.1 to expand $(v+sw)^{\otimes n}$, each time replacing five tensor factors by a map on one input. After $k$ steps the three kinds of map have scalar factors
~~~math
 1-s^4,\qquad s(1+s^2)/2,\qquad s(1-s^2)/2 .
~~~
In particular every use of either of the last two costs at least one power of $s$. Terms using these more than $m=\lfloor\alpha n\rfloor$ times do not enter the first $m+1$ coefficients. For each surviving word the composite map is fixed and takes the at most $2^h$ basis states on its inputs to scaled stabilizers or zero. A single set suffices for **all** the coefficients, with size at most
~~~math
 2^h\sum_{j\le m}\binom{k}{j}2^j\le 16\,r^{-m}(1+2r)^k .
~~~
This proves (18).

### 15.3. Coefficients at a state with a better exponent

Suppose $c_v\le b<c$. Fix a positive integer $L$ and $0<\alpha<1/L$. Then
~~~math
 \limsup_{n\to\infty}\frac1n\log_2 S(J_n(v,\lfloor\alpha n\rfloor))
 \ \le\ \frac1L+b+(c-b)L\alpha . \tag{19}
~~~
Partition the qubits into $N=\lceil n/L\rceil$ blocks of size at most $L$. In each block $B$ write
~~~math
 (v+sw)^{\otimes |B|}=v^{\otimes |B|}+
 \left[(v+sw)^{\otimes |B|}-v^{\otimes |B|}\right].
~~~
The bracket is divisible by $s$. Discard products with more than $m=\lfloor\alpha n\rfloor$ brackets and expand all remaining brackets. After collecting identical terms, every product is a scalar multiple, up to permutation, of
~~~math
       (v+sw)^{\otimes p}\otimes v^{\otimes(n-p)}
~~~
on some union of at most $m$ blocks with $p\le Lm$. The first register is symmetric across **all** its $p$ qubits because they have the same parameter. Thus the coefficients for each subset use at most $S(p)\chi(v^{\otimes(n-p)})$ stabilizers. We charge the subset only once since all its occurrences have identical dependence on $s$.

There are at most $2^N$ subsets. For any $\epsilon>0$, the definitions of the limits bound the two costs by $C_\epsilon 2^{(c+\epsilon)p}$ and $C_\epsilon 2^{(b+\epsilon)(n-p)}$ uniformly, enlarging the constant to include small arguments and using cost one for zero qubits. Multiply, use $p\le L\alpha n$ and let $\epsilon$ tend to zero to obtain (19).

### 15.4. Two applications of the count

Assume first $c\ge0.3957$. Use (18) at the six stabilizer lines with $\alpha=0.16$, $r=8/9$. Its right side is below $0.3957$. At the eight face lines take $\alpha=0.0051$, $L=100$, $b=3/8$. Then
~~~math
              (1-L\alpha)(0.3957-b)>1/L ,
~~~
so (19) is strictly below $c$ even when $c$ exceeds $0.3957$. The two sets give $6(0.16)+8(0.0051)=1.0008$. Since $\lfloor \alpha n\rfloor+1>\alpha n$, (17) applies. The union of finitely many spanning sets whose exponents are all strictly below $c$ spans $`\mathrm{Sym}_n`$, a contradiction.

For the sharper result take $C=0.3955521$ and assume $c\ge C$. Use Section 14 for the T lines and the following parameters.

| lines | $\alpha$ | $r$ in (18) | $L$ in (19) | $b$ |
|---|---:|---:|---:|---:|
| 6 stabilizers | $0.159334$ | $29/33$ | | |
| 8 face states | $0.0051379$ | | $97$ | $3/8$ |
| 12 T states | $0.0002411$ | | $2073$ | $0.3945875$ |

The sum of the indicated fractions with their multiplicities is $1.0000004$. The verifier shows the right side of (18) is below $C$ and $(1-L\alpha)(C-b)>1/L$ in both other rows. Once again this contradicts (17). Hence $c<C$.

### 15.5. Returning to the T exponent

Section 13.1 may now charge any one-qubit control $q=13154461/10^7$ since $2^C<q$. Indeed $\chi(u^{\otimes m})\le S(m)\le K q^m$ with $K$ independent of $u,m$, and there are only finitely many different controls. The first use of Section 14 above used the old control price, so there is no circular dependence.

Repeat Section 14 with this $q$ and the same tables. The sum of the fourteen savings rounded down individually in units of $3^{48}/10^{10}$ is $14567174$. Thus
~~~math
\begin{aligned}
 B''&=62100497942464676189443+1540529742949037530176 q\\[2pt]
 &\quad-14567174\cdot 3^{48}/10^{10},\\[2pt]
 c_T&\le \log_2(B'')/192=0.3945871514595\ldots<0.39458716 .
\end{aligned}
~~~

All logarithm comparisons in this section use rational bounds. For $x>1$ put $y=(x-1)/(x+1)$. The sum $2\sum_{j=1,3,\ldots,47}y^j/j$ lies below $\ln x$ and the remainder is bounded by $2y^{49}/[49(1-y^2)]$. The log of $B''$ is evaluated after dividing by $2^{75}$. The verifier also checks the collected coefficient counts through 24 blocks and evaluates the five-output recursion on all outputs through 13 qubits at one integer value of $s$.

## 16. Saving one of 64 branches for the face state

This section stands on its own through the end of Section 16.1. The only input from [Samuel Bevins, arXiv:2610.17500](https://arxiv.org/abs/2610.17500) is the 24-word identity in Table I, which the verifier reconstructs and checks. We use the first and last letters of that table in different ways. The result is
~~~math
 c_F\le\frac{\log_2 63}{16}=0.37357999521874\ldots < 3/8.
~~~
Here $F$ denotes the **face state** (called $T$ in that paper). In the rest of this note $T$ denotes the equatorial state.

### 16.1. Two groupings of the same table

Use the notation of S4315. For $z=e^{i\pi/3}$ put
~~~math
 a=(i,i,i,-i),\quad b=(1-i,0,0,1+i),\quad c=a+b=(1,i,i,1),\quad v=a+zb .
~~~
The three letters are unnormalized two-qubit stabilizers. Up to nonzero factors, $a$ is $\mathrm{CZ}|++\rangle$, $b$ is $|00\rangle+i|11\rangle$ and $c$ is $S^{\otimes2}\mathrm{CZ}|++\rangle$ for $S=\operatorname{diag}(1,i)$. Direct substitution gives $v\propto F^{\otimes 2}$ where $F=(1+\sqrt3,1+i)$. Let $R_j$ be the fewest words of length $j$ on these three letters whose linear combination is $v^{\otimes j}$.

Group the identity for $v^{\otimes6}$ by any one letter position, moving that slot to the front. Write it as
~~~math
 a\otimes A+b\otimes B+c\otimes C,\qquad A+C=v^{\otimes5},\quad B+C=zv^{\otimes5}.
~~~
The linear substitution used by Bevins sends
~~~math
 E(a)=C,\qquad E(b)=(1-z)A,\qquad E(c)=-zB .
~~~
Indeed $E(a)+E(b)=-zB$ and $E(a)+z E(b)=v^{\otimes5}$ by $z(1-z)=1$. This works for **any** chosen slot. Call the first-slot and last-slot maps $E_1,E_6$, retaining the order of the other letters.

Here are the counts in Table I, including the joint distribution needed for composition.

| First letter | Last $a$ | Last $b$ | Last $c$ |
| --- | ---: | ---: | ---: |
| $a$ | 3 | 3 | 2 |
| $b$ | 3 | 3 | 2 |
| $c$ | 3 | 3 | 2 |
| Total | 9 | 9 | 6 |

Each $E_1$ image therefore consists of eight words, of which three end in $a$, three in $b$ and two in $c$. The costs of $E_6(a),E_6(b),E_6(c)$ are at most $6,9,9$, respectively. Apply $E_6$ to the **last** letter of each $E_1$ output. The composite sends $v$ to $v^{\otimes9}$ and each letter to at most
~~~math
                   3\cdot6+3\cdot9+2\cdot9=63
~~~
words. Thus $R_{j+8}\le63R_j$ for $j\ge1$. Two applications of the first-slot rule alone would cost 64.

For example $v^{\otimes2}=(1-z)aa-bb+zcc$ gives
~~~math
      \chi(F^{\otimes(4+16l)})\le R_{2+8l}\le 3\cdot63^l .
~~~
Projecting any excess qubits onto $\langle0|$ proves the exponent bound for all lengths. Only the dictionary expansion is iterated. No assertion about expanding arbitrary physical stabilizers in these three letters is required.

The verifier starts at Bevins's equation (8), builds Table I by the order-three transformation (9)–(12) and verifies the full identity in the $a,b$ basis. It checks both linear maps and the composite on every coordinate over $\mathbb Z[z]$.

### 16.2. Consequences for the symmetric subspace and T

Use (17)–(19) with the following parameters. Each row sets a proposed strict upper bound $C$ on $c_{\rm sym}$. Use $b_F=0.37358$ and $L_F=91$ in both rows. For the second row use S47977, $b_T=0.39458716$ and $L_T=2256$.

| $C$ | $r$ in (18) | $\alpha$ at each stabilizer | $\alpha$ at each face | $\alpha$ at each T |
| ---: | ---: | ---: | ---: | ---: |
| 0.395554 | $29/33$ | 0.159344 | 0.0054934 | omitted |
| 0.3954738 | $349/400$ | 0.15892559 | 0.00547336 | 0.00022165 |

In each row the six stabilizer contributions together with the eight face contributions and, where present, the twelve T contributions sum to more than one. The verifier checks (18) is less than $C$ and $(1-L\alpha)(C-b)>1/L$ for the other contributions. The contradiction in Section 15.4 gives both strict bounds. The first row is independent of the new T constructions.

The improved bound on $c_{\rm sym}$ permits $q=13153747/10^7$ in Section 15.5. The fourteen savings now sum, after rounding down separately, to $14567364$ in units of $3^{48}/10^{10}$. Consequently
~~~math
 \begin{aligned}
 B_{16}&=62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-14567364\cdot 3^{48}/10^{10},\\[2pt]
 c_T&\le\log_2(B_{16})/192=0.39458713836974\ldots <0.39458714 .
 \end{aligned}
~~~

## 17. Splitting a label among several partners

The restriction to disjoint **labels** in Section 14 costs something. For instance, we may use some of the first words with one partner and the rest with another. We only need disjoint **terms**. This gives
~~~math
                        c_T<0.394580563 .
~~~

### 17.1. Making smaller alternatives

Use the unmasked expansion and notation of Section 14, with $q=13153747/10^7$ as in Section 16. For each pair $(z,t)$ take $i$ first words of label $z$ and $j$ first words of label $t$. A word can be used in at most one pair. In particular we can take the words in lexicographic order as we read the table.

We can split the second block as well. Given the two changes $D,E$ in Section 14.2, set
~~~math
 \tilde r_z(w)=
 \begin{cases}
  0&\text{if }D(w)=0\text{ and }w\cdot E(v)=0\text{ for every }v,\\[2pt]
  r_z(w)&\text{otherwise}.
 \end{cases}
~~~
Use the same rule for $\tilde r_t$ with $D,E$ exchanged. Expand $L(r_z-\tilde r_z)$ on its own in the original word basis. Group only $L(\tilde r_z)+H(F(z))$ with the $i$ words. Its cost per word is
~~~math
 a=P_{25}p(F(z))+\sum_{w:\tilde r_z(w)\ne0}n_w.
~~~
Together with the terms left out, this still costs $b_z$ per word. Write $b$ for the corresponding reduced cost on the other side. Apply Section 14.2 with the two smaller residuals everywhere, including in the row and column directions. That expansion is an identity for arbitrary residuals. Let $J$ denote its cost for one word on each side. The saving for this pair from Section 14.1 is
~~~math
               \left(1-\frac{J}{ab}\right)\min(ia,jb).
~~~
The separate terms, the unused first words and the corrections outside the pairs retain their original prices.

### 17.2. Count

The table **GROUPS** in [verify.py](verify.py) consists of 44 rows $(z,i,t,j,D,E)$. The labels are stored at scale 16 and the direction changes at scale 16384. An absent change is zero. The groups use 39,858,604,466 first words from 46 labels. For each label the verifier checks the total demand against its exact multiplicity. It then checks every $J<ab$ and rounds each saving down in units of $3^{48}/10^{12}$. Their sum in these units is 2,158,669,261. We obtain
~~~math
\begin{aligned}
 B_{17}&=62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-2158669261\cdot3^{48}/10^{12},\\[2pt]
 c_T&\le\log_2(B_{17})/192=0.39458056290085\ldots .
\end{aligned}
~~~
The factor $2^{44}$ in Section 14.1 is independent of the length. No rounding of a cost to an integer number of stabilizers is needed because the repeated controls are charged as in Section 13.1.

For a shorter proof, start with $q=13160741/10^7$ from Section 13.1. The **same groups** give a total of 2,158,267,677 units and $c_T<0.394580694$, without any use of Sections 15 and 16. This is already strong enough to use directly as input to the second row of Section 16.2. Thus only the bound on the face state in Section 16.1 and one interpolation are needed for the last step.

To find the groups, we generated candidate pairs as in Section 14.2. Once the two changes of a candidate are fixed, introduce a variable $h\ge0$ for the cost matched on each side. Each endpoint uses $h/a$ or $h/b$ words. Maximize the sum of $h(1-J/(ab))$ subject to the word budgets, then round down the counts and recheck. Only the resulting integer table enters the proof.

## 18. Grouping the Taylor coefficients by linear span

We obtain
~~~math
                c_{\rm sym}<0.3952347,\qquad c_T<0.394580523.
~~~
The change from Section 15 is in the count at the face and T lines. The new count at the face lines alone, with the six stabilizer lines, gives $c_{\rm sym}<0.3953141$.

### 18.1. The counting lemma

Keep the notation of Section 15. Let $v$ be a qubit state with $c_v\le b<C$. Fix $L\ge1$, $0<r<1$, $0<\alpha<1$. For $0\le d\le7$ let $N_d$ be the number of $d$-dimensional linear subspaces of $\mathbb F_2^7$. Counting ordered bases gives
~~~math
\begin{aligned}
 &N_d=\prod_{j=0}^{d-1}\frac{128-2^j}{2^d-2^j},\\[2pt]
 &(N_0,\ldots,N_7)=(1,127,2667,11811,11811,2667,127,1).
\end{aligned}
~~~
If $c=c_{\rm sym}\ge C$, the first $\lfloor\alpha n\rfloor+1$ Taylor coefficients at $v$ have spanning exponent strictly less than $c$ whenever
~~~math
 \sum_{d=0}^7 N_d r^d 2^{-(C-b)L(128-2^d)}
                  < r^{127 L\alpha}.                              \tag{20}
~~~

Partition the qubits into batches of $127L$, leaving a bounded remainder. Within a batch give each nonzero $x\in\mathbb F_2^7$ one block of $L$ qubits. Write $u=v+sw$. For each subspace $P$ let $A_P$ put $u^{\otimes L}$ on the nonzero indices of $P$ and $v^{\otimes L}$ on the rest. Define $B_P$ by
~~~math
                         A_P=\sum_{Q\le P} B_Q .
~~~
In detail, expand $u^{\otimes L}=v^{\otimes L}+(u^{\otimes L}-v^{\otimes L})$ on each block. Put into $B_Q$ the terms in which the indices carrying differences have linear span exactly $Q$. Every such term has at least $\dim Q$ differences. Hence $B_Q$ is divisible by $s^{\dim Q}$. Also, by subtraction in increasing dimension, $B_Q$ is a linear combination of the $A_P$ with $P\le Q$.

In the product of the batches, expand each $A_{\mathbb F_2^7}$ as a sum of $B_Q$. Drop terms with total dimension greater than $\lfloor\alpha n\rfloor$, then re-expand the rest in the $A_P$. The total dimension can only decrease. Count each tuple of subspaces $(P_1,\ldots,P_l)$ just once. Its product is, up to permutation, $u^{\otimes p}\otimes v^{\otimes(n-p)}$, including the remainder among the $p$ qubits, where
~~~math
                    n-p=L\sum_{i=1}^l(128-2^{\dim P_i}).
~~~
As in Section 15.3, one set of at most $K_\epsilon 2^{(c+\epsilon)n-(C-b)(n-p)}$ stabilizers spans all its coefficients. The constant $K_\epsilon$ is independent of the tuple. In particular there is only **one** symmetric spanning cost on the union of active blocks.

Sum over tuples using $1\le r^{\sum_i\dim P_i-\alpha n}$ on the surviving terms. The total cost is at most
~~~math
 K_\epsilon 2^{(c+\epsilon)n} r^{-\alpha n}
        \left(\sum_{d=0}^7 N_d r^d 2^{-(C-b)L(128-2^d)}\right)^l.
~~~
Now $l/n\to1/(127L)$. By (20) a sufficiently small positive $\epsilon$ gives a strict saving in the exponent. This proves the lemma.

### 18.2. Parameters

In each row use (18) at stabilizer lines and (20) at the other lines. Take $b_F=0.37358$ from Section 16.1. For the last row take $b_T=0.3945807$ from Section 17 with the original control price.

| $C$ | Stabilizer $(\alpha,r)$ | Face $(\alpha,L,r)$ | T $(\alpha,L,r)$ |
| ---: | ---: | ---: | ---: |
| 0.3953141 | $(0.1581516,0.861)$ | $(0.00638636,8,0.617)$ | omitted |
| 0.3952347 | $(0.1577916,0.8556)$ | $(0.0063675,8,0.617)$ | $(0.0001926,259,0.616)$ |

With the multiplicities $6,8,12$ the fractions sum to $1.00000048$ and $1.0000008$, respectively. If $c\ge C$, all the coefficient spaces in that row have exponent strictly below $c$ and together span the entire symmetric subspace by (17). This contradicts the definition of $c$.

We may therefore use $q=13151567/10^7>2^{0.3952347}$ in Section 17. The same 44 pairs now give savings of 2,158,781,101 units, rounding down as before. With
~~~math
\begin{aligned}
 &B_{18}=62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-2158781101\cdot3^{48}/10^{12}
\end{aligned}
~~~
this gives $c_T\le\log_2(B_{18})/192=0.39458052239529\ldots <0.394580523$.

## 19. A second 24-word identity

Combining the next identity with Bevins's gives a further reduction from $63^2=3969$ terms to $3945$ per 32 extra face states. In particular
~~~math
             c_F\le\frac{\log_2 3945}{32}
                  =0.37330654952815\ldots <0.37330655 .
~~~
Only Section 16.1 is needed to read Section 19.1. The [separate search note](FACE_RANK.md) explains how the identity was found. The upper bound can be checked directly from the table below.

### 19.1. Two middle substitutions

Keep $a,b,c=a+b,z,v$ as in Section 16.1. Multiply each word in the right column by the coefficient on the left and sum. The result is $v^{\otimes6}$.

| Coefficient | Words |
| ---: | --- |
| $-1-z$ | aaaaaa |
| $z$ | aaaabb, aabbaa |
| $1-2z$ | aabbbb |
| $z-2$ | abcccc, cacccc |
| $1-z$ | abbcbc, abcbcb, babccb, bacbbc, ccbbcc, ccccbb |
| $1$ | acacca, accaac, caacac, cacaca |
| $1+z$ | bbaaaa |
| $-1$ | bbaacc, bbccaa |
| $-z$ | bcabab, bcbaba, cbabba, cbbaab |
| $2z-1$ | ccbbbb |

One direct check is to take each $`x\in\{a,b\}^6`$ and sum over the words that agree with $x$ outside their $c$ positions. Using $z^2=z-1$, the 64 sums equal $`z^{\# b(x)}`$. The verifier does these integer additions.

Group by the first letter as $a\otimes A+b\otimes B+c\otimes C$. Write $U=v^{\otimes5}$. We have $A+C=U$ and $B+C=zU$. This time take
~~~math
                 D(a)=z^5 B,\qquad D(b)=z^4 C,\qquad D(c)=A .
~~~
The sum of the first two images is $z^5(zU-C)+z^4C=U-C=A$. Also $D(a)+zD(b)=z^5(B+C)=U$. Thus $D$ is linear and takes $v$ to $U$.

The **first remaining letter** in $D$ is the second letter in the table. Counts for this letter, in order $a,b,c$, give a matrix whose rows correspond to inputs $a,b,c$. Since the inputs use $B,C,A$ in this order, the matrix is
~~~math
                 P=\begin{pmatrix}2&3&2\\3&2&3\\4&3&2\end{pmatrix}.
~~~
Apply $E_1$ from Section 16.1, follow its last letter by $D$, follow the first letter of that $D$ by another $D$, and finally apply $E_6$ to the first letter of the second $D$. Read the costs backwards from $E_6$.
~~~math
 \begin{pmatrix}6\\9\\9\end{pmatrix}
 \ \xrightarrow{P}\ \begin{pmatrix}57\\63\\69\end{pmatrix}
 \ \xrightarrow{P}\ \begin{pmatrix}441\\504\\555\end{pmatrix},
 \qquad 3\cdot441+3\cdot504+2\cdot555=3945 .
~~~
All three inputs of $E_1$ have the same last-letter counts $(3,3,2)$. The composite takes $v$ to $v^{\otimes17}$, with at most 3945 words per input. Substituting into one slot gives $R_{j+16}\le3945R_j$ for $j\ge1$. Starting with $R_2\le3$ gives $\chi(F^{\otimes(4+32l)})\le3\cdot3945^l$. Projecting away excess qubits gives the stated exponent.

### 19.2. Updated symmetric and T bounds

In Section 18.2 take $b_F=0.37330655$ from Section 19.1. For the last row take $b_T=0.3945807$ as before.

| $C$ | Stabilizer $(\alpha,r)$ | Face $(\alpha,L,r)$ | T $(\alpha,L,r)$ |
| ---: | ---: | ---: | ---: |
| 0.3952977 | $(0.1580762,0.85982)$ | $(0.00644294,8,0.6163)$ | omitted |
| 0.395219 | $(0.15772217,0.8546)$ | $(0.00642630,8,0.6163)$ | $(0.00018807,265,0.6163)$ |

The sums with multiplicities are $1.00000072$ and $1.00000026$. The verifier checks (18) and (20) with strict inequalities. Thus $c_{\rm sym}<0.3952977$ without the T lines and $c_{\rm sym}<0.395219$ with them.

Use $q=1.3151424>2^{0.395219}$ to price the controls in Section 17. The 44 pairs save 2,158,788,435 units after rounding down each saving. With
~~~math
\begin{aligned}
 &B_{19}=62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-2158788435\cdot3^{48}/10^{12}
\end{aligned}
~~~
this gives $c_T\le\log_2(B_{19})/192=0.39458051973829\ldots <0.394580520$.

## 20. A second round of pairings

The joint expansion in Section 14.2 introduces new sums of 25-site paths. Pairing these in turn gives
~~~math
                         c_T<0.394578909.
~~~
The certificate consists of the [integer table](nested.json) and its [verifier](verify_nested.py). We use $q=1.3151424$ from Section 19.2.

### 20.1. Repeated preparations

Call $a\ge0$ a price for a state $V$ when $\chi(V^{\otimes k})\le C_V a^k$ for all positive $k$, with a constant $C_V\ge1$ independent of $k$. We can always use the ordinary rank. Prices multiply for tensor products. They add for sums because
~~~math
 \chi((V+W)^{\otimes k})\le
 C_V C_W\sum_{j=0}^k\binom kj a^j b^{k-j}= C_V C_W(a+b)^k
~~~
when $V,W$ have prices $a,b$. Permuting tensor factors and applying the contraction on every copy preserve the bound. In particular Section 13.1 gives price $P_{25}p(f)$ to $H(f)$.

The pairing inequality in Section 14.1 works with these prices too. If the groups occur $h,k$ times with $h\ge k$ and have respective prices $x,y$ and the joint product has price $J'=\lambda xy$, prepare $k$ joint products and $h-k$ copies of the first group. The cost is at most $C_{\rm joint} C_1 x^h y^k\lambda^k$. A symmetric estimate holds for $h<k$. There are only finitely many groups so all these factors contribute one bounded prefactor after expanding any number of copies. Thus one can subtract $(1-\lambda)\min(x,y)$ from the sum of the two prices if $0<\lambda<1$. The same conclusion applies if some of the groups were themselves prepared using this argument.

### 20.2. Collect the residual terms

As in Section 17, the two groups consist of $i,j$ disjoint first words of labels $z,t$ and reduced second-block states
~~~math
                 L(r)+H(f),\qquad L(s)+H(g).
~~~
Here $f=F(z),g=F(t)$, and we take $r,s$ after the omissions in Section 17.1. Write $a,b$ for the prices of the reduced states alone. Two labels may now coincide. Their demands must still use disjoint words.

Consider their joint preparation. For each 25-site label $w$ define
~~~math
\begin{aligned}
 f'_w &= r(w)g+D(w),\\[2pt]
 r'_w(v) &= r(w)s(v)-D(w)\cdot v-E(v)\cdot w,\\[2pt]
 V'_w &= L(r'_w)+H(f'_w).
\end{aligned}
~~~
Write $A_w$ for the sum of the original second-block words of label $w$, including their coefficients. This costs at most $n_w$. The joint expansion in Section 14.2 is exactly
~~~math
 H(f)\otimes H(g)
 +\sum_v H(s(v)f+E(v))\otimes A_v
 +\sum_w A_w\otimes V'_w .
~~~
Indeed its multiplier on $(w,v)$ is $(r(w)+f\cdot w)(s(v)+g\cdot v)$. Therefore no hypothesis on the residuals or changes is needed.

The final sum has the same form as the one we started with. Split the $n_w$ words into disjoint groups and apply the same procedure to $V'_w$, using $f'_w$ in place of $F(z)$ and $r'_w$ in place of $r_z$. The inner pairing uses only the words within this outer product. Its budget is local to that product. The prices of the first two summands are unchanged.

Write $J$ for the resulting joint price. Including the two outer groups of first words, the individual prices are $ia,jb$ and the joint price is $ijJ$. The outer saving is thus
~~~math
                  (1-J/(ab))\min(ia,jb).
~~~
This argument applies before joining the ends of the paths, as in Section 14.1.

### 20.3. Integer table

Each row is $[[z_1,z_2,i],[t_1,t_2,j],D,E,\text{inner rows}]$. A direction table consists of entries $[w_1,w_2,d_1,d_2]$ with unlisted values zero. All label coordinates, including the arguments of the direction tables, are stored multiplied by 16. At each level write $d$ for the denominator of the residual and $d/16$ for the denominator of the control direction. Then $D,E$ have denominator $d^2/16$ and $r'_w$ has denominator $d^2$. Start at $d=512$. Thus the outer changes use denominator $2^{14}$ and the inner changes $2^{32}$.

We found the rows by alternating the two direction tables to reduce the count of surviving words and the price of the controls. Each candidate gives two demands on word counts and a saving. We chose allocations by a linear program as in Section 17.2, rounded down and checked the resulting integers. Inside an outer pair either path can supply the new labels. The first group in the stored row is the chosen side.

The verifier checks 43 outer pairs and 454 inner pairs. Round each inner saving down to units of $3^{50}/10^{12}$ and each outer saving down to units of $3^{48}/10^{12}$. The total outer saving in these last units is 2330697335. Using the starting price of Section 14 gives
~~~math
\begin{aligned}
 B_{20}&=62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-2330697335\cdot3^{48}/10^{12},\\[2pt]
 c_T&\le \log_2(B_{20})/192=0.39457890846722\ldots <0.394578909.
\end{aligned}
~~~

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_nested.py
~~~

## 21. Using the fixed end to absorb the last T

We obtain **$c_T<0.394567261848$**. We use the very same tables as Section 20. The change is to apply one more bra before charging the one-qubit states.

Set $x=2^{c_T}$, $q=1.3151424$ as in Section 19, and let $B_{20}$ be the price from Section 20. On one of the uncontracted qubits at the **outside end of the 23-site path**, apply
~~~math
                        L=\langle0|+\zeta^{-1}\langle1|.
~~~
This takes $C_{194}$ to $T^{\otimes193}$ exactly. At any fixed string of length 193 the missing bit is determined by parity, and the bra cancels its phase. The bra $L$ can be implemented with one T and a stabilizer operation, by applying $S^\dagger$ to the T and contracting with $\langle00|+\langle11|$. Thus a direct price bound would be $x B_{20}$, with a limiting interpretation given below.

Focus on the terms consisting of a fixed 25-site word of label $w$ and the 23-site correction with direction $G(w)$. These are separate from all products optimized in Section 20. We only need the $`171\,370\,725\,760`$ words for which $G(w)$ has charge $q$ in Section 13.2. Expand the 23 sites by Section 9, starting at the junction with the 25-site path and ending at the port on which $L$ will act. Alternation is preserved under reversal. Use that port as the designated outgoing bit of the final site. Of the $P_{23}$ branches, exactly $`g_{23}=P_{22}=1\,836\,311\,903`$ are designated fixed there.

For such a branch write $v$ and $J_{23}v$ for the two terms before pairing. Their outgoing bits are $b$ and $1-b$ for a fixed $b$. If the coefficients before applying $L$ are $\mu,\bar\mu$, replace them by
~~~math
                    \zeta^{-b}\mu,\qquad \zeta^{-(1-b)}\bar\mu .
~~~
Then apply $\langle0|+\langle1|$ at that port. This gives exactly the same contraction. The ratio of the two new coefficients is still just one one-qubit input, since the two branches are Pauli translates up to a fourth root as in Section 8.2. The finite list of new inputs has price $q$ by Section 19. We have therefore replaced the cost $qx$ by $q$ on each of
~~~math
 D=171\,370\,725\,760\cdot1\,836\,311\,903
   =314\,690\,103\,538\,836\,721\,280
~~~
terms. All other terms keep their former preparation and use one T per copy of the block.

To justify the use of the unknown exponent, submultiplicativity makes each $x+\epsilon$ for $\epsilon>0$ a price for T in the sense of Section 20.1. The expansion there gives price at most $B_{20}-qD$ for the remaining sum before $L$, by deleting the $D$ designated branches from the separate 23-site corrections. No word budget or matched group changes. The ratio update on the designated branches and addition of prices now give
~~~math
                 x^{193}\le (x+\epsilon)(B_{20}-qD)+qD .
~~~
Let $\epsilon$ tend to zero. Since $x^{192}$ increases and $B_{20}-qD+qD/x$ decreases on $x>0$, the unique positive root of
~~~math
                 X^{192}=B_{20}-qD+qD/X
~~~
bounds $x$ from above. The verifier for Section 20 bisects this equation with rational arithmetic and encloses the logarithm of the root between $0.3945672618478$ and $0.3945672618480$.

This argument does not assume that T has a bounded price exactly at the infimum. The input $q$ was already established from the earlier T bound, before the present improvement.

## 22. A different grouping for each Taylor order

We get **$c_{\rm sym}<0.39513749$** and then **$c_T<0.394567248626$**. Using just the stabilizer and face points gives **$c_{\rm sym}<0.39521166$**.

In Section 18 the first derivative is computed by changing one block at a time. For this derivative one can change several blocks together, since products of two differences contribute only at order two or higher. Here we use a different partition for each order. The number that matters for a term is the **first order at which we use it**.

### 22.1. Grouping modulo a subspace

Use a batch indexed by the nonzero vectors of $V=\mathbb F_2^8$. Write $V_a$ for the span of the first $a$ coordinate vectors. Give each index in $V_b\setminus V_{b-1}$ a block of $L_b$ qubits, allowing $L_b=0$. The batch size is $N=\sum_{b=1}^8 2^{b-1}L_b$. At a qubit line $v$ and with $u=v+sw$, let $A_P$ put $u$ on all the qubits indexed by a subspace $P$ of $V$ and $v$ elsewhere. Write $n(P)$ for the number of qubits receiving $u$.

Fix $j$ in $0,\ldots,7$. Take any $a$ with $0\le a<8-j$. On each block write $u^{\otimes L_b}$ as $v^{\otimes L_b}$ plus their difference. In the expansion of $A_V$, group terms by the subspace $Q$ generated by $V_a$ and all the indices where the difference is taken. The group $B_Q$ vanishes to order at least $\dim Q-a$, because adding one index increases the dimension by at most one. For $V_a\subseteq P$ we have
~~~math
                    A_P=\sum_{V_a\subseteq Q\subseteq P} B_Q.
~~~
Thus $B_Q$ is a linear combination of the $A_P$ with $V_a\subseteq P\subseteq Q$. Keeping the groups with $\dim Q\le a+j$ gives a polynomial $D_j$ agreeing with $A_V$ through order $j$ and using just the subspaces in
~~~math
             \mathcal F_j=\{P: V_a\subseteq P,\ \dim P\le a+j\}.
~~~
Use the following values of $a$ in order and then take $D_8=A_V$.
~~~math
 (a_0,\ldots,a_7)=(0,3,3,3,2,2,1,0),\qquad \mathcal F_8=\{V\}.
~~~
Write $h(P)$ for the least $j$ with $P\in\mathcal F_j$. All proper subspaces occur by $j=7$.

Expand a batch by telescoping $D_0+\sum_{j=1}^8(D_j-D_{j-1})$. The summand indexed by $j$ vanishes to order at least $j$ and uses only $A_P$ with $h(P)\le j$. Over all batches, first discard products with the sum of the orders above $\alpha n$, then expand in the $A_P$ and collect identical tuples. Only tuples with $\sum h(P)\le\alpha n$ can remain. This argument needs no inclusion between successive families $\mathcal F_j$.

Consequently, if $c_v\le b<C\le c_{\rm sym}$, the first $\lfloor\alpha n\rfloor+1$ coefficients at $v$ have spanning exponent strictly below $c_{\rm sym}$ whenever $0<r<1$ and
~~~math
               \sum_{P\subseteq V} r^{h(P)}
                         2^{-(C-b)(N-n(P))}<r^{\alpha N}.             \tag{21}
~~~
Here and below the sum runs over linear subspaces. Indeed a tuple with $p$ qubits receiving $u$, including the remainder as before, costs at most $S(p)\chi(v^{\otimes(n-p)})$. Bound this by $K_\epsilon 2^{(c_{\rm sym}+\epsilon)n-(C-b)(n-p)}$. Weight the sum by $r^{\sum h(P)-\alpha n}\ge1$ and take the limit as in Section 18.1. The strict inequality absorbs a small positive $\epsilon$.

### 22.2. Checking the sum in 256 steps

For a subspace $P$, record those $b$ where $\dim(P\cap V_b)$ increases. If these are $b_1<\cdots<b_d$, then
~~~math
 \#\{P\text{ with this list}\}=2^{\sum_i(b_i-i)},\qquad
 n(P)=\sum_i 2^{i-1}L_{b_i}.
~~~
At an increase one chooses a vector in $V_{b_i}\setminus V_{b_i-1}$ modulo the previous intersection, giving $2^{b_i-i}$ choices and adding $2^{i-1}$ indices. Also $V_a\subseteq P$ exactly when all of $1,\ldots,a$ occur in the list. These rules determine $h(P)$ and the sum in (21).

Take the following lengths and input bounds. The T bound here comes from Section 21 and is fixed before the new interpolation.

| Line | $L_1,\ldots,L_8$ | $N$ | $b$ |
| --- | --- | ---: | ---: |
| Face | 0, 0, 2, 5, 4, 4, 5, 4 | 1072 | 0.37330655 |
| T | 0, 0, 39, 165, 165, 165, 165, 165 | 41076 | 0.394567261848 |

Use (18) at the axes and (21) at the other lines. Each entry is $(\alpha,r)$.

| $C$ | Axes | Face | T |
| ---: | ---: | ---: | ---: |
| 0.39521166 | $(0.15768985,0.85413)$ | $(0.00673262,0.504757)$ | omitted |
| 0.39513749 | $(0.15736939,0.849446)$ | $(0.006710022,0.502124)$ | $(0.000175294,0.502114)$ |

The sums of the fractions with multiplicities $6,8,12$ are $1.000000060$ and $1.000000044$. The script [verify_nested.py](verify_nested.py) checks the strict comparisons by rational arithmetic. If $c_{\rm sym}\ge C$, interpolation as in Section 15.1 would give a strictly smaller exponent than $c_{\rm sym}$ for the entire symmetric subspace. Thus $c_{\rm sym}<C$ in both rows.

### 22.3. Updating the price of the controls

Use $q=1.31506809>2^{0.39513749}$. The same tables in Section 20 now give savings of $2330740711$ units after rounding. Replace $B_{20}$ by
~~~math
\begin{aligned}
 &62100497942464676189443+1540529742949037530176q\\[2pt]
 &\quad-2330740711\cdot3^{48}/10^{12}
\end{aligned}
~~~
in Section 21. The count $D$ is unchanged. The verifier encloses the base-two logarithm of the new root between $0.3945672486258$ and $0.3945672486259$.

## 23. Correcting two unused labels

The upper exponent drops to **$c_T<0.394566885211$**. This change affects just two sets of terms in Section 20. Neither first-block label occurs among the 43 outer pairs in [nested.json](nested.json). Thus the entire saving of Section 22.3 survives.

### 23.1. The two lists

Use unscaled directions and labels as in Section 13.2. Fix a word of the 23-site block with label $z$. In the corresponding 25-site state $V_z$, keep the $F(z)$ correction. For each indicated mask $E$, add one further correction on the 25 sites and subtract its coefficients from the residual.

As in Section 10, replace the factors of the alternating product on $E$ by $4A$ before pairing with the mirror. The first bit of each mask refers to site 0, with the integer written in hexadecimal, least significant bit first in site order. The mask correction for a direction $d$ has relative coefficient $d\cdot w$ if $E$ lies in the set $Z$ of positions carrying $`A`$ in the second word. It has coefficient zero otherwise. Indeed $H_+$ and $H_-$ both have $4A$ as their first term.

All the signs left after deleting a mask alternate. Each $4A$ costs one stabilizer and transmits a fixed bit unchanged. A free input is counted as free at its output. Since $JA=A$ and conjugation takes $`A`$ to a Pauli translate, the pairing proof still works. The cost is $P_{25-|E|}$ times the ordinary direction price even if the first remaining sign is negative.

For $z=(2,0)$ take $d=(3/4,-3/4)$ on each of the following 23 masks.

~~~text
0000db0 0003181 000c186 000c660 0030061 003600c 0060318 00c0066
00c0c01 01803c0 0300019 0301806 0603600 066c000 0c00007 0c01818
0c18300 0d86000 100060c 1006030 1019800 11e0000 16000c0
~~~

For $z=(0,-1/2)$ take $d=(3/4,-3/8)$ on these 37 masks.

~~~text
00018cd 0006619 000c360 001b00c 0030319 0030c06 0066181 00c0c30
00d80c0 01806c1 0183003 0300198 030c007 0318031 0360301 0606061
06c000c 0c00037 0c01b00 0c0cc01 0c300c1 1000336 10018f0 1003780
10060c6 1018183 1036030 1060063 118006c 11bc000 1306c00 1601803
1618600 180060d 1863000 1c0c018 1d80180
~~~

### 23.2. Accounting for overlaps

Let $s=|Z|$ and $h=25-s$. For fixed $Z$ define the function
~~~math
 b_s(t)=\sum_{j=0}^h\binom hj
     [r_z(w_j)=t\,d\cdot w_j],\qquad
 w_j=512\,2^{-h/2}\zeta^{2j-h}.
~~~
We identify $w_j$ with its real and imaginary parts. The residual is the one from Section 20 before the new corrections. If $t(Z)$ masks are contained in $Z$, the net number of extra cancellations for this $Z$ is $b_s(t(Z))-b_s(0)$. This counts any earlier zeros lost in the change.

For a nonempty subfamily $\mathcal F$ write $l=|\bigcup_{E\in\mathcal F}E|$ and $k=|\mathcal F|$. The net number of extra cancellations per first word is
~~~math
     \sum_{\mathcal F\ne\varnothing}\sum_{s=l}^{25}
                         \binom{25-l}{s-l}\Delta^k b_s(0).
~~~
Indeed expand $b_s(t)$ in the binomial basis as in Section 11, then count all $s$-sets containing the indicated union. The verifier stops a branch of the sum when the union exceeds every size with nonconstant $b_s$. The two answers use $q=1.31506809$.

| $z$ | First words | Net new zeros per word | Added price per word |
| --- | ---: | ---: | ---: |
| $(2,0)$ | $`3\,399\,510\,400`$ | $`4\,577\,046\,752`$ | $`4\,009\,486\,975`$ |
| $(0,-1/2)$ | $`2\,205\,220\,864`$ | $`3\,258\,896\,816`$ | $`2\,078\,722\,113q`$ |

Subtract from the price in Section 22.3 the first-word counts times the difference between the last two columns. This gives
~~~math
      B_{23}=63937396866779374871052847036730329/10^{12}.
~~~
Both changes affect corrections on the second block and the residual words. Neither uses any of the separate first-block corrections priced in Section 21. Thus $D$ stays unchanged and
~~~math
                    x^{193}\le x(B_{23}-qD)+qD .
~~~
The verifier [verify_nested.py](verify_nested.py) encloses the logarithm of the positive root between $0.3945668852107$ and $0.3945668852108$.

## 24. Combining different pairs

The [common price argument](PRICES.md) gives **$c_T<0.394566484611$**. For any target there is one function on state vectors that attains its asymptotic rank, multiplies under tensor product, is subadditive under vector sums and never increases under postselected stabilizer operations. By taking this function at T, the savings obtained in different decompositions become inequalities in a common set of variables.

We use 44 pairs between root states, 11 pairs between a root state and a child and 447 pairs of children. This estimate replaces the pairing saving of Section 22.3. The two additional groups of Section 23 remain separate. Run the [verifier](verify_pool.py) with the [integer multipliers](pool.json) from the repository root.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_pool.py
~~~


## 25. Keeping the product of two savings

In the first estimate for each pair we dropped a nonnegative product. A pair of identical states gives a lower bound on one of the factors, and combining inequalities yields further bounds. The [calculation](QUADRATIC.md) uses 797 pairs and 91 tests to give **$c_T<0.3945663948352$**. It replaces the saving from Section 24 and keeps the same endpoint and two mask groups.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_quadratic.py
~~~

## 26. Putting the last phase at the join

Move the projected bit to the final site of the first path, next to the other path. If the last letter is $`A`$, that bit agrees with the bit entering the second path. So either path can absorb the phase on the appropriate branches. To keep track of the saving through the product identities, use an average of two prices. For a product of two states take the two averages independently.

The [proof and calculation](JUNCTION.md) use the same tables as Section 25 and give **$c_T<0.394562728796$**. The projection still yields 193 T states.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_junction.py
~~~


## 27. A separate projection for each path

Leave the two paths separate and project an endpoint on each of them. This gives 194 T states. The long correction needs more branches. When both projected bits are fixed, their combined phase costs no extra control. The saving on single-path corrections then covers the extra branches.

The [proof and certificate](OPEN.md) give **$c_T<0.394557121154$**. This estimate starts from Section 20 and uses the prices and inequalities through Section 25.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_open.py
~~~


## 28. Fixed endpoints on masked paths

Keep the two projections and all notation in [OPEN.md](OPEN.md). This gives two further savings.

First, apply the argument of Section 27 to the masked paths of Section 23. Each site replaced by $4A$ transmits a fixed bit to the outgoing port, including the projected bit if this is the last site. On the unmasked sites the signs alternate. With $j$ unmasked sites the recurrence of Section 9 therefore gives $P_j$ branches, $P_{j-1}$ with the designated bit fixed. In the mirror the designated bit then has the opposite value. For a general direction we can put the relative phase on the control at cost $q$, using a stabilizer bra on the designated bit. After normalization this costs at most $q/r$ for that branch.

The 37 extra masks at $z=(0,-1/2)$ use a general direction. Ten leave 19 sites and 27 leave 18. Thus in addition to the saving already counted in Section 27 we can deduct
~~~math
     E=2205220864\,q(1-1/r)(10P_{18}+27P_{17}).
~~~
We keep the original prices for the 23 masks with a special direction.

Second, replace the 797 product identities by [730 identities](pairs730.json) chosen using the single-path discount $\Delta$ in OPEN.md. The format is that of [QUADRATIC.md](QUADRATIC.md). There are 498 states and 30 rows with children used later. Of the 730 rows, 83 pair two roots, 21 pair a root and a child, and 626 pair two children. The two masked labels are absent. The bounds from pairs of identical states are positive at 308 states. Under the assumption $S<2467350000$ in units of $3^{48}/10^{12}$, the five stages increase 29, 33, 36, 34 and 37 bounds. The last test gives $S>2467355822$, a contradiction.

In particular the new product saving **replaces** the old one. Write $B_{27}$ for the rational upper bound on $x^{192}$ in Section 4 of OPEN.md. Then
~~~math
\begin{aligned}
 x^{192}&\le B_{27}-E-(2467350000-2457876000)\frac{3^{48}}{10^{12}}\\[2pt]
 &=\frac{11016801287369577336146708240710875378736681}{172801278252100000000}.
\end{aligned}
~~~
The logarithm divided by 192 is strictly between $0.394556967151$ and $0.394556967152$. The same upper bound holds for $x<r$, giving **$c_T<0.394556967152$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_pairs730.py
~~~

## 29. Choosing a direction for each mask

We get **$c_T<0.394556772404$** and **$c_{\rm sym}<0.39513629$**. Section 28 used one direction per first-block label. We now allow different masks on the same label to use different directions. This matters when several masks are contained in the same set of $A$ positions. The vector sum of their directions determines whether a coefficient vanishes.

### 29.1. The control price

First take the bound $b_T=0.394556967152$ already proved in Section 28. Repeat [Section 22](#22-a-different-grouping-for-each-taylor-order) with $C=0.39513629$ and $b_F=0.37330655$. Keep the same flag. Use these lengths and parameters.

| Lines | Block lengths | Batch | $\alpha$ | $r$ |
| --- | --- | ---: | ---: | ---: |
| Stabilizer | Section 15.2 | — | 0.15736430 | 0.849372 |
| Face | 0, 0, 2, 5, 4, 4, 5, 4 | 1072 | 0.006709653 | 0.502081 |
| T | 0, 0, 38, 162, 163, 162, 163, 162 | 40408 | 0.000178091 | 0.501661 |

Inequalities (18) and (21) pass, and the sum of the three fractions with multiplicities $6,8,12$ is $1.000000116$. Thus $c_{\rm sym}<C$ and we may charge $q=1.31506699>2^C$ for a general control. This step uses only the earlier T bound.

### 29.2. What happens where masks overlap

Use [OPEN.md](OPEN.md) again with this $q$. Write $x=p(T)=2^{c_T}$. For the rest of this section assume $x\ge r=1.3145388$. The smaller value of $r$ is needed because the new bound is below the old cutoff.

Fix a first-block label $z$. For a second word let $Z$ be its set of $A$ positions and let $w$ be its label. Use unscaled labels as in Section 13.2. Before adding the masks its residual multiplier is
~~~math
 R_z(w)=1-\tfrac12\operatorname{Re}((1-i)z\bar w)-F(z)\cdot w-z\cdot G(w).
~~~
Attach direction $d_E$ to mask $E$. By Section 23 its correction contributes exactly when $E\subseteq Z$. The new zero condition is
~~~math
          R_z(w)=w\cdot\sum_{E\subseteq Z}d_E,                         \tag{24}
~~~
where the sum ranges over the masks chosen for $z$.

For example, at $z=(0,-1/2)$ take the union of the masks `000066d` and `0001b60` as $Z$. These are the only two masks on this label contained in $Z$. They contribute
~~~math
     (24,-12)/32+(18,-6)/32=(42,-18)/32 .
~~~
Only one coefficient is tested, using that sum. Counting the hits of each mask separately would also miss coefficients that were zero before we changed the directions.

### 29.3. A finite count

For each $s$ let $H_s(d)$ count second words satisfying $R_z(w)=d\cdot w$ for one fixed $Z$ of size $s$. This does not depend on the positions of $Z$ since at each of the other sites the two letters give the same two possible multipliers. Equivalently take the entries of the label histogram with squared norm $2^{s+1}$ in the integer units of the verifier and divide their counts by $\binom{25}{s}$.

For a function $f$ put $\Delta_a f(d)=f(d+a)-f(d)$. The net number of extra zeros is
~~~math
 N_z=\sum_{\varnothing\ne I\subseteq\mathcal M_z}
        \sum_{s\ge l_I}\binom{25-l_I}{s-l_I}
        \left(\prod_{E\in I}\Delta_{d_E}\right) H_s(0),
 \qquad l_I=\left|\bigcup_{E\in I}E\right|.                            \tag{25}
~~~
Indeed for given $Z$ apply $\prod_{E\subseteq Z}(1+\Delta_{d_E})$ to $H_s$ at zero. The empty product in the expansion accounts for the old zeros. Every other term occurs once per $Z$ containing its union. Equation (25) follows on summing. To prune a size, check that $H_s(d)=H_s(0)$ for all sums of the directions with multiplicities between zero and their list counts. All nonempty differences at that size vanish.

The [mask table](directions.json) gives each label times 16, followed by triples of a hexadecimal mask and two direction coordinates times 32. Bit zero means the first site. The masks leave alternating signs. If $k=25-|E|$, a special direction costs $P_k$. A general direction costs
~~~math
             Q_k=q\left(P_k-(1-1/r)P_{k-1}\right)
~~~
by the endpoint argument in Section 28. These four lists **replace** all earlier masks.

| $z$ | Multiplicity $m_z$ | Masks | Net extra zeros $N_z$ | Mask cost $C_z$ |
| --- | ---: | ---: | ---: | ---: |
| $(2,0)$ | 3399510400 | 33 | 4944618688 | $33Q_{19}$ |
| $(0,-1/2)$ | 2205220864 | 45 | 4928144368 | $25Q_{19}+19Q_{18}+Q_{17}$ |
| $(0,-1)$ | 4016652288 | 29 | 171816272 | $29P_{16}$ |
| $(-1,-1)$ | 3985272192 | 35 | 210061328 | $35P_{16}$ |

### 29.4. The final sum

The four labels occur in none of the [730 pairs](pairs730.json). Recheck the same product inequalities and multipliers with the new prices. The last test gives a lower bound above $2467350000$ units under the assumption that the saving is smaller, so we can keep that deduction. We do not add any earlier product savings.

Write $B=62100497942464676189443+1540529742949037530176q$ and $h=q(1-1/r)$. The fixed-end deductions use $hP_{22}$ on the first path and $\Delta=10^{-8}\lfloor10^8 hP_{24}\rfloor$ on the second, as in OPEN.md. Then
~~~math
 \begin{aligned}
 x^{192}
 &\le B+\frac{P_{22}P_{24}}{r^2}
   -171370725760\, h P_{22}-21749089984\,\Delta\\[2pt]
 &\quad-2467350000\,\frac{3^{48}}{10^{12}}
    -\sum_z m_z(N_z-C_z)\\[2pt]
 &=\frac{68853202534898409839527037651028157408449257}{1080007660440900000000}.
 \end{aligned}
~~~
The base-two logarithm divided by 192 lies between $0.394556772403$ and $0.394556772404$. Also $\log_2 r<0.394556772404$, so the result covers $x<r$.

The verifier checks the control price, every overlap count, the disjointness from all product identities and the logarithm comparison. It takes no optimizer as input.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_directions.py
~~~

## 30. Fixing a prefix

A correction can act only on words with a chosen prefix. The prefix itself is a product of stabilizers. We can therefore choose a fresh direction and a fresh set of masks on the shorter path. [PREFIX.md](PREFIX.md) proves the cost and works out an example with four fixed letters and seven affected labels. Applying this to the original 25-site states and to individual terms of the same 730 products gives **$c_T<0.394555972143$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_prefix.py
~~~

## 31. Changing the control coefficients

In a product of two paths the same coefficient can come from a joint correction or from an individual correction on either path. Moving part of it from one to the other can turn a general control into a stabilizer control. [BALANCE.md](BALANCE.md) works out this change for product 7, including the cost of new controls. In 304 products we also change individual directions and count the zeros again. This gives **$c_T<0.394555465554$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_balance.py
~~~

## 32. A shared correction on 23 sites

If a word on the 25-site path has $A$ in certain positions, change its control direction on the 23-site path. One product pays for this change on every matching word. With 44 sets of positions the calculation in [MASKS23.md](MASKS23.md) gives **$c_T<0.394555428721$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_masks23.py
~~~

## 33. Choosing a correction after reading the opposite word

When the left and right paths both have 25 sites, we can fix a right word and choose the best of several expansions for the left path. Words with the same label need not have the same best expansion. [CROSS.md](CROSS.md) gives the four cases for product 178 and the count over all 177 affected products. This gives **$c_T<0.394555395762$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_cross.py
~~~

## 34. Grouping the three choices at the last site

Fix every letter except the last. If all three completions survive, their coefficients can be different. In 61 copies one correction cancels every ordering of two different sets of letter counts. This reduces the price of every such triple. For the particular ratio $(2,1,2)$, 36 copies give a larger saving. [LAST.md](LAST.md) proves the two calculations and shows how to use them on the original paths and in the 730 product inequalities. The result is **$c_T<0.394553997863$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_last.py
~~~

## 35. A second count on the surviving words

Three different counts of the letters can sometimes be cancelled by one correction. For the ratio $(2,1,3)$ the three points all satisfy $X+Y/2=1$. After making the correction, group the remaining terms into triples again. [OFFSETS.md](OFFSETS.md) gives the example, accounts for the earlier masks and proves **$c_T<0.394553781424$**. It also shows how to move the projection back one site when the last letter is $A$.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_offsets.py
~~~

## 36. Factoring a grid of nine coefficients

Vary the last letter of both paths. If the nine coefficients form a rank-one matrix, they give a tensor product and we can use the saving on both triples. We can also choose either path for the earlier group when the final letter is $A$. [BOTH.md](BOTH.md) gives the disjoint groups and the calculation proving **$c_T<0.394553768798$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_both.py
~~~

## 37. Grouping corrections with a common direction

On 289,689,600 prefixes the three possible endings use the same control direction, with coefficients in the ratio $(6,7,7)$. We can factor out the correction and price the three endings together. [CONTROLS.md](CONTROLS.md) also gives 356 changes to the control lists that preserve the literal coefficients. Together with a smaller projection denominator these give **$c_T<0.394553725728$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_controls.py
~~~

## 38. General directions and overlapping masks

Product 2 uses the direction $(2,3)$ with seven masks of size five and 28 of size six. We pay for a general control and save more by making some directions vanish. [MIXED_MASKS.md](MIXED_MASKS.md) shows the change, counts the prefixes that avoid every mask and gives **$c_T<0.394553642332$**.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_mixed_masks.py
~~~
