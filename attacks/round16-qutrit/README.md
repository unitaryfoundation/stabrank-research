# Round 16 — the qutrit magic state $T_3$ (2026-09-19)

Goal: an exponent $\alpha<1/2$ in $\chi(T_3^{\otimes n})\le 3^{\alpha n}$, where
$T_3=(|0\rangle+\xi|1\rangle+\xi^2|2\rangle)/\sqrt3$, $\xi=e^{2\pi i/9}$, $\omega=\xi^3$.
State of the art before this round: $\chi(T_3^{\otimes2})=3$ (carry identity), $5\le\chi(T_3^{\otimes3})\le8$,
$\chi(T_3^{\otimes4})\le9$, so $\alpha=1/2$.

**Outcome: no $\alpha<1/2$ yet.** What was established is below; all scripts run from `stabrank/` with
`uv run python ../attacks/round16-qutrit/<script>` (they write next to themselves).

## 1. Slices and the carry state

Write $|x|=\sum_i x_i\in\mathbb Z$, $s(x)=|x| \bmod 3$, $c(x)=\lfloor |x|/3\rfloor \bmod 3$, so
$\xi^{|x|}=\xi^{s(x)}\omega^{c(x)}$. Define the **carry state** $\Phi_n=3^{-n/2}\sum_x\omega^{c(x)}|x\rangle$ (a cubic phase state,
entries in $\mathbb Q(\omega)$) and the slices $A_s=\Pi_s T_3^{\otimes n}$, $\Pi_s$ the projector onto $s(x)=s$.

- The Galois subspace $V_n=\mathrm{span}\{t_1^{\otimes n},t_4^{\otimes n},t_7^{\otimes n}\}$ of `t3_galois_lower_bound.py` equals
  $\mathrm{span}\{A_0,A_1,A_2\}$ (eigen-decomposition under $Z^{\otimes n}$). So a decomposition of $T_3^{\otimes n}$ is the same thing as a
  set of stabilizer states whose span contains all three slices.
- Each slice $A_s$ on $n$ qutrits is Clifford-equivalent to $\Phi_{n-1}$ (solve for $x_n$; $c(x',j)=c(x')+\mathrm{carry}(s(x'),j)$ and any
  function of one $\mathbb F_3$ variable is quadratic). Also $T_3^{\otimes n}=\sum_j a_j (Z^{\otimes n})^j\Phi_n$. Hence
  $$\chi(\Phi_{n-1})\le\chi(T_3^{\otimes n})\le 3\min\{\chi(\Phi_{n-1}),\chi(\Phi_n)\}.$$

## 2. Qutrit analogue of the cat$_6$ recursion (verified numerically, `phi.py`)

With $K_{b+2}=A_0$ on $b+2$ qutrits ($\cong\Phi_{b+1}$) and the stabilizer bra
$\langle\beta|=\sum_y \omega^{-[y\neq0]}\langle -y|\langle y|$,
$$T_3^{\otimes(n+b)}\propto\langle\beta|_{(x_n,y_1)}\big(T_3^{\otimes n}\otimes K_{b+2}\big),\qquad
\chi(T_3^{\otimes(n+b)})\le\chi(\Phi_{b+1})\,\chi(T_3^{\otimes n}).$$
Exponent $\log_3\chi(\Phi_{b+1})/b$. **Targets that beat $1/2$:** $\chi(\Phi_4)\le5$, $\chi(\Phi_5)\le8$, $\chi(\Phi_6)\le15$, $\chi(\Phi_7)\le26$.

More generally (uniform lift, as in the qubit Pauli-pair framework): if
$T_3^{\otimes(b+k)}=\sum_{i\le r}c_iE_i(T_3^{\otimes k})$ with $E_i$ stabilizer-preserving, then $\chi(T^{\otimes(n+b)})\le r\,\chi(T^{\otimes n})$ for $n\ge k$.
For $k=1$ the terms are **Pauli triples** $a+\xi\mu_1Pa+\xi^2\mu_2P^2a$.

## 3. Results

| statement | status | script |
|---|---|---|
| $\chi(T_3^{\otimes3})\ge6$ (was 5) | exhaustive, two independent hashings | `rank5.py`, `verify5.py` |
| $\chi(\Phi_2)=3$ (74 decompositions), $\chi(\Phi_3)=3$ (exactly 3 decompositions) | exhaustive | `phi_small.py` |
| $T_3^{\otimes3}$ is not a combination of 2 Pauli triples / stabilizer states ($7.1\cdot10^6$ terms, $2.39\cdot10^6$ distinct) | exhaustive | `triples.py 3` |
| $\chi(\Phi_4)\le6$, all $\lvert c_i\rvert=1/\sqrt3$; also termwise $S_2\times S_2$-invariant | found | `sa_phi.py`, `young_search.py 2,2 Phi 6` |
| $\chi(\Phi_5)\le12$, all $\lvert c_i\rvert=1/3$, no permutation symmetry | found | `sa_phi.py phi 5 12 1` |
| $\chi(T_3^{\otimes5})\le18$ ($=\chi(\Phi_4)\chi(T_3^{\otimes2})$; previous best product bound 24) | corollary | |
| $\Phi_4$ at rank 5: SA floor $0.4551$ (two seeds identical), Young $(2,2)$ floor $0.448$ | negative | |
| $\Phi_5$ at rank 8/9/10: SA errors $0.445/0.382/0.351$ | negative | |
| $\Phi_5$ at rank 11: SA error $0.254$; $\Phi_6$ at rank 15/24: SA errors $0.568/0.467$ (short schedule, dimension 729) | negative | `sa_phi.py` |
| $\Phi_5$ in Young $(2,2,1)$ (483840 states), rank 8/10/12: floors $0.333/0.463/0.354$, 150 sweeps; non-monotone in $r$, so **not converged** | inconclusive | `young_search.py 2,2,1 Phi r` |
| $T_3^{\otimes4}$ at rank 8: SA errors $0.326$–$0.335$ (3 seeds) | negative | `sa_phi.py T 4 8` |

How the $\ge6$ proof works: a rank-5 decomposition is 5 independent stabilizer states whose images in $\mathbb C^{27}/V_3$ have rank 2; fixing one
state $i$, the other four are collinear in $\mathbb C^{27}/(V_3+\langle s_i\rangle)$, which is an $O(N)$ projective-hash test per $i$ ($N=30240$).
The only 4-buckets come from 9 linearly dependent 5-tuples (rank 3). Since $6>3^{3/2}$, $m=3$ cannot beat $1/2$.

Exponents obtained: $\Phi_3\to1/2$ (tie), $\Phi_4\to\log_3 6/3=0.544$, $\Phi_5\to\log_3 12/4=0.565$. The sequence $3,3,6,12$ is drifting
the wrong way.

## 3b. Full-dictionary heat-bath at $n=4$ (`mates.py`, `full_hb.py`)

Every 4-qutrit stabilizer state is either pure $|j\rangle\otimes a$ or mixed $\tfrac1{\sqrt3}\sum_j|j\rangle\otimes\mu_jQ^ja$ with $a$ a 3-qutrit
stabilizer state, $(Qa,Q^2a)$ a line through $a$ in its stabilizer basis (27 choices including the trivial one) and $\mu_1,\mu_2$ arbitrary cube roots:
$30240\cdot27\cdot9+3\cdot30240=7{,}439{,}040$, the exact count. So overlaps of **all** 4-qutrit stabilizer states with a vector cost three
$30240\times27$ mat-vecs plus gathers ($\approx0.1$ s), and a heat-bath move can scan the whole dictionary ($\approx0.6$ s per move at $r=6$).

- Control: $\Phi_4$ at rank 6 found in 71 s (seed 1), verified to $3.5\cdot10^{-15}$.
- $\Phi_4$ at rank 5: **six seeds, all converge to the same floor $0.4484$** (120 sweeps, $T:0.01\to10^{-3}$), identical to the Young $(2,2)$ floor.
  Strong evidence for $\chi(\Phi_4)=6$; not a proof.
- $T_3^{\otimes4}$: rank 8 floors at $0.2746$ on three seeds, **but the rank-9 control fails** ($0.228$, $0.273$; a rank-9 decomposition exists),
  so this says nothing about rank 8. Direct $T$ targets are needles even with the full dictionary (three slices must be hit at once); use a
  three-slice cost ($\sum_s\mathrm{dist}(A_s,\mathrm{span})^2$) or search $\Phi$ targets instead.
- **Three-slice cost** (`full_hb.py Ts r seed`): cost $\sum_s\mathrm{dist}(A_s,\mathrm{span})^2$. Rank-9 control now passes 3/3 in $\approx4$ min
  (verify $10^{-16}$). **Rank 8: six seeds, 200 sweeps, all end at cost exactly $1/\sqrt3$** (distance of $T_3^{\otimes4}$ to span exactly $1/3$), i.e.
  "a rank-9 decomposition minus one term": eight terms solve two slices and two thirds of the third, and no single state among all 7.4M lowers it.
  Strong evidence for $\chi(T_3^{\otimes4})=9=3^{4/2}$, so $n=4$ is an exact tie. Not a proof.
- A proof needs the projection-lift enumeration ported to qutrits. The easy part: slicing along $x_4$ (or any of $x_i$, $\sum x_i$; all slices
  $\cong\Phi_3$ with exactly 3 optimal decompositions), a rank-5 decomposition has $M\ge2$ mixed terms; $M\le3$ forces an optimal decomposition in some
  slice and is a small finite check. The hard part is $M\in\{4,5\}$, where slice projections may be dependent and coefficients are not pinned by one slice.

## 4. Why it is harder than qubits

- **Symmetric wall comes earlier.** Termwise $S_n$-invariant stabilizer states see only $(n_1 \bmod 3,n_2\bmod3)$ (plus the three constant strings),
  while $\Phi_n$ needs $n_1+2n_2 \bmod 9$. $\Phi_n$ and $T_3^{\otimes n}$ leave the symmetric span at block size 4 (`young.py 4,1`: distance $0.471$);
  every Young shape with blocks $\le3$ still spans them. For qubits the wall is at cat$_6$, exactly where the win happens; for qutrits the last
  symmetric point is $\Phi_3=K_4$, which is the tie.
- By analogy (cat$_2$=1, cat$_4$=2 tie, cat$_6$=3 win) the qutrit win would be $\chi(K_6)=\chi(\Phi_5)\le8$. Blind SA in dimension 243 does not see it;
  Young $(3,2)$ does not even find rank 12.

## 5. Tool notes

- `lift_sa.py` (free $(b+2)$-qutrit stabilizer state contracted with $T_3$, local Clifford moves) **fails its own control** ($b=2,r=3$ exists, floor $0.230$ on
  all seeds). Same lesson as the qubit folded SA: local Clifford moves have no gradient. Do not trust its negatives.
- `young_search.py` (heat-bath with a full dictionary scan per move) is excellent on $\Phi$ targets ($\Phi_4$ rank 6 in 4 s) but misses the known
  rank-9 product decomposition of $T_3^{\otimes4}$ in $(2,2)$ (floor $0.187$): direct $T$ targets are needles because three slices must be hit at once.
  Search $\Phi$ (one $\mathbb Q(\omega)$ target), not $T$.
- `enumerate_stabilizer_states(3,3)` returns 41580 rows with phase duplicates; dedupe to 30240 first (`dedupe.py`).

## 6. Open / next

1. $\Phi_5\le8$ and $\Phi_6\le15$ in three-block Young dictionaries $(2,2,1)$, $(2,2,2)$, $(3,2,1)$ (runs in progress at the time of writing).
2. Decide $\chi(\Phi_4)=6$ exactly (slice enumeration: every $x_4$-slice is $\cong\Phi_3$ with only 3 optimal decompositions, so the fibre
   enumeration is small).
3. $k=2$ lifts: $T_3^{\otimes4}$ as 2 terms $E(T_3^{\otimes2})$ would give $\alpha=\log_3 2/2$; requires $\chi(T_3^{\otimes4})\le6$.
4. $\chi(T_3^{\otimes3})\in\{6,7,8\}$: the rank-6 test is the same hash trick over pairs (needs the symmetry group of $V_3$ to be affordable).
