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
- **Rank 4, $n=12$.** The anneal reached $3.0844$ ($\Psi_2=0.0139$) at step 687 and was stopped there, well below the floor.
- **Theory, the result of this run** (`README.md#01-frame-renyi`). For any stabilizer states $s_1,\dots,s_k$, $\Psi_2(f)\ge(\sum_i|\langle s_i|f\rangle|^2)^4/(k\sum_{ij}|\langle s_i|s_j\rangle|^2)^2$ (S44140). The proof is Hölder twice on the summed stabilizer-group sign vector.
  - Spans of $k$ orthogonal stabilizer states have $\Psi_2\ge k^{-3}$, and near-orthogonal spans have $\Psi_2\ge k^{-3}/25$.
  - This is sharp: one state from each of $k$ mutually unbiased bases, with a label register, gives $\Psi_2\le k^{-3}+(k+1)2^{-m}$ (S44141).
  - So degree 3 is exact on this class. The adversary data above fit this picture: optima lift the ratio above 3 only through overlapping terms.
- **Link to the goal.** This does not settle [[S43108]]. It proves the near-orthogonal case at degree 3, below the threshold $5.929$, and it shows that any counterexample to SRE at degree above 3 must be a cluster.
- **Novelty.** Searched on 2026-12-03 (web): stabilizer Renyi entropy, stabilizer rank, superpositions of orthogonal stabilizer states. Found Leone–Oliviero–Hamma (PRL 128, 050402; arXiv:2106.12587): $M_\alpha\le\nu$ (nullity) and $M_\alpha\le2\log\mathrm{RoM}$. Found no bound of $\Psi_2$ in terms of a stabilizer frame or of orthogonal-span rank. The S42219 attempt in this ledger got degree 4 on the near-orthogonal class.
- 2026-12-03 fresh-context referee: Correct on S44140 and on S44141. Both cards are refereed. The referee noted that "meet only in $\pm I$" in S44141 means signed stabilizer groups whose unsigned strings share only $I$; this is harmless.
- 2026-12-03 the scripts `sym_renyi.py` and `prod_renyi.py` were deleted under the lean rule, since no card points at them. They are in commit 4a35de02 of this branch.
- 2026-12-03 coordinator note: main's build fails on four duplicate ids, S44540-S44543 (PRs 141 and 142). PR 148 fixes them, so do not touch them here. If this PR is ready before 148 merges, its description must say that those are the only build errors. New reservations go above S44779. My block S44140-S44179 is unused on main.

# 01-frame-renyi

## 01 Frame Renyi inequality

### Notation

$n$ qubits. $\mathcal P_n$ is the set of $4^n$ Hermitian Pauli strings $P\in\{I,X,Y,Z\}^{\otimes n}$. For a unit vector $f$ put $x_P=\langle f|P|f\rangle\in\mathbb R$ and $\Psi_2(f)=2^{-n}\sum_Px_P^4$, as in [[S41400]].

For a stabilizer state $s$ put $\epsilon_s(P)=\langle s|P|s\rangle\in\{0,\pm1\}$. It is nonzero exactly on the $2^n$ Paulis that stabilize $s$ up to sign. Then $|s\rangle\langle s|=2^{-n}\sum_P\epsilon_s(P)P$.

### Theorem A

Let $s_1,\dots,s_k$ be stabilizer states on $n$ qubits and $f$ a unit vector. Put $p_i=|\langle s_i|f\rangle|^2$ and $S=\sum_{i,j}|\langle s_i|s_j\rangle|^2$. Then
$$\Psi_2(f)\ \ge\ \frac{(\sum_ip_i)^4}{k\,S^2}.$$

*Proof.*

*Step 1.* Put $y_P=\sum_i\epsilon_{s_i}(P)$. Since $p_i=\langle f|s_i\rangle\langle s_i|f\rangle=2^{-n}\sum_P\epsilon_{s_i}(P)x_P$,
$$\textstyle\sum_ip_i=2^{-n}\sum_Py_Px_P\le2^{-n}\|x\|_4\|y\|_{4/3}$$
by Hölder. Here $\|x\|_4^4=2^n\Psi_2(f)$.

*Step 2.* Let $U=\{P:y_P\ne0\}$. It is contained in the union of the $k$ stabilizer groups, so $|U|\le k2^n$. Hölder with exponents $\frac32$ and $3$ gives
$$\textstyle\sum_P|y_P|^{4/3}\le(\sum_Py_P^2)^{2/3}|U|^{1/3}.$$

*Step 3.* Expanding both projectors,
$$\mathrm{tr}(|s_i\rangle\langle s_i|s_j\rangle\langle s_j|)=2^{-2n}\sum_{P,Q}\epsilon_{s_i}(P)\epsilon_{s_j}(Q)\,\mathrm{tr}(PQ)=2^{-n}\sum_P\epsilon_{s_i}(P)\epsilon_{s_j}(P).$$
So $\sum_P\epsilon_{s_i}(P)\epsilon_{s_j}(P)=2^n|\langle s_i|s_j\rangle|^2$, and $\sum_Py_P^2=2^nS$.

*Step 4.* Hence $\|y\|_{4/3}\le(2^nS)^{1/2}(k2^n)^{1/4}$, and
$$\textstyle\sum_ip_i\le2^{-n}(2^n\Psi_2)^{1/4}(2^nS)^{1/2}(k2^n)^{1/4}=\Psi_2^{1/4}S^{1/2}k^{1/4}.$$
Raising to the fourth power gives the claim. $\square$

For $k=1$ it is $\Psi_2\ge F(f)^4$, the bound of [[S41400]](4).

### Corollary B (orthogonal and near-orthogonal spans)

Let $f$ be a unit vector in the span of stabilizer states $s_1,\dots,s_k$.
1. If the $s_i$ are pairwise orthogonal, then $\Psi_2(f)\ge k^{-3}$.
2. If $|\langle s_i|s_j\rangle|\le\eta$ for all $i\ne j$, with $(k-1)\eta\le\frac12$, then $\Psi_2(f)\ge\frac1{25}k^{-3}$.

So every vector with a stabilizer decomposition of $k$ near-orthogonal terms has $\Psi_2\ge\frac1{25}k^{-3}$: Renyi degree 3 on this class.

*Proof.*

1. The $s_i$ are orthonormal and $f$ lies in their span, so $\sum_ip_i=\|f\|^2=1$ and $S=k$.
2. Let $G$ be the Gram matrix of the $s_i$. By Gershgorin its eigenvalues lie in $[1-(k-1)\eta,\,1+(k-1)\eta]\subseteq[\frac12,\frac32]$, so $G$ is invertible.
   - Write $f=\sum_ic_is_i$. Then $1=\|f\|^2=c^*Gc$ and $\sum_ip_i=\|Gc\|^2=c^*G^2c\ge\lambda_{\min}(G)\,c^*Gc\ge\frac12$.
   - Also $S\le k+k(k-1)\eta^2\le k+\frac k4$, because $(k-1)\eta^2\le\frac\eta2\le\frac14$.
   - So $\Psi_2\ge(\frac12)^4/(k\cdot\frac{25}{16}k^2)=\frac1{25}k^{-3}$. $\square$

### Proposition C (degree 3 is sharp on orthogonal spans)

Let $k=2^r$ and $m\ge r$, and $n=r+m$.
- Take $k$ distinct stabilizer groups $\mathcal G_i$, $i\in\mathbb F_2^r$, on $m$ qubits from a symplectic spread. Such a spread is a set of $2^m+1$ maximal abelian subgroups of the Pauli group that pairwise meet only in $\pm I$; it exists for every $m$ and gives the complete set of mutually unbiased stabilizer bases.
- Let $|m_i\rangle$ be a stabilizer state of $\mathcal G_i$, and put $f=k^{-1/2}\sum_i|i\rangle|m_i\rangle$.

The $k$ terms $|i\rangle|m_i\rangle$ are orthonormal stabilizer states, so $\chi(f)\le k$. Moreover
$$\Psi_2(f)\le k^{-3}+(k+1)2^{-m}.$$
In particular $\Psi_2(f)\le2k^{-3}$ once $2^m\ge(k+1)k^3$.

*Proof.* Write the Paulis as $A\otimes B$, with $A=i^{a\cdot b}X^aZ^b$ on the $r$ label qubits and $B$ on the $m$ qubits. Then
$$x_{A\otimes B}=\tfrac1k\sum_{i,j}\langle i|A|j\rangle\langle m_i|B|m_j\rangle,$$
and $\langle i|A|j\rangle\ne0$ only for $j=i+a$, where it has modulus 1.

- **Case $a\ne0$.** Here $|m_j\rangle$ and $B|m_j\rangle$ belong to the same basis of the spread, and $|m_i\rangle$ to a different, mutually unbiased one. So $|\langle m_i|B|m_{i+a}\rangle|=2^{-m/2}$ and $|x|\le2^{-m/2}$. There are at most $k^2\,4^m$ such Paulis ($k-1$ values of $a$, $k$ of $b$, $4^m$ of $B$). So these Paulis contribute $2^{-n}\sum x^4\le2^{-n}k^24^m2^{-2m}=k2^{-m}$.
- **Case $a=0$, $B=I$.** Here $x=\frac1k\sum_i(-1)^{b\cdot i}=[b=0]$. These Paulis contribute $2^{-n}=k^{-1}2^{-m}$.
- **Case $a=0$, $B\ne I$.** $B$ lies, up to sign, in at most one group $\mathcal G_{i_0}$. Then $x=\pm\frac1k(-1)^{b\cdot i_0}$ if it lies in one, and $x=0$ otherwise. There are $k(2^m-1)$ choices of $B$ in the union of the groups and $k$ choices of $b$. They contribute $2^{-n}k^2(2^m-1)k^{-4}\le k^{-3}$.

Summing the three cases gives $\Psi_2\le k^{-3}+k2^{-m}+k^{-1}2^{-m}\le k^{-3}+(k+1)2^{-m}$. $\square$

So on spans of $k$ orthogonal stabilizer states the Renyi degree is exactly 3: Corollary B gives at least 3, and Proposition C gives at most 3. A counterexample to Renyi degree $D>3$, such as a refutation of [[S43108]], must therefore use decompositions whose terms are far from orthogonal: clusters, with $S\gg k$ or $\sum_ip_i\ll1$. The rank-2 floor $3.40$ of [[S41480]] comes from exactly such a pair, at overlap $2^{-3}$.
