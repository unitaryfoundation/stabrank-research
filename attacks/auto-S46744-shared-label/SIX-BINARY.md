# Six inputs with one binary output

**Theorem.** For a complex isomorphism $U$ from six qubits to $B\otimes C$, with $\dim B=2$ and $\dim C=32$, the 64 mixed ranks satisfy
~~~math
                         \sum_{S\subseteq[6]}r_S\ge729 .
~~~
Here $r_S$ is the rank across $`B,A_S^*`$ versus $`C,A_{\bar S}^*`$, where $A_S$ is the input space on $S$. Ordinary wires give equality since the two choices at each site contribute 1 and 2 in some order. Exchanging the outputs complements every cut.

In the [mixed flattening test](MIXED.md#1-mixed-flattenings), $M$ columns that remain product vectors on six inputs contribute at most $64M$ in total. A sum with independent output spaces can therefore contain at most $64M/729$ full pieces with this split, even with different complex identifications. This leaves the unrestricted exact lower exponent unchanged.

## 1. Mark a site in a triple

Write $F=[6]$. By [FIBERS.md](FIBERS.md), a cut of rank 64 suffices. Also exclude $r_S=2^{|S|-1}$ on a nonempty proper set. In that case factor the map through the rank at $S$ as in [TRANSFER.md, Section 2](TRANSFER.md#2-reductions-for-five-inputs). The wires on the other sites multiply the sum by $3^{6-|S|}$. Apply the result for [at most five inputs](FIVE-INPUTS.md) to the remaining factor.

By the two-by-two transpose argument in [FIBERS.md, Section 1.3](FIBERS.md#13-two-ways-to-get-a-full-cut), a singleton rank below 4 forces a full cut. Thus all singleton ranks are 4. Put $v_i=r_{\bar i}$, so $17\le v_i\le63$.

Choose a partition into two triples and mark one site $i$. Let $S$ consist of the other two sites in its triple, let $T$ be the opposite triple and write $`Si=S\cup\{i\}`$. Set
~~~math
 x=r_S,\qquad y=r_{Ti},\qquad w=r_{Si},\qquad z=r_T .
~~~
We have $3\le x\le8$, $9\le y\le32$ and $5\le w,z\le16$. If $x<8$ and $y<32$, then $x\ge6$ and $y\ge24$. If both triple ranks are below 16, each is at least 12. These last two facts follow from [disjoint relations](FIBERS.md#11-disjoint-relations) before any restriction.

## 2. Evaluation at the marked site

Let $W_L$ denote the support on $B$ and the input duals in $L$, of dimension $r_L$. Fix a generic evaluation at $i$. Denote its rank on $W_F\to W_{\bar i}$ by $a$. With $v=v_i$, put
~~~math
 m=32-a,\qquad e=v-a,\qquad 3a\ge32+v,\qquad a\le\min(32,v).
~~~
Thus $0\le m\le15$. For $L=S,T$ write $p=r_L$, $q=r_{Li}$, $f=r_{\bar L}$, $d=2^{5-|L|}$ and let $t_L$ be the evaluation rank on $W_{Li}\to W_L$.

| $L$ | $p$ | $q$ | $f$ | $d$ |
|---|---:|---:|---:|---:|
| $S$ | $x$ | $w$ | $y$ | 8 |
| $T$ | $z$ | $y$ | $w$ | 4 |

With $t=t_L$, the [evaluation inequality](FIBERS.md#12-evaluation-at-one-input) and [transfer](TRANSFER.md#1-what-a-partial-evaluation-preserves) give
~~~math
 t\le\min(p,q),\quad 3t\ge p+q,\quad d(q-t)\ge m,\quad p-t\le de.        \tag{1}
~~~
Call a site large when $v_i\ge25$. If either site in $S$ is large, then $y\ge13$ by moving its partner across the cut. If either site in $S$ is small, then $x\ge4$. Indeed if $x=3$, evaluating at either site of that pair maps dimension 3 to dimension 4 with rank at least $\lceil7/3\rceil=3$. By transfer, evaluation at that site on the full support is injective, forcing both complementary ranks to be at least 32.

## 3. Relations after restricting the output

Restricting $C$ can destroy injectivity. We count the dimensions of the kernel that the resulting relations require.

Consider any linear map $X\otimes Y\to B\otimes C'$ with $\dim B=2$. Let $A=\dim X$, $D=\dim Y$, and suppose the mixed ranks on $`B,X^*`$ and $`B,Y^*`$ are at most $P$ and $f$, respectively. For $P\le2A$ and $f\le2D$ the input kernel has dimension at least
~~~math
              (2D-f)\min\!\left(A-P,\frac{2A-P}{4}\right).              \tag{2}
~~~
The estimate is useful when $P<A$.

Write the two coordinate maps as $U_0,U_1$. The relations on $X$ are pairs $(x_0,x_1)$ satisfying $U_0(x_0,y)+U_1(x_1,y)=0$ for every $y$. They form a space of dimension at least $2A-P$. There are at least $2D-f$ dimensions of relations on $Y$. As in the disjoint relations proof, the input kernel contains
~~~math
                         x_0\otimes y_1-x_1\otimes y_0
~~~
for each pair of relations. Apply $U_0$ and $U_1$ separately and use both relation equations.

Put the relations on $Y$ in echelon form, ordering the $D$ positions first and the two components within each position. If a position has one pivot, contracting all the $X$ relations against that nonzero two-component vector gives at least $A-P$ dimensions of leading coefficients there. The contraction on $X\oplus X$ has kernel dimension $A$. With two pivots we obtain the sum of both coordinate projections of the $X$ relations. Its dimension is at least $(2A-P)/2$. This gives at least $(2A-P)/4$ per pivot. Distinct leading positions contribute independently, proving (2).

Now use [FIVE-INPUTS.md, Section 2](FIVE-INPUTS.md#2-how-many-relations-can-a-contraction-preserve). Its polynomial relation argument works in arbitrary dimensions. Here the initial full domain has dimension 32. There are $p-t$ local row relations in the polynomial basis, of positive degrees summing to at most $2t-q$. For $h\ge1$ the number of degrees at most $h$ is therefore at least
~~~math
               l=\max\left(0,p-t-\left\lfloor
                      \frac{3t-p-q}{h}\right\rfloor\right).
~~~
The restriction to $`Z_h\subseteq C^*`$ loses at most $he$ dimensions since the full pencil has $e$ basis relations. Each short local relation removes at least two independent coefficient rows. Thus the map to $`B\otimes Z_h^*`$ has rank at most $P=p-2l$ across the first mixed cut and at most $f$ across the second.

For $he<32$ the restricted map has input rank at least $2(32-he)$ by surjectivity of the original map. Put $A=32/d$, $D=2d$. Factoring the restricted tensor through its first mixed rank bounds the input rank by $2PD$. The input kernel has dimension at most $2he$. Applying (2) gives the two necessary tests
~~~math
 PD\ge32-he,\qquad
      (2D-f)\min(4(A-P),2A-P)\le8he.                                 \tag{3}
~~~
Use $h=1,2,3$.

## 4. One kernel seen in ten projections

Keep $i$ fixed. The $m$-dimensional kernel of evaluation on $W_F$ has a fixed one-dimensional factor at $i$. Remove that factor and take a basis in echelon form on $`B\otimes A_{\bar i}^*`$ with lexicographic binary pivots. For every opposite triple $T$, contract the other two sites. The resulting vectors, with the fixed factor restored, lie in the kernel of $W_{Ti}\to W_T$. Their span has dimension at least the number of distinct projected pivots on $B,T$. Indeed, for each leading word choose the two contractions fixing its deleted bits. The other terms that survive still come later in the projected order.

Let $F(n,k,j)$ be a lower bound on the sum of the numbers of distinct projections of $j$ binary words on $n$ bits onto all $k$-sets. Set $F=0$ for $j=0$ or $k$ outside $[0,n]$, and $F(n,0,j)=1$ for $j>0$. For $1\le k\le n$ minimize over $r+s=j$ with $0\le s\le r\le 2^{n-1}$. Take
~~~math
 F(n,k,j)=\min_{r,s}
 \big[F(n-1,k,r)+F(n-1,k-1,r)+F(n-1,k-1,s)\big].
~~~
Split the words by the last bit. Projections omitting it contain the projections of the larger class, and those retaining it add the two counts. The $B$ bit is always retained. Split on it first, giving
~~~math
 \begin{aligned}
 H(m)&=\min_{0\le j\le m}\big[F(5,3,j)+F(5,3,m-j)\big],\\[2pt]
 \sum_{T\subseteq\bar i,\ |T|=3}\min(m,y-t_T)&\ge H(m).
 \end{aligned}                                                        \tag{4}
~~~
The cap at $m$ is valid because there are only $m$ original pivots. For $m=10,\ldots,15$ the lower bounds are $47,50,51,54,55,56$.

## 5. Counting the cuts

There are ten partitions into triples and six choices of the marked site in each. For every choice use the integer
~~~math
 \begin{aligned}
 L={}&10\big[58+6v+15(x+y)+10(w+z)\big]\\[2pt]
     &+7\,\mathbf1_{\{m\ge10\}}\big[H(m)-10\min(m,y-t_T)\big].
 \end{aligned}
~~~
The mean of the first line over the 60 choices is ten times the rank sum. The two ends and the six singletons contribute $2+32+6\cdot4=58$. The six complementary singleton ranks, fifteen pairs with their complements, and ten pairs of triples account for the other coefficients. At a fixed marked site the second line sums to at most zero by (4). Its coefficient 7 is a convenient choice of weight. Thus the sum of the 60 scores is at most 600 times the rank sum.

For an ordered pair of triple ranks $w,z$, specify whether the marked site is large and how many of its two partners are large. Minimize $L$ subject to the tests in Sections 1–3. All variables are bounded integers. The search includes 893,595 local assignments before the large-site conditions on the partners. Holding $w,z$ fixed, add the six minima for a partition. For its second triple use the reversed order of $w,z$. Different marked sites may minimize at incompatible values of the other ranks, which only lowers the estimate.

Minimizing over $w,z$ gives this lower bound on the sum of six scores in one partition. Rows and columns count the large sites in the two triples.

| | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 0 | 43857 | 43750 | 43478 | 43086 |
| 1 | 43750 | 44008 | 44306 | 43744 |
| 2 | 43478 | 44306 | 45232 | 44670 |
| 3 | 43086 | 43744 | 44670 | 45087 |

If there are $N$ large sites in total, the entry at $i,N-i$ has weight $\binom{N}{i}\binom{6-N}{3-i}$ when counting both orders of every partition. For $N=0,\ldots,6$ the weighted sums are
~~~math
           877140,\ 875000,\ 875920,\ 883680,\ 892736,\ 893400,\ 901740.
~~~
All exceed $1200\cdot729=874800$. This proves the claim under the reductions in Section 1 and hence in general.

## Reproduction

[verify_six_binary.py](verify_six_binary.py) computes the local minima and the table with integer arithmetic. As a separate check, [audit_six_binary.cpp](audit_six_binary.cpp) enumerates all 20,358,520 multisets of the six complementary ranks, keeping each value between 17 and 63. It checks the projection bounds over all sets of binary words closed under changing a 1 to a 0. It suffices to check these sets because compressing a coordinate leaves projections omitting it fixed, and on each fiber of a projection retaining it the compressed set occupies at most as many bit values as before. Repeated compression terminates by decreasing the total Hamming weight.

The independent lower bounds times 600, grouped by the number of large sites, are
~~~math
           439070,\ 438200,\ 439488,\ 443334,\ 447540,\ 447900,\ 452070.
~~~
From the repository root run

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_six_binary.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 c++ -O3 -std=c++17 attacks/auto-S46744-shared-label/audit_six_binary.cpp -o /tmp/audit_six_binary
python3 -u scripts/run_capped.py --gib 1 --floor 10 /tmp/audit_six_binary
~~~
