# Four input qubits with an arbitrary invertible change of basis

Write $A=\bigotimes_{i=1}^n A_i$, with $\dim A_i=2$, $D=2^n$, $bc=D$. Consider an arbitrary complex isomorphism
~~~math
         U:A\longrightarrow B\otimes C,\qquad
         \dim B=b,\quad\dim C=c.
~~~
For $S\subseteq[n]$ let $r_S$ be the rank across $`(B,A_S^*)\mid(C,A_{\bar S}^*)`$ of its tensor. Define $W_S\subseteq B\otimes A_S^*$ as the span of the contractions on the second side. Thus $\dim W_S=r_S$. The following estimate needs no assumption about a Clifford basis or a product basis at the input.

**Theorem.** For $n\le4$,
~~~math
                           \sum_{S\subseteq[n]}r_S\ge3^n.               \tag{1}
~~~
Equality holds for the ordinary placement of the input wires between the outputs. The result tensorizes over disjoint groups of at most four inputs, allowing arbitrary changes of basis at the two combined outputs.

Here is the implication for [mixed flattenings](MIXED.md). If the configuration has $m$ product columns and the first map preserves their product form, a degeneration to $h$ full rectangular pieces with independent spaces at $B,C$ gives
~~~math
                           h\le m(2/3)^n .                              \tag{2}
~~~
Indeed each input column costs at most $2^n$ in the sum of ranks. Each full piece contributes at least $3^n$ by (1) and the ranks add. The full pieces can use different identifications at $A$ and different splits $bc=2^n$. The argument also works if the first map converges to an invertible map, by undoing it on the limit. For larger $n$ the same conclusion holds under the tensor product condition above, with possibly different groupings for different pieces. This bounds the count for that method. It leaves open unrestricted changes on the source along a degenerating sequence, arbitrary outputs at larger block size and the exact lower exponent itself.

## 1. Rank facts valid at all lengths

The end ranks are $b,c$. Moving one qubit across a cut changes a rank by at most a factor two in either direction, by splitting each summand in a matrix rank decomposition. Thus if $r_T=D$ for some $T$, then
~~~math
        \sum_S r_S\ge D\sum_S 2^{-|S\triangle T|}=3^n.
~~~
We call this a full cut. Also $r_S\ge b/2^{|S|}$ and $r_S\ge 2^{|S|}/b$ from the two endpoints.

### 1.1. Disjoint relations

Suppose first that $b=2$. Write $U=(U_0,U_1)$ with maps to $C$. A relation on $S$ is a pair $x_0,x_1\in A_S$ satisfying
~~~math
               U_0(x_0\otimes z)+U_1(x_1\otimes z)=0
                     \qquad(z\in A_{\bar S}).
~~~
These form the annihilator of $W_S$, of dimension $2\dim A_S-r_S$.

If disjoint $S,T$ both admit a nonzero relation, every relation on either set has the same one-dimensional support in $B^*$. Indeed, take a relation $x$ on $S$ and $y$ on $T$. Substitution shows that both $U_0$ and $U_1$ kill
~~~math
                 (x_0\otimes y_1-x_1\otimes y_0)\otimes z
~~~
for every $z$ on the unused inputs. For instance the two terms after applying $U_0$ both equal $-U_1(x_1\otimes y_1\otimes z)$. Injectivity forces $x_0\otimes y_1=x_1\otimes y_0$. For nonzero pairs this says exactly that they are pure with the same $B^*$ direction. Fixing either relation proves the assertion for the two spaces.

Each row of $U$ in a nonzero direction has kernel of dimension $D/2$. A space of $d$ relations in a fixed direction on $S$ puts $d\dim A_{\bar S}$ vectors of a basis in that kernel. Thus in this case
~~~math
              r_S\ge\tfrac32\dim A_S,\qquad
              r_T\ge\tfrac32\dim A_T .                                  \tag{3}
~~~
The same argument works for arbitrary factor dimensions and uses only the two coordinates of the distinguished binary leg.

For arbitrary $b$ there is a determinant version. Choose $b$ disjoint sets and one relation $(x_{i1},\ldots,x_{ib})$ on the $`i`$th set. Then
~~~math
               \sum_{\pi\in S_b}\operatorname{sgn}(\pi)
                          \bigotimes_i x_{i,\pi(i)}=0.                  \tag{4}
~~~
To see this, apply $U_j$ with unused inputs fixed. In each summand take the unique $`i`$ with $\pi(i)=j$. Replace the term using the relation on $`i`$ by the negative sum over columns $l\ne j$, changing the row map to $U_l$ and the $`i`$th factor to $x_{il}$. The terms cancel in pairs by exchanging the assignments of $j,l$ in the original permutation. Injectivity gives (4). In particular one cannot obtain independent row directions by separately evaluating the $b$ relations.

### 1.2. Evaluation at one input

For $i\notin S$ put $`z=r_{S\cup\{i\}}`$ and $q=r_S$. Contracting $`W_{S\cup\{i\}}`$ on $A_i^*$ gives a pencil of maps to $W_S$ whose images together span $W_S$. If $a$ is its generic rank then
~~~math
                              3a\ge z+q.                              \tag{5}
~~~
Take two independent generic evaluations $F,G$. Then $G(\ker F)\subseteq\operatorname{im} F$. To verify this, put $F$ in rank normal form and inspect the linear coefficients of the minors of size $a+1$ of $F+tG$ consisting of the pivot block, one extra row and one extra column. They vanish because the generic rank is maximal. The restriction of $G$ to $\ker F$ is injective since the joint kernel is zero. The intersection of the images has dimension $2a-q$, so $z-a\le2a-q$.

In particular $q\ge2z-2$ implies a generic evaluation is injective. For every $R\supseteq S$ not containing $`i`$ the same evaluation is then injective on $`W_{R\cup\{i\}}`$, which lies in $`W_{S\cup\{i\}}\otimes A_{R\setminus S}^*`$. Hence
~~~math
              r_{R\cup\{i\}}\le r_R.                                  \tag{6}
~~~
In general the same reasoning gives $`r_{R\cup\{i\}}-r_R\le (z-a)2^{|R\setminus S|}`$ by bounding the kernel dimension.

### 1.3. Two ways to get a full cut

Let $X=A_S$, $Y=A_{\bar S}$ with $\dim X=b$ and $\dim Y=c$. Then $r_S$ is the number of summands in a shortest expression $U=\sum_j M_j\otimes N_j$ with square factors. Transposing every $M_j$ gives a matrix of rank $r_{\bar S}$.

* If $r_S\le2$, the transposed matrix is invertible. Indeed for a dense open set of two-term expressions the second pair of factors is invertible. Factoring it out reduces the determinant to a determinant of $I+M\otimes N$, unchanged by transposing $M$ since a matrix is similar to its transpose. On factoring in the transposed expression the order in $M$ may reverse, which gives similar matrices. The determinant identity extends by polynomiality.
* If $b=2$ and $r_S\le3$, the $M_j$ lie in a hyperplane of two-by-two matrices. Its defining functional has rank one or two. By common row and column changes the hyperplane consists either of matrices with one specified diagonal entry zero or of symmetric matrices. In the first case invertibility requires both off-diagonal blocks of size $c$ to be invertible and transposition interchanges them. In the second case transposition fixes every first factor. Common row and column changes preserve both ranks.

These arguments use square dimensions in the displayed matrix expression. The rank of a general sum can change under transposition on one factor.

## 2. A factorization criterion

Write $X=A_S$, $Y=A_{\bar S}$, with no size restriction on either. Set $r=r_S$ and $s=r_{\bar S}$. We prove two statements.
* If $r<b$, then $s\ge c+\lceil c/(\dim X-1)\rceil$.
* If $r\le b$ and $s\le c$, then in fact $r=b$, $s=c$ and $U$ splits, up to changes of basis on $B,C$, as the tensor product of an isomorphism on $X$ and one on $Y$. The first isomorphism has two output dimensions equal to some $h$, so $\dim X=h^2$.

The first assertion has a nonempty premise only for $\dim X>1$. Use
$`H=W_S\subset X^*\otimes B`$ and let $`K\subset X^*\otimes C`$ be the other contraction space, of dimension $s$. For $x\in X$ write $H(x),K(x)$ for the images in $B,C$. Choose $x$ making both dimensions maximal. For all $x'\in X$, evaluation at $x'$ maps $\ker(H\to H(x))$ into $H(x)$ by the minor argument of Section 1.2.

For each $y\in Y$, write $T(x,y)=U(x\otimes y)$ as a map $`C^*\to B`$. Modulo $H(x)$, the values $T(x',y)$ depend by a fixed linear map on the values $T(x,y)$. They therefore lie in $(B/H(x))\otimes K(x)$. All $T(x',y)$ span $B\otimes C$, so either $H(x)=B$ or $K(x)=C$.

If $r<b$, the second alternative holds. Projecting the $`B`$ factor modulo $H(x)$ also puts the tensors $T(\cdot,y)$ in $(B/H(x))\otimes\ker(K\to K(x))$. The coefficient vectors in $C$ of this kernel must span $C$. They come from $s-c$ vectors of $X^*\otimes C$ vanishing on $x$. Hence $(s-c)(\dim X-1)\ge c$.

For the second assertion take $r\le b,s\le c$. The preceding argument in each orientation gives equality in both. Whichever evaluation is onto is an isomorphism. Its inverse shows that evaluation on the other side is onto as well, since otherwise all the $T(x',y)$ would miss some directions on that side.

Choose a basis $x_1=x,x_2,\ldots$ of $X$. The two inverse evaluations give endomorphisms $M_i$ of $`B`$ and $N_i$ of $`C^*`$ with
~~~math
        T(x_i,y)=M_i Z_y=Z_y N_i,\qquad Z_y=T(x,y).
~~~
View $`B,C^*`$ as modules for the free algebra with these operators as the actions of the generators. Every $`Z_y`$ intertwines them. Choose any simple quotient $`L`$ of $`B`$. The induced maps $`C^*\to L`$ have zero joint kernel, since the $M_i Z_y$ span every map $`C^*\to B`$. Thus $`C^*`$ embeds in a finite direct sum of copies of $`L`$. The images of the $`Z_y`$ span $`B`$ since $Z_y N_i$ span every map as well. So $`B`$ is a quotient of a sum of copies of $`C^*`$.

Submodules and quotients of a direct sum of copies of a simple module are sums of copies of the same simple module. Consequently $B=L\otimes B'$, $C^*=L\otimes C'$ with the algebra acting only on $`L`$. By Schur's lemma over $\mathbb C$, $Z_y=I_L\otimes R_y$. It follows that $T(x',y)=M(x')\otimes R_y$ with $M(x')\in\operatorname{End}(L)$. Both linear factors must be isomorphisms onto their matrix spaces, because their tensor product is. Taking $h=\dim L$ proves the claim.

## 3. The cases through four inputs

We may exchange $B,C$ and replace every cut by its complement. Assume $b\le c$. If $b=1$, there is a full cut. There is also a useful reduction when some $`r_{\bar{\{i\}}}=c/2`$. The support on $C\otimes A_i^*$ then has dimension $c/2$. Evaluation gives a factorization through $A_i\otimes\mathbb C^{c/2}\to C$. This last map must be onto by the $C$ flattening and hence is invertible. Undoing it splits off a wire from $A_i$ to $C$ and leaves an isomorphism on the other inputs. The analogous rule for $`r_{\{i\}}=b/2`$ splits off a wire to $`B`$. A split multiplies the sum of ranks by three, so we may exclude these cases by induction.

### 3.1. One binary output

Let $b=2$. In the absence of a full cut every singleton has rank four by Section 1.3. This already suffices for $n=2$. For $n=3$ the end ranks are 2 and 4. Each pair has rank at least 3 by the reduction. Thus the sum is at least $6+12+9=27$.

For $n=4$ we have end ranks 2 and 8, singleton ranks 4, and triple ranks at least 5. Group the six pairs into three complementary pairs of sets. If both ranks in a group are less than 8 then each is at least 6 by (3). Otherwise their sum is at least 12 unless one rank is at most 3. Call a set of two sites with rank at most 3 a low pair. Each group with a low pair still contributes at least $8+2=10$.

If $`\{i,j\}`$ is low, apply (6) with $`S=\{j\}`$, $z\le3$, $q=4$ and $`R=\bar{\{i\}}`$. It gives $`r_{\bar{\{i\}}}\ge r_{[4]}=8`$, and likewise for $j$. There are at most three low pairs. If there are $k$ of them, they meet at least $k$ distinct sites. We get
~~~math
          \sum_S r_S\ge 10+16+(4\cdot5+3k)+(3\cdot12-2k)\ge82.
~~~

### 3.2. Two outputs of dimension four

Now $b=c=4$ and $n=4$. Again assume no full cut and no wire to split off. For each $`i`$, write $`p_i=r_{\{i\}}`$ and $`q_i=r_{\bar{\{i\}}}`$. They are at least 3. If both are less than 8, they are both at least 6. This follows by applying (3) to the isomorphism $`B^*\otimes C^*\to A_i^*\otimes A_{\bar{\{i\}}}^*`$ with the two disjoint input factors $`B^*,C^*`$.

At most one $p_i$ can equal 3. Indeed if $p_i=3$, evaluating $`W_{\{i\}}`$ generically on the $`i`$th input is injective by (5) with $z=3,q=4$. Its image is a three-dimensional subspace of $`B`$ that varies with the evaluation, since those images span $`B`$. If $p_j=3$ as well, choose independent generic evaluations at $`i`$ and $j$. Their three-dimensional images are distinct. Evaluation on both inputs is injective on $`W_{\{i,j\}}`$, since the first evaluation is injective there by (6) and the result lies in $`W_{\{j\}}`$. The image lies in the intersection of the two three-dimensional spaces, so $`r_{\{i,j\}}\le2`$. Section 1.3 would give a full cut. Interchanging the output roles shows that at most one $q_i$ can equal 3. Thus
~~~math
                         \sum_i(p_i+q_i)\ge4\cdot12-2=46 .
~~~

For a pair of complementary two-site sets let the ranks be $r,s$. Both are at least 3 by Section 1.3. If one is 3, the other is at least $4+\lceil4/3\rceil=6$ by Section 2. If both are 4, that section splits the map into a product on the two sets. The two-input result gives a rank sum of at least $9^2=81$ in that case. In all other cases $r+s\ge9$. Including the endpoints gives
~~~math
                      \sum_S r_S\ge8+46+3\cdot9=81 .
~~~
This finishes (1).

## 4. Checks

`verify_fibers.py` checks the integer counts and computes all mixed ranks by integer elimination for every permutation through three inputs with $b=2$. It also samples 4,096 permutations and 96 invertible integer matrices for each nontrivial four-input split. The examples include transformations without any full cut. The proof for arbitrary complex coefficients is in Sections 1–3.
