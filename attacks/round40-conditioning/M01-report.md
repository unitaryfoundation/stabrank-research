# M01 report: Phase re-basing

Round 40, line M01, 2026-10-31. Proofs: `M01-note.md`. Cards: `cards-M01/`, S4540 to S4547. Ids S4548, S4549 unused.

## Answer to the line

**Not every span has a reasonably conditioned phase basis.** S4541: there is a span $V_L$ of $s=2L$ phases containing no other phase, with $\lambda^*(V_L)=2^{-s/2}$ exactly. So the sufficient condition $\lambda^*(V)\ge2^{-s^c}$ of the brief is false for every $c<1$. It stays false for stabilizer bases not of full support: $V_L$ has exactly $s+1$ stabilizer rays, and every stabilizer basis has $\lambda_{\min}\le2^{1-L}$.

**The conclusion is untouched on this example.** $V_L$ is a hyperplane in a space with an orthonormal phase basis, so $\xi_{V_L}\le s+1$. The working target should be the superspace number $\tau(V)=\min_{W\supseteq V}\dim W/\lambda^*(W)$ of S4547.

## Proved

- **S4540.** Two-dimensional spans: four phases if the ratio is a function of one affine form, else two, and $\lambda^*\ge\frac12$, sharp. Ratio criterion: if $1$ and the $\bar\phi_j\phi_l$ are linearly independent, the list is the set of all unimodular functions of its span, up to scalars. Real variant with the affine exception.
- **S4541.** The two-arm chain. Take the orthonormal lists $B_k=i^{x_1+\dots+x_{k-1}}(-i)^{x_k}$ on two independent blocks and drop the constant. The cross Gram block is rank one of norm $1-2^{-L}$. Eigenvalues $2^{-L},2-2^{-L},1$. Every stabilizer state in one arm is a $B_k$. The near-dependency is completed by a difference of two phases, neither in the span, so nothing re-bases. The added constant repairs it: $W_L$ has an orthonormal phase basis, $\dim W_L=s+1$.
- **S4542.** The gadget, by hand. Fibres of $x\mapsto P(x)$ (the two zero coordinates of $F(x)$): $n_P=9$ inside $Y=\{3,4,7\}$, and $3$ otherwise, all 15 pairs occur. Exact Gram matrix, spectrum $\frac34,\frac34,\frac98,\frac98$ and roots of $t^3-26t^2+156t-108$ over $8$, giving $0.09928$. The span has exactly 7 phases and 11 stabilizer rays: phases, $\delta_0$, and three flats $D_a$, $a\in X=\{1,2,5\}$. Each $V^{(j)}$ has exactly its six phases. $V^{(6)}$ is rigid (S0120), the others are not. This settles the rigidity half of S0137(a). $\lambda^*(V^{(j)})\in\{0.595,0.176,0.192\}$. So the gadget minus a phase gives no tiny $\lambda^*$.
- **S4543.** On down-sets of S4464, the list itself has $\lambda_{\min}\ge s^{-2}$, with an explicit formula. Wider classes: down-sets in products of rooted trees on disjoint blocks, $\lambda_{\min}\ge s^{-2.585}$, and $\lambda_{\min}\ge1/(3s-2)$ for one tree, sharp on stars; restriction-closed complexes of partial words over locally independent letters, $\lambda_{\min}\ge s^{-O(1)}$.
- **S4544.** Heavy-letter recursion. For a block-product list of $s$ stabilizer states with at most $A$ letters per block, $\log_2\xi=O(A\log^2s)$, for any block sizes and any subset of the grid. This beats S4391 for $A\le s^{1/2-\epsilon}$. Clause (b) mixes this with S4391 on bad blocks. Robust corollary: a block list with $A=O(1)$ capturing a constant fraction of $|\phi\rangle^{\otimes n}$ has $s\ge2^{\Omega(\sqrt n)}$.
- **S4545.** Every span of $s$ product phases embeds in $W$ with a product phase basis, $\lambda_{\min}\ge\frac12$, $\log_2\dim W=O(\log^2s)$. This class contains $V_L$ and S4461(1). It is the relaxed form on a class where the literal form fails.
- **S4546.** Exact elimination: $\bigotimes\psi_j$ with non-stabilizer factors needs $s\ge\prod A_j/(A_j-1)$ strings, so $(6/5)^n$ product stabilizer states for $|\phi\rangle^{\otimes n}$. For line M02.
- **S4547.** $\tau$ bounds $\xi$ and $K$, is submultiplicative, and glues over independent blocks at a loss $2q$.

Table of $\tau$: chain $s$; two-arm at most $s+1$; gadget in $[64,70.5]$; gadget powers at least $s^{2.137}$; down-sets at most $s^3$; product phases $s^{O(\log s)}$.

## How many phases a span contains

Closed lists are generic (S4540). Benchmarks: $s$; $3s-2$ on the chain space; exactly $s^2$ on $\mathrm{span}(1,Z_1,\dots,Z_{s-1})$; at least $s^{(\log_2s-1)/2}$ on a whole space. Upper bound only $4^{s-1}$. The true maximum is open.

## Failed, and where

1. **A theorem $\lambda^*(V)\ge2^{-s^c}$.** False by S4541. The two-arm example is optimal among two independent orthonormal arms. I could not decide if $\inf\lambda^*$ is $2^{-s/2+o(s)}$. It lies between $(16s)^{-(s-1)}$ and $2^{-\lfloor s/2\rfloor}$ up to a constant. Tight configuration for the failure: two arms, one hub, hub not in the span.
2. **Truncated chains and more arms.** One arm is orthonormal. More arms give $s=3L$ with the same $2^{-L}$. Two chains on the same bits in different orders satisfy an exact relation, so they are not independent lists; I did not compute their $\lambda^*$. Replacing the single-phase completion by a two-phase one is what works.
3. **Gadget as a source of tiny $\lambda^*$.** All $V^{(j)}$ are closed and well conditioned, so it gives nothing.
4. **The heavy-letter recursion on general lists.** Note Section 6. The same proof runs with a Pauli stabilizing a fraction $h$ of the list, hereditarily, and it needs $h\ge s^{-1/2+\epsilon}$. A phase with form $B$ is an eigenvector of a Pauli with $X$-part $a$ only if $Ba$ equals the $Z$-part. On a rank-two chain in general position on $n$ bits, stabilized phases lie in a window of length $n/2$, so $h\le n/(2L)$, and at $L=s\approx n^2$ this is exactly $s^{-1/2}$. That is the test family of M03. In general $h\gtrsim n/(rs)$ against the cost $2^n$ of the whole space gives $\sqrt s$ again at $r\approx\log s$. So the recursion recovers the barrier and does not pass it. This is not a lower bound on $\xi$ of that family.
5. **Relaxed form in general.** Not proved. $\tau(V)\le2^{s^c}$ would need a Pauli or a code holding a fraction $s^{-1/2+\epsilon}$ of the list, or a leaf test weaker than Gershgorin at rank scale $\log s$. I also do not know if $\tau$ is bounded by a function of $\xi_V$ and $s$.
6. **Polynomial $\dim W$ on product phases.** I get $s^{O(\log s)}$. The worst case is open. When all four letters are balanced at every bit, the recursion alone gives $s^{2.41}$.

## Next step

Replace the leaf test. In S4544 the leaves are near-orthogonal by Gershgorin at rank scale $2\log_2(2s)$, and this is what forces $h\approx s^{-2}$ in the worst case and $s^{-1/2}$ on chains. A leaf test that accepts chains with geometric decay of overlaps (KMS type) at a much smaller scale $r$ would let the recursion run with $h\approx2^{-r}$. Precisely: find a condition on the list, weaker than pairwise overlap at most $1/(2s)$, that gives $\lambda_{\min}\ge s^{-O(1)}$ and is reached after splitting off Paulis of weight $s^{-o(1)}$. Combined with S4547 this would give $\tau(V)\le2^{s^{1/2-\epsilon}}$. M03 has the test family.

For the coordinator: S4541 changes the target line of the brief. S4542 closes half of S0137(a). S4546 is for M02. The structure $X\sqcup Y$ and the spread in S4542 are for M04.
