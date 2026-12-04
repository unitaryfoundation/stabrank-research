# auto-S43742-rotation-trees

Agent E, run 79, 2026-12-04. Claim S43742 (Conj HF). Ids reserved S46140-S46179.

## Card and why

S43742 (HF, polynomial frames) reaches the goal S41800 by seven chains. HF is known for:
- few Lagrangians (S45180);
- block-product lists, quasi-polynomially (S44100).

The rotation-walk theorem of the pending pull request 182 (S46060) covers paths. This run takes the next shape: trees, that is stars and branching families of geodesics, with any number of branches.

## Method

A rotation tree is a rooted tree with $\psi_v=R_{P_v}\psi_{p(v)}$ and $R_P=(I-iP)/\sqrt2$.
- The walk from $u$ to $v$ runs up to the lowest common ancestor and down again; going up uses $R_P^\dagger=R_{-P}$.
- If every tree path is geodesic, $D(L_u,L_v)=d_T(u,v)$, then $\langle\psi_u,\psi_v\rangle=2^{-d_T(u,v)/2}$. So $G$ is the covariance of a tree-indexed Markov chain with correlation $\rho=2^{-1/2}$ per edge.
- Its Cholesky factor is explicit: $G^{-1}=(I-\rho P)^{\mathsf T}D^{-1}(I-\rho P)$, with $P$ the parent matrix. Hence $\lambda_{\min}(G)\ge\frac12/(1+\sqrt{\Delta/2})^2$, where $\Delta$ is the largest number of children.

Targets:
1. The exact Gram formula and the floor, for every tree.
2. Random rotation trees of diameter at most $n-2\log_2k-O(1)$ meet the hypothesis with high probability.
3. A remark on product lists, whose Hamming metric is not a tree metric: why trees are essential.

## Log

- Run 79: claim opened; method written.
