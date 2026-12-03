# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44541

## Referee report on S44541

Fresh-context referee, 2026-12-03. Read: the Statement of S44541; `README.md#01-in-span-fidelity` sections Setting, Lemma 1, Theorems 2 and 3; the Statements of S44540, S42120, S2301, S0001; the definition of $\Lambda_S$ as used in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` (Lemma 1.1 there bounds $\Lambda_S(v)$ by $\sum_j|b_j|$ for a decomposition into normalized stabilizer states, i.e. $\Lambda_S$ is the least $\ell^1$ norm over decompositions into unit stabilizer states and $\xi=\Lambda_S^2$, the Bravyi et al. extent).

### Definitions checked

- The card's $\xi_W$ (minimum over finite combinations of unit stabilizer states lying in $W$) agrees with the proof file's $\xi_W$ over $S(W)\subseteq\mathrm{Stab}_n$. If "unit stabilizer state" allows every global phase, the set is infinite, but terms on the same ray merge without increasing $\sum|c_s|$ ($|a+b|\le|a|+|b|$), so the infimum equals the minimum over a finite set of ray representatives, which exists. Same remark for $\xi$ versus $\Lambda_S^2$ of S2301: they agree.
- IN-FID$(A,C)$ of the proof file ($F_W(u)\ge A^{-1}k^{-C}$ for $0\ne u\in W$, normalized) is exactly the inner statement of S44540 with that pair $(A,C)$ (unit $u$; some unit stabilizer $s\in W$ with $|\langle s|u\rangle|^2\ge A^{-1}k^{-C}$; $n\ge1$; lists of length $k\ge1$, not assumed independent or distinct).
- S42120 asks for $A\ge1$, $C>0$ with $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k\ge1$, sup over $n\ge1$ and $v\ne0$ with $\chi(v)\le k$. Matches part 2.

### Lemma 1 (duality)

- Existence of $N(v)$: the feasible set $\{c\in\mathbb C^X:\sum c_xx=v\}$ is nonempty (X spans) and closed; $\|\cdot\|_1$ is continuous and coercive. Correct.
- Denominators: $\omega\in E\setminus0$ and $X$ spans $E$, so some $\langle\omega|x\rangle\ne0$. Correct. The max over $\omega$ exists: the ratio is scale invariant and continuous on the unit sphere of $E$; in any case the proof exhibits a maximizer.
- ($\ge$): triangle inequality. Correct.
- ($\le$): $N$ is a norm (homogeneous, subadditive by concatenating decompositions, definite). Because the minimum is attained, $\{N\le1\}=\{\sum c_xx:\|c\|_1\le1\}$, the linear image of a compact convex balanced set, so compact, convex, $e^{i\theta}B=B$, with $0$ in its interior. $p=v/N(v)$ has $N(p)=1$, so $p\in\partial B$. Supporting hyperplane in $E_{\mathbb R}$ gives $\ell\ne0$ with $\ell(p)\ge\sup_B\ell$. Riesz for the real inner product $\mathrm{Re}\langle\cdot|\cdot\rangle$ on $E_{\mathbb R}$ gives $\ell=\mathrm{Re}\langle\omega|\cdot\rangle$ with $\omega\in E$, $\omega\ne0$. Balancedness gives $\sup_B\mathrm{Re}\langle\omega|y\rangle=\sup_B|\langle\omega|y\rangle|$, and this equals $\max_x|\langle\omega|x\rangle|$ ($\le$ by the triangle inequality, $\ge$ since $X\subseteq B$). Hence $\max_x|\langle\omega|x\rangle|\le\mathrm{Re}\langle\omega|p\rangle\le|\langle\omega|v\rangle|/N(v)$. Correct.
- Important for Theorem 2: $\omega$ is produced inside $E$ (Riesz in $E$ with the induced inner product), so in the application $\omega\in W$. Checked.

### Theorem 2 (equivalence)

- The equivalence actually holds pair by pair: for a fixed $n$, list length $k$ and span $W$, IN-FID on $(W,k)$ iff the extent bound on $(W,k)$. So no issue arises from the same $W$ being the span of lists of several lengths, from $\dim W<k$, or from dependent or repeated lists; neither direction uses $\dim W$ or independence.
- ($\Rightarrow$): $X=S(W)$ is finite (subset of $\mathrm{Stab}_n$, phase duplicates merged), consists of unit vectors, and spans $W$ because each $\phi_i$ is, up to phase, in it. $W\ne0$ since $k\ge1$. For $0\ne\omega\in W$, IN-FID applied to $\omega/\|\omega\|$ gives $\max_s|\langle\omega|s\rangle|^2\ge A^{-1}k^{-C}\|\omega\|^2$; Cauchy–Schwarz bounds the numerator; each squared ratio is $\le Ak^C\|v\|^2$, hence $\xi_W(v)=N(v)^2\le Ak^C\|v\|^2$. $v=0$: $\xi_W(0)=0$. Correct.
- ($\Leftarrow$): for unit $u\in W$ take an optimal decomposition; $1=\sum_sc_s\langle u|s\rangle$, so $1\le(\sum|c_s|)\max_s|\langle s|u\rangle|$ (the sum is real and equals 1, bounded by its modulus). Hence $\max_s|\langle s|u\rangle|^2\ge1/\xi_W(u)\ge A^{-1}k^{-C}$, with $\xi_W(u)>0$ as $u\ne0$; the maximizing $s$ is a unit stabilizer state in $W$. Correct.

### Theorem 3 (deduction of S42120)

- $v\ne0$ forces $k'=\chi(v)\ge1$. S0001 allows unnormalized stabilizer terms; normalize them and absorb the norms into the $c_i$. $W=\mathrm{span}(\phi_1,\dots,\phi_{k'})$ is a stabilizer span of size $k'$ containing $v$.
- (b) at size $k'$ gives $\xi_W(v)\le Ak'^C\|v\|^2\le Ak^C\|v\|^2$, using $1\le k'\le k$ and $C\ge0$. $\xi(v)\le\xi_W(v)$ since $S(W)\subseteq\mathrm{Stab}_n$. Taking the sup over $n$ and $v$ gives $\mathcal S_{\rm opt}(k)\le Ak^C$ for every $k\ge1$. Correct.
- $C=0$: $\mathcal S_{\rm opt}(k)\le A\le Ak^{C'}$ for every $C'>0$ since $k\ge1$; so S42120 (which demands $C>0$) is answered positively with any positive degree. The parenthetical in the Statement is correct. $A\ge1$ is kept, as S42120 requires.

### Statement versus proof

Part 1 is Theorem 2; part 2 is Theorem 3 plus the $C=0$ remark. Quantifiers ($n\ge1$, $k\ge1$, every list, every $v\in W$) match S44540 and S42120. Nothing in the Statement exceeds what is proved. The "Direct form" paragraph and Theorems 4, 5 are not part of this card and were not refereed.

### Required fixes

None.

### Optional fixes

1. Setting of the proof file: say once that $\mathrm{Stab}_n$ fixes one representative per ray, or note that merging collinear terms shows the card's minimum over all unit stabilizer states in $W$ (any phase) equals the minimum over $S(W)$ and is attained.
2. Theorem 3: note that the $\phi_i$ of a rank decomposition may be taken unit (S0001 does not normalize them) and that $k'\ge1$ because $v\ne0$.
3. Part 2 of the Statement could say "for every $n\ge1$ and $k\ge1$" explicitly; the reading is unambiguous as is.

Verdict: Correct

# 03-referee-s44542

## Referee report on S44542

Fresh-context referee, 2026-12-03. Checked: the `## Statement` of S44542 against the Statements of [[S43822]] (IN-SPAN), [[S44540]] (IN-FID) and [[S0001]], and the proof in `README.md#01-in-span-fidelity`, section "Theorem 4" (definitions from "Setting").

### Statement checked

If IN-SPAN holds with constants $(A,C)$, then every unit vector $u$ in a span $W$ of $k$ unit stabilizer states has $|\langle s|u\rangle|^2\ge A^{-1}k^{-C-1}$ for some unit stabilizer state $s\in W$, i.e. IN-FID holds with constants $(A,C+1)$.

### Step-by-step check

1. **Quantifiers of IN-SPAN versus IN-FID.** IN-FID quantifies over lists $\phi_1,\dots,\phi_k$ of unit stabilizer states, which may be linearly dependent and may repeat a state (or a ray). IN-SPAN quantifies over subspaces $V$ "spanned by $k$ stabilizer states". The span $W$ of the IN-FID list is such a $V$ with the same $k$: the list itself spans it. If one insists that the $k$ states in IN-SPAN be distinct, $W$ is spanned by $k''\le k$ distinct states and IN-SPAN gives $\lambda\ge A^{-1}k''^{-C}\ge A^{-1}k^{-C}$, using $C\ge0$. Either reading gives the bound with the list's $k$. Dependence of the list is harmless: IN-SPAN supplies a basis of $W$, of size $d=\dim W\le k$, not a sub-list. OK.
2. **The basis.** $b_1,\dots,b_d$ are unit stabilizer states lying in $W$, a basis of $W$, with Gram matrix $G_{ij}=\langle b_i|b_j\rangle$ and $\lambda=\lambda_{\min}(G)\ge A^{-1}k^{-C}>0$. So $G$ is Hermitian positive definite. OK.
3. **Normalisation.** For unit $u\in W$ write $u=\sum_jc_jb_j$ (unique). Then $\|u\|^2=\sum_{i,j}\bar c_ic_j\langle b_i|b_j\rangle=c^*Gc=1$. OK.
4. **Overlaps.** $g_i=\langle b_i|u\rangle=\sum_jG_{ij}c_j=(Gc)_i$, so $\|g\|^2=c^*G^*Gc=c^*G^2c$ since $G=G^*$. OK.
5. **Matrix inequality.** $G-\lambda I\succeq0$ by definition of $\lambda$. $G^{1/2}$ is Hermitian and commutes with $G$, so $G^2-\lambda G=G^{1/2}(G-\lambda I)G^{1/2}$, a congruence of a PSD matrix, hence PSD. Then $c^*G^2c\ge\lambda\,c^*Gc=\lambda$. (Equivalently, in the eigenbasis of $G$ with eigenvalues $\mu_j\ge\lambda$, $\sum\mu_j^2|\hat c_j|^2\ge\lambda\sum\mu_j|\hat c_j|^2$.) OK.
6. **Pigeonhole.** $\max_i|g_i|^2\ge\|g\|^2/d\ge\lambda/d$. With $d\le k$ and $\lambda\ge A^{-1}k^{-C}$: $\max_i|g_i|^2\ge A^{-1}k^{-C}/k=A^{-1}k^{-C-1}$. OK.
7. **Witness.** The maximising $b_i$ is a unit stabilizer state lying in $W$, as IN-FID requires. OK.
8. **Constants.** IN-FID requires $A\ge1$ and $C+1\ge0$; both hold since $A\ge1$, $C\ge0$. The degree loss of exactly one comes only from $d\le k$ in step 6. OK.
9. **Edge cases.** $k=1$: $W$ is a line, $u$ is a phase times $\phi_1$, fidelity $1$; the argument gives $\lambda=1$, $d=1$, also fine. Since IN-SPAN and IN-FID both quantify over every $n\ge1$, the uniformity in $n$ carries over. OK.

The Description's remark (with [[S44541]](2) this gives $\mathcal S_{\rm opt}(k)\le Ak^{C+1}$, the degree of [[S43823]]) is consistent: S44541(2) applied with constants $(A,C+1)$. It is not part of the Statement.

### Required fixes

None.

### Optional fixes

- One clause in the Statement or the proof noting that the IN-FID list may be dependent or contain repeated states, and that IN-SPAN is applied to its span with the same $k$ (step 1), would pre-empt the obvious quantifier question.
- The proof could note that $\lambda/d$ is the sharper bound actually proved, $A^{-1}k^{-C}/\dim W$.

Verdict: Correct

# 04-referee-s44543

## Referee report on S44543

Fresh-context referee, 2026-12-03. Checked: the `## Statement` of S44543 against the Statements of [[S43820]] (closed list), [[S44541]] (definition of $\xi_W$ and the equivalence (1), taken as given), [[S44540]], [[S43822]], [[S0001]], and the proof in `README.md#01-in-span-fidelity`, section "Theorem 5" (with "Setting" and Theorem 2).

### Step-by-step check

**Setup.** The list $\phi_1,\dots,\phi_k$ is linearly independent, so $G$ is positive definite, $\lambda>0$, $\dim W=k$, and $c\mapsto v=\sum_ic_i\phi_i$ is a linear bijection $\mathbb C^k\to W$ with $\|v\|^2=c^*Gc$. OK.

1. **Closedness identifies $S(W)$.** By [[S43820]], closed means every stabilizer state lying in $W$ is a scalar multiple of some $\phi_i$. A unit stabilizer state $s\in W$ is then $s=\theta\phi_i$ with $|\theta|=1$ (unit norms). So $S(W)\subseteq\{\theta\phi_i:|\theta|=1\}$; and each $\phi_i\in S(W)$. Only this inclusion and $\phi_i\in S(W)$ are used. OK.
2. **Collection argument.** Take any finite decomposition $v=\sum_sc_ss$ over $S(W)$. Write $s=\theta_s\phi_{i(s)}$; the index $i(s)$ is unique because distinct $\phi_i$ are not parallel (independence). Then $v=\sum_ic'_i\phi_i$ with $c'_i=\sum_{s:i(s)=i}c_s\theta_s$, and by the triangle inequality $\|c'\|_1\le\sum_s|c_s|$. OK.
3. **Independence.** The coefficients of $v$ on the $\phi_i$ are unique, so $c'=c$. Hence $\sum_s|c_s|\ge\|c\|_1$ for every decomposition. The decomposition $v=\sum_ic_i\phi_i$ is admissible (each $\phi_i\in S(W)$) and has $\ell^1$ norm $\|c\|_1$. So the minimum exists and $\xi_W(v)=\|c\|_1^2$. This is item 1. OK.
4. **The supremum.** By the bijection and item 1, $\xi_W(v)/\|v\|^2=\|c\|_1^2/(c^*Gc)$, so the two suprema coincide. The ratio is homogeneous of degree $0$ and continuous on the unit sphere of $\mathbb C^k$, where $c^*Gc\ge\lambda>0$; so the maximum in the definition of $\rho(W)$ is attained and finite. OK.
5. **Lower bound.** For a unit eigenvector $c$ of $\lambda$: $\|c\|_1^2\ge\|c\|_2^2=1$ and $c^*Gc=\lambda$, so $\rho(W)\ge\lambda^{-1}$. OK.
6. **Upper bound.** Cauchy–Schwarz: $\|c\|_1^2\le k\|c\|_2^2$, and $c^*Gc\ge\lambda\|c\|_2^2$. So $\|c\|_1^2/(c^*Gc)\le k/\lambda$. OK. Item 2 holds.
7. **First consequence.** Let $\lambda<A^{-1}k^{-C}$. Then $\rho(W)\ge\lambda^{-1}>Ak^C$, and by step 4 some $0\ne v\in W$ has $\xi_W(v)>Ak^C\|v\|^2$. $W$ is the span of $k$ unit stabilizer states (the list), so (b) of [[S44541]](1) fails at this $W$ with this $k$; by the equivalence, (a) fails, i.e. IN-FID with $(A,C)$ fails. Direction and constants are right: the threshold is $A^{-1}k^{-C}$, the same $(A,C)$, no degree lost. (The ($\Rightarrow$) half of Theorem 2 works span by span, so its contrapositive gives a unit $u$ in this very $W$ with $F_W(u)<A^{-1}k^{-C}$. The Statement only needs the global failure.) OK.
8. **Second consequence.** It is the contrapositive of the first: IN-FID$(A,C)$ gives $\lambda\ge A^{-1}k^{-C}$ for every independent closed list. Equivalently, (b) gives $\lambda^{-1}\le\rho(W)\le Ak^C$. OK.
9. **Well-definedness of $\rho(W)$.** The notation suggests $\rho$ depends only on $W$. Step 4 shows $\rho(W)=\sup\xi_W(v)/\|v\|^2$, which depends only on $W$, so the notation is justified. (Directly: on a closed independent list the only in-span stabilizer bases are the list up to order and phases, and $\|Dc\|_1=\|c\|_1$ for diagonal unitary $D$.) OK.
10. **Edge case $k=1$.** [[S43820]] states its definitions for $k\ge2$; the definition of closed extends verbatim to $k=1$, where every list is closed, $\lambda=1$, $\rho=1$, and all claims hold. OK.

**"Up to one degree" (title and Description, not the Statement).** On a closed independent list, IN-SPAN at $W$ is exactly $\lambda\ge A^{-1}k^{-C}$ (Gram spectra are invariant under permutations and phases). IN-FID$(A,C)$ gives this (step 8), and conversely $\lambda\ge A^{-1}k^{-C}$ gives $F_W\ge A^{-1}k^{-C-1}$ on $W$ by the per-span argument of Theorem 4 (S44542). So the claim is correct.

### Required fixes

None.

### Optional fixes

- Proof file, Theorem 5, first bullet: "$S(W)=\{\theta\phi_i:|\theta|=1\}$" is an equality only if stabilizer states are taken with arbitrary global phase; the Setting calls $\mathrm{Stab}_n$ finite. Write "$\subseteq$" (and note $\phi_i\in S(W)$); the argument uses only that.
- Statement: say that "closed" is read with the definition of [[S43820]] also for $k=1$ (trivially closed), or require $k\ge2$.
- Optionally record step 9 (that $\rho(W)$ depends only on $W$).

Verdict: Correct
