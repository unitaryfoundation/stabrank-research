# L08 report: Constructions

Agent L08, round 39, 2026-10-31. Proofs: `L08-note.md`. Cards: `cards-L08/`, S4520-S4529, all `proved`. Nothing in `ledger/` was touched.

## Main result

**Every symmetric function has full-support rank at most $2^{\lfloor n/2\rfloor+1}$** (S4520, S4521). So $\mathrm{fs}(D^n_k)\le2^{\lfloor n/2\rfloor+1}$ for every $k$, with no $\binom nk$ factor, and $\le2^{(n+1)/2}$ for odd $n$.

The mechanism is one line. On a triple, $|y|=\pi(y)+2\theta(y)$ with $\pi$ the parity and $\theta=e_2(y)$. With $p$ triples and $m-p$ singletons on $n=m+2p$ coordinates, $|x|=|\Pi x|+2\sum_j\theta_j(x)$, where $\Pi:\mathbb F_2^n\to\mathbb F_2^m$ is linear. So the weight on $n$ bits costs $p$ quadrics plus the weight on $m$ bits, composed with a linear map. Recursing, $|x|$ is a function of $\lfloor n/2\rfloor+1$ quadrics, and any function of $r$ quadrics has at most $2^r$ terms. For odd $n$ the count $(n+1)/2$ is exact, by Chevalley-Warning.

## Consequences for the question

1. **Fact 1 of the brief is sharpened.** If $Q(n)=2^{\lceil n/2\rceil}$, then $\mathrm{fs}(D^n_k)\le Q(n)$ for odd $n$ and $\le2Q(n)$ for even $n$, at every $k$. Combined with $Q(n-k)\le\mathrm{fs}(D^n_k)$: under that hypothesis, $\mathrm{fs}(D^n_k)$ for fixed $k$ equals $Q$ up to a constant factor. The $\binom nk$ peaks give no direct-sum gain over the tower value. So $n^{2+\epsilon}$ for $D^n_k$ must, in practice, come from a better bound on $Q$. This is a comparison with the value of $Q$, not a black-box reduction. Whether $\mathrm{fs}(D^n_k)\le\mathrm{poly}(n)Q(n)$ holds unconditionally is open.
2. **An unconditional cap.** No lower bound above $2^{\lfloor n/2\rfloor+1}$ can hold for any symmetric function: MOD$_3$, majority, $(-1)^{e_{2^j}}$, $\zeta_8^{|x|}$. The conjectural law $\mathrm{fs}(f)\ge2^{\deg f/2}$ of Fact 6 is tight on MOD$_3$ up to a constant factor. The constant $C$ of S1485 must be at least 2 asymptotically.
3. **The cubic bound is not refuted.** Nothing here gives a subexponential or even sub-$2^{n/2}$ decomposition. The upper bound on $Q$ stays $2^{\lceil n/2\rceil}$.

## Exact values (hand proofs, no computer)

- $Q(1)=Q(2)=2$, $Q(3)=Q(4)=4$ (S4522). Method: two circles force two values, then the vanishing third difference mod 4 on $\mathbb F_2^3$.
- $Q(5)\ge5$ (S4523), so $Q(5)\in\{5,6,7,8\}$. Method: split by the rank $\rho$ of the linear parts mod 2. Real coefficients separate real and imaginary parts on each coset of the kernel.
- Real rank of $\delta_0$ on $\mathbb F_2^5$ is at least 6 (S4524). Method: $\pm1$ determinants and S1481.
- $\mathrm{fs}(\zeta_8^{|x|})$: $f(1)=2$, $f(2)=3$, $f(m+2p)\le2^pf(m)$ for $p\le m$, so $f(n)\le3\cdot2^{n/2-1}$ for even $n$ (S4527).

**Correction to Fact 6 of the brief.** S0425, S2162 and the log law S2107 bound $a_{\max}$, measured against the lattice of all stabilizer states in the span, and $\delta_0$ is itself such a state. Note Remark 2.6 gives an explicit example: the tower on OR-pairs has $a_{\max}(V)=0$ and depth $n$ in the phase basis. So S2107 does not imply $\mathrm{fs}(f)\ge2^{\deg f/2}$. That step needs a basis-level hypothesis, as in S1485. The coordinator should check this before relying on Fact 6.

## Barriers for natural classes

- Subgroup sieves, including $\mu_4$: $|\Gamma|\ge2^{\lceil n/2\rceil}$ (S4525). $\mathbb Z_4$ generators are strictly worse than real ones.
- Exactly $\lceil n/2\rceil$ quadrics isolating $0$: the map is onto, and all $2^r$ terms are forced (S4526).
- Weight digits: $Q(n)\le4\prod_j(1+E_j(n))$ with $E_j\ge Q(2^j)-1$, so the digit product cannot beat the tower (S4528). $E_2$ and $\mathrm{fs}(\zeta_8^{|x|})$ agree within a factor 4.
- Tensor powers: $Q(bp)\le2^p\mathrm{fs}(g_b^{\otimes p})$ (S4529). Beating the tower needs rate below $1/2$ per $CCZ$ copy.

## What failed

- **Beating $2^{\lceil n/2\rceil}$.** No construction. A single instance of $Q(5)\le5$, $Q(6)\le7$, $Q(7)\le11$ or $Q(8)\le15$ would do it, by tensor powers. Any improvement needs a spectrum that is not a subgroup and spans more than $\lceil n/2\rceil$ dimensions.
- **$Q(5)\ge6$.** The $\rho$-splitting breaks at $s=5$: on $K$ the five phases may be dependent, since $Q(4)=4$, so $c$ need not be real, and at $\rho=3$ the kernel has dimension only 2.
- **Real $s=6$, $n=5$.** The determinant count allows $c_j=m_j/8$, $|m_j|\le3$. All-plus patterns $(2,2,1,1,1,1)$ and $(3,1,1,1,1,1)$ die by hand; signed patterns were not finished.
- **Black-box comparison of $\mathrm{fs}(D^n_k)$ with $Q$.** The translate formula gives Fourier transforms of $\phi_j\mathbf 1_{\Lambda_k}$, with no saving unless $B_j$ has low rank.

## Most promising next step

Settle real $n=5$: decide whether $\mathrm{fs}_{\mathbb R}(\delta_0)$ on $\mathbb F_2^5$ is 6, 7 or 8, starting from the integer system $Aw=\epsilon(0)$, $A=4G$ with $G$ the Gram matrix, $|w_j|\le3$, $w\cdot\epsilon(0)=8$ at $s=6$. A 6 or 7 would be the first decomposition off the tower pattern, and would show the odd-$n$ tower is not optimal. An 8 would be the first exact value where the determinant count alone does not suffice. The same system at $n=6$, $s=7$ decides whether real phases can beat the exponent $1/2$ at the first possible place.
