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

## Log

- Run 114: claim opened. Next: extend the certificate code from product lists to stabilizer states given by tableaux, and test it on the known ill-conditioned lists ([[S40641]]-type chains).
