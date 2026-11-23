# Line 47: fresh attack on $\chi(D^n_3)\ge n^{1+\varepsilon}$

Status: DONE. No superlinear bound. Proved: the mod-4 barrier (only junk on weights $7,11,\dots$ has lower-bound power), the essential-junk lemma, the block-parity projection to $W^{\otimes3}$, the impossibility of exact pull-back from $T$, a face-local cancellation identity, and a reduction of $\chi(D^n_3)\ge n^{1+\varepsilon}$ to a sparse-covering statement about cancelling that junk.

Ids: S34130–S34159. Cards: `cards-47/`.

## 0 Inputs read

- `00-brief.md` (rules 1–9, output format).
- Cards [[S0001]], [[S0004]], [[S0302]], [[S0311]], [[S0312]], [[S0314]], [[S0316]], [[S0351]], [[S0373]], `ledger/TEMPLATE.md`.
- Nothing else (unanchored line).

## 1 Claims

Notation. $\delta_3=\mathbf 1_{L_3}$, $L_w=\{x\in\mathbb F_2^n:|x|=w\}$. A decomposition is $\delta_3=\sum_{j=1}^rc_js_j$ with stabilizer states $s_j=\mu_j\,\omega^{q_j}\mathbf 1_{A_j}$, $A_j=a_j+V_j$ affine, $d_j=\dim A_j$. For $\tau\subseteq[n]$ the face is $F_\tau=\{x:x_i=1\ \forall i\in\tau\}$; $s_j$ *covers* a triple $\tau$ if $\mathbf 1_\tau\in A_j$. In an optimal decomposition every $A_j$ lies in the odd-weight strings ([[S0316]], $0<3<n$), so every $V_j$ is an even code. Define the **essential junk set**
$$E=\{x:\ |x|\equiv3\pmod 4,\ |x|\ge7\}=L_7\cup L_{11}\cup L_{15}\cup\cdots .$$

### C1 (PROVED). Mod-4 barrier: only the junk on $E$ carries lower-bound power

For every $n$ and $k$, $\chi(\mathbf 1_{\{|x|\equiv k\ (4)\}})\le2$. Proof: let $P$ be the parity class of $k$. On $P$, $i^{|x|-k}\in\{\pm1\}$ and equals $1$ iff $|x|\equiv k\ (4)$, so
$$\mathbf 1_{\{|x|\equiv k\,(4)\}}=\tfrac12\,\mathbf 1_P+\tfrac12\,i^{-k}\,\big(i^{|x|}\mathbf 1_P\big).$$
$\mathbf 1_P$ is a stabilizer state (affine support), and $i^{|x|}\mathbf 1_P=\frac{1\pm Z^{\otimes n}}2\,(|0\rangle+i|1\rangle)^{\otimes n}$ is a Pauli projection of a product stabilizer state, hence a stabilizer state. $\square$ (This is the mod-4 sieve vector of [[S0182]], [[S0134]]; the case $k=3$, $n=7$ is the tile identity of [[S0312]].)

Consequence for $D^n_3$: $\mathbf 1_{\{|x|\equiv3\,(4)\}}$ agrees with $\delta_3$ at every $x\notin E$. Hence **any lower-bound argument whose hypotheses on the target are only the values at points outside $E$ (any subset of the equations "$=1$ on $L_3$, $=0$ on $L_w$ for $w\ne3$, $w\notin\{7,11,\dots\}$") proves at most $\chi\ge2$.** Equivalently $|\chi(D^n_3)-\chi(\mathbf 1_E)|\le2$: the whole difficulty of $D^n_3$ is the rank of the indicator of $E$. Sanity check: [[S0311]] restricts two coordinates to $1$ and applies the $W$ theorem, which uses the zeros of $W_{n-2}$ at relative weights $5,9,\dots$, i.e. exactly the global weights $7,11,\dots$ of $E$. Exact small values ($\chi(D^n_3)=2$ for $n=4,5,6$, $3$ at $n=7$) follow from C1 with [[S0311]] and are already in the exact table.

What C1 says about the Hamming-half obstruction: counting arguments fail because they treat all junk alike; C1 isolates the only junk whose cancellation is not free. A method is junk-aware in the relevant sense iff it uses the equations $\sum_jc_js_j(x)=0$ for $x\in E$.

### C2 (PROVED). Every large covering term carries exponentially much essential junk above each triple it covers

**(a) Face dimension.** If $A=a+V$ meets $F_\tau$, then $A\cap F_\tau$ is an affine subspace with direction $V_\tau=\{v\in V:v_i=0\ \forall i\in\tau\}$, the kernel of the coordinate projection $V\to\mathbb F_2^\tau$; so $\dim(A\cap F_\tau)\ge\dim A-|\tau|$.

**(b) Pure covers are tiny.** If $s$ covers $\tau$ and $A\cap F_\tau=\{\mathbf 1_\tau\}$ (no junk above $\tau$), then $\dim A\le3$. (From (a).)

**(c) Essential junk.** Let $A\subseteq$ Odd, $\dim A=d$, and let $s$ cover the triple $\tau$. Then
$$\#\big(A\cap F_\tau\cap E\big)\ \ge\ 2^{d-5}-1 .$$
Proof. $A\cap F_\tau=\mathbf 1_\tau+V_\tau$, and for $v\in V_\tau$ (disjoint from $\tau$) $|\mathbf 1_\tau+v|=3+|v|$. So the points of $E$ above $\tau$ are the $\mathbf 1_\tau+v$ with $v\in V_\tau\setminus0$, $|v|\equiv0\ (4)$. $V_\tau$ is an even code of dimension $d'\ge d-3$, and $Q(v)=|v|/2\bmod2$ is an $\mathbb F_2$-quadratic form on it (its polar form is $|u\cap v|\bmod 2$). A quadratic form on $\mathbb F_2^{d'}$ with polar radical of dimension $\rho$ and $d'=2h+\rho$ has either exactly $2^{d'-1}$ zeros (if $Q$ is nonzero on the radical) or $2^{\rho}(2^{2h-1}\pm2^{h-1})$ zeros; for $d'\ge2$ every case is $\ge2^{d'-2}$ (for $h\ge1$: $2^\rho 2^{h-1}(2^h-1)\ge2^{\rho+2h-2}$; for $h=0$: $2^{d'-1}$ or $2^{d'}$). Removing $v=0$ gives $\ge2^{d'-2}-1\ge2^{d-5}-1$. $\square$

(This is a statement about weights of codewords of a support, not about coefficients; no valuation of any amplitude is used.)

So for $d\ge6$ each covered triple drags at least one point of $E$, and for $d=(2-\varepsilon)\log_2n$ at least $n^{2-\varepsilon}/32-1$ of them, all lying on the single face $F_\tau$. By C1 these are exactly the points whose cancellation is not free.

**(d) Shadows.** A term containing a point of weight $w$ meets $\binom w3$ triple faces. Big terms with junk near the top meet every face, which is why restriction counts cap near $n$: incidences of terms with faces are cheap once one term has full shadow.

### C3 (PROVED). Block-parity projection: $\chi(D^n_k)\ge\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})$

For every composition $n=a_1+\dots+a_k$ into blocks $B_1,\dots,B_k$ with $a_b=|B_b|\ge1$: let $Z_{B}=\prod_{i\in B}Z_i$ and $\Pi=\prod_{b=1}^k\frac{1-Z_{B_b}}2$, a product of commuting Pauli projectors. $\Pi$ keeps exactly the strings whose weight in every block is odd. A weight-$k$ string with $k$ odd block weights has all block weights $1$, so $\Pi\,\delta_{n,k}=\mathbf 1_{\{(1,\dots,1)\}}=W_{a_1}\otimes\cdots\otimes W_{a_k}$ (unnormalized). Each $\frac{1\pm Z_B}{2}$ maps a stabilizer state to a stabilizer state or to $0$ (projection lemma, [[S0373]] item 1 and the Note 0 lemma cited in [[S0316]]), so $\chi(\Pi\psi)\le\chi(\psi)$. $\square$

For $k=2$ this is the split inequality [[S0320]] used in the brief. For $k=3$ it gives $\chi(D^{3m}_3)\ge\chi(W_m^{\otimes3})$, a target with three independent Pauli symmetries $Z_{B_1},Z_{B_2},Z_{B_3}$, all of which pass to every term of every optimal decomposition by [[S0316]] (terms supported on block parities (odd, odd, odd)). The mod-4 barrier transfers: $\prod_b\mathbf 1_{\{|x_{B_b}|\equiv1\,(4)\}}$ has rank $\le8$ by C1 and agrees with $W_m^{\otimes3}$ except where some block weight is $\ge5$ and $\equiv1\ (4)$.

### C4 (PROVED). No exact pull-back from $T$: lower bounds for $T^{\otimes m}$ cannot be transferred to $D^n_k$

Call a *stabilizer postselection map* any composition of Clifford unitaries, appending $|0\rangle$, postselecting a qubit on $\langle0|$ or $\langle1|$, Pauli projectors $\frac{1\pm P}2$, and nonzero scalars (the class used in [[S0302]]). Claim: no such map sends a vector with entries in $\mathbb Q(i)$ (for instance $\delta_{n,k}$) to a nonzero multiple of $T^{\otimes m}$, $m\ge1$, or of any Clifford image of it.

Proof. $H,S,\mathrm{CNOT}$, the Pauli projectors and the postselections have entries in $\mathbb Q(i)$ up to a factor $2^{-1/2}$ per Hadamard, so the composite is $\lambda 2^{-h/2}M$ with $M$ over $\mathbb Q(i)$. Its output on a $\mathbb Q(i)$-vector $v$ has all amplitude ratios in $\mathbb Q(i)$. $T^{\otimes m}$ has the ratio $T(e_1)/T(0)=e^{i\pi/4}$, and $e^{i\pi/4}\notin\mathbb Q(i)$ (from $(a+bi)^2=i$ one gets $a^2=\frac12$). A Clifford image $CT^{\otimes m}$ in the class would give $T^{\otimes m}=C^{-1}(\cdot)$ in the class. $\square$

So the published $\Omega(m^2/\log m)$ bound for $T^{\otimes m}$ cannot be pulled back to $D^n_3$ through an exact conversion; a lower bound for $D^n_3$ has to be intrinsic. (A field-of-definition argument, not a valuation argument.) The same holds for any target with an amplitude ratio outside $\mathbb Q(i)$.

### C5 (PROVED). Face-local cancellation is cheap: one face never forces more than $\dim+1$ terms

On a triple face the target is a single basis state: $\delta_3|_{F_\tau}=e_0$ on the $n-3$ free coordinates. Suppose a term covers $\tau$ with face restriction $\omega^{q}\mathbf 1_U$, $U$ linear of dimension $D$, $q(0)=0$. Choose pivot coordinates $p_1,\dots,p_D$ of $U$ (reduced echelon basis) and set $C_i=\{u\in U:u_{p_1}=\dots=u_{p_{i-1}}=0,\ u_{p_i}=1\}$. Then $U\setminus0=\bigsqcup_{i=1}^DC_i$, each $C_i$ is cut out of $U$ by coordinate equations, so each $\omega^q\mathbf 1_{C_i}$ is a stabilizer state, and
$$e_0=\omega^q\mathbf 1_U-\sum_{i=1}^D\omega^q\mathbf 1_{C_i}.$$
So on any single face the junk of any covering term is cancelled by $D\le n-3$ terms that cover nothing there. Consequence (SKETCH, a heuristic barrier, not a theorem): a lower bound assembled from per-face statements of the form "if a term of dimension $D$ covers $\tau$, at least $f(D)$ terms meet $F_\tau$" has $f(D)\le D$, and since a single full-shadow term meets every face (C2(d)), double counting such statements yields $r\gtrsim\max f\le n$. The junk that matters must be cancelled **across** faces, by the same coefficients $c_j$; C2(c) shows each big term puts its essential junk on every face it covers simultaneously.

### C6 (PROVED, a reduction). Sparse covering of a positive fraction of triples gives a superlinear bound

Statement $\mathrm{SC}(\varepsilon,\theta)$: for all large $n$, in every optimal decomposition of $D^n_3$, at least $\theta\binom n3$ triples are covered by some term $s_j$ with $|A_j\cap L_3|\le n^{2-\varepsilon}$.

Then $\mathrm{SC}(\varepsilon,\theta)\Rightarrow\chi(D^n_3)\ge\theta\binom n3n^{-2+\varepsilon}\ge\frac\theta7n^{1+\varepsilon}$ for large $n$. Proof: each sparse term covers at most $n^{2-\varepsilon}$ triples; double count. $\square$

Junk reading: a term covering more than $n^{2-\varepsilon}$ triples has $2^{d}\ge n^{2-\varepsilon}$, so by C2(c) it carries at least $n^{2-\varepsilon}/32-1$ points of $E$ on every face it covers. $\mathrm{SC}$ says exactly that this essential junk cannot be cancelled on all but a vanishing fraction of the triple faces. The known constructions satisfy $\mathrm{SC}$ with $\theta=1$ (the tiles of [[S0312]] have bounded support); the Hamming-half configurations of the obstruction violate it, so $\mathrm{SC}$ is the precise claim that the obstruction does not lift to an exact decomposition, not even on a positive fraction of the layer.

## 2 Obstruction

No superlinear bound was obtained. What was tried, and the exact reason each stalls:

1. **Flattenings and partial derivatives (SKETCH of why the route stalls).** Across every bipartition $\delta_3$ has Schmidt rank $\le4$ ($\sum_{a\le3}D_a\otimes D_{3-a}$), its Fourier transform is the cubic $e_3((-1)^{y_1},\dots,(-1)^{y_n})$, and every face restriction is $D_{3-|a|}$. So every linear measure built from restrictions, slices, derivatives or Hankel blocks $\psi(x+y)$ is *small* on $\delta_3$, while random quadratic phases are maximal in all of them. Such measures point the wrong way; a lower bound must use that the big terms' junk cancels, i.e. the equations on $E$ (C1).
2. **Restriction or pushforward to few qubits.** Subspace restrictions and linear pushforwards are stabilizer maps, but landing on $O(\log n)$ qubits would need exponential rank lower bounds for explicit states, which nobody has; landing on $n^{c}$ qubits needs a target with a known superlinear bound, and C4 excludes $T^{\otimes m}$. (The Hamming parity check, for instance, pushes $\delta_3$ to $\alpha\mathbf 1+\beta e_0$, rank $2$.)
3. **Per-face cancellation cost.** C5: one face never needs more than $\dim+1$ extra terms.
4. **NORM-BASED fidelity/extent.** Large coefficients are exactly what junk cancellation produces; without a Gram floor depending on $r$ only, $\|c\|$ is not controlled by $r$. Not pursued past this point.

**Smallest precise open statement (OPEN).** $\mathrm{SC}(\varepsilon,\theta)$ of C6: *for some $\varepsilon,\theta>0$ and all large $n$, every optimal decomposition of $D^n_3$ covers at least $\theta\binom n3$ triples by terms meeting $L_3$ in at most $n^{2-\varepsilon}$ points.* By C6 it gives $\chi(D^n_3)\ge\frac\theta7n^{1+\varepsilon}$, hence through [[S0302]] $\chi(T^{\otimes m})=\Omega(m^{1+\varepsilon})$ (quadratic only if $\varepsilon=1$, i.e. bounded-size covering terms). By C1 and C2(c) it is a statement purely about cancelling the essential junk $E$: a dense covering term has $\ge n^{2-\varepsilon}/32-1$ points of $E$ above each triple it covers, and every lower bound that ignores $E$ is capped at $2$.

A second, structurally cleaner target (OPEN): $\chi(W_m^{\otimes3})\ge m^{1+\varepsilon}$. By C3 and slice monotonicity ([[S0314]]) it gives $\chi(D^n_3)\ge(n/3-1)^{1+\varepsilon}$. Its terms carry three forced Pauli symmetries, its essential junk is the strings with some block weight in $\{5,9,13,\dots\}$, and the trivial bounds are $\gamma(m,m)\le\chi(W_m^{\otimes3})\le\gamma(m,m)\lceil m/2\rceil$ (restriction of one block to a basis vector; product). I do not know whether it is true: if $\gamma(m,m)$ is linear it could be.

Why this line is not blind to the Hamming halves: C1 shows the only constraints with lower-bound power are the vanishing equations on $E$; C2(c) shows a Hamming-type term of dimension $n-O(\log n)$ puts $2^{n-O(\log n)}$ points of $E$ on each covered face; C5 shows these cannot be paid for face by face, so the statement left open (SC) is a global cancellation statement on $E$, which is exactly what counting arguments (restriction, projection, contraction counts, weighted or averaged) never look at. The line did not supply the proof of that statement.

## Hand-back

Line 47 (fresh, unanchored): no superlinear lower bound for $\chi(D^n_3)$. Results:

- PROVED (C1, S34132): $\mathbf 1_{\{|x|\equiv3\,(4)\}}$ has rank $\le2$ and agrees with $\delta_3$ off $E=L_7\cup L_{11}\cup\cdots$. So $|\chi(D^n_3)-\chi(\mathbf 1_E)|\le2$, and any argument that uses only values off $E$ proves at most 2. Only cancellation on $E$ has lower-bound power.
- PROVED (C2, S34131): a term of dimension $d$ covering a triple $\tau$ has $\ge2^{d-5}-1$ points of $E$ on $F_\tau$ (doubly-even words of the even code $V_\tau$, $\dim V_\tau\ge d-3$). A term that covers a triple with no junk above it has $\dim\le3$.
- PROVED (C3, S34130): $\chi(D^n_k)\ge\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})$ by block-parity Pauli projections (the $k=2$ case is S0320).
- PROVED (C4, S34133): no stabilizer postselection map sends a $\mathbb Q(i)$-vector such as $D^n_k$ to a multiple of $T^{\otimes m}$ (because $e^{i\pi/4}\notin\mathbb Q(i)$), so $T$ lower bounds cannot be pulled back exactly.
- PROVED (C5, S34134): on a triple face the junk of a covering term of dimension $D$ is cancelled by $D$ face-confined terms, so face-by-face junk accounting cannot beat linear (that consequence is SKETCH).
- PROVED reductions: SC$(\varepsilon,\theta)$ ⇒ $\chi(D^n_3)\ge\frac\theta7n^{1+\varepsilon}$ (S34137); $\chi(W_m^{\otimes3})\ge m^{1+\varepsilon}$ ⇒ the same with $n/3$ (S34139).
- OPEN, the smallest statement that would finish (S34135, SC): every optimal decomposition covers a positive fraction of triples by terms meeting $L_3$ in at most $n^{2-\varepsilon}$ points. Equivalently, dense covering terms, each carrying $\ge n^{2-\varepsilon}/32$ points of $E$ per covered face, cannot cancel that junk on almost all faces. The Hamming halves violate it, so SC says exactly that the obstruction does not lift to a real decomposition. It gives quadratic $T$ bounds only at $\varepsilon=1$.
- OPEN (S34138): $\chi(W_m^{\otimes3})\ge m^{1+\varepsilon}$. Its status relative to $\gamma(m,m)$ is unknown.

Cards in `cards-47/`: S34130–S34139 (theorem S34130; lemma S34131; propositions S34132–S34134; questions S34135, S34136, S34138; reductions S34137, S34139).
