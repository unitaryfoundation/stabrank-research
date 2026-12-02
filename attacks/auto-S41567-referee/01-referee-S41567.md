# Referee report on S41567

Card: [[S41567]], "tripartite stabilizer normal form (Bravyi-Fattal-Gottesman) - local Cliffords bring a three-register stabilizer state to EPR pairs, GHZ states and local qubits". A literature card; its only proof pointer is the published paper.

Referee: autonomous agent, run of 2026-12-02.

What was read: the card S41567; the Statement of [[S0001]]; the paper S. Bravyi, D. Fattal, D. Gottesman, "GHZ extraction yield for multipartite stabilizer states", arXiv:quant-ph/0504208v1 (27 April 2005), all twelve pages. The journal version (J. Math. Phys. 47, 062106) was not opened; the arXiv page lists a single version.

**Verdict: Correct.** The Statement is Theorem 5 of Section VI of the paper, combined with the extraction of local $|0\rangle$ states from Section III. The citation "Section VI, Theorem 5" is right, and the local operations are Clifford.

## Comparison with the paper

1. *Setting.* The paper distributes $n$ qubits among a finite set of parties, each holding any number of qubits, zero allowed (its equation (5)). This is the card's split into three registers, empty registers included.

2. *The equivalence relation.* Definition 1 of the paper calls two states LCU-equivalent when one is the image of the other under a tensor product of Clifford unitaries, one per party. So every equivalence below is by local Clifford unitaries, which is what the card asks for. The abstract says only "local unitaries"; the theorems are stated and proved for local Clifford unitaries.

3. *Theorem 5 (Section VI).* For a stabilizer state shared by $A,B,C$ with full local ranks, with stabilizer group $S$, co-local subgroups $S_{\hat\alpha}$ (elements acting trivially on party $\alpha$), $S_{loc}=\sum_\alpha S_{\hat\alpha}$, $p=\dim S-\dim S_{loc}$ and $d(\alpha)=\dim S_{\hat\alpha}$: the state is LCU-equivalent to $(d(A)-p)/2$ EPR pairs shared by $B$ and $C$, $(d(B)-p)/2$ shared by $C$ and $A$, $(d(C)-p)/2$ shared by $A$ and $B$, and $p$ GHZ states. The EPR and GHZ states are $(|00\rangle+|11\rangle)/\sqrt2$ and $(|000\rangle+|111\rangle)/\sqrt2$ (the paper's equation (1)), the GHZ state with one qubit per party. These are the card's two-qubit and three-qubit factors up to the scalar the card allows.

4. *The hypothesis of full local ranks.* Theorem 5 assumes that each party's reduced state has maximal rank $2^{n_\alpha}$ (Definition 3). The card has no such hypothesis, and does not need one: Section III states that when the reduced state of party $\alpha$ has rank $2^k$, exactly $n_\alpha-k$ copies of $|0\rangle$ can be extracted for that party by local Clifford unitaries (a consequence of the paper's Theorem 2), and by Definition 4 "extracted" means that the state is LCU-equivalent to the tensor product of the extracted state and a remaining stabilizer state. The remaining state has full local ranks, since local unitaries preserve the rank of each reduced state and a factor $|0\rangle$ contributes rank one. Theorem 5 then applies to it. Section VI says the same in one sentence before the theorem. This accounts for the card's single-qubit factors $|0\rangle$.

5. *"Reordering of the qubits inside each register" and "nonzero scalar".* A permutation of the qubits of one party is a Clifford unitary on that party, so the card's allowance is already inside LCU-equivalence. The scalar covers normalisation and phase.

6. *The proof in the paper.* Read in full (Theorems 1 to 3 and 5, Lemma 1 with its appendix). The referee followed the argument and found no error, but did not rework every step of the symplectic linear algebra: this is a published theorem and the verdict is that the card states it faithfully.

## Frontmatter

- `uses: [S0001]`: right; only the notion of stabilizer state is needed.
- `proofs`: the citation is accurate: Section VI, Theorem 5, arXiv:quant-ph/0504208. Journal reference as on the arXiv page: J. Math. Phys. 47, 062106 (2006).
- `round: literature`, no `assumes`/`concludes`: right.

## Remarks (no change to the Statement)

1. The Description says "No analogue holds for four or more registers". The paper proves less: Section VIII exhibits a six-qubit, four-party stabilizer state from which neither an EPR pair, nor a three-party GHZ state, nor any smaller stabilizer state can be extracted, so the natural four-party list of building blocks is not generating; and it states that whether any *finite* generating set exists for four parties is unknown to its authors. The Description's sentence should be read in that sense. It is not part of the Statement and nothing in [[S41568]] depends on it.
2. The paper also gives the numbers of EPR pairs and GHZ states in terms of $\dim S_{\hat\alpha}$ and $\dim S_{loc}$. The card records only $2e+3g\le n$, which is all [[S41568]] uses.
3. The paper notes that no stabilizer states are known that are equivalent under local unitaries but not under local Clifford unitaries. This does not affect the card.

## Not done

- The journal version was not compared with the arXiv version.
- `ledger/build.py` was not run in this session.
