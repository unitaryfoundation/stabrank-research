# Round 13: exact Pauli-pair decisions for $T^{\otimes 4}$ and $T^{\otimes 6}$ (2026-09-18)

**Question** (note.tex, Section 6, table "what would improve the exponent"): is $T^{\otimes 6}$ a sum of three Pauli
pairs $a_i+\omega\mu_iP_ia_i$? That would give $\chi(T^{\otimes(n+5)})\le 3\chi(T^{\otimes n})$, exponent
$\log_2 3/5=0.317$. Also the missing $b=3$ line: is $T^{\otimes 4}$ two Pauli pairs (exponent $1/3$)?

**Answer: no, both.** Proved exactly, in about two minutes of computation.

## Units and the unit-projection lemma

A *unit* on $m$ qubits is a stabilizer ray or a pair ray $t+\bar\omega\lambda u$, $u=Pt$, $\lambda^4=1$. Let
$\nu(\psi)$ be the least number of units whose span contains $\psi$. By the second form of the Pauli-pair
proposition, $\nu(\psi)=\min\{\chi(B): B \text{ on } m+1 \text{ qubits},\ (\bra T\otimes I)B\propto\psi\}$, and
$\nu(T^{\otimes(b+1)})=r$ gives $\chi(T^{\otimes(n+b)})\le r\chi(T^{\otimes n})$, i.e. $\alpha\le\log_2 r/b$.

*Lemma.* If $\psi=\sum_{i\le k}c_iv_i$ with units $v_i$, then for every pair $v_i=t_i+\bar\omega\lambda_iu_i$ and
every signed Pauli $(Q,\sigma)$ in its **agreement subgroup** $G_i=\{Q\in L_i:\ Qt_i=\sigma t_i,\ Qu_i=\sigma u_i\}$
(index 2 in the common Lagrangian $L_i$; $2^{m-1}-1$ non-identity elements), and for every singleton and every
element of its signed Lagrangian, $\nu(\Pi_{-\sigma Q}\psi)\le k-1$ in the $(m-1)$-qubit picture.
Proof: $\psi=(\bra T\otimes I)B$ with $B=\sum c_is_i$, $s_i=\ket0t_i+\lambda_i\ket1u_i$; $I\otimes\Pi_{-\sigma Q}$
kills $s_i$, commutes with the contraction, and maps every other $s_j$ to a stabilizer state or $0$, whose
contraction is a unit or $0$ by the three-types lemma.

So "$(Q,\sigma)$ is cheap for $k$ units" means $\nu(\Pi_{-\sigma Q}\psi)\le k-1$, and a $k$-unit decomposition
needs a whole agreement subgroup (or signed Lagrangian) of cheap signed Paulis.

## Results

* $T^{\otimes 4}$: none of the $510$ signed 4-qubit Paulis projects $T^{\otimes4}$ onto a unit ($3$-qubit picture;
  a 2-unit decomposition needs $\ge 7$). Hence $\nu(T^{\otimes 4})\ge 3$; with $T\otimes T^{\otimes3}$ (three
  pairs $\ket0t_i+\omega\ket1t_i$) this is $\nu(T^{\otimes4})=3$.
* $T^{\otimes 6}$: for every one of the $8190$ signed 6-qubit Paulis $(Q,\sigma)$ (33 classes under
  $S_6\ltimes\langle C_i\rangle\times\langle K\rangle$, and also checked without symmetry), the 5-qubit projection
  $A_Q=\Pi_{-\sigma Q}T^{\otimes6}$ has **at most one** signed 5-qubit Pauli whose projection is a unit (the classes
  $ZZ$ and $-XX$ on a pair have exactly one, all others none), whereas $\nu(A_Q)\le2$ needs $\ge15$. Hence
  $\nu(A_Q)\ge3$ for all $Q$, so $\nu(T^{\otimes6})\ge 4$: **$T^{\otimes 6}$ is not a sum of three Pauli pairs**
  (nor of three units of any kind). Known: $4\le\nu(T^{\otimes6})\le 6$.
* Positive control: $\nu(T^{\otimes5})=3$ is recovered by the same code (cheap set 150 signed Paulis, vocabulary 576
  pair rays, a 3-pair decomposition found; QPG's $\mathrm{cat}_6$ construction). The lemma was also checked on all
  45 agreement-subgroup projections of that decomposition, and on planted instances at $n=4,5$.

The table of the note becomes: $\nu(T^{\otimes2})=2$, $\nu(T^{\otimes3})=2$, $\nu(T^{\otimes4})=3$,
$\nu(T^{\otimes5})=3$, $\nu(T^{\otimes6})\in[4,6]$; beating $\alpha=\log_23/4$ through pairs needs
$\nu(T^{\otimes(b+1)})<3^{b/4}$, i.e. $\nu(T^{\otimes7})\le5$ or $\nu(T^{\otimes8})\le6$ or
$\nu(T^{\otimes9})\le 8$ (known upper bounds $6,9,12$ from $\nu(T^{\otimes(n+1)})\le\chi(T^{\otimes n})$).
$\nu$ is monotone under stabilizer contractions, so $\nu(T^{\otimes7})\ge4$.

## Soundness

The decision "is this $4$-qubit vector a unit" is a lookup in the exact table of all $1\,138\,320$ unit rays on $4$
qubits ($36\,720$ stabilizer rays and $36\,720\cdot15\cdot4/2$ pair rays). `pairlib.py` keys rays by rounding;
`verify_t6.py` re-derives both results with an exact key: every entry of a canonical unit ray lies in the finite set
$E=\{a/b: a,b\in\{\zeta_1+\omega^{\mathrm{odd}}\zeta_2\}\}\cup\{0\}$ ($|E|=57$, separation $0.22$), and a vector whose
entries do not snap to $E$ within $10^{-6}$ is provably not a unit. Both scripts agree.

The general solver (`pairlib.PairSolver.le_pairs`) also implements the vocabulary + collision search for
$k=2,3$; it was needed for the controls but not for the two theorems, which are decided two levels down by
lookups alone. A bug in the collision step (phase normalisation by `argmax` of tied moduli) was caught by the
lemma control and fixed before the final runs.

## Files

`pairlib.py` (library), `run_pairs.py tables|test|t4|t5|t6` (drivers; logs `t4.log`, `t5.log`, `t6.log`),
`controls.py` (lemma and planted controls, `controls.log`), `verify_t6.py` (exact re-verification,
`verify_t6.log`; `ALL=1` runs all 8190 signed Paulis without symmetry, `verify_t6_all.log`), `out/`.
Run from `stabrank/` with `uv run python ../attacks/round13-pairs/<script>`; the stabilizer tables and cached
pair tables live in `$RANK_DATA_DIR` (defaults to the round-10 scratchpad).

## C++ engines (cpp/)

* `nu_chain.cpp` — the necessary-condition chain (cheap set must contain an agreement subgroup at every level,
  exact unit lookups on $\le4$ qubits at the leaves), symmetry classes at the top and $\mathrm{Stab}(Q)$ one level down.
  Reproduces the Python verdicts ($T^{\otimes4}$, $T^{\otimes6}$ refuted; $T^{\otimes5}$ admissible).
* `nu_exact.cpp` — the exact solver for $\nu(A)\le k$, $k\le4$: exact recursive cheap set, vocabulary, and an
  $O(N d)$-per-candidate sweep-line collision search, with symmetry transported into each projected picture.
  Modes: `nu_exact n k` (decide $\nu(T^{\otimes n})\le k$), `nu_exact n k classes` (exact cheapness of every class
  of $T^{\otimes n}$ for $k$ units, then the top vocabulary).
* `export_tables.py` — writes `E.bin`, `units{2,3,4}.bin` (exact snap keys) to `$RANK_DATA_DIR`.

## $\nu(T^{\otimes7})\le5$: the chain is inconclusive (2026-09-18, `t7_k5.log`)

`nu_chain 7 5`: all 42 classes admissible ($5.1\cdot10^9$ leaves, 51 min). This is not a weakness of the chain
alone: with $\nu(T^{\otimes5})=3$ and $\nu(X\otimes T^{\otimes m})\le\chi(X)\nu(T^{\otimes m})$, the classes $ZZ$,
$-XX$, $Z^{\otimes4}$, $-X^{\otimes4}$, $Z^{\otimes6}$ have $\nu(A_Q)\le4$ genuinely, and the even-weight $Z$ group is a
6-dim isotropic subgroup inside the cheap set. So $T^{\otimes7}$ needs the exact machinery: exact $\nu(A_Q)\le4$
for each class (`nu_exact 7 5 classes`), the true top vocabulary, and a lift for the fifth unit.
Also inconclusive at depth: `nu_chain 6 4` leaves 13 admissible classes for $\nu(T^{\otimes6})\le4$, which the exact
solver decides (`t6_k4_cpp.log`).

## $\nu(T^{\otimes7})\le5$: exact cheap set and top vocabulary (2026-09-18, `t7cls/`, `t7_top.log`)

All 42 classes decided exactly (`t7cls/<class>.log`, summary `t7cls/run.log`). **Naming convention of the logs:** class
$\sigma Q$ is the projection onto the $-\sigma$ eigenspace of $Q$ (the projection that kills a unit with $\sigma Q$ in its
agreement subgroup); so the log class `+IIIIIXX` is the "$-XX$" (eigenvalue $-1$) projection of the paragraph above.

| class (log name) | orbit | $\nu(A_Q)\le4$ | how |
|---|---|---|---|
| `+IIIIIZZ`, `+IIIIIXX` | 42, 84 | TRUE | $A_Q$ is fixed by a Pauli: $A_Q\cong\mathrm{stab}\otimes T^{\otimes5}$, reduced to 5 qubits |
| `+IZZZZZZ` | 14 | TRUE | same reduction |
| `+IIIZZZZ` | 70 | TRUE | explicit witness (`nu_exact2 7 5 zwitness`, `t7cls/+IIIZZZZ.witness.log`): odd part of $T^{\otimes4}$ has $\chi=2$ (exactly two 2-term decompositions), times $\nu(T^{\otimes3})=2$; the general search hits the 4 GB cap |
| `+IIIXXXX` | 560 | TRUE | general search: cheap 664, vocabulary 3456, explicit 4-pair solution in the log. Not a product bound: both $X^{\otimes4}$ eigen-parts of $T^{\otimes4}$ have $\chi>2$ |
| `+IXXXXXX`, `-IXXXXXX` | 448, 448 | TRUE | general search (vocabulary 1440 / 492), explicit 4-pair solutions; all four pairs have extension $Z_1$, $\lambda=i$, i.e. $T_1\otimes$(a rank-4 stabilizer decomposition of each $X^{\otimes6}$ eigen-part of $T^{\otimes6}$). **Not predicted by the product-bound list above.** |
| the other 35 classes | | false | 50–200 s, ~100–180 MB each |

True cheap set: **1666** of the 32766 signed Paulis. Top vocabulary (units on 7 qubits whose agreement subgroup lies in
the cheap set): **13056 pair rays, 0 stabilizer singletons** (8 s, `nu_exact2 7 5 top <TRUE classes>`). So a 5-unit
decomposition of $T^{\otimes7}$, if it exists, consists of 5 pairs from this list. The $k=5$ span search is not implemented
(the $k=4$ collision scheme would cost reps$\cdot N^2\cdot Nd$ with $N=13056$); see "next" below.

### Memory (the session of 2026-09-18 morning died on this run)

`nu_exact` blows up exactly on the TRUE classes: if $\nu(A)\le k-1$ every Pauli is cheap for $k$ units and the vocabulary is
(nearly) every unit on $m$ qubits; `GroupEnum::run` also returned its group list by copy. Eight parallel workers at
$\ge10$ GB each exhausted the 36 GB machine. `nu_exact2.cpp` adds (i) the Pauli-stabiliser reduction $\nu(A)\le\nu(A')$ and
(ii) "try $k-1$ first when at least half of the signed Paulis are cheap" (both one-sided: only a TRUE is used), (iii) an
in-process cap `NU_CAP_MB` (default 4000; clean exit code 3 with a `MEMORY CAP` line), (iv) move instead of copy.
Regression: $\nu(T^{\otimes6})\le4$ still FALSE (49 s), false classes unchanged. `run_t7_safe.sh` resumes only undecided
classes with 3 workers and an external 1 s RSS watchdog as a second line of defence. Tables now live in
`~/.cache/analytic_rank/rankdata` (`RANK_DATA_DIR`); the old `/private/tmp` scratchpad is gone (regenerate with
`round10-nonpauli/check1.py`'s `stabilizer_states` + `cpp/export_tables.py`).

## Result: $\nu(T^{\otimes7})=6$ — $T^{\otimes7}$ is not a sum of 5 units (2026-09-18, `t7_top.py`, `t7_search.py`, `t7search/`)

Chain of exact steps (all computer-assisted; vectors are snapped to the 57-element algebraic set in the C++ part,
double precision with residual $<10^{-9}$ verification in the Python part):

1. **4-cheap set** $C_4$ = 1666 signed Paulis (7 of 42 classes, table above); **top vocabulary** = 13056 pair rays in 1088
   agreement subgroups, no stabilizer singletons. The vocabulary spans $\mathbb C^{128}$ and contains $T^{\otimes7}$ in its span, so
   no cheap negative.
2. **3-cheap set** $C_3$ (`t7cls3/`): of the 7 classes only `+ZZ`, `+XX`, `+Z^6` have $\nu(A_Q)\le3$: 140 signed Paulis. Its
   vocabulary is empty, which re-proves $\nu(T^{\otimes7})\ge5$. **2-cheap set** $C_2=\emptyset$ (`nu_exact2 7 3 class`; needed
   the fix "unit test on 5 qubits = `is_unit_struct`, tables exist for $m\le4$").
3. Necessary conditions for a 5-unit decomposition (unit-projection lemma applied to 2 and 3 units at once):
   $G_i\cap G_j\setminus\{I\}\subseteq C_3$ for all pairs — only 16.6% of the $8.5\cdot10^7$ pairs survive — and
   $G_i\cap G_j\cap G_k=\{I\}$ for all triples.
4. **Exact search** (`t7_search.py`): $u_1$ over the 324 $S_7$-orbits of the vocabulary (ascending degree, orbit deleted after
   use), $u_2<u_3$ over admissible triangles, $(u_4,u_5)$ as collinear rows of $(I-\psi\psi^\dagger)u$ after projecting out
   $u_1,u_2,u_3$; every candidate verified by least squares. $6.9\cdot10^7$ triangles, $7.9\cdot10^9$ candidate rows,
   8 workers $\times$ 25 min, $<3$ GB in total. **0 solutions.**

Controls: two planted admissible 5-sets (random coefficients) are recovered exactly (`PLANT=1`, `PLANT=7`); the Python
port of the signed-Pauli arithmetic reproduces the C++ cheap set exactly (the 1088 groups use precisely the 1666 cheap
elements) and $(I-P)u=0$ on 1800 sampled (unit, group element) pairs.

Consequences: $\nu(T^{\otimes7})=6$; the Pauli-pair route is closed for $b\le6$ (no $(r,b)$ with $b\le6$ beats $(3,4)$, exponent
$0.3963$). Table: $\nu(T^{\otimes n})=1,2,2,3,3,\,[5,6],\,6$ for $n=1..7$. The smallest open targets are $\nu(T^{\otimes8})\le6$ ($0.369$)
and $\nu(T^{\otimes9})\le8$ ($0.375$); the same pipeline one level up needs the exact 5-cheap set of $T^{\otimes8}$, i.e. a
$k=5$ class solver on 7 qubits — this computation, run once per class of 8-qubit Paulis.
