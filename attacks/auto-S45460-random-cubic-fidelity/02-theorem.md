# 02 Random cubics: fidelity at most $2^{-n/2+O(n^{2/3})}$

Notation as in `01-fidelity.md`. Put $t=\lceil3n^{2/3}\rceil$ and $S_r(V)=\{h\in V:\ r_h(V)\le r\}$.

**Proposition D (low ranks are rare on every subspace).** There is $n_0$ such that for $n\ge n_0$ and a uniform alternating trilinear form $T$ on $\mathbb F_2^n$, the following holds with probability at least $1-2^{-n}$. For every subspace $V$ with $d=\dim V$, and every $r$ with $0\le r\le d-2t$, the set $S_r(V)$ spans a subspace of dimension less than $t$.
*Proof.*
- **Bad event.** Suppose the conclusion fails for some $V$ and $r$. Then there are linearly independent $h_1,\dots,h_t\in S_r(V)$.
- Let $W$ be a complement of $\langle h_1,\dots,h_t\rangle$ in $V$, so $\dim W=d-t$. A restriction cannot raise rank, so each $T(h_i,\cdot,\cdot)|_W$ has rank at most $r=(d-t)-k$ with $k=d-t-r\ge t$.
- **One tuple.** For fixed $V$ and $h_1,\dots,h_t$, Lemmas C and B bound the probability of this by
$$\big(4\cdot2^{-k(k-1)/2}\big)^t\le2^{\,2t-t^2(t-1)/2}.$$
- **Union bound.** There are at most $(n+1)^2$ pairs $(d,r)$, at most $2^{nd}\le2^{n^2}$ subspaces $V$ (count ordered bases), and at most $2^{dt}\le2^{nt}$ tuples in $V$. So the failure probability is at most
$$(n+1)^2\,2^{\,n^2+nt+2t-t^2(t-1)/2}.$$
- **Exponent.** With $t\ge3n^{2/3}$, $t^2(t-1)/2\ge\frac92n^{4/3}(3n^{2/3}-1)=13.5n^2-4.5n^{4/3}$, while $nt+2t\le3n^{5/3}+O(n)$. So the exponent is at most $-12.5n^2+O(n^{5/3})$, and the bound is below $2^{-n}$ for large $n$. $\square$

**Theorem E.** Let $p$ be a cubic whose form $T$ satisfies the event of Proposition D, with $n\ge n_0$. Then every stabilizer state $s$ has $|\langle s,u_p\rangle|^2\le2^{-n/2+t+1}$. Hence
$$F(u_p)\le2^{-n/2+3n^{2/3}+2},\qquad\xi(u_p)\ge2^{\,n/2-3n^{2/3}-2}.$$
In particular, for every $n\ge n_0$, at least a $1-2^{-n}$ fraction of the cubic forms (and any lower-degree part) give such a $p$.
*Proof.*
- Let $s$ have support $A=x_0+V$ with $d=\dim V$. By Lemma A, $|\langle s,u_p\rangle|^2\le2^{-n}\Sigma$ with $\Sigma=\sum_{h\in V}2^{-r_h(V)/2}$.
- **Low-rank $h$.** The $h$ with $r_h(V)\le d-2t$ lie in $S_{d-2t}(V)$ (empty when $d<2t$). By Proposition D this set spans a space of dimension at most $t-1$, so it has at most $2^{t-1}$ elements, each contributing at most $1$.
- **High-rank $h$.** Each other $h$ contributes less than $2^{-(d-2t)/2}$, and there are at most $2^d$ of them, which gives at most $2^{d/2+t}$.
- So $\Sigma\le2^{t-1}+2^{d/2+t}\le2^{d/2+t+1}$, and $|\langle s,u_p\rangle|^2\le2^{-n+d/2+t+1}\le2^{-n/2+t+1}$ because $d\le n$. Also $t\le3n^{2/3}+1$.
- **Extent (NORM-BASED).** If $u_p=\sum_ic_is_i$ with stabilizer states $s_i$, then $1=\langle u_p,u_p\rangle=\sum_ic_i\langle u_p,s_i\rangle\le\sum_i|c_i|\sqrt{F(u_p)}$. So $(\sum|c_i|)^2\ge1/F(u_p)$, and $\xi(u_p)\ge1/F(u_p)$. $\square$

**Remarks.**
- **The exponent $1/2$ is the limit of this method.** Lemma A loses a square root: with $d=n$, the full-rank terms alone give $\Sigma\approx2^{n/2}$. Going beyond $\beta=1/2$ needs a second moment over the quadratic phases, not one Cauchy–Schwarz step.
- **Why the stabilizer Rényi entropy does not give this.**
  - Let $G$ be the stabilizer group of $s$. Then $F=2^{-n}\sum_{P\in G}\pm\langle P\rangle$, and Hölder gives $2^{-n}\sum_{P\in G}\langle P\rangle^4\ge F^4$. So $F\le\Psi_2^{1/4}$.
  - The power $1/4$ cannot be improved in general. For $\psi=\sqrt F\,s+\sqrt{1-F}\,\phi$ with $\phi\perp s$ random and $F\gg2^{-n/4}$, one has $\Psi_2\approx F^4$.
  - So the concentration $M_2\ge n-O(1)$ for random 3-uniform hypergraph states (Chen, Yan, Zhou, arXiv:2308.01886) gives only $F\lesssim2^{-n/4}$, which is $\beta=1/4$, below the CCZ value $0.277$.
- **Literature.**
  - Ben-Eliezer, Hod and Lovett (Comput. Complexity 21, 2012) prove that random degree-$(d+1)$ polynomials have exponentially small correlation with all degree-$d$ polynomials. That is the full-support, real-phase case with an unspecified constant.
  - Theorem E gives the constant $1/2$ (in $F$) and covers every stabilizer state: affine supports and $i$-phases.
  - The method (van der Corput, then a union bound on the ranks of the derivatives) is the standard one.
