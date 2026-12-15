# A smaller exact upper bound from a magic cat decomposition

**Proposed proof, 15 December 2026.** The strongest estimate in this note is in [Section 6](#6-a-stronger-bound-from-five-copies). It gives **$c_T<0.396$** by decomposing several 30-qubit cats together. The shorter argument below already gives a strict improvement.

The construction uses the six-qubit decomposition of [Qassim, Pashayan and Gosset](https://arxiv.org/abs/2106.07740) (QPG). It saves 682,417,152 terms out of $3^{27}$ in their expansion of the magic cat on 110 qubits. In particular,
$$
 \chi(\mathrm{cat}_{110})\le 7\,624\,915\,067\,835,\qquad
 c_T\le\frac{\log_2(7\,624\,915\,067\,835)}{108}
 =0.39623942968939\ldots <\frac{\log_2 3}{4}.
$$
Here $c_T$ is the exact complex stabilizer rank exponent of $T^{\otimes n}$. This argument uses only stabilizer operations, a quadratic phase identity on five bits, and a binomial count.

The point of the construction is that one summand of $\mathrm{cat}_{22}$ ties all 22 input bits together. On that summand, the expansion on the other 110 bits is a sum of two tensor powers distinguished by one bit. We subtract a different product on each value of that bit. They cancel the same words and preserve the relative phase between the two coefficients of every surviving word.

## 1. The tree of contractions

We ignore nonzero overall scalars. Put $\zeta=e^{i\pi/4}$, $T=|0\rangle+\zeta|1\rangle$ and write
$$
 C_s=\sum_{|x|\ {\rm even}}\zeta^{|x|}|x\rangle
$$
for the magic cat (S0002). A contraction between one qubit of $C_s$ and one of $C_t$ with $\langle00|-i\langle11|$ gives $C_{s+t-2}$. Indeed the remaining bits on the two sides must have the same parity $z$. This uniquely fixes the contracted bits and their extra phase cancels since $(-i)^z\zeta^{2z}=1$. The bra is proportional to a stabilizer bra. It takes a product of stabilizer states to a scaled stabilizer or zero.

Use the following unnormalized version of QPG's three terms (S0007):
$$
 C_6=2A+\alpha B+\bar\alpha K,\qquad \alpha=(-1+i)/2 ,
$$
where
$$
 A=|0^6\rangle-i|1^6\rangle,\qquad
 B=\sum_{|x|\ {\rm even}}|x\rangle,\qquad
 K=\sum_{|x|\ {\rm even}}(-1)^{|x|/2}|x\rangle .
$$
The identity follows at weights $0,2,4,6$. All three states are stabilizers. For $K$ use $\binom{|x|}2\equiv |x|/2\pmod2$ on even strings.

Contract five $C_6$ states along a path to get $C_{22}$. In its $3^5$-term expansion, choosing $A$ at all five vertices gives, up to the coefficient $2^5$,
$$
 |0^{22}\rangle+\lambda|1^{22}\rangle,\qquad
 \lambda=(-i)^{5+4}=-i .
$$
Each of the four edges enforces equality and contributes $-i$ on ones. Attach a fresh $C_6$ to each of the 22 remaining bits using the same bra. The resulting state is $C_{110}$. The $3^5-1$ other path terms cost at most $(3^5-1)3^{22}$ stabilizers altogether. We now handle the all-$A$ term.

## 2. The two slices

For a leaf attached to a bit $z$, the five output bits $y$ have parity $z$, with amplitude $\zeta^{|y|-z}$. Write $y=x+z1^5$ over $\mathbb F_2$, so $x$ is in the even subspace $V\subseteq\mathbb F_2^5$. Define the vector $g$ on $V$ by $g(x)=i^{|x|/2}$. The amplitude is $g(x)$ for $z=0$, and $-\overline{g(x)}$ for $z=1$. There are 22 leaves, so the minus signs cancel. It suffices to decompose
$$
 |0\rangle g^{\otimes22}+\lambda |1\rangle\bar g^{\otimes22}. \tag{1}
$$
The output map $|z\rangle|x_1,\ldots,x_{22}\rangle\mapsto|x_1+z1^5,\ldots,x_{22}+z1^5\rangle$ on this subspace is a stabilizer isometry. Apply CNOTs from $z$ to all data bits. Then XOR the parity of the first output into $z$ to reset it to zero. Discard this fixed qubit.

Consider three real unnormalized stabilizers on $V$, extended by zero elsewhere:
$$
 s_0(x)=[x=0],\qquad s_1(x)=1,\qquad s_2(x)=(-1)^{q(x)},\qquad
 q(x)=\sum_{i<j}x_i x_j .
$$
For $a=(2,\alpha,\bar\alpha)$ we have $g=\sum_{j=0}^2 a_j s_j$ by the values at weights $0,2,4$. Put $d_j=\bar a_j/a_j$, so $d=(1,i,-i)$. For a word $t\in\{0,1,2\}^{22}$ write $s_t=\bigotimes_i s_{t_i}$, $a_t=\prod_i a_{t_i}$ and $d_t=\prod_i d_{t_i}$. Thus (1) expands as
$$
 \sum_t a_t (|0\rangle+\lambda d_t |1\rangle)s_t . \tag{2}
$$
Every summand uses one stabilizer because $\lambda d_t$ is a fourth root of unity.

## 3. A second expansion with the same relative phases

For a coefficient triple $v$ put $L(v)=\sum_j v_j s_j$. Write $b=(4,-1,-1)$ and use coordinatewise products and quotients. The key identity is
$$
 L(b)(x)=(-1)^{r(x)}+(-1)^{r(x)+q(x)},\qquad
 r(x)=x_1x_2+x_2x_3+x_3x_4+x_4x_5+x_5x_1 . \tag{3}
$$
Indeed both sides are 2 at zero and vanish at weight two. At weight four the four occupied vertices induce a three-edge path in the five-cycle, so both sides equal $-2$. The right side uses two stabilizers on $V$.

Define
$$
 \begin{aligned}
 P_0&=L(b)^{\otimes11}\otimes L(b/d)^{\otimes11},\\
 P_1&=L(bd)^{\otimes11}\otimes L(b)^{\otimes11}.
 \end{aligned}
$$
Each costs at most $2^{11}3^{11}=6^{11}$ terms, using (3) on one half and the three original stabilizers on the other. On expanding in the original $s_t$, the coefficient $h_t$ of $P_0$ is nonzero and the coefficient of $P_1$ is $d_t h_t$. This follows coordinate by coordinate, since both $b\mapsto bd$ and $b/d\mapsto b$ multiply the coefficient indexed by $j$ by $d_j$.

Consequently for any complex $\mu$ we can rewrite (2) exactly as
$$
 \mu\bigl(|0\rangle P_0+\lambda |1\rangle P_1\bigr)
 +\sum_t(a_t-\mu h_t)(|0\rangle+\lambda d_t |1\rangle)s_t . \tag{4}
$$
The two terms inside the first parentheses may be decomposed separately. In the sum, the entire scalar $a_t-\mu h_t$ sits outside the one-qubit stabilizer. This placement is essential. Simply subtracting the same tensor from the two slices could spoil the fourth-root ratio of a surviving word.

## 4. Counting the zeros

On the first eleven coordinates the three possibilities for $2a_j/b_j$ are $1,1-i,1+i$. On the last eleven the ratios $2a_j/(b_j/d_j)$ give the same list with the last two entries interchanged. Thus the multiset of the $2^{22}a_t/h_t$ consists of all length-22 products from $\{1,1-i,1+i\}$, with multiplicities.

Choose $\mu=2^{-22}\cdot128(1-i)$. A matching product has exactly 15 non-unit choices by absolute value. If $j$ of them equal $1+i$, its argument is $(2j-15)\pi/4$, so $j\equiv3\bmod4$. Hence the number of zeros in (4) is
$$
 N=\binom{22}{15}\left[\binom{15}3+\binom{15}7+\binom{15}{11}+\binom{15}{15}\right]
 =1\,408\,011\,264 .
$$
The first part of (4) costs at most $2\cdot6^{11}=725\,594\,112$. Adding the other path terms gives
$$
 \chi(C_{110})\le (3^5-1)3^{22}+(3^{22}-N)+2\cdot6^{11}
 =3^{27}-682\,417\,152
 =7\,624\,915\,067\,835 .
$$

## 5. From one cat to the exponent

For every $n\ge1$, contracting the last qubit of $T^{\otimes n}$ and one qubit of $C_{110}$ with the same bra gives $T^{\otimes(n+108)}$. The cat's other 109 bits fix the contracted value $z$ by parity, and $(-i)^z\zeta^{2z}=1$ again. Thus
$$
 \chi(T^{\otimes(n+108)})\le 7\,624\,915\,067\,835\ \chi(T^{\otimes n}).
$$
Iterate on each residue class modulo 108. Since $7\,624\,915\,067\,835<3^{27}$, the exponent is strictly below $\log_2(3)/4$ without any decimal comparison.

## 6. A stronger bound from five copies

We can make the saving larger by handling several copies of the same term together. We will prove
$
 \boxed{\displaystyle c_T\le
 \frac{\log_2(1458+(191\,163\,085\,434\,553)^{1/5})}{28}
 =0.39598693759285\ldots < 0.396.}
$
Only the identities in Sections 1–3 are needed from the first argument.

Take **one** $C_6$ in the center and attach six fresh $C_6$ leaves to get $C_{30}$. Expanding only the center gives three branches. The $B$ and $K$ branches cost at most $2\cdot3^6=1458$ terms together. By Section 2 the $A$ branch, up to a scalar and a Clifford isometry, is
$
 F=|0\rangle g^{\otimes6}-i|1\rangle\bar g^{\otimes6}.
$
We claim $\chi(F^{\otimes5})\le H=191\,163\,085\,434\,553$. The following two steps give the saving.

### 6.1 Cancel three classes of words at once

There are 30 leaf positions in five groups of six. Use $a,b,d,s_j$ from Sections 2–3. For a word $t$ of length 30 put
$
 D_z(t)=\prod_{j=1}^5 \prod_{p\text{ in group }j} d_{t_p}^{z_j},\qquad
 R_t=\sum_{z\in\{0,1\}^5}(-i)^{|z|}D_z(t)|z\rangle .
$
Here $R_t$ is a product of five one-qubit stabilizers and $F^{\otimes5}=\sum_t a_t R_t\otimes s_t$. Let $d_t=D_{1^5}(t)$. In **each** group take coefficients $b$ on the first three positions and $b/d$ on the last three. Let $h_t$ be their product on $t$. Set
$
 \mu=2^{-21}(1+i),\qquad
 f_t=\mu h_t+\bar\mu\,\bar h_t/d_t,\qquad
 Y=\sum_t f_t R_t\otimes s_t .
$
Then
$
 F^{\otimes5}=Y+\sum_t(a_t-f_t)R_t\otimes s_t. \tag{5}
$
We count the vanishing coefficients before bounding the cost of $Y$.

Let $Z=a_t/h_t$. Since $d_t=\bar a_t/a_t$, equality $a_t=f_t$ means
$
 1=\frac{\mu}{Z}+\frac{\bar\mu}{\bar Z}.
$
As in Section 4, $2^{30} Z$ is a product of 30 choices from $1,1+i,1-i$, with every ordered choice occurring once. Write $p$ for the number of non-unit choices and $j$ for the number of $1+i$ choices. Put $D=2j-p\bmod 8$. Thus $Z=2^{p/2-30}\zeta^D$. Substitution shows that cancellation is equivalent to
$
 2^{p/2-10}=\cos(D\pi/4)+\sin(D\pi/4).
$
The only possible pairs $(p,D)$ are $(20,0),(20,2),(21,1)$. Together they cancel
$
 N=\sum_{(p,D)}\binom{30}p\sum_{\substack{0\le j\le p\\2j-p\equiv D\bmod 8}}\binom pj
 =23\,276\,016\,192\,000
$
words. The second term in (5) therefore costs at most $3^{30}-N$.

### 6.2 Pair the two corrections on complementary bit strings

For a fixed $z$ write $P_z=\sum_t h_t D_z(t)s_t$. With $\bar z=1^5-z$ for the complementary bit string, the equality $\overline{D_{\bar z}(t)}=D_z(t)/d_t$ gives
$
 Y=\sum_z\left(
 \mu(-i)^{|z|}|z\rangle P_z+
 \bar\mu(-i)^{|\bar z|}|\bar z\rangle \overline{P_z}
 \right). \tag{6}
$
This is a sum over all 32 choices of $z$. The second term in each pair comes from the second summand of $f_t$ after changing the index from $z$ to $\bar z$.

We will use decompositions of $P_z$ into **real** stabilizers with coefficients $c$ satisfying $\bar c/c\in\{1,i,-1,-i\}$ for each nonzero $c$. Such a term and its conjugate cost just one stabilizer in (6). Indeed the relative phase on $|z\rangle,|\bar z\rangle$ is
$
 \frac{\bar\mu}{\mu}(-i)^{|\bar z|-|z|}\frac{\bar c}{c},
$
a fourth root of unity. Two distinct bit strings with equal magnitudes and such a phase give a stabilizer by CNOTs, translations and a phase gate.

In each group, three factors of $P_z$ equal $L(b)$ and the other three equal either $L(bd)$ or $L(b/d)$. Section 3 handles the fifteen $L(b)$ factors with $2^{15}$ real terms. For the other fifteen we give an explicit bound of $8\,151\,979$ terms with the required phases.

### 6.3 A fifteen-factor calculation

Split the fifteen positions into seven and eight in any fixed order. After taking out the real factors $b_{t_p}$, each letter contributes one of $1,i,-i$, all three exactly once in some order. If their products in the two groups are $i^r$ and $i^s$, respectively, with $r,s\in\{0,1,2,3\}$, write
$
 i^{r+s}=u_r+v_s+e_{rs},\qquad
 u=(-1,i,-1,-i),\quad v=(0,1+i,0,1-i).
$
By subtraction,
$
 (e_{rs})=
 \begin{pmatrix}
 2&0&0&0\\
 0&-2-2i&-2i&0\\
 0&-2i&2&2i\\
 0&0&2i&-2+2i
 \end{pmatrix}.
$
All nonzero entries of $u,v,e$ are real, imaginary, or on a diagonal of the complex plane. They have the required ratio to their conjugate. The numbers of words giving each product in the two groups are
$
 M=(547,547,546,547),\qquad Q=(1641,1640,1640,1640),
$
by convolution modulo four of the exponents $0,1,3$.

* For $u_r$, enumerate the first seven letters. Sum the other eight using $L(b)^{\otimes8}$, at cost $3^7 2^8=559\,872$.
* For $v_s$, enumerate the last eight letters where $s=1$ or $3$. This costs $(Q_1+Q_3)2^7=419\,840$.
* For $e_{rs}$, enumerate the individual words with nonzero entry. This costs $\sum_{e_{rs}\ne0} M_r Q_s=7\,172\,267$.

All omitted coefficients $b_{t_p}$ are real, as are the two terms of (3). The total is $8\,151\,979$. Equations (5) and (6) now give
$
 \chi(F^{\otimes5})\le 3^{30}-N+2^5\,2^{15}\cdot8\,151\,979
 = 191\,163\,085\,434\,553=H . \tag{7}
$

### 6.4 Passing to the exponent

Expand $C_{30}^{\otimes n}$ by the choice of the central term in each copy. If the $A$ branch occurs $j$ times, handle it in groups of five by (7). Use the original $3^6$ terms for each of at most four remaining $A$ branches. Summing over the other two branches gives
$
 \chi(C_{30}^{\otimes n})\le
 (3^6)^4\sum_{j=0}^n\binom nj1458^{n-j} H^{j/5}
 =(3^6)^4(1458+H^{1/5})^n .
$
One may contract these $n$ cats successively into one copy of $T$ as in Section 5. Even if a stabilizer in the joint decomposition is entangled across copies, all the contractions together take a stabilizer to a scaled stabilizer or zero. Hence $\chi(T^{\otimes(28n+1)})\le 2\chi(C_{30}^{\otimes n})$. Monotonicity by restriction of the extra bits to zero covers the other lengths. Taking the limit gives the claimed upper exponent. For a short rational comparison use
$
 2^5 H < 1437^5,\qquad
 4353^{125}<2^{1511}.
$
These imply $1458+H^{1/5}<4353/2<2^{1386/125}=2^{28\cdot0.396}$.

## Verification

Run from the repository root

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify.py
~~~

The verifier checks the six-bit expansion, the contraction phases, the two slices, (3), the two coefficient ratios, the cancellation count and the final integer inequality. It groups words by counts on each half, so it need not store $3^{22}$ terms. A separate calculation checks (4) on all inputs with two leaves. For Section 6 the verifier also checks the two correction formulas on small instances, the histogram calculation, the residual matrix, the phase condition and both integer comparisons.

The baseline is [QPG, Quantum 5, 606 (2021)](https://arxiv.org/abs/2106.07740), S0006 and S0007. I checked the ledger through S47921 and searched for subsequent exact T upper exponents and magic cat decompositions on 15 December 2026. This round reserves S47962–S48001 after the separate fixed-error PR. Its proof is awaiting independent review.
