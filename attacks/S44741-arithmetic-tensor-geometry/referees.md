# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# referee-wire-check

## A second route to the estimate on crossing wires

13 December 2026. Supplement to the [referee report](../../approximate-stabilizer-rank-referee.md). This is an additional mathematical check, not a change to the manuscript or an independent certification of the modular plane. References to ATG are to [the pinned source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex).

The key simplification is special to **pairs** of endpoints. One may connect identical wires in series so that the ideal boundary is again a product of wires. Thus there is a direct check of the application that bypasses the general boundary-flux theorem, the mixed arithmetic error estimate and the cosine theorem. It does use ATG Theorem 5.8 in dimension two, the absolute-error part of Theorem 6.1, and the spectral geometry and extension facts used below. There is no claim to remove those dependencies.

### First check for the original squared-exponent tolerance

Use the five sites as terminals, including the trivial center. For an arbitrary ordinary complex spectral point $f$ on these terminals put
$$
 t_f=\max_{|P|\ge2}\frac{\log_2 f(D_P(2))}{W(P)}>0,
 \qquad h_f=\log_2 f/t_f .
$$
Here $D_P(2)$ is a binary diagonal on $P$ with trivial legs elsewhere. The positivity follows by using the full set in the maximum. These are precisely the tests in [ATG, lines 1462–1487](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1462-L1487). The diagonal values of $h_f$ are **at most** their Euclidean widths. This suffices for every upper bound in the manuscript. In particular a sum over $P$ can be selected using $D_P(q)$ at a cost at most $W(P)\log_2 q$, even if the remaining sites have trivial factors.

For the rectangle sum, the actual scale on the four outer sites is $s=h_f(D_S(2))\le W(S)$. The inequality with scale $W(S)$ follows from the one with scale $s$ because the $\ell^p$ norm is bounded by the $\ell^1$ norm for $p=W(S)/s\ge1$. At $s=0$ one may take a maximum. The maximizing subset for $t_f$ need not be the rectangle. This detail prevents an invalid assumption that an arbitrary test is a Euclidean flat.

Thus (13) holds with $H$ replaced by $h_f$. If $\log_2 R\le(1/64-\eta)k$ along a subsequence for fixed $\eta>0$, it gives $h_f(X)\le4k-\Omega_\eta(k)$ for every $f$. An input error $2^{-k^2}$ gives reconstructed entry error $2^{-k^2+O(k)}$ by (7)–(10). The target has $2k$ label bits and weight $4k$. The absolute-error case of Theorem 6.1 now contradicts this bound. This already suffices for the $T$ error $2^{-m^2}$ by taking $k=\lfloor m/7\rfloor$. Directly invoking Theorem 6.1 at error $2^{-2k}$ would be unjustified. The next argument explains how to amplify precision for that case.

### Wire grids at exponential precision

**Claim.** If $\|X_k-Y_k\|_{\rm op}\le 2^{-c k}$ for a fixed $c>0$, then
$\mathcal P_2(X_k)\ge4k-o(k)$, where $\mathcal P_2$ is the supremum of ordinary complex whole-plane values. Equation (10) of the paper gives this premise, for instance with $c=1/4$, since operator norm is at most Frobenius norm. This claim suffices for the asymptotic rates by (13).

**Probes.** Suppose instead there is $a>0$ with $\mathcal P_2(X_k)\le4k-2ak$ for arbitrarily large $k$. Choose one such large $k$ and keep it fixed for the rest of the argument. Write $X=X_k$, $Y=Y_k$, $E=Y-X$. Use [ATG Lemma 8.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2074-L2102) with slack $ak$ to obtain a finite product $P$ of binary wires. At every nonexpansive image of these positions into an ordinary complex spectral space,
$$
 H(X\otimes P)\le B-ak,\qquad
 H(E\otimes P)\le B,\qquad B=4k+w(P).
$$
For the second inequality, add the origin and use four $k$-bit wires from it to the corners, placing all coefficients of $E$ at the origin. They realize any four-leg tensor by restriction. Every probe has at most its original length. We always include the origin in the domain of the nonexpansive map.

The probe argument only needs compactness and extension of ordinary spectral systems. Add $j$ wires between every pair of a growing finite dense exhaustion of the plane including the original points and origin. Failure for every $j$ would force each fixed pair to lose $O(1/j)$ distance, since $H(X)\le4k$. A pointed ultralimit and completion (ATG Proposition 3.3) would give a whole plane with $H(X)\ge4k-ak$, impossible. The number of probes may depend arbitrarily on the fixed $k$.

**Geometry.** View $Y\otimes P$ as $h$ directed wires, with one axis per wire. Use the two $k$-bit bundles as two wires. Orient them from $A',B'$ to $A,B$ so that $X$ is the operator from the input to the output, and orient the probe wires arbitrarily. For wire $i$ let $p_i,q_i$ be its endpoints, $v_i=q_i-p_i$, and $b_i$ its bit count. Omit zero-length wires. Then $\sum b_i\|v_i\|=B$. Put a translated copy of the tile at each lattice address $z\in\{0,\ldots,L-1\}^h$, translating by $\sum_i z_i v_i$ and then dividing all coordinates by $L$. The output of wire $i$ at $z$ coincides with its input at $z+e_i$ whenever the latter address exists. Contract those pairs. Accidental coincidences of distinct addresses need no extra contractions. The graph is acyclic by the sum of the address coordinates.

Use $t=L^2$ parallel replicas. Set $N=tL^{h-1}$ and $M=tL^h=LN$. The ideal boundary is exactly $N$ wires of each type, since each length-$L$ chain has endpoint displacement $v_i$ after rescaling. Total weight is $BN$, and the bit count is $N\sum_i b_i=O_k(N)$. This product structure is why a general boundary-flux lemma is unnecessary.

**Accuracy.** In each tile expand $(X+E)\otimes P$ and retain terms with at most $M/2$ occurrences of $E$. Each fixed assignment of terms is a composition of operators with spectators and permutations of tensor factors. There is no trace over an internal loop. Thus each discarded term has operator norm at most
$(1+2^{-ck})^M2^{-ckM/2}$. Summing at most $2^M$ terms gives $2^{-\Omega_k(M)}=2^{-\omega(N)}$ for sufficiently large fixed $k$. This controls every entry. The probe identity operators have norm one regardless of how many probes were used.

**Uniform spectral cost.** Use the extension principle in [ATG lines 1712–1729](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1712-L1729). For any nonexpansive image, multiply the spectral values and distances by $L$ when testing a single tile, then divide the bounds above by $L$. This rescales the target spectral space, and needs no homogeneity of a chosen functional in the placement.

First fix, at each address, the number of copies of $E$ among the $t$ replicas. Sum over their positions **at the address**, before contracting. The probes factor out of this sum. The cost of the selector on the four corners is at most $6t/L$ because there are at most $2^t$ choices and a spanning tree has length at most $6/L$ even in the image. For each fixed count vector this gives, after contraction, at most
$$
 (M/L)(B-ak/2+6)\le N(B-ak/4)
$$
by taking $k$ sufficiently large. This choice is independent of the number of probes. Summing assignments separately at the boundary without the grouping would lose this estimate.

**Fixed terminals.** The scaled boundary lies in a fixed bounded region depending on the tile. Round all endpoints to a sufficiently fine fixed finite mesh so that total transport is at most $\tau N$, with $\tau<ak/16$. Take the mesh fine enough to keep the endpoints of each wire distinct. The target still consists of shared indices and has weight at least $(B-\tau)N$. The entries are unchanged up to grouping legs. In any nonexpansive image of the mesh, extend the map to internal sites as in ATG lines 1712–1729. Transport costs at most $\tau N$. Now sum the count vectors on the mesh. Its fixed spanning-tree length times $L^h\log_2(t+1)$ is $o(N)$. We obtain a uniform upper bound $N(B-ak/4+\tau)+o(N)$ for the retained approximation.

To pass to Theorem 6.1, each terminal test $f$, divided in log scale by $t_f$ as above, gives a nonexpansive image. ATG Proposition 3.3 gives a complete geodesic spectral extension, Theorem 3.4 gives CAT(0), and the generalized Kirszbraun theorem used in ATG extends the terminal map. Hence the uniform bound is a spectral bound in the sense required by Theorem 6.1. It is below the target weight by $\Omega_k(N)$ despite entry error $2^{-\omega(N)}$, a contradiction as $L\to\infty$ with $k$ fixed. Theorem 6.1 explicitly allows subsequences.

This cross-check works because (10) gives exponentially small **absolute** operator error. It does not prove the full positive-cosine assertion of Hypothesis 3. It replaces that assertion for these particular tensors. The modular spectral plane in Theorem 5.8 remains an external input.
