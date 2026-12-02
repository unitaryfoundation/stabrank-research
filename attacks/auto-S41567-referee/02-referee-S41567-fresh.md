# Fresh referee report on S41567 (tripartite stabilizer normal form, Bravyi-Fattal-Gottesman)

Date: 2026-12-02. Independent of `01-referee-S41567.md`, which I did not open.

## What I read

- `ledger/README.md`, lines 1-100 (sections "A card" and "Statuses").
- Card `ledger/cards/S41567-tripartite-stabilizer-normal-form-BFG.md`: frontmatter, Statement and Description only (lines 1-27). I did not read its History.
- The paper: arXiv:quant-ph/0504208v1 (27 Apr 2005), all 12 pages, from the saved PDF. Pages 1-6: introduction, Section II (notation, LCU-equivalence), Section III (Definitions 1-4, Theorems 1 and 2, Lemma 1), Section IV (Theorem 3). Pages 7-12: Section V (Theorem 4, Lemma 2, Corollaries 1 and 2), Section VI (Theorem 5), Section VII (lattices), Section VIII (four parties, Lemma 3), Appendix (Lemma 4, proof of Lemma 1).

I read only the arXiv version 1. I did not see the journal version.

**Verdict: Correct.**

The Statement is the general three-party result that the paper states in the first sentence of Section VI (the only phrase I quote: "any tripartite stabilizer state is LCU-equivalent to a collection of states from the set" $E_3=\{|0\rangle,|\Psi^+\rangle,|\Psi_3^+\rangle\}$). Theorem 5 proves it for states with full local ranks, and the paper's own Theorem 2 removes that hypothesis (point 3). One step in the written proof of Theorem 5 is not justified as written; it is repaired in two lines from facts the paper proves (point 6). The repair does not change the statement.

## Point 1. Which theorem, where, hypotheses and conclusion

The three-party result is Theorem 5 in Section VI, "Tripartite stabilizer states" (page 8 of v1). The card's citation "Section VI, Theorem 5" is right for the arXiv version. I could not check that the journal version keeps the same numbering.

Hypotheses. $|\Psi\rangle$ is an $n$-qubit stabilizer state shared by three parties $M=\{A,B,C\}$, and it has full local ranks (Definition 3: every local subgroup $S_\alpha$ is trivial; equivalently the reduced state of party $\alpha$ has rank $2^{n_\alpha}$).

Notation. $S\subseteq G^n=\mathbb F_2^{2n}$ is the stabilizer group written as a self-dual subspace. $S_{\hat\alpha}=\{g\in S: g_\alpha=0\}$ is the co-local subgroup (stabilizers acting trivially on party $\alpha$). $S_{\mathrm{loc}}=\sum_\alpha S_{\hat\alpha}$, $p=\dim S-\dim S_{\mathrm{loc}}$, $d(\alpha)=\dim S_{\hat\alpha}$.

Conclusion. $|\Psi\rangle$ is LCU-equivalent to a collection of $(d(A)-p)/2$ EPR pairs shared by $B$ and $C$, $(d(B)-p)/2$ EPR pairs shared by $C$ and $A$, $(d(C)-p)/2$ EPR pairs shared by $A$ and $B$, and $p$ copies of the three-party GHZ state.

The theorem is sharper than the card: it gives the numbers of each block in terms of $S$. The card only asserts existence of the decomposition, which is weaker and follows.

The general statement without the rank hypothesis appears twice in the paper as prose: as "Result 1" in the introduction (there with the weaker word LU) and as the opening sentence of Section VI (with LCU, and with $|0\rangle$ in the list of blocks).

## Point 2. Notion of equivalence

Clifford unitaries, as the card says. Definition 1 (Section II.B, page 3): two $M$-party stabilizer states are LCU-equivalent when $|\Psi'\rangle=\bigotimes_{\alpha\in M}U_\alpha|\Psi\rangle$ with each $U_\alpha$ in the Clifford group $Cl(n_\alpha)$ of the qubits of party $\alpha$. The Clifford group is defined on page 2 as the unitaries that map Pauli operators to Pauli operators up to sign under conjugation. Theorem 5 and all the results it uses (Theorems 2 and 3, Lemma 1) are stated for LCU-equivalence.

The abstract and "Result 1" use the weaker phrase "local unitaries" (LU). That is only a weaker way of quoting the same theorem. The card states the stronger, Clifford form, and that is what Theorem 5 proves.

## Point 3. Hypotheses missing from the card

Theorem 5 assumes full local ranks. The card does not. The paper supplies the reduction in two places.

- Page 3, the paragraph after Definition 3: if the reduced state of party $\alpha$ has rank $2^k$ then $\dim S_\alpha=n_\alpha-k$, and $n_\alpha-k$ copies of $|0\rangle$ can be extracted for each $\alpha$ by local Clifford unitaries; the paper says this follows from Theorem 2 with $S'=S_\alpha$.
- Page 8, the sentence before Theorem 5: after extraction of all local $|0\rangle$ states one may consider only states with full local ranks.

The argument written out. Let $k_\alpha=\dim S_\alpha$, where $S_\alpha$ is the local subgroup (stabilizers supported on party $\alpha$ alone). Let $|\Psi'\rangle=\bigotimes_\alpha|0\rangle^{\otimes k_\alpha}$, with party $\alpha$ holding $k_\alpha$ of the qubits; its stabilizer group is $S'=\bigoplus_\alpha Z_\alpha$, where $Z_\alpha$ is spanned by the $\sigma^z$ on those qubits. Define $T:S'\to S$ linear, sending a basis of $Z_\alpha$ to a basis of $S_\alpha$ for each $\alpha$.

1. $T$ is injective, because the $S_\alpha$ have disjoint supports and so $\sum_\alpha S_\alpha$ is direct.
2. Condition (i) of Theorem 2: for $f,g\in S'$ both sides of $\omega(T(f)_\alpha,T(g)_\alpha)=\omega(f_\alpha,g_\alpha)$ vanish. The right side vanishes because $Z_\alpha$ is isotropic. The left side is $\omega$ of two elements of $S_\alpha$, and $S$ is isotropic.
3. Condition (ii) of Theorem 2: $(T\cdot S')_{\hat\alpha}=\bigoplus_{\beta\ne\alpha}S_\beta=T\cdot(S'_{\hat\alpha})$.

So Theorem 2 gives that $|\Psi\rangle$ is LCU-equivalent to $|\Psi'\rangle\otimes|\Psi''\rangle$. The remainder $|\Psi''\rangle$ has full local ranks: local unitaries preserve the rank of each party's reduced state, the rank for $|\Psi\rangle$ is $2^{n_\alpha-k_\alpha}$ by the fact on page 3, the $|0\rangle$ factors contribute rank $1$, so party $\alpha$'s reduced state of $|\Psi''\rangle$ has rank $2^{n_\alpha-k_\alpha}$ on $n_\alpha-k_\alpha$ qubits. Theorem 5 applies to $|\Psi''\rangle$, and the composition of the two local Clifford maps is a local Clifford map.

I find this complete. It rests on one fact the paper leaves as "one can easily check": the rank of $\rho_\alpha$ is $2^{n_\alpha-\dim S_\alpha}$. This is standard ($\rho_\alpha$ is $2^{-n_\alpha}$ times the sum of the signed Pauli operators of $S_\alpha$, a multiple of a projector of that rank).

There is no other hypothesis. In particular nothing is assumed about the sizes of the registers.

## Point 4. Building blocks

Equation (1), page 1: $|\Psi^+\rangle=(|0,0\rangle+|1,1\rangle)/\sqrt2$ and $|\Psi_3^+\rangle=(|0,0,0\rangle+|1,1,1\rangle)/\sqrt2$. These are the card's $|00\rangle+|11\rangle$ and $|000\rangle+|111\rangle$ up to the factor $1/\sqrt2$. The third block is the local one-qubit state $|0\rangle$, as in the card.

One qubit per party. Section IV defines the $m$-party GHZ state as a state of $m$ qubits, one for each party in $M$, with stabilizer generators $\sigma^x_1\otimes\cdots\otimes\sigma^x_m$ and $\sigma^z_\alpha\otimes\sigma^z_\beta$ indexed by pairs of parties. For $m=3$ this is the card's GHZ state with one qubit in each register. In Theorem 5 each EPR pair is "shared by" two named parties, one qubit each; the proof builds it from generators $\sigma^z\otimes\sigma^z$ and $\sigma^x\otimes\sigma^x$ across $A$ and $B$ with $C$ holding nothing.

Register sizes. Equation (5): $n=\sum_\alpha n_\alpha$ with $n_\alpha\ge0$, and the introduction says each party may hold an arbitrary number of qubits. Empty registers are allowed, with the convention $S_\alpha=0$ and $S_{\hat\alpha}=S$ when $n_\alpha=0$ (after Definition 2). I checked that Theorem 5 is consistent when $C$ is empty: then $S_{\hat C}=S$, $S_{\hat A}=S_B=0$, $S_{\hat B}=S_A=0$, $p=0$, and the theorem gives $n/2$ EPR pairs between $A$ and $B$, the known bipartite normal form.

## Point 5. Scalar and reordering

Both are covered, and both clauses only make the card's claim weaker.

Reordering. A "collection" of blocks in the paper is a tensor product $|\Psi'\otimes\Psi''\rangle$ in the sense of Definition 4: each party's $n_\alpha$ qubits are split into two subsets, and the proof of Theorem 2 says the split $\{1,\dots,n_\alpha\}=A_\alpha\cup B_\alpha$ is into arbitrary subsets of the right sizes. So the paper's equivalence already identifies states that differ by a permutation of the qubits inside a register. In any case such a permutation is a product of swap gates, hence a Clifford unitary on that register, and can be absorbed into $U_\alpha$. The card's clause is harmless and in fact redundant.

Scalar. Definition 1 is an equality of normalised state vectors. In the proof of Theorem 2 two states with the same stabilizer group are identified up to a Pauli operator, which is a local Clifford; an overall phase is left implicit there. The card's blocks are unnormalised ($|00\rangle+|11\rangle$ without $1/\sqrt2$), so a scalar is needed, and "up to a nonzero scalar" absorbs both the normalisation and the phase. The ledger's S0001 does not fix a normalisation for stabilizer states, so the clause is the right one.

## Point 6. The proof

I read the proofs of Theorem 5, Theorem 3, Theorem 2, Lemma 1 and Lemma 4 and checked the steps listed below. I followed all of them. One step of Theorem 5 is not justified as written.

Chain of dependencies: Theorem 5 uses Theorem 3 (extract $p$ GHZ states) and Theorem 2 (criterion for extraction). Theorem 2 uses Lemma 1 (local symplectic maps exist iff a linear map preserves the local forms and the co-local subspaces). Lemma 1 uses Lemma 4 (two families of vectors with the same Gram matrix and the same linear relations are related by a symplectic map).

Lemma 4. This is Witt's extension theorem for a symplectic space over $\mathbb F_2$: the map $f_j\mapsto f'_j$ is a well-defined isometry between two subspaces and extends to the whole space. The paper's proof by a parallel Gram-Schmidt procedure is a sketch, but the statement is a standard theorem. No problem.

Lemma 1, direction 2 to 1. Apply Lemma 4 party by party to the projections $f_{\alpha j}$, $f'_{\alpha j}$ of a basis of $S$ and its image. Condition (i) gives equal Gram matrices; condition (ii) gives equal linear relations (a combination projects to zero on $\alpha$ iff it lies in the co-local subspace). Correct.

Theorem 2. From $T:S'\to S$ one builds $R'$ ($S'$ on the chosen qubits, zero elsewhere) and $R=T\cdot S'$, gets a local symplectic $u$ with $R'=u\cdot R$ from Lemma 1, and notes that $Q=u\cdot S$ contains $R'$. Since $R'$ restricted to the chosen qubits is self-dual, the state with stabilizer $Q$ is pure on those qubits and factorises. Correct. Passing from the symplectic map $u_\alpha$ to a Clifford unitary uses the fact, stated on page 2, that every element of $Sp_2(n)$ is realised by a Clifford; the sign function $\epsilon$ is then fixed by a Pauli operator.

Theorem 3 (for $m\ge3$ parties, full local ranks). I checked: the pairing $\eta_\alpha$ between $\mathcal L_\alpha$ and $S_{\mathrm{ent}}$ is non-singular on both sides, so $\dim\mathcal L_\alpha=p$; the vectors $g_{\alpha\beta j}=g_{\alpha j}+g_{\beta j}$ lie in $S$; $\mathcal L_\alpha$ is isotropic (this is where $m\ge3$ is used); the shift (21) makes $S_{\mathrm{ent}}$ locally isotropic (I recomputed $\omega$ of the shifted vectors at one party and got $\Gamma^\alpha_{jk}+\Gamma^\alpha_{jk}=0$), and the shift is by an element of $S_{\mathrm{loc}}$ because $\sum_\alpha\Gamma^\alpha_{jl}=0$; the map $T$ from the GHZ stabilizer group respects the relations among the overcomplete generators and satisfies (i) and (ii) of Theorem 2. Correct. The upper bound (at most $p$ copies) is also correct.

Theorem 5. The proof extracts $p$ GHZ states by Theorem 3 and reduces to $p=0$, that is $S=S_{\mathrm{loc}}$. Three things are implicit in the reduction and all hold: the remainder keeps full local ranks (rank count as in point 3, a GHZ state has rank $2$ on each of its qubits); the remainder has $p=0$ (otherwise one more GHZ state could be extracted, against the upper bound of Theorem 3); each $d(\alpha)$ drops by $p$ (the paper's last sentence; it also follows from the formula $d(\alpha)=n-2n_\alpha$ below).

The unjustified step. For $p=0$ the paper says that full local ranks give $S_{\hat\alpha}\cap S_{\hat\beta}=0$ for $\alpha\ne\beta$ (true: the intersection is the local subgroup of the third party) and concludes that $S=S_{\hat A}\oplus S_{\hat B}\oplus S_{\hat C}$, equation (29). Pairwise trivial intersections of three subspaces do not make their sum direct. The GHZ state shows the danger: its three co-local subgroups are $\{0,\sigma^z_B\sigma^z_C\}$, $\{0,\sigma^z_A\sigma^z_C\}$, $\{0,\sigma^z_A\sigma^z_B\}$, pairwise disjoint, and their sum has dimension $2$, not $3$. Directness is used at the end of the proof, where the number of qubits in the extracted EPR pairs, $d(A)+d(B)+d(C)$, is said to equal $\dim S=n$.

Equation (29) is nevertheless true when $p=0$. Two repairs, each from facts in the paper:

- Rank count. Apply the page 3 fact to the bipartition into $\alpha$ and the other two parties merged. The local subgroup of the merged party is $S_{\hat\alpha}$, it has $n-n_\alpha$ qubits, and its reduced state has the same rank $2^{n_\alpha}$ as $\rho_\alpha$ because the global state is pure. So $d(\alpha)=n-2n_\alpha$ and $d(A)+d(B)+d(C)=3n-2n=n$. If $S=S_{\mathrm{loc}}$ then $\dim(S_{\hat A}+S_{\hat B}+S_{\hat C})=n$ equals the sum of the dimensions, so the sum is direct.
- Via equation (14). Suppose $a+b+c=0$ with $a\in S_{\hat A}$, $b\in S_{\hat B}$, $c\in S_{\hat C}$ not all zero. Then $b_A=c_A=:x$ and $x\ne0$ (if $x=0$ then $b$ and $c$ are local to one party, hence zero, and then $a=0$). Every $h\in S_{\hat B}$ commutes with $c$ and overlaps it only on $A$, so $\omega(x,h_A)=0$; likewise for $h\in S_{\hat C}$ against $b$; and $h\in S_{\hat A}$ has $h_A=0$. So $x$ is a nonzero element of $\mathcal L_A$, and (14) gives $p=\dim\mathcal L_A\ge1$, a contradiction.

The rest of the $p=0$ argument. With $R=S_{\hat C}$ and $\eta(f,g)=\omega(f_A,g_A)$ on $R$, non-singularity is proved correctly; it uses only $S=S_{\hat A}+S_{\hat B}+S_{\hat C}$ and $S_A=S_B=0$, not directness. A symplectic basis of $(R,\eta)$ gives the map $T$ from the stabilizer group of $\dim R/2$ EPR pairs on $AB$. I checked condition (i) at all three parties (at $B$ it follows from the one at $A$ because elements of $R$ commute and are supported on $A\cup B$) and condition (ii) ($R_{\hat A}=S_B=0$, $R_{\hat B}=S_A=0$, $R_{\hat C}=R$). The paper labels the second check "(i)" again; it is (ii). "Applying the same arguments to other pairs" is legitimate: the three maps combine into one map from the stabilizer group of all the EPR pairs onto $S_{\hat C}\oplus S_{\hat A}\oplus S_{\hat B}=S$; cross terms in condition (i) vanish because, for example, an element of $S_{\hat C}$ and an element of $S_{\hat B}$ commute and overlap only on $A$. With directness the map is a bijection onto $S$ and nothing is left over.

Consistency check of the counts: a product of $a$ pairs on $BC$, $b$ on $CA$, $c$ on $AB$ and $p$ GHZ states has $n_A=b+c+p$, $n=2(a+b+c)+3p$, so $(d(A)-p)/2=(n-2n_A-p)/2=a$, as the theorem says.

Summary for point 6: nothing is wrong; one inference is incomplete as written and is closed by the paper's own facts.

## Point 7. Four or more registers

What the paper does (Section VIII, pages 10-11).

- It recalls from Hein, Eisert and Briegel that for four one-qubit parties there are two irreducible stabilizer states, the four-party GHZ state and the state $|C_4\rangle$ (equivalent to the four-qubit linear cluster state). So already for four parties EPR pairs, GHZ states and local qubits are not enough.
- It asks whether $E_4=\{|0\rangle,|\Psi^+\rangle,|\Psi_3^+\rangle,|\Psi_4^+\rangle,|C_4\rangle\}$ generates all four-party stabilizer states, and answers no. The example is a six-qubit graph state $|\mathcal G\rangle$ split as $A=\{1,4\}$, $B=\{3,6\}$, $C=\{2\}$, $D=\{5\}$. Lemma 3 proves it is irreducible: no stabilizer state can be extracted from it by local Cliffords. The proof uses that every three-qubit reduced state of $|\mathcal G\rangle$ is maximally mixed (cited to an earlier paper of Bravyi, not proved here) and a short case check on the stabilizer elements supported on $A\cup B$.
- It states as open whether any finite generating set exists for four parties, and says the authors do not know.

The paper says nothing explicit about five or more parties.

Assessment of the Description's sentence "No analogue holds for four or more registers".

- Read as "EPR pairs, GHZ states and local qubits do not suffice for four registers": accurate, and supported by the paper ($|C_4\rangle$ and $|\mathcal G\rangle$).
- Read as "there is no finite normal form of any kind for four or more registers": too strong for this paper, which leaves exactly that question open.
- "Or more": not in the paper. It follows from the four-party examples by giving the extra registers no qubits (the paper allows $n_\alpha=0$), but that is my inference.

The sentence is acceptable as motivation if "analogue" is read in the first sense. A more exact wording would be: for four registers EPR pairs and GHZ states no longer suffice, and the paper leaves open whether any finite list of building blocks does. This concerns the Description only and does not affect the verdict on the Statement.

## Point 8. Restrictions

- Qubits only. The whole framework is the Pauli group on qubits and the binary symplectic space $\mathbb F_2^{2n}$. The card is about qubits, so this matches.
- Pure stabilizer states only (a self-dual subspace $S$ with a sign function). Mixed stabilizer states appear only in a remark after Theorem 5 about an alternative proof. The card is about a stabilizer state vector, so this matches.
- No restriction on $n$ and none on the register sizes; $n_\alpha\ge0$ is arbitrary (equation (5)).
- Theorem 3 needs at least three parties; Theorem 5 is the case of exactly three.
- The date line "August 3, 2018" on page 1 is a compilation artefact; the arXiv stamp is 27 Apr 2005.

Nothing restricts the result in a way the card ignores.

## Remarks

1. The card is weaker than the paper in one respect and this is fine: it drops the formulas for the numbers of blocks. If a later card needs them, they are $(d(\alpha)-p)/2$ pairs opposite party $\alpha$ and $p=\dim S-\dim S_{\mathrm{loc}}$ GHZ states, for the full-rank part, with $d(\alpha)=n-2n_\alpha$ there.
2. The card's proof pointer names "Section VI, Theorem 5". Strictly, Theorem 5 has the full-local-ranks hypothesis, and the card's Statement is Theorem 5 together with the extraction of local $|0\rangle$ states by Theorem 2 (page 3 and the sentence before Theorem 5). The pointer to Section VI covers both. A coordinator may wish to add "with Theorem 2" to the Evidence.
3. The incomplete inference in the proof of Theorem 5 (pairwise disjoint co-local subgroups, hence a direct sum) is recorded in point 6 with two repairs. Whether the journal version words this step differently I do not know.
4. The Description's count $2e+3g\le n$ is immediate from the Statement.
5. The Description's last sentence about four or more registers is accurate only in the narrow reading; see point 7.
6. The paper notes after Theorem 5 that the numbers of EPR pairs per pair of parties and of GHZ states are invariants even under arbitrary local unitaries. The card does not claim uniqueness, so this is extra.

## Not done

- I did not read the journal version (J. Math. Phys. 47, 062106) and cannot confirm that its theorem and section numbers agree with arXiv v1, or that the bibliographic data in the card (volume, article number, year) are right.
- I did not re-derive Lemma 4 from the paper's Gram-Schmidt sketch; I accepted it as Witt's extension theorem.
- I did not verify the proposition in Section VIII that every three-qubit reduced state of $|\mathcal G\rangle$ is maximally mixed (the paper cites it), nor the list of stabilizer elements used in Lemma 3. These concern only the Description's remark on four parties.
- I did not check later literature on whether a finite generating set exists for four parties.
- I did not check any card that uses S41567 (for example S41568), nor the definition card S0001 beyond the one-paragraph definition shown at the top of its object index.
- No computation was run. I did not test the theorem on examples beyond the hand checks named above (GHZ state, empty third register, block counts of a product).
