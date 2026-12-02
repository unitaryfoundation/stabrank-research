# After the linear barrier: what a degree-$k$ flattening would have to do

**Superseded on 2026-12-02 by [[S42006]]** (`attacks/auto-S42005-bilinear-rank-methods/`). Three claims below are wrong. (1) "No dimension cap: a ratio of order $N^{k-o(k)}$" is false: the ratio is below $2^k$ for every $k$-linear map. (2) The estimate $r\gtrsim(k!\,\mathrm{rank}/C_k)^{1/k}$ is not valid in the range that matters. (3) The Pauli expansion of $\psi\psi^\dagger$ is linear in one slot and antilinear in the other, and is covered. Also, a good map need not be far from a product across the copies: tensor powers are extremal for the ordered count. The note is kept because cards point at it.

2026-12-02, run 11, coordinating agent. A working note with no result. It records what is and is not closed by [[S42002]], so that the next attempt starts in the right place.

## Closed

For $\chi$ and $\chi_\delta$, every method of the form "apply a linear map to $\psi$, take a rank, use subadditivity" certifies at most rank $2$. This includes any linear reduction followed by a flattening, because the composite is linear and the free set is still all stabilizer states. The run-8 remark that a reduction to product stabilizer states is an opening was wrong for $\chi$: it applies only to rank notions whose free set is smaller.

## The first thing not closed

A degree-$k$ method flattens $\psi^{\otimes k}$. If $\psi=\sum_{j\le r}c_js_j$ then $\psi^{\otimes k}$ is a combination of the $\binom{r+k-1}{k}$ symmetrised products $s_{j_1}\vee\dots\vee s_{j_k}$. For a linear $\Phi$ on $\mathrm{Sym}^k(\mathbb C^N)$ with rank at most $C_k$ on all such products,
$$\binom{r+k-1}{k}\ \ge\ \frac{\mathrm{rank}\,\Phi(\psi^{\otimes k})}{C_k},\qquad\text{so}\qquad r\ \gtrsim\ \Big(\frac{k!\,\mathrm{rank}\,\Phi(\psi^{\otimes k})}{C_k}\Big)^{1/k}.$$
The rank can be as large as $\dim\mathrm{Sym}^k\approx N^k/k!$, so there is no dimension cap: a ratio $R_k/C_k$ of order $N^{k-o(k)}$ would give an exponential bound.

## Why the proof of S42002 does not carry over

The free set is now the products of $k$ stabilizer states, which is a 2-design in each factor and not on $(\mathbb C^N)^{\otimes k}$. Averaging over independent uniform $s_1,\dots,s_k$ replaces the two terms of the 2-design formula by $2^k$ terms, one for each subset $S\subseteq[k]$ of copies on which the swap acts. With $\Phi$ viewed as a tensor in $(\mathbb C^N)^{\otimes k}\otimes\mathbb C^a\otimes\mathbb C^b$, the average of $\mathrm{tr}\,G^2$ becomes a sum of the purities of its $2^k$ marginals on ($a$ together with the copies in $S$). Scaling on the $a$ and $b$ sides controls only the two extreme subsets $S=\emptyset$ and $S=[k]$. The mixed marginals are not controlled, and they are small exactly when $\Phi$ entangles the copies with each other.

So a degree-$k$ certificate, if one exists, must be a map that is far from a product across the $k$ copies. A power $\Phi^{\otimes k}$ of one linear flattening gives ratio below $2^k$ (take $s_1=\dots=s_k$ a stabilizer state of largest rank for $\Phi$), and nothing after the $k$-th root.

## Two candidates looked at, both dead

1. $\psi\psi^{\mathsf T}$ rearranged as the matrix $[\psi(x)\psi(x\oplus a)]_{a,x}$. On a stabilizer state with quadratic form of polarisation $B$ on its direction space the rank is $2^{\mathrm{rank}\,B}$, up to $2^n$. No separation.
2. The Pauli expansion of $\psi\psi^\dagger$ (real-linear in each factor, so outside S42002). The cross terms $|s\rangle\langle s'|$ can have full Pauli support, for instance $s=|0^n\rangle$, $s'=|+^n\rangle$, so $C=N^2$ while $T^{\otimes n}$ has support $3^n$. No separation.

## What a real attempt needs

A structural reason for small rank on every symmetrised product of stabilizer states, not only on powers $s^{\otimes k}$. The known degree-4 structure of stabilizer states (the commutant of the Clifford group on four copies) is a statement about $s^{\otimes2}\otimes\bar s^{\otimes2}$, which is neither holomorphic nor about products of different states. This is the same wall as the cross-term problem in the extent and fidelity methods.

No card is proposed from this note.
