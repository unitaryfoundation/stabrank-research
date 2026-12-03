# auto-S43108-low-rank-renyi-adversary

## Card

[[S43108]] (Conjecture SRE_5: $\Psi_2(f)\ge A^{-1}\chi(f)^{-5}$). It reaches the goal [[S43105]] through [[S43109]]. Degree $D$ gives $c_T\ge\log_2(4/3)/D$, which reaches $0.07$ exactly when $D\le5.929$. The known floor is $3.3997$, from rank 2 ([[S41480]](2)); [[S42225]] settles rank 2 numerically at about $3.401$.

Agent D, run 21, 2026-12-03. Reserved ids: S44140-S44179. Open PRs hold S44020-S44059 (129), S44060-S44099 (127) and S44100-S44139 (130, opened just before this claim).

## Why this card, and the link

$\Psi_2$ is multiplicative on tensor products and $\chi$ is submultiplicative. So one state $f$ with $\chi(f)\le k$ and $\log_2(1/\Psi_2(f))/\log_2k>D$ refutes every Renyi degree up to $D$, through the family $f^{\otimes N}$.
- If $D>5.929$, the whole stabilizer-Renyi route to [[S43105]] is closed: a barrier.
- If $5<D\le5.929$, [[S43108]] is refuted, but degrees in $(5,5.929]$ stay open.
- Otherwise the floor of the window rises, or the search is evidence for SRE_5.

Only rank 2 has been searched ([[S42225]]). Ranks $3$ to $6$ are untouched.

## Method

1. **Theory.** Superpositions of $k$ stabilizer states that are pairwise far apart (Kerdock-like) have $\Psi_2\approx k^{-3}$, which is degree 3. The gain at rank 2, from $3$ to $3.4$, comes from cross terms at finite $n$. Question: does the gain grow with $k$?
2. **Exact computation.** Take symmetric superpositions $f=\sum_{j\le k}c_j|b_j\rangle^{\otimes n}$, with $b_j$ among the six one-qubit stabilizer states. Then $\langle f|P|f\rangle$ depends only on the letter counts of $P$, so $\Psi_2$ is an exact sum over $O(n^3)$ types. Optimise over the $c_j$ and $n$, then extend to two-block products.
3. Card whatever the outcome is: a refutation, a raised floor (a computation card with a witness), or evidence.

## Log

- 2026-12-03 claim opened, as PR 131.
- 2026-12-03 `sym_renyi.py` written. It computes $\Psi_2$ of $\sum_jc_j|b_j\rangle^{\otimes n}$ exactly by type sums. Checks:
  - $\Psi_2(|0^5\rangle)=1$;
  - the rank-2 minimum at $|0^6\rangle+c|+^6\rangle$ is $0.0946661417$, matching [[S42225]].
- Large-$n$ heuristic for $k$ distinct symmetric terms: overlaps decay like $2^{-n/2}$ and the cross terms contribute $O(2^{-n})$. So $\Psi_2\to\sum_j|c_j|^8$, at least $k^{-3}$, and the ratio tends to $3$. Any excess over 3 comes from finite $n$.
- Rank-3 search launched: all 20 triples of one-qubit stabilizer states, $n=2..24$, 4 restarts each.
- **Symmetric result, rank 3.** Best ratio $3.134$, from $\Psi_2=0.031978$ at $n=10$ with $(|0\rangle,|+\rangle,|{+i}\rangle)$. Triples with two terms from one basis, such as $(0,1,+)$, stay below $2.4$. All values are below the rank-2 floor $3.3997$. The optimum moves to larger $n$ and the ratio grows slowly toward the heuristic limit $3$ from above. Only finite-$n$ cross terms lift it past 3, and less than at rank 2.
- **Symmetric result, rank 6.** All six one-qubit stabilizer states give at best $2.135$ ($n=11$). Terms in a common basis share a stabilizer group, and that raises $\Psi_2$.
- `prod_renyi.py` written: an exact $\Psi_2$ for superpositions of $k$ arbitrary product stabilizer states, through the per-qubit tensor $W[a_1..a_8]$ with $O(k^8n)$ cost, plus annealing over the letters. Check: it reproduces $0.0946661417$. Rank-3 anneal launched at $n=9$.
- **Product result, rank 3, $n=9$.** Ratio $3.2596$ ($\Psi_2=0.0278454$). This beats the symmetric search.
- **Product result, rank 3, $n=12$.** Ratio $3.3595$ ($\Psi_2=0.0249528$), with coefficients $1,\ -0.9398\mp0.2204i$.
  - Term 0 is $|0^{12}\rangle$. Terms 1 and 2 each differ from it on 7 qubits by an unbiased letter, and on no qubit by an orthogonal one.
  - So the optimum is a "triangle" of pairwise distance about 7, in the spirit of the rank-2 optimum $|0^6\rangle+c|+^6\rangle$ at distance 6.
  - The ratio still grows with $n$. Run at $n=16$ launched.
  - Two qubits of the $n=12$ optimum are inactive (all letters $0$), so it lives on 10 qubits. Its pairwise distances are $7,7,9$.
- **Product result, rank 3, $n=16$.** Ratio $3.1689$. The search got stuck: random starts put the terms too far apart, and the annealing does not pull them back together. With the $n=12$ optimum using only 10 active qubits, the evidence is that the rank-3 supremum in this class is near, and probably not above, the rank-2 value $3.40$.
- Rank-4 anneal at $n=12$ launched.
- **Rank 4, $n=12$.** The anneal reached about $3.08$ by step 700, well below the floor.
- **Theory, the result of this run** (`01-frame-renyi.md`). For any stabilizer states $s_1,\dots,s_k$, $\Psi_2(f)\ge(\sum_i|\langle s_i|f\rangle|^2)^4/(k\sum_{ij}|\langle s_i|s_j\rangle|^2)^2$ (S44140). The proof is Hölder twice on the summed stabilizer-group sign vector.
  - Spans of $k$ orthogonal stabilizer states have $\Psi_2\ge k^{-3}$, and near-orthogonal spans have $\Psi_2\ge k^{-3}/25$.
  - This is sharp: one state from each of $k$ mutually unbiased bases, with a label register, gives $\Psi_2\le k^{-3}+(k+1)2^{-m}$ (S44141).
  - So degree 3 is exact on this class. The adversary data above fit this picture: optima lift the ratio above 3 only through overlapping terms.
- **Link to the goal.** This does not settle [[S43108]]. It proves the near-orthogonal case at degree 3, below the threshold $5.929$, and it shows that any counterexample to SRE at degree above 3 must be a cluster.
- **Novelty.** Searched on 2026-12-03 (web): stabilizer Renyi entropy, stabilizer rank, superpositions of orthogonal stabilizer states. Found Leone–Oliviero–Hamma (PRL 128, 050402; arXiv:2106.12587): $M_\alpha\le\nu$ (nullity) and $M_\alpha\le2\log\mathrm{RoM}$. Found no bound of $\Psi_2$ in terms of a stabilizer frame or of orthogonal-span rank. The S42219 attempt in this ledger got degree 4 on the near-orthogonal class.
- 2026-12-03 coordinator note: main's build fails on four duplicate ids, S44540-S44543 (PRs 141 and 142). PR 148 fixes them, so do not touch them here. If this PR is ready before 148 merges, its description must say that those are the only build errors. New reservations go above S44779. My block S44140-S44179 is unused on main.
