# 02: first tests of the splitting method (run 10)

## Dual form, and where EXT_lin sits

For a span $V$ with projector $P_V$, LP duality for the extent gives
$S(V)=\max\{\|P_V\omega\|^2:\ |\langle\omega|s\rangle|\le1\ \text{for every stabilizer state }s\}$.
So EXT_lin says: a span of $n^{2+\epsilon}$ stabilizer states captures at most $2^{\theta'n}$ of any feasible
witness. For the single witness $\omega=F^{-n/2}T^{\otimes n}$ this is capture of $T^{\otimes n}$ (S41671);
SA_T (S41673) asks for the bound $\dim V$ there. The general-witness version with bound $\dim V$
is false: S42214 gives $S_{\rm opt}(k)\ge\frac5{12}k^{1.263}$. EXT_lin is far stronger than S41800
needs (it gives exponentially small capture, the goal only capture $<1-\delta^2$).

## Test family A: chains

$s_i=|{+}\rangle^{\otimes i}|0\rangle^{\otimes(n-i)}$, $0\le i\le n$. Close pairs $|i-j|\le2\log_2(2t)$, never Gershgorin.
Splitting by $Z_k$ merges $s_{k-1},s_k$ on one side and halves the chain on the other, so the
cost obeys $C(L)\le C(L-1)+C(L/2)$, which is quasi-polynomial. The span has the orthonormal
stabilizer basis $|{+}\rangle^{\otimes i}|1\rangle|0\rangle^{\otimes(n-i-1)}$ (and $s_0$), so $S\le n+1$.

## Test family B: AND pairs (a benign family that splitting with Gershgorin leaves misses)

(Run 12 correction: the support bound in the X basis gives $\xi\le3^rt\|v\|^2$, so family B has
polynomial cost. The $2^{n/2}$ below is the cost of the trees tried, not of the method. See
`04-rebasis.md` section 1.)

$n=2q$ qubits in pairs, $\phi_0=|{+}{+}\rangle$, $\phi_1=\mathrm{CZ}|{+}{+}\rangle$, $\phi_x=\bigotimes_k\phi_{x_k}$ for $|x|\le r$,
$t=\sum_{j\le r}\binom qj$. Here $\langle\phi_x|\phi_y\rangle=2^{-|x\oplus y|}$ and $\log_2(2t)>2r$ for $q\ge5$, so all pairs are
close and the root is not Gershgorin. Per pair, splitting by $X_a$ then $Z_b$ leaves three
branches: $x_k$ merged, $x_k=0$, $x_k=1$. That gives $C(q,r)\le2C(q-1,r)+C(q-1,r-1)$, which is about $2^q=2^{n/2}$.
(Run 11: splitting by $Z_{a_k}$ instead merges $x_k$ in the $+$ branch and makes it orthogonal in the
$-$ branch, so every leaf is orthonormal. But each $\phi_x$ then occupies all $2^q$ syndromes, and
Lemma 1 pays at least the number of syndromes a single state occupies, so the cost is still
about $2^q$. See `03-induction.md`.)
The span is $\{g(w(z)):\deg g\le r\}$ with $w_k=z_{a_k}z_{b_k}$, and its natural vectors (centred
elementary symmetric functions of the $w_k$) have fidelity $\Omega(1/q)$ for $r=1$.
So the leaf criterion, not the splitting, is the weak point.
The pair space $\mathrm{span}\{\phi_0,\phi_1\}$ has only three stabilizer rays, pairwise at overlap $\frac12$, so this
span has no orthonormal stabilizer basis.

## Block Gershgorin with cluster codes

Replace a cluster of close states by an orthonormal stabilizer basis of a code $C_g$ that contains it.
Cross blocks have norm $\|\Pi_g\Pi_h\|$, so pairwise far codes give $S\le2\sum_g\dim C_g$.
Merging two close codes (commutation rank $a\le2\log_2(2G)$) gives dimension at most
$\dim C_g\dim C_h\,2^{a/2}$, so chains of $k$ merges cost $\mathrm{poly}^k$. On family A, minimal merging
reaches dimension $2^n$, although the span has an orthonormal basis.

## Where this leaves the method

The splitting lemma is sound and blind to cancellation. The obstruction is the leaf, that is,
conditioning: a well-conditioned stabilizer basis of the leaf span (as in A, or in the Toeplitz
basis of S40641) must be found, not inherited. Next run: replace Gershgorin leaves by a heavy-Pauli
dichotomy (every node either has a Pauli fixing a constant fraction of its list with both
signs, or is block-diagonally dominant after cluster codes), and test whether that gives the
weaker linear exponent $\xi\le\mathrm{poly}(t)\,2^{n/2}$. That would be a weaker, n-aware form of S42216.
