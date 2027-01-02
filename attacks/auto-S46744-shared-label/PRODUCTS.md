# An exact rank formula for a product of two matrix pencils

A matrix pencil here means a three-way tensor of first dimension two. Its two slices are linear maps from a space of dimension $b$ to one of dimension $c$. We always compress the last two legs to their flattening supports, so the two slices have zero common kernel and their images span the output. Either pencil may have first flattening rank one.

We prove a rank formula for the product of **any two** such pencils. It gives an obstruction to improving the exact T exponent by taking products of two of the pencils in [PENCIL.md](PENCIL.md), then degenerating to more products with independent spaces on the last two legs. Output dimensions may decrease. This includes arbitrary replication on a shared label and the specific wire exchange in Section 4 of that note.

## 1. A projected Koszul matrix

For a tensor $T$ of first dimension at most four with slices $T_i:B\to C$, project its first vectors to $z_i\in E=\mathbb C^3$. Form the linear map
~~~math
 K_z(T): E\otimes B\longrightarrow \Lambda^2 E\otimes C,\qquad
 h\otimes b\longmapsto \sum_i (z_i\wedge h)\otimes T_i b.
~~~
Write $\kappa(T)$ for its maximum rank over all projections. Any one nonzero maximum minor is nonzero on a dense open set of projections. Thus a generic projection gives the maximum, and one can take it generic for any finite list.

The number $\kappa$ cannot increase under local maps or degeneration. A map on the first leg can be composed into the projection, maps on the other legs act on the matrix and rank upper bounds are closed. A sum with the first space shared and independent spaces at both $B,C$ gives a block diagonal matrix. Thus $\kappa$ adds over these sums, including when different invertible identifications are used at the first leg.

**Product formula.** Let $X=(X_0,X_1)$ have dimensions $(2,b,c)$ and $Y=(Y_0,Y_1)$ have dimensions $(2,d,e)$ after compression as above. Then
~~~math
 \boxed{\kappa(X\otimes Y)=3bd-(2b-c)(2d-e)=2be+2cd-bd-ce.}       \tag{1}
~~~

### Proof

The kernel line of a generic projection $\mathbb C^2\otimes\mathbb C^2\to E$ is spanned by a matrix of rank two. Changes of basis on the two pencil spaces can take that matrix to the alternating matrix. In a suitable basis of $E$, the projected slices are
~~~math
          T_0=X_0Y_0,\qquad T_1=X_1Y_0+X_0Y_1,\qquad T_2=X_1Y_1 .
~~~
Here $X_iY_j$ denotes $X_i\otimes Y_j$. Each map acts on its own factor, so we can write them in either order.

Put $`D_X=\{(x_0,x_1):X_1x_0=X_0x_1\}`$ and define $D_Y$ in the same way. The images of $X_0,X_1$ span their output, so $\dim D_X=2b-c$ and similarly $\dim D_Y=2d-e$. Write a vector in $D_X\otimes D_Y$ as a two-by-two array of vectors $g_{ij}$, the first index for $X$ and the second for $Y$. Its columns obey the $X$ equations and its rows the $Y$ equations. Conversely these equations describe precisely that tensor product, by taking a complement to each kernel.

There is an isomorphism
~~~math
 D_X\otimes D_Y\longrightarrow \ker K_z(X\otimes Y),\qquad
     g\longmapsto(f_0,f_1,f_2)=(g_{00},g_{01}+g_{10},g_{11}).
~~~
Substitution gives the three kernel equations $T_i f_j=T_j f_i$ for $i<j$. To see uniqueness and existence of the lift, set $g_{00}=f_0$, $g_{11}=f_2$ and seek $w=g_{10}$, so $g_{01}=f_1-w$. The required equations are
~~~math
 \begin{array}{ll}
 X_0 w=u_0=X_1 f_0, & X_1 w=u_1=X_1 f_1-X_0 f_2,\\[2pt]
 Y_0 w=v_0=Y_0 f_1-Y_1 f_0, & Y_1 w=v_1=Y_0 f_2 .
 \end{array}
~~~
The four compatibility equations $Y_j u_i=X_i v_j$ are exactly the three kernel equations, with $T_0 f_2=T_2 f_0$ appearing twice. They suffice. Stack $X_0,X_1$ into an injection $X'$ and similarly form $Y'$. The compatible pairs of right sides give the same vector under $I\otimes Y'$ and $X'\otimes I$. This vector lies in $\operatorname{im} X'\otimes\operatorname{im} Y'$ by intersecting the two image spaces. It has a unique preimage under $X'\otimes Y'$, giving $w$. This proves the isomorphism and (1).

## 2. A family of multiplicative bounds

Let $b(T),c(T)$ denote the second and third flattening ranks. For any $\alpha,\beta\ge0$ put
~~~math
 L_{\alpha,\beta}(T)=\alpha^2 b(T)+\beta^2 c(T)
              +\frac{\alpha\beta}2\big(b(T)+c(T)+\kappa(T)\big).
~~~
This is monotone under degeneration and additive over sums with the first leg shared as in Section 1. Formula (1) gives
~~~math
       L_{\alpha,\beta}(X\otimes Y)=(\alpha b+\beta c)(\alpha d+\beta e).          \tag{2}
~~~
In particular, if a sum of pencil products degenerates to another such sum, one may charge every pencil $\alpha b+\beta c$, multiply within each pair, and add across the pairs. The total charge cannot increase. One can apply this to both sides even if their decompositions use unrelated bases at the first leg.

For the notation of [the four-entry test](PENCIL.md), set $U=2^{u/t}$, $V=2^{v/t}$. The triangle inequality implies $U\le2V$, $V\le2U$. Thus
~~~math
              \alpha=(2V-U)/3,\qquad \beta=(2U-V)/3
~~~
are nonnegative. With $K=(U+V)/3$, these charges on $P_m$ and its transpose are exactly $U+(m-1)K$ and $V+(m-1)K$. These are the simultaneous values allowed by equality in the pencil test. For $P_1$ and its transpose they are the exact wire values.

Consequently **no comparison of these sums obtained by degeneration and pricing the output pieces separately by the semidirect-sum bound can contradict those simultaneous values**. Here the input may be a single product or replicas obtained by tensoring with $E_{BC}(l)$, which have exactly $l$ times the price raised to $1/t$. More generally the numerical assignment respects all such inequalities between the sums of product charges. We do not assert that the price of a general sum equals the sum of the charges. The semidirect-sum bound goes only one way. A strictly better estimate for a whole output, a different kind of piece or a comparison on higher powers may escape the argument.

For symmetric prices $u=v$ one can also include arbitrary partial rectangles $W_{p,q}$ as in [SMALL.md](SMALL.md) whenever $u/t\ge1$. To see this, divide $L_{\alpha,\beta}$ by $U^2$ to get
~~~math
                      \frac{3b(T)+3c(T)+\kappa(T)}{18}.
~~~
The following values are at least $(pq/4)^{u/t}$, the corresponding normalized price.

| $(p,q)$ up to reversal | $\kappa$ | Normalized bound |
| --- | ---: | ---: |
| $(1,1)$ | 2 | $4/9$ |
| $(1,2)$ | 3 | $2/3$ |
| $(1,3)$ | 3 | $5/6$ |
| $(1,4)$ | 3 | $1$ |
| $(2,2)$ | 6 | $1$ |

For one row the kernel is the intersection of the lines spanned by the projected entries. For $(2,2)$ use (1) on a pair of oppositely oriented wires. This covers the symmetric Liu–Zhou point, where $u/t>5/4$.

## 3. The exchange test with arbitrary replication

Take $P_2^{\otimes2}\otimes E_{BC}(l)$ as source. Its projected matrix has rank $11l$ by (1). For the target take $P_s\otimes E_{AC}(2)$, with $s\ge1$, and allow **different invertible identifications** of the common length-$`s`$ input in the two copies of $P_s$.

The target has projected rank $3s$. Indeed the two planes given by the two pairs of projected first vectors meet in a line for a generic projection. Each output summand forces a kernel vector into its own plane tensored with the input. To see this, the component outside the plane would have to lie in the common kernel of both slices. So a nonzero kernel vector lies on the intersection line tensored with the input, hence has the form $z\otimes f$ with both factors nonzero. Wedging with $z$ in either plane would force a nonzero linear combination of the two slices to kill $f$. Every such combination is multiplication by a nonzero polynomial after the invertible input change, which is injective.

For $j$ copies of this target with $B,C$ independent, a degeneration thus requires
~~~math
                              11l\ \ge\ 3sj .                         \tag{3}
~~~
At $s=8$ this says $l/j\ge24/11$. In particular $l=2,j=1$ is excluded. The bound is robust to decreases in the dimensions of $B,C$. The endomorphism argument in the pencil note also handles common catalysts and equal powers when these dimensions stay fixed. At $s=15,l=4,j=1$, for instance, both dimensions drop from $(16,36)$ to $(15,32)$ and (3) still rules out a degeneration.

Using (2) at symmetric prices gives the further condition $25l\ge3(2s+1)j$. These are two necessary finite conditions. The proposed comparison at a single spectral point, sufficient for exponent $0.07231488$ when $s=8$ and $l=2,j=1$, remains open.

## Checks

The [checker](verify_products.py) tests (1) on regular and singular pencils, both orientations of multiplication pencils and mixed direct sums. It also checks the projected ranks in the table and several choices of the identifications in Section 3. All tests use elimination over a finite field. The proof above is over the complex numbers.
