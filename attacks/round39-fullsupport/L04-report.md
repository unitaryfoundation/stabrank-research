# L04 report: direct sum and symmetry for layers

Line L04, ids S4480-S4489. Proofs: `L04-note.md`. Cards: `cards-L04/`, ten files, all `status: proved`.

## Bottom line

No direct-sum lower bound. The gain from $\binom nk$ peaks is capped, and in the regime $Q(n)\approx2^{n/2}$ it is a constant for fixed $k$. The new fact is an upper bound with no $\binom nk$ loss: every symmetric function on $\mathbb F_2^n$ has real full-support rank at most about $2^{n/2}$, so
$$\mathrm{fs}(D^n_k)\le2^{\lceil n/2\rceil}\quad\text{for all }n,k,\ \text{except }n,k\text{ both even, where it is }3\cdot2^{n/2-1}.$$
This is the same as the best known upper bound on $Q(n)$ up to the factor $\frac32$. It is a comparison with that upper bound, not with $Q(n)$. The bound $n^{O(1)}Q(n)$ with exponent independent of $k$ remains open.

## What I proved

1. **S4480, three-bit splitting.** With $y=a\oplus b\oplus c$, $q=e_2(a,b,c)$ one has $a+b+c=y+2q$, a carry-save adder. Then
$\mathbf 1^n_w=\frac12\Omega_+(\mathbf 1^{n-2}_w+\mathbf 1^{n-2}_{w-2})+\frac12\Omega_-(\mathbf 1^{n-2}_w-\mathbf 1^{n-2}_{w-2})$, where $\Omega_+g=g(y,z)$, $\Omega_-g=(-1)^qg(y,z)$ map phases to phases. So $S_{\mathrm{fs}}(n)\le2S_{\mathrm{fs}}(n-2)$, and $S_{\mathrm{fs}}(3a+m)\le2^aS_{\mathrm{fs}}(a+m)$. This is the full-support analogue of S0330.

2. **S4481.** $S_{\mathrm{fs}}(n)\le2^{(n+1)/2}$ for $n$ odd, $\le3\cdot2^{n/2-1}$ for $n$ even, with real phases, for all symmetric functions at once. Odd layers fit in $2^{\lceil n/2\rceil}$. Exact: $S_{\mathrm{fs}}=2,3,4,6$ for $n=1,2,3,4$, and $S_{\mathrm{fs}}(n)\ge n+2$ for $n\ge4$. As in S0335, $S_{\mathrm{fs}}(n)$ is the fs rank of a generic product state.

3. **S4482.** Trade-off $\mathrm{fs}(D^n_k)\le2^aQ(n-2a)\sum_j\binom{n-2a}{k-2j}$, from $\binom nkQ(n)$ at $a=0$ to S4481 at the other end.

4. **S4483.** $\mathrm{fs}(f)\le\sum_iQ(\mathrm{codim}A_i)\le\chi(f)Q(n)$ for stabilizer decompositions. So $\chi(f)\ge\mathrm{fs}(f)/Q(n)$. Exponents: $c_Q\le c_{\mathrm{fs}}\le\min(\frac12,c_Q+c_{\mathrm{sym}})$. Black-box reductions to $\delta_0$ are exactly stabilizer decompositions.

5. **S4484, the barrier.** If $\mathrm{fs}(D^n_k)\ge gQ(n)$ then $\chi(D^n_k)\ge g$ and $Q(n)\le\frac32\cdot2^{\lceil n/2\rceil}/g$. If $\mathrm{fs}(D^n_k)\ge gQ(n-k)$ then $Q(n-k)\le\frac32\cdot2^{\lceil n/2\rceil}/g$. So a multiplicative direct sum is at least as strong as the goal on $\chi$, and for $g>\frac32$ it builds a new decomposition of $\delta_0$. If $Q(m)\ge c\,2^{m/2}$, as S2107 would give, the gain over pinning is $O(2^{k/2}/c)$. Conditionally on that, at $n=2^h-1$ every layer has degree $n$ and $\mathrm{fs}$ within a factor $\sqrt2$ of $2^{n/2}$ (note, Section 2).

6. **S4485.** $Q=2,2,4,4$ for $n=1..4$, by hand, and $\mathrm{fs}(D^4_1)=4$.

7. **S4486.** By Odlyzko and counting, all but a $2^{-\binom nk/2}$ fraction of subsets of $\Lambda_k$ have $\mathrm{fs}>\binom nk/(2L_n)$, $L_n=1+2n+\binom n2$. This is about $n^3/120$ at $k=5$. So unstructured peak sets do add. But a random half of the middle layer costs $2^n/\mathrm{poly}(n)$ while the full layer costs $\frac32\cdot2^{n/2}$. Peak count is not the mechanism.

8. **S4487.** $\sum_j2^{\mathrm{rk}\bar A_j}\ge|\mathrm{supp}\hat f|$ for any decomposition. A decomposition of $\delta_0$ has a term of rank at least $n-\log_2s$. So for polynomial $s$ the loss in translating cannot be removed by low rank of all terms.

9. **S4488.** If every term has a twin set of co-size at most $a$ then $a\ge\lfloor(n-(k\bmod4))/4\rfloor$, tight at $k=0$. This is the mod 4 wall for full-support states. L05 has the orbit count.

10. **S4489.** $S_{\mathrm{fs}}(3m)\le\mathcal L(m)S_{\mathrm{fs}}(m)$, with $\mathcal L(m)$ the rank of the carry-weight functions $\mathbf 1[|q|=j]$, and $\max(Q(2m),S_{\mathrm{fs}}(m))\le\mathcal L(m)\le2^m$. The set $\{q=0\}$ is the graph of $u\odot v$. If $\mathcal L(m)\le2^{o(m)}Q(2m)$ then $c_{\mathrm{fs}}=c_Q$.

## What failed, and where

- **Additive recursion.** $\mathrm{fs}(D^n_k)\ge\mathrm{fs}(D^{n-1}_k)+g$ fails at $(4,0)$, since $Q(4)=Q(3)$. The version with $k-1$ fails at $(2,1)$ and $(4,1)$, since $\mathrm{fs}(D^4_1)=Q(3)=4$. At $(2m,1)$ a positive gain would give $Q(2m-1)\le2^m-g$, a new construction. Tight configuration: the splitting decomposition of $\mathbf 1^{2m}_1$, with $2^m$ terms.
- **Odlyzko.** It gives counting bounds only for families. $\mathrm{Sym}_n$ holds $2^{n+1}$ Boolean vectors, restrictions of a layer are at most $\min(|T|,k)+2$ functions, and products with Boolean functions from an $r$-dimensional space give $rs\ge r$. Nothing for the full layer.
- **Swap and singlet relations.** On $x_a\ne x_b$ a swap twists a phase by a scalar and a character, as the brief says. But the singlet relation is exactly the difference of the two pinned identities, so it adds nothing to them. It holds in every decomposition of S4481.
- **Symmetrisation.** The identity $f=\sum c_j\bar\phi_j$ is capped at $n+1$ terms for every symmetric $f$ (note, Section 9).
- **Symmetric phases see $|x|$ mod 4.** This gives S4488, a structural statement, and $S_{\mathrm{fs}}(n)\ge n+2$. A single phase with no twins passes it, so no bound on $s$ follows.
- **A bound $n^{O(1)}Q(n)$ with exponent independent of $k$.** Not obtained. Black-box use of a decomposition of $\delta_0$ cannot do better than a stabilizer decomposition, so the exponent is that of $\chi(D^n_k)$, conjecturally $k$ for small $k$ (S0351). Tight configuration at $k=1$: $\lfloor n/2\rfloor$ lines, each priced $Q(n-1)$, and S0030 says at least $\lceil n/2\rceil$ summands are needed. The splitting in S4482 gains only when $Q(n)\ge2^{n/2}/\mathrm{poly}(n)$.
- **What is still possible.** If $Q$ is polynomial, a polynomial gain over $Q(n)$ below $\chi(D^n_k)$ is not excluded. The barrier S4484 bites only for $g$ near $\chi(D^n_k)$ or when $Q$ is near $2^{n/2}$. So a cubic bound at $k=3$ by direct sum is not refuted. I just have no mechanism: the only thing a direct-sum proof can use is simultaneity, one list of phases and coefficients restricting to decompositions of $\delta$ on all subcubes $\{x_S=1\}$, and every test I tried reduces that to the single pinned identities.

## Most promising next step

Decide how $\mathcal L(m)$, or first $R(m)=\mathrm{fs}(\mathbf 1_{\{c=u\odot v\}})$, compares with $Q(2m)$. $R(1)=2$, $R(2)=4$ agree with $Q(2)$, $Q(4)$. The first open cases are $R(3)$ against $Q(6)$, and $\mathrm{fs}(\mathrm{DISJ}_m)$ against $Q(m)$ and $Q(2m)$. A proof of $\mathcal L(m)\le2^{o(m)}Q(2m)$ settles $c_{\mathrm{fs}}=c_Q$ and closes direct sum at the level of exponents. A separation $R(m)\gg Q(2m)$ would be the first true direct-sum phenomenon for a structured peak set, and would say what a proof for layers must exploit. L08 could test small cases.
