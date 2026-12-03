# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s43980

## Referee report: S43980 and S43981

Date: 2026-12-02. Referee: fresh-context subagent of vprusso's run. Round
`attacks/auto-S0324-gamma45`, branch `auto/S0324-gamma45`.

S43980 (`ledger/cards/S43980-gamma-4-5-equals-6.md`), Statement verbatim:

> $\gamma(4,5)=\chi(W_4\otimes W_5)=6$. Equivalently, with $g_\ell=|0^\ell\rangle+\delta_{\ell,1}$ as in [[S0326]], the seven-qubit vector $g_3\otimes g_4$ has no decomposition into five stabilizer states. Hence $\gamma(a,b)\ge6$ for all $a\ge4$, $b\ge5$.

S43981 (`ledger/cards/S43981-exact-counts-of-optimal-decompositions-at-3-5-and-3-6.md`), Statement verbatim:

> With $g_\ell=|0^\ell\rangle+\delta_{\ell,1}$ as in [[S0326]], the six-qubit vector $g_2\otimes g_4$ has exactly $3{,}892$ decompositions into five stabilizer states and the seven-qubit vector $g_2\otimes g_5$ has exactly $40$, counting unordered sets of five stabilizer rays whose span contains the vector; both numbers are the counts of optimal decompositions of $\psi_{3,5}=W_3\otimes W_5$ and $\psi_{3,6}=W_3\otimes W_6$ by [[S0326]].

### What was checked

Sources read: `ledger/README.md`; the two cards; their `uses` S0001, S0004, S0301, S0318, S0324, S0326, S0373; S0321, S0323, S0325, S0372, S34161; the round `README.md` and `README.md#02-computation`; every script in `scripts/`, the three kernels in `kernels/`, the logs named in the brief, and the raw kernel outputs in `results/`. The repository copies of all scripts and kernels are byte-identical to the scratchpad copies that produced the logs. `results/SHA256SUMS-private-proofs-dir` verifies against the owner's `attacks/dicke-program/proofs/gamma45/results/` (13 of 13 OK) and against the scratchpad files.

Computations, own code unless stated, scratch scripts in the session scratchpad under `referee-s43980/`, all through `scripts/run_capped.py`:

1. `verify_lists.py` on `results/optdec_t6.json` and `results/optdec_g25.json`. For every decomposition: exact sum with the stored coefficients over $\mathbb Q(i)$ (coefficients also re-solved and compared), all coefficients nonzero, five pairwise non-parallel terms, independence, and every term a stabilizer state by the exact Lagrangian count (the number of Pauli images parallel to the term equals $2^n$). $t_6$: 3,892 decompositions, 3,892 distinct ray sets, 0 failures, closed under the 48 block permutations, 392 orbits. $g_2\otimes g_5$: 40, all distinct, 0 failures, closed under the 240 permutations of $S_2\times S_5$, 4 orbits.

2. `verify_chain.py`. Own integer gates H, S, Sd, CX (qubit $q$ is bit $q$) and slices. From `results/test_phi4_seed11.json` the chain $t_6\to\phi_5\to\phi_4\to(A,B)$ reproduces the recorded $\phi_4$ and gives $A=(10,4,-4,2,3,3,-1,1)+i(-2,0,-4,2,-1,1,-3,-3)$, $B=(1,1,-3,3,6,4,-4,-2)+i(-3,3,-1,-1,2,-8,-4,-2)$ as in the logs. Own three-qubit dictionary: the 97,656 unit-entry rays filtered by the Lagrangian test give 1,080 states. Own exact rank test: no rank-1, rank-2, or rank-3 witness for $A$. Own enumeration of independent quadruples with parallel residues modulo $\mathrm{span}(A,s_1,s_2)$: 1,967 candidates, all confirmed by exact solve with nonzero coefficients, and equal as a set of ray sets to the 1,967 bases the claimant fed to the case-A kernel (`k_real_A.in`). Own meet-in-the-middle lift of each of the 1,967 to the rotated $\phi_4$ over 257 raw options per term (zero and $i^\mu X^aZ^b u$ for all 64 pairs $(a,b)$ and four phases, a superset of the 33 distinct options): 0 four-term lifts. So $\chi(A)=4$ and $\chi(\phi_4)\ge5$ hold independently of the claimant's code.

3. `kernels/liftkernel.cpp` recompiled with `g++-16 -O3 -fopenmp` and run with 5 threads on the claimant's exact inputs. Full `k_lift_6to7.in` (392 representatives, 257 options): 392 decompositions, 0 solutions, 0 skipped, 1,079 s. A sub-input of `k_lift_ctrl_g25.in` with bases 15, 36, 60, 234 and 16 others: 8 solutions from the four, with the same option patterns as the claimant's `k_lift_ctrl_g25.out`, and 0 from the others.

4. `final_lift_check.py`, own numpy lift at $m=6$ (options deduplicated exactly to 257 per term and asserted, coefficients re-solved exactly, every hit verified exactly). Both kernel inputs have $A=t_6$, $B=|00\rangle\otimes g_4$ and $B=g_2\otimes|0000\rangle$ respectively, the same 392 bases, each a decomposition of $t_6$, and the 392 bases meet all 392 $S_2\times S_4$ orbits of the 3,892. Control: bases 15, 36, 60, 234 give 2 lifts each, all verified as seven-qubit decompositions with five distinct stabilizer terms and all contained in the 40-list; 16 other bases give 0. Decision: 0 lifts over all 392 bases (1,123 s, one process), an independent reproduction of the kernel's result.

### Assessment: S43980

Chain logic. Slicing qubit 0 after a circuit of integer H, S, Sd, CX gates slices $Ct$, and five-term stabilizer decompositions of $t$ and of $Ct$ correspond bijectively, so S0373 applies in each frame; the joint content scaling of the two slices is harmless. The rank equalities that item 4 needs are established from the bottom: $\chi(A)=4$ and $\chi(\phi_4)\ge5$ (confirmed above), $\chi(\phi_4)\le5$ as a slice of $t_6$, $\chi(\phi_5)=\chi(t_6)=5$ sandwiched between $\chi(\phi_4)$ and the product bound. Hence every five-term decomposition of $t_7$ restricts to an optimal decomposition of $t_6$ with all terms visible, and likewise down the chain. The carry-back through the inverse gates re-solves coefficients exactly against the target of each frame and verifies every decomposition, with 0 failures logged. S0324 is cited but not load-bearing, since $\chi(t_6)=5$ follows from the chain.

One-up trichotomy. Exhaustive: with $\chi(A)=4$, a five-term decomposition of $\phi_4$ has at most one zero slice $u_j$ (two would put $A$ in the span of three states); with one zero, the other four are an optimal decomposition of $A$ with the same coefficients and the invisible term is the residual ray (case A); with none zero, the $u_j$ span four or five dimensions (three gives rank 3 again). Five is case B1, coefficients nonzero by independence. Four is case B2: for any maximal independent subset the coefficients $c_j+\lambda\beta_j$ are nonzero (else rank 3), so the subset is in the optimal list and the fifth ray lies in its span; a repeated ray is the sub-case $w=d_j$, which `rays_in_span` includes and whose $\beta$ is a unit vector, and two repeats are impossible. Zero options are included for every term; a zero residual would be a four-term decomposition of $\phi_4$ and both casekernel runs report 0 of them; the hits skipped for a zero new coefficient would also be four-term decompositions.

B1 enumeration. For an independent five-set with $A$ in its span and nonzero coefficients, under its sorted order: $s_1\not\parallel A$, $s_2\notin\mathrm{span}(A,s_1)$, $s_3\notin\mathrm{span}(A,s_1,s_2)$ (each would force a later coefficient to vanish), the residues of $s_4,s_5$ modulo $\mathrm{span}(A,s_1,s_2,s_3)$ nonzero and parallel, modulo $\mathrm{span}(s_1,s_2,s_3)$ nonzero and not parallel. Each set is produced once, at its three smallest indices. Exactness: the unnormalized residues are bounded by about 20, 800, $1.4\times10^6$, and $4\times10^{12}$ along the $A$-chain and by 2, 8, 128 along the dictionary chain, all far below $p=2^{61}-1$, so a nonzero integer residue stays nonzero mod $p$, parallel rows over $\mathbb Q(i)$ have equal canonical forms mod $p$ (no false negatives), and the dependent-set filter's $2\times2$ minors are below $2^{16}$, so its mod-$p$ parallelism test is exact. All 15,431,962 candidates were confirmed by exact solves (0 non-spanning), and the kernel agrees with the numpy enumerator on three sub-dictionaries.

Lift kernel. The mod-$p$ coefficients are the images of the exact Gaussian rationals (denominators are small nonzero determinants), a zero mod $p$ is an exact zero, and an exact solution of the slice equation is a solution mod $p$, so the meet-in-the-middle with exact mod-$p$ comparison over all options cannot miss one; the options enumerate all $4^m$ pairs $(a,b)$ with exact deduplication and four phases. Every output is reconstructed, re-solved, and verified exactly in Python, and 0 bases were skipped at every level. Lifting the 392 representatives only is sufficient: $S_2\times S_4$ fixes the relabeled $t_7$, $B_7$, and the sliced qubit and commutes with slicing, so a decomposition of $t_7$ restricting to $\sigma(d)$ is $\sigma$ of one restricting to $d$; the representatives meet every orbit.

Controls. The positive control carries the most weight: the same kernel, mode, option count, and bases with $B$ changed to $g_2\otimes|0000\rangle$ return 8 lifts that close to the 40 decompositions of $g_2\otimes g_5$, closed under the full $S_2\times S_5$ which the lift never used; I reproduced the 8 with the recompiled kernel and with my own code. Planted patterns 10 of 10. The one-up controls recover the 2 decompositions of $g_2\otimes g_2$ and the 11,520 of the paper's $\phi_1$ (main.tex, the $(3,4)$ chain), with the 41,349 of $\phi_2$ enumerated directly in this round. The 11,487-versus-11,520 defect was caught by that control and is absent from the real run, whose optimal list of $A$ agrees exactly with my enumeration.

The Statement is correct and supported. The monotonicity clause follows by restricting one qubit of either factor to $0$, as in S0372.

### Assessment: S43981

The 3,892 are complete by the chain above and sound by exact verification of every member, both re-done here. $\chi(g_2\otimes g_4)=5$, so five-term decompositions are the optimal ones, and for a rank-5 vector the unordered five-sets of rays whose span contains it are exactly the independent five-sets with nonzero coefficients, which is what the list holds. For $g_2\otimes g_5$: $\chi\ge5$ because its slice $g_2\otimes g_4$ has rank 5, so the all-visible lift of the complete $t_6$ list over representatives, closed under $S_2\times S_4$, is complete, and $\chi\le5$ from the 40 found. The 40 are distinct, exact, with stabilizer terms, and closed under all 240 permutations of $S_2\times S_5$. The transfer to $\psi_{3,5}$ and $\psi_{3,6}$ is S0326 (refereed): optimal decompositions of $\psi_{a,b}$ lie in $\mathcal D(a,b)$ and $\Gamma$ maps them bijectively onto decompositions of $g_{a-1}\otimes g_{b-1}$ preserving the term count. The Statement is correct and supported.

### Remarks

- `oneup5.run_real` reads `alldec5_try2.json`, which was never written (the `dec5_cpp.py validate` run crashed in its numpy comparison before the write, `logs/dec5_cpp_validate.log`); the decision path is `oneup_real.py`, which reads `k_full.out` and recomputes the optimal list of $A$, as the card says.
- `README.md#02-computation` points to `SHA256SUMS` and the S43981 card says the hash of `optdec_t6.json` is in `README.md#02-computation`; the hashes are in `results/SHA256SUMS-private-proofs-dir` and inside the JSON files.
- The first `oneup_real` run's 77,807 verification failures (`logs/oneup_real.log`) were the float-hash defect in the Lagrangian test described under Pitfalls; the assembled rerun passed, and my own stabilizer tests at six and seven qubits confirm the terms. The four-qubit terms were checked by exact dictionary membership.
- The counts 41,349 and 11,520 are the paper's and appear in no card, so the one-up control checks against the paper and against this round's direct enumeration of $\phi_2$.
- The rank test's rank-3 detection pairs only neighbors in hash order, which suffices for existence (within a hash class, parallelism modulo $\mathrm{span}(s_1)$ is an equivalence relation, so some adjacent pair crosses classes); the enumerations that must be complete take all pairs of each group.
- Optional tidy-ups: note on S43980 that S0324 is not load-bearing, and spell out that 257 options per term is $1+4\cdot2^6$.

Verdict S43980: Correct
Verdict S43981: Correct
