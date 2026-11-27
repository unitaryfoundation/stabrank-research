# A partial-swap lower bound for exact stabilizer rank

Let $\chi_n$ be the smallest number of complex stabilizer states in an exact linear decomposition of $\lvert T\rangle^{\otimes n}$, where $\lvert T\rangle=(\lvert0\rangle+e^{i\pi/4}\lvert1\rangle)/\sqrt2$. The construction proves $\chi_n\ge 2^{cn}$ for every $n\ge1$, with $c=312059745/23309949007$. This proof follows the research note *Partial swaps and the exact stabilizer rank of tensor powers of the magic state* (26 November 2026).

The starting observation is that two identity wires joining antipodes of a rectangle cost more than the same wires after a swap. A code picks many swap patterns whose combined contribution stays small. A character projector retains almost the full price of the identity. It is the contraction of two copies of a three-party tensor. Hashing its labels produces a related witness obtainable from magic states and transfers the price lower bound to that witness. Bounding the price of each stabilizer summand then gives the rank bound.

## S41801 Compatible planar prices

All logarithms have base two. A compatible Euclidean price $P$ from [Theorem 1.1, parts (1)–(3)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) gives $P(X)=W(S)\log F_S(X)$ for tensors at sites $S$, with $F_S$ a spectral point. The spectral point is multiplicative on tensor products, is invariant under invertible local maps, and is monotone under local linear maps. For ordinary tensor addition, $F_S(A+B)\le F_S(A)+F_S(B)$ follows by local restriction from a direct sum. A binary identity wire costs its length, and a binary common label shared among planar sites costs the semiperimeter of their convex hull. Additional sites preserve raw prices, as do rigid motions, and uniform scaling scales $P$. Scalars different from zero have no price.

For a planar site set $S$, $W(S)$ is the semiperimeter of its convex hull. We need one price that is compatible across all finite sets of sites used in the construction. This allows a contraction among the rectangle, two scaled triangles, and their connecting wires to be valued in a common ambient set.

## S41802 A rectangle projector with nearly the price of the identity

There are $k$ qubit pairs straddling data registers $A$ and $B$. A binary linear space $H$ of dimension $r$ specifies subsets of those pairs. Its representation $S_h$ swaps the selected pairs. We allow coordinates to select groups of disjoint pairs and write $d(h)$ for the total number of elementary pairs swapped. For a real character $\sigma$ of $H$, the simultaneous spectral projector is

$$
\Pi_\sigma=2^{-r}\sum_{h\in H}\sigma(h)S_h,\qquad
I=2^r\Pi_\sigma-\sum_{h\ne0}\sigma(h)S_h.                 \tag{1}
$$

The projectors sum to the identity on a $2^{2k}$-dimensional space. Choose a character whose sector has dimension $K\le2^{2k-r}$. All character spaces used below are nonempty, since the sign of each disjoint group of swaps can be chosen independently in the Bell basis.

For one pair, the real normalized Bell vector labelled $(x,y)$ is proportional to $\sum_{e=0}^1(-1)^{ye}\lvert e,e+x\rangle$. Its swap eigenvalue is $(-1)^{xy}$. Tensoring gives Bell vectors $B_v$, $v\in\mathbb F_2^{2k}$. With $\mathcal S$ the $K$ labels in our character space, put

$$
U=\sum_{v\in\mathcal S}\lvert B_v\rangle_{AB}\lvert v\rangle_C.
$$

Two copies contracted at $C$ produce the four-leg tensor of $\Pi_\sigma$. Reality of the Bell basis is what permits two identical factors.

Give the four outer legs positions $(u,v_0),(-u,v_0)$ and their respective antipodes, where $0<u<1$ and $v_0=\sqrt{1-u^2}$. In the identity the two wires join antipodes. In a swapped pair they join opposite rows vertically. Their costs per elementary pair are respectively $4$ and $4v_0$. With $W_4=2(u+v_0)$, equation (1) implies

$$
P(\Pi_\sigma)\ge4k+W_4\log(1-E),\qquad
E=\sum_{0\ne h\in H}2^{-\lambda d(h)},\qquad
\lambda=\frac{2(1-v_0)}{u+v_0},                              \tag{2}
$$

whenever $E<1$. Normalization factors in (1) drop out. In particular every character projector then captures essentially the full price of the identity when $E$ tends to zero.

![The identity joins antipodal terminals, a swap joins vertical neighbors, and the character projector joins two copies at their label register.](partial-swap-geometry.svg)

## S41803 Random outer codes suppress the remaining swap patterns

A binary linear code is a vector space over the two-element field. Take an inner code $C_0$ of length $L$ and dimension $d$ with all weights divisible by eight. Coordinate $i$ selects $b_i\ge1$ qubit pairs. Define

$$
K_0=\sum_i b_i,\quad T_0=2K_0+L,\quad
I_0=-\log\left(2^{-d}\sum_{z\in C_0}2^{-\lambda\sum_i b_i z_i}\right).
$$

For $m$ blocks, put $k=mK_0$ and choose a random linear map $G:\mathbb F_2^r\to C_0^m$ by independent uniform images of a basis. For every fixed $a\ne0$ its image is uniform, so

$$
\mathbb E\sum_{a\ne0}2^{-\lambda d(Ga)}
=(2^r-1)2^{-m I_0}.
$$

For $r=\lfloor m I'\rfloor$, $0<I'<I_0$, some $G$ has exponentially small sum. Such a $G$ is injective for large $m$ since any nonzero kernel vector contributes one. Use its image for $H$ in (1). This is the step that permits proportionally many independent signs while keeping the total price contribution of the other swaps small.

## S41804 Postselected Clifford preparation of the phased witness

In group $i$ put $l_i=2b_i+1$. Take a bit vector $p_i$ of even weight in $\mathbb F_2^{l_i}$. For a control word $z\in H$, write $w_i=p_i+z_i\mathbf1$. As $l_i$ is odd, $z_i$ can be read as the parity of $w_i$ and this is an invertible binary encoding of all allowed data and controls. Use $Z$-type parity checks to project $\lvert T\rangle^{\otimes mT_0}$ onto the computational subspace where the parity word lies in $H$. Decode $(p,z)$ by a Clifford. Coordinates $i$ in this paragraph range over all groups across the $m$ blocks. With $\omega=e^{\pi i/4}$, the surviving amplitudes have the form

$$
\omega^{\sum_i |p_i|}\,
\omega^{\sum_i l_i z_i}\,
(-1)^{\sum_i z_i Q_i(p_i)},\qquad
Q_i(p)=|p|/2\pmod 2.                                          \tag{3}
$$

Indeed, complementing an even word changes its weight from $|p|$ to $l_i-|p|$. Each $l_i$ is odd, so Clifford phase gates on the decoded controls can replace every $l_i$ in (3) by $1$. Now $|z|$ is divisible by eight. This removes the entire second factor, including for nonuniform group sizes.

The polar form of $Q_i$ is the binary dot product on the even subspace. Its radical is zero, since the orthogonal complement is generated by the all-ones word of odd weight. In a symplectic basis $Q_i$ consequently differs from $\sum_{j=1}^{b_i}x_{ij}y_{ij}$ by a linear form. Change data coordinates by a Clifford and cancel this linear term in (3) with controlled $Z$ gates from the appropriate controls. Extend the linear form representing $\sigma$ to all the decoded control coordinates. Postselect their $X$-basis outcomes to project onto that character. Character orthogonality retains precisely $v\in\mathcal S$, each with a phase $t_v\ne0$ from the first factor in (3). Copy the data label by CNOT gates, and convert its original register to Bell vectors by a binary reordering, Hadamards and CNOT gates. We have prepared

$$
\widetilde U=\sum_{v\in\mathcal S}t_v\lvert B_v\rangle_{AB}\lvert v\rangle_{C}
$$

with party widths $(k,k,2k)$. Hashing will shorten the register at $C$.

## S41805 Linear hashes shorten the label register

Put $l=2k-r+1$ and take random binary linear hashes $h:\mathbb F_2^{2k}\to\mathbb F_2^l$. For each fixed $v\in\mathcal S$, its probability of colliding with any other label is at most $(K-1)2^{-l}<1/2$. Thus $2k+1$ independent hashes suffice. The probability that any of at most $2^{2k}$ labels fails to be isolated is less than $2^{2k}(1/2)^{2k+1}<1$. Compute $h(v)$ in an ancilla and project the original label onto the all-plus state. This stabilizer map gives a hashed tensor $V_h$ of widths $(k,k,l)$, with the same magic-state budget. Assign each $v$ to one hash that isolates it. At the third site of $V_h$, a local linear map sends the bucket of each label $v$ assigned to this hash to $t_v^{-1}\lvert v\rangle$ and kills all remaining buckets. These maps produce $U$ on summing the outputs over the hashes. Therefore, at any fixed triangle, some prepared $V_h$ has

$$
\log F(V_h)\ge\log F(U)-\log(2k+1).                            \tag{4}
$$

The unrestricted inverse map is used only in the spectral inequality. The tensor whose stabilizer rank we lower-bound is the physically postselected $V_h$.

## S41806 The stabilizer price cap and two-copy transport

Choose $0<w<1$, $z_0=\sqrt{1-w^2}$. Put the two data legs of $U$ at $(w,z_0),(-w,z_0)$, with the third leg at the origin. The width is $W_3=1+w$. The raw price of a tripartite stabilizer on local widths $(k,k,l)$ is at most

$$
2wk+(1-w)l.                                        \tag{5}
$$

Indeed, give each data qubit weight $w$ and each third-party qubit weight $1-w$. For each EPR pair, the sum of its endpoint weights equals their distance, so the bound holds with equality on EPR factors, and it also holds with equality on one shared GHZ bit. The tripartite normal form of [Bravyi, Fattal and Gottesman, Theorem 5](https://arxiv.org/abs/quant-ph/0504208) gives the claim including unused local qubits.

To connect (2) to an independently chosen witness triangle, shrink the latter by $\eta>0$ about the origin and put a second copy at antipodal locations. Contract the two third registers at the origin. Transport each outer $k$-qubit leg to its specified terminal by a wire of length

$$
D_\eta=\sqrt{1-2\eta(uw+v_0z_0)+\eta^2}.
$$

Consequently $2\eta P(U)+4kD_\eta\ge P(\Pi_\sigma)$.

## S41807 A bound in terms of the code rate

A decomposition of $V_h$ into $s$ stabilizers satisfies $F(V_h)\le s\,2^{[2wk+(1-w)l]/W_3}$ by (5). Stabilizer postselection used in S41804–S41805 gives $s\le\chi_{mT_0}$ for a minimal decomposition. Combining this with (2), (4) and the transport inequality gives

$$
\log\chi(T^{\otimes mT_0})\ge
\frac{2k(1-D_\eta)/\eta+W_4\log(1-E)/(2\eta)-2wk-(1-w)l}{1+w}
-\log(2k+1).
$$

Here a Clifford circuit with stabilizer ancillas and Pauli postselection maps each stabilizer summand to a stabilizer or zero. Fix $n$ and let $m\to\infty$ through multiples of $n$. Submultiplicativity of $\chi$ gives $\log\chi(T^{\otimes n})/n\ge\log\chi(T^{\otimes mT_0})/(mT_0)$. First take this limit at fixed $\eta$ and $I'$. Then send $\eta\downarrow0$. With $R=I'/K_0$, $\tau=T_0/K_0$, it follows that

$$
\frac{\log\chi(T^{\otimes n})}{n}
\ \ge\ \frac{R(1-w)-2(1-uw-v_0z_0)}{\tau(1+w)} .
$$

Writing $t=z_0/(1+w)$ transforms the numerator after division by $1+w$ into $u-1+2v_0t-(1+u-R)t^2$. Whenever $0<v_0/(1+u-R)<1$ (as in the numerical choices below), the maximum occurs at that point and equals

$$
\boxed{\displaystyle c(u,R)=\frac{(1-u)R}{\tau(1+u-R)}.}   \tag{6}
$$

The order of limits permits fixed finite codes for every strict approximation to this exponent.

## S41808 A Reed–Muller certificate

For the inner code $C_0$, use $C=\mathrm{RM}(2,7)$, the code of evaluations of binary squarefree polynomials of degree at most two on $\mathbb F_2^7$. Its length is $128$ and its dimension is $1+7+\binom72=29$. The following table counts all its $2^{29}=536870912$ words.

| Weight | Number of words of each listed weight |
| --- | ---: |
| 0, 128 | 1 |
| 32, 96 | 10,668 |
| 48, 80 | 5,291,328 |
| 56, 72 | 112,881,664 |
| 64 | 300,503,590 |

For a direct verification, an alternating polar form of rank $2j$ can be chosen in

$$
N_j=\binom{7}{2j}_{\!2}\,
\frac{|\mathrm{GL}(2j,2)|}{|\mathrm{Sp}(2j,2)|},
\qquad 0\le j\le 3
$$

ways, where the binomial with subscript 2 is the Gaussian binomial coefficient. This counts the choices by first choosing its radical and then a nondegenerate form on the quotient. The order of the symplectic group is
$2^{j^2}\prod_{i=1}^j(2^{2i}-1)$. Adding the $2^8$ affine polynomials to a quadratic form of that rank gives $2(128-2^{2j})$ words of weight $64$, and $2^{2j}$ words of each weight $64\pm 2^{6-j}$. Indeed, the character sum vanishes for a nontrivial linear restriction to the radical and otherwise has absolute value $2^{7-j}$, by the standard two-variable sum on each symplectic pair. The constant term exchanges its two signs. This proves the table and, in particular, divisibility of every weight by eight.

Write $q=2^{-\lambda}$ and $I=I_0=29-\log_2\sum_{z\in C}q^{\sum_i b_i z_i}$. Assign $b_i=1$ to a $31$-subset $D$ and $b_i=2$ elsewhere. Then $K_0=225$ and $T_0=578$. Averaging over a uniformly chosen $D$ gives

$$
M(q)=\frac{1}{\binom{128}{31}}
\sum_w A_w \sum_{j=\max(0,w-97)}^{\min(w,31)}
\binom{w}{j}\binom{128-w}{31-j}q^{2w-j}.
$$

Here $j$ counts the chosen coordinates in the support of a fixed word of weight $w$. At least one fixed $D$ satisfies $I\ge29-\log_2 M(q)$, which is sufficient for the existential witness.

Choose

$$
u=\frac{1407}{2465},\qquad \sqrt{1-u^2}=\frac{2024}{2465},
\qquad \lambda=\frac{882}{3431},\qquad q_0=\frac{83679}{100000}.
$$

The following three inequalities can be checked using integers and rational arithmetic.

$$
2^{882}83679^{3431}>100000^{3431},\qquad
M(q_0)<\frac{6877}{1000},\qquad
6877^{500}<2^{1391}1000^{500}.
$$

The middle inequality follows by substituting the displayed integer table in the finite sum (its value is between $6.8768$ and $6.8769$). The first inequality gives $q<q_0$. The nonnegative coefficients of $M$ imply $M(q)\le M(q_0)$, so the third inequality gives $I>29-1391/500=13109/500$.

## S41809 The lower bound for every input size

With $I_0>13109/500$ and $I' = 13109/500$ in (6), this gives the exponent

$$
\frac{(1-u)(13109/500)}{578(1+u-13109/(500\cdot225))}
=\frac{312059745}{23309949007}>0.0133874 .
$$

The optimizer in S41807 is admissible since $0<2024/2465<1+1407/2465-13109/(500\cdot225)$. Hence $\log_2\chi_n/n\ge312059745/23309949007$ for each positive integer $n$. In particular the same fraction bounds $\lim_{n\to\infty}n^{-1}\log_2\chi_n$ from below. Submultiplicativity identifies this limit with the infimum over $n$.
