# Referee report on S44541

Fresh-context referee, 2026-12-03. Read: the Statement of S44541; `01-in-span-fidelity.md` sections Setting, Lemma 1, Theorems 2 and 3; the Statements of S44540, S42120, S2301, S0001; the definition of $\Lambda_S$ as used in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` (Lemma 1.1 there bounds $\Lambda_S(v)$ by $\sum_j|b_j|$ for a decomposition into normalized stabilizer states, i.e. $\Lambda_S$ is the least $\ell^1$ norm over decompositions into unit stabilizer states and $\xi=\Lambda_S^2$, the Bravyi et al. extent).

## Definitions checked

- The card's $\xi_W$ (minimum over finite combinations of unit stabilizer states lying in $W$) agrees with the proof file's $\xi_W$ over $S(W)\subseteq\mathrm{Stab}_n$. If "unit stabilizer state" allows every global phase, the set is infinite, but terms on the same ray merge without increasing $\sum|c_s|$ ($|a+b|\le|a|+|b|$), so the infimum equals the minimum over a finite set of ray representatives, which exists. Same remark for $\xi$ versus $\Lambda_S^2$ of S2301: they agree.
- IN-FID$(A,C)$ of the proof file ($F_W(u)\ge A^{-1}k^{-C}$ for $0\ne u\in W$, normalized) is exactly the inner statement of S44540 with that pair $(A,C)$ (unit $u$; some unit stabilizer $s\in W$ with $|\langle s|u\rangle|^2\ge A^{-1}k^{-C}$; $n\ge1$; lists of length $k\ge1$, not assumed independent or distinct).
- S42120 asks for $A\ge1$, $C>0$ with $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k\ge1$, sup over $n\ge1$ and $v\ne0$ with $\chi(v)\le k$. Matches part 2.

## Lemma 1 (duality)

- Existence of $N(v)$: the feasible set $\{c\in\mathbb C^X:\sum c_xx=v\}$ is nonempty (X spans) and closed; $\|\cdot\|_1$ is continuous and coercive. Correct.
- Denominators: $\omega\in E\setminus0$ and $X$ spans $E$, so some $\langle\omega|x\rangle\ne0$. Correct. The max over $\omega$ exists: the ratio is scale invariant and continuous on the unit sphere of $E$; in any case the proof exhibits a maximizer.
- ($\ge$): triangle inequality. Correct.
- ($\le$): $N$ is a norm (homogeneous, subadditive by concatenating decompositions, definite). Because the minimum is attained, $\{N\le1\}=\{\sum c_xx:\|c\|_1\le1\}$, the linear image of a compact convex balanced set, so compact, convex, $e^{i\theta}B=B$, with $0$ in its interior. $p=v/N(v)$ has $N(p)=1$, so $p\in\partial B$. Supporting hyperplane in $E_{\mathbb R}$ gives $\ell\ne0$ with $\ell(p)\ge\sup_B\ell$. Riesz for the real inner product $\mathrm{Re}\langle\cdot|\cdot\rangle$ on $E_{\mathbb R}$ gives $\ell=\mathrm{Re}\langle\omega|\cdot\rangle$ with $\omega\in E$, $\omega\ne0$. Balancedness gives $\sup_B\mathrm{Re}\langle\omega|y\rangle=\sup_B|\langle\omega|y\rangle|$, and this equals $\max_x|\langle\omega|x\rangle|$ ($\le$ by the triangle inequality, $\ge$ since $X\subseteq B$). Hence $\max_x|\langle\omega|x\rangle|\le\mathrm{Re}\langle\omega|p\rangle\le|\langle\omega|v\rangle|/N(v)$. Correct.
- Important for Theorem 2: $\omega$ is produced inside $E$ (Riesz in $E$ with the induced inner product), so in the application $\omega\in W$. Checked.

## Theorem 2 (equivalence)

- The equivalence actually holds pair by pair: for a fixed $n$, list length $k$ and span $W$, IN-FID on $(W,k)$ iff the extent bound on $(W,k)$. So no issue arises from the same $W$ being the span of lists of several lengths, from $\dim W<k$, or from dependent or repeated lists; neither direction uses $\dim W$ or independence.
- ($\Rightarrow$): $X=S(W)$ is finite (subset of $\mathrm{Stab}_n$, phase duplicates merged), consists of unit vectors, and spans $W$ because each $\phi_i$ is, up to phase, in it. $W\ne0$ since $k\ge1$. For $0\ne\omega\in W$, IN-FID applied to $\omega/\|\omega\|$ gives $\max_s|\langle\omega|s\rangle|^2\ge A^{-1}k^{-C}\|\omega\|^2$; Cauchy–Schwarz bounds the numerator; each squared ratio is $\le Ak^C\|v\|^2$, hence $\xi_W(v)=N(v)^2\le Ak^C\|v\|^2$. $v=0$: $\xi_W(0)=0$. Correct.
- ($\Leftarrow$): for unit $u\in W$ take an optimal decomposition; $1=\sum_sc_s\langle u|s\rangle$, so $1\le(\sum|c_s|)\max_s|\langle s|u\rangle|$ (the sum is real and equals 1, bounded by its modulus). Hence $\max_s|\langle s|u\rangle|^2\ge1/\xi_W(u)\ge A^{-1}k^{-C}$, with $\xi_W(u)>0$ as $u\ne0$; the maximizing $s$ is a unit stabilizer state in $W$. Correct.

## Theorem 3 (deduction of S42120)

- $v\ne0$ forces $k'=\chi(v)\ge1$. S0001 allows unnormalized stabilizer terms; normalize them and absorb the norms into the $c_i$. $W=\mathrm{span}(\phi_1,\dots,\phi_{k'})$ is a stabilizer span of size $k'$ containing $v$.
- (b) at size $k'$ gives $\xi_W(v)\le Ak'^C\|v\|^2\le Ak^C\|v\|^2$, using $1\le k'\le k$ and $C\ge0$. $\xi(v)\le\xi_W(v)$ since $S(W)\subseteq\mathrm{Stab}_n$. Taking the sup over $n$ and $v$ gives $\mathcal S_{\rm opt}(k)\le Ak^C$ for every $k\ge1$. Correct.
- $C=0$: $\mathcal S_{\rm opt}(k)\le A\le Ak^{C'}$ for every $C'>0$ since $k\ge1$; so S42120 (which demands $C>0$) is answered positively with any positive degree. The parenthetical in the Statement is correct. $A\ge1$ is kept, as S42120 requires.

## Statement versus proof

Part 1 is Theorem 2; part 2 is Theorem 3 plus the $C=0$ remark. Quantifiers ($n\ge1$, $k\ge1$, every list, every $v\in W$) match S44540 and S42120. Nothing in the Statement exceeds what is proved. The "Direct form" paragraph and Theorems 4, 5 are not part of this card and were not refereed.

## Required fixes

None.

## Optional fixes

1. Setting of the proof file: say once that $\mathrm{Stab}_n$ fixes one representative per ray, or note that merging collinear terms shows the card's minimum over all unit stabilizer states in $W$ (any phase) equals the minimum over $S(W)$ and is attained.
2. Theorem 3: note that the $\phi_i$ of a rank decomposition may be taken unit (S0001 does not normalize them) and that $k'\ge1$ because $v\ne0$.
3. Part 2 of the Statement could say "for every $n\ge1$ and $k\ge1$" explicitly; the reading is unambiguous as is.

Verdict: Correct
