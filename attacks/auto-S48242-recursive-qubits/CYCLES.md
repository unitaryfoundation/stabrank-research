# A face-state bound from disjoint directed cycles

We prove
~~~math
 c_F\le\frac{71\log_2 21+114}{1156}<0.36838627770.
~~~

We use the three letters of [Bevins](https://arxiv.org/abs/2610.17500), the six-letter identities in [the small-case classification](https://github.com/unitaryfoundation/stabrank-research/blob/9d40595bb2075d97e7a094fa1c0b0a76ec3ecc16/attacks/auto-S47962-cat-contraction/FACE_RANK.md), and the idea of closing a chain from [Tang, Zhu, Bai and Wang, Appendix E](https://arxiv.org/pdf/2612.26983#page=29). Their trace produces two unwanted terms. In a graph with branching there can be many such terms. A local identity splits the contribution at a vertex with two incoming edges. This lets us cancel every unwanted term by inclusion-exclusion over vertex-disjoint directed cycles.

The only finite data are 24 words of length six and 28 words of length four with coefficients. They are given in [cycles.py](cycles.py). [The small-graph tests](check_graphs.py) also check cancellation on three graphs, including loops and parallel edges. The proof below includes all the identities the data must satisfy.

## 1. Local identities

Write $`z=\exp(i\pi/3)`$, $`\omega=z^2=z-1`$, $`\ell_0=a`$, $`\ell_1=b`$, $`\ell_2=-a-b`$, $v=a+zb$. The [two-qubit map](README.md#1-the-face-calculation) sends each $`\ell_i`$ to a stabilizer and $v$ to a multiple of $`F^{\otimes2}`$. Thus a word of length $m$ costs one term on $2m$ qubits. Write $`\ell_w`$ for the product specified by the word $w$.

A list $L$ consists of words $w$ with coefficients $`c_w`$. Use the first $d$ letters as ordered ports, leaving the rest as output. For $`f\in\{0,1,2\}^d`$ define
~~~math
 H_L(f)=\sum_{w\in L} c_w\,
 \omega^{-\sum_{j=0}^{d-1}(1+f_j)w_j}\ell_{w_d\ldots w_{|w|-1}}.
~~~
With no ports this is just the word expansion. The list $W$ called `RAW` satisfies $`H_W(())=v^{\otimes6}`$. For $d=2,3$ and binary $f$,
~~~math
 H_W(f)=
 \begin{cases}
 (1-\omega)^d v^{\otimes(6-d)} & f=0,\\[2pt]
 0 & f\ne 0 .
 \end{cases}
~~~
Indeed the rows $`(\omega^{-j})_{j=0}^2`$ and $`(\omega^{-2j})_{j=0}^2`$ sum to zero, so they define linear forms on the three letters. Their values at $v$ are $`1-\omega`$ and zero.

Index the four-letter lists $`D_{oi}`$ by an outgoing port $o$ and a different incoming port $i$. They are called `TURN` in the code. At degree three their first letter is the remaining port. At degree two use just the lists with $`o,i\in\{0,1\}`$ and no remaining port. They satisfy
~~~math
 H_W(f)=\sum_{i:\ f_i=2} H_{D_{oi}}(f_{\widehat{o,i}})\qquad(f_o=1),
 \qquad
 (|D_{oi}|)_{o,i=0}^2=\begin{pmatrix}
 0&3&6\\[2pt]3&0&6\\[2pt]6&4&0
 \end{pmatrix}.
 \tag{1}
~~~
Here the subscript on $f$ deletes the two ports. To check (1), substitute the lists in the definition of $H$ and compare all binary coordinates, using $`z^2=z-1`$. This is `run_local()` in the verifier. In particular when both other ports have value 2 we need the **sum** of the two possible contributions.

## 2. Cancellation

Use a graph of degree two and three. Label each half-edge by its local port. Loops and parallel edges are allowed. Give each edge a reference direction and a shift $`t_e\in\mathbb Z/3`$. Sum over the three choices for each edge. A choice $`s_e=0`$ leaves it inactive, 1 directs it forward and 2 directs it backward. Put $`f=s_e`$ at its reference tail and $`f=-s_e`$ modulo three at its reference head. Thus at an active vertex 1 means outgoing and 2 incoming. Give the choice the scalar $`\omega^{t_e s_e}`$.

For each choice of directions, sum over all sets of vertex-disjoint directed cycles in the active graph, including the empty set. Use a sign $`(-1)^k`$ for $k$ cycles. Use $`H_W(f)`$ at an uncovered vertex. At a covered vertex use the summand of (1) specified by its outgoing and incoming cycle edges.

**Claim.** Only the completely inactive choice contributes, for every set of shifts.

If an active vertex has no incoming edge, it is uncovered and its binary value vanishes. Otherwise split the contribution at each active vertex with an outgoing edge according to a choice of one incoming edge. If there is just one incoming edge, (1) gives the same value for either outgoing edge. With two incoming edges there is only one outgoing edge and (1) gives the required split. At a sink designate any one incoming edge and keep its unsplit value.

For a fixed set of designations, follow designated edges backwards from any active vertex. Some vertex repeats. The resulting directed cycles are nonempty as a collection and vertex-disjoint. In the signed sum we may use any subset of them. Indeed at a covered vertex the designated incoming edge is exactly the one fixed in (1), and the factors of each designated term are identical for every such subset. The signs sum to zero. This proves the claim, including a loop viewed as a one-edge cycle.

Consequently the signed sum gives a nonzero scalar multiple of $`v^{\otimes m}`$ where $`m=\sum_x(6-\deg x)`$.

## 3. Counting words

Sum first over the cycle set, then over the directions on the other edges. For a fixed choice of local words, if the two port digits on a remaining edge are $u,w$, its sum contains
~~~math
 \sum_{s=0}^2\omega^{s(t_e-u+w)}=3\,{\bf1}_{u-w=t_e}.
~~~
This leaves one term or none. On an edge of a chosen cycle the direction is fixed, and the adjacent four-letter lists have already deleted those ports. Every surviving output is a word. With a uniform independent shift on a remaining edge the survival probability is $1/3$.

Take $p$ a multiple of 71. Begin with $p$ pairs of degree-three vertices. Connect the two ports numbered 0 within each pair, using shift 1 from the first vertex to the second. Call the ports numbered 1 and 2 external ports of types $A$ and $B$, respectively. Match the $2p$ ports of each type uniformly and independently. Subdivide a uniform subset of $D=38p/71$ of the $p$ edges of type $B$ once, giving each new vertex degree two. Use uniform independent shifts on all edges except the $p$ internal ones.

When no cycles are selected, the two six-letter lists in a pair have 189 choices obeying the internal shift. Each subdivision vertex has 24 choices. There are $2p+D$ external edges after subdivision. The expected count for the empty cycle set is
~~~math
 189^p 24^D 3^{-(2p+D)}=21^p8^D.
 \tag{2}
~~~

To count other cycle sets, first suppress subdivision vertices. A traversed subdivision vertex contributes $3/24$ relative to (2) and saves one additional external matching condition, giving a factor $3/8$. If $j$ original $B$ edges are traversed, the expected multiplier by the elementary symmetric mean inequality is at most
~~~math
 f^j,\qquad f=1-\frac{5D}{8p}=\frac{189}{284}.
~~~

## 4. The pair polynomial

Use variables $`x_A,y_A,x_B,y_B`$ to mark incoming and outgoing external cycle ports of each type. With no internal cycle edge, each vertex is unused, goes from $A$ to $B$, or goes from $B$ to $A$. In this order the counts of two lists satisfying the internal shift are
~~~math
 \begin{pmatrix}
 189&30&48\\[2pt]
 30&4&8\\[2pt]
 48&8&12
 \end{pmatrix}.
~~~
These nine dot products use the first-digit counts $(9,9,6)$, $(2,2,0)$ and $(2,2,2)$ and a cyclic shift. If the internal edge belongs to a cycle, join an incoming external port on one side to an outgoing external port on the other. Sum both orientations. This adds $18,36,36,72$ to the counts for $AA,AB,BA,BB$ from (1). Hence the pair polynomial is
~~~math
 \begin{aligned}
 P={}&189+18x_Ay_A+96x_Ay_B+132x_By_A+72x_By_B\\[2pt]
 &+4(x_Ay_B)^2+16x_Ay_B x_By_A+12(x_By_A)^2.
 \end{aligned}
~~~

If $i$ incoming and $i$ outgoing ports of one type are selected, the chance that the matching joins them in opposite directions and leaves all others unused is
~~~math
 M(p,i)=\frac{i!(2p-2i-1)!!}{(2p-1)!!}
 =\frac{4^i\binom{2p-2i}{p-i}}{2^i\binom pi\binom{2p}p}
 \le \frac{2p+1}{2^i\binom pi}.
~~~
Use $(-1)!!=1$. Unequal incoming and outgoing counts cannot close. Each selected external edge saves one factor of $1/3$ in (2). The ratio of the expected total count to (2) is therefore at most
~~~math
 \sum_{i,j=0}^p 3^{i+j}f^j M(p,i)M(p,j)
 [x_A^iy_A^ix_B^jy_B^j](P/189)^p .
 \tag{3}
~~~

## 5. Bounding every coefficient

Put $`r=\sqrt{132/96}`$ and substitute
~~~math
 x_A=r\sqrt3\, x,\quad y_A=\sqrt3\,x/r,\quad
 x_B=y_B=\sqrt{3f}\,y .
~~~
Every coefficient in (3) absorbs its multiplier $`3^{i+j} f^j`$. For all nonnegative $x,y$ the specialized polynomial satisfies
~~~math
 P/189\le(1+2x^2)(1+2y^2).
~~~
For the quadratic terms this follows by completing the square, since
~~~math
 (2\cdot189-3\cdot18)(2\cdot189-3\cdot72f)=9\cdot96\cdot132f.
~~~
The quartic coefficient is $`9f(4r^2+16+12/r^2)/189=5985/6248<4`$.

Positivity gives the desired coefficient bound by raising the specialized polynomial to power $p$ and dividing by $`x^{2i}y^{2j}`$. Take $`2x^2=i/(p-i)`$ and $`2y^2=j/(p-j)`$, with limits at the endpoints. The binomial mass at its mode is at least $1/(p+1)$, so the resulting bound is
~~~math
 (p+1)^2 2^{i+j}\binom pi\binom pj .
~~~
Using the matching bound in (3), the whole sum is at most $`(p+1)^4(2p+1)^2`$. Thus some graph and choice of shifts have at most this polynomial times (2) words. There are $6p+4D$ encoded letters, or $12p+8D$ physical qubits. Taking $p$ to infinity gives the stated exponent. This is an existence argument and does not require efficiently finding an optimal graph.
