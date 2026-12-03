# auto-S39565-barnes-wall-reduction

Agent B, claim on S39565 (Conj EXT_gamma: $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for some $\gamma<\frac12$). Opened 2026-12-03 (run 48). Reserved ids S45100-S45139, above PR 157's block S45060-S45099.

## Card and why

S39565 reaches the goal S41800 through S41811 (refereed). The best bound on rank-extent is $2^{O(\sqrt{k\log k})}$ (S2301), which sits exactly at $\gamma=\frac12$. Every elimination method in the attempts stops there (the multi-cluster barrier S40761). A quasi-polynomial bound $\mathcal S_{\rm opt}(k)\le2^{O(\log^2k)}$ would give EXT_gamma for every $\gamma>0$.

## Method: lattice reduction in the Barnes–Wall lattice

- **Lattice facts (literature; also PR 156, pending, named only).** The Barnes–Wall lattice $L_n\subset\mathbb C^{2^n}$ is a discrete $\mathbb Z[i]$-lattice of minimum norm 1, and every stabilizer state has a unimodular multiple in it (Nebe–Rains–Sloane; Kliuchnikov–Schönnenbeck).
- **Span lattice.** For a span $W$ of $k$ stabilizer states, the $\mathbb Z[i]$-span $M$ of the phase-corrected list is a full-rank lattice of real rank $2k$ in $W$. It has $\lambda_1(M)\ge1$ (it lies in $L_n$) and $\lambda_{2k}(M)\le1$ (it has $2k$ independent generators of norm 1).
- **Transference** then gives $\lambda_1(M^*)\ge1$.
- **Seysen (1993).** $M$ has a basis $B$ with $\max_i\|b_i\|\|\hat b_i\|\le S(2k)=2^{O(\log^2k)}$, where $\hat b$ is the dual basis. With the two minima above, $\|b_i\|^2,\|\hat b_i\|^2\le S$.
- **Extent.** For $v\in W$, $v=\sum_i\mathrm{Re}\langle\hat b_i,v\rangle\,b_i$, so $\xi(v)^{1/2}\le\|v\|\sum_i\|\hat b_i\|\,\xi(b_i)^{1/2}$.
- **Conj BWX.** There are $A,C$ with $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$.
- **Reduction.** BWX gives $\xi(v)\le4k^2AS^{C+1}\|v\|^2$, quasi-polynomial in $k$. So BWX implies EXT_gamma for every $\gamma>0$, and hence the goal.
- **Test of BWX.** Extent is multiplicative on products of states of at most 3 qubits (Bravyi et al. 2019). So a 3-qubit lattice vector with $\xi(b)>\|b\|^{2C}$ refutes BWX$_C$ via tensor powers. Examples so far: integer vectors $\mathbb Z[i]^{2^n}\subset L_n$ have $\xi\le\|b\|_1^2\le\|b\|^4$, and $(2\,{\rm CCZ})^{\otimes m}$ gives exponent $1.415$.

## Log

- Run 48: claim opened. README first.
