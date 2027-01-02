# Two-sided reconstruction for approximate stabilizer rank

**Proposed proof, 15–17 December 2026.** This is a direct modification of [Labib–Russo, arXiv:2612.22763](https://arxiv.org/abs/2612.22763) (LR). It uses the same planar stability input from *Arithmetic tensor geometry*. In particular the conclusion is conditional on the external results used for the planar comparison in LR. For three antipodal wires in Section 9 we apply the same external theorems directly. The argument requires neither the rectangular matrix multiplication formula nor a stability assertion about arbitrary spectral points.

## Result

Let $\psi_m$ consist of $m$ copies of $T$ or $m$ copies of CCZ. For every nonzero vector $v$ on the same registers we obtain
~~~math
 \chi(v) \ \ge\ 2^{cm}\frac{|\langle\psi_m,v\rangle|^2}{\|v\|_2^2}.
~~~
Consequently $\chi_\delta(\psi_m)\ge(1-\delta^2)2^{cm}$ for all $m\ge1$ and $0\le\delta<1$. The exact fractions for T and CCZ appear in [HITS.md](HITS.md) and Section 6, respectively. The following rounded-down constants also work without the prefactor for all sufficiently large $m$ at fixed $\delta$.

| target | LR | proposed |
|---|---:|---:|
| T | 0.003403 | **0.00868535196** |
| CCZ | 0.013612 | **0.027226** |

For T, [Lu–Ding](https://hexagonmath.org/pdf/2612.01599v1) give $561/162500=0.00345230769\ldots$. Two independent reconstructions give **0.008523886** with one rectangle for the swaps. Most of the remaining gain comes from identifying blocks on which every swap acts as the identity. The final step also selects blocks that contain a few swaps.

**Shortest path to the T bound.** Read Sections 1–7 and 10–16 for the construction. [ENTROPY.md](ENTROPY.md) counts the pairs of lists that the matching permits at each of eight steps. [COUPLING.md](COUPLING.md) lets each right block see when its neighbors on the left were selected. This increases the chance that selected blocks meet without changing the probability of selecting any one block. [SPLIT.md](SPLIT.md) uses 26 marks on the left and 23 on the right. [MIXTURE.md](MIXTURE.md) allows 25 or 26 marks on the left and counts both types in a single matching. [NONZERO.md](NONZERO.md) gives a selected block a short path that works even when some of its coordinates are swapped. [HITS.md](HITS.md) uses the number of zero neighbors when deciding how often to select such a block.

<details>
<summary>Intermediate T exponents and where they come from</summary>

| Per T | Change in the argument |
|---:|---|
| 0.006806 | The CCZ estimate and the four-T conversion in LR |
| 0.008465 | Use unpunctured $\mathrm{RM}(2,7)$ |
| 0.008523886 | Mix eight and nine marked coordinates in Section 8 |
| 0.00866523 | [Fix the marked coordinates](#11-fixing-the-25-marked-positions) |
| 0.00867617 | [Send identity wires directly](#12-sending-zero-blocks-directly) |
| 0.00867751 | Mix two block sizes in Section 13 |
| 0.008680069 | Use four covering steps in Section 14 |
| 0.0086801805 | [Use twelve steps](#15-twelve-steps-with-separate-probabilities) |
| 0.00868020028 | [Match the two types](#16-matching-between-types) |
| 0.00868312829 | Use the visible zeros once in Section 17 |
| 0.00868362120 | [Send information back to the left](#18-returning-known-zeros-to-the-left) |
| 0.00868381401 | [Count every mark of the selected blocks](TILTS.md) |
| 0.00868381690 | [Bias the matching](MATCHING.md) |
| 0.00868412305 | [Choose the two lists jointly on a uniform matching](AVERAGE.md) |
| 0.00868438653 | [Count the selection steps using independent labels](ENTROPY.md) |
| 0.00868451234 | [Let the right labels depend on the left labels](COUPLING.md) |
| 0.00868469116 | [Match 26 marks to 23](SPLIT.md) |
| 0.00868510330 | [Use two block sizes on the left](MIXTURE.md) |
| 0.00868523623 | [Allow swaps in selected blocks](NONZERO.md) |
| 0.00868535196 | [Count the neighboring zero blocks](HITS.md) |

</details>

[A separate argument](COLLISION.md) allows arbitrary measured codes at fixed error. The triangle estimate loses the collision entropy of the residual phase. One family improves strictly over every triple subcode at the same directions. The strongest numerical estimate uses the triple condition.

[Section 9](#9-what-changes-when-the-error-decays-exponentially) treats smaller errors separately. It gives $0.0195865$ per T at error $2^{-0.0192m}$, and $0.0587595$ per CCZ at error $2^{-0.0576m}$.

**What changes.** We keep LR's Bell sectors, partial swaps, triangles and Clifford averaging. We can dispense with the test comparing the two halves, the permutation of triples and the list of protected shifts. We use two independent random reconstructions $W_1,W_2$ from the same approximating vector. Use
~~~math
  W_1U^*+(U-W_1)W_2^*
  = UU^*-(U-W_1)(U-W_2)^*. \tag{A}
~~~
Each summand on the left needs just **one** reduced-width preparation. The other matrix can be arbitrary because it acts on the central index and then sends its two outputs along full wires. The residual is a product of errors. Independent random local Pauli operators make its expected squared Frobenius norm small. We use arbitrary local maps only for spectral pricing.

## 1. The same sectors and placements

Let $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt{2}$ and $|CCZ\rangle=CCZ|+++\rangle$. Put $d=2^{2k}$ and $M=2^{2k-r}$. All logarithms are binary. As in LR put
~~~math
 y_a=\sqrt{1-a^2},\quad W_a=2(a+y_a),\quad
 L_x(a)=1-xa-y_x y_a,\quad \lambda=\frac{4(1-y_u)}{W_u}.
~~~
Use a code $D\le\mathbb F_2^k$ of dimension $r=\lfloor\rho k\rfloor$ with generator $G$ and
~~~math
 0<\lambda<1,\quad
 \sum_{z\in D\setminus\{0\}}2^{-\lambda|z|}
 \le 2^{-(I_*-\rho)k+O(\log k)},\quad I_*-\rho>4L_x(u)/W_u . \tag{1}
~~~
For direct preparation from T also require the triple condition
$\sum_i z_i z_i' z_i''=0\bmod 2$ for all $z,z',z''\in D$, including repetitions.

For $a=(v,w)\in\mathbb F_2^{2k}$ define
~~~math
 B_a=2^{-k/2}\sum_j(-1)^{w\cdot j}|j,j+v\rangle,\quad
 p(a)=v*w,\quad \mathcal S_s=\{a:Gp(a)=s\}.
~~~
Here $v*w$ means coordinatewise product. Fix a smallest sector $\mathcal S_s$. It has size at most $M$. Every sector has size at most $2M$ for large $k$ by S47915, using the character expansion and $`\operatorname{tr} S_z=d\,2^{-|z|}`$, using (1) and $\lambda<1$. Let $U$ be the $d\times d$ matrix with column $B_a$ on this sector and zero elsewhere. Then
~~~math
 2^r UU^*=I+R_0,\qquad
 R_0=\sum_{h\ne0}(-1)^{s\cdot h}S_{G^{\mathsf T}h}. \tag{2}
~~~
The partial swap $S_z$ has eigenvalue $(-1)^{z\cdot p(a)}$ on $B_a$.

We use the following consequence of the LR planar comparison (S47912). An approximation $X$ to $I$ with $`\|X-I\|_F^2=o(d)`$ cannot satisfy $H_x(X)\le 4k-\Omega(k)$ uniformly over compatible planar systems. Here $H_x$ is the price on the four sites $(x,y_x),(-x,y_x)$ and their respective antipodes, and $I$ joins antipodes. In fact the comparison gives $\sup_H H_x(X)\ge 4k-o(1)$. It applies to arbitrary complex matrices, including non-Hermitian ones.

As in LR, (1) gives $H_x(R_0)\le4k-\Omega(k)$ uniformly. On the rectangle scaled by $\eta$ at parameter $u$ the price is at most $\eta[4k-W_u(I_*-\rho)k+O(\log k)]$ by folding the swaps. Connecting the four corresponding terminals adds $4k[1-\eta(1-L_x(u))+O(\eta^2)]$. The strict inequality in (1) lets one fix a sufficiently small constant $\eta>0$.

## 2. A cost bound with just one short side

Call $W$ a sum of $N$ preparations if $W=\sum_i V_i K_i$, where each $V_i$ is a scaled stabilizer tensor on $(k,k,\ell)$ qubits and each $K_i$ is an arbitrary column map. For **every** $d\times d$ matrix $Y$, each of $`WY^*`$ and $`YW^*`$ has price at most $4k-\Omega(k)$ uniformly whenever for some $\epsilon>0$
~~~math
 (1+b)\log N\le (1-b)(2k-\ell)-2kL_x(b)-\epsilon k. \tag{3}
~~~
To see this for $`WY^*`$, place the two outer legs of $W$ at $\eta(b,y_b)$ and $\eta(-b,y_b)$, and its third leg at the origin. The tripartite stabilizer bound (S47904) and folding on this triangle give
~~~math
 H(W)\le \eta[2k-(1-b)(2k-\ell)+(1+b)\log N].
~~~
Maps $K_i$ are local at the origin. Apply the map with coefficients $\overline{Y_{j,a}}$ from column $a$ to a pair of indices $j$. Send these along two $k$-qubit wires to the two final input sites, paying $2k$ in total. Send the two outer legs of $W$ to the two final output sites, paying
~~~math
 2k\sqrt{1-2\eta(1-L_x(b))+\eta^2}
 =2k[1-\eta(1-L_x(b))+O(\eta^2)].
~~~
The resulting price is at most $4k-\eta\epsilon k+O(\eta^2 k)$, so choose a small fixed $\eta$. For $`YW^*`$ put the conjugate preparation on the opposite triangle and apply the map $Y$ at the origin. Complex conjugation preserves stabilizers. All steps use the same compatible system, so no symmetry of that system is needed. Only the two outer legs of the preparation incur a transport loss.

## 3. One trial from a single noisy state

Let $f$ be a rank-$`R`$ approximation at distance at most $1/2$ to $k$ CCZ states or $3k$ T states. Write the target as $\psi$. Expand $f-\psi=\sum_e c_e Z^e\psi$ in its orthonormal fault basis. Thus $\sum_e|c_e|^2\le1/4$. Write $\psi=L|+\rangle^{\otimes 3k}$, where $L$ is the diagonal product of CCZ gates or T gates. The unitary $LX^\xi L^*$ is Clifford since conjugation by T sends $X$ to $(X+Y)/\sqrt 2$ and conjugation by CCZ sends $X_i$ to $X_i$ times a CZ on the other two qubits. It fixes $\psi$ and multiplies each fault by $(-1)^{\xi\cdot e}$ for uniform $\xi$.

Choose a uniform binary linear hash $h$ independently with output length
~~~math
 \ell=\big\lceil 2k-r/2+2\log(k+1)\big\rceil .
~~~
The trial on a fault word, with the twirl sign omitted and a single common normalization suppressed, gives
~~~math
 V_e=\sum_{a\in\mathcal S_{s+\Delta_e}}\tau_a\,\epsilon_e(a)\,
 B_a\langle h(a)|,\qquad |\tau_a|=1,\quad \epsilon_e(a)\in\{\pm1\}. \tag{4}
~~~
For $e=0$, $\Delta_0=0$ and $\epsilon_0(a)=1$. The trial matrix
$V=V_0+\sum_e(-1)^{\xi\cdot e}c_e V_e$ has at most $`R`$ stabilizer terms on $(k,k,\ell)$ qubits.

* **CCZ.** Use the first half of the LR product circuit alone. Hadamards on the third register yield product bits $p(a)+e_3$. Project their syndrome onto $s$, erase the product register by plus postselection, append the hash and turn $a$ into $B_a$. Then $\Delta_e=Ge_3$, $\tau_a=1$, and $\epsilon_e(a)=(-1)^{e_1\cdot v+e_2\cdot w}$.
* **T.** Decode each raw triple $(v_i+z_i,w_i+z_i,v_i+w_i+z_i)$ to $(v_i,w_i,z_i)$. Project $z$ into $D$ and decode $z=G^{\mathsf T}q$. With $\zeta=e^{i\pi/4}$, the phase before faults is
~~~math
 \tau_a \zeta^{3|z|}(-1)^{z\cdot(v+w+p(a))},\qquad
 \tau_a=\zeta^{|v|+|w|+|v+w|}.
~~~
Indeed $z_i$ complements a triple of weight zero or two. Controlled Z gates remove $z\cdot(v+w)$. In $|G^{\mathsf T}q|\bmod8$ the triple condition makes the linear coefficients even and the quadratic ones divisible by four, and kills the higher ones. Hence the second factor is a removable Clifford phase. A raw fault $(e_1,e_2,e_3)$ contributes
~~~math
 (-1)^{(e_1+e_3)\cdot v+(e_2+e_3)\cdot w+(e_1+e_2+e_3)\cdot z}.
~~~
Hadamards on $q$ followed by projection onto $s$ give $\Delta_e=G(e_1+e_2+e_3)$ with common scalar $2^{(r-3k)/2}$. Append the hash and turn $a$ into $B_a$. The surviving sign is $\epsilon_e(a)$. The phase $\tau_a$ will be removed only as a scalar when estimating individual columns.

No normalization depends on the fault. In particular a possibly tiny postselection probability has not been used as an error estimate.

## 4. A bound for each column

Fix $a\in\mathcal S_s$. Write $\tau_a^{-1}V|h(a)\rangle=\beta_aB_a+e_a$, with $e_a\perp B_a$. In the ideal contribution $\beta_a=1$, whether or not the hash collides. Distinct faults are orthogonal under the twirl, including orthogonality to the constant for every nonzero fault. Thus
~~~math
 \mathbb E|1-\beta_a|^2\le1/4,\qquad
 \mathbb E\|e_a\|^2\le 4M2^{-\ell}. \tag{5}
~~~
For the second bound, each sector has at most $2M$ labels, and each label other than $a$ collides with probability $2^{-\ell}$. For a fixed fault the other Bell vectors are orthogonal. The total squared coefficient weight including the ideal word is at most $`\|\psi+(f-\psi)\|^2\le9/4`$. More precisely the zero word contributes at most $(9/4)M$ using the smallest sector, and the nonzero words contribute at most $(1/4)2M$. This gives the stated constant. The fault $e=0$ in $f-\psi$ must be combined with the ideal coefficient for this calculation.

Let $P_j$ be the orthogonal projector onto all columns of the first $j$ independent trials and put $P_0=0$. With $`D_j=\|(1-P_j)B_a\|^2`$, subtracting the new trial column and projecting off the old space gives
~~~math
 D_j\le 2|1-\beta_a|^2D_{j-1}+2\|e_a\|^2.
~~~
Thus $\mathbb E D_j\le \tfrac12\mathbb E D_{j-1}+8M2^{-\ell}$, by independence from the past. Take $J=2k$, $W=P_JU$, $E=U-W$. Every column of $W$ lies in the joint span, so $W$ uses $N=JR$ preparations. We have
~~~math
 \max_{a\in\mathcal S_s}\mathbb E\|E|a\rangle\|^2
 \le 2^{-2k}+16M2^{-\ell}=:\theta_k=o(2^{-r/2}). \tag{6}
~~~
Columns outside $\mathcal S_s$ are zero. No simultaneous high-probability guarantee over columns is needed.

## 5. Multiplying errors

Let $Q$ be a uniform product of the commuting Paulis $Z_i Z_i'$ and $X_i X_i'$ on the two outer legs. These are local across the two sites. They multiply $B_{v,w}$ by all binary characters $(-1)^{p\cdot v+q\cdot w}$ uniformly. Write $D_Q$ for the diagonal matrix of these signs on the column space. Then $QUD_Q=U$. Replacing $W$ by $QWD_Q$ preserves its preparation bound, and $E$ becomes $QED_Q$. Consequently $\mathbb E(E^*E)$ is diagonal, supported on $\mathcal S_s$, with entries at most $\theta_k$. This is a separate randomization from the input twirl.

Take two independent draws $W_1,W_2$ with errors $E_i=U-W_i$. Independence and cyclicity of trace give
~~~math
 \mathbb E\|E_1E_2^*\|_F^2
 =\operatorname{tr}\big((\mathbb E E_1^*E_1)(\mathbb E E_2^*E_2)\big)
 \le M\theta_k^2.
~~~
Set $`X=2^r[W_1U^*+(U-W_1)W_2^*]-R_0`$. By (A) and (2),
~~~math
 \mathbb E\frac{\|I-X\|_F^2}{d}\le\frac{2^{2r}}d M\theta_k^2=2^r\theta_k^2=o(1).
~~~
Choose a realization attaining at most the mean. If (3) held on a subsequence, both products in brackets would have a linear saving by Section 2, as would $R_0$. Folding the three terms costs only $O(1)$. This contradicts the planar comparison. We conclude for $m=k$ in the CCZ case and $m=3k$ in the T case that
~~~math
 \liminf\frac{\log\chi_{1/2}(\psi_m)}{m}\ \ge\;
 \frac{(1-b)\rho/2-2L_x(b)}{(m/k)(1+b)}. \tag{7}
~~~

## 6. Arithmetic and finite lengths

Use the following pairs $(a,y_a)$ and parameters. The constants are rational and (1) is strict.

| parameter | CCZ | direct T |
|---|---:|---:|
| $x,y_x$ | $(3959,5040)/6409$ | $(836,1323)/1565$ |
| $u,y_u$ | $(299,180)/349$ | $(663,616)/905$ |
| $b,y_b$ | $(1679,2400)/2929$ | $(612,1075)/1237$ |
| $\lambda$ | $338/479$ | $578/1279$ |
| $I_*$ | $218/703$ | $0.20665$ |
| $\rho$ | $0.215112$ | $0.159598$ |
| right side of (7) | $53603867/1968844800$ | $7888789/925979200$ |

For CCZ take the random binary code of LR. The average moment per bit is $(1+2^{-\lambda})/2<(1+0.6131719)/2<2^{-218/703}$. For T use the code constructed in Section 7 below, which depends only on $\lambda$ and the rate of the final random subcode. Take $k$ through multiples of 120. For the simpler direct T bound take multiples of 128, $I_*=0.20570$, $\rho=0.15864$, and use independent $\mathrm{RM}(2,7)$ blocks without punctures. Its moment is checked from the same weight table, and (7) gives $587911/69448440>0.008465$.

In each case a random linear map from $r$ bits into the ambient code sends nonzero inputs to uniform words. The expected sum in (1) is below one for large $k$, so a map attaining at most its mean is injective. The construction of the matched ambient code in Section 7 gives the polynomial factor in (1).

For normalized $v$ of positive squared fidelity $F$, average $\lceil4 F^{-j}\rceil$ independent Clifford twirls of $v^{\otimes j}$ divided by $\langle\psi_m,v\rangle^j$ as in LR (S47920). The expected squared error is at most $1/4$ and the rank is at most $\lceil4 F^{-j}\rceil\chi(v)^j$. Taking $j$ to infinity through multiples of the input block length in (7) proves $\log\chi(v)-\log F\ge cm$ with $c$ equal to the exact fraction in the table. Projecting the target onto the line of an approximant at error $\delta<1$ gives $F\ge1-\delta^2$. The strict margins over the rounded exponents absorb the prefactor at fixed error.

## 7. The matched code

The following variant of the punctured construction in S41814 uses an average over all marked sets. Here $m$ denotes the number of inner blocks, $k=120m$, $I_*=0.20665$ and $\lambda=578/1279$.

Let $C=\mathrm{RM}(2,7)$, the evaluations of multilinear polynomials of degree at most two on $\mathbb F_2^7$. Its dimension is $1+7+21=29$. The triple condition holds because a product of three such polynomials has degree at most six, and every monomial of degree at most six has even weight on the seven-dimensional cube.

Take $m$ independent blocks of $C$. In each choose eight positions uniformly without replacement. Pair the $8m$ marked positions by one uniform perfect matching across all blocks. Impose equality within each of the $4m$ pairs, then delete all marked coordinates. The resulting code $H$ has length $120m$. The constrained space before deletion has dimension at least $25m$. Its uniform distribution pushes forward to the uniform distribution on $H$ since deletion is linear. Every deleted pair contributes twice the same bit to a triple overlap. Thus $H$ satisfies the triple condition. No independence or full rank of the punctured columns is required.

Use $q=731072/10^6>2^{-\lambda}$, where $\lambda=578/1279$. Let $A_w$ be the number of words of weight $w$ in $C$, and put

~~~math
 F(t)=2^{-29}\sum_{w=0}^{128} A_w
 \sum_{j=0}^8\frac{\binom wj\binom{128-w}{8-j}}{\binom{128}8}\,q^{w-j}t^j.
~~~

A term with an impossible $j$ is zero. The coefficient of $t^j$ is the expected weight $q^{\text{retained ones}}$ of a uniform word with the indicator of $j$ marked ones included. The finite certificate below gives

~~~math
 \frac{16 F(t)}{(1+t^2)^4}< B=\frac{3428}{10^{11}}<2^{-120 I_*}\qquad(t\ge0). \tag{8}
~~~

To see how this yields (1), let $N=8m$ and $a_j=[t^j]F(t)^m$. Given $j$ marked ones, the probability that they are a union of matched pairs is zero for odd $j$, and $\binom{N/2}{j/2}/\binom Nj$ for even $j$. Consequently

~~~math
 \mathbb E_{\rm marks,matching}\mathbb E_{h\in H} q^{|h|}
 \le 2^{4m}\sum_{j\ {\rm even}}a_j\frac{\binom{N/2}{j/2}}{\binom Nj}.
~~~

Indeed, on each fixed realization the uniform average over the constrained space is at most $2^{4m}$ times the average over $C^m$ with the constraint indicator inserted. The bound follows by averaging. For $p=j/N$, the binomial ratio is at most $(N+1)2^{-Nh_2(p)/2}$, by the elementary type bounds for binomial coefficients. Meanwhile $a_j\le F(t)^m/t^j$ for $t>0$. Take $t=\sqrt{p/(1-p)}$, with endpoints interpreted by limits. Then $t^{-j}2^{-Nh_2(p)/2}=(1+t^2)^{-N/2}$. Equation (8) gives an upper bound of $(N+1)^2B^m$ for the double expectation.

Fix an $H$ attaining at most this bound. For a uniform linear map $A:\mathbb F_2^r\to H$, each nonzero input has uniform image. The expectation of $\sum_{v\ne0}2^{-\lambda |Av|}$ is at most $2^r(N+1)^2 B^m$. Choose a map attaining at most the expectation. For large $m$ this is below one, so a nonzero kernel vector is impossible. Its image $D$ has dimension $r$ and satisfies (1).

### Checking the finite inequality

The weight distribution of $C$ is

| $w$ | 0 | 32 | 48 | 56 | 64 | 72 | 80 | 96 | 128 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $A_w$ | 1 | 10668 | 5291328 | 112881664 | 300503590 | 112881664 | 5291328 | 10668 | 1 |

For a quadratic with alternating polar matrix of rank $h$, squaring its Walsh sum and summing over differences shows that each sum is zero or has magnitude $2^{7-h/2}$. Indeed the inner character sum vanishes off the radical. On the radical the remaining phase is linear, so exactly $2^h$ linear terms contribute a nonzero sum. The two constants give opposite signs. Bordering a $d$-dimensional alternating matrix of rank $h$ by a column and its transpose gives $2^h$ choices preserving rank and $2^d-2^h$ raising it by two, by reduction to symplectic normal form. This gives the table without enumerating $2^{29}$ words.

The accompanying [verify.py](verify.py) checks the table, all rational parameters and (8). For the latter, put $P(t)=B(1+t^2)^4-16F(t)$ and substitute $t=z/(1-z)$. The Bernstein coefficients of $(1-z)^8P(z/(1-z))$ on $[0,1]$ are $[t^j]P(t)/\binom8j$. Exact bisection gives five intervals with strictly positive Bernstein coefficients. Bernstein basis functions are nonnegative and sum to one. The comparisons with fractional powers of two use integer powers only.

## 8. Mixing eight and nine marks

The improvement from $0.008519$ to $0.008523886$ only changes the moment estimate. Group the Reed–Muller blocks in threes. In each group mark eight coordinates in the first block and nine in each of the other two, independently and uniformly within each block. Match the $26m$ marks in one uniform perfect matching across all $m$ groups. As in Section 7 impose equality within pairs and delete the marked coordinates. Then $k=358m$, the number of constraints is $13m$, and the triple condition still holds.

For $p=8,9$ write $F_p$ for $F$ with $8$ replaced by $p$ in the sum and the binomial factors, with the same $q$ in both polynomials. Use
~~~math
 \lambda=\frac{4802}{10721},\qquad q=\frac{7331061539}{10^{10}}>2^{-\lambda},
 \qquad I_*=\frac{132323}{644400}.
~~~
The same calculation now uses $F_8(t)F_9(t)^2$ for one group. The verifier certifies
~~~math
 \frac{2^{13}F_8(t)F_9(t)^2}{(1+t^2)^{13}}
 <\frac{74207674}{10^{30}}<2^{-358 I_*}
 \qquad(t\ge0).
~~~
The polynomial after clearing denominators has degree 26. The Bernstein test uses 14 intervals with rational endpoints. With $N=26m$ the type estimate of Section 7 gives the moment bound $(N+1)^2 2^{-358m I_*}$. The same random linear map then gives (1).

Choose
~~~math
\begin{aligned}
 &(x,y_x)=\frac{(1003,1596)}{1885},\qquad
 (u,y_u)=\frac{(5537,5184)}{7585},\\[2pt]
 &(b,y_b)=\frac{(11544,20383)}{23425},\qquad
 \rho=\frac{79392343}{500000000}.
\end{aligned}
~~~
The slack in (1) is $1504500859/3255683593500000000>0$. Substitution in (7) and the finite-length argument of Section 6 give
~~~math
 c_T^{\rm low}=\frac{337119181047991}{39549939000000000}
 =0.00852388624538\ldots
~~~
for the squared-fidelity bound on $T$ powers. Section 10 improves this by using several rectangles.

## 9. What changes when the error decays exponentially?

Let $m$ denote the number of copies of the target. In this section each entry means a lower bound on $\liminf_{m\to\infty}m^{-1}\log_2\chi_{\delta_m}(\psi_m)$ under the stated error hypothesis.

| Target | Error at most | Four sites | Six sites |
|---|---:|---:|---:|
| T | $2^{-0.0163m}$ | $0.019329$ | $0.0195129$ |
| T | $2^{-0.0192m}$ | $0.019218$ | $0.0195865$ |
| CCZ | $2^{-0.0576m}$ | $0.0587595$ | same |

For T, the four-site column uses S47912. The six-site column uses the same theorems of *Arithmetic tensor geometry* for one more antipodal wire. For CCZ one can measure the syndrome as in Section 3 and use four sites throughout. S47914 gave $0.01455$ for T at error $o(2^{-0.0254375m}/m)$ and S47906 together with S47912 gave $0.0582$ for CCZ at error $o(2^{-0.10175m}/m)$. The new estimates apply in particular to those regimes. The rates in this table cannot replace the fixed-error rates in Sections 6 and 8.

### 9.1. A tradeoff for measured syndromes

In Sections 3–5 let $m=\tau k$ and assume $\delta_m\le 2^{-\kappa m}$ with fixed $\kappa>0$. Keep the code and the smallest sector. Use
~~~math
 t=\max(0,r/2-2\kappa m),\qquad
 \ell=\big\lceil 2k-r+t+2\log(k+1)\big\rceil .
~~~
For a fixed $a$ in that sector let $I_a$ indicate that no other member of the sector hashes to $h(a)$. Its probability is at least $1-M2^{-\ell}\ge1/2$ for large $k$. On this event the ideal word and its scalar perturbation contribute nothing to $e_a$ in (5). For the other faults we may drop the indicator in the nonnegative bound after averaging over the twirl. Thus
~~~math
 \mathbb E[I_a\|e_a\|^2]\le 2\delta_m^2 M 2^{-\ell}.
~~~
The twirl bound on $|1-\beta_a|^2$ is at most $\delta_m^2$ for every hash. Use the projection update only on isolation and monotonicity of $D_j$ otherwise. For large $k$,
~~~math
 \mathbb E D_j\le\tfrac34\,\mathbb E D_{j-1}+4\delta_m^2 M2^{-\ell}.
~~~
With $J=8k$ this gives $\theta_k\le (3/4)^{8k}+16\delta_m^2M2^{-\ell}=o(2^{-r/2})$. Equation (7) becomes
~~~math
 \liminf\frac{\log\chi_{\delta_m}(\psi_m)}m\ge
 \frac{(1-b)\min(\rho,\rho/2+2\kappa\tau)-2L_x(b)}{\tau(1+b)}. \tag{9}
~~~
For $\kappa=0$ the formula applies for fixed error below one by the earlier Clifford averaging argument. For $\kappa>0$ and lengths between consecutive allowed multiples one may pad the approximant with a bounded number of exact target copies. This costs a bounded rank factor and multiplies the error envelope at the next multiple by at most a constant. The logarithmic slack in $\ell$ absorbs it.

This proves the CCZ row with $\tau=1$ and the first column of parameters in Section 9.5. In that case $4\kappa>\rho$.

### 9.2. An unmeasured control for T

We can avoid the triple condition for small errors by keeping a control register, following the controlled-swap formulation of [Liu–Zhou](https://hexagonmath.org/pdf/2612.01733v1). The T encoding below and the product of errors in (A) change the rate. Fix $g=1$ or $2$. Group $k$ Bell pairs into $k/g$ groups of $g$ pairs, and put
~~~math
 \tau=2+1/g,\quad m=\tau k,\quad r=\lfloor\rho k\rfloor .
~~~
Take a random binary linear map from $r$ bits into $k/g$ bits, repeating each output bit $g$ times to form $G^{\mathsf T}h$. For (1) choose
~~~math
 I_*<-\frac1g\log_2\left(\frac{1+2^{-g\lambda}}2\right),\qquad
 I_*-\rho>4L_x(u)/W_u.
~~~
As before the first moment gives a map satisfying (1), automatically injective for large $k$. No divisibility condition is used.

Let $|\widehat s\rangle=2^{-r/2}\sum_h(-1)^{h\cdot s}|h\rangle$. Now $U$ has all $4^k$ columns,
~~~math
 U|a\rangle=|\widehat{Gp(a)}\rangle B_a,\qquad
 2^rUU^*=I+R,\qquad
 R=\sum_{h\ne0}X^h\otimes S_{G^{\mathsf T}h}. \tag{10}
~~~
The equality follows on the Bell basis since $\sum_h(-1)^{s\cdot h}X^h=2^r|\widehat s\rangle\langle\widehat s|$. The identity has dimension $2^{2k+r}$.

In one group use raw T bits $y+z1^{2g+1}$, where $z$ is its control bit. The vector $y$ is even. For $g=1$ form it from $v_1,w_1$ with respective columns $110,101$. For $g=2$ use the following four columns for $v_1,w_1,v_2,w_2$,
~~~math
 11000,\quad10100,\quad11110,\quad11101.
~~~
They are bases of the respective even subspaces. Parity recovers $z$. In both cases
~~~math
 |y|/2\equiv v_1+w_1+\sum_{j=1}^g v_j w_j \pmod2 .
~~~
Indeed the polar form of $|y|/2\bmod 2$ on even words is the binary dot product and the displayed bases are symplectic. Complementing $y$ multiplies the phase by $\zeta^{2g+1}(-1)^{|y|/2}$. Remove $(-1)^{z(v_1+w_1)}$ by controlled Z gates.

After the linear decoding, project all controls into the image of the map on $k/g$ bits before repetition and decode them to $h$. Copy $a$ to the column register, then form $B_a$. Up to a common scalar the remaining factors besides (10) are $\prod_{\rm groups}\zeta^{|y|}$, depending only on $a$, and $\prod_{\rm groups}\zeta^{(2g+1)z}$, depending only on $h$. Remove the former at the column site and the latter at the first outer site, which holds the entire control. These two arbitrary maps are applied only when bounding spectral prices. All earlier operations preserve stabilizer decompositions.

### 9.3. Error estimate

Apply the input twirl of Section 3 to a rank-$`R_f`$ approximant $f$ with $`\|f-\psi_m\|\le\delta_m`$. In a group the raw fault $e$ contributes $(-1)^{e\cdot y+z|e|}$. For each fault the output has the same common normalization, a column sign and a shifted Fourier label in (10). Write $W$ for the trial, including the two local maps, and $E=U-W$. The Bell labels imply that $E^*E$ is diagonal for every draw. Orthogonality of the twirl signs gives $`\mathbb E\|E|a\rangle\|^2\le\delta_m^2`$ for every $a$.

Use two independent trials from $f$ and $`X=2^r[W_1U^*+(U-W_1)W_2^*]-R`$. By (A),
~~~math
 \mathbb E\frac{\|I-X\|_F^2}{2^{2k+r}}
 \le \frac{2^{2r}}{2^{2k+r}}\,4^k\delta_m^4=2^r\delta_m^4 .
~~~
Thus $\rho<4\kappa\tau$ suffices at error $2^{-\kappa m}$. Padding as in Section 9.1 covers all lengths. There is no hash in this argument.

### 9.4. The direction of the control wire

Take unit directions $A=(x,y_x), B=(-x,y_x), C=(b,y_b)$ and their antipodes. Put the two Bell legs at $A,B$ and the control at $C$. The three identity wires have total price $4k+2r$. The needed comparison is a direct instance of [*Arithmetic tensor geometry*, Theorems 5.8 and 8.1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026). In Theorem 8.1 take three two-point supports of dimensions $2^k,2^k,2^r$ with antipodal ends. Use its last clause with arbitrary complex matrices and zero modular error. The common geometric bound is zero by taking the origin, so $K_L=0$. For $`\epsilon=\|I-X\|_F/\|I\|_F=o(1)`$ the deficit in the supremum is at most $\Delta(S)h_2(\alpha)/(1-\alpha)=o(1)$, where $\alpha=\log_2(1+3\epsilon)$ and $\Delta(S)$ is the hull semiperimeter. As with S47912 we take these two external results as unchecked inputs.

For $`R`$ in (10), move the four data terminals to the rectangle of Section 1 at scale $\eta$. Put the inner control terminals at $\pm\eta C/4$, inside this rectangle for both choices below. They do not enlarge the hull. The tensor $X^h$ is one wire followed by a local permutation. The two transport segments and the inner control wire are collinear and cost exactly $2r$ altogether. Thus (1) gives $H(R)\le4k+2r-\Omega(k)$ uniformly.

For either term involving $W_i$, put its tripartite source at $\eta C,\eta(-b,y_b),0$, or the reflection for $W_i^*$. Its qubit widths are $k+r,k,2k$. By S47904 the cost after folding and the local maps is at most
~~~math
 \eta[2k+br+(1+b)\log R_f].
~~~
Send the two data legs as in Section 2 and the control radially at cost $(1-\eta)r$. The arbitrary opposite side costs $2k+r$. The total is at most
~~~math
 4k+2r+\eta[(1+b)\log R_f-(1-b)r+2k L_x(b)]+O(\eta^2 k).
~~~
As in Section 5 a linear saving would contradict the comparison. Thus
~~~math
 \liminf\frac{\log\chi_{\delta_m}(T^{\otimes m})}{m}
 \ \ge\ \frac{(1-b)\rho-2L_x(b)}{\tau(1+b)} . \tag{11}
~~~

For the four-site version put the control at $A$ and its partner at $-A$. Its transport from the triangle costs an extra $\eta r L_x(b)+O(\eta^2k)$. For $`R`$ use $\pm\eta A/4$ on the inside. Subtract $\rho L_x(b)$ in the numerator of (11). The remaining proof uses exactly S47912.

### 9.5. Certificates

| Parameter | $g=1$ | $g=2$ |
|---|---:|---:|
| $(x,y_x)$ | $(78923,94764)/123325$ | $(36059,51060)/62509$ |
| $(u,y_u)$ | $(340,189)/389$ | $(272,225)/353$ |
| $(b,y_b)$ | $(15648,24265)/28873$ | $(124356,215683)/248965$ |
| $\lambda$ | $400/529$ | $256/497$ |
| $q>2^{-g\lambda}$ | $236830737/400000000$ | $979297369/2000000000$ |
| $I_*$ | $6101/18539$ | $1525/7176$ |
| $\rho$ | $230093637/10^9$ | $162999681/10^9$ |
| right side of (11) | $516195545888809/26354651160000000$ | $1138382102153310061/58339805972500000000$ |

For each column the verifier checks $((1+q)/2)<2^{-g I_*}$, both strict margins, the geometry and all the finite local phases. The first column with $\tau=1$ in (9) gives $0.0587595194\ldots$ for CCZ.

## 10. Choosing a rectangle after counting the marked ones

We can increase the fixed-error T exponent to **0.008664**. Only the bound for the sum of partial swaps changes. A single rectangle is a poor fit for two different populations in the matched code. Words with very few marked ones are rare, and for them it is more important to avoid a large transport cost. The other words can use a larger swap saving.

### 10.1. A sufficient condition with several rectangles

Fix finitely many $u_i\in(0,1)$ and write
~~~math
 \lambda_i=\frac{4(1-y_{u_i})}{W_{u_i}}\in(0,1),
 \qquad d_i=\frac{4L_x(u_i)}{W_{u_i}} .
~~~
Partition the nonzero words of $D$ into classes $D_i$ in any way. In place of the moment condition in (1) it is enough that for some $\epsilon>0$,
~~~math
 \sum_i\sum_{z\in D_i} 2^{k d_i-\lambda_i |z|}
       \le 2^{-\epsilon k}.                                      \tag{12}
~~~
First, $\sum_{z\ne0}2^{-|z|}$ is bounded by this sum, so the sector sizes used in Sections 1 and 4 still hold. Second, in (2) group the swaps by $D_i$. On the rectangle at $u_i$ and scale $\eta$, the group has price at most
~~~math
 \eta\left[4k+W_{u_i}\log_2
           \sum_{z\in D_i}2^{-\lambda_i |z|}\right]
 \le\eta[4k-4kL_x(u_i)-W_{u_i}\epsilon k].
~~~
Ignore empty groups. The connecting wires add $4k[1-\eta(1-L_x(u_i))+O(\eta^2)]$. A fixed small $\eta$ works for every group, since the list is finite. All groups have now reached the same outer sites. Folding there costs only a constant above the largest price. This proves the linear saving on $R_0$ used in Section 5. Each calculation uses the same compatible system. All subsequent steps giving (7) are unchanged.

### 10.2. Twenty-five marks per block

Let $m$ be even, $k=103m$ and $N=25m$. Start with $m$ copies of $\mathrm{RM}(2,7)$ and mark 25 uniformly chosen coordinates of each independently. Impose equality on the pairs of a uniform perfect matching of all $N$ marks and then delete the marks. As in Section 7 the remaining code satisfies the triple condition. Every retained word has a unique lift to the constrained code, since the minimum weight of a nonzero block is 32. For each retained word count the number $j$ of ones on the deleted coordinates of that lift, and set
~~~math
 t=\sqrt{j/(N-j)}
~~~
with $t=\infty$ for $j=N$. Assign the word to class $i$ according to $t$, as specified below.

Use
~~~math
 (x,y_x)=\frac{(507873,815864)}{961025},\qquad
 (b,y_b)=\frac{(30349,54180)}{62101},\qquad
 \rho=\frac{399259}{2500000}.
~~~
Let $F_{25}(q,t)$ be the polynomial of Section 7 with 25 in place of 8 and $q$ variable. On the interval for $i$ the certificate proves
~~~math
 \frac{2^{25}F_{25}(2^{-\lambda_i},t)^2}{(1+t^2)^{25}}
 <2^{-206(\rho+d_i)}.                                           \tag{13}
~~~
The inequality is strict on the closed intervals, including the limiting value at infinity. Thus there is a common $\sigma>0$ for which it still holds with $\rho+\sigma$.

Indeed, for a fixed $j$ belonging to class $i$, the expected contribution to the uniform moment of a retained word, before multiplying by $2^{kd_i}$, is bounded as in Section 7 by
~~~math
 2^{N/2}\frac{\binom{N/2}{j/2}}{\binom Nj}
 [v^j]F_{25}(2^{-\lambda_i},v)^m
 \ \le\ (N+1)
 \left(\frac{2^{25}F_{25}(2^{-\lambda_i},t)^2}{(1+t^2)^{25}}\right)^{m/2}.
~~~
This is for even $j$, the odd contribution being zero. The expectation is over both marks and matching. The left side is an upper bound because the matching imposes at most $N/2$ independent equations. After multiplying by $2^{kd_i}$ and summing over $j$, the expected weighted moment, including the zero word, is at most $(N+1)^2 2^{-k(\rho+\sigma)}$.

Choose a uniform linear map of $\lfloor\rho k\rfloor$ bits into this random retained code. Each nonzero input has uniform image conditional on the code. Thus the expected sum in (12), taken over nonzero inputs, is at most $(N+1)^2 2^{-k\sigma}$. A realization attaining at most the mean has no nonzero kernel element for large $m$, since its contribution would be at least one. The image supplies the desired $D$, with any fixed $\epsilon\in(0,\sigma)$ eventually.

Equation (7) with three T states per pair and the averaging argument of Section 6 now give the squared-fidelity bound for every length at
~~~math
 c=\frac{4440973777247}{512577468750000}
 =0.00866400504898\ldots .
~~~
In particular at any fixed $\delta<1$ the lower bound $2^{0.008664n}$ holds for all sufficiently large $n$.

### 10.3. Finite certificate for (13)

Read each triple $(a,h,l)$ as a left endpoint $a/2000$ and a direction
$(u_i,y_{u_i})=(2hl,l^2-h^2)/(h^2+l^2)$. Each interval ends at the next left endpoint and the last ends at infinity. Either choice at a common boundary works.

~~~text
(0,20,69), (319,32,99), (619,41,114), (887,7,18),
(1109,16,39), (1281,45,106), (1402,42,97), (1477,7,16),
(1518,51,116), (1538,41,93), (1550,34,77), (1557,19,43),
(1561,23,52), (1569,35,79), (1584,4,9), (1618,43,96),
(1733,54,119),
~~~

The verifier rounds $2^{-\lambda_i}$ up to a multiple of $2^{-38}$ and the right side of (13) down to a multiple of $2^{-96}$ using rational bounds on the exponential series. It clears denominators and checks positivity of the difference after moving both sides to one degree-50 polynomial. For endpoints $a/b,c/d$, use the substitution $t=(a+cz)/(b+dz)$ and multiply by $(b+dz)^{50}$. Strictly positive coefficients certify positivity on the interval including the leading coefficient at infinity when $d=0$. If needed, split $z\ge0$ at 1 and repeat on each part. The 17 directions require 22 subintervals in all.

## 11. Fixing the 25 marked positions

The random choice of marks in Section 10 occasionally leaves an entire word of weight 32 on the retained coordinates. We can prevent this by choosing the same 25 positions in every block. The matching of the marked positions remains random.

Index the points of $\mathbb F_2^7$ by their binary expansions from 0 to 127. Use this set $J$ of marks in each block.
~~~text
0 1 11 14 24 28 31 37 41 48 49 50 64 66 70 74 84 96 99 102 105 117 118 120 126
~~~
In place of the hypergeometric average $F_{25}$ use the exact polynomial
~~~math
 F_J(q,t)=2^{-29}\!\!\sum_{w\in\mathrm{RM}(2,7)}
      q^{|w_{J^c}|}t^{|w_J|}.
~~~
For example, of the 10,668 words of weight 32, none misses $J$, twelve have one marked one, and 178 have two. The entire polynomial enters the calculation. Use
~~~math
 (x,y_x)=\frac{(624312,1000535)}{1179337},\qquad
 (b,y_b)=\frac{(1105,1968)}{2257},\qquad
 \rho=\frac{1601111}{10^7}.
~~~
Take the following directions as in Section 10.3, this time dividing the first column by **10000**.
~~~text
(0,36,125), (1567,29,90), (3025,5,14), (4284,5,13),
(5324,15,37), (6145,47,112), (6737,3,7), (7125,36,83),
(7350,24,55), (7463,7,16), (7523,32,73), (7562,43,98),
(7583,18,41), (7602,29,66), (7622,51,116), (7641,11,25),
(7663,48,109), (7685,26,59), (7710,15,34), (7756,42,95),
(7833,55,124), (8027,43,96), (8460,41,90),
~~~
The verifier checks (13) with $F_J$ on each of the 23 intervals. It generates the 28 linear and quadratic monomials as 128-bit evaluation vectors. It splits these into two halves and XORs every word from one half with every word from the other. This counts each polynomial with zero constant term exactly once. Add the complementary words to account for the constant term. The rest of the check is the rational calculation from Section 10.3.

Section 10.2 only needs the product moment of the independent inner words before matching. With the marks fixed this is $F_J(q,t)^m$ instead of $F_{25}(q,t)^m$. The perfect matching probability and all steps after (13) therefore apply as written. Equation (7) and the all-length argument give the fixed-error T bound with
~~~math
 c=\frac{16104879678163}{1858561403437500}
 =0.00866523949565\ldots>0.00866523 .
~~~

## 12. Sending zero blocks directly

We obtain the fixed-error T rate **0.00867617**. Use the marks from Section 11. In a retained word a whole block of 103 bits can be zero. A sum of partial swaps with the same known zero blocks factors as the identity on those blocks times a smaller sum. This allows the identity wires to bypass one rectangle. Revealing the zero blocks one at a time would introduce too many groups. We cover the possible zero sets by fewer, smaller sets.

### 12.1. Two inner rectangles

Write $X=(x,y_x)$, $U=(u,y_u)$ and $C=(a,y_a)$ for positive unit directions. A rectangle specified by a positive vector has the four sign choices for its corners. Use the semiperimeters $W_x,W_u,W_a$ of Section 1. Fix a positive step $l$, put $V=U+lC$ and write
~~~math
\begin{aligned}
 &W_V=W_u+lW_a=(1+\alpha)W_u,\qquad
 s=\|V\|_2,\\[2pt]
 &d=\frac{4[L_x(u)+l L_x(a)]}{W_u},\qquad
 g=\frac{4n(1+l-s)}{W_u}.
\end{aligned}
~~~
Here $n=103$ and $k=nm$. Use $\lambda=4(1-y_u)/W_u$ as before. For $0\le p<1$ put
~~~math
 A=(1-p+p2^{g/\alpha})^{-\alpha},\qquad B=(1-p)^{-\alpha}.
~~~
We may also omit the second rectangle, setting $l=0$, $A=B=1$. Let $j(z)$ be the number of zero blocks of $z$.

**Claim.** For a class $\mathcal D$ of words, it suffices for a uniform linear saving on their signed swap sum that
~~~math
  2^{kd}\sum_{z\in\mathcal D} 2^{-\lambda|z|} A^{j(z)} B^{m-j(z)}
  \le 2^{-\epsilon k}. \tag{14}
~~~
This reduces to Section 10.1 when $l=0$. Moreover the summand including $2^{kd}$ is at least $2^{-|z|}$ when $\lambda<1$. Indeed $s\ge X\cdot V$ implies $g\le nd$, so $A\ge 2^{-nd}$ and $B\ge1$.

### 12.2. The covering argument

Fix $j=j(z)$ and $0\le h\le j$. Every $j$-subset of the $m$ blocks contains a member of a family of at most
~~~math
      (m+2)\binom mh\big/\binom jh
~~~
sets of size $h$. In fact a uniform $h$-set hits a given $j$-set in this sense with probability $\binom jh/\binom mh$. Taking $\lceil(m+1)\binom mh/\binom jh\rceil$ independent draws, the probability of missing any $j$-set is bounded by $2^m e^{-(m+1)}<1$.

Assign each word to one contained set of this family. Use the rectangles at $\eta U$ and $\eta V$ for a small fixed scale $\eta$. Within a group $\mathcal G$ let $M_{\mathcal G}=\sum_{z\in\mathcal G}2^{-\lambda |z|}$. On the $k-nh$ remaining coordinates, folding at $\eta U$ costs at most
~~~math
  \eta\left[4(k-nh)+W_u\log_2 M_{\mathcal G}\right].
~~~
Send those legs to $\eta V$ at cost $4\eta l(k-nh)$. The $nh$ omitted coordinates require only antipodal wires at $\eta V$, of total cost $4\eta s nh$. Thus at $\eta V$ the price of the group is bounded by
~~~math
 \eta\left[4k(1+l)+W_u\log_2(2^{-gh}M_{\mathcal G})\right].
~~~
This works for any signs and also for $nh=k$. Discard empty groups. Fold the groups at $\eta V$. If there are $N$ of them, use
~~~math
 \left(\sum_{\mathcal G} M_{\mathcal G}^{1/(1+\alpha)}\right)^{1+\alpha}
 \le N^\alpha\sum_{\mathcal G} M_{\mathcal G}.
~~~
The resulting bound has the same form with $2^{-gh}M_{\mathcal G}$ replaced by
~~~math
 (m+2)^\alpha Q_h\!\!\sum_{z\in\mathcal D:\,j(z)=j}2^{-\lambda |z|},
 \qquad
 Q_h=2^{-gh}\left(\binom mh\big/\binom jh\right)^\alpha .
~~~

We may choose $h$ separately for each $j$. Give $Q_h^{-1/\alpha}$ value zero for $h>j$. Its expectation for $h\sim{\rm Bin}(m,p)$ is
~~~math
 \sum_{h=0}^j\binom jh(p\,2^{g/\alpha})^h(1-p)^{m-h}
 =(1-p+p\,2^{g/\alpha})^j (1-p)^{m-j}.
~~~
Some $h\le j$ therefore satisfies $Q_h\le A^j B^{m-j}$. Folding the $m+1$ possible values of $j$ costs at most another $O(\eta\log(m+1))$. Finally send the four legs from $\eta V$ to the target rectangle at $X$. This costs $4k[1-\eta X\cdot V+O(\eta^2)]$. Since $4(1+l-X\cdot V)=W_u d$, (14) implies a price at most $4k-\eta W_u\epsilon k+O(\eta^2 k)+O(\eta\log(m+1))$. This proves the claim for a sufficiently small constant $\eta$. The same proof works with a fixed finite list of choices of the parameters, by folding their sums at the target.

### 12.3. From the cover to a rate

Take the matched code of Section 11. Its minimum block weight before deletion is 32, so a zero retained block comes only from the zero word. For the corresponding parameters replace $F_J$ by
~~~math
 \widehat F(q,t)=B(F_J(q,t)-2^{-29})+2^{-29}A .
~~~
A nonzero block now carries factor $B$ and a zero block carries $A$. Test
~~~math
 \frac{2^{25}\widehat F(2^{-\lambda},t)^2}{(1+t^2)^{25}}
         < 2^{-206(\rho+d)}. \tag{15}
~~~
The counting variable for picking an interval is still the total number of **marked ones** as in Section 10.2. The number of zero blocks is used only to price each such class. In the matching calculation the weighted moment before matching is $\widehat F(q,t)^m$, since the extra factors multiply across the independent blocks. Thus (15) gives (14) for the random subcode by the first-moment argument of Section 10.2. Here we use the lower bound following (14) both to rule out a kernel and to control the sector sizes. The remaining steps are Sections 2–6, with the same unchecked input S47912.

### 12.4. Parameters for (15)

Use
~~~math
\begin{aligned}
 &X=(74160,118991)/140209,\\[2pt]
 &(b,y_b)=(66216,118087)/135385,\qquad \rho=16011/100000.
\end{aligned}
~~~
Each row gives a left endpoint divided by 10000, two pairs for $U,C$ in the convention of Section 10.3, and $1000p$. When the last entry is zero, omit $C$ and the second rectangle. Otherwise set $l=W_u/(4W_a)$, hence $\alpha=1/4$.

~~~text
(0,23,80,0,1,0), (1544,9,28,0,1,0), (2957,40,109,17,71,467),
(4226,21,53,1,4,321), (5377,38,91,29,112,220), (6313,16,37,4,15,153),
(7091,59,133,34,125,105), (7678,58,129,30,109,81),
(8007,52,115,34,123,71), (8161,34,75,23,83,66),
(8237,59,130,33,119,63), (8329,46,101,37,133,58),
(8554,50,109,33,118,46)
~~~

The verifier rounds $s$ up, then $4g$ down and $2^{-4g}$ up, so the resulting $A$ is an upper bound. It bounds both fourth roots from above by integer comparisons. The rest is the degree-50 polynomial test of Section 10.3 on 20 subintervals. The fixed-error lower exponent for T from (7) is
~~~math
 c=\frac{147145865215531}{16959764765400000}
   =0.00867617371177\ldots .
~~~
Consequently every nonzero vector $v$ on $N$ qubits satisfies
$`\chi(v)\ge 2^{cN}|\langle T^{\otimes N},v\rangle|^2/\|v\|^2`$. At any fixed error $\delta<1$ the lower bound $2^{0.00867617N}$ holds eventually.

## 13. One short block for every six long blocks

A small fraction of length-16 blocks improves the fixed-error T exponent to **0.00867751**. The extra words available in the short blocks help most when very few marked bits are one. The near equality in (15) at the other end of the range limits how many short blocks we can afford.

Use an even number $m$ of batches. Each batch has six blocks from Section 11 and one copy of $\mathrm{RM}(1,4)$, the 32 affine functions on $\mathbb F_2^4$. On that last block mark the origin and the four unit vectors. A nonconstant affine function has weight 8. Its values on the five marks determine it, so the normalized polynomial for this block is
~~~math
     H(q,t)=2^{-5}\left(1+\sum_{j=1}^4\binom 5j q^{8-j}t^j+q^{11}t^5\right).
~~~
The product of any three affine functions has degree at most three and has even weight on the 16 points. Both types of blocks therefore satisfy the triple condition and both lift uniquely after deleting the marks.

Match all $N=155m$ marks in one uniform perfect matching, impose equality on its pairs and delete the marks. There are $k=629m$ retained coordinates. The marking variable $t$ counts all marked positions as in Section 10.2. Use the cover from Section 12 only on the $6m$ long blocks. When the cover selects $h$ blocks, $k-103h$ coordinates remain to be folded at the first rectangle, including all short blocks. The covering proof still applies, with $6m$ in the binomial coefficients of Section 12.2. The lower bound on each summand in (14) also holds since $103\cdot6m\le k$.

Write $q=2^{-\lambda}$ and let $\widehat F$ be as in Section 12.3. The weighted moment before matching is now $(\widehat F(q,t)^6 H(q,t))^m$. Accordingly the test for a whole interval is
~~~math
 \frac{2^{155}\widehat F(q,t)^{12}H(q,t)^2}{(1+t^2)^{155}}
          <2^{-1258(\rho+d)}.                                    \tag{16}
~~~
Indeed, for each even marked weight $j$, the left side raised to $m/2$, times $N+1$, bounds the expected contribution to the moment before the factor $2^{kd}$. The argument of Section 10.2 then gives a suitable subcode.

Use $X$ and $(b,y_b)$ from the pairs $(145,504)$ and $(31,118)$ respectively in the convention of Section 10.3. Take $\rho=0.1612004$. The rows use exactly the convention of Section 12.4.
~~~text
(0,38,131,0,1,0), (1458,34,107,0,1,0), (2723,37,103,15,62,505),
(3851,12,31,25,101,374), (4918,56,137,21,82,270), (5844,57,134,24,91,194),
(6558,47,108,18,67,150), (7090,31,70,3,11,118), (7481,59,132,14,51,100),
(7692,57,127,27,98,93), (7790,58,129,8,29,89), (7835,9,20,37,134,88),
(7870,41,91,21,76,86), (7921,51,113,31,112,83), (8017,53,117,38,137,76),
(8205,31,68,12,43,65)
~~~
The verifier rounds the unnormalized coefficients of $2^{29}\widehat F$ and $2^5 H$ up to multiples of $2^{-60}$. It rounds the threshold for their squared product down. After clearing denominators the degree-310 comparison certifies all 16 intervals on 17 pieces. The resulting rate in (7) is
~~~math
 c=\frac{794797649372329}{91592778615000000}
   =0.00867751433454\ldots .
~~~
Under S47912 this gives $`\chi(v)\ge 2^{cn}|\langle T^{\otimes n},v\rangle|^2/\|v\|_2^2`$ for every nonzero $v$, by the same averaging as in Section 6.

## 14. Nested covers

We obtain the fixed-error T exponent **0.008680069**. Use equally many blocks with 24 marks and 25 marks, all copies of $\mathrm{RM}(2,7)$. In the sum of swaps, a block known to be zero can receive its identity wires at any of several nested rectangles. The outer rectangles allow shorter paths for these wires but cost more for the group labels. We account for this choice with a recursion.

### 14.1. A sequence of rectangles

Use $X,U,\lambda$ as in Section 12. For a fixed number $L$ of steps choose positive unit directions $C_j$ and lengths $l_j>0$. Put
~~~math
\begin{aligned}
 &V_j=U+\sum_{i\le j}l_i C_i,\quad s_j=1+\sum_{i\le j} l_i,\\[2pt]
 &\alpha_j=W_{V_j}/W_u-1,\qquad d=\frac{4(s_L-X\cdot V_L)}{W_u}.
\end{aligned}
~~~
The empty sums give $V_0=U$ and $s_0=1$. For each block of retained length $n$ start $A_0(n)=B_0(n)=1$. For $1\le j\le L$ and $0\le p_j<1$ use
~~~math
 \begin{aligned}
 g_j(n)&=4n(s_j-\|V_j\|_2)/W_u,\\[2pt]
 A_j(n)&=\left((1-p_j)A_{j-1}(n)^{-1/\alpha_j}
                    +p_j2^{g_j(n)/\alpha_j}\right)^{-\alpha_j},\\[2pt]
 B_j(n)&=B_{j-1}(n)(1-p_j)^{-\alpha_j}.
 \end{aligned}                                                  \tag{17}
~~~
In (14), for each zero block use $A_L(n)$ and for each nonzero block use $B_L(n)$, multiplying all these factors. This still suffices to give a linear saving.

To see this, fix the number of zero blocks of each type. At level $j$ the inductive cost bound at $\eta V_j$ for a sum over a class of words of total retained length $K$ is
~~~math
 \eta\left[4K s_j+W_u\log_2
 \left(\sum_z 2^{-\lambda|z|}\prod_{\text{blocks}} f_j(z)\right)\right]+O(\log k).
~~~
Here $f_j$ denotes the corresponding $A_j$ or $B_j$ on a block. The pure swap estimate at $\eta U$ gives the base case. Empty groups can be omitted. At the next step consider $m$ blocks of one type, with $a$ zero blocks. Choose the covering family of Section 12.2 for a common $h$-set of zeros, $h\le a$. For several types take the product of the families, and assign each word to just one group.

In each group remove the selected blocks, use the previous bound at $\eta V_{j-1}$ on what remains, then transport the remaining legs by distance $\eta l_j$. Supply the selected identity wires at $\eta V_j$. For this type the direct wires cost $`4\eta nh\|V_j\|_2`$, replacing $4\eta nh s_j$. This contributes $2^{-g_j(n)h}$ inside the logarithm. As in Section 12.2, summing $N$ groups at $\eta V_j$ uses
~~~math
       \left(\sum M_G^{1/(1+\alpha_j)}\right)^{1+\alpha_j}
                    \le N^{\alpha_j}\sum M_G.
~~~
Ignoring polynomial factors, the combined factor for this type is at most
~~~math
 Q_h=2^{-g_j(n)h}
      \left(\binom mh/\binom ah\right)^{\alpha_j}
       A_{j-1}(n)^{a-h} B_{j-1}(n)^{m-a}.
~~~
Take $h$ binomial with parameters $m,p_j$, setting $Q_h^{-1/\alpha_j}=0$ for $h>a$. The binomial theorem gives
~~~math
 \mathbb E Q_h^{-1/\alpha_j}
           =(A_j(n)^a B_j(n)^{m-a})^{-1/\alpha_j}.
~~~
Thus we can choose $h$ for each type to get (17). The number of steps and types is fixed, so all polynomial factors cost $O(\log k)$. This proves the induction. Sum over the polynomially many zero counts and transport to $X$ as in Section 12. Since $g_j(n)\le4n(s_j-X\cdot V_j)/W_u\le nd$, induction gives $A_j(n)\ge 2^{-nd}$ and $B_j(n)\ge1$. The argument for traces and injectivity is unchanged.

### 14.2. Two sets of marks

Keep the 25 marks of Section 11. For the other blocks choose these 24 positions.
~~~text
4 11 17 26 32 33 38 41 57 59 66 68 73 76 78 87 90 96 97 98 101 107 118 119
~~~
Take $m$ blocks of each type, $m$ even. Match all $49m$ marks uniformly and delete them after imposing equality on matched pairs. Thus $k=207m$. For $n=103,104$ write $F_n$ for the normalized joint enumerator of retained and marked weight as in Section 11. Set
~~~math
 \widehat F_n=B_L(n)(F_n-2^{-29})+A_L(n)2^{-29},\qquad q=2^{-\lambda}.
~~~
A nonzero block retains a one since its full weight is at least 32. Applying the matching estimate of Section 10.2 with one batch of two blocks, the sufficient inequality for each interval is
~~~math
 \frac{2^{49}(\widehat F_{103}(q,t)\widehat F_{104}(q,t))^2}
 {(1+t^2)^{49}}<2^{-414(\rho+d)}.                                  \tag{18}
~~~
Indeed the contribution of each marked weight before $2^{kd}$ is bounded by $49m+1$ times the left side raised to $m/2$. This estimate is applied before choosing the random subcode. The zero counts used to prove (17) need not be specified in (18) since their weights multiply.

### 14.3. Certificate

Use $(731,2535)$ for $X$, $(79,300)$ for $(b,y_b)$ and $\rho=0.1616945$. For each row the first entry is $10^4$ times the left endpoint, the next pair specifies $U$ by Section 10.3, and the last entry selects a list of steps. Index zero means no steps.
~~~text
(0,9,31,0), (1287,6,19,0), (2523,28,79,1), (3653,65,171,2),
(4648,66,163,2), (5551,69,164,3), (6308,19,44,4), (6865,79,179,4),
(7244,4,9,5), (7468,64,143,5), (7587,64,143,6), (7633,95,212,6),
(7669,35,78,6), (7705,31,69,6), (7745,9,20,6), (7800,23,51,6),
(7886,33,73,7), (8120,53,116,7)
~~~
List numbers 1 through 7 each have four triples, in order from inner to outer. A triple gives the pair for $C_j$ and then $1000p_j$. Use $l_j=W_u/(12 W_{C_j})$, hence $\alpha_j=j/12$.
~~~text
((29,127,71), (9,38,501), (32,111,0), (32,111,0)),
((32,129,26), (32,127,51), (31,120,266), (21,73,9)),
((23,88,17), (19,72,31), (26,97,60), (19,69,121)),
((11,41,14), (33,122,24), (23,84,44), (19,68,78)),
((28,103,12), (26,95,22), (31,112,39), (31,110,56)),
((26,95,11), (27,98,20), (22,79,36), (32,113,43)),
((35,127,11), (33,119,19), (7,25,34), (35,123,32))
~~~
The verifier bounds $g_j$ from below and each successive $A_j,B_j$ from above. The reciprocal roots in (17) have integer orders $12,6,4,3$. Integer comparisons enclose them on a $2^{-48}$ grid. The verifier recomputes the two joint enumerators, checks the degree-98 inequalities on 21 pieces covering all 18 intervals and obtains in (7)
~~~math
              c=\frac{52071332708669657}{5998953201756000000}
                 =0.00868006983175455\ldots .
~~~
Applying Section 6 gives the stated fidelity inequality and the fixed-error lower bound for all lengths, conditional on S47912.

## 15. Twelve steps with separate probabilities

This gives **0.0086801805**. Use the two sets of marks and the matching from Section 14.2. At each step choose a separate $p_j(n)$ for $n=103$ and $104$. In Section 14.1 the binomial expectation and the choice of $h$ were taken separately for each type, so (17) holds with these choices. The cost of taking the product of the two covers is already included in that proof.

Use $(934,3239)$ for $X$, $(415,1576)$ for $(b,y_b)$ and $\rho=0.161694886$. All directions use the parametrization in Section 10.3. The two tables in `verify.py` are part of the certificate.

* In `DEEP_NESTED` the first entry gives the left endpoint in units of $10^{-5}$, followed by the two integers giving $U$ and the step list number. The first endpoint is zero and the last interval continues to infinity.
* Row zero of `DEEP_STEPS` is empty. Every other row has twelve quadruples. The first pair of integers gives $C_j$. Divide the last two by $10^4$ to obtain $p_j(103)$ and $p_j(104)$ respectively. Take $l_j=W_u/(34 W_{C_j})$. Thus $\alpha_j=j/34$.

The computation rounds $g_j(n)/\alpha_j$ down and $A_j,B_j$ up. For the update of $A$, lower bound $A_{j-1}^{-34/j}$ by rounding a $j$-th root down. Use this and a lower bound on $2^{g_j/\alpha_j}$ in the sum in (17). Raise the result to the $j$-th power, round the 34th root down and take the reciprocal. For $B$ round the 34th root of $(1-p_j)^j$ down before dividing. All these roots use a $2^{-56}$ grid and integer comparisons.

The same test (18) now passes on 24 pieces covering the 19 intervals. Substitution in (7) gives
~~~math
 c=\frac{1173015548044327122431}{135137229808911000000000}
   =0.00868018050764407\ldots .
~~~
Section 6 then gives the claimed bound for every length with the squared-fidelity factor. The only external comparison needed for this refinement is still S47912.

## 16. Matching between types

Matching between the types gives **0.00868020028**. We match a block with 25 marks only to blocks with 24 marks, and conversely. This forces the marked weight to be equal on the two sides. We can then evaluate the two polynomials at different points. The change matters most near zero marked weight.

Take $24m$ copies of the 25-mark block on the left and $25m$ copies of the 24-mark block on the right, with the two sets of positions in Sections 11 and 14.2. Each side has $N=600m$ marks. Use a uniform bijection between the marks, require agreement on each pair and delete the marks. Now $k=(24\cdot103+25\cdot104)m=5072m$. The triple condition and unique lifting hold as before. The dimension after imposing all equalities is at least $29\cdot49m-N$.

Let $j$ be the number of marked ones on each side, $t=\sqrt{j/(N-j)}$. Use limits for $j=0,N$. Each interval of $t$ specifies the geometry of Section 15 and an additional rational number $v>0$. Write $d$ for the transport cost there and $P_n(z)=\widehat F_n(2^{-\lambda},z)$ as in Section 14.2. The sufficient test on that interval is
~~~math
 \frac{2^{600}P_{103}(vt)^{24}P_{104}(t/v)^{25}}
      {(1+t^2)^{600}}<2^{-5072(\rho+d)}.                                \tag{19}
~~~

Indeed, before the equalities, words with $j$ marked ones on each side satisfy all of them with probability $1/\binom Nj$. Each equality costs at most one bit of dimension. Thus the expected contribution at $j$ to the weighted moment of a uniform word of the matched code is at most
~~~math
 \frac{2^N}{\binom Nj}\big([z^j]P_{103}(z)^{24m}\big)
                       \big([z^j]P_{104}(z)^{25m}\big).
~~~
Bound the first coefficient by evaluating at $vt$ and dividing by $(vt)^j$. Use $t/v$ on the right. The product of the divisors is $t^{2j}$. The type bound
$\binom Nj\ge(1+t^2)^N t^{-2j}/(N+1)$ gives at most $N+1$ times the left side of (19) to power $m$. Strictness on each closed interval, including the limit at infinity, gives uniform slack. Multiply by $2^{r+kd}$ and sum over $j$ as in Section 10.2. The resulting first moment gives a code satisfying the cover estimate and trace bound of Section 14.1.

### Certificate

Use $(473,1640)$ for $X$, $(64,243)$ for $(b,y_b)$ and $\rho=0.161731813$. In the verifier the rows of `BIPARTITE` list $10^5$ times the left endpoint, the pair specifying $U$, the step list and $20000v$. Lists zero through ten are from Section 15. The extra list is `BIPARTITE_EXTRA`. Every interval is checked including both endpoints.

For each $n$ bound $P_n(t')^2/(1+t^2)^{128-n}$ separately, where $t'=vt$ or $t/v$ as appropriate. Use the same rounding of $\lambda$ through $2^{-\lambda}$ and the same upper bounds on $A,B$ as in Section 15. Round the coefficients of $2^{29}P_n(t')$ up in units of $2^{-60}$. For an interval from $a/b$ to $c/d_0$, substitute $t=(a+cz)/(b+d_0z)$ and clear the common denominator. The maximum of the coefficient ratios bounds the ratio for every $z\ge0$ since all denominator coefficients are positive. Multiply these two bounds to powers 24 and 25 and test the square of (19), subdividing if necessary. The factor from normalization on the right after squaring is $2^{2\cdot29\cdot49-1200}=2^{1642}$.

All 20 intervals pass on 40 pieces. Equations (7) and (19), followed by the last paragraph of Section 6, give for every $n\ge1$ and $0\le\delta<1$
~~~math
\begin{aligned}
 &\chi_\delta(T^{\otimes n})\ \ge\ (1-\delta^2)2^{cn},\\[2pt]
 &c=\frac{4766790054119239519}{549156689842000000000}
             =0.00868020028216484\ldots .
\end{aligned}
~~~
The planar comparison S47912 remains an unchecked input.

## 17. Using the neighbors of selected blocks

This raises the fixed-error T exponent to **0.00868312829**. A left block selected for direct transport has 25 marked zeros. The matching tells us which positions on the right must also be zero. We can use that information in choosing a cover of the right blocks. The only information we send about the left selection is the index already charged for in the covering argument.

Use the code in Section 16 with $M=24m$ left blocks, $25m$ right blocks, $N=25M=600m$ marks on each side and $k=5072m$ retained coordinates. Use Section 16 directly for $t\le0.689$ and $t\ge0.86$. In the middle interval fix $j$, the common number of marked ones, and $a$, the number of zero left blocks. Split into bands
~~~math
      l\ \le\ \frac{25a}{N-j}\ \le\ u .
~~~
The quotient lies in $[0,1]$ since each zero left block contributes 25 marked zeros. Either band works at a shared endpoint. Write $\alpha_1=4/31$, $\alpha_2=9/31$ and choose the two lengths to give these widths as in Section 14.1. Below $g_i(n),d,\lambda$ refer to these two steps and $q=2^{-\lambda}$.

### 17.1. Conditional covers

Choose $0<\theta,p_2<1$ and $0\le p_1<1$. On the left use (17) at step one with $p_1$ to get $A_1,B_1$ at length 103. At step two select $h=\lceil\theta a\rceil$ zero left blocks. Replace the last step of (17) on the left by
~~~math
 \begin{aligned}
 A &= A_1^{1-\theta} 2^{-\theta g_2(103)}
      \left[\left(\frac{\theta}{p_2}\right)^\theta
      \left(\frac{1-\theta}{1-p_2}\right)^{1-\theta}\right]^{\alpha_2},\\[2pt]
 B &= B_1(1-p_2)^{-\alpha_2}.
 \end{aligned}                                                        \tag{20}
~~~

To justify this choice, fix a covering family as in Section 12.2, with an assignment depending only on the left zero set. Fix these rules before drawing the matching. There are at most $(M+2)\binom Mh/\binom ah$ choices of the selected set $S$. Fold the sums for these choices at the second rectangle, after handling the right blocks separately within each choice. As in Section 14.1, the factor for the left blocks, up to a polynomial, is
~~~math
 2^{-h g_2(103)}\left(\binom Mh/\binom ah\right)^{\alpha_2}
                   A_1^{a-h}B_1^{M-a}.
~~~
Use $\binom Mh\le p_2^{-h}(1-p_2)^{-(M-h)}$ and
$\binom ah\ge 2^{a H_2(\theta)}/\operatorname{poly}(M)$, with $H_2$ binary entropy. The latter follows from the binomial type bound with $h/a$ in place of $\theta$, since rounding $\theta a$ changes $a H_2$ by $O(\log(M+1))$. For $a=0$ the binomial coefficient is one. This gives $A^a B^{M-a}$ up to a polynomial.

Set $e=l\theta$ and $J=\lfloor e(N-j)\rfloor$. Take the first $J$ marks of $S$ in a fixed order, possible since $J\le25h$. Under the matching they designate $J$ positions on the right. Give a right block type $s$ if it contains $s$ designated positions. For each type $0\le s\le24$ use its own two probabilities in (17) at length 104, giving $A_s^R,B_s^R$.

For fixed $S$ the right types are known. The proof of Section 14.1 applies inside that group with the 25 right types, and with step one for the left blocks outside $S$. At step two the sum over right covers and then over $S$ is legitimate because the same power $1/(1+\alpha_2)$ occurs in both sums. Equivalently, apply the group-count bound to the right covers separately for each $S$, then apply it once to the left family. The varying counts of right zeros by type give only polynomially many classes. Thus the factor for a word is bounded, up to a polynomial, by $A^a B^{M-a}$ times the product of the appropriate right factors. These factors still protect the trace estimate. Indeed the bracket in (20) is at least one by nonnegativity of relative entropy, so $A\ge2^{-103d}$, and the other bounds are as in Section 14.1.

### 17.2. Counting the designated positions

Fix a pair of words with $j$ marked ones on each side, before imposing equality. The probability of equality is $1/\binom Nj$. Conditional on equality, the bijection of the $N-j$ zero marks is uniform. Since $S$ and the first $J$ positions were determined on the left, the designated positions are a uniform $J$-subset of the right zero marks.

For a nonnegative summand, we can upper bound this conditional expectation by a polynomial times its expectation under independent designation with probability $e$ on each right zero mark. Indeed conditioning the independent choices on size $J$ gives the desired law. The probability of that size is at least $(1-e)/(N-j+1)$ by comparing with a binomial mode. This includes $e=0$. We use the independent law only in this counting estimate.

For one block let $w$ denote the full word and $z(w)$ its marked weight. Use $f_L(w)=A$ if $w=0$ and $B$ otherwise. Define $f_R(w,s)$ analogously using $A_s^R,B_s^R$. For parameters $v>0$ and $r\ge0$ put
~~~math
 \begin{aligned}
 P_L(t)&=2^{-29}\sum_w q^{|w|-z(w)}(vt)^{z(w)} f_L(w)
              2^{r[u(1-z(w)/25)-{\bf1}_{w=0}]},\\[2pt]
 P_R(t)&=2^{-29}\sum_w q^{|w|-z(w)}(t/v)^{z(w)}
             \mathbb E_{s\sim\mathrm{Bin}(24-z(w),e)} f_R(w,s).
 \end{aligned}                                                        \tag{21}
~~~
On the band, the extra powers of two on the left multiply to $2^{r[u(N-j)/25-a]}\ge1$. This lets us drop the band restriction in the coefficient estimate. The right expectation factors over blocks by independence. Applying Section 16 to these two polynomials gives the sufficient inequality
~~~math
 \frac{2^{600}P_L(t)^{24}P_R(t)^{25}}{(1+t^2)^{600}}
                  <2^{-5072(\rho+d)}.                                  \tag{22}
~~~
In detail, before dropping the restrictions we use the actual product of factors for the matched word, including its deterministic assignment to $S$. The averaging just proved bounds its contribution to the first moment. The remaining argument selects the matching and subcode from that first moment as before. The polynomial bounds, including the sum over $a,j$, are absorbed by uniform strict slack in (22).

### 17.3. Certificate

Take $(848,2941)$ for $X$, $(203,771)$ for $(b,y_b)$ and $\rho=0.16173112$. The two outer ranges in `verify_neighbors.py` use the row format of Section 16. Each entry of `neighbors.json` gives $1000l,1000u$ and the consecutive rows covering $0.689\le t\le0.86$. A row gives

* $10^5$ times the left endpoint, followed by the pairs for $U,C_1,C_2$,
* $10^5p_1$, $10^5p_2$, $200\theta$, $10^5v$ and $10^5r$,
* the pairs of right probabilities in units of $10^{-5}$ for $s=0,1,\ldots$. Repeat the last pair through $s=24$.

The verifier bounds the two savings from below and all block factors from above. It uses (20) as the weighted geometric mean of $A_1((1-\theta)/(1-p_2))^{\alpha_2}$ and $2^{-g_2(103)}(\theta/p_2)^{\alpha_2}$ with weights $1-\theta,\theta$. Integer comparisons enclose the roots, including the 200th root. The check of (22) uses the coefficient ratios in Section 16. All 51 rows pass on 73 pieces, including all ten bands in the middle range. By (7) and Section 6, conditional on S47912,
~~~math
\begin{aligned}
 &\chi_\delta(T^{\otimes n})\ \ge\ (1-\delta^2)2^{cn},\\[2pt]
 &c=\frac{6029178798117061}{694355604957812500}=0.00868312829199871\ldots
\end{aligned}
~~~
for all $n\ge1$ and $0\le\delta<1$. The corresponding squared-fidelity bound holds for every nonzero approximant.

## 18. Returning known zeros to the left

Once the right cover has selected a zero block, the matching tells us that some more positions on the left must be zero. We use them to choose a second cover of the remaining left blocks. The number available depends on the words. We bound the cost separately when too few positions are available.

### 18.1. Selecting the right blocks

Retain Section 17's two widths, band $[l,u]$, left selection $S$, $e=l\theta$ and $J=\lfloor eT_0\rfloor$, where $T_0=N-j$ counts the marked zeros on each side. Write $a_s$ for the number of zero right blocks of type $s$. At the second width select exactly $h_s=\lceil\beta_s a_s\rceil$ such blocks, with the following choice of $\beta_s$. For a type with probabilities $p_1,p_2$ let $A_1,B_1$ be its step-one bounds from (17). Take
~~~math
 0<C_s\le(1-p_2)A_1^{-1/\alpha_2},\qquad
 0\le D_s\le p_2\,2^{g_2(104)/\alpha_2},\qquad
 \beta_s=D_s/(C_s+D_s).
~~~
These choices allow rational rounding. The proof of (20) at length 104 gives valid right factors
~~~math
 A_s^R=(C_s+D_s)^{-\alpha_2},\qquad
 B_s^R=B_1(1-p_2)^{-\alpha_2}.
~~~
Indeed replace the two weights in (20) by $1-\beta_s,\beta_s$. The two bases of the weighted geometric mean are bounded above by $((1-\beta_s)/C_s)^{\alpha_2}$ and $(\beta_s/D_s)^{\alpha_2}$, respectively. Omit a term of weight zero. The ceiling costs at most a polynomial as in Section 17.1.

Choose the right covering families and the assignment within them by fixed rules using the designated positions and the right zero set. In particular, the choice ignores the remaining bijection. The selected right blocks contain
~~~math
 K=\sum_{s=0}^{24}(24-s)h_s
~~~
zero marks outside the first designation. Set $J'=\lfloor y(T_0-J)\rfloor$ for $0\le y<1$.

### 18.2. Two bounds for the remaining left blocks

**If $K\ge J'$**, take the first $J'$ of those $K$ positions in a fixed order. Call their partners on the left the return positions. For each left block outside $S$ let $s$ be the number of return positions in it. Use both steps of (17) at length 103, independently for each type $s$, to get $A_s^L,B_s^L$.

For a fixed matching, the right types are known from $S$, and the return positions are known once the right selection is fixed. Only the counts of zeros by type have to be specified in addition to the cover indices. These counts have polynomially many possibilities. All three selections at the outer step use **the same width**. First sum over the outer covers of the remaining left blocks within each fixed pair of selections, then over the right selections within each $S$, then over $S$. Each time use the inequality of Section 14.1 with exponent $1/(1+\alpha_2)$. Equivalently, form all three selections before doing the inner step. This charges each family its own count to power $\alpha_2$, with the count evaluated inside the group where the family is used. Each selected identity block is supplied only once.

Now fix both words and condition on matching equality and on the first $J$ images. The residual zero bijection is uniform. Both the event $K\ge J'$ and the choice of the $J'$ positions on the right are already determined. Thus the return positions are a uniform $J'$-subset of the $T_0-J$ unused left zeros. Replace this by independent choices with probability $y$ as in Section 17.2 at polynomial cost, ignoring returns inside $S$. Every zero mark outside $S$ was unused. In (20) replace $A_1$ and the nonzero factor $B_1$ for a word of marked weight $z$ by
~~~math
 \overline A=\mathbb E_{\mathrm{Bin}(25,y)} A_s^L,\qquad
 \overline B_z=\mathbb E_{\mathrm{Bin}(25-z,y)} B_s^L .
~~~
In particular, take the average **before** the power $1-\theta$. The product over the $a-h$ unselected zero blocks averages to $\overline A^{a-h}$, independent of their identities. This proves the replacement by the counting argument for (20).

**If $K<J'$**, use only the original inner step on the left outside $S$, hence the original (20). For $H\ge0$, multiply the summand in the counting bound by
~~~math
  2^{H y}\,2^{H[y(1-e)T_0-\sum_s(24-s)\beta_s a_s]} \ \ge\ 1.
~~~
Indeed $\sum_s(24-s)\beta_s a_s\le K<J'\le y[(1-e)T_0+1]$. Discard the constant $2^{Hy}$ at polynomial cost. In (21) this amounts to multiplying each right block by $2^{Hy(1-e)(24-z)}$, and additionally multiplying a zero right block of type $s$ by $2^{-H(24-s)\beta_s}$ inside its expectation.

In each case we can now drop the condition on $K$ by nonnegativity. Average the first designation as in Section 17.2, then use the same tilt on the left and opposite powers of $v$ as in (21). It suffices to check (22) for each case. All multipliers for discarding conditions were introduced only in the first moment. The transport and trace estimates use the original factors from (17) and (20), which respect the lower bounds of Section 14.1. The remaining selection of a matching and a subcode is unchanged.

### 18.3. Certificate

Use $(1010,3503)$ for $X$, $(451,1713)$ for $(b,y_b)$ and $\rho=0.16173101$. The tails of `verify_returns.py` use Section 16. Each middle row of `backedges.json` extends the format in Section 17.3 by a list of left probability pairs for the return types (repeat the last through $s=25$), then $10^5y,10^5H$. The original $p_1$ on the left is used only when $K<J'$.

The verifier bounds the unnormalized polynomials $F=2^{29}P_L,G=2^{29}P_R$ coefficientwise. For $L=F^2/(1+t^2)^{25}$ and $R=G^2/(1+t^2)^{24}$ the squared test is $L^{24}R^{25}<2^{1642-10144(\rho+d)}$. On each interval choose positive integers $a,b$ in the approximate ratio of the two values at an interior point. The weighted arithmetic-geometric mean inequality gives
~~~math
 L^{24}R^{25}\le a^{24}b^{25}\left(\frac{24bL+25aR}{49ab}\right)^{49}.
~~~
The verifier clears the common denominator $(1+t^2)^{25}$ and uses Section 16's coefficient comparison. The choice of $a,b$ affects only the tightness. All 20 bands and both tails pass on 373 pieces. Thus by (7) and Section 6, under S47912,
~~~math
\begin{aligned}
 &\chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn},\\[2pt]
 &c=\frac{81071435371455282449}{9336132175749600000000}
   =0.0086836212090095\ldots
\end{aligned}
~~~
for every $n\ge1$ and $0\le\delta<1$, with the same squared-fidelity version as before.

## Reproduction

From the research repository root run

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_neighbors.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_returns.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_collision.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_tilts.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_matching.py
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_average.py
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_entropy.py
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_coupling.py
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_split.py
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_mixture.py
uv run --with python-flint python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_nonzero.py
uv run --with python-flint==0.9.0 python -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47922-two-sided/verify_hits.py
~~~

The first verifier enumerates the two marked weight distributions in Sections 11 and 14, checks all seven sets of rectangle choices, all finite numerical inequalities, the binary phase calculation on every three-bit fault, a small compressed syndrome example, and the character identity for error Gram matrices. The second verifier enumerates the same two distributions and checks the conditional covers of Section 17. The third checks both cases of Section 18. The fourth checks the finite formulas in COLLISION.md. The fifth checks the four-step certificate in TILTS.md. The sixth uses a C++20 compiler to count signed marks and checks all 726 pieces in MATCHING.md. The seventh checks all 833 pieces in AVERAGE.md. The eighth checks 334 exterior tests and 82 quadratic forms with python-flint, plus 17 tail pieces with rational arithmetic. The ninth repeats those tests with the new directions and 18 rows of dependent labels. That tail calculation takes 19 pieces. The tenth verifier checks the 26 and 23 mark profiles, 507 exterior tests, 126 quadratic forms and 23 tail pieces. The eleventh enumerates all three profiles, then checks 597 exterior tests, 296 quadratic forms and 24 tail pieces. The last check covers the new direction, including 20 intervals with three nested boxes and 25 tail pieces. The finite checks do not verify the asymptotic proof or the ATG inputs.

## Scope and provenance

This round uses S47922–S47961, the block immediately above S47921 at the time the draft was opened. The extensions S48202–S48203 and S48204–S48206 are in [SPLIT.md](SPLIT.md) and [MIXTURE.md](MIXTURE.md), respectively. S48207–S48210 are in [NONZERO.md](NONZERO.md). S48211–S48213 are in [HITS.md](HITS.md). The proof of S47922 is in Sections 3–5, S47923 in Sections 1, 2 and 5, S47924 in Sections 6–7, S47925 in Section 6, S47926 in Section 8, S47927–S47929 in Section 9, S47930–S47931 in Section 10, S47932 in Section 11, S47933–S47934 in Section 12, S47935 in Section 13, S47936 in Section 14, S47937 in Section 15, S47938 in Section 16, S47939 in Section 17, S47940–S47941 in Section 18, S47942–S47944 in [COLLISION.md](COLLISION.md), S47945–S47946 in [TILTS.md](TILTS.md), S47947–S47948 in [MATCHING.md](MATCHING.md), S47949–S47952 in [AVERAGE.md](AVERAGE.md), S47953–S47957 in [ENTROPY.md](ENTROPY.md) and S47958–S47961 in [COUPLING.md](COUPLING.md). S47912 (the planar comparison from *Arithmetic tensor geometry*) is an unchecked import. The deductions here are awaiting independent review.

For comparison I checked [Liu–Zhou on approximate rank](https://hexagonmath.org/pdf/2612.01733v1), [Lu–Ding](https://hexagonmath.org/pdf/2612.01599v1), [Labib–Russo](https://arxiv.org/abs/2612.22763) and the ledger through S47921 for fixed-error rank. The exact-rank lower exponent in the [Liu–Zhou appendix](https://arxiv.org/abs/2612.02236) remains stronger at zero error.
