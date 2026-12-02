# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s0321

## Referee report: S0321

Date: 2026-12-02. Fresh-context referee (did not write S0321 or its evidence).

### 01-referee-s0321

Card: `ledger/cards/S0321-gamma-3-3-equals-3.md`.

#### Reduction

Notation: $\psi=\psi_{3,3}=W_3\otimes W_3$ on qubits $1..6$, $W_3=|100\rangle+|010\rangle+|001\rangle$, $e=|111\rangle$, $g_2=|00\rangle+|01\rangle+|10\rangle$.

**(a) Lower bound.** [[S0317]] with $k=2$, $B_1=\{1,2,3\}$, $B_2=\{4,5,6\}$, $m_1=m_2=3$ and all coefficients $\alpha_{ij}=1\neq0$: $\psi=\sum_{i\in B_1,j\in B_2}|e_i+e_j\rangle$ is exactly the form in its hypothesis, so $\chi(\psi)\ge\lceil3/2\rceil+\lceil3/2\rceil-1=3$. Within hypotheses. (The script gives an independent second proof: it excludes one and two terms for $g_2\otimes g_2$, and $\gamma(3,3)=\chi(g_2\otimes g_2)$ by (c).)

**(b) Upper bound.** With $u=W_3+e$ (odd-weight indicator) and $v=W_3-e$ (amplitude $(-1)^{\binom{|x|}2}$ on odd $x$: $+1$ at weight 1, $-1$ at weight 3): $u\otimes u+v\otimes v=2W_3\otimes W_3+2e\otimes e$, so $\psi=\frac12(u\otimes u+v\otimes v)-e\otimes e$ (form 1, as in [[S0318]]). Likewise $u\otimes v+v\otimes u=2W_3\otimes W_3-2e\otimes e$, so $\psi=\frac12(u\otimes v+v\otimes u)+e\otimes e$ (form 2). $u$ is the uniform state on the affine plane $x_1+x_2+x_3=1$; $v$ is the same plane with phase $(-1)^{x_1x_2+x_1x_3+x_2x_3}$ (since $\binom{|x|}2\equiv e_2(x)$), a quadratic form; so $u,v,e$ and all tensor products are stabilizer states. Hence $\gamma(3,3)\le3$, and with (a) $\gamma(3,3)=3$. I read "the two forms of the block identity" as forms 1 and 2 (the Statement of [[S0318]] writes out only form 1); the script compares against both. The two triples share $e\otimes e$ and are otherwise disjoint.

**(c) Transfer to $g_2\otimes g_2$ via [[S0326]].** Here $a=b=3$, $a+b-2=4$. For $\phi$ supported on bidegree (odd, odd), $\Gamma(\phi)(y,z)=\phi(1\oplus y_1\oplus y_2,y_1,y_2,\,1\oplus z_1\oplus z_2,z_1,z_2)$ for $y,z\in\mathbb F_2^2$: this is $U=U_3\otimes U_3$ ($U_3|x_1x_2x_3\rangle=|x_1\oplus x_2\oplus x_3,x_2,x_3\rangle$) followed by stripping $|1\rangle|1\rangle$ on qubits 1 and 4. It is a bijection of the 16 (odd, odd) strings onto $\mathbb F_2^4$, hence a linear isomorphism, and $\Gamma(\psi)=g_2\otimes g_2$ (weight-one $x$ goes to $y\in\{00,10,01\}$). Stabilizer correspondence: $s\in\mathcal D(3,3)$ gives $Us$ stabilizer with $Z_1Us=Z_4Us=-Us$, so $Us=|1\rangle|1\rangle\otimes t$ with $t$ stabilizer; conversely $U^\dagger(|11\rangle\otimes t)\in\mathcal D(3,3)$. I take this as given from refereed [[S0326]](2); the script re-checks it on the five relevant states (images are found in the from-scratch 4-qubit dictionary).

*What is counted.* A three-term decomposition of a vector $\phi$ is an unordered set $\{s_1,s_2,s_3\}$ of pairwise non-proportional stabilizer rays with $\phi=\sum c_ks_k$ and every $c_k\neq0$. If $\chi(\phi)=3$ then any such set is linearly independent (if dependent, its span is spanned by two of the rays and $\chi(\phi)\le2$), so the coefficients are determined by the set; conversely every set of three rays whose span contains $\phi$ is then automatically independent with all $c_k\neq0$ (a zero coefficient would give $\chi\le2$). Scalars attached to the rays are absorbed in the $c_k$.

*Role of optimality.* Once $\gamma(3,3)=3$, every three-term decomposition of $\psi$ is optimal, so by [[S0316]] (target $\psi$, $P=Z_L$ or $Z_R$ with $P\psi=-\psi$, $Q=X_1$ resp. $X_4$ anticommuting; nonzero target; hypotheses hold) every term lies in $\mathcal D(3,3)$; equivalently [[S0326]](1). Its caveat (optimality cannot be weakened to minimality) does not bite: three is the minimum, so "three-term" and "optimal" coincide. Applying $\Gamma$ termwise gives a three-term decomposition of $g_2\otimes g_2$ with the same coefficients; $\chi(g_2\otimes g_2)=\gamma(3,3)=3$ by [[S0326]](2), so it is again optimal. Conversely, $\Gamma^{-1}$ maps any three-term decomposition of $g_2\otimes g_2$ to three rays in $\mathcal D(3,3)$ decomposing $\psi$. $\Gamma$ is injective on rays, so this is a bijection of three-term decompositions, and the count of S0321 equals the number of unordered triples of 4-qubit stabilizer rays whose span contains $g_2\otimes g_2$.

*Image of the block identity.* $\Gamma(u)=\alpha:=\sum_{y\in\mathbb F_2^2}|y\rangle$, $\Gamma(v)=\beta:=|00\rangle+|01\rangle+|10\rangle-|11\rangle$ ($y=11$ comes from $x=111$), $\Gamma(e)=|11\rangle$. Since $\alpha=g_2+|11\rangle$, $\beta=g_2-|11\rangle$:
$g_2\otimes g_2=\frac12(\alpha\otimes\alpha+\beta\otimes\beta)-|1111\rangle=\frac12(\alpha\otimes\beta+\beta\otimes\alpha)+|1111\rangle$. ($\alpha=2|{+}{+}\rangle$, $\beta=2\,CZ|{+}{+}\rangle$.) The script recomputes these images through its own $\Gamma$ and uses them as planted positives.

#### Computation

The coordinator ran the script unchanged: `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 4 .../enum_g2g2.py`. It exited 0 with peak RSS 0.17 GiB; the main loop took 464 s. The full stdout is in `attacks/auto-S0321-referee-gamma33/enum_g2g2.log`. All assertions passed (exit 0). Key lines:

- `generated rays: 36720  distinct: 36720` and `all rays are stabilizer states (16 stabilizing Paulis each)`: the dictionary is the complete set of 4-qubit stabilizer rays (count equals $N_4=2^4\cdot3\cdot5\cdot9\cdot17$).
- The $\Gamma$-images of the S0318 terms are found in the dictionary (indices 8608, 8641, 8609, 8640, 36719), with exact coefficients `1/2, 1/2, -1` (form 1) and `1/2, 1/2, 1` (form 2). These match the hand computation in (c): $\Gamma(u\otimes u)$ is the all-ones vector, $\Gamma(v\otimes v)=\beta\otimes\beta$, $\Gamma(e\otimes e)=|1111\rangle$.
- Planted checks: the random triple $t_1+2t_2+i\,t_3$ is recovered, $t_1+t_2$ is reported as a zero class, and each S0318 image is recovered from its first term as the only triple through that term.
- `pairs {s1, s2} tested for g2 x g2 in span(s1, s2): 674160840  found: 0`. This is $\binom{36720}2$, every unordered pair, with the zero test made exactly on the integer vectors $w$. Together with the one-term exclusion (`ray_index(target) is None`) this gives $\chi(g_2\otimes g_2)\ge3$, a second proof of (a).
- `equal-key adjacent pairs verified exactly: 7772402`: no hash collision occurred; every bucket boundary is exact.
- `number of three-term decompositions: 2`. Both are re-verified by Cramer's rule over $\mathbb Z[i]$, with nonzero coefficients. They are `form 1` (8608, 8641, 36719) and `form 2` (8609, 8640, 36719), and the last line is `found set equals the two S0318 forms: True`.

What this establishes:

- $\chi(g_2\otimes g_2)=3$.
- $g_2\otimes g_2$ has exactly two three-term decompositions, the $\Gamma$-images of the two forms.
- By (c) (S0316, S0326, and $\gamma(3,3)=3$ from (a)+(b)), $\psi_{3,3}$ has exactly two three-term decompositions:
  - $\frac12(u\otimes u+v\otimes v)-e\otimes e$
  - $\frac12(u\otimes v+v\otimes u)+e\otimes e$

**Critical re-read of exhaustiveness** (done after the run):

1. *Restriction to $j,k>i$.* Every unordered triple has a least index $i$, and it is found in iteration $i$ with both other terms in `ALL[i+1:]`. Every unordered pair has a least index, so the zero test covers all pairs; the printed count equals $\binom N2$.
2. *Run/ndist bookkeeping.* `order` is a lexicographic sort by (key14, key15).
   - `run` increments exactly where key14 changes, so equal-key14 rows are contiguous.
   - Within a run, equal key15 values are contiguous, so `ndist` (the number of (key14, key15) sub-run starts) is the number of distinct key15 values.
   - A run with `ndist = 1` has all key15 equal and contains no valid pair. A run with `ndist >= 2` emits every pair whose key15 differ.
   - Key equality is exact because:
     - keys are functions of the ray, so different keys mean different rays;
     - equal keys in adjacent positions are asserted proportional, and proportionality is transitive along a contiguous run.
3. *Proportional mod span$(s_1,T)$ but dependent.* If $w(s_2)\parallel w(s_3)$ and $u(s_2)\parallel u(s_3)$, then $s_3\in\mathrm{span}(s_1,s_2)$. The pair is correctly not emitted: $T$ in that span would be a two-term decomposition, and the zero test excludes that. Conversely, a pair with $w$'s parallel and nonzero and $u$'s not parallel gives $s_3-\mu s_2=as_1+bT$ with $b\neq0$, a genuine decomposition. There is no third case.
4. *RAD bound.* `lead` asserts $|{\rm re}|,|{\rm im}|\le24$ on every $w$ and $u$ array in every call before any mod-$P$ step. A violation would abort, not be skipped; the run exited 0. The actual bound for the main target is 6, so the injectivity argument (minors $\le2304<\sqrt{P/2}\approx22360$) applies to every comparison made. The zero test itself uses the integer vectors, not their images mod $P$.
5. *Pivot choice.* A pivot pair with nonzero minor of $(s_1,T)$ always exists ($T$ is not a stabilizer ray, so $T\nparallel s_1$). The assertion that $w$ vanishes on the pivot coordinates passed, so $s\mapsto w(s)$ is the quotient map with kernel exactly $\mathrm{span}(s_1,T)$.

#### Verdict

Verdict S0321: Correct

The Statement holds: $\gamma(3,3)=3$, and $\psi_{3,3}$ has exactly two three-term decompositions, forms 1 and 2 of the block identity. The lower bound is S0317, and is independently confirmed by the rank-2 exclusion over all $\binom{36720}2$ pairs. The upper bound is S0318. The count reaches $\psi_{3,3}$ from the exact enumeration on $g_2\otimes g_2$ through S0316/S0326 (checked in Reduction (c)). Only metadata fixes F1–F3 are proposed (Notes); none touches the Statement.

#### Notes

**Script** `attacks/auto-S0321-referee-gamma33/enum_g2g2.py` (written from scratch; the original scripts were not imported or copied). Run as `python -u enum_g2g2.py` from that directory (numpy only).

1. *Dictionary.* All rays $\sum_t i^{a\cdot t}(-1)^{\sum_{j<k}Q_{jk}t_jt_k}|c+Bt\rangle$ over the 67 linear subspaces, their cosets (least point $c$), $a\in\mathbb Z_4^k$, $Q$ strictly upper triangular; normalized so the first nonzero amplitude is 1, so distinct tuples are distinct rays. Asserts 36720 generated and 36720 distinct, and that each has exactly 16 Paulis $P$ with $|\langle s|P|s\rangle|=\langle s|s\rangle$ (exact integers), i.e. each is a stabilizer state. With the known total $N_4=36720$ the list is the whole dictionary.
2. *Search, exact.* For each $s_1$ (index $i$) and the $s$ of larger index: $w(s)=$ class of $s$ in $\mathbb C^{16}/\mathrm{span}(s_1,T)$, as the $3\times3$ determinants $\det[s,s_1,T]$ on rows $(j,p,q)$ with a pivot pair where $s_1,T$ have nonzero minor; $u(s)=$ class mod $\mathrm{span}(s_1)$. Both are Gaussian-integer vectors. $\{s_1,s_2,s_3\}$ is a decomposition with independent terms iff $w(s_2)\parallel w(s_3)\neq0$ and $u(s_2)\nparallel u(s_3)$ (if $s_3-\mu s_2=as_1+bT$ with $b=0$ the terms are dependent, i.e. $u$'s parallel). $w(s)=0$ iff $T\in\mathrm{span}(s_1,s)$, so "no zero $w$" over all $i$ is the exclusion of one and two terms (one term also excluded directly: the target has 9 nonzero entries).
3. *Bucketing.* Ray keys are computed in $\mathbb F_P$, $P=10^9+9\equiv1\pmod4$, through $a+bi\mapsto a+b\iota$. This is injective on the Gaussian integers occurring (entries $\le 24$ in absolute value per component, minors $<\sqrt{P/2}$; argued in the script header), so proportionality over $\mathbb Q(i)$ equals proportionality mod $P$, and equal rays always get equal keys. The 60-bit hash of the normalized mod-$P$ ray could collide; every pair of adjacent equal keys in the sorted order is re-checked by exact integer cross-multiplication (assert), which makes "equal key iff equal ray" exact inside each run. No floating point decides anything (complex128 is used only in the stabilizer test, on integers of size $\le16$).
4. *Confirmation.* Every hit is re-solved by Cramer's rule over $\mathbb Z[i]$ on three rows with nonzero determinant, checked on all 16 coordinates, and the coefficients must be nonzero.
5. *Planted checks.* A random independent triple with target $t_1+2t_2+i\,t_3$ is recovered from $s_1=t_1$; target $t_1+t_2$ is reported as a zero class; both $\Gamma$-images of the S0318 forms are recovered from their first term; then the full run compares the found set with the two forms.

Length: about 320 lines, above the requested 200, mostly docstrings, the self-contained dictionary and the exact checks.

**Card metadata (outside the Statement), proposed fixes.** F1: `uses` lists S0001, S0004, S0301, S0318 but the argument also needs [[S0317]] (lower bound), [[S0316]] and [[S0326]] (reduction of the count to $g_2\otimes g_2$); they should be added. F2: the Statement says "the two forms of the block identity" while [[S0318]] states only form 1; the Description should name form 2 ($\psi=\frac12(u\otimes v+v\otimes u)+e\otimes e$) explicitly. F3: the `proofs` pointer lists `w_tensor_w_data/exclude.py` (rank-2 exclusion) but not the three-term count script (`w_product_additive_data/show33.py` or the exact certificate `gamma_3b_data/exact_rank3_34.py`), which the Description cites. Suggested pointer addition: this referee's `enum_g2g2.py` plus its log, as an independent exact certificate.

**Suggested ledger action (for the coordinator).**
- Add this file to `referees` of S0321 and set status `proved` -> `refereed`.
- Add a History line: "2026-12-02 fresh-context referee (`attacks/auto-S0321-referee-gamma33/referees.md#01-referee-s0321`): Correct; independent exact enumeration over the 36720 four-qubit stabilizer rays via S0326 finds exactly the two forms; F1-F3 metadata fixes."

**Scope.** The S0326 stabilizer correspondence for $\Gamma$ was taken from the refereed card and re-checked only on the five states involved. The rest of the computation is independent of the original scripts, which were read only through `show33.py`, for orientation.
