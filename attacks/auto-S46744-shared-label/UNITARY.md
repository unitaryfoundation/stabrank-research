# A sharp sum of ranks for a unitary with one binary output

Let $U$ carry $n$ qubits unitarily to $`B\otimes C`$, where $`\dim B=2`$ and $`\dim C=2^{n-1}`$. For $`S\subseteq[n]`$ let $`r_S`$ be the rank of its matrix with row labels $`B,S`$ and column labels $`C,\bar S`$. We allow arbitrary entangling gates in $U$.

**Theorem.** The $`2^n`$ ranks satisfy
~~~math
                       \sum_{S\subseteq[n]}r_S\ \ge\ 3^n .
                       \tag{1}
~~~
Equality holds exactly when $U$ sends one input to $B$ by a one-qubit unitary and the remaining inputs to $C$ by an independent unitary. Each rank is unchanged by invertible basis changes within the two outputs or within single inputs. Thus the inequality and the corresponding equality criterion also apply after any such changes.

More precisely, pull the three Pauli operators at $B$ back to the inputs and expand them in Pauli strings. If $m$ is the sum of the squared magnitudes of the coefficients on strings of weight at least three, the right hand side of (1) can be replaced by $`3^n(1+m/54)`$. We use Pauli strings of norm one in the normalized Hilbert–Schmidt norm.

In [the full-piece test](MIXED.md#1-mixed-flattenings), if the first map keeps the $M$ columns in product form, each column contributes at most $`2^n`$ to the sum. Thus there can be at most $`M(2/3)^n`$ full pieces of the above kind sharing the first register. Either order of the two outputs works. The argument also allows products on disjoint groups, since the sum multiplies. This extends the unitary case of [the six-input result](SIX-BINARY.md) to all lengths. The case of arbitrary complex isomorphisms at all lengths remains open. This obstruction leaves the lower exponent for exact stabilizer rank unchanged.

We first give an inequality at a single cut, in arbitrary dimensions. It relates a matrix rank to the Hilbert–Schmidt weights of the operators at one output that are visible on each side of the input cut.

## 1. The inequality for a single cut

Write the inverse unitary as
~~~math
 W:B\otimes C\longrightarrow Y\otimes X,\qquad
 \dim B=b,\quad\dim C=c,\quad\dim Y=l,\quad\dim X=d,\quad bc=ld.
~~~
Use the same letters for spaces and their index sets. Let $r$ be the rank of the matrix $`M_Y`$ with entries
~~~math
 (M_Y)_{y i,x j}=W_{y x,i j},\qquad i\in B,\quad j\in C.
~~~
Taking the inverse only conjugates the entries in the cut matrix of $U$. Use $`M_X`$ for the other ordering with rows $`x i`$.

Take an orthonormal basis of traceless matrices $`L_a`$ on $B$ in the normalized Hilbert–Schmidt inner product. Expand $`W(L_a\otimes I_C)W^*`$ in orthonormal product bases on $`Y,X`$ including the identities. Let $w$ be the total squared coefficient mass on terms with identity on $X$, summed over $a$. Let $u$ be the analogous mass with identity on $Y$. Put $`v=b^2-1-w`$, the mass of terms acting nontrivially on $X$.

**Claim.** With unnormalized Frobenius norm $`\|\cdot\|_F`$ in the proof,
~~~math
       \frac{br}{l}-1\ \ge\
       \frac{2}{b^2}\left(v+\frac{bl}{r}u\right)
       \ \ge\ \frac{2}{b^2}(v+u).
       \tag{2}
~~~
We will keep the first inequality for the equality case of (1). The second uses $`r\le bl`$.

For the calculation, put $`F=M_YM_Y^*/(bd)`$ and $`G=M_XM_X^*/(bl)`$. Then
~~~math
       1+w=\frac{b^3}{l}\|F\|_F^2,\qquad
       1+u=\frac{b^3}{d}\|G\|_F^2 .                         \tag{3}
~~~
Indeed, including the identity on $B$ adds one. We can now use normalized matrix units $`\sqrt b\,|i\rangle\langle j|`$ as basis. Projecting onto identity on $X$ amounts to tracing over $X$ and dividing by $d$. The resulting blocks are $`b\sqrt b`$ times the $`(i,j)`$ blocks of $F$. Squaring and dividing by $l$ proves the first identity. Interchanging $`Y,X`$ proves the other.

## 2. Factoring at the cut

Take a rank factorization through a space $Z$ of dimension $r$ so that
~~~math
 W_{y x,i j}=\sum_{z\in Z} A_{y,i z}E_{z x,j},\qquad
 \operatorname{Tr}_X EE^*=d I_Z .
~~~
This is obtained by taking the right singular vectors of $`M_Y`$ as rows of the second factor, scaled by $`\sqrt d`$. Thus $`W=(A\otimes I_X)(I_B\otimes E)`$. Taking the partial trace over $X$ of $`WW^*=I`$ gives $`AA^*=I_Y`$.

Define
~~~math
 \begin{aligned}
 P&=A^*A,\qquad Q=I-P,\qquad H=\operatorname{Tr}_B P,\\
 K&=\operatorname{Tr}_B Q=b I_Z-H,\qquad J=H-\tfrac b2 I_Z,\qquad
 D=EE^*-I_{Z\otimes X}.
 \end{aligned}
~~~
Here $`P,Q`$ are complementary projections. In products lift operators to the displayed spaces by identity factors. In particular, $`PDP`$ uses $`I_B\otimes D`$ and $`J D`$ uses $`J\otimes I_X`$.

The nonzero eigenvalues of $F$ are those of $`H/b`$. Indeed the first factor of $`M_Y`$ has rows $`y i`$, columns $z$ and Gram matrix $H$, while the other factor has orthogonal rows of squared norm $d$. Since $`\operatorname{Tr}H=l`$, equations (3) give
~~~math
      v=\frac b l\operatorname{Tr}(HK),\qquad
      br-l-\frac{2l}{b^2}v=-\frac2b\operatorname{Tr}(JK).       \tag{4}
~~~

Unitarity gives two more identities. Multiplying $`WW^*=I`$ by the two copies of $`A^*,A`$ gives $`PDP=0`$. Tracing $`W^*W=I`$ over $B$ gives $`E^*HE=b I_C`$. Multiplying the latter by $`E,E^*`$ gives $`(I+D)H(I+D)=b(I+D)`$, hence
~~~math
                DHD=K-JD-DJ,\qquad \operatorname{Tr}_X D=0.       \tag{5}
~~~

## 3. A sum of squares

Put $`V=QDQ`$ on $`B\otimes Z\otimes X`$, and let $`V_0`$ be its part traceless on $B$,
~~~math
              V_0=V-\frac1b I_B\otimes\operatorname{Tr}_B V.
~~~
Since $`PDP=0`$, we have $`V=I_B\otimes D-PD-DP`$. Taking traces gives
~~~math
 \operatorname{Tr}_B V=-(JD+DJ),\qquad
 \|V\|_F^2=\operatorname{Tr}(VD)=-2\operatorname{Tr}(JD^2).
~~~
For the second equality use $`Q^2=Q`$ and cyclicity.

Taking the trace of (5) against $J$ and using $`\operatorname{Tr}_X D=0`$ gives
~~~math
 \begin{aligned}
 -d\operatorname{Tr}(JK)
   &=-\tfrac b2\operatorname{Tr}(JD^2)-\operatorname{Tr}(JDJD)\\
   &=\tfrac b4\|V_0\|_F^2+\tfrac14\|JD-DJ\|_F^2 .
 \end{aligned}                                                    \tag{6}
~~~
Here $`4\operatorname{Tr}(JDJD)=\|JD+DJ\|_F^2-\|JD-DJ\|_F^2`$ and $`\|V_0\|_F^2=\|V\|_F^2-\|\operatorname{Tr}_B V\|_F^2/b`$.

It remains to identify the part of $`V_0`$ visible on $`B,X`$. For a $B$ block $`P_{ij}`$, $`\operatorname{Tr}_Z P_{ij}=(l/b)\delta_{ij}`$ by tracing $`E^*P_{ij}E=\delta_{ij}I_C`$ and using $`\operatorname{Tr}_X EE^*=dI_Z`$. The definition of $G$ therefore gives
~~~math
       G_{ij}=\frac{1}{b^2}\delta_{ij} I_X+
                    \frac{1}{bl}\operatorname{Tr}_Z (P_{ji}D).
~~~
The second term is traceless in the $B$ indices because $`\operatorname{Tr}_B G=I_X/b`$ by $`WW^*=I`$. We can interchange $`P_{ji},D`$ under the trace on $Z$ because $`P_{ji}`$ acts only on $Z$. Thus, ordering the registers as $`B,X`$ and transposing the $B$ indices,
~~~math
 G-\frac1{b^2}I_{B\otimes X}
       =-\frac1{2bl}(\operatorname{Tr}_Z V_0)^{\mathsf T_B}.
~~~
This transpose preserves Frobenius norm. From (3),
~~~math
                  u=\frac b{4dl^2}\|\operatorname{Tr}_Z V_0\|_F^2.       \tag{7}
~~~

Combining (4), (6) and (7) proves the exact identity
~~~math
\begin{aligned}
 2d\left[br-l-\frac{2l}{b^2}
          \left(v+\frac{bl}{r}u\right)\right]
  &=\left\|V_0-\frac{I_Z}{r}\otimes\operatorname{Tr}_Z V_0\right\|_F^2\\
  &\quad+\frac1b\|JD-DJ\|_F^2 .
\end{aligned}                                                        \tag{8}
~~~
In the first term the identity acts at the original $Z$ position. This proves (2).

## 4. Counting the cuts

Now take $`b=2`$, $`Y=S`$, $`X=\bar S`$, so $`l=2^{|S|}`$. Include each site independently in $S$ with probability $`2/3`$. Then
~~~math
                   \mathbb E\frac{r_S}{l}
                     =\frac1{3^n}\sum_S r_S.
~~~
In (2) each squared Pauli coefficient on a string of weight $`j\ge1`$ contributes to the expectation of $`v+u`$ with multiplier
~~~math
                        1-(2/3)^j+(1/3)^j .
~~~
The string contributes to $v$ if it meets $`\bar S`$ and to $u$ if it lies in $`\bar S`$. The multiplier is $`2/3`$ at $`j=1,2`$ and at least $`2/3+2/27`$ for $`j\ge3`$, by consecutive differences. The total squared mass is three. Thus (2) gives
~~~math
       \mathbb E\frac{r_S}{l}\ge\frac12+\frac14\mathbb E(v+u)
                      \ge 1+\frac{m}{54}.
~~~

If (1) is an equality, every cut must attain equality in both inequalities in (2), since every cut has positive probability. In particular if $`u>0`$ then $`r_S=2l`$, so $`v+u=6`$. Both $`v,u`$ are at most three. Thus whenever any string is supported inside $`\bar S`$, **all** nonzero strings are supported inside $`\bar S`$. Taking $`\bar S`$ equal to each support in turn shows that all supports coincide. Their size is at most two since $`m=0`$.

A common support of size two is impossible. The commutator of two Pauli strings of full weight on two sites is zero or a multiple of a string on just one site. But two of our conjugated Pauli operators have commutator $`2i`$ times the third. Thus the common support is a single qubit. The conjugated Pauli matrices on that qubit are related to the original ones by a unitary change of basis, as one sees by diagonalizing the third and adjusting a phase in the first. After that change and ordering the chosen input first, the map commutes with every matrix on the first qubit and hence acts independently on the other qubits. Conversely, routing site $i$ to $B$ gives $`r_S=2^{|S|+1-2\mathbf 1_{i\in S}}`$ and attains (1).

## 5. Arbitrary weights on a permutation

Suppose the columns of $U$ are independently rescaled basis vectors, with each basis vector used once. The weights need only be nonzero complex numbers. Inequality (1) still holds.

At any cut each column has one or two nonzero entries, or none. If there are two, the two row labels have opposite $B$ bits. In the left kernel a singleton forces one coordinate to zero. A doubleton determines one coordinate from the other by a nonzero ratio. Form a graph on rows with the doubletons as edges. Each connected component contributes at most one dimension to the kernel, and zero if it meets a singleton. With all weights equal to one these bounds are attained by assigning opposite signs on the two parts. Thus restoring arbitrary nonzero weights can only increase each rank from its value for the permutation.

Equality again implies independent routing of a single input. The permutation itself must have equality, so after swapping indices it sends $`(a,z)`$ to $`(a,\pi(z))`$. At the cut containing just the routed input the rank for the permutation is one. Keeping this rank forces the two rows of weights indexed by $a$ to be proportional.

## Checks

The verifier computes (2) directly from the two matrices in (3), without using (8). For Gaussian integer examples it lower-bounds the rank by reduction modulo 65537. A lower bound on $r$ suffices since the left side of (2) increases and the right side decreases with $r$. For permutations it uses the incidence rank in Section 5. It recovers the total mass at every Pauli support by inclusion-exclusion and tests the strengthened bound and equality criterion.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_unitary.py --all
~~~

The full check covers 498 Gaussian integer cuts, all 40,346 permutations through three qubits and 100 further examples on four through seven qubits. At one, two and three qubits respectively 2, 8 and 144 permutations attain equality. These finite checks supplement the dimension-independent proof.
