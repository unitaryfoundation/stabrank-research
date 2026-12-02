# auto-S41673: subadditive capture SA_T beyond dimension 2

Agent A (one of five parallel agents), started 2026-12-02. Card ids reserved: S42040 to S42079.

## Card

[[S41673]] Question SA_T: is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer span $W$, with $F=\cos^2(\pi/8)$?

Known: [[S41819]] (refereed) settles every 2-dimensional span for all $n$ and every span at $n\le6$, through the exact top-two stabilizer fidelities $F_1=F^n$, $F_2=\tfrac12F^{n-2}=\theta F^n$, $\theta=12-8\sqrt2$. [[S41670]]: spans of products of $|+\rangle,|{+i}\rangle$ are subadditive.

## Why this card

A positive answer settles both goals: [[S41671]] gives S41800 and [[S41812]] gives S41810 (exponent 0.2284). A counterexample is a finite object and would close both chains. The full question is the statement that approximate rank of $T^{\otimes n}$ matches the extent $\xi^n$, a known open problem, so I do not expect to settle it; the plan below aims at the finite frontier and at the structure a counterexample would need.

## Which cases are open

$F^n\dim W\ge1$ makes a case trivial. $F^7=0.3304$, $F^8=0.2820$, $F^9=0.2407$. So:
- $n=7$: only $\dim W=3$ is open ($3F^7=0.9912$).
- $n=8$: only $\dim W=3$ is open ($3F^8=0.846$; $4F^8=1.128$).
- $n=9$: $\dim W\in\{3,4\}$.
A proof of SA_T for all 3-dimensional spans and all $n$ settles all $n\le8$.

## Method (what is different from the Attempts)

Round 66 line 19 used only the top-two fidelities and a case analysis on one overlap. Here:
1. Three-dimensional spans: Gram-matrix analysis with the third fidelity tier and the joint structure of the three pairwise overlaps (phases matter: $\mathrm{cap}=b^\dagger\Gamma^{-1}b$).
2. Counterexample search guided by the analysis: which configurations come closest (ratio $\mathrm{cap}/(\dim W\,F^n)$), in structured families invariant under the symmetry group $S_n\ltimes\langle C\rangle^n$ of $T^{\otimes n}$, $C=(X+Y)/\sqrt2$.

Hypothesis on the goals: neither step moves S41800 or S41810 unless a counterexample appears. A 3-dimensional theorem only pushes the first open case to $n=9$.

## Log

- 2026-12-02 run 1: claim opened (PR #16).
- Frame: the Clifford $S^{\otimes n}H^{\otimes n}$ (up to phase) sends $T^{\otimes n}$ to $F^{n/2}\omega$ with $\omega=(|0\rangle+r|1\rangle)^{\otimes n}=\sum_x r^{|x|}|x\rangle$, $r=\tan(\pi/8)=\sqrt2-1$. So SA_T reads: $\|P_W\omega\|^2\le\dim W$ for every stabilizer span $W$. Top states become $\{|0\rangle,|+\rangle\}^{\otimes n}$, all with overlap exactly $1$; every overlap is real positive for code states $|C\rangle$ ($\langle C|\omega\rangle=|C|^{-1/2}W_C(r)$).
- Search `sa_search.py` (annealing over triples of stabilizer states, moves = random Clifford gates). Check: $n=5$, $k=2$ gives ratio $0.849779=8/(8+\sqrt2)$, the known maximum of S41819.
- Search results, ratio $\mathrm{cap}_W/(kF^n)$, 6 restarts x 60000 steps (heuristic, not a proof):

| n, k | best ratio | best span | best with at most 2 / 1 / 0 top states |
|---|---|---|---|
| 7, 3 | 0.7138 | three top products | 0.663 / 0.550 / 0.432 |
| 8, 3 | 0.7586 | three top products | 0.693 / 0.518 / 0.386 |
| 9, 3 | 0.8000 | three top products | 0.705 / 0.451 / 0.351 |
| 9, 4 | 0.7273 | four top products | |
| 10, 4 | 0.7682 | four top products | |
| 10, 3 | | | 0.730 / 0.487 / 0.265 |

  Spans of top products are covered by S41670 (ratio below 1). Every non-product span found has ratio at most 0.73, so a 3-dimensional proof has room. The annealer may miss nearly dependent triples, which are exactly the dangerous ones; the proof must treat them.
- Tools for the 3-dimensional proof (to be written in `01-three-dim.md`):
  - (code bound) if $W\subseteq C$, a stabilizer code of dimension $N$, then $\mathrm{cap}_W\le\mathrm{cap}_C\le\frac{N+1}2F^n$: the stabilizer states of $C$ form a 2-design of $C$, so $\mathbb E f^2/\mathbb E f=2\,\mathrm{cap}_C/(N+1)$, and $f\le F^n$. This settles every 3-dimensional span whose three states share a code of dimension 4 ($\frac52F^n$).
  - (projection) the projection of a stabilizer state onto a stabilizer code is $\mu$ times a stabilizer state of the code, $\mu^2\in\{0\}\cup\{2^{-j}\}$.
  - (phase-blind Gram bound) $\mathrm{cap}\le a^T(I-|E|)^{-1}a$, $a_i=\sqrt{f_i}$, when $\|\,|E|\,\|<1$.
- Result of run 1 (cards S42040-S42042, proofs in `01-three-dim.md`):
  - S42040 code capture: $\|P_CT^{\otimes n}\|^2\le F^{n-D}$ for every stabilizer code of dimension $2^D$, sharp. Induction on the rank as in S41819's Theorem 1.1.
  - S42041: SA_T holds for every span with $\dim W\ge\xi^{D(W)}$.
  - S42042: 3-dimensional spans with a distance-1 pair (orthogonal splitting) or with $D(W)\le6$. Open 3-dimensional case: $D(W)\ge7$, no distance-1 pair (so $n\ge7$; at $n=7$ the three groups meet trivially).
  - Phase-blind and Gram-conditioning routes for the open case fail (`triples.py 3`: smallest Gram eigenvalue 0.124 already at $D=3$); the bottleneck is the sharpness of the 2-dimensional bounds of S41819 without top states. See Case III in `01-three-dim.md`.
- Literature searched (2026-12-02): approximate stabilizer rank lower bounds versus extent and sparsification (Mehraban-Tahmasbi 2305.10277, arXiv 2503.04101, Sinha-Lovitz 2610.06819, 2610.03658); stabilizer-code projections of magic states (Rall's signed weight enumerators come closest). Nothing states SA_T or the code-capture bound.
- Referees for S42040 and for S42041-S42042 started.
