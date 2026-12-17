# The 4 by 8 split for five input qubits

**Theorem.** Let $U$ be any complex linear isomorphism from five qubits to $B\otimes C$, with $\dim B=4$ and $\dim C=8$. The sum of its 32 mixed ranks is at least **243**. The ordinary placement of wires attains the bound.

Together with [the 2 by 16 split](TRANSFER.md), this covers every split of five qubits. A one-dimensional output gives a full cut. The result limits the number of full rectangular pieces in [the mixed flattening test](MIXED.md#1-mixed-flattenings) when the source columns remain product vectors. It leaves the unrestricted exact lower exponent unchanged.

The proof has two parts. Sections 1–3 derive constraints on the ranks. Section 4 checks a finite list of integers. The check covers arbitrary complex coefficients. It never enumerates changes of basis.

## 1. Evaluations and restrictions

Use $W_S$ and $r_S=\dim W_S$ as in [FIBERS.md](FIBERS.md). Thus $W_S$ is the support on $B$ and the duals of the inputs in $S$. Write $F$ for all five sites, $\bar S$ for a complement in $F$, and $Si$ for adjoining site $i$. The transpose of $U$ identifies $`C^*`$ with $W_F$ and gives an isomorphism
~~~math
                  B^*\otimes W_F \longrightarrow A_F^*
~~~
by contraction, where $A_S$ denotes the tensor product of the inputs in $S$.

Fix $i$. For $S$ omitting $i$, let $a_S$ be the generic rank of evaluation from $W_{Si}$ to $W_S$ at this site. Put
~~~math
              k_S=r_{Si}-a_S,\qquad d_S=r_S-a_S .
~~~
They are the kernel dimension and the codimension of the image. For $R$ containing $S$ and omitting $i$, the [evaluation lemma](FIBERS.md#12-evaluation-at-one-input) and [transfer lemma](TRANSFER.md#1-what-a-partial-evaluation-preserves) give
~~~math
 k_S+d_S\le a_S,\qquad k_R\le 2^{|R|-|S|} k_S,\qquad
 d_S\le 2^{|R|-|S|} d_R.                                             \tag{1}
~~~
Interchanging $B,C$ transposes the evaluated matrix and replaces $S$ by $\overline{Si}$. This exchanges the two defects.

**Restricting the second output.** Take a $D$-dimensional subspace of $`C^*`$, $D>0$. The transpose remains injective on $`B^*`$ times that subspace. At any site $j$ let $p,q$ be upper bounds on its ranks at $j,\bar j$. Then $p\ge2$. If $p<8$ and $q<2D$ we have
~~~math
            p\ge4,\qquad q\ge D,\qquad (p-4)(q-D)\ge 4D-16.            \tag{2}
~~~
The bound $p\ge2$ follows by moving the qubit from the cut of rank 4 at $B$. For the others apply [disjoint relations](FIBERS.md#11-disjoint-relations) with the qubit at $j$ as the binary output and the two inputs of dimensions $4,D$ as the disjoint factors. The argument there uses only injectivity. There are relations on both factors, of dimensions at least $8-p,2D-q$. They have the same binary direction. Evaluating in that direction makes the map factor through input quotients of dimensions at most $p-4$ and $q-D$. This evaluation has rank at least $4D-16$ since removing one binary coordinate loses at most 16 dimensions. This proves (2).

## 2. How many relations can a contraction preserve?

We need the following facts about relations between the rows of a matrix pencil. They hold in all dimensions.

Let $L(t)=M+tN$ act from a space of dimension $z$ to one of dimension $p$, with generic rank $a$. Suppose the two maps have zero joint kernel and their images together span the target. These conditions hold for each evaluation above. Consider the polynomial rows $v(t)$ satisfying $v(t)L(t)=0$.

There is a polynomial basis of such rows whose leading coefficients are independent. In degree $h$ consider the space of possible coefficients at $t^h$ in solutions of degree at most $h$. These spaces increase by multiplication by $t$. At each degree extend the previous basis of coefficients and pick solutions for the new vectors. Subtracting leading terms shows that every solution of degree at most $h$ is generated using only the rows picked through this degree. Independence follows from the independent leading coefficients. Clearing denominators over the rational function field gives exactly $p-a$ basis rows.

Write their degrees as $\ell_\nu$. All are positive by the spanning assumption. We claim
~~~math
  \sum_\nu \ell_\nu\le 2a-z,\qquad
  \text{the coefficient rows are jointly independent}.   \tag{3}
~~~

Write $v_\nu(t)=\sum_j v_{\nu j}t^j$. First we show the rows $v_{\nu j}M$ with $1\le j\le\ell_\nu$ are independent. If a combination vanishes, form the Laurent polynomial
~~~math
             R(t)=\sum_{\nu,j}\gamma_{\nu j}t^{-j}v_\nu(t)
~~~
with the same coefficients. Its part with nonnegative powers is itself a solution. Indeed its product with $L(t)$ can have only a constant term, by comparison with the negative part, and that term vanishes by the assumed combination. Expand this polynomial solution in the chosen basis. Subtracting the expansion from $R$ leaves only negative powers. By independence of leading coefficients, each nonzero Laurent multiplier in that difference must have highest degree strictly less than $-\ell_\nu$. Its negative powers came only from indices $1\le j\le\ell_\nu$. Thus every $\gamma_{\nu j}$ vanishes.

This proves independence of all $v_{\nu j}$ as well. Multiply a relation first by $M$, using $v_{\nu 0}M=0$, and then use $v_{\nu 0}N=-v_{\nu 1}M$ for the remaining terms. Finally, all the rows $v_{\nu j}M$ kill every generic kernel of $L(s)$. For a vector $x$ in that kernel, subtract $v_\nu(t)L(s)x$ from $v_\nu(t)L(t)x$ to get $v_\nu(t)Nx=0$, hence $v_\nu(t)Mx=0$. Two distinct generic kernels have zero intersection. Their joint dimension is $2(z-a)$, leaving at most $2a-z$ independent rows. This proves (3).

### Passing from the full support to a smaller one

Use such bases at the fixed site $i$. Let $P$ be the degree list on $W_F\to W_{\bar i}$, and $L$ the list on $W_{Si}\to W_S$. For any nonnegative integer $h$ there is a single subspace $Z_h$ of $`C^*`$ with
~~~math
   \dim Z_h=8-\sum_{\ell\in P,\ \ell\le h}\ell .
~~~
On restricting to $`B^*\otimes Z_h`$, the rank at **every** $S$ omitting $i$ is at most
~~~math
                        r_S-\sum_{\ell\in L,\ \ell\le h}(\ell+1).       \tag{4}
~~~
Repeated entries in a degree list are always counted with multiplicity.

To construct $Z_h$, take the common kernel of the rows $v_{\nu j}M$ with $j\ge1$ from the full pencil's basis elements of degree at most $h$. The independence just proved gives its dimension. The coefficient identities in $v_\nu(t)L(t)=0$ show that the corresponding rows with $N$ in place of $M$ also vanish there. Thus every coefficient of any relation of degree at most $h$ on the full pencil kills both evaluated images of $Z_h$.

Now contract on the sites outside $Si$. This operation commutes with evaluation at $i$. Composing a polynomial relation on the smaller target with the contraction therefore gives a polynomial relation of at most the same degree on the full target. Its coefficients kill the indicated images. Varying the contraction and using both evaluations spans exactly the restricted support at $S$. The independent local coefficients counted in (3) give (4).

## 3. Adding the constraints at four neighboring sites

Consider a $b$-dimensional subspace of the input covectors. Delete one of four designated input sites by taking all contractions there. Write $m_j$ for the dimension of the resulting span. Then
~~~math
             \sum_j \min(b,m_j)\ge
              \begin{cases}12& b=4,\\[2pt]20& b=8.\end{cases}               \tag{5}
~~~
Take a basis in echelon form in lexicographic order on binary words. Deleting one bit gives at most $m_j$ distinct leading words, since contracting each vector on the bit of its leading word preserves that leading word with the bit removed. Each collision is a cube edge. A set of $b$ vertices induces at most $b\log_2(b)/2$ edges. Indeed split on a coordinate, apply induction on each half, and add at most the smaller half's size. This gives the bound since the binary entropy of $t$ is at least $2\min(t,1-t)$ by concavity. Subtract the edge bound from $4b$.

Apply this twice, always using the four sites different from $i$.

* Write $e=r_{\bar i}-a_{\bar i}$, the size of $P$. Choose the largest $h$ with $he<8$, or use $h=8$ when $e=0$. Then $Z_h$ is nonzero. Take any nonzero vector there and contract it with $`B^*`$ through the transposed isomorphism. This gives four independent covectors. The four dimensions $m_j$ are bounded above by (4) for $`S=\{j\}`$. Thus the four bounds in (4), each capped at 4, sum to at least 12.
* If $a_{\bar i}<8$, take a nonzero element of the kernel of a generic evaluation on $W_F$. It has a fixed factor at $i$. Remove that factor. The remaining tensor still has rank 4 at $B$. For any $S$ omitting $i$, its support on $B$ and $S$ has dimension at most $k_S$, by contraction on the remaining sites and reinstatement of the fixed factor. It has dimension at least $\lceil4/2^{|S|}\rceil$, by moving the sites one at a time. When $`S=\{j\}`$ the dimension is also the rank on the complementary sites, exactly the dimension in (5) after deleting $j$ from the span of the four rows. Thus $`\sum_{j\ne i}\min(4,k_{\{j\}})\ge12`$. Interchanging the two outputs gives the same rules with 8 and 20 in place of 4 and 12, with the cuts complemented as in Section 1.

## 4. Finite proof

A full cut of rank 32 suffices by [the distance bound](FIBERS.md#1-rank-facts-valid-at-all-lengths). A singleton rank of 2 or a complementary rank of 4 splits off a wire by [the reduction there](FIBERS.md#3-the-cases-through-four-inputs). The four-input bound then gives $3\cdot81$. Exclude these cases.

**Site choices.** At site $i$ record
~~~math
   p_i=r_{\{i\}},\quad q_i=r_{\bar i},\quad
   b_i=a_\varnothing,\quad c_i=a_{\bar i}.
~~~
Here and below the evaluated site in $a_S$ is $i$. The ranges for $p_i,q_i$ are 3 through 8 and 5 through 16 respectively. Apply (2) with $D=8$, then (1) at both ends. Either $b_i=4$ or $c_i=8$ by [the factorization criterion](FIBERS.md#2-a-factorization-criterion). This leaves 33 quadruples. We may sort the five site choices since the claim is invariant under permutation.

**Pair choices.** Write $`x_{ij}=r_{\{i,j\}}`$ and $`y_{ij}=r_{\overline{\{i,j\}}}`$. Moving one qubit gives $2\le x_{ij}\le16$ and $3\le y_{ij}\le31$. We use $x_{ij}+y_{ij}\ge11$. To check this, drop the subscripts. If $x<4$ the factorization criterion gives $y\ge11$, and if $y<4$ it gives $x\ge10$. If $y=4$ then $x\ge9$, since otherwise the criterion would force a square input dimension on the triple of dimension 8. If $5\le y<8$, interchange the outputs in the criterion at the pair to get $x\ge6$. This covers all cases.

For each order $i,j$ let $`a=a_{\{j\}}`$ and $`g=a_{\overline{\{i,j\}}}`$. Range over
~~~math
 \left\lceil\frac{p_j+x}{3}\right\rceil\le a\le\min(p_j,x),\qquad
 \left\lceil\frac{q_j+y}{3}\right\rceil\le g\le\min(q_j,y).
~~~
Each choice gives
~~~math
 \begin{aligned}
     u_{ij}&=x-a, & w_{ij}&=p_j-a,\\[2pt]
     U_{ij}&=q_j-g, & W_{ij}&=y-g.
 \end{aligned}                                                        \tag{6}
~~~
These are $k_S,d_S$ at $`S=\{j\}`$ and $`S=\overline{\{i,j\}}`$ respectively. Apply (1) to the first pair of defects from the empty set and to the second up to $\bar i$. Section 3 gives $u_{ij}\ge2$ if $c_i<8$, and $W_{ij}\ge4$ if $b_i<4$.

The function `projection` tests (3) and (4). It enumerates lists $P$ of $q_i-c_i$ positive integers with sum at most 8, and lists $L$ of $p_j-a$ positive integers with sum at most $2a-x$. If the first list is empty, (1) requires the second to be empty. At each degree in $L$, use (4) and $q_j$ in (2), with $D=\dim Z_h$ whenever this is positive. If no two lists pass, discard the choice. Otherwise record the **largest** bound from the first bullet of Section 3 among the passing choices, calling it $K_{ij}$. Allowing the first list to vary with $j$ only enlarges the search.

**Compatibility.** For distinct $i,j,l$ we need
~~~math
                   U_{il}\le4u_{ij},\qquad w_{ij}\le4W_{il}
~~~
by (1). For disjoint pairs $S,T$ with remaining site $i$, the missing evaluation $a_S$ lies between $\lceil(x_S+y_T)/3\rceil$ and $\min(x_S,y_T)$. Its defects $k_S=y_T-a_S$ and $d_S=x_S-a_S$ must satisfy (1) with both ends and the individual kernel bounds in Section 3. In particular $d_S\ge2$ if $b_i<4$. Use (1) also with the known sites in the two pairs. For $j\in S$ and $l\in T$ this gives
~~~math
 \left\lceil U_{il}/2\right\rceil\le k_S\le 2u_{ij},\qquad
 \left\lceil w_{ij}/2\right\rceil\le d_S\le2W_{il}.                    \tag{7}
~~~
The check uses separate extrema of the allowed choices to relax the intervals.

At each site require the three sums from Section 3. They use $K_{ij}$, $u_{ij}$ and $W_{ij}$, capped at 4, 4 and 8 respectively. The last two apply only for $c_i<8$ and $b_i<4$ respectively. On a completed list of pair ranks, discard a local choice that cannot satisfy the compatibility inequalities with the other neighbors before taking the maxima for each sum.

### Why the last sum test matters

Consider all five sites of type $(8,10,4,8)$ and all ten pairs with $(x,y)=(7,7)$. The total is 242. For every neighbor $l$ we have $U_{il}\ge3$. This forces $u_{ij}\ge1$ and hence $a\le6$. In `projection` the only surviving local degree list is $(2,2)$ at $a=6$. Here $e=2$, so both entries count at $h=3$. Formula (4) leaves $8-3-3=2$ at each of four neighbors. Their sum is 8, below the required 12. Letting different choices at a single neighbor justify the transfer inequality and the sum test separately would miss this contradiction.

### Exhaustion and reproduction

The two end ranks contribute 12. A counterexample has budget 230 for the five site sums $p_i+q_i$ and the ten pair sums $x+y$. [The C++17 check](five_inputs.cpp) tries all site multisets and then assigns the ten pairs. It uses the cheapest remaining value at each unassigned pair as a lower bound, rejects incompatible options and branches on a pair with the fewest remaining choices. Taking maxima of the available bounds in a sum test can only help a putative counterexample.

| Stage | Count |
|---|---:|
| Multisets of five site choices | 435,897 |
| Within the initial budget | 154,607 |
| Nodes in the enumeration | 14,594,838 |
| Complete assignments reaching the final test | 23 |
| Survivors | 0 |

This proves the lower bound. To attain it, place two wires at $B$ and three at $C$. Each site contributes 1 or 2 to a cut rank according to which side contains it. The sum is $(1+2)^5$.

From the repository root run the [primary check](verify_five_inputs.py). It also checks the projection counts on 48,830 sets of binary words and equality on all 32 placements. The optional [independent check](audit_five_inputs.py) models all 32 ranks and 80 generic evaluations directly in CP-SAT and obtains infeasibility at 242. It uses a separate implementation of the same lemmas.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_five_inputs.py
uv run --with ortools python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/audit_five_inputs.py
~~~

**Consequence.** For $m$ source columns that remain products, the sum of mixed ranks of the source is at most $32m$. Independent blocks at both outputs add their ranks. Thus full pieces with arbitrary five-input identifications, including different splits, number at most $32m/243$. For any number $n$ of inputs, the same argument gives $m(2/3)^n$ when each piece factors into groups of at most five, up to changes of basis on the two combined outputs. The groups may differ across pieces. Arbitrary changes of the source columns or larger groups remain outside this conclusion.
