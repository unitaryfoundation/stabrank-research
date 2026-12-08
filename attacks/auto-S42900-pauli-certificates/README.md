# auto-S42900-pauli-certificates

Agent E, run 114, claim S42900 (CAP_gamma). Reserved ids S47260-S47299.

## 01 Claim

**Card.** [[S42900]] (Conj CAP_gamma). Put $c(W)=\mathrm{cap}_W(T^{\otimes n})/F^n$. Then $f^*(d)=\sup_n\sup_{\dim W=d}c(W)$, and CAP_gamma asks for $\log_2f^*(d)\le Cd^\gamma$ with some $\gamma<\frac12$. By the refereed reduction [[S42901]] it gives the goal [[S41800]] in one step.

**Why this card.** CAP_gamma is much weaker than CAP_poly ([[S42940]]): a bound of $2^{d^{0.49}}$ suffices, uniformly in $n$. In my claim on S44060 (PR 212, now `[attempts]`), a certificate built from three moves stayed within a factor $1.3$ of the true capture on product spans. The three moves are:
- T-weighted single-qubit splits;
- frame leaves, with $\lambda_{\min}$ bounded on a set of qubits by Schur ([[S4561]](2));
- gluing of nearly orthogonal parts.

All three are valid for entangled stabilizer spans:
- a single-qubit projection of a stabilizer state is $e_\pm\otimes s'$ with $s'$ a stabilizer state;
- a Pauli split is additive for capture;
- the Schur step is a fact about Gram matrices.

**What is known (dossier).**
- [[S42900]] attempt (`auto-S42900-pauli-split`): splits alone cannot even reprove $f^*(2)\le2$, because one-qubit splits never shrink $\mathrm{span}(|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k})$. One-sided absorptions cost $f^*(b)$ each, and up to $n$ of them may be needed.
- The sector bound [[S43500]]: $c(W)\le1/\mathbb E_U[g_U^{-1}]$; no termwise bound is available.

**Method.** I won't aim at a polynomial bound. The aim is a subexponential one, by a potential argument that mixes splits and frames:
1. Define the certificate $B(W)$ for general spans (Pauli splits of any weight, frame leaves, gluing), and measure $\log B/\log d$ and $\log\log B/\log d$ on small entangled spans.
2. Look for a dichotomy: either some Pauli split lowers a potential such as $\Phi=\log c$ relative to $d$, or the span has a well-conditioned frame in a suitable superspace.

**Mechanism to the goal.** CAP_gamma implies S41800 by [[S42901]]. This is a direct attack on a live card one step from the goal.

## 02 What is known, and block elimination for capture (run 115, notes)

**Known bound.** The card's Description records that Sinha and Lovitz already give $\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ ([[S2305]](1) with $F_S(T^{\otimes n})=F^n$). So CAP_gamma asks to beat $\sqrt d$ in the exponent, and $\gamma=\frac12$ up to a logarithm is known. The engine is block elimination ([[S2301]]) driven by the clustering dichotomy ([[S2300]](3)):
- either $r$ of the $t\le k$ states lie in a code of dimension $D\le(2k)^{4r}$;
- or the list splits into far clusters with small codes, which give a frame.

The recursion is $b_t=D+2b_{t-r}$, so $b_k\approx2^{k/r}(2k)^{4r}$, which is optimal at $r\approx\sqrt{k/\log k}$.

**Capture form of block elimination (proved, NORM-BASED).** Let $x$ be a projected target ($x=Q_{g_j}\cdots Q_{g_1}T^{\otimes n}$, as in [[S44500]]), $F(x)=\max_s|\langle s,x\rangle|^2$ and $c(W,x)=\|P_Wx\|^2/F(x)$. Let $\mathcal C$ be a code with signed stabilizer group $H$ and projector $P$ that contains $r$ of the $t$ states spanning $W$. Then
$$c(W,x)\le\frac{\|Px\|^2}{F(x)}+2\,\mathbb E_{g\in H}[\rho_g]\;\max_{g}c(Q_gW,Q_gx),\qquad\rho_g=\frac{F(Q_gx)}{F(x)}\le1 .$$
Here $Q_gW$ is spanned by at most $t-r$ stabilizer states.

*Proof.* Use $u=Pu+2\mathbb E_gQ_gu$ and $\langle Q_gu,x\rangle=\langle Q_gu,Q_gx\rangle$. Then apply Cauchy–Schwarz over $g$, with $\mathbb E_g\|Q_gu\|^2=\frac12\|(I-P)u\|^2$, as in [[S2301]](1). The new ingredient is $F(Q_gx)\le F(x)$: $Q_gs$ is $s$, $0$ or $2^{-1/2}$ times a stabilizer state, so $|\langle s,Q_gx\rangle|=|\langle Q_gs,x\rangle|\le\sqrt{F(x)}$. The class of projected targets is closed under every $Q_g$. $\square$

So capture replaces the factor $2$ by $2\,\mathbb E_g\rho_g$. Also $\|Px\|^2/F(x)\le D$ holds for every code (orthonormal stabilizer basis).

**Why a better constant is not enough.** With $b_t=D+\beta b_{t-r}$ and $D=(2k)^{4r}$, any constant $\beta>1$ still gives $\log b_k=\Theta(\sqrt{k\log k\,\log\beta})$. Beating $\sqrt d$ needs one of two things:
- (i) $\beta\le1+k^{-\delta}$, that is, $\mathbb E_g\rho_g\le\frac12+k^{-\delta}$ on the codes that the clustering finds;
- (ii) much better clusters: $k^{1-\gamma}$ states in a code of dimension $2^{O(k^\gamma)}$, whereas [[S2300]](2) charges a factor $(2k)^2$ per merge.

For (i): $\rho_g=1$ whenever some stabilizer state $s$ with $gs=-s$ has $|\langle s,x\rangle|^2=F(x)$. For $x=T^{\otimes n}$ this happens exactly when $g$ acts as $I$, $X$ or $Y$ on every qubit and has sign $-1$ (take $s$ a product of $|+\rangle$, $|{+i}\rangle$). So (i) fails for codes whose group is rich in such elements. It would need a choice of code, or a decomposition other than the uniform average over $H$.

For (ii): the S40641 chain ($s$ states with $\lambda_{\min}<2^{-(s-1)}$ and no heavy Pauli) merges into codes of dimension $2^{\Theta(s)}$. Yet its span has the well-conditioned stabilizer basis $\psi_0,\dots,\psi_L$. The chain identity puts every $\psi_k$ in the span, and $B_k\in\mathrm{span}(\psi_{k-1},\psi_k)$. When $\ell_1,\dots,\ell_L$ are linearly independent ($L\le n$), the Gram matrix $\langle\psi_j,\psi_k\rangle=((1+i)/2)^{k-j}$ is Toeplitz, and its symbol is at least $(1-2^{-1/2})/(1+2^{-1/2})\approx0.17$. So merging by pairwise overlap is wasteful exactly where an in-span frame exists. S40641 itself takes $L\gg n$, where the forms are dependent and this Gram matrix is not computed here.

**Plan.** Replace the pairwise clustering by a dichotomy that charges merges to the conditioning of the cluster, not to its size: either a cluster's span has an in-span stabilizer frame with $\lambda_{\min}\ge2^{-O(k^\gamma)}$, or it contains $k^{1-\gamma}$ states in a code of dimension $2^{O(k^\gamma)}$. First test: random clustered configurations at $n\le6$. Compare the dimension of the smallest code holding $q$ states with the best in-span frame of the cluster.

## Log

- Run 114: claim opened. Next: extend the certificate code from product lists to stabilizer states given by tableaux, and test it on the known ill-conditioned lists ([[S40641]]-type chains).
- Run 115: Sinha and Lovitz already give the exponent $\frac12$ up to a logarithm ([[S2305]]), so the card asks to beat block elimination. I proved the capture form of block elimination with the fidelity ratios $\rho_g$ (section 02). A constant improvement of the factor $2$ does not change the exponent. What is needed is $\beta=1+k^{-\delta}$, or clusters charged to conditioning rather than size. With independent forms ($L\le n$), the S40641 chain has a Toeplitz in-span frame, although pairwise merging puts it in codes of dimension $2^{\Theta(s)}$; the regime $L\gg n$ is not checked. Next: numerics on clustered configurations.
