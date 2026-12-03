# auto-S43742-entangled-frames (agent E, run 30, 2026-12-03)

## Card

S43742, Conj HF: frames of $\mathrm{poly}(t)$ unit stabilizer states with Gram
$\lambda_{\min}\ge1/\mathrm{poly}(t)$ for every span of $t$ stabilizer states, independent of $n$.
Chain: S43743 (refereed) → S42120 → S41800 via S42121 (refereed).
Reserved ids: S44180-S44219.

## Why

PR 130 (pending, named only, not used) proves a quasi-polynomial, $n$-independent form of HF for
block-product lists (S44100). It also states HF_qp (S44101) and reduces HF_qp to S39565 (S44102).
The next class up has entangled terms: every term has total entanglement at most $W$ across the
blocks of one fixed partition, as in [[S43900]] (on main). S43900 gives frames of size
$2^{2W}(n+1)^{4^{\ell+1}\ln k}$, which grow with $n$.

## Method

A stabilizer state factors off every block $B$ with $E_s(B)=0$. So a term with $W(s)\le W$ is block
product outside at most $W$ blocks. Treat those blocks as active from the start:
1. Cluster the list as in S44100. Each singleton begins with at most $W$ active blocks.
2. Merge clusters while two of them differ on fewer than $M$ blocks outside both active sets.
3. Apply [[S43900]] only on each cluster's active blocks.
4. Bound the cross-cluster Gram matrix by Gershgorin.

The clustering is reproved here, so that nothing rests on PR 130.

Target: a frame of size $2^{2W+O(4^\ell\log k\log(\ell k(W+1)))}$ with Gram eigenvalues in
$(\frac12,\frac32)$, uniformly in $n$. This is HF_qp for every list with $W=O(\log^2k)$.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 proof written (`01-entangled-frames.md`), card S44180 (proved); referee pending.
