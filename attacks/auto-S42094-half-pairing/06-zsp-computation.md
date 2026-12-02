# 06: ZSP checked by computation (runs 20 to 23)

Notation of `04-zero-sum.md`.

## Claim

$c(\mathbf n)\le\pi(\mathbf n)$, i.e. ZSP, holds for:
1. $m=3$ and all $1\le n_1\le n_2\le n_3\le9$ (165 multisets);
2. $m=4$ and all $n_j\le5$ (70 multisets);
3. $m=5$ and all $n_j\le5$ (126 multisets);
4. all $\mathbf n\in\{1,2\}^m$ with $m\le6$.

For each of these, the computed upper bound (below) equals $\pi(\mathbf n)$.

## Reduction to a finite computation

The proofs of Lemmas 1, 2 and 3 of [[S42095]] (`attacks/auto-S42094-half-cost/README.md#01-half-k6`) use the input vector $x\mapsto\omega^{|x|}$ only as a fixed vector inside the sum. With any product vector $\Psi$ in its place they read as follows.
- **Lemma 1'.** Every image is $\kappa(z)F_\Psi(\varphi(z))$, with $F_\Psi(a,\nu)=\sum_u\Psi(a+Eu)\,i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ and $(E,l,q)$ as there.
  Proof: $\psi(z)\propto\sum_x\Psi(x)S(x,z)$ for a stabilizer vector $S$, then the same standard-form argument.
- **Lemma 2'.** Same statement. It is about sets only, so $c(\mathbf n)\le\max_{(E,l,q)}\max_gc_g(\mathrm{supp}\,F_\Psi;\mathbb F_2^{k+d})$.
- **Lemma 3'.** The substitution $u\mapsto u\oplus v$ maps $\Psi(a+Eu)$ to $\Psi((a+Ev)+Eu)$. So the same invariance under $\Gamma=\{(Ev,Mv)\}$ holds, and the ambient cost equals the cost in the $k$-dimensional quotient $R$.

So the maximum over $(E,l,q)$, $g$ of the cost of the zero set in $R$ is an upper bound for $c(\mathbf n)$.

## Script

`half_gen.py`, reusing `rref_subspaces`, `pivots`, `wht` and `cost_mask` of `attacks/auto-S42094-half-cost/half_cost.py` (refereed with [[S42095]], [[S42097]]).
- $\Psi_n$ amplitudes: $\Psi_n(0)=(1+\omega)^n+(1-\omega)^n$ and $\Psi_n(1)=(1+\omega)^n-(1-\omega)^n$, up to the common factor $\sqrt2$, computed exactly in $\mathbb Z[\omega]$ (basis $1,\omega,\omega^2,\omega^3$, $\omega^4=-1$).
- $\Psi(y)=\prod_j\Psi_{n_j}(y_j)$.
- The phase $i^{l\cdot u}(-1)^{q(u)}=\omega^{2l\cdot u+4q(u)}$ is applied as a negacyclic shift.
- The Walsh transform over $u$ runs channel by channel, and a point is a zero when all four channels vanish.
- $d$ runs over all subspaces $D$ of $\mathbb F_2^m$ (one RREF basis each), every $l$ and every $q$. No symmetry reduction is used, since the factors are not interchangeable.
- `zero_sum_packing` computes $\pi$ by brute force over subsets and signs.
- Mode `--psi m nmax` prints, for each multiset, the maximal cost, $\pi$, and a flag if they differ or if the cost exceeds $\lfloor m/2\rfloor$.

Sanity check: mode 1 (factors $T$ and $R=|0\rangle+\sqrt2|1\rangle\propto\Psi_2$) reproduces $c^*(k)=0,1,1,2,2,3$ for $k\le6$ ([[S42095]]). For $(1,1,2)$ both modes give 9 zero sets.

## Results

Run through `scripts/run_capped.py` (numpy). Logs:

| range | command | log |
|---|---|---|
| 1 | `half_gen.py --psi 3 9` | `half_gen_psi3.log` |
| 2 | `half_gen.py --psi 4 5` | `half_gen_psi4.log` |
| 3 | `half_gen.py --psi 5 5` | `half_gen_psi5.log` |
| 4 | `half_gen.py 6` | `half_gen_TR6.log` |

In logs 1 to 3 no line is flagged: cost $=\pi$ for every multiset. Log 4 prints the cost and $\lfloor m/2\rfloor$ but not $\pi$. By hand, with $a$ ones and $b$ twos, $\pi$ is:
- 0 for $(1)$, $(2)$, $(1,2)$;
- 1 for every $m=3$ case, $(1^3,2)$ and $(1,2^3)$;
- 2 for $(1^4)$, $(1^2,2^2)$, $(2^4)$, every $m=5$ case, $(1^5,2)$, $(1^3,2^3)$ and $(1,2^5)$;
- 3 for $(1^6)$, $(1^4,2^2)$, $(1^2,2^4)$ and $(2^6)$.

For example, $(1^3,2^3)$ packs only two sets: $\{1,1\}$ and $\{2,2\}$, or $\{1,1,2\}$ and $\{2,2\}$; the remaining $\{1,2\}$ or $\{1\}$ has no zero sum. These values agree with the logged maxima line by line.
