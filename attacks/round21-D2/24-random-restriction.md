# Route 24: random restrictions for $f(r)\le Cr$

Pure reasoning, no computation, no Bash. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

Setting: $G$ is a graph on $[n]$ with $m$ edges, $\mathbf 1_E=\sum_{l\le r}t_l$, $t_l=c_l\omega_l\mathbf 1_{A_l}$. Terms may be taken inside $V_n=V_{\rm even}(n)$ (route 1, Fact 0). A restriction $\rho$ fixes each coordinate to $0$ (probability $p$), to $1$ (probability $q$), or leaves it free (probability $s=1-p-q$). $F$ is the free set, $O$ the set of ones, and $C_\rho$ the subcube. **Averaging inequality:**
$$\sum_l\Pr_\rho[A_l\cap C_\rho\ne\emptyset]\ \ge\ \mathbb E_\rho\big[\chi(\mathbf 1_E\vert_{C_\rho})\big].\qquad(\ast)$$

## Plan
1. Compute both sides of $(\ast)$ in the three useful regimes: $\lvert O\rvert=0$ (clique targets), $\lvert O\rvert=1$ (weighted-$W$ targets), $\lvert O\rvert=2$ (point targets).
2. Show that each regime gives at most the coverage bound (route 6), and identify the family of decompositions that makes $(\ast)$ tight with small $r$.
3. Try dimension classes and correlated restrictions; state the barrier precisely.

## 1. Regime $\lvert O\rvert=0$: clique targets, and linear supports never die

On $\{x_R=0\}$ ($R=[n]\setminus F$) the target is $\Psi_{G[F]}$. A support $A$ meets $C_\rho$ iff $A$ has a point supported in $F$.

**Fact 1.1 (Proved).** Every support through $0$ (every linear subspace) survives every restriction with $\lvert O\rvert=0$.

So in this regime $(\ast)$ reads $\#\{\text{linear supports}\}+\sum_{\text{affine}}\Pr[\text{survive}]\ge\mathbb E\,\chi(G[F])$. If all supports are linear (true for the $K_n$ sieve pair), this is just $r\ge\mathbb E\,\chi(G[F])$, i.e. **monotonicity under induced subgraphs**, and it certifies nothing beyond $\chi(K_n)\ge\chi(K_{\lvert F\rvert})$.

For non-linear $A$: $A\cap\{x_R=0\}\ne\emptyset$ iff some $x\in A$ has $\operatorname{supp}x\subseteq F$. Each such $x$ has weight $\ge2$, so for $F$ of density $s$, $\Pr\le\sum_{x\in A}s^{\lvert x\rvert}$. This is small for low-dimensional affine $A$, but such terms are cheap anyway.

## 2. Regime $\lvert O\rvert=1$: $W$ targets give only half the coverage bound

Fix $O=\{v\}$ with $v$ uniform, $F$ of density $s$, the rest $0$. The target is a (weighted) $W$ on $N(v)\cap F$, of rank $\lceil\lvert N(v)\cap F\rvert/2\rceil$ (round 3-W).

**Proposition 2.1 (Proved).** In this regime, $(\ast)$ implies at most
$$\sum_l\Big(e_l+2s^2w_4(A_l)+3s^4w_6(A_l)+\dots\Big)\ \ge\ \frac m2,$$
where $e_l$, $w_{2j}(A_l)$ count the weight-2 and weight-$2j$ points of $A_l$. For small $s$ this is $\sum_le_l\ge m/2$, weaker than trivial coverage ($\sum_le_l\ge m$, since every edge lies in some support).

*Proof.* A term survives iff some $x\in A_l$ has $x_v=1$ and $\operatorname{supp}x\subseteq F\cup\{v\}$. By the union bound,
$$\Pr[\text{survive}]\le\mathbb E_v\sum_{x\in A_l,\,x_v=1}s^{\lvert x\rvert-1}=\frac1n\sum_{x\in A_l}\lvert x\rvert s^{\lvert x\rvert-1}.$$
The right side of $(\ast)$ is $\ge\mathbb E_v\,\tfrac12s\deg(v)=sm/n$. Divide by $2s/n$. $\square$

**Remark.** The loss is structural. A $W$ target has rank exactly half its edge count, and a term with $e$ edges survives with probability $\approx2es/n$. So $(\ast)$ compares "edges surviving" with "half the edges", and any term, however high its dimension, pays only in proportion to its edges. High-dimensional supports have many edges, hence high survival, and are never charged more than coverage.

## 3. Regime $\lvert O\rvert=2$: point targets

With $O=\{u,v\}$ the target is $\delta_{uv}$ (rank 1) if $uv\in E$, else $0$. A term survives iff $A$ contains a point $x\supseteq\{u,v\}$ with $\operatorname{supp}x\subseteq F\cup\{u,v\}$. The same computation gives $\sum_l(e_l+O(s^2)w_4+\dots)\ge m$: **exactly coverage** (Proved, same union bound).

## 4. Beyond coordinate subcubes: random affine sections

Restrictions to arbitrary affine flats (Cliffords followed by coordinate restrictions) are also allowed. By `09` Lemma 1.4, the sections of $K_n$ by a codimension-$t$ flat are unions of cliques on the classes of a colouring $\sigma:[n]\to\mathbb F_2^t$ ($\beta=0$), or unions of bicliques ($\beta\ne0$).
- **Survival.** A linear support $A$ of dimension $d$ lies in a random linear hyperplane $\{\lambda=0\}$ with probability $\approx2^{-d}$. So it misses the affine hyperplane $\{\lambda=1\}$ with probability $\approx2^{-d}$, and misses a random codimension-$t$ flat with probability $\lesssim2^{-(d-t)}$. **High-dimensional terms survive almost surely.**
- **Hyperplane sections ($t=1$, $\beta=1$).** The target $K_{T,T^c}=W_{\lvert T\rvert}\otimes W_{n-\lvert T\rvert}$ has rank $\gamma(\lvert T\rvert,n-\lvert T\rvert)$. So $(\ast)$ gives $r\gtrsim\gamma(n/2,n/2)$. This is the $W\otimes W$ reduction (Prop `prop:WW`), nothing more.
- **$\beta=0$ sections.** The target is $\bigsqcup_jK_{n_j}$ with $\sum n_j=n$. $(\ast)$ then needs super-additivity $\chi(\bigsqcup K_{n_j})\ge\sum\chi(K_{n_j})-\kappa(\cdot)$, which is false with $\kappa=0$ ($2K_3$, route 9) and at best gives $f(n)\ge2f(n/2)-\kappa$, i.e. linear growth.

So random sections reproduce the three known linear-scale reductions (coverage, $W\otimes W$, monotonicity/additivity) and nothing else.

## 5. The barrier

**Theorem 5.1 (restriction barrier; Proved).** Let $\mathcal R$ be any distribution on affine restrictions (subcubes or arbitrary flats), and let $B_{\mathcal R}(r)$ be the largest edge count $m$ of a graph for which $(\ast)$ is *consistent* with a rank-$r$ decomposition in which every support contains a fixed linear subspace $L$ of codimension $c$. Then $(\ast)$ is satisfied as soon as $r\ge\mathbb E_\rho\,\chi(\mathbf 1_E\vert_{C_\rho})$, whenever $C_\rho\cap L\ne\emptyset$ for all $\rho$ in the support of $\mathcal R$. This holds for all subcubes with $\lvert O\rvert=0$ (as $0\in L$), and for all flats that meet $L$. In that case $(\ast)$ certifies only
$$r\ \ge\ \mathbb E_\rho\,\chi(\mathbf 1_E\vert_{C_\rho}),$$
which, for $E=K_n$ and restrictions with $\lvert O\rvert=0$, is $\mathbb E\,\chi(K_{\lvert F\rvert})$ (monotonicity).

*Proof.* Every term survives every such restriction, so the left side of $(\ast)$ equals $r$. $\square$

**The defeating family.** Decompositions with high-dimensional linear supports: all supports contain $V_{\rm even}(S)$ for a large $S$, or simply equal $V_n$. The exact $K_n$ sieve pair is the prototype.
- Its two terms cover all $\binom n2$ edges.
- Their cost is hidden in the junk (weights $\equiv2\pmod4$), which must be cancelled by other terms.
- A restriction sees such terms as always alive, and it sees the junk only inside the free set, where it is a smaller instance of the same problem.

So $(\ast)$ reduces to: (a) coverage for low-dimensional terms (route 6); (b) monotonicity or additivity for high-dimensional terms. Neither is super-linear.

**What is needed to use restrictions at all (Conjecture-level target).** A statement that charges high-dimensional terms for their junk, for example:

> **(JC) Junk-cost lemma.** If a term of support dimension $\ge D$ appears in a decomposition of $\mathbf 1_E$ with $E\subseteq\Lambda_2$, then at least $g(D)$ other terms are needed to cancel its values off $\Lambda_2$, with $g(D)\to\infty$.

Combined with coverage this would give $f(r)\le Cr$ via "low-dimensional terms pay by coverage, high-dimensional terms pay by (JC)". But (JC) is false as stated: $\mathbf 1_{V(S)}$ and $-(-1)^{e_2}\mathbf 1_{V(S)}$ cancel each other's junk down to the single point $1_S$ ($\lvert S\rvert=6$), or to nothing ($\lvert S\rvert=5$). Pairs of high-dimensional terms cancel almost all junk. Any correct form must count junk after pairwise cancellation, which is the efficiency-ceiling question of route 22.

## Summary

- **Proved:** in every regime, random restrictions reduce to the known linear-scale arguments.
  - $\lvert O\rvert=0$ (clique targets): every linear support survives every restriction, so $(\ast)$ is just monotonicity $r\ge\mathbb E\,\chi(K_{\lvert F\rvert})$.
  - $\lvert O\rvert=1$ ($W$ targets): $(\ast)$ implies at most $\sum_l(e_l+2s^2w_4+\dots)\ge m/2$, weaker than coverage (Prop. 2.1). A $W$ target has rank half its edge count, and a term's survival probability is proportional to its edge count.
  - $\lvert O\rvert=2$: exactly coverage.
  - Random affine sections: the $W\otimes W$ reduction, or disjoint-union additivity (false with $\kappa=0$; at best linear growth).
- **Barrier (Theorem 5.1):** decompositions whose supports all contain a common large linear subspace (the sieve family, e.g. terms on $V_n$ or $V_{\rm even}(S)$ for large $S$) survive every restriction. So $(\ast)$ certifies only $r\ge\mathbb E_\rho\chi(\text{restricted target})$, a smaller instance of the same problem. **The random-restriction method cannot give $f(r)\le Cr$, nor $f(r)\le r^{2-\epsilon}$, without an extra input** that charges high-dimensional terms.
- **The missing input:** a junk-cost statement for high-dimensional terms *after pairwise cancellation*. The naive version (JC) is false, because sieve pairs cancel their junk to at most one point. The correct form is route 22's efficiency-ceiling question (junk rank of dense sieve packings). Route 24 therefore adds no new lever beyond coverage. Its value is the precise identification of what restrictions cannot see: cancellation between high-dimensional terms.
