# Referee report S42165, unit U4 (port graphs from cube exclusion)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026),
github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6, files
`build/port-graphs.tex` (Section `sec:ports`) and `build/ports-appendix.tex`
(subsection `app:refresh-graph`), read verbatim in the browser pane. For the assumed
inputs I also read `curvature.tex` (equations `eq:cur-mid`, `eq:cur-cn`, `eq:cur-quad`
and the equality discussion after `eq:cur-quad`, cube filling) and `ports.tex`
(field transfer, largest flat dimension $k$, cube exclusion), without checking them.

Unit U4 serves ledger card S42165 (Theorem 1.2 `thm:flats`: spectral flats of every
dimension over $\mathbb C$).

## Statements checked

Notation. $G$ symmetric stochastic on a finite set $V$, $x:V\to X$,
$\mathcal E_G(x)=|V|^{-1}\sum_{i,j}G_{ij}d(x_i,x_j)^2$,
$\mathcal V(x)=|V|^{-2}\sum_{i,j}d(x_i,x_j)^2$. $G$ has bound $\gamma$ if
$\mathcal V(x)\le\gamma\,\mathcal E_G(x)$ for every assignment into every member of
$\mathcal X_F$ (complete $\mathrm{CAT}(0)$ spectral spaces over $F$).

- Definition `def:ports`: $F$ has ports if there are regular symmetric multigraphs of
  unbounded order, bounded degree, and one $\gamma$ with $\mathcal V\le\gamma\mathcal E_G$
  for all assignments into spectral spaces over $F$.
- Prose reductions: tests may be restricted to $\mathcal X_F$; port graphs are connected;
  one may take loopless graphs of power-of-two order and one fixed power-of-two degree.
- Proposition `lem:refresh-graph`/`lem:ports`: if a finite field $F$ has a largest
  spectral flat dimension $k$, then $F$ has ports.
- Lemma `lem:grassmann-gap`: with $\ell=k+1$, $m>\ell$ a power of two,
  $W=\mathbb F_2^{2m}$, $\mathcal G$ the $m$-dimensional subspaces, and $B_r$ the mean
  squared image distance over ordered pairs with $\dim(U+V)=m+r$, there is $\eta>0$
  independent of $X\in\mathcal X_F$ and of the map with $B_m\le(m-\eta)B_1$.
- Sparse matrices: for $1<\alpha=(m-\eta)(1+\varepsilon)<m$, every power of two $D\ge2$
  and $j\ge0$ there is a symmetric stochastic matrix on $D^{m^j}$ vertices with row
  support $\le C_jD$ and bound $C'\alpha^j$, $C'$ independent of $j,D$; rounding to an
  $h$-regular multigraph, $2C_jD\le h\le4C_jD$, loses a factor $\le2$.
- Lazy-walk estimate: if $G$ has bound $\gamma\ge1$, $A=(I+G)/2$, $t\ge2$ even,
  $S=t^{-1}\sum_{h=1}^tA^h$, then $S$ has bound $\le\max\{12,48\gamma/t\}\le C_0(1+\gamma/t)$.
- Amplification: replacement of each vertex of a $b$-regular graph by a cloud carrying
  $H$, plus an involution realizing $S$, gives a $b$-regular graph with bound
  $C_1\beta(1+C_0(1+\gamma/t))$; iterating gives a uniformly bounded family.

## Step-by-step check

### S1. Prose after `def:ports`

(a) Restriction to $\mathcal X_F$: Theorem 4.3 (assumed) embeds every spectral space,
with prices, in a complete geodesic spectral space, which is $\mathrm{CAT}(0)$; wire
distances are prices of binary wires, so they are preserved. A pseudometric is handled by
identifying distance-zero points. Correct. The remark that the property depends only on
the characteristic rests on Lemma 2.3 (assumed) and is not used in the proof.

(b) Connectivity: an assignment constant on two unions of components with two distinct
values has $\mathcal E_G=0<\mathcal V$. Correct.

(c) Power-of-two order. Filled in: if the order is $M$ and $N$ is the next power of two,
then $N-M<M$, so each original vertex represents at most one duplicate. This is why a
uniform endpoint hits a given representative with probability $\le2/N\le2/M$; the text
leaves it implicit. Degree $\le b+1$, padded with loops to a power of two $b'$. With
$r(\cdot)$ the representative,
$d(x_i,x_j)^2\le3(d(x_i,x_{r(i)})^2+d(x_{r(i)},x_{r(j)})^2+d(x_{r(j)},x_j)^2)$.
The outer terms average to $\le(b'/2)\mathcal E'$, since each duplicate-representative
pair is an edge of weight $1/b'$ in each direction. The middle term is at most
$4\mathcal V_{\rm old}\le4\gamma\mathcal E_{\rm old}\le 8\gamma(b'/b)\mathcal E'$, because
old edges are kept and $N\le2M$. Uniform. Correct.

(d) Loop removal. Every holding arc at $i$ becomes an arc from $(i,0)$ to $(i,1)$, and
each pair $(i,0),(i,1)$ gets $b'$ extra parallel edges. The result is loopless,
symmetric, $2b'$-regular, of order $2N$. Comparison through the copy-$0$ representative,
which is adjacent with weight $\ge1/2$, gives a uniform bound as in (c). Correct.

The appendix's final family already has power-of-two order $Q^n$ and power-of-two degree
$b=2h$, so only loop removal is actually needed.

### S2. Lemma `lem:grassmann-gap`, subadditivity

Vertices $P_{ij}=K+R_i+S_j$ in cyclic order $P_{00},P_{01},P_{11},P_{10}$. The sums of
pairs have dimensions: sides $P_{00}P_{01}$, $P_{11}P_{10}$ give $m+s$; sides
$P_{01}P_{11}$, $P_{10}P_{00}$ give $m+r$; both diagonals give $m+r+s$. This needs
$r+s\le m$, which is assumed. Applying `eq:cur-quad` and averaging over a uniform
$g\in GL(W)$ gives $2B_{r+s}\le2B_r+2B_s$. It uses the classical fact that $GL(W)$ is
transitive on ordered pairs of $m$-spaces with a given intersection dimension, so each
ordered pair of the configuration is uniform in its class. Induction gives $B_r\le rB_1$.
Correct.

### S3. Equality case

Assume $B_1=1$, $B_m=m$. From $m=B_m\le B_r+B_{m-r}\le r+(m-r)$ we get $B_r=r$ for
$0<r<m$. For type $(r,1)$, $r<m$, the deficit $2B_r+2B_1-2B_{r+1}$ averages to $0$ over
the finite group, and every translate has nonnegative deficit by `eq:cur-quad`. So every
configuration of this combinatorial type is an equality quadrilateral, since $GL(W)$ is
transitive on direct-sum decompositions with given dimensions. By the assumed equality
discussion after `eq:cur-quad`, opposite sides have equal lengths. In particular
$d(K+U+\langle c\rangle,K+U'+\langle c\rangle)=d(K+U+\langle c'\rangle,K+U'+\langle c'\rangle)$
whenever $c'\notin T$, the current total span. That is exactly the replacement move.
I checked the orientation: the type-$r$ sides are the ones exchanged. Correct.

### S4. Completion independence and column moves

The tuple $(u,w,c)$ has length $m+r<2m$, so a vector outside $T$ exists. Simulation of
an arbitrary independence-preserving change $c_i\to c_i''$ when $c_i''\in T$: first
replace $c_i$ by $v\notin T$. The new span is $T'=T_{-i}+\langle v\rangle$ and
$T\cap T'=T_{-i}$, so $c_i''\notin T'$ and the second move is legal. Verified.

Connectivity: extend both tuples to bases of $W$ containing the prescribed columns
$(u,w)$. The stabilizer of the prescribed columns is generated by additions among free
columns, which generate $GL_n(\mathbb F_2)=SL_n(\mathbb F_2)$ modulo the prescribed
span, together with additions of prescribed columns to free ones (classical). Each
addition is a single-column independence-preserving change. Restricted to the original
tuple, it is either trivial or such a change. Verified.

Changing an original column $z\to z'\notin\operatorname{span}(u,w)$: then
$z+z'\notin\operatorname{span}(u,w)$, so it can be put in the completion. The total
span, $S+U$ and $S+U'$ are then unchanged, and the new tuple is independent because the
same $m+r$-dimensional span is spanned by $m+r$ vectors. Applying the same connectivity
to $2r$-tuples ($2r<2m$) makes the squared distance a constant $c_r$ on all pairs of type
$r$. Hence $c_r=B_r=r$ for $0<r<m$. Correct.

### S5. The cube

There are $\ell$ pairs and $m-\ell$ common columns, $m+\ell\le2m$ independent vectors.
Two choice-spaces differing in $t$ choices have sum of dimension $m+t$ with
$1\le t\le\ell<m$, so squared distance $t$. The $2^\ell$ image points therefore have
exactly the distance matrix of the corners of the Euclidean unit $\ell$-cube
(squared distance equals Hamming distance). The equality case gives an isometric copy of
the corner set $Q_\ell$, at scale $1$. That is exactly the configuration the cube
exclusion of `ports.tex` (assumed) excludes, since that exclusion concerns the corner
distance matrix up to positive rescaling. The filled cube is not needed here: filling is
done inside the assumed exclusion argument. Correct.

### S6. Uniformity of $\eta$

If $B_1=0$ then $B_m\le mB_1=0$. Otherwise rescale to $B_1=1$; the ratio $B_m/B_1$ is
scale invariant. Filled in: each entry of the distance array of the map on the fixed
finite set $\mathcal G$ is at most $N_r\cdot B_r\le N_r r$, where $N_r$ is the number of
ordered type-$r$ pairs, so the arrays lie in a compact set. A subsequential limit array
has $B_1=1$, $B_m=m$. Its realizability up to scale in a member of $\mathcal X_F$ is the
ultralimit closure of Section `sec:limits` together with Theorem 4.3 (assumed). It is the
same closure that the cube-exclusion statement itself invokes. S3 to S5 then apply to the
limit map; non-injectivity is harmless. Contradiction, so $\eta$ depends only on $F,k,m$.
Correct, given the assumed inputs.

### S7. Sparse matrices on rapidly growing sets

$\alpha$: take $\eta<m-1$, then $\varepsilon$ small, so $1<\alpha<m$. Base case: the
uniform matrix on $D$ points has $\mathcal E=\mathcal V$, bound $1$.

Step. $|E|=N$, $\Omega=E^m$, $|\Omega|=N^m$, so the sizes are $D^{m^j}$. With a fixed
basis of each $U$, the vertex $v_U(\varphi)$ is uniform. For complementary $U,V$,
$\varphi|_U,\varphi|_V$ are independent. For adjacent $(U,V)$, conditioned on
$c=\varphi|_{U\cap V}$, the two vertices are independent and uniform on fibers of size
$N$, and $c$ is uniform over $N^{m-1}$ values. Applying the lemma to
$U\mapsto x_{v_U(\varphi)}$ and averaging over $\varphi$: $\mathbb E_\varphi B_m=\mathcal V(x)$
exactly, and $\mathbb E_\varphi B_1$ is the average over ordered adjacencies of
$\mathbb E\,d(x_a,x_b)^2$. Verified.

Per adjacency: $\pi$ is assembled from fiber bijections and is a permutation, because
both fiber families are indexed by the same $c$. $\pi^{-1}(b)$ is uniform in $a$'s
fiber and independent of $a$. The inequality
$d(a,b)^2\le(1+\varepsilon)d(a,\pi^{-1}b)^2+(1+1/\varepsilon)d(\pi^{-1}b,b)^2$ holds.
Averaging the first term over fibers with weight $N^{-(m-1)}$ gives
$\le\gamma\,\mathcal E_{G_{UV}}(x)$. For the second term $b$ is uniform on $\Omega$, so it
equals $|\Omega|^{-1}\sum_i d(x_i,x_{\pi i})^2=\mathcal E_{P_\pi}(x)$, by symmetry of $d$.
Verified.

Normalizing $Z=(1+\varepsilon)\gamma+1+1/\varepsilon$ gives
$\gamma_{\rm new}=(m-\eta)Z=\alpha\gamma+c$ with $c=(m-\eta)(1+1/\varepsilon)$. Hence
$\gamma_j\le\alpha^j(1+c/(\alpha-1))=:C'\alpha^j$, independent of $D$ and $j$. Support:
$C_{j+1}=a_m(C_j+2)$, with $a_m$ the number of ordered adjacencies. The new matrix is
symmetric stochastic. Correct.

Rounding: $\sum_v\lceil hG_{uv}/2\rceil\le h/2+C_jD\le h$, and off-diagonal weights
satisfy $\lceil hG_{uv}/2\rceil/h\ge G_{uv}/2$. Diagonal weights do not affect the
energy. So the energy at least halves and the bound at most doubles: $\beta=\max\{1,2C'\alpha^j\}$.
A power of two always lies in $[2C_jD,4C_jD]$. Correct.

### S8. One-map lazy-walk estimate

Barycenters: existence and the variance inequality
$\sum\mu\,d(z,\cdot)^2\ge\sum\mu\,d(b,\cdot)^2+d(z,b)^2$ in a complete $\mathrm{CAT}(0)$
space are classical (Sturm 2003; Bridson-Haefliger). The text also sketches proofs from
`eq:cur-mid` and `eq:cur-cn`: the minimizing sequence is Cauchy by the midpoint
inequality, and comparing with $[b,z]_s$, $s\downarrow0$, gives the variance inequality.
I verified the sketch.

Backward peeling. Take the walk $v_0,\dots,v_h$ with $v_0$ uniform and test point
$z=x^0_{v_0}$. The step at $v_{h-g-1}$ replaces $x^g_{v_{h-g}}$ by
$x^{g+1}_{v_{h-g-1}}$, gaining $E_g$ by stationarity. The process ends at
$\mathbb E\,d(x^0_{v_0},x^h_{v_0})^2=D_h$. So $\mathcal E_{A^h}\ge D_h+\sum_{g<h}E_g$.
Verified.

Summing gives $t\,\mathcal E_S\ge\sum_{h\le t}D_h+\sum_{g<t}(t-g)E_g$. Over the $t/2$
values $0\le g<t/2$, the sum of $D_g+(t/2)E_g$ is $\le t\,\mathcal E_S$ (using $D_0=0$),
so some $g$ has $D_g+(t/2)E_g\le2\mathcal E_S$. Verified.

With $a_j=d(x^{g+1}_i,x^g_j)^2$ (fixed $i$):
$\sum_jG_{ij}d(x^g_i,x^g_j)^2\le2a_i+2\sum_jG_{ij}a_j=4\sum_jA_{ij}a_j$. Hence
$\mathcal E_G(x^g)\le4E_g$ exactly. Then
$\mathcal V(x)\le3(2D_g+\mathcal V(x^g))\le6D_g+12\gamma E_g\le\max\{6,24\gamma/t\}(D_g+(t/2)E_g)\le\max\{12,48\gamma/t\}\mathcal E_S$.
The barycenters $x^g$ lie in the same $X$, so the bound of $G$ applies to them. Correct,
with $C_0=48$.

### S9. Bounded-degree amplification

Parameters. $m\ge4$ is a power of two (since $m>\ell\ge2$), so $t=m^j/4$ is an even power
of two once $m^j\ge8$. $Q=D^{m^j}=D^{4t}$, and all quantities are powers of two, so
$t(2b)^t\mid Q$ if and only if $t(2b)^t\le Q$. That holds for large $D$ with $j$ fixed,
because $2b=4h\le16C_jD$. Integrality: $A=(bI+\mathrm{Adj})/(2b)$, so $tS$ has
denominators dividing $(2b)^t$ and $QS$ is integral. Verified.

Construction. The parts $P_{uv}$ at cloud $u$ have size $QS_{uv}=QS_{vu}$, so they pair
bijectively; parts with $u=v$ are fixed points. The result is an involution $\sigma$ that
sends a uniform port of cloud $u$ to cloud $v$ with probability $S_{uv}$. $H$ gives $h$
arcs and $\sigma$ gives $h$ copies, for degree $2h=b$. The new normalized matrix is
$\tfrac12(\oplus H)+\tfrac12\Sigma_\sigma$, symmetric, and its energy is
$(E_{\rm in}+E_{\rm match})/2$. Verified.

Estimates. $V_0\le\beta E_{\rm in}$, since the barycenter minimizes and
$\min_z Q^{-1}\sum_p d(x_p,z)^2\le\mathcal V_{\rm cloud}\le\beta\,\mathcal E_H$.
$\mathcal E_S(y)\le3(2V_0+E_{\rm match})$ uses the three segments
$y_u\to x_p\to x_{\sigma p}\to y_v$, with $\sigma p$ uniform because $\sigma$ is a
bijection. $\mathcal V(x)\le3(2V_0+\mathcal V(y))$. With $\gamma_S\le C_0(1+\gamma/t)$:
$\mathcal V(x)\le(6+18\gamma_S)V_0+9\gamma_SE_{\rm match}\le2(6+18\gamma_S)\beta\,\mathcal E_{\rm new}$,
using $\beta\ge1$. So $C_1=36$ works. Verified.

Iteration. $\gamma_{\rm new}\le C_1\beta(1+C_0)+(C_1C_0\beta/t)\gamma$. Here $\beta/t\le
4\max\{1,2C'\alpha^j\}/m^j=O((\alpha/m)^j)$, independent of $D$ because $C'$ is.
Choose $j$ so that $C_1C_0\beta/t<1/2$, then $D$. Then $\Gamma=2C_1\beta(1+C_0)$ is
invariant, and the start (one vertex, $b$ loops, $\mathcal V=0$) has bound
$1\le\Gamma$. The orders $Q^n$ are unbounded, the degree is $b$, and the bound $\Gamma$
is uniform over $n$ and over $X\in\mathcal X_F$. The order of choices is $m,\eta,
\varepsilon$, then $j$, then $D$; nothing is circular. Correct.

## Inputs used

- Assumed (not checked): Theorem 4.3 `thm:geometry`; `eq:cur-mid`, `eq:cur-cn`,
  `eq:cur-quad` and the equality statement after `eq:cur-quad` (opposite sides equal);
  Section 2.4 `sec:limits` ultralimit closure; Lemma 2.3 (only in a remark); from
  `ports.tex`, the largest flat dimension $k$ over finite $F$ and the uniform cube
  exclusion (corner distance matrix of the unit $(k+1)$-cube at positive max-norm
  distance from realizable matrices, up to rescaling).
- Classical facts, filled in or named: transitivity of $GL(W)$ on pairs of subspaces with
  given intersection dimension and on direct-sum decompositions; generation of
  $GL_n(\mathbb F_2)$ by transvections; barycenters and the variance inequality in
  complete $\mathrm{CAT}(0)$ spaces (Sturm; Bridson-Haefliger), sketched in the text;
  Bolzano-Weierstrass on a finite array.
- Citations RVW [Def. 6.6], Mendel-Naor [Thm 1.13(V), Sec. 8], [Cor. 1.9], [Thm 3.4]:
  attribution and comparison only. No step depends on them. RVW Definition 6.6 is a
  definition, and the construction is spelled out in full. The one-map estimate replacing
  the Mendel-Naor Cesaro bounds is proved in the text. The question of whether those
  results apply to $\mathrm{CAT}(0)$ spectral spaces therefore does not arise.

## Inputs used

## Issues

1. (minor/expository) Duplication step in `port-graphs.tex`: the bound "probability at
   most $2/M$" and bounded degree both need each original vertex to receive at most one
   duplicate, which is possible because $N<2M$. This is not stated. It is moot anyway,
   since the appendix family already has power-of-two orders $Q^n$.
2. (minor/expository) Uniform-gap limit argument: "all entries are bounded since
   $B_r\le rB_1$" needs the extra factor of the number of type-$r$ pairs (all terms are
   nonnegative). Routine.
3. (minor/expository) "Each $A^i$ has denominator dividing $(2b)^t$, so $QS$ is
   integral": the factor $t^{-1}$ in $S$ is absorbed by the stated divisibility
   $t(2b)^t\mid Q$. Correct but terse.
4. (minor/expository) Notation clash: $Q_\ell$ (cube corners) and $Q$ (cloud size).
5. (minor/expository) The product is not literally the RVW balanced replacement product:
   the inter-cloud step realizes the $t$-step lazy average $S$, not one edge. The text
   proves everything it uses, so only the attribution is loose.
6. (remark) The equality case yields exactly the $2^\ell$ corners with Euclidean cube
   distances (squared distance equals Hamming), at scale $1$ in a member of $\mathcal X_F$.
   That is precisely what the assumed cube exclusion forbids, so the full isometric cube
   is not needed here. The uniformity of $\eta$ (over $X$ and maps, $m$ fixed) and of the
   final Poincare constant (over $n$ and $X$) are both genuine. No external result is used
   as an unproved step.

No Gap found.

## Verdict

Verdict U4: Correct
