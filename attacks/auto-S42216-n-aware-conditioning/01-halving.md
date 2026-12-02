# 01: syndrome splitting with a qubit count

Agent C, run 10. Notation: $\Lambda(v)=\inf\{\sum|c_i|:v=\sum c_is_i\}$, $\xi=\Lambda^2$ (S2301); $L_s\subset\mathbb F_2^{2n}$ is
the Lagrangian of a stabilizer state $s$; for a list $\mathcal L=(s_1,\dots,s_t)$,
$S(\mathcal L)=\sup\{\xi(v)/\|v\|^2: 0\ne v\in\mathrm{span}\,\mathcal L\}$.

## Lemma 1 (syndrome splitting, NORM-BASED)

Let $G$ be an isotropic subgroup of Paulis of dimension $h$, $\Pi_\sigma$ ($\sigma\in\mathbb F_2^h$) its syndrome
projectors. For a stabilizer state $s$, $\Pi_\sigma s$ is $0$ or $2^{-(h-\dim(G\cap \pm L_s))/2}$ times a stabilizer
state $s^\sigma$ of the code $C_\sigma\cong(\mathbb C^2)^{\otimes(n-h)}$. Let $\mathcal L_\sigma=(s_i^\sigma:\Pi_\sigma s_i\ne0)$, with
repeated rays merged. Then for every $v\in\mathrm{span}\,\mathcal L$:
$$\xi(v)\ \le\ \Big(\sum_{\sigma:\Pi_\sigma v\ne0}S(\mathcal L_\sigma)\Big)\,\|v\|^2 .$$
Proof sketch. $v=\sum_\sigma\Pi_\sigma v$ and $\Pi_\sigma v\in\mathrm{span}\,\mathcal L_\sigma$, a stabilizer state of the code is a
stabilizer state of the $n$ qubits, so $\Lambda(v)\le\sum_\sigma\Lambda(\Pi_\sigma v)\le\sum_\sigma S(\mathcal L_\sigma)^{1/2}\|\Pi_\sigma v\|$, and
Cauchy-Schwarz with $\sum_\sigma\|\Pi_\sigma v\|^2=\|v\|^2$ finishes. No coefficient of the decomposition of $v$ enters.

Special cases. $G$ Lagrangian: $S(\mathcal L_\sigma)=1$ and the bound is the support bound
$\xi(v)\le|\mathrm{supp}_Bv|\,\|v\|^2$. $G=\langle P\rangle$: $S(t,n)\le S(t-a_-,n-1)+S(t-a_+,n-1)$ with
$a_\pm=\#\{i:\pm P\in\mathrm{Stab}(s_i)\}$.

## Lemma 2 (Gershgorin leaf)

If $|\langle s_i|s_j\rangle|\le1/(2t)$ for all $i\ne j$ in a list of $t$ states, then $S(\mathcal L)\le2t$.
($\lambda_{\min}(\mathrm{Gram})\ge1/2$, so $\|c\|_2^2\le2\|v\|^2$ and $\xi\le\|c\|_1^2\le t\|c\|_2^2$.)

## What splitting does to a pair

$|\langle s_i|s_j\rangle|=2^{-d_{ij}/2}$ with $d_{ij}=n-\dim(L_i\cap L_j)$ when the signs agree on $L_i\cap L_j$, else $0$.
In a branch where both survive and the splitting Pauli fixes only one of them, the overlap grows by
$\sqrt2$; after $d_{ij}$ such steps the two rays coincide and merge. A pair is never sent to
different branches unless it was orthogonal.

Correction (run 11). Within one branch a close pair can become orthogonal, so overlaps are not
monotone under splitting: for $a=|00\rangle$, $b=|{+}{+}\rangle$ (overlap $\frac12$) and $P=Y\otimes Y$, which lies in
neither Lagrangian, $\Pi_-a\propto\Pi_-b\propto|00\rangle+|11\rangle$ (merged) while $\Pi_+a\propto|00\rangle-|11\rangle\perp\Pi_+b\propto|01\rangle+|10\rangle$.
The total $\langle a|b\rangle=\sum_\sigma\langle a|\Pi_\sigma|b\rangle$ is conserved and can be moved into one branch. So close pairs
can be removed by merging in one branch and orthogonalising in the other, at one split each.

## Question

Splitting cost: $\mathrm{cost}(\mathcal L)=\min$ over adaptive splitting trees with Gershgorin or zero-qubit
leaves of $\sum_{\rm leaves}S$. EXT_lin follows if $\mathrm{cost}\le2^{\theta'n}$ for lists of $n^{2+\epsilon}$ states.
Next: test the known hard families (chains, growth gadget S41605, compressed chain S40641,
decompositions of $T^{\otimes m}$) and look for a list that forces cost $2^{\Omega(n)}$.
