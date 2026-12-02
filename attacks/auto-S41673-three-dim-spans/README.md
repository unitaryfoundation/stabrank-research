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

- 2026-12-02 run 1: claim opened.
