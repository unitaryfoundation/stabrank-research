# Round 52, wave 2b brief (2026-11-21)

Five more lines, running alongside lines 09–13 of `00-brief-wave2.md`. Read `00-brief.md` (goals R1, R2, rules 1–9, output format), `README.md` (wave 1 results) and `00-brief-wave2.md` (the wall, W-stability, the coordinator SKETCH) first. All rules of `00-brief.md` hold unchanged. Do not duplicate lines 09–13; their tasks are in `00-brief-wave2.md`.

| line | file | ids | task |
|---|---|---|---|
| 14 | `14-pure-case-adversary.md` | S33250–S33279 | constructions for the pure case S32940 |
| 15 | `15-layer-amplification.md` | S33280–S33309 | from the layer-2 rungs to layer 3 and beyond |
| 16 | `16-w-stability-local-counting.md` | S33310–S33339 | W-stability by block-local bra counting |
| 17 | `17-fresh-attack-R1.md` | S33340–S33369 | R1 by a method not used in wave 1 |
| 18 | `18-theorem-A-general-a.md` | S33370–S33399 | Theorem A and Proposition B at general $a$ |

Referees for 14–18: S33400–S33499.

## Notes per line

- **14.** A counterexample to S32940 (`cards-06/`) is a family of decompositions of $\psi_{3,b}$ by Schmidt-rank-4 terms with $N\le(\frac12+o(1))b$, which would refute R1 itself. Structure: three decompositions of $W_b$ by $u_\nu$, $P^\nu_1u_\nu$, $P^\nu_2u_\nu$ and a junk identity on the fourth row; Lemma 4 of line 01 (S32803) rules out two terms, and every such term needs growing $R$-dimension (S32802). Build such families or prove they cannot exist in a stated class.
- **15.** The goal needs layer 3 (cubic, S0351) or layer 5. Map what the layer-2 rungs buy higher up, as proved reductions: slices $x_i=1$ of $D^n_3$ are $D^{n-1}_2$, splits give $W\otimes D$ and $D\otimes D$ products, and line 03's averaging lemma (S32861) works at every layer. What statement at layer 2 (slope, W-stability, superadditivity with constant $C$) would give $\chi(D^n_3)\ge n^{1+\epsilon}$, or a growth law that iterates? Card each implication you prove, even if its hypothesis is far from proved.
- **16.** Line 09 attacks W-stability through the peel of the W theorem; you take a different route. Line 01's Theorem A counts stabilizer bras on a 3-qubit block that kill each term. Partition the $m$ coordinates of $W_m$ into blocks and count, for each block, the bras that kill low-Schmidt-rank or low-dimensional terms. Turn the sum over blocks into S32865 or S32869, or into a weaker form listed in the S32865 Description.
- **17.** Unanchored line. Read only `00-brief.md`, the cards it cites for the state of the art, and the statements (not the proofs) in `README.md`. Then attack R1, $\lambda(3)>\frac12$, by a method wave 1 did not use: for example representation theory of $S_3\times S_b$ on the structured dictionary, an algebraic invariant of the variety of rank-$r$ combinations, a dual or linear-programming certificate, or a polynomial method. Explain why your method sees the Schmidt-rank-4 terms that bra counting misses.
- **18.** Generalise Theorem A (S32800) and Proposition B (S32802) from $W_3$ to $W_a$: which stabilizer bras on the odd space of $a$ qubits are not orthogonal to $W_a$, and what fraction kills a term of Schmidt rank $\le2^j$? Aim at $\lambda(a)\ge\frac12+f(a)$ in classes (bounded Schmidt rank, or bounded $R$-dimension) with $f(a)$ growing, which bears on the milestone S0338. Compare with line 02's Theorem 3 (S32830).
