# Referee report on S0316 (Pauli symmetries pass to terms) and S0317 (additive W-product bound)

Status: DONE (2026-10-03). Verdict on S0316: Correct. Verdict on S0317: Correct with fixes (F1 to F4, none of which changes the sealed Statement). No counterexample was found to either Statement, by argument or by exhaustive computation on up to 4 qubits.

Referee of [[S0316]] and [[S0317]], proof pointers `writeup/series/06e_w_product_additive.tex` (Note 6e: Lemma 1, Corollary 2, Theorem 3) and `attacks/dicke-program/proofs/w_product_additive.tex` (its source). Script `attacks/dicke-program/referees/check_s0316_s0317.py`, log `check_s0316_s0317.log` in the same directory, run under `scripts/run_capped.py --gib 2 --floor 10`. Nothing under `ledger/` and neither proof file was edited. Verdicts: Correct / Correct with fixes / Wrong.

Notation. $\chi$ is the stabilizer rank of [[S0001]]. A stabilizer state is a nonzero vector on the ray of a stabilizer state; $\chi$ is invariant under nonzero scalars, so normalisations are ignored. A Hermitian Pauli operator on $n$ qubits is $\theta X^uZ^v$ with $u,v\in\mathbb F_2^n$ and the phase $\theta\in\{\pm1,\pm i\}$ chosen so that the operator is Hermitian; its $X$-part is $u$. For a Hermitian Pauli operator $Q$ and a sign $\epsilon$, $\Pi^\epsilon_Q=(\mathbb 1+\epsilon Q)/2$ is the projector onto the $\epsilon$-eigenspace of $Q$. For a stabilizer state $s$, $G_s$ is its stabilizer group (the $2^n$ commuting Hermitian Pauli operators $g$ with $gs=s$) and $\mathcal L_s$ is the set of Pauli operators having $s$ as an eigenvector, taken modulo phase (the Lagrangian of Note 6e). A decomposition of a vector $\phi$ is an expression $\phi=\sum_{j\le r}c_js_j$ with stabilizer states $s_j$ and complex $c_j$; it is optimal if $r=\chi(\phi)$. $W_m$, $D^n_k$, $\delta_{n,k}$ are as in [[S0004]]; $\psi_{a,b}$, $\gamma(a,b)$ as in [[S0301]]; $e_i$ is the $i$th unit string; $|x|$ is the Hamming weight of a string $x$.

## 0. What is being refereed

S0316, Statement: for $\phi\ne0$, a Hermitian Pauli operator $P$ with $P\phi=\pm\phi$ and a Hermitian Pauli operator $Q$ anticommuting with $P$: (a) $\chi(\Pi^\epsilon_Q\phi)=\chi(\phi)$ for both signs $\epsilon$; (b) every term $s$ of every optimal decomposition of $\phi$ satisfies $Ps=\pm s$; (c) every term of an optimal decomposition of $\psi_{a,b}$ is an eigenvector of $Z_L=\prod_{i\le a}Z_i$ and of $Z_R=\prod_{j>a}Z_j$ and is supported on the strings of bidegree (odd, odd); (d) every term of an optimal decomposition of $\delta_{n,k}$, $0<k<n$, is supported on the strings of weight congruent to $k$ modulo $2$.

S0317, Statement: for a partition $\{1,\dots,n\}=B_1\sqcup\dots\sqcup B_k$ with $|B_j|=m_j\ge1$ and $\phi=\sum\alpha_{i_1\cdots i_k}|e_{i_1}+\dots+e_{i_k}\rangle$ over $i_j\in B_j$ with all coefficients nonzero, $\chi(\phi)\ge\sum_j\lceil m_j/2\rceil-(k-1)$; the three special cases listed (tensor products of $W$ states, $\gamma(a,b)$ and its weighted form, and $k=1$: $\chi(\sum_{i\le m}\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$).

I re-derive both from the definition of $\chi$. The only inputs are the four standard facts of Section 1, which Note 6e cites from Note 0 and which I reprove.

## 1. Preliminaries (Note 0, Lemma 1, reproved)

Lemma 1.1 (Pauli projections). Let $s$ be a stabilizer state, $Q$ a Hermitian Pauli operator, $\epsilon$ a sign. If $Q$ commutes with every element of $G_s$ then $Qs=\pm s$ and $\Pi^\epsilon_Qs\in\{s,0\}$, with $\Pi^\epsilon_Qs=0$ exactly when $Qs=-\epsilon s$. Otherwise $\Pi^\epsilon_Qs$ is a stabilizer state.

Proof. If $Q$ commutes with $G_s$, then $Qs$ is fixed by every $g\in G_s$; the joint fixed space of $G_s$ is the line through $s$, so $Qs=cs$, and $c=\pm1$ because $Q^2=\mathbb 1$. Otherwise some $g\in G_s$ anticommutes with $Q$. Then $\langle s,Qs\rangle=\langle gs,Qgs\rangle=-\langle s,Qs\rangle$, so $\langle s,Qs\rangle=0$ and $\|\Pi^\epsilon_Qs\|^2=\|s\|^2/2\ne0$. The elements of $G_s$ commuting with $Q$ form a subgroup $G_0$ of index $2$; $\epsilon Q$ and $G_0$ fix $\Pi^\epsilon_Qs$ and generate an abelian group of $2^n$ Hermitian Pauli operators that does not contain $-\mathbb 1$ (if $-\mathbb 1=\epsilon Qh$ with $h\in G_0$ then $Q=-\epsilon h$ would commute with $g$). Its joint fixed space is a line, so $\Pi^\epsilon_Qs$ is a stabilizer state. $\square$

Corollary 1.2 (self-commutant). A Hermitian Pauli operator that commutes with every element of $\mathcal L_s$ has $s$ as an eigenvector with eigenvalue $\pm1$. This is the first case of Lemma 1.1.

Lemma 1.3 (restrictions and fixed factors). For a qubit $p$ and a bit $\beta$, the restriction of a vector to $\{x_p=\beta\}$, viewed on the remaining $n-1$ qubits, maps a stabilizer state to a stabilizer state or to zero. Consequently $\chi$ does not increase under Pauli projections and restrictions, and $\chi(\psi\otimes|\beta\rangle)=\chi(\psi)$.

Proof. The restriction is $\Pi^{\pm}_{Z_p}$ followed by deletion of the factor $|\beta\rangle_p$. By Lemma 1.1 the projection of $s$ is zero or a stabilizer state $|\beta\rangle_p\otimes t$; the elements of its stabilizer group that act trivially on qubit $p$ form an abelian group of $2^{n-1}$ operators fixing $t$, so $t$ is a stabilizer state. Applying a projection or restriction termwise to a decomposition gives a decomposition of the image with at most as many terms. For the last claim, $\le$ is termwise tensoring and $\ge$ is the restriction to $\{x_p=\beta\}$. $\square$

Lemma 1.4. In an optimal decomposition $\phi=\sum_{j\le r}c_js_j$ of $\phi\ne0$ the coefficients are nonzero and the terms are linearly independent. (A zero coefficient or a linear dependence would give a decomposition with $r-1$ terms.)

## 2. S0316: re-derivation

Claim (a). Let $P\phi=\lambda\phi$, $\lambda=\pm1$. Since $PQ=-QP$, $P(Q\phi)=-\lambda Q\phi$, so $\Pi^\lambda_PQ\phi=0$, while $\Pi^\lambda_P\phi=\phi$. Hence $\Pi^\lambda_P\Pi^\epsilon_Q\phi=\frac12\Pi^\lambda_P(\phi+\epsilon Q\phi)=\frac12\phi$. By Lemma 1.3, $\chi(\phi)=\chi(\Pi^\lambda_P\Pi^\epsilon_Q\phi)\le\chi(\Pi^\epsilon_Q\phi)\le\chi(\phi)$. The argument is symmetric in $\lambda$ and in $\epsilon$, so eigenvalue $-1$ needs no separate treatment, and $\Pi^\epsilon_Q\phi\ne0$ comes for free. Correct.

Claim (b). Let $\phi=\sum_{j\le r}c_js_j$ be optimal, $r=\chi(\phi)\ge1$. Suppose a Hermitian Pauli operator $Q$ with $Qs_1=\eta s_1$, $\eta=\pm1$, anticommutes with $P$. Then $\Pi^{-\eta}_Qs_1=0$ and $\Pi^{-\eta}_Q\phi=\sum_{j\ge2}c_j\Pi^{-\eta}_Qs_j$ is a combination of at most $r-1$ stabilizer states (Lemma 1.1), so $\chi(\Pi^{-\eta}_Q\phi)\le r-1$, or $\Pi^{-\eta}_Q\phi=0$ when $r=1$. Both contradict (a), which gives $\chi(\Pi^{-\eta}_Q\phi)=r$ and $\Pi^{-\eta}_Q\phi\ne0$. So $P$ commutes with every element of $\mathcal L_{s_1}$, and Corollary 1.2 gives $Ps_1=\pm s_1$. The index $1$ was arbitrary. Correct.

Claim (c). Every point of the support of $\psi_{a,b}$ has weight $1$ on each side, so $Z_L\psi_{a,b}=Z_R\psi_{a,b}=-\psi_{a,b}$, and (b) makes every term an eigenvector of both. A $Z_L$-eigenvector is supported on strings whose left weight has one parity, and likewise on the right, so each term is supported in one of the four bidegree-parity classes. Let $\Pi_C$ be the coordinate projector onto a class $C\ne$ (odd, odd). Then $0=\Pi_C\psi_{a,b}=\sum_{j:\,\mathrm{supp}\,s_j\subseteq C}c_js_j$, and Lemma 1.4 makes the index set empty. Correct, including $a=1$ or $b=1$ (then $Z_L=Z_1$ and the terms are $|1\rangle\otimes t$).

Claim (d). $Z^{\otimes n}\delta_{n,k}=(-1)^k\delta_{n,k}$; the same argument with the two weight parities. Correct; the restriction $0<k<n$ is not needed ($\delta_{n,0}$ and $\delta_{n,n}$ are basis vectors).

### 2.1 Probes of the title "every term of every optimal decomposition, every Pauli symmetry"

- Eigenvalue $-1$: covered; the proof is symmetric in $\lambda$. All of (c) is the case $\lambda=-1$.
- Phases: if $P'=\theta P$ is any Pauli operator ($P$ Hermitian, $\theta\in\{\pm1,\pm i\}$) with $P'\phi=c\phi$, then $P\phi=\theta^{-1}c\,\phi$ and $\theta^{-1}c=\pm1$ because $P^2=\mathbb 1$. So "symmetry up to a phase" reduces to the Hermitian case, and the conclusion reads $P's=\pm\theta s$. The Statement loses nothing by restricting to Hermitian $P$.
- Non-unique optimal decompositions: the proof takes an arbitrary optimal decomposition and an arbitrary term; no choice is made. Section 3 tests targets with up to 379 optimal decompositions.
- Coefficient ambiguity: the conclusion $Ps=\pm s$ is about the ray of $s$ and is unaffected by rescaling $c_js_j$. Zero coefficients and proportional terms cannot occur (Lemma 1.4).
- The hypothesis on $Q$: (a) is a statement about a given $Q$; (b) does not mention $Q$ and holds for every $P$ with $P\phi=\pm\phi$, including $P=\pm\mathbb 1$, where no anticommuting $Q$ exists and (b) is trivial. The Statement's sentence structure puts $Q$ in the hypothesis of both; harmless, since for $P\ne\pm\mathbb 1$ a $Q$ always exists.
- Optimality cannot be dropped: $|11\rangle=(|00\rangle+|11\rangle)-|00\rangle$ has linearly independent terms, and the first is not a $Z_1$-eigenvector although $Z_1|11\rangle=-|11\rangle$. The card says this. The proof uses optimality exactly once, in "$\chi(\Pi^{-\eta}_Q\phi)\le r-1<\chi(\phi)$".
- Non-Pauli symmetries: not claimed. The qubit 3-cycle fixes $W_3$ and does not fix the terms of $W_3=|100\rangle+(|010\rangle+|001\rangle)$. The title says "Pauli", correctly.

I could not break the Statement. The title is accurate as written.

## 3. S0316: exhaustive tests on 2, 3 and 4 qubits

The script builds the dictionaries of all stabilizer states on $n=2,3,4$ qubits ($60$, $1{,}080$, $36{,}720$ states) by closing $|0^n\rangle$ under $H$, $S$, CNOT; it shares no code with the dictionaries of the proof pointers. For a target $\phi$ of rank $2$ it lists every pair $\{s_i,s_k\}$ with $\phi\in\mathrm{span}(s_i,s_k)$, and for rank $3$ (on $3$ qubits) every triple, after checking that no smaller decomposition exists. Candidates are found in floating point (tolerance $10^{-9}$) and confirmed by least squares. Each term of each decomposition is tested for $Ps=\pm s$.

| row | qubits | target $\phi$ | symmetries $P$ (eigenvalue) | $\chi(\phi)$ | optimal decompositions | terms with $Ps\ne\pm s$ |
|---|---|---|---|---|---|---|
| 1 | 2 | generic in the eigenspace | $ZZ$ ($+1$) | 2 | 15 | 0 |
| 2 | 2 | generic in the eigenspace | $ZZ$ ($-1$) | 2 | 15 | 0 |
| 3 | 2 | generic in the eigenspace | $XY$ ($+1$) | 2 | 15 | 0 |
| 4 | 2 | generic in the eigenspace | $XY$ ($-1$) | 2 | 15 | 0 |
| 5 | 3 | $W_3$ | $ZZZ$ ($-1$) | 2 | 6 | 0 |
| 6 | 3 | $\sum_i\alpha_i\lvert e_i\rangle$, random $\alpha_i$ | $ZZZ$ ($-1$) | 3 | 379 | 0 |
| 7 | 3 | planted rank 3, two trials each | $ZZZ$ ($-1$), $ZZZ$ ($+1$), $XXI$ ($+1$), $YYY$ ($+1$) | 3 | 379 in all eight | 0 |
| 8 | 3 | planted rank 3, two trials each | $XYZ$ ($-1$), $IIZ$ ($-1$) | 3 | 379 and 3 in each | 0 |
| 9 | 4 | $W_4$ | $ZZZZ$ ($-1$) | 2 | 15 | 0 |
| 10 | 4 | $\psi_{1,3}=\lvert1\rangle\otimes W_3$ | $Z_L=ZIII$ ($-1$), $Z_R=IZZZ$ ($-1$) | 2 | 6 | 0 |
| 11 | 4 | $D^4_2$ | $ZZZZ$ ($+1$), $XXXX$ ($+1$) | 2 | 6 | 0 |
| 12 | 4 | planted rank 2, one trial each | $ZZZZ$ ($-1$), $XYZI$ ($-1$), $YYXX$ ($+1$) | 2 | 1 each | 0 |

Row 10 is a direct instance of claim (c): the six optimal decompositions of $\psi_{1,3}$ over the full four-qubit dictionary are exactly $\lvert1\rangle$ tensored with the six of $W_3$ (row 5).

"Planted" targets are random complex combinations of two or three stabilizer states drawn from the stated eigenspace of $P$; the search is over all pairs or triples of the full dictionary, so a decomposition with a term outside the eigenspace would be found if it existed. For each rank-3 target on 3 qubits the script also confirms claim (a): $\chi(\Pi^\epsilon_Q\phi)>2$ for all $64$ pairs $(Q,\epsilon)$ with $Q$ anticommuting with $P$.

The lists of [[S0325]] at $(3,3)$, $(3,4)$, $(4,4)$ cannot test S0316. They are enumerated on $a+b-2$ qubits after the reduction $\gamma(a,b)=\chi(g_{a-1}\otimes g_{b-1})$, and the statement that every optimal decomposition of $\psi_{a,b}$ on $a+b$ qubits arises from the reduced list is [[S0326]](1), which is S0316 itself. Mapped back, every listed term is $|1\rangle\otimes|1\rangle\otimes t$ up to the CNOT circuit and satisfies (c) by construction. A direct test at $(3,3)$ would need all triples of the $315{,}057{,}600$ six-qubit stabilizer states and is out of budget. The rows $\psi_{1,3}$ and $W_4$ above are the largest instances of (c) and (d) checked without the reduction.

## 4. S0317: re-derivation

Write $m=(m_1,\dots,m_k)$, $\mathcal W(m)$ for the class of vectors $\phi$ of the Statement, $\mu(m)=\min\{\chi(\phi):\phi\in\mathcal W(m)\}$, and $\beta(m)=\sum_j\lceil m_j/2\rceil-(k-1)$. Every support point of $\phi\in\mathcal W(m)$ has weight $1$ on each block, so $Z_{B_j}\phi=-\phi$ with $Z_{B_j}=\prod_{i\in B_j}Z_i$. Claim: $\mu(m)\ge\beta(m)$, by induction on $n=\sum_jm_j$. Fix $\phi\in\mathcal W(m)$, $r=\chi(\phi)$, and an optimal decomposition $\phi=\sum_{l\le r}c_ls_l$.

Case 1: $k=1$, $m_1\le2$. $\beta(m)=1\le r$ since $\phi\ne0$. This contains the base $n=1$.

Case 2: $k\ge2$ and some $m_j\le2$. Pick $p\in B_j$; restrict to $x_p=1$ and, if $m_j=2$, the other coordinate of $B_j$ to $0$. The restriction is $\sum\alpha_{i_1\cdots i_k}|e_{i_1}+\dots+e_{i_k}\rangle$ over the index tuples with $i_j=p$, which is an element of $\mathcal W(m')$ on the other blocks tensored with a basis vector on $B_j$, where $m'$ is $m$ with the entry $m_j$ deleted ($k-1\ge1$ blocks, $n-m_j<n$ qubits). By Lemma 1.3 and induction, $r\ge\mu(m')\ge\beta(m')$, and $\beta(m')=\beta(m)-\lceil m_j/2\rceil+1=\beta(m)$ because $\lceil m_j/2\rceil=1$ and the count $k-1$ of the correction drops by one. Correct for $m_j=1$ and $m_j=2$.

Case 3: every $m_j\ge3$. If every term is a computational basis vector, linear independence of distinct basis vectors gives $r\ge|\mathrm{supp}\,\phi|=\prod_jm_j\ge\sum_jm_j\ge\sum_j\lceil m_j/2\rceil\ge\beta(m)$ (the first inequality from $xy\ge x+y$ for $x,y\ge2$, an equality when $k=1$). Otherwise some term, say $s_1$, is not a basis vector; then $\mathcal L_{s_1}$ is not the group of the $Z^v$, and since both have $2^n$ elements modulo phase, $\mathcal L_{s_1}$ contains a Hermitian $Q=\theta X^uZ^v$ with $u\ne0$. By S0316(b), $Z_{B_j}s_1=\pm s_1$ for every $j$, so $Z_{B_j}\in\mathcal L_{s_1}$ commutes with $Q$, that is, $|u\cap B_j|$ is even for every $j$. As $u\ne0$, some block $B_j$ contains two distinct coordinates $p,q$ with $u_p=u_q=1$. Let $Qs_1=\eta s_1$. Then $\chi(\Pi^{-\eta}_Q\phi)\le r-1$ (the first term is annihilated, Lemma 1.1). Restrict $\Pi^{-\eta}_Q\phi=(\phi-\eta Q\phi)/2$ to $x_p=x_q=0$. $Q\phi$ is supported on $\{x+u:x\in\mathrm{supp}\,\phi\}$, and $(x+u)_p=(x+u)_q=0$ forces $x_p=x_q=1$, impossible because $x$ has weight $1$ on $B_j$. So the restriction of $Q\phi$ vanishes, and the restriction of $\Pi^{-\eta}_Q\phi$ is $\frac12\sum\alpha_{i_1\cdots i_k}|e_{i_1}+\dots+e_{i_k}\rangle$ over the tuples with $i_j\notin\{p,q\}$: an element of $\mathcal W(m-2e_j)$ (here $e_j$ is the $j$th unit vector of $\mathbb Z^k$) tensored with $|00\rangle_{pq}$, nonzero because $m_j-2\ge1$. By Lemma 1.3 and induction, $r-1\ge\mu(m-2e_j)\ge\beta(m-2e_j)=\beta(m)-1$, using $\lceil(m_j-2)/2\rceil=\lceil m_j/2\rceil-1$. Correct.

The three cases are exhaustive, so $\mu(m)\ge\beta(m)$. $W_{m_1}\otimes\dots\otimes W_{m_k}$ is the element of $\mathcal W(m)$ with all coefficients equal, $k=2$ gives $\gamma(a,b)\ge\lceil a/2\rceil+\lceil b/2\rceil-1$ and its weighted form, and $k=1$ gives $\chi(\sum_{i\le m}\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$. Every clause of the Statement is proved.

### 4.1 Off-by-one and empty-block probes

- $m_j=1$ in Case 2: the block contributes $\lceil1/2\rceil=1$ and removing it removes one unit of the correction; net $0$. Check: $\beta(1,b)=\lceil b/2\rceil$, and $\psi_{1,b}=|1\rangle\otimes W_b$ has rank $\lceil b/2\rceil$. Tight.
- $m_j=2$ in Case 2: same count. Check: $\beta(2,b)=\lceil b/2\rceil=\gamma(2,b)$, $\beta(2,2)=1$ and $\psi_{2,2}$ is a stabilizer state. Tight.
- Why Case 2 cannot be folded into Case 3: with $m_j=2$ and $u\supseteq B_j$ the restriction to $x_p=x_q=0$ kills $\phi$. Case 3 is only entered with all $m_j\ge3$, so $m_j-2\ge1$ and the restricted vector is nonzero with all coefficients nonzero. The descent $m_j\to m_j-2$ can land on $1$ or $2$, which Cases 1 and 2 absorb at the next step.
- Empty blocks: excluded by $m_j\ge1$ in the Statement, and never created (Case 2 deletes a whole block and lowers $k$; Case 3 leaves $m_j-2\ge1$). $k$ never reaches $0$ because Case 2 requires $k\ge2$.
- All blocks of size $1$ or $2$: $\beta=k-(k-1)=1$; the vector is nonzero. Consistent (for unit weights it is a stabilizer state).
- The all-basis-vector branch at $k=1$: $r\ge m_1\ge\lceil m_1/2\rceil$. Fine.

### 4.2 The bound against known values

$\beta(a,b)=\lceil a/2\rceil+\lceil b/2\rceil-1$ against the ledger values of $\gamma(a,b)$:

| $(a,b)$ | $(1,b)$ | $(2,b)$ | $(3,3)$ | $(3,4)$ | $(4,4)$ | $(3,5)$ | $(3,6)$ |
|---|---|---|---|---|---|---|---|
| $\beta$ | $\lceil b/2\rceil$ | $\lceil b/2\rceil$ | 3 | 3 | 3 | 4 | 4 |
| $\gamma$ | $\lceil b/2\rceil$ | $\lceil b/2\rceil$ | 3 | 4 | 4 | 5 | 5 |

No violation; tight at $(1,b)$, $(2,b)$, $(3,3)$ and strict by one at the other four cells, as the card's Description says. Numerical checks on 4 qubits (same script, Part B):

| target (after the CNOT reduction of Note 6e where stated) | bound | result |
|---|---|---|
| $\sum_{i,j\le3}\alpha_{ij}\lvert e_i+f_j\rangle$, three random weightings, reduced to 4 qubits | 3 | not a stabilizer state, no two-term decomposition |
| $\psi_{3,3}$, reduced to 4 qubits | 3 | same |
| $\sum_{i\le5}\alpha_i\lvert e_i\rangle$, three random weightings, reduced to 4 qubits | 3 | same |
| $\gamma\lvert0^m\rangle+\sum_{i\le m}\alpha_i\lvert e_i\rangle$, $m=3,4$, 200 weightings each (unit weights, random unit-phase weights in $\{\pm1,\pm i\}$, random complex) | 2 | never a stabilizer state |

The unit-phase weightings in the last row are sampled, not enumerated.

Random weights at $W_3$ give $\chi=3>\lceil3/2\rceil$ (Section 3, row 6): the weighted bound is a bound on the minimum $\mu(m)$ and is not attained by generic weights. The Statement claims no tightness, so this is not a defect.

## 5. The $k=1$ clause and GAP 2 of the 2026-10-01 paper review

The review's finding: the class $\mathcal W(m)$ at $k=1$ has no $|0^m\rangle$ component, while the weighted $W$ theorem of the companion paper (`writeup/wstate/main.tex`, Theorem `thm:weighted` and Proposition `prop:weighted`) is $\chi(\gamma|0^m\rangle+\sum_{i\le m}\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ for every complex $\gamma$ and nonzero $\alpha_i$, extended to Clifford orbits. With $\gamma\ne0$ the symmetry $Z^{\otimes m}$ is lost and the proof of Section 4 does not apply.

Where the overstatement is and is not:

- The sealed Statement of S0317 does not have it. Its $k=1$ clause is "$\chi(\sum_{i\le m}\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ for nonzero $\alpha_i$", which is exactly what is proved.
- The card's title ("k = 1 is the weighted W theorem") and Description ("the $k=1$ case reproves the weighted $W$ theorem of the companion paper ([[S0030]] ...)") do have it: they identify the $\gamma=0$ lower bound with a theorem that allows any $\gamma$. Also, [[S0030]]'s Statement is the equality $\chi(W_n)=\lceil n/2\rceil$; S0317 gives its lower bound only.
- The series file `06e_w_product_additive.tex` already contains the repair (last sentence of the proof of Theorem 3). The source `attacks/dicke-program/proofs/w_product_additive.tex` does not; it defines the weighted $W$ theorem as the $\gamma=0$ statement and is self-consistent, but the two proof pointers now differ.

The proposed fix is valid. Let $\phi_\gamma=\gamma|0^m\rangle+\sum_{i\le m}\alpha_i|e_i\rangle$ with nonzero $\alpha_i$, and $\Pi=\Pi^-_{Z^{\otimes m}}$, the projector onto odd-weight strings. Then $\Pi\phi_\gamma=\sum_i\alpha_i|e_i\rangle=\phi_0$, and by Lemma 1.3, $\chi(\phi_\gamma)\ge\chi(\Pi\phi_\gamma)=\chi(\phi_0)\ge\lceil m/2\rceil$. Nothing else is used; in particular no symmetry of $\phi_\gamma$ is needed, because the projection is applied to the target before any decomposition is examined. The Clifford-orbit form of `thm:weighted` then follows from Clifford invariance of $\chi$ and the orbit lemma of the companion paper, which Note 6e does not reprove. The script confirms $\chi(\phi_\gamma)\ge2$ at $m=3,4$ (Part B). The same one-line argument gives the general form: adding to any $\phi\in\mathcal W(m)$ a vector supported outside the strings that are odd on every block does not lower $\chi$ below $\beta(m)$ (apply $\prod_j\Pi^-_{Z_{B_j}}$).

## 6. Fixes

S0316: none required. Optional editorial note for the Description: (b) holds for every Hermitian $P$ with $P\phi=\pm\phi$ whether or not a $Q$ is named, and (d) holds for $k=0,n$ as well.

S0317 (the Statement stands; all four are edits outside the sealed Statement):

- F1. Title and Description: replace "k = 1 is the weighted W theorem" by "k = 1 is the weighted $W$ lower bound without a $|0^m\rangle$ component", and state that the companion theorem with $\gamma|0^m\rangle$ follows by the odd-parity projector $\Pi^-_{Z^{\otimes m}}$ (Section 5). If the $\gamma\ne0$ form is to be cited from the ledger, it needs its own card (Statements are immutable); it is a one-line corollary of S0317.
- F2. Description: "the $k=1$ case reproves ... [[S0030]]" should read "reproves the lower bound of [[S0030]]". S0317 does not give $\chi(W_n)\le\lceil n/2\rceil$.
- F3. Sync the proof pointers: add the $\gamma$ sentence of `06e_w_product_additive.tex` to `attacks/dicke-program/proofs/w_product_additive.tex`, or drop the second pointer from `proofs:`.
- F4. `uses`: both cards rest on Note 0, Lemma 1 (Pauli projections and restrictions send stabilizer states to stabilizer states or zero; a Lagrangian is its own commutant; fixed stabilizer factors do not change $\chi$). No card for it appears in `uses` of either S0316 or S0317, against rule 3 of the ledger protocol. Section 1 above reproves it; a card (or a pointer to an existing one, if the coordinator knows of it) should be added to `uses`.

## 7. Dependent cards

Direct users of S0316: S0317, S0322, S0325, S0326, S0337. Direct users of S0317: S0311, S0322, S0323, S0324, S0350. Since neither Statement changes, no dependent is affected. Two checks made explicitly:

- [[S0311]] (linear Dicke bound) uses the $k=1$ clause after restricting $k-1$ coordinates of a weighted layer-$k$ vector to $1$; the result has weight exactly $1$ on the remaining qubits, so $\gamma=0$ and the clause as sealed suffices. Its Description's remark that the dependence on [[S0030]] can be replaced by S0317 is right for the lower bound, which is all S0311 needs.
- [[S0326]](1) asks for $Z_Ls=Z_Rs=-s$; this is S0316(c), since an eigenvector supported on (odd, odd) strings has eigenvalue $-1$ for both.

No dependent uses the $\gamma\ne0$ form through S0317.

## 8. Verdict table

| item | verdict | note |
|---|---|---|
| S0316 (a) $\chi(\Pi^\epsilon_Q\phi)=\chi(\phi)$ | Correct | both eigenvalues, both signs |
| S0316 (b) $Ps=\pm s$ for every term of every optimal decomposition | Correct | optimality used once; phases reduce to Hermitian $P$ |
| S0316 (c) $\psi_{a,b}$: $Z_L$, $Z_R$ eigenvectors, (odd, odd) support | Correct | needs Lemma 1.4 |
| S0316 (d) $\delta_{n,k}$ parity support | Correct | also true at $k=0,n$ |
| S0316 exhaustive tests, $n\le4$ | no violation | Section 3 |
| S0317 main inequality | Correct | three cases re-derived; $m_j=1,2$ checked |
| S0317 $W$-product, $\gamma(a,b)$, weighted clauses | Correct | consistent with all known cells |
| S0317 $k=1$ clause as sealed | Correct | $\gamma=0$ only, as written |
| S0317 title and Description, "is the weighted W theorem" | overstated | F1, F2 |
| GAP 2 fix by $\Pi^-_{Z^{\otimes m}}$ | valid | Section 5 |

## Hand-back

S0316: Correct. S0317: Correct with fixes F1 to F4 (title and Description wording, proof-pointer sync, missing `uses` entry for Note 0 Lemma 1); the sealed Statement is correct as written and is not overstated. No dependent card is affected. The coordinator may add this file to `referees:` of both cards.
