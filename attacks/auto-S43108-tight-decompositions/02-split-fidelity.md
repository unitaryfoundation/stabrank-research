# Split-fidelity bound and where tight lists bite (run 135; notes)

Notation: $\Psi_2$ as in [[S41400]], $F(u)$ the stabilizer fidelity of a unit vector $u$. For stabilizer states $s,s'$, $d(s,s')=n-\dim(L(s)\cap L(s'))$, and $|\langle s|s'\rangle|\in\{0,2^{-d/2}\}$.

## What is already in the ledger

- **Coset splitting** (S41400(3)). Take any stabilizer code $\mathcal C$ of dimension $2^N$, with syndrome cosets $\mathcal C_\alpha$, $w_\alpha=\|P_{\mathcal C_\alpha}f\|^2$ and $f_\alpha=P_{\mathcal C_\alpha}f/\sqrt{w_\alpha}$. Then $\Psi_2(f)\ge\sum_\alpha w_\alpha^4\Psi_2(f_\alpha)$, and $\Psi_2\ge2^{-N}$ inside a code.
- **Fidelity floor** (S41400(4)). $\Psi_2(u)\ge F(u)^4$.
- **Qubit reduction** (S41400(5)). $m(s)=\lfloor2(s-1)\log_2(2s)\rfloor$ qubits suffice, at a loss of $(2s)^{-4}$. Lemma B of the README therefore gives nothing new on qubits. A tight list fits in $(k-1)(a^*+1)=O(k\log k)$ qubits, which is the same order.

## Split-fidelity bound (immediate from the two)

For every code $\mathcal C$:
$$\Psi_2(f)\ \ge\ \sum_\alpha w_\alpha^4\,\max\big(F(f_\alpha)^4,\ 2^{-N}\big)\ \ge\ m_{\mathcal C}(f)^{-3}\,\min_\alpha\max\big(F(f_\alpha)^4,2^{-N}\big),$$
where $m_{\mathcal C}(f)$ is the number of cosets that $f$ meets. The second step is the power mean.

*Coset-counting form.* Let $f=\sum_ic_is_i$ and let $G$ be the unsigned stabilizer group of $\mathcal C$, of dimension $n-N$. Then $s_i$ meets $2^{t_i}$ cosets, with $t_i=\dim G-\dim(G\cap L(s_i))$. So
$$\Psi_2(f)\ \ge\ 2^{-N}\Big(\sum_i2^{t_i}\Big)^{-3}.$$
SRE_5 therefore holds for $f$ unless every isotropic $G$ has *coset cost* $N+3\log_2\sum_i2^{t_i(G)}>5\log_2k+O(1)$.

## Test cases

1. *Far lists* (pairwise $d\ge D$). The coset cost is about $\min(n,3D)$, which is large. Yet $\Psi_2\approx k^{-3}$ ([[S44140]]). So the coset form alone fails; [[S46861]] handles this case.
2. *Chains* $s_i=|{+}^i0^{k-i}\rangle$, all bipartitions of pairing rank 1. Every window code costs $\Theta(k)$, so coset counting fails. But $d(s_i,s_j)=|i-j|$, so the Gram matrix is dominated entrywise by the Toeplitz matrix $T_{ij}=2^{-|i-j|/2}$.
   - For *these* states the overlaps are positive reals, so $G=T$ exactly, with $\lambda_{\min}(T)\ge\frac{1-r}{1+r}=0.1716$ ($r=2^{-1/2}$; the Toeplitz symbol is the Poisson kernel).
   - The list witness ($F\ge\lambda_{\min}(G)/k$, [[S43106]] notes; [[S43742]]) gives $\Psi_2\ge(0.17/k)^4$: degree 4.
   - With arbitrary signs on the terms, Gershgorin needs $\sum_{m\ne0}2^{-c|m|/2}<1$. That holds only when $d(s_i,s_j)\ge c|i-j|$ with $c\ge4$ ($r=\frac14$: $\lambda_{\min}\ge\frac13$). These geodesic chains are the setting of [[S45300]] and [[S45301]].
3. *Clusters.* Many terms inside one code of dimension $2^R$, $R=O(\log k)$. The coset form gives $2^{-R}$ directly, which is fine when $R\le5\log_2k$.

## Where a counterexample must live

Combining [[S46861]] (no far bipartition), case 3 (no single small code holding most of the weight) and the list witness (Gram not polynomially conditioned) leaves:

> a tight list that is ill-conditioned at every scale, whose weight sits on $\gg k^{5/3}$ cosets of every code of dimension $\le k^5$.

The obvious candidates are dense clusters of close terms, glued tightly to one another. Example: $|0\rangle,|{+}\rangle,|{+i}\rangle$ on each qubit of a block, with blocks chained.

## Next (method step 2, refined)

- Prove a *two-scale split*. Choose $\mathcal C$ as the hull of a maximal cluster at radius $R=c\log_2k$. Cosets then hold few cluster pieces, each piece is a cluster sum handled by the code floor, and pieces in different cosets are separated by the code. Bound $m_{\mathcal C}(f)$ by the number of clusters times $2^{t}$.
- The risk is the stall recorded on [[S43742]] and [[S46501]]: radii grow geometrically across scales. Here only *one* split is needed, because the power-mean loss $m^{-3}$ is paid once. That is the point to check.
