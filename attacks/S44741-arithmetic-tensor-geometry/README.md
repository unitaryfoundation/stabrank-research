# From approximate CCZ spans to an approximate pair of crossing wires

13 December 2026. Author argument for review. The new input is a theorem of a recent preprint. The checks here concern the implication and do not certify its upstream proof.

Write $\chi_\delta$ for distance at most $\delta$ in Euclidean norm to an unrestricted complex span of stabilizer states (S0040). All logarithms below are binary except $\ln$. Let $c_k=(CCZ|+\!+\!+\rangle)^{\otimes k}$ and $t_m=|T\rangle^{\otimes m}$.

**Claim under the planar input below.**
$$
\liminf_{k\to\infty}\frac{\log\chi_{2^{-3k}}(c_k)}k\ge\frac1{64},
\qquad
\liminf_{m\to\infty}\frac{\log\chi_{2^{-m}}(t_m)}m\ge\frac1{448}.
$$
The second bound includes error $2^{-m^2}$ by monotonicity. With the additional error reduction of Yuchen Liu, every fixed $0\le\epsilon<1$ gives a positive exponential rate as well. The ledger's earlier S41584 already suffices for a superpolynomial fixed-error consequence.

The idea comes from S41802 and S41804–S41806. An approximate sector projector might have a much smaller spectral value than the exact projector. We undo the character sum, keeping all the nonidentity swaps **exact**. This changes the approximation target into the identity, where the new correlation bound applies. It suffices to bound the constructed tensor from above for *every* compatible system. There is no continuity assumption on any individual spectral point.

## 1. The planar input

In [Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) (ATG), use the ordinary complex systems of [Theorem 1.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268), [Theorem 5.8](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1279-L1281) in dimension two, and [Theorem 8.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2374-L2390).

For sites $S$ of positive diameter, let $W(S)$ be the semiperimeter of their convex hull (length for two points). A compatible system has raw value $H$ and $F_S=2^{H/W(S)}$. Local linear maps cannot increase $H$. Nonzero scalar multiplication does not change it. Products add raw values, and adding or removing trivial sites preserves raw values. A binary label shared by sites $I$ costs $W(I)$. On a common format $F_S(\sum_i Z_i)\le\sum_i F_S(Z_i)$ by folding the sitewise direct sum. Set $H(0)=-\infty$. Only the raw value is transported between sets of sites.

Use $A=(3/5,4/5)$, $B=(-3/5,4/5)$, $A'=-A$, $B'=-B$, $O=0$. Each triangle $ABO,A'B'O$ has width $8/5$. The rectangle $S=ABA'B'$ has width $14/5$. Let $Y=I_{2^{2k}}$, with rows at $A,B$ and columns at $A',B'$, respectively. It is the product of two shared labels, each of size $2^k$, so $H(Y)=4k$. For any complex $X$ on this format with positive absolute Frobenius cosine $\gamma$ with $Y$, ATG gives
$$
 \sup_H 2^{(H(X)-4k)/(14/5)}\ \ge\ \gamma^2. \tag{1}
$$
In fact the only robustness needed is $\sup_H H(X)\ge4k-o(k)$ for $\|X-Y\|_F=o(2^k)$. No invariance under rotation, single maximizing system for all $X$, or additivity of a supremum is needed.

## 2. A small sector and its reconstruction

For large $k$ choose $D\le\mathbb F_2^k$ of dimension $r=\lfloor k/16\rfloor$ with minimum distance at least $k/4$. A uniform linear map from $r$ bits to $k$ bits has probability at most $2^{r-k(1-h_2(1/4))}<1$ of sending some nonzero word below that weight, where $h_2$ is binary entropy. Avoiding this event gives injectivity too.

Let $S_d$ swap the two registers at the positions of $d$. For $a=(x,y)$ the real orthonormal Bell columns
$$
 B_a=2^{-k/2}\sum_{b\in\mathbb F_2^k}(-1)^{b\cdot y}|b,b+x\rangle
$$
have eigenvalue $(-1)^{d\cdot(x*y)}$ under $S_d$ by reindexing $b\mapsto b+d*x$, where $*$ is coordinatewise product. Every character of $D$ occurs by taking $x$ all ones and varying $y$. For a smallest sector $\mathcal S$ of character $\sigma$, $1\le|\mathcal S|\le 2^{2k-r}$. Form the square matrix $U$ whose $a$-column is $B_a$ on this sector and zero elsewhere. Its operator norm is one. Character orthogonality gives
$$
 UU^t=2^{-r}\sum_{d\in D}\sigma(d) S_d,\qquad
 Y=2^r UU^t-\sum_{0\ne d\in D}\sigma(d)S_d . \tag{2}
$$

Take $\ell=2k-r+1$ and $J=2k+1$. There are $J$ binary linear hashes $h$ into $\ell$ bits such that each $a\in\mathcal S$ is isolated in at least one hash. For each fixed label the collision probability under one uniform linear hash is at most $(|\mathcal S|-1)2^{-\ell}<1/2$. Apply a union bound after $J$ independent trials. Assign each label to one isolating hash. Let $L_h$ send singleton buckets assigned to it to their individual original basis vectors and all other buckets to zero. This partial isometry has norm at most one. For
$$
 V_h=\sum_{a\in\mathcal S} B_a\otimes|h(a)\rangle
 \quad\text{we have}\quad U=\sum_h (I\otimes L_h)V_h,
$$
identifying the last leg with the column index. The decoder need only be local on that leg. We will apply the stabilizer bound **before** decoding.

## 3. Accounting for the error

Expand $c_k=2^{-3k/2}\sum_{x,y,z}(-1)^{z\cdot(x*y)}|x,y,z\rangle$. Project $z$ against the normalized stabilizer state $2^{-r/2}\sum_{d\in D}\sigma(d)|d\rangle$. This yields $2^{(r-3k)/2}\sum_{a\in\mathcal S}|a\rangle$. Copy the computational label into a zero work register with CNOTs, compute $h(a)$ into fresh bits and postselect the work register against $|+\rangle^{\otimes 2k}$, costing $2^{-k}$. Transform the original label into $B_a$ by Hadamards on $y$, CNOTs from $y$ into $x$ and register reorder. The resulting linear contraction $M_h$ satisfies
$$
 \|M_h\|_{\rm op}\le1,\qquad M_h c_k=2^{(r-5k)/2}V_h.
$$
Every step sends a stabilizer to zero or a scalar times a stabilizer, including a projection against a stabilizer bra by Clifford conjugation of computational postselection.

Take any $f$ in the span of $R$ stabilizers with $\|f-c_k\|\le2^{-3k}$. Then $\widehat V_h=2^{(5k-r)/2} M_h f$ is still a sum of at most $R$ scaled stabilizers and $\|\widehat V_h-V_h\|_F\le2^{-(k+r)/2}$. Form $\widehat U$ by the same decoding sum. Thus $E=\widehat U-U$ satisfies $\|E\|_F\le e=J2^{-(k+r)/2}$. In (2) replace only the first term to obtain
$$
 X=2^r\widehat U\widehat U^t-\sum_{0\ne d\in D}\sigma(d)S_d,\qquad
 \|X-Y\|_F\le 2^r(2e+e^2)=2^{-(k-r)/2+O(\log k)}. \tag{3}
$$
Indeed expand into $EU^t,UE^t,EE^t$ and use $\|U\|_{\rm op}=1$. The ordinary transpose gives a bilinear local contraction even for complex approximants. Since $\|Y\|_F=2^k$, the squared cosine tends to one (the relative error bounds the sine). No estimate uses a coefficient norm or a Gram condition number.

## 4. Bounding the same tensor from above

Fix **any** of the systems in (1). By the tripartite stabilizer normal form S41567, a stabilizer on $(k,k,\ell)$ qubits in either triangle has
$$
 H(s)\le (3/5)k+(3/5)k+(2/5)\ell=2k-(2/5)(r-1).
$$
Indeed the weights $3/5,3/5,2/5$ add to each edge length on its endpoints and to $8/5$ for a GHZ triple. Local qubits cost zero. Local Clifford equivalence preserves $H$. Sum the $JR$ terms with the triangle width and apply the local decoding maps. On each triangle this gives
$$
 H(\widehat U)\le2k-(2/5)(r-1)+(8/5)\log(JR).
$$
Adjoin trivial factors to place both triangles on the five sites. Multiply, contract both column legs at $O$ by the equality bra, and delete the trivial center. This bounds $H(2^r\widehat U\widehat U^t)$ by the sum of the two bounds. The stabilizer normal form was used only on triangles.

Each swapped bit shortens two antipodal lengths $2$ to two vertical lengths $8/5$, so $H(S_d)=4k-(4/5)|d|$. Apply the sum inequality on the **rectangle** to (3). Uniformly in $H$,
$$
 2^{(H(X)-4k)/(14/5)}
 \le 2^{[-4(r-1)+16\log(JR)]/14}
       +\sum_{d\ne0}2^{-2|d|/7}
 \le 2^{[-4(r-1)+16\log(JR)]/14}+2^{-k/112}. \tag{4}
$$
Here $r-k/14\le-k/112$. Combining the supremum of (4) with (1) gives
$$
 \log R\ge (r-1)/4-\log J+(14/16)\log(\gamma^2-2^{-k/112})
$$
for large $k$. This proves the claimed $1/64$ rate. The weaker robustness in Section 1 also suffices since the second term of (4) is exponentially small.

## 5. T states and the error regimes

For $a,b,c\in\{0,1\}$ the integer identity
$$4abc=a+b+c-(a\oplus b)-(a\oplus c)-(b\oplus c)+(a\oplus b\oplus c)$$
implements CCZ with seven T gates by computing and uncomputing parities, using $T^\dagger=S^\dagger T$. Thus with $k=\lfloor m/7\rfloor$, S41577 gives
$$
 \chi_{2^{-m^2}}(t_m)\ge\chi_{2^{-m}}(t_m)\ge\chi_{2^{-3k}}(c_k).
$$
This proves the $1/448$ rate and S44741. For the every-length formulation S41583 take $B=2$. S4550 gives squared distance to any one stabilizer line at least $1-\cos^{2m}(\pi/8)>2^{-4m}$ for $m\ge1$. Decrease the positive exponent to cover the finite initial segment.

**Without a second new preprint.** S41584 now yields $\chi_\delta(t_m)\ge m^K$ eventually for every fixed $K>0$ and $0<\delta\le1/4$. Explicitly take $s=\lceil(K\log m+1)/c'\rceil$ with the exponent $c'$ of S41583 and a fixed integer $j>2K/c'$. Round $m$ down to a multiple of $15^j$. S41581 cuts the length by $15^j$ at rank cost two and error $O_j(m^{-j})\le2^{-2s}$. The remaining length exceeds $s$ for large $m$, so S41577 and S41583 give at least $2^{c's}/2\ge m^K$. This implies S41800 and S43620 by monotonicity.

**Using Liu.** [Yuchen Liu, Rank-Preserving Error Reduction for Approximate Stabilizer Rank](https://doi.org/10.5281/zenodo.25008559), Theorem 1(b), first inequality, pp. 7–8, gives for $\kappa=3\ln2$ and a fixed $0\le\epsilon<1$ a finite $A=A_{\epsilon,\kappa}>0$ with
$$
 \chi_{2^{-3k}}(c_k)\le\chi_\epsilon(t_{3\lceil Ak\rceil}).
$$
Use $k=\lfloor(m-3)/(3A)\rfloor$ and S41577. Then
$$
 \liminf_{m\to\infty}m^{-1}\log\chi_\epsilon(t_m)\ge1/(192A)>0 .
$$
This uses only the T-to-CCZ part of the transfer. Liu supplies error reduction. The exponential lower bound on its left comes from Sections 1–4 above. Theorem 4(a) of Liu discusses a separate complexity assumption and an infinitely-often conclusion.

See [source checks and alternatives](README.md#sources) for the other December results and [check.py](check.py) with [output](check.log) for small exact checks.

# sources

## Source audit and alternative proofs

The [December update log](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md) covers the pull from `3344da599` to `0a7d702ba`. I screened the 18 additions for applications, concentrating on the two comparison papers. This is a check of the statements and their use here, not a referee report on the underlying results. The [formalization inventory](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/formalization.yaml#L307-L310) lists ATG as an article. I found no linked formal proof of the planar input there.

### What actually has to survive approximation

The full strength of [ATG](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) is unnecessary. The five sites of [the proof](README.md) suffice. For any sequence $X_k$ approaching $Y_k$ with vanishing relative Frobenius error, the supremum of raw values on these sites must be at least $4k-o(k)$. A whole-plane system restricts to such a five-site system. Equation (4) holds for each such restriction. In particular the maximizing system can depend on the input. This avoids the much stronger single-point requirement in S41575.

ATG Theorem 8.3 handles this directly. Its first step averages sign and permutation actions on enlarged alphabets. A sign on one end of a shared pair is matched at the other, killing inconsistent labels in expectation. Permutations equalize all surviving entries. On $b$ copies the rescaled sample has norm $\gamma^{-b}\|Y\|_F^b$, so $O(\gamma^{-2b}/\epsilon^2)$ samples suffice for fixed relative precision $\epsilon$. The logarithm of that sample count per copy explains the cosine penalty. This step still needs the paper's robust comparison to rule out a linear value loss for the resulting close approximation. The existence of ordinary exact spectral systems alone does not give that step.

### Cross-check using only ATG Theorem 1.1

Round the summands of each $\widehat V_h$ from the proof before forming the product. A stabilizer ray has a representative in $\{0,1,-1,i,-i\}$ entrywise (S0001). Round its complex coefficient to a Gaussian dyadic. For each fixed $k$ the subsequent operations are polynomial, so the resulting $X'$ can be made to satisfy $\|X'-X\|_F\le 2^{-k}$. This is an existence argument with finitely many scalars and no uniform bound on denominator bits. The decoder and swaps have integer entries. Set $Z=(X'+\overline{X'})/2$. This gives real dyadic entries, and $\|Z-Y\|_F\le\|X'-Y\|_F$. The upper bound (4) holds separately for $X'$ and $\overline{X'}$ since conjugates of stabilizers are stabilizers. The bound for $Z$ loses at most a factor two by subadditivity at the rectangle. No continuity of $H$ is used.

Apply [ATG Theorem 1.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268) to $Y=Z+G+L$ with $G=0$. Fix any common denominator $2^b$ for $Z$ at this $k$. Zero is divisible by $2^q$ for every $q$, so take $q\to\infty$ at fixed $k$. Then $\beta=b/(b+q)\to0$. With $\alpha=\log_2(1+3\|L\|_F/2^k)=o(1)$, $D_Y=2^{4k}$ and diameter two, the theorem gives
$$
 4k-\sup_H H(Z)\le\frac{8k\alpha+(14/5)\log_2 3}{1-\alpha}=o(k).
$$
Hence (4) again forces $\liminf k^{-1}\log_2 R\ge 1/64$. This proves the rank consequence through a weaker estimate, avoiding the cosine theorem. Both arguments rest on ATG's modular comparison work.

### A second comparison via the adelic height estimate

[Adelic comparison for tensors and Hodge filtrations, Part A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L836-L860) gives another way to exclude the construction at subthreshold rank. Take $K=\mathbb Q(i)$ and the plane in the lemma “A minimal modular spectral functional on the plane”. Convert its natural logs to bits by dividing $H$ by $\ln 2$. The upper bound (4) works over $K$ on the rounded $X'$ above. Indeed a Clifford matrix admits a representative over $K$ after removing a global scalar, by the generators H, S and CNOT. In the tripartite normal form any remaining proportionality between nonzero $K$ tensors belongs to $K$ by comparing a nonzero entry.

If $\log_2 R\le(1/64-\eta)k$ along a subsequence for some $\eta>0$, (4) implies a fixed positive gap per copy for $X'$. Use $T_0=Y_1$, so $T_0^k=Y_k$ up to local reordering. At the single infinite place use $Z_\infty=X'$ and $E_\infty=Y_k-X'$. Equation (3) and rounding give $\ln\|E_\infty\|_F\le-k(\ln 2)/4$ eventually. At the place over two set $Z_2=0$, $E_2=Y_k$, with maximum norm one. The target is integral elsewhere. Thus the two error exponents have negative weighted sum while both approximants have a fixed value gap per copy. This contradicts the height estimate. The use of *absolute* error here explains why the operator norm of $U$ is useful. This route shares [the modular plane input](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L751-L765) with ATG.

### Other possible transfers

- The six further papers on monodromy, Schanuel, Mumford–Tate, odd zeta values, Leopoldt and Gross–Kuzmin, and $p$-adic Schanuel concern periods or logarithms. Stabilizer amplitudes and the T phase are algebraic. Even the optimal projection onto a fixed span is algebraic by taking an independent basis and solving the normal equations. A useful further input would have to control how *small* a nonzero residual is uniformly as the basis changes. The algebraic independence claims alone do not provide this.
- The abc, Vojta and effective Zilber–Pink results suggest bounding heights of exceptional near-relations. The direct determinant formulation has growing degree or dimension and uncontrolled prime support as the rank increases. I found no uniform estimate at the required scale. Setting $G=0$ in ATG bypasses the height of the projection coefficients entirely.
- The Dedekind zeta result could enter a search for primes preserving a nonzero minor. This would test exact independence. A lower bound on the real angle to the span would still be needed.
- The six four-manifold papers involve gluing, detection, or invariants of smooth structures. The nearest analogy is tensor contraction under gluing. I found no bound on a sum of unrestricted complex stabilizer tensors or a stability inequality for the relevant norm in these statements.

### Liu and the error convention

The [Zenodo manuscript](https://doi.org/10.5281/zenodo.25008559) is dated 8 December 2026. PDF MD5 `0ce12b384fbea9a9e60bc8ea0a8d208c`. The definition on p. 5 allows arbitrary complex coefficients and Euclidean error. Theorem 1(b) on pp. 7–8 has exactly the direction needed. Page 11 gives $A=9\,732\,096 L_0$ where $L_0=\max(1,(\kappa+\max(0,\ln a_\epsilon))/(8\ln(7/5)))$ for $a_\epsilon=\epsilon/\sqrt{1-\epsilon^2}$ and $\epsilon>0$, and $L_0=1$ at zero. Only its finiteness matters. The all-length conclusion uses rounding down on the output length and monotonicity on the input length. No complexity separation is assumed in this transfer.

### Reproduction and limits

Run `python3 scripts/run_capped.py --gib 1 --floor 10 attacks/S44741-arithmetic-tensor-geometry/check.py` from the repository root. The test removes the powers of two and compares integer matrix entries, including the CCZ sign sum, Bell projectors and signed swap arrays. It also checks singleton decoding with collisions. For $k=2,3$ a numerical test adds complex noise of norm $2^{-3k}$ and checks both error bounds using normalized contractions. The codes are small diagnostic examples, independent of the asymptotic code selection. These checks do not test ATG or Liu. An independent review should prioritize the modular plane and its passage to ordinary complex functionals, and the postselection normalization and two different widths in the local proof.
