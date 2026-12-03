# Referee report on S44543

Fresh-context referee, 2026-12-03. Checked: the `## Statement` of S44543 against the Statements of [[S43820]] (closed list), [[S44541]] (definition of $\xi_W$ and the equivalence (1), taken as given), [[S44540]], [[S43822]], [[S0001]], and the proof in `01-in-span-fidelity.md`, section "Theorem 5" (with "Setting" and Theorem 2).

## Step-by-step check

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

## Required fixes

None.

## Optional fixes

- Proof file, Theorem 5, first bullet: "$S(W)=\{\theta\phi_i:|\theta|=1\}$" is an equality only if stabilizer states are taken with arbitrary global phase; the Setting calls $\mathrm{Stab}_n$ finite. Write "$\subseteq$" (and note $\phi_i\in S(W)$); the argument uses only that.
- Statement: say that "closed" is read with the definition of [[S43820]] also for $k=1$ (trivially closed), or require $k\ge2$.
- Optionally record step 9 (that $\rho(W)$ depends only on $W$).

Verdict: Correct
