# 03 Code projection: an n-independent floor from small stabilizer codes

Setting: $\phi_1,\dots,\phi_k$ are linearly independent unit stabilizer states on $n$ qubits, with Gram matrix $G$. $Q\subseteq\mathbb F_2^{2n}$ is an isotropic subspace of dimension $n-s$, and $P_1,\dots,P_{n-s}$ are Hermitian Pauli operators over a basis of $Q$. For $\sigma\in\{\pm1\}^{n-s}$ put $\Pi_\sigma=\prod_j\frac{1+\sigma_jP_j}2$. These are $2^{n-s}$ orthogonal projectors of rank $2^s$ (the syndrome spaces of the code), and $\sum_\sigma\Pi_\sigma=I$.

Call $Q$ **separating** for the list if, for every $\sigma$, the nonzero vectors among $\Pi_\sigma\phi_1,\dots,\Pi_\sigma\phi_k$ are linearly independent.

**Lemma B.** If $Q$ is separating with $s$ logical qubits, then $\lambda_{\min}(G)\ge e^{-1}2^{-ks}$.

*Proof.*
- **Projected states.** For one Pauli $P$, $\frac{1\pm P}2\phi$ is $0$, $\phi$, or $2^{-1/2}$ times a stabilizer state that is a $\pm1$ eigenvector of $P$. Iterating over $j$, each nonzero $\Pi_\sigma\phi_i$ equals $\|\Pi_\sigma\phi_i\|\,\phi_i^\sigma$ for a unit stabilizer state $\phi_i^\sigma$ in the range of $\Pi_\sigma$. Each $\sigma_jP_j$ fixes $\phi_i^\sigma$ with eigenvalue $+1$, and a Pauli with eigenvalue $+1$ on a stabilizer state lies in its stabilizer group (otherwise it anticommutes with some stabilizer and has expectation $0$). So the stabilizer group of $\phi_i^\sigma$ contains $\sigma_jP_j$ for all $j$, and its Lagrangian contains $Q$.
- **Local floor.** Fix $\sigma$ and a Lagrangian $L_0\supseteq Q$. For each $i$ in the support $S_\sigma=\{i:\Pi_\sigma\phi_i\ne0\}$, $D(L_0,L(\phi_i^\sigma))\le n-\dim Q=s$. The list $(\phi_i^\sigma)_{i\in S_\sigma}$ is linearly independent because $Q$ is separating. Lemma A (`02-frame-floor.md`) gives $\hat\lambda_\sigma:=\lambda_{\min}\big(\langle\phi_i^\sigma|\phi_j^\sigma\rangle\big)_{i,j\in S_\sigma}\ge e^{-1}2^{-|S_\sigma|s}$.
- **Sum over syndromes.** For $c\in\mathbb C^k$, $\|\sum_ic_i\phi_i\|^2=\sum_\sigma\|\sum_{i\in S_\sigma}c_i\|\Pi_\sigma\phi_i\|\,\phi^\sigma_i\|^2\ge\sum_\sigma\hat\lambda_\sigma\sum_{i\in S_\sigma}|c_i|^2\|\Pi_\sigma\phi_i\|^2$.
- Since $\sum_\sigma\|\Pi_\sigma\phi_i\|^2=1$, this is at least $\min_{\sigma:S_\sigma\ne\emptyset}\hat\lambda_\sigma\,\|c\|^2\ge e^{-1}2^{-ks}\|c\|^2$. Syndromes with $S_\sigma=\emptyset$ contribute nothing and are left out of the minimum. $\square$

**Remarks.**
- $Q=0$ is always separating, with $s=n$. Then Lemma B is Lemma A with $L_0$ arbitrary, giving $2^{-kn}$, which depends on $n$.
- **Monotone.** A subspace of a separating $Q$ is separating. Removing generators merges syndromes into direct sums of old syndrome spaces. A combination vanishing on the merged space vanishes on each old one, so its coefficients vanish on every old support.
- **Necessary size.** $s\ge\log_2\max_\sigma|S_\sigma|$.
- **Examples.**
  - $(|0^n\rangle,|{+}^n\rangle)$: $Q=\langle Z_iZ_{i+1}\rangle$, $s=1$.
  - $|{+}^n\rangle$ against a graph state $(-1)^{q(x)}$: a $Z$-type $Q$ needs $s\ge2$ (restriction to cosets of $U$, $\dim U=s$; $s=1$ fails because $D_uq$ has zeros).
  - Star words $|0^n\rangle$ and $|0\cdots{+}_i\cdots0\rangle$: no $Z$-type $Q$ with $s<n=k-1$ is separating, because $\delta_0$ and the restriction of the $i$th word become parallel on the coset of $0$ unless $e_i\in U$. Other $Q$ are not excluded.

**Conjecture CODE.** There are constants $A,C$ such that every linearly independent list of $k$ unit stabilizer states, on any number of qubits, has a separating $Q$ with $s\le Ak^C$. A strong form is $s\le k-1$.

**Consequence (Lemma B).** CODE gives $\lambda_{\min}\ge e^{-1}2^{-Ak^{C+1}}$ for every independent list, independent of $n$. With $s\le k-1$ this is $e^{-1}2^{-k(k-1)}$. Compare S44580's $1/(2^k-1)$ and S44621's doubly exponential floor.

**Status.** Lemma B is proved here. CODE is open; `code_test.py` probes it on random 4-qubit lists.
