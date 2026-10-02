# Round 12: magic code states with $k=2$ (2026-09-17)

Qassim–Pashayan–Gosset, Eq. (13) and Theorem 4: for a linear code $L\subseteq\mathbb F_2^m$ of dimension $k<m/2$, $\lvert\hat L\rangle\propto\sum_{x\in L^\perp}\omega^{\lvert x\rvert}\lvert x\rangle$ gives $\alpha\le\log_2\chi(\hat L)/(m-2k)$; $\text{cat}_m$ is $k=1$. Their open question: is there a code with $\log_2\chi(\hat L)/(m-2k)<\log_23/4$? For $k=2$, $m=10$ this needs $\chi(\hat L)\le5$ (and would give $\chi(T^{\otimes8})\le10$).

For $k=2$ the code is given by the sizes $(a,b,c)$ of the regions (only $v_1$, only $v_2$, both), $L^\perp=\{x:p(A)=p(B)=p(C)\}$, so $\hat L=\text{cat}_a\otimes\text{cat}_b\otimes\text{cat}_c+\text{cat}_a'\otimes\text{cat}_b'\otimes\text{cat}_c'$; $c=0$ is the product $\text{cat}_a\otimes\text{cat}_b$. `codestates.py` builds the state on $m-2$ qubits; `first_pass.py` runs the plain C++ SA at increasing rank (upper bounds only).

Two exact facts:
- contracting a qubit of a region with $\langle0\rvert$ maps $(a,b,c)$ to the code with that region one smaller (a region of size 1 disappears and leaves the product of the other two cats), so $\chi$ is monotone under shrinking regions;
- $(a,1,1)\cong T^{\otimes a}$ by a Clifford (the two single qubits are copies of the parity, and the extra phase $i^{p(x)}$ is $e^{-i\pi Z^{\otimes a}/4}$ up to a scalar).

Hence every $(a,b,c)$ with $a\ge5$, $b,c\ge1$ has $\chi\ge\chi(T^{\otimes5})=6$, and every product with a factor $\text{cat}_{\ge7}$ has $\chi\ge6$. For $m=10$ this excludes 9 of the 13 codes. Left: $(4,4,2)$ and $(4,3,3)$, both excluded if $\chi\big((3,3,1)\big)\ge6$ (a five-qubit vector; SA finds 6 and nothing lower), and the products $\text{cat}_6\otimes\text{cat}_4$ (SA: 6) and $\text{cat}_5\otimes\text{cat}_5$ ($\le9$).

## $\chi\big((3,3,1)\big)=6$ (2026-09-18, computer-assisted)

Five-qubit vector; the method is the vocabulary argument of the note (Lemma 7.1), without symmetry reduction beyond the 4 qubit permutations that fix the state.

1. `lb_step1.py`: for all $2046$ signed Paulis, SA certificates that the projected 4-qubit target has rank $\le4$: $340$ certified (rank 3: 83, rank 4: 257), $1706$ undecided. The smallest projected rank is 3, so the plain recursion gives only $\chi\ge4$.
2. `lb_exact.py`: the undecided ones, on $380$ orbit representatives, by the exact C++ enumeration (`ProjectionLevels`, levels 2–4, $m=1,\dots,4$): $1272$ signed Paulis proven non-cheap (no ray-spanned subspace of dimension $\le4$ contains the projected target), $606$ cheap; none left undecided. Consistency: all $172$ signed Paulis that had both an SA certificate and an exact verdict agree.
3. `lb_vocab.py sound`: $774$ allowed signed stabilizers; exactly $448$ signed Lagrangians lie inside that set, so every term of a decomposition of rank $\le5$ is one of $448$ states.
4. `lb_search.py sound`: no subset of at most 5 of these spans the state (all $\binom{448}{3}$ triples, all pairs above each triple through a $3\times3$ Gram determinant; 19 min; the planted self-test recovers its solution). Hence $\chi\ge6$, and the SA finds rank 6.

Consequences: $(4,4,2)$ and $(4,3,3)$ shrink to $(3,3,1)$, so both have $\chi\ge6$. For $k=2$, $m=10$ the only codes that could still have $\chi(\hat L)\le5$ are the products $\text{cat}_6\otimes\text{cat}_4$ and $\text{cat}_5\otimes\text{cat}_5$ (`prod_search.py`, log in `prod_search.log`).

Caveats: floating-point tests with tolerance $10^{-10}$ on $O(1)$ quantities; completeness rests on the C++ enumeration, as for Theorems 4.1, 4.2 and 7.2 of the note.

## The two products at rank 5 (2026-09-18, `prod_search.py`, `prod_search.log`)

Positive control: $\text{cat}_6\otimes\text{cat}_4$ at rank 6, unsliced heat-bath engine, 10/10 chains converge (100k moves, 13 min).

| target | setup | result |
|---|---|---|
| $\text{cat}_6\otimes\text{cat}_4$, rank 5 | $ZZ$ inside the $\text{cat}_6$ factor, $A=\phi\otimes\text{cat}_4\otimes\text{cat}_4$, $(p,k)=(4,1)$, 40 decompositions × 4 chains | 0 hits, floor $0.331$ |
| | $ZZ$ inside the $\text{cat}_4$ factor, $(3,2)$, 15 × 4 chains | 0 hits, floor $0.342$ |
| | unsliced, 20 chains × 150k moves | 0 hits, floor $0.320$ |
| $\text{cat}_5\otimes\text{cat}_5$, rank 5 | $ZZ$ inside a factor: kept slice has rank $>4$, no stage 1 | — |
| | unsliced, 20 chains × 150k moves | 0 hits, floor $0.526$ |

The floors ($0.32$–$0.53$) are far above anything seen near a solution ($0.02$–$0.05$ at $n=7$ where solutions existed, $0.14$ where none were found). So for $k=2$, $m=10$ nothing reaches $\chi(\hat L)\le5$: nine codes are excluded exactly, two more by $\chi((3,3,1))=6$, and the two products by search only.

Smallest rank at which the plain SA succeeds (8 chains; upper bounds, and known to be unreliable at 6 qubits and above, e.g. it misses $\chi(T^{\otimes6})=6$):

| $m$ | codes |
|---|---|
| 6 | (5,1,0):3, (4,2,0):2, (4,1,1):4, (3,3,0):3, (3,2,1):4, (2,2,2):2 |
| 7 | (6,1,0):3, (5,2,0):3, (5,1,1):6, (4,3,0):4, (4,2,1):5, (3,3,1):6, (3,2,2):4 |
| 8 | (7,1,0):6, (6,2,0):3, (6,1,1):8, (5,3,0):6, (5,2,1):7, (4,4,0):4, (4,3,1):8, (4,2,2):4, (3,3,2):8 |
| 10 | (8,2,0):6, (6,4,0):6, (6,2,2):6, all others: nothing up to 8 |

Timing on the laptop: unsliced heat-bath engine on 8 qubits with $k=5$: 4.4 ms/move, 7 min per 100k-move chain.
