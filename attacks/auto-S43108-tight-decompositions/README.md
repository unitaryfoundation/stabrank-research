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

- Run 138 (end): `05-near-null-exchange.md`. Any $\epsilon$-near-dependency drops a term at cost $|c_j|\epsilon/|a_j|$. By [[S42222]], a minimal counterexample is therefore robustly minimal (Lemma R, too thin to card). It does not touch the case where $f$ puts constant mass on a near-null direction, which is the case the barrier [[S41402]] isolates. Fifth run with no card; run 139 closes the claim unless something new appears.
- Run 138: started on the near-null exchange lemma (`04-chain-span-numerics.md`, plan for run 138).
- Run 137 (end): `04-chain-span-numerics.md`. The minimum of $\Psi_2$ over the [[S40641]] chain span is $0.0357$ at $s=8$ (degree $1.60$) and $0.222$ at $s=4$. The barrier list of [[S41402]] is harmless for $\Psi_2$: its near-null direction is a stabilizer phase. Next: a near-null exchange lemma with the Lipschitz bound [[S42222]]. Fourth run with no card.
- Run 137: started plan (b) of `03-splits-are-vector-blind.md`, the numerical test of $\Psi_2$ on spans of the [[S40641]] compressed chain.
- Run 136 (end): `03-splits-are-vector-blind.md`. The Pauli sign-split induction is correct: a minimal counterexample has $k_+^{C/3}+k_-^{C/3}>k^{C/3}$ for every sign-separating Pauli. But it is vector-blind, so the barrier [[S41402]](2) covers it, and the two-scale split too: coset counting gives degree $\ge3+3(2+C/2)>C$. Not carded. Next: a mass-aware Pauli choice, and a numerical test of the [[S40641]] chain span. Third run with no card.
- Run 136: started on the two-scale split (`02-split-fidelity.md`, Next). I am also checking exact Pauli sign splits, which carry no $2^{-a/2}$ error.
- Run 135 (end): `02-split-fidelity.md`.
  - The code-weight bound is S41400(3). S41400(5) already reduces to $O(s\log s)$ qubits, so Lemma B adds nothing.
  - Combining coset splitting with the fidelity floor gives a coset-counting criterion for SRE_5.
  - Model chains $|{+}^i0^{k-i}\rangle$ pass through the list witness ($\lambda_{\min}\ge0.17$, degree 4).
  - What is left is tight lists that are ill-conditioned at every scale. Next: a one-shot two-scale split, where the power-mean loss is paid once.

  No card yet.
- Run 135: started step 2. The tool is the *code-weight bound* $\Psi_2(f)\ge2^{-N}\|\Pi_{\mathcal C}f\|^8$ for any code $\mathcal C$ of dimension $2^N$ (power mean over its stabilizer group). Searching the ledger for it first.
- Run 134: duplicate check. Lemma B is the mechanism of the greedy merge bound in [[S46660]]: merging classes across pairing rank below $\tau$ gives codimension at most $(m-1)(\tau-1)$. So Lemma B is not carded alone. A card is worth writing only if step 2 turns the hierarchical budget into a weighted one, which [[S46660]] does not do.
- Run 134: claim opened. Lemma B is drafted. Before carding it, search the ledger for an existing hull or qubit-budget lemma. Step 2 is next.
