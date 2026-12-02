# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s0321

## Referee report: S0321

Card: S0321, gamma(3,3) = 3; psi_{3,3} has exactly two three-term decompositions (computation, declared `proved`, priority archived).
Date: 2026-12-02.
Referee: fresh-context subagent of vprusso's run.

Statement under review, verbatim:

> $\gamma(3,3)=3$, and $\psi_{3,3}=W_3\otimes W_3$ has exactly two decompositions with three terms, the two forms of the block identity of [[S0318]].

### What was checked

Sources read: `ledger/README.md`; the card; its `uses` cards S0001, S0004, S0301, S0318 (refereed); S0373 (refereed, Lean-checked); the prover's notes `writeup/series/06b_two_w_states.tex` (Table 1 row (3,3), rank-2 exclusion) and `06e_w_product_additive.tex` (Theorem `thm:34` and its proof, the reduction `eq:reduce`); the scripts `w_tensor_w_data/exclude.py`, `exact_check.py`, `w_product_additive_data/show33.py`, `gamma_3b_data/exact_rank3_34.py` with its README and `results/exact_rank3_gg_2_3.json`; the list `structured_rank/results/analysis_psi33.json` (count 2, coefficients (1, 1/2, 1/2) and (-1, 1/2, 1/2)); the independent check `verify_w3w3_s0321.py`, its README, its log, and `stabilizer_test` with `f2_basis` in `attacks/auto-S0332-referee-spanning-sets/verify_spanning_s0332.py`.

Arguments checked by hand (not only the code):

- Step A. If $\psi = c_1 s_1 + c_2 s_2$ and some $s_j$ is not a basis vector, its stabilizer group (2^6 signed Hermitian Paulis, each squaring to the identity) contains an element with nonzero $X$ part, $Q s_1 = \eta s_1$ with $\eta = \pm 1$, and $(1 - \eta Q)\psi/2 = c_2 (1 - \eta Q) s_2/2$ is zero or a multiple of a stabilizer state. If both are basis vectors, $|\mathrm{supp}\,\psi| \le 2 < 9$. Both signs and all $a \ne 0$ are tested, so the lemma is a valid rank-2 exclusion. The convention $i^{a\cdot b} X^a Z^b$ is Hermitian and `pauli_apply` implements $(X^a Z^b w)(x) = (-1)^{b\cdot(x \oplus a)} w(x \oplus a)$ correctly.
- Step C. The generator runs over reduced-echelon bases (pivot columns, free bits only in later non-pivot columns), one offset per coset, $l \in \mathbb Z_4^d$, and $q \in \mathbb F_2^{\binom d2}$; the total is $2^n \sum_d \binom nd_2 2^{d(d+1)/2} = 2^n \prod_{j \le n}(2^j + 1)$. Entry 1 at the offset makes distinct rows distinct rays. `stabilizer_test` is complete (the class $l\cdot t + 2q(t)$ is invariant under $\mathrm{GL}(d, \mathbb F_2)$ and under shifts of the base point, so the choice of reduced basis and of `supp[0]` is immaterial) and sound (the normal form is the image of $|+\rangle^{\otimes d}$ under $S$, $CZ$, $CNOT$, and $X$ gates).
- Step E. With $p$ the first support point of $t$ and $q$ the first nonzero coordinate of $s_1 - s_1(p)t$, the row $R(s)$ is the residue of $s_1'(q)\,s$ modulo $\mathrm{span}(t, s_1)$, so $R(s_2) \parallel R(s_3)$ iff $\dim \mathrm{span}(t, s_1, s_2, s_3) \le 3$, which contains every triple spanning $t$. Each unordered triple is seen once, from its smallest index. The canonical form (conjugate of the leading entry, then division by the content) is equal for two Gaussian-integer vectors iff they are parallel over $\mathbb Q(i)$; the 64-bit hash only groups candidates and equality of the canonical forms is then checked bytewise, so a collision cannot drop a pair. The floating screen is a superset filter (a true decomposition has residual about $10^{-14}$ against the threshold $10^{-6}$, with $\sigma_{\min} \ge 1/48$ for a rank-3 Gaussian-integer $16 \times 3$ matrix), and the log shows it never fired: 8690402 candidates, 8690402 exact solves.
- Step F. Apply S0373 item 4 twice: at qubit 6 with the slices exchanged ($\chi(t \otimes |1\rangle_3) = 3 = r$), then at qubit 3 ($\chi(t) = 3 = r$). Every term's $(1,1)$ slice $w_j$ is nonzero, the $w_j$ form an optimal decomposition of $t$ with the same coefficients, and by item 2 each of the three other slices is $0$ or a fourth root of unity times a four-qubit Pauli image of $w_j$ (a four-qubit slice of a five-qubit Pauli image of $v_j$ is a four-qubit Pauli image of one of the slices of $v_j$). Terms with zero or off-slice $(1,1)$ part are excluded by item 4. Scaling $w_j = \lambda_j d_j$ to the dictionary representative $d_j$ moves $\lambda_j$ into the coefficient, so testing with the base coefficients $c_j$ and the options $\{0, \mu P d_j\}$ is exact. The 65 options per term (16 distinct Pauli rays times 4 phases, plus zero) cover all 1024 Pauli images since two images in one ray differ by a unit of $\mathbb Z[i]$. Only the zero pattern cancelling forces all three other slices of every term to vanish.
- Step G. $L$ is $CNOT(1\to3)\,CNOT(2\to3)\,CNOT(4\to6)\,CNOT(5\to6)$, a Clifford basis permutation and an involution, so it maps stabilizer states to stabilizer states and decompositions of $\psi$ bijectively onto decompositions of $\psi \circ L = t \otimes |11\rangle$.

Computations run (scratch script `spot_checks.py`, 35 s under `run_capped.py --gib 2 --floor 10`, peak 0.47 GiB; independent code, the claimant's module imported only for comparisons):

1. Both block identities verified over $\mathbb Z$ ($2\psi = u\otimes u + v\otimes v - 2e\otimes e$ and $2\psi = u\otimes v + v\otimes u + 2e\otimes e$: both true); $u$, $v$, $|111\rangle$ each have Lagrangian count 8, so are stabilizer states; the diagonal Clifford $CZ_{12}CZ_{13}CZ_{23}$ maps $u \mapsto v$, fixes $W_3$, and negates $|111\rangle$, so the second form is the image of the first under a symmetry of $\psi$.
2. Independent stabilizer test by Lagrangian count ($|\{(a,b): X^aZ^b v \propto v\}| = 2^n$) against `stabilizer_test`: 300 random six-qubit Clifford-orbit states accepted by both; $W_3 \otimes W_3$, $t \otimes |11\rangle$, $CCZ|{+}{+}{+}\rangle \otimes |000\rangle$, $W_6$, $|0\rangle + 2|1\rangle$, and the cubic-phase vector rejected by both; 200 one-sign-flipped stabilizer states: 0 disagreements.
3. Four-qubit dictionary regenerated as the Clifford orbit of $|0000\rangle$ under $H$, $S$, $CNOT$ with exact integer canonicalization: 36720 rays, equal as a set of rays to the script's dictionary; 400 random rows pass the Lagrangian test.
4. Step A rerun with my own Pauli code and the Lagrangian test: of the 8064 projections $\psi \pm Q\psi$, none is zero, none even has a power-of-two support with equal moduli, 0 stabilizer rays by either test.
5. Step E residue step recomputed with exact `Fraction` arithmetic over $\mathbb Q(i)$, a different pair of elimination coordinates (last support point of $t$, last nonzero coordinate of $s_1'$), and a different canonical form (division by the last nonzero entry): for pivot 15 and five random pivots (9613, 14244, 21533, 22166, 22403) the candidate pair sets equal the script's `parallel_groups` output exactly (652, 386, 382, 34, 31, 33 pairs); exact solving gives, for pivot 15, exactly the triples (15, 20336, 20369) with coefficients $(-1, 1/2, 1/2)$ and (15, 20337, 20368) with $(1, 1/2, 1/2)$, and none for the other pivots.
6. Step F rerun by brute force over all $1 + 256 \times 4 = 1025$ options per term without ray deduplication, integer-keyed: for each base decomposition exactly one cancelling pattern, the all-zero one.
7. Step G recomputed: $L$ is an involution, $L$-images of 100 random six-qubit stabilizer states pass the Lagrangian test, and the terms of form 1 map to dictionary indices $\{20336, 20369, 15\}$, those of form 2 to $\{20368, 20337, 15\}$, the two triples of item 5.

### Assessment

(i) $\gamma(3,3) \ge 3$. Established by step A (projection lemma, all 8064 signed Paulis with nonzero $X$ part), which I re-derived and re-ran independently with a different stabilizer criterion, and independently again by step D on four qubits together with the restriction $\chi(t) \le \chi(t \otimes |11\rangle) = \chi(\psi)$ (S0373 item 1). The prover's `exclude.py` is the same lemma with floating tolerances on dyadic data. Satisfied.

(ii) $\gamma(3,3) \le 3$. The two block identities hold exactly over $\mathbb Z$ with stabilizer terms (checked by two tests); the first form is also the refereed content of S0318. Satisfied.

(iii) Exactly two three-term decompositions, the two forms. A three-term decomposition has three distinct rays with nonzero, uniquely determined coefficients (anything else is a two-term decomposition, excluded by (i)), so counting unordered triples of rays is counting decompositions. The reduction through $L$ (step G), the complete and verified dictionary (step C, cross-checked by the Clifford orbit), the complete pivot enumeration with exact decisions (step E, residue step cross-checked exactly on six pivots, float screen shown never to have acted), and the lift from four to six qubits through S0373 item 4 applied twice with the 65-option enumeration (step F, re-run without deduplication) together give exactly two decompositions of $\psi$, and step G identifies them with the two forms. The prover's own exact certificate `exact_rank3_34.py` records the same two base decompositions with 65 lift options per term, and `analysis_psi33.json` the same coefficients. Satisfied.

### Remarks

- The Statement's phrase "the two forms of the block identity of S0318" is precise only with Note 6b in hand: the S0318 Statement displays the first form alone. The second form, $\psi = \frac12(u\otimes v + v\otimes u) + |111\rangle|111\rangle$, is the image of the first under $I \otimes CZ_{12}CZ_{13}CZ_{23}$, which fixes $\psi$. The referee file records both explicitly; no change to the Statement is needed.
- The card's `uses` omits S0373, although the prover's proof of Theorem 4 (Note 5, Lemma 4, the slice lemma) and the independent check both rest on it. Adding S0373 to `uses` would make the dependency visible; S0373 is refereed, so the effective status is unaffected.
- Two of the three `proofs` pointers are into `writeup/series/`, which the repository prunes; the repository-internal exact evidence for (iii) is `gamma_3b_data/exact_rank3_34.py` with its results file, named only in the Description, and now the independent check in this directory.
- The float screen in step E (`lstsq` residual above $10^{-6}$ with numerical rank 3) is harmless here because every candidate is either a true span or a dependent triple, so it never discards anything, as the log confirms; a future reuse of the code on a target with a two-term decomposition would trip the `assert` first.

Verdict: Correct
