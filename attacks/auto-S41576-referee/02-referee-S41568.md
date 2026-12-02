# Referee report: S41568 (extra card, used by S41576)

Card: `ledger/cards/S41568-spectral-rank-bound-chi-at-least-2-to-minus-n-over-3-times-phi.md`

Lemma: if a spectral point $\phi$ has $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, then $\phi(s)\le2^{n/3}$ on $n$-qubit stabilizer states and $\chi(\psi)\ge2^{-n/3}\phi(\psi)$.

Refereed because S41576 lists it in `uses` and it is declared `proved` with an empty `referees` list.

**Verdict: Correct.** (Given the literature card S41567, which I did not referee.)

## What I read

- The card S41568 (Statement, Description, Evidence, History).
- `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 1 and 2 (the proof), and the rest of the file for context.
- Statements of S0001, S41561 (definition of spectral points), S41567 (tripartite normal form, literature).
- I did not open the Liu-Zhou PDF or the Bravyi-Fattal-Gottesman paper.

## The proof, step by step

Definition used (S41561). A spectral point $\phi$ on $S$ maps tensors on $S$ to $\mathbb R_{\ge0}$, is monotone under restriction ($U=(\bigotimes_aL_a)V$ implies $\phi(U)\le\phi(V)$), has $\phi(0)=0$, $\phi(1)=1$, is additive under $\oplus$ and multiplicative under $\otimes$, both taken party by party.

**(P1) Invariance; value $1$ on product vectors.** If $U=(\bigotimes_aL_a)V$ with all $L_a$ invertible, each tensor is a restriction of the other, so $\phi(U)=\phi(V)$. A nonzero scalar is an invertible local map at one party. A nonzero product vector $\bigotimes_av_a$ is the image of the scalar tensor $1$ under $L_a:1\mapsto v_a$, and $1$ is its image under functionals $\lambda_a$ with $\lambda_a(v_a)=1$. So $\phi=1$ on it. Correct.

**(P2) Subadditivity in a common space.** For $U,V\in\bigotimes_aV_a$, the tensor $U\oplus V\in\bigotimes_a(V_a\oplus V_a)$ is $\iota_1U+\iota_2V$ with $\iota_1,\iota_2$ the two block embeddings. The maps $L_a(x,y)=x+y$ give $(\bigotimes_aL_a)(U\oplus V)=U+V$, with no cross terms because each summand lies in one block. So $\phi(U+V)\le\phi(U\oplus V)=\phi(U)+\phi(V)$. Correct. By induction it holds for $r$ summands.

**Step 1: $\phi(s)\le2^{n/3}$.** By S41567 there are unitaries $U_A,U_B,U_C$, one per register, such that $(U_A\otimes U_B\otimes U_C)s$ is, up to a nonzero scalar and a reordering of qubits inside each register, a tensor product of $e$ pairs $|00\rangle+|11\rangle$ shared by two registers, $g$ triples $|000\rangle+|111\rangle$ with one qubit in each register, and single-qubit states $|0\rangle$. I checked each use:

- The unitaries and the reordering inside a register are invertible local maps, so by (P1) $\phi(s)$ equals $\phi$ of the product. Only invertibility is used; that the unitaries are Clifford is not needed here.
- Read as tensors on $S$: a pair shared by registers $a,b$ is $E_{ab}$, a triple is $G$, a single qubit $|0\rangle$ is a product vector. The party-by-party tensor product of these pieces has $V_A=(\mathbb C^2)^{\otimes n_A}$ and so on, which is the reading of an $n$-qubit vector fixed in S41561. So multiplicativity applies: $\phi(s)=\phi(E_{AB})^{e_{AB}}\phi(E_{BC})^{e_{BC}}\phi(E_{CA})^{e_{CA}}\phi(G)^g$.
- $\phi(G)\le2$ by (P2) and (P1): $G$ is a sum of two product vectors. The three pair values are at most $2^{2/3}$ by hypothesis; all three pairs of registers are covered by the hypothesis.
- Counting qubits, $2e+3g\le n$ with $e=e_{AB}+e_{BC}+e_{CA}$. Hence $\phi(s)\le(2^{2/3})^e2^g=2^{(2e+3g)/3}\le2^{n/3}$. Recomputed; correct.

**Step 2: $\chi(\psi)\ge2^{-n/3}\phi(\psi)$.** Let $\psi=\sum_{i\le r}c_is_i$ with $r=\chi(\psi)$, $\psi\ne0$; by minimality all $c_i\ne0$. Then $\phi(\psi)\le\sum_i\phi(c_is_i)=\sum_i\phi(s_i)\le r\,2^{n/3}$ by (P2), (P1), Step 1. All $s_i$ are read with the same split into registers. Correct.

**Step 3: tensor powers.** $\psi^{\otimes N}$ is a vector on $nN$ qubits. Grouping the $N$ copies of each register is a permutation of qubits, which does not change $\chi$. As a tensor on $S$ it is the party-by-party $N$-th power, so $\phi(\psi^{\otimes N})=\phi(\psi)^N$, and Step 2 with $nN$ qubits gives $\chi(\psi^{\otimes N})\ge2^{-nN/3}\phi(\psi)^N$. Correct.

The Statement is exactly what is proved: any $S\supseteq\{A,B,C\}$, any split of $n$ qubits (balanced or not), every stabilizer state, every nonzero $\psi$, every $N\ge1$.

## Frontmatter

- `uses: [S0001, S41561, S41567]`: exactly what the proof invokes.
- Declared status: S0001 `stated` (definition), S41561 `stated` (definition), S41567 `proved`, `referees: []`, round `literature` (Bravyi, Fattal, Gottesman, J. Math. Phys. 47, 062106 (2006), arXiv:quant-ph/0504208).
- `proofs`: the round-64 file (Section 2 holds the proof) and the literature pointer to Liu-Zhou eq. (2). Fine.
- No `assumes`/`concludes`; right, it is not a reduction.

## Remarks

1. The only input that is not proved inside the repository is S41567. Its Evidence says the carding agent did not open the paper. From memory, the abstract of arXiv:quant-ph/0504208 states that a stabilizer state shared by three parties is converted by local unitaries into singlets, GHZ states and local one-qubit states, within a framework of local Clifford operators. That matches the Statement of S41567 (a singlet is a local Pauli image of $|00\rangle+|11\rangle$). I could not confirm the theorem number "Section VI, Theorem 5". This is recollection, not a check.
2. S41568 needs less than S41567 states: local invertible maps suffice, Clifford is irrelevant.
3. An empty register is allowed (the state is then bipartite or local); the argument is unchanged.

## Not done

- S41567 was not refereed and the Bravyi-Fattal-Gottesman paper was not opened (no access from here). The verdict is conditional on it.
- I did not compare with Liu-Zhou eq. (2) in `2611.01073v1.pdf`.
- I did not check the Description's side remarks (S41572, S41573, the round-48 comparison).
