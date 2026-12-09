# Claim S43108: SRE_5 on tight decompositions

## 01 Claim (run 134)

**Card.** [[S43108]] (Conj SRE_5): $\Psi_2(f)\ge A^{-1}\chi(f)^{-5}$ for every unit vector $f$. Through [[S43109]] (refereed) it gives $c_T\ge0.07$, goal [[S43105]]: one hop.

**Why this card.**
- No open pull request claims it (open: 214-218, on S42900, S0046 and S46463).
- Two recorded attempts.
  - The adversary search found no candidate; the best ratio was $3.36$ at rank 3.
  - The separated-Renyi run proved:
    - the far-sum law [[S46860]];
    - the lossless induction [[S46861]]: a minimal counterexample is *tight*, meaning every bipartition of every minimal decomposition has hulls of pairing rank below $a^*(k)=(2+\frac C2)\log_2k+O(1)$;
    - the $m$-cluster bound [[S46862]];
    - rank three outside a finite residue ([[S46864]]).
- The recorded open case is "chains": tight decompositions with consecutive terms close.
- The three-Lagrangian route to EXT_3 (S43110) was claimed in PR 209 and closed by the owner as not to be retried, so it is not reopened.

**Method.**
1. *Qubit budget for tight lists* (Lemma B below). If every bipartition of a $k$-term list has hull pairing rank below $a$, then after one Clifford the list lives on $N\le(k-1)(a+1)$ qubits. With $a=a^*(k)$ this gives $N=O(k\log k)$, so a minimal counterexample is a vector on $O(k\log k)$ qubits.
2. *Tight lists have a heavy hull.* Look for a single bipartition, or a single code, carrying most of the weight. The aim is to replace the hierarchical bound $N\le(k-1)(a+1)$ by a bound on the *weighted* entropy of the decomposition, which is what $\Psi_2$ sees (compare the cube-root parallel sum of [[S46860]](4)).
3. *Chains.* Treat decompositions whose terms form a path in the Lagrangian-distance graph with steps $\le a$ by a transfer-matrix bound on $\Psi_2$ along the path. Product-state chains are the model case. Test numerically on small cases if needed (through `scripts/run_capped.py`).
4. Card what is proved. Send it to a fresh referee.

**Lemma B (draft).** Let $\mathcal C_I,\mathcal C_J$ be stabilizer codes of dimensions $2^{N_I},2^{N_J}$ whose unsigned groups have pairing rank $\rho$. Then their join (the code of the common signed stabilizer group of $\mathcal C_I\cup\mathcal C_J$) has dimension at most $2^{N_I+N_J+\rho+1}$.

*Proof.* By [[S46860]](1), after a Clifford, $\mathcal C_I=\mathcal C_A'\otimes|0^\rho\rangle$ and $\mathcal C_J=\mathcal C_B'\otimes|{+}^\rho\rangle$, with $\mathcal C_A',\mathcal C_B'$ on $n-\rho$ qubits and unsigned groups $K_A',K_B'$ that commute with each other. Two mutually commuting isotropic subspaces have an isotropic sum, so $\dim(K_A'+K_B')\le n-\rho$. Hence
$$\dim(K_A'\cap K_B')\ge(n-\rho-N_I)+(n-\rho-N_J)-(n-\rho)=n-\rho-N_I-N_J .$$
On $K_A'\cap K_B'$ the two sign characters agree on a subgroup of codimension at most $1$. Each common signed element, tensored with $I$ on the last $\rho$ qubits, stabilizes both codes, so the join has $N\le\rho+N_I+N_J+1$. $\square$

Splitting a $k$-term list in halves recursively gives $N(k)\le a+1+N(\lceil k/2\rceil)+N(\lfloor k/2\rfloor)$ with $N(1)=0$, so $N\le(k-1)(a+1)$.

**Ids reserved.** S47460-S47499.

## Log

- Run 139: sixth run in a row with no proved card and no carded reduction, so the claim closes as `[attempts] S43108` under the close rule.
  - There is one attempt line per method, in `ledger/attempts/S43108-2026-12-09-auto-s43108-tight-decompositions.md`.
  - The numerics script `chain_psi2.py` is removed, because no attempt line points at it. It is in commit d8edcd1c's tree on this branch, and its method and results are in section 04.
  - Ids S47460-S47499 are released unused.
- Run 138 (end): `README.md#05-near-null-exchange`. Any $\epsilon$-near-dependency drops a term at cost $|c_j|\epsilon/|a_j|$. By [[S42222]], a minimal counterexample is therefore robustly minimal (Lemma R, too thin to card). It does not touch the case where $f$ puts constant mass on a near-null direction, which is the case the barrier [[S41402]] isolates. Fifth run with no card; run 139 closes the claim unless something new appears.
- Run 138: started on the near-null exchange lemma (`README.md#04-chain-span-numerics`, plan for run 138).
- Run 137 (end): `README.md#04-chain-span-numerics`. The minimum of $\Psi_2$ over the [[S40641]] chain span is $0.0357$ at $s=8$ (degree $1.60$) and $0.222$ at $s=4$. The barrier list of [[S41402]] is harmless for $\Psi_2$: its near-null direction is a stabilizer phase. Next: a near-null exchange lemma with the Lipschitz bound [[S42222]]. Fourth run with no card.
- Run 137: started plan (b) of `README.md#03-splits-are-vector-blind`, the numerical test of $\Psi_2$ on spans of the [[S40641]] compressed chain.
- Run 136 (end): `README.md#03-splits-are-vector-blind`. The Pauli sign-split induction is correct: a minimal counterexample has $k_+^{C/3}+k_-^{C/3}>k^{C/3}$ for every sign-separating Pauli. But it is vector-blind, so the barrier [[S41402]](2) covers it, and the two-scale split too: coset counting gives degree $\ge3+3(2+C/2)>C$. Not carded. Next: a mass-aware Pauli choice, and a numerical test of the [[S40641]] chain span. Third run with no card.
- Run 136: started on the two-scale split (`README.md#02-split-fidelity`, Next). I am also checking exact Pauli sign splits, which carry no $2^{-a/2}$ error.
- Run 135 (end): `README.md#02-split-fidelity`.
  - The code-weight bound is S41400(3). S41400(5) already reduces to $O(s\log s)$ qubits, so Lemma B adds nothing.
  - Combining coset splitting with the fidelity floor gives a coset-counting criterion for SRE_5.
  - Model chains $|{+}^i0^{k-i}\rangle$ pass through the list witness ($\lambda_{\min}\ge0.17$, degree 4).
  - What is left is tight lists that are ill-conditioned at every scale. Next: a one-shot two-scale split, where the power-mean loss is paid once.

  No card yet.
- Run 135: started step 2. The tool is the *code-weight bound* $\Psi_2(f)\ge2^{-N}\|\Pi_{\mathcal C}f\|^8$ for any code $\mathcal C$ of dimension $2^N$ (power mean over its stabilizer group). Searching the ledger for it first.
- Run 134: duplicate check. Lemma B is the mechanism of the greedy merge bound in [[S46660]]: merging classes across pairing rank below $\tau$ gives codimension at most $(m-1)(\tau-1)$. So Lemma B is not carded alone. A card is worth writing only if step 2 turns the hierarchical budget into a weighted one, which [[S46660]] does not do.
- Run 134: claim opened. Lemma B is drafted. Before carding it, search the ledger for an existing hull or qubit-budget lemma. Step 2 is next.

# 02-split-fidelity

## Split-fidelity bound and where tight lists bite (run 135; notes)

Notation: $\Psi_2$ as in [[S41400]], $F(u)$ the stabilizer fidelity of a unit vector $u$. For stabilizer states $s,s'$, $d(s,s')=n-\dim(L(s)\cap L(s'))$, and $|\langle s|s'\rangle|\in\{0,2^{-d/2}\}$.

### What is already in the ledger

- **Coset splitting** (S41400(3)). Take any stabilizer code $\mathcal C$ of dimension $2^N$, with syndrome cosets $\mathcal C_\alpha$, $w_\alpha=\|P_{\mathcal C_\alpha}f\|^2$ and $f_\alpha=P_{\mathcal C_\alpha}f/\sqrt{w_\alpha}$. Then $\Psi_2(f)\ge\sum_\alpha w_\alpha^4\Psi_2(f_\alpha)$, and $\Psi_2\ge2^{-N}$ inside a code.
- **Fidelity floor** (S41400(4)). $\Psi_2(u)\ge F(u)^4$.
- **Qubit reduction** (S41400(5)). $m(s)=\lfloor2(s-1)\log_2(2s)\rfloor$ qubits suffice, at a loss of $(2s)^{-4}$. Lemma B of the README therefore gives nothing new on qubits. A tight list fits in $(k-1)(a^*+1)=O(k\log k)$ qubits, which is the same order.

### Split-fidelity bound (immediate from the two)

For every code $\mathcal C$:
$$\Psi_2(f)\ \ge\ \sum_\alpha w_\alpha^4\,\max\big(F(f_\alpha)^4,\ 2^{-N}\big)\ \ge\ m_{\mathcal C}(f)^{-3}\,\min_\alpha\max\big(F(f_\alpha)^4,2^{-N}\big),$$
where $m_{\mathcal C}(f)$ is the number of cosets that $f$ meets. The second step is the power mean.

*Coset-counting form.* Let $f=\sum_ic_is_i$ and let $G$ be the unsigned stabilizer group of $\mathcal C$, of dimension $n-N$. Then $s_i$ meets $2^{t_i}$ cosets, with $t_i=\dim G-\dim(G\cap L(s_i))$. So
$$\Psi_2(f)\ \ge\ 2^{-N}\Big(\sum_i2^{t_i}\Big)^{-3}.$$
SRE_5 therefore holds for $f$ unless every isotropic $G$ has *coset cost* $N+3\log_2\sum_i2^{t_i(G)}>5\log_2k+O(1)$.

### Test cases

1. *Far lists* (pairwise $d\ge D$). The coset cost is about $\min(n,3D)$, which is large. Yet $\Psi_2\approx k^{-3}$ ([[S44140]]). So the coset form alone fails; [[S46861]] handles this case.
2. *Chains* $s_i=|{+}^i0^{k-i}\rangle$, all bipartitions of pairing rank 1. Every window code costs $\Theta(k)$, so coset counting fails. But $d(s_i,s_j)=|i-j|$, so the Gram matrix is dominated entrywise by the Toeplitz matrix $T_{ij}=2^{-|i-j|/2}$.
   - For *these* states the overlaps are positive reals, so $G=T$ exactly, with $\lambda_{\min}(T)\ge\frac{1-r}{1+r}=0.1716$ ($r=2^{-1/2}$; the Toeplitz symbol is the Poisson kernel).
   - The list witness ($F\ge\lambda_{\min}(G)/k$, [[S43106]] notes; [[S43742]]) gives $\Psi_2\ge(0.17/k)^4$: degree 4.
   - With arbitrary signs on the terms, Gershgorin needs $\sum_{m\ne0}2^{-c|m|/2}<1$. That holds only when $d(s_i,s_j)\ge c|i-j|$ with $c\ge4$ ($r=\frac14$: $\lambda_{\min}\ge\frac13$). These geodesic chains are the setting of [[S45300]] and [[S45301]].
3. *Clusters.* Many terms inside one code of dimension $2^R$, $R=O(\log k)$. The coset form gives $2^{-R}$ directly, which is fine when $R\le5\log_2k$.

### Where a counterexample must live

Combining [[S46861]] (no far bipartition), case 3 (no single small code holding most of the weight) and the list witness (Gram not polynomially conditioned) leaves:

> a tight list that is ill-conditioned at every scale, whose weight sits on $\gg k^{5/3}$ cosets of every code of dimension $\le k^5$.

The obvious candidates are dense clusters of close terms, glued tightly to one another. Example: $|0\rangle,|{+}\rangle,|{+i}\rangle$ on each qubit of a block, with blocks chained.

### Next (method step 2, refined)

- Prove a *two-scale split*. Choose $\mathcal C$ as the hull of a maximal cluster at radius $R=c\log_2k$. Cosets then hold few cluster pieces, each piece is a cluster sum handled by the code floor, and pieces in different cosets are separated by the code. Bound $m_{\mathcal C}(f)$ by the number of clusters times $2^{t}$.
- The risk is the stall recorded on [[S43742]] and [[S46501]]: radii grow geometrically across scales. Here only *one* split is needed, because the power-mean loss $m^{-3}$ is paid once. That is the point to check.

# 03-splits-are-vector-blind

## Pauli sign splits and the two-scale split are vector-blind (run 136; notes)

### Pauli sign-split induction (checked, correct, not new enough to card)

Let $f=\sum_{i\le k}c_is_i$ be a minimal counterexample to $\Psi_2\ge A^{-1}\chi^{-C}$, with $C>3$ and $p=C/3$. Take a Hermitian Pauli $P$, and let $i_\pm$ count the terms with $Ps_i=\pm s_i$ and $i_0$ the terms with $\langle s_i|P|s_i\rangle=0$.
- For $i\in I_0$, $\Pi_\pm s_i$ is $2^{-1/2}$ times a stabilizer state. So $\Pi_\pm f$ has rank at most $k_\pm=i_\pm+i_0$.
- If $i_+,i_-\ge1$, both projections are nonzero: if one vanished, $f$ would have rank $<k$.
- By the single-Pauli splitting law [[S41165]](3) and the parallel-sum minimum ([[S46860]](4)), $\Psi_2(f)\ge A^{-1}(k_+^p+k_-^p)^{-3}$.

So a minimal counterexample satisfies $k_+^p+k_-^p>k^p$ for every $P$ with $i_+,i_-\ge1$. In particular:
- $i_0=0$ is impossible (superadditivity of $x^p$). Every Pauli that is an eigen-operator of all terms has one sign on all of them.
- If $P$ isolates one term, then $i_0+1>(p(k-1)^{p-1})^{1/p}$, about $1.36\,k^{2/5}$ at $C=5$.

**Why it stalls.** This is a vector-blind recursion: it uses only the ranks $k_\pm$. [[S41402]](2) is a barrier for every vector-blind multi-coset recursion over every isotropic $H$, single Paulis included. On the compressed chain of [[S40641]], every Pauli has $i_0\ge k-12n$, so the constraint above is met trivially. The same barrier covers the two-scale split of `README.md#02-split-fidelity`. Coset counting pays $m^{-3}$ and, for tight lists, $m\ge k2^{a^*}$ with $a^*=(2+\frac C2)\log_2k$. That gives degree $\ge3+3(2+\frac C2)>C$, so it can never close the induction.

### Consequence for the claim

Tightness ([[S46861]]) and splitting (S41400(3), [[S41165]](3)) are both vector-blind once the far-sum error is paid. A proof of SRE_5 on tight lists needs a vector-aware input, as the Description of [[S41402]] says. The candidates are:
1. the actual coset masses $p_\alpha=\|P_{\mathcal C_\alpha}f\|^2$ for a minimal decomposition;
2. off-diagonal Pauli interference;
3. the structure of the linear dependencies among the terms.

### Plan for runs 137-139

- (a) *Mass-aware Pauli choice.* For a tight minimal decomposition, show there is a Pauli $P\in L(s_i)\cap L(s_j)$ with opposite signs on two terms, with $i_0$ small *weighted by* $|c_i|^2$. Then $\|\Pi_+f\|^2$ and $\|\Pi_-f\|^2$ are both bounded below, and the induction uses $w_\pm$ instead of rank only.
- (b) *Test first.* Compute $\Psi_2$ on vectors in the span of the compressed chain of [[S40641]] at small $s$, with the minimum over the span found numerically. If those vectors already have $\Psi_2\ge s^{-4}$, the barrier list is not a counterexample, and that is where a vector-aware argument must look.
- If (a) and (b) give nothing by run 139, close as `[attempts] S43108` under the six-run rule.

# 04-chain-span-numerics

## Psi_2 on spans of the compressed chain (run 137; numerics)

Script: `chain_psi2.py` in this directory, run through `scripts/run_capped.py --gib 2`.
- It computes $\Psi_2$ exactly by a Walsh–Hadamard transform over every shift.
- Sanity checks are asserted in the script: a stabilizer state gives $1$, and $T^{\otimes n}$ gives $(3/4)^n$.
- It minimizes over unit vectors of the span of the [[S40641]] list $(1,B_1,\dots,B_L)$, with random linear forms $\ell_j$, by L-BFGS from random starts. That gives an upper bound on the true minimum, not a certified one.

| $n$ | $L$ | $s$ | $\lambda_{\min}(G)$ | min $\Psi_2$ found | $\log_2(1/\Psi_2)/\log_2s$ | $s^{-5}$ |
|---|---|---|---|---|---|---|
| 6 | 3 | 4 | $6.5\cdot10^{-2}$ | $0.2222$ | $1.085$ | $9.8\cdot10^{-4}$ |
| 10 | 7 | 8 | $3.9\cdot10^{-3}$ | $0.03574$ | $1.602$ | $3.1\cdot10^{-5}$ |

The restarts agree to three digits (six restarts at $n=10$, range $0.0357$ to $0.0369$).

**Reading.**
- The list that drives the barrier [[S41402]](2) has exponentially small $\lambda_{\min}$. Its near-null combination is a single phase, $1-\beta\sum_k\alpha^{k-1}B_k=\alpha^L\psi_L$, which has $\Psi_2=1$.
- The worst vectors of its span sit at degree about $1.6$, far below the degree $3.4$ of the rank-two tensor powers ([[S41480]]), let alone $5$.
- So the barrier list is hard for vector-blind *recursions*, not for $\Psi_2$. Any proof must see why ill-conditioning in a decomposition does not lower $\Psi_2$. Here the cause is that the null direction is itself a stabilizer state.

**A vector-aware principle this suggests (not proved).** If a decomposition is ill-conditioned because a short combination of its terms is close to a stabilizer state $\sigma$, rewrite $f$ using $\sigma$. This lowers the rank or improves conditioning.
- This is the exchange step that stalled on [[S43106]]: "stabilizer states inside a span can all be poor witnesses" ([[S46340]]).
- For $\Psi_2$ only the *code* containing the near-null combination matters, not a single witness. The coset splitting of S41400(3) can use that code directly.

Plan for run 138: state this as a lemma.
- Let $\sum_{i\in S}c_is_i=\epsilon\sigma$ with $\|c_S\|=1$ and $\epsilon$ small.
- Then $f$ has a decomposition of length $k-1$ up to an error of norm $\epsilon\|c\|_\infty^{-1}$.
- The Lipschitz bound [[S42222]] for $\Psi_2$ then passes the induction across the error.

Check first whether that loses more than the $k^{-C}$ slack. If it does, close at run 139.

# 05-near-null-exchange

## Near-null exchange (run 138; notes)

Setting: $f=\sum_{i\le k}c_is_i$ is a unit vector with $\chi(f)=k$, and SRE_C holds below rank $k$ with constant $A$. By [[S42222]], $|\Psi_2(v)-\Psi_2(w)|\le8\|v-w\|$ for unit $v,w$.

### The exchange

Let $u=\sum_ia_is_i$ with $\|a\|=1$ and $\|u\|=\epsilon$; this is a near-null direction of the Gram matrix, $\epsilon^2\ge\lambda_{\min}(G)$. For any $j$ with $a_j\ne0$, put
$$f'=f-\frac{c_j}{a_j}u=\sum_{i\ne j}\Big(c_i-\frac{c_ja_i}{a_j}\Big)s_i,\qquad\chi(f')\le k-1,\qquad\|f-f'\|=\frac{|c_j|}{|a_j|}\epsilon .$$
The stabilizer state $\sigma$ of run 137 is not needed: any near-dependency drops a term. Put $\delta_j=|c_j|\epsilon/|a_j|$. If $\delta_j\le\frac14$, Lipschitz plus renormalisation (which costs another $2\delta_j$) give
$$\Psi_2(f)\ \ge\ A^{-1}(k-1)^{-C}-24\,\delta_j .$$
This is at least $A^{-1}k^{-C}$ when $\delta_j\le\frac{C}{24A}k^{-C-1}$, since $(k-1)^{-C}-k^{-C}\ge Ck^{-C-1}$.

**Lemma R (robust minimality).** A minimal counterexample to SRE_C has $\delta$-approximate rank $k$ with $\delta=\frac{C}{24A}k^{-C-1}$. For every length-$k$ decomposition and every near-dependency $a$, $\min_j|c_j|\epsilon/|a_j|>\delta$.

This is [[S42222]] applied once. It is too thin to card alone.

### Why it does not close the tight case

Write $c=ta+c_\perp$ with $c_\perp\perp a$. Then $f=tu+\sum_i(c_\perp)_is_i$, and the near-null part of $f$ has norm $|t|\epsilon$.
- If $c_\perp$ is small, then $c_j/a_j\approx t$ for every $j$, so $\delta_j\approx|t|\epsilon$, which is the mass of $f$ along $u$. That mass need not be small: it can be a constant.
- So the exchange removes only near-dependencies that $f$ *does not use*. In those cases $f$ is close to the span of a better-conditioned sublist, and the list witness already applies.
- When $f$ puts constant mass on a near-null direction, Lemma R gives nothing. That is exactly the ill-conditioned case that the vector-blind barrier [[S41402]] isolates.

On the compressed chain this case is harmless (run 137) only because $u$ is itself a stabilizer phase: $f$'s mass along $u$ then sits on one stabilizer state, and coset splitting along the code of $u$ separates it.

### What would be needed

A lemma that, whenever $f$ has constant mass on a near-null $u$ of a minimal decomposition, makes $u/\epsilon$ (a vector of rank $\le|S|$) a large-$\Psi_2$ piece that splits off from $f$. That is, a vector-aware splitting
$$\Psi_2(f)\ \gtrsim\ \|tu\|^8\,\Psi_2(u/\|u\|)+\|f-tu\|^8\,\Psi_2\Big(\frac{f-tu}{\|f-tu\|}\Big)$$
with polynomial loss. For orthogonal pieces in different cosets this is S41400(3). For pieces that are not coset-separated it fails in general: $\Psi_2$ is not superadditive in this sense (the Kerdock multiplexer of [[S41402]](1) is sharp only for coset-separated pieces). I found no route to such a splitting in this run.

### Status

Five runs (134-138) and no card. Run 139 is the sixth. Unless something new appears, it closes the claim as `[attempts] S43108` with lines for:
- the qubit budget (duplicate of S46660 / S41400(5));
- Pauli sign splits and coset counting (barrier S41402);
- the chain numerics;
- the near-null exchange (Lemma R).
