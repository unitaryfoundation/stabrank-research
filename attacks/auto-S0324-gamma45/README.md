# gamma(4,5) = 6: the last open cell of the small W-product table

Agent: vprusso, run of 2026-12-02 (requested by the owner in chat, on the archived
$W$-product route). Branch `auto/S0324-gamma45`. Reserved card ids: S43980 to S44019
(above S43861 on `main` and S43979, the highest block reserved in an open pull
request on 2026-12-02).

## Card

S0324 (computation, `proved`, archived): $\gamma(4,5)\ge5$, hence
$\gamma(4,5)\in\{5,6\}$; its Description names deciding $5$ against $6$ as the next
cell. The new card S43980 states $\gamma(4,5)=\chi(W_4\otimes W_5)=6$. Related:
S0372 ($\gamma(3,4)=\gamma(4,4)=4$), S0339 (conjecture $\gamma\ge ab/4$, which gives
$5$ here), S34161 (refereed: the product rank $P_0(4,5)=6$), S0326 (reduction to
$g_3\otimes g_4$), S0373 (slice lemma).

## Method

1. By S0326, $\gamma(4,5)=\chi(g_3\otimes g_4)$ with $g_\ell=|0^\ell\rangle+\delta_{\ell,1}$,
   a seven-qubit vector; the product bound gives $\le6$, so the question is whether a
   five-term decomposition exists.
2. The structured-rank design of October needed the five-term list of $g_2\otimes g_3$
   on five qubits (no-go, 340 to 650 node-hours). Instead: a Clifford-rotated
   four-qubit slice $\phi_4$ of $t_6=g_2\otimes g_4$ with $\chi(\phi_4)=5$ is found
   (certified by lifting the complete four-term list of its rank-4 three-qubit slice
   $A$), the complete list of optimal decompositions of $\phi_4$ is built by the one-up
   lift from $A$ (cases A, B1, B2 of the structured-rank note, with C++ kernels in
   exact arithmetic modulo $2^{61}-1$ on the 1,080 three-qubit stabilizer states), and
   all-visible lifts (S0373, item 4) carry it to five qubits, to $t_6$, and finally to
   $g_3\otimes g_4$.
3. Every list is verified exactly over $\mathbb Z[i]$ and $\mathbb Q(i)$; every stage
   is controlled against a known count (the two decompositions of $g_2\otimes g_2$,
   the 41,349 and 11,520 of the (3,4) chain, kernel against numpy on
   sub-dictionaries, planted patterns, and the nonempty lift to $g_2\otimes g_5$).
4. A fresh-context referee reads the cards, the scripts, and the logs and writes
   `referees.md#01-referee-s43980`.

## Log

- 2026-12-02 Claim opened; no open pull request names S0324 or $\gamma(4,5)$.
- 2026-12-02 Computation complete: $\gamma(4,5)=6$; cards S43980 and S43981 written; fresh referee returned Correct on both (`referees.md#01-referee-s43980`); S0324 moved to `related` on the referee's remark.

# 02-computation

## gamma(4,5) = 6: the rank of W_4 (x) W_5

Date: 2026-12-02. Machine: the shared Mac (18 cores, 64 GB), every run through
`scripts/run_capped.py`; C++ kernels compiled with g++-16 and OpenMP.

### Result

$\gamma(4,5)=6$. The product construction $\lceil 4/2\rceil\lceil 5/2\rceil=6$ is
optimal, and the block lower bound (29) of the note, which gives 4, and the
conjecture $\gamma\ge ab/4$, which gives 5, are both strict here. Consequently
$\gamma(a,b)\ge 6$ for all $a\ge4$, $b\ge5$, and table (31) of
`tensor-powers.pdf` reads 3, 4, 4, 5, 5, 6.

By the CNOT reduction (card S0326, Note 6e), $\gamma(4,5)=\chi(g_3\otimes g_4)$ with
$g_\ell=|0^\ell\rangle+\delta_{\ell,1}$, a seven-qubit vector with 20 nonzero entries.
The computation shows that $g_3\otimes g_4$ has no five-term stabilizer decomposition.

### Method

Every step rests on the slice lemma (card S0373, refereed): a stabilizer state
$s=|0\rangle u+|1\rangle v$ has $v=0$, or $u=0$, or $v=\lambda Pu$ with $\lambda^4=1$
and $P$ a Pauli on the remaining qubits (item 2); if $\phi=|0\rangle A+|1\rangle B$
has $\chi(\phi)=\chi(A)=r$ then every $r$-term decomposition of $\phi$ restricts to an
optimal decomposition of $A$ with the same coefficients and every term visible
(item 4). Slicing along qubit $0$ after a Clifford rotation $C$ is slicing by the
projector $C^\dagger|0\rangle\langle0|_0C$, so the lemma applies in every rotated
frame, and a chain of rotated slices with constant rank carries complete lists
upward by all-visible lifts.

The earlier design (structured-rank DESIGN.md, October) needed the five-term list of
$g_2\otimes g_3$ on five qubits because no chain of single-qubit contractions keeps
rank 5 (product bound). Two facts found on 2026-12-02 give a cheap chain:

1. Every three-qubit rotated slice of $t_6=g_2\otimes g_4$ that was tried has rank
   at most 4 (ten random Clifford chains: seven at rank 4, one at 3, two degenerate;
   `scan_g24_chain.py`), so no three-qubit base of rank 5 exists along those chains.
2. A four-qubit rotated slice of rank 5 exists (`test_phi4.py`, try 2 of
   seed 11): with the gates recorded in `results/test_phi4_seed11.json`,
   $t_6\to\phi_5\to\phi_4$ and $\phi_4\to\phi_3=A$ with
   $A=(10,4,-4,2,3,3,-1,1)+i(-2,0,-4,2,-1,1,-3,-3)$, $\chi(A)=4$ with 1,967 optimal
   decompositions, and none of their $33^4$ lifts gives a four-term decomposition
   of $\phi_4$. Hence $\chi(\phi_4)=\chi(\phi_5)=5$ (sandwiched by $\chi(t_6)=5$).

The chain is then: one-up lift $A\to\phi_4$ (rank 4 to rank 5, on 1,080 states),
all-visible lifts $\phi_4\to\phi_5\to t_6$, and the all-visible lift
$t_6\to t_7=g_3\otimes g_4$ along a qubit of the $g_3$ block (its other slice is
$|00\rangle\otimes g_4$).

#### One-up lift (structured-rank note, Proposition 3)

For $\phi=|b\rangle A+|1-b\rangle B$ with $\chi(A)=r-1$ and an optimal decomposition
$\phi=\sum_{j\le r}c_js_j$, $s_j=|b\rangle u_j+|1-b\rangle v_j$, exactly one of

- (A) one $u_j=0$: the other $r-1$ terms form an optimal decomposition of $A$, each
  $v_j$ is $0$ or $\mu Pu_j$, and the invisible term's slice is
  $(B-\sum c_jv_j)/c_r$, a stabilizer ray;
- (B2) all $u_j\ne0$ spanning $r-1$ dimensions: a maximal independent subset
  $\{d_j\}$ is an optimal decomposition of $A$ and the fifth ray $w=\sum\beta_jd_j$
  (repeats allowed); the coefficients are $c_j-\lambda\beta_j$ and $\lambda$, and the
  slice equation reads $\sum c_jv_j-B=\lambda(\sum\beta_jv_j-v_w)$;
- (B1) all $u_j\ne0$ and independent: an independent $r$-term decomposition of $A$
  with nonzero coefficients, lifted by the slice equation $\sum c_jv_j=B$.

#### Exactness

Vectors are Gaussian integers; coefficients are solved over $\mathbb Q(i)$ with
Fractions and every decomposition is re-verified (exact sum, independence,
stabilizer terms by dictionary membership on four qubits and by the Lagrangian
count on a sample at five to seven qubits). The two heavy enumerations run in
C++ modulo $p=2^{61}-1$ in $\mathbb F_p[i]$. All matrices involved have entries
bounded by a few hundred, so every minor is far below $p$ and ranks modulo $p$
equal ranks over $\mathbb Q$: the dependency tests, the dependent-set filter, and
the slice equations modulo $p$ are exact, and Python re-verifies every output over
$\mathbb Z[i]$ in any case. Hashes only group candidates; equality is always decided
by an exact comparison.

### Steps, counts, times

| step | tool | result | time |
|---|---|---|---|
| three-qubit slices of $t_6$ | `scan_g24_chain.py` | 10 chains, none of rank 5 | 1 min |
| four-qubit slice of rank 5 | `test_phi4.py` | tries 2 and 4 of seed 11 (1,967 and 4,191 base decompositions) | 4 min |
| optimal four-term list of $A$ | `test_phi4.all_opt4` | 1,967 | 90 s |
| independent five-sets spanning $A$ (B1 base) | `dec5kernel` (10 threads) | 15,431,962 candidates, 56,350,747,206 residue rows; 14,373,106 have all five coefficients nonzero, 1,058,856 have a zero coefficient, 0 fail to span | 33 min |
| case B1 lift | `liftkernel` index mode (8 threads) | 70,605 raw | 111 min |
| case A | `casekernel` mode 0 | 4,704 raw, 0 four-term residuals | 99 s |
| case B2 | `casekernel` mode 1 over 16,182 (basis, ray) pairs | 6,013 raw, 0 four-term residuals | 26 min |
| optimal decompositions of $\phi_4$ | assembly, exact verification | 77,807 distinct (A 4,704, B1 70,605, B2 2,498), 0 failures | 5 min |
| lift $\phi_4\to\phi_5$ | `liftkernel` vector mode, 65 options | 4,110 | 5 min |
| lift $\phi_5\to t_6$ | `liftkernel`, 129 options | 3,892, closed under $S_2\times S_4$ (0 missing images) | 5 min |
| lift $t_6\to t_7$ | `liftkernel`, 257 options, 392 orbit representatives | 0 solutions | 9 min |

### Controls

- `oneup5.py controls`: the one-up machinery recovers exactly the 2 decompositions
  of $g_2\otimes g_2$ from its rank-2 slice, and exactly the 11,520 optimal
  decompositions of the paper's $\phi_1$ from a rank-3 slice (cases A 344, B1
  11,112, B2 64), matching the all-visible route from the 41,349 decompositions of
  $\phi_2$ (`diag_control2.py`, both counts reproduced independently).
- `dec5kernel` agrees with the numpy enumerator on three sub-dictionaries of 300,
  300, and 350 states (85,910, 21,509, and 38,419 candidates, identical sets); a
  random sample of 2,000 of the 15.4 M candidates contains 1,851 genuine
  decompositions, 149 with a zero coefficient, 0 that fail to span.
- `liftkernel` reproduces the 11,112 raw B1 lifts of control 2; `casekernel`
  reproduces its 344 case-A and 128 case-B2 raw solutions, all reconstructed exactly.
- Final-lift positive controls (`control_final.py`): the same kernel invocation
  (257 options per term, the same 392 orbit representatives) lifting the
  decompositions of $t_6$ along a new $g_4$ qubit to $g_2\otimes g_5$ (rank 5, the
  (3,6) cell) gives 8 raw lifts and, after closing under $S_2\times S_4$, exactly
  40 optimal decompositions of $g_2\otimes g_5$, all verified, closed under the full
  $S_2\times S_5$ (240 permutations, which the lift never used); 10 of 10 planted
  patterns are recovered. So $\psi_{3,6}=W_3\otimes W_6$ has exactly 40 optimal
  decompositions, a new count for the (3,6) cell.

### Pitfalls met and fixed

- The small optimal-list builders paired only neighbors in hash order, missing pairs
  inside groups of three or more parallel residues; control 2 caught it (11,487
  instead of 11,520). Fixed by taking all pairs of each group.
- The float canonical hash was a linear form over 64-bit words, so a float sign
  flip (bit 63) cancelled whenever the random coefficient was even; the only
  consumer without exact confirmation (the Lagrangian count) failed. Fixed by an
  xor-shift before the mix and odd coefficients. No enumeration was affected since
  every candidate is confirmed exactly.
- The numpy five-term enumerator needs about ten hours; the C++ kernel does the
  same work in 33 minutes.

### Files

- `scripts/`: Python drivers (paths point at the session scratchpad; set `SCRATCH`
  to a working directory to rerun). `kernels/`: `dec5kernel.cpp`, `liftkernel.cpp`,
  `casekernel.cpp`. `logs/`: every run log. `results/`: chain record
  (`test_phi4_seed11.json`), the 15.4 M candidate five-sets (`k_full.out.gz`),
  the raw kernel outputs, the 77,807 decompositions of $\phi_4$
  (`oneup_phi4_try2.json`), the 3,892 decompositions of $g_2\otimes g_4$
  (`optdec_t6.json`), and the (3,6) list (`optdec_g25.json`).

SHA-256 of every result file, including the two large ones kept in the private proofs directory: `results/SHA256SUMS-private-proofs-dir`.
