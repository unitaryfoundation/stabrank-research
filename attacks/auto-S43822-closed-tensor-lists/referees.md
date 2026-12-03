# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s44220

## Referee report on S44220

Referee: fresh-context agent, 2026-12-03. Read: the card S44220, the proof `README.md#01-tensor-closure`, and S0001, S43820, S43821, S43822. No other file of this round was read. Card part (4) is proof parts (4)+(5); card part (5) is the last paragraphs of proof (4) and (5).

### Conventions checked

Closed is as in S43820: every stabilizer state in the span is a scalar multiple of a list element. Stabilizer groups consist of Hermitian signed Paulis $\pm P$ (with $Y$ Hermitian), and $-I\notin S$. With these conventions every step below goes through. Gram matrices may be taken with either conjugation convention, and nothing depends on that choice.

### Part (1)

Correct. Independence is inherited. A stabilizer state in $V_{L'}\subseteq V_{L_1}$ equals $c\,a_i$. If $a_i\notin L'$, then $a_i\in V_{L'}$ contradicts independence of $L_1$.

### Part (2)

- **Gram and independence.** With lexicographic order on $(i,j)$, the entry is $\langle a_i|a_{i'}\rangle\langle b_j|b_{j'}\rangle$, so the Gram matrix is $G_1\otimes G_2$. Both factors are positive definite. The eigenvalues of the product are the pairwise products, so the least one is $\lambda_{\min}(G_1)\lambda_{\min}(G_2)$. The span is $V_1\otimes V_2$.
- **Step 1.** Correct: $\psi=\sum_r v_r\otimes w_r$ with $v_r\in V_1$ gives $\mathrm{range}\,\rho_{\mathsf A}\subseteq V_1$.
- **Step 2.** Correct. Take $\psi$ normalized, so $|\psi\rangle\langle\psi|=2^{-n}\sum_{g\in S}g$.
  - Write $g=\pm P_{\mathsf A}\otimes P_{\mathsf B}$. Then $\mathrm{tr}_{\mathsf B}g=0$ unless $P_{\mathsf B}=I$, in which case it equals $2^{n_2}(\pm P_{\mathsf A})$. The sign is absorbed into the element of $S_{\mathsf A}$.
  - $S_{\mathsf A}$ is abelian and does not contain $-I$, because $-I_{\mathsf A}\otimes I_{\mathsf B}\notin S$.
  - Hence $\rho_{\mathsf A}=2^{-n_1}|S_{\mathsf A}|\,\Pi=2^{-e}\Pi$. The trace check gives $2^{-e}\cdot2^e=1$.
- **Step 3.** Correct. For $e\ge1$, symplectic Gram–Schmidt on $N(S_{\mathsf A})/S_{\mathsf A}$ gives the logical operators.
  - The group $S''=\langle S_{\mathsf A},\bar Z_2,\dots,\bar Z_e\rangle$ has $n_1-1$ independent generators and does not contain $-I$, so $\dim D=2$.
  - $\bar X$ anticommutes with $\bar Z$, and $\bar Z$ commutes with all of $S''$. So $\bar X\notin\pm S''$, and likewise $\bar Z$ and $\bar Y$ are not in $\pm S''$. Each group $\langle S'',\pm P\rangle$ is therefore maximal.
  - $i\bar X\bar Z$ is Hermitian and squares to $I$, so it is a signed Pauli.
  - The six rays are the logical Pauli eigenstates of $D$, which are pairwise distinct. Closedness of $L_1$, which concerns $n_1$-qubit states, sends them to six distinct $a_i$. Already three distinct list elements in the 2-dimensional $D$ contradict independence.
  - Degenerate case: if $S_{\mathsf A}=\{I\}$, then $e=n_1$ and $Q$ is the whole space. The argument still applies.
- **Step 4.** Correct. $e=0$ makes $\rho_{\mathsf A}$ a rank-one projector, so $\psi$ has Schmidt rank 1. The state $\psi_{\mathsf A}$ spans the code space of the maximal group $S_{\mathsf A}$, so it is a stabilizer state.
  - On $\mathsf B$: $\rho_{\mathsf B}$ is also pure, since the Schmidt ranks are equal. Step 2 on $\mathsf B$ gives $e_{\mathsf B}=0$, so $S_{\mathsf B}$ is maximal and $\psi_{\mathsf B}$ is a stabilizer state.
  - Step 1 applied on each side puts $\psi_{\mathsf A}\in V_1$ and $\psi_{\mathsf B}\in V_2$. Closedness then finishes the proof.

### Part (3)

Correct. $L^{\otimes m}$ is independent and closed by (2) applied $m-1$ times, and it lives on $mn$ qubits. From $\lambda^m\ge A^{-1}k^{-Cm}$ we get $\lambda k^C\ge A^{-1/m}\to1$. The case $k=1$ is trivial.

The hypothesis is used on lists with growing qubit number, so it must hold for every $n$. S43822 does quantify over every $n$, but the card's (3) leaves this implicit; see fix (iii).

### Part (4)

- **Pair closure.** $\langle0^3|{+}^3\rangle=2^{-3/2}$, so $j=3$, and S43821(2) gives no extra rays: the pair is closed.
- **Word lists.** The word lists are sublists of the grid $(a,b)^{\otimes m}$, so (1) and (2) apply. Since $\mu$ is real, the Gram matrix is $\mu^{d(u,v)}$.
- **Star, recomputed.** $K=\begin{pmatrix}1&\mu\mathbf 1^T\\ \mu\mathbf 1&(1-\mu^2)I+\mu^2J\end{pmatrix}$.
  - On $\mathbf 1^\perp$ in the leaf block the eigenvalue is $1-\mu^2$, with multiplicity $d-1$.
  - On the remaining 2-dimensional block the matrix is $\begin{pmatrix}1&\mu\sqrt d\\ \mu\sqrt d&1-\mu^2+\mu^2d\end{pmatrix}$. Its determinant is $1-\mu^2$ and its trace is $T=2-\mu^2+\mu^2d$.
  - The test vector $x=(1,-1/(\mu\sqrt d))$ gives $x^TKx=(1-\mu^2)/(\mu^2d)$ and $\|x\|^2=1+1/(\mu^2d)$. The quotient is $\frac{1-\mu^2}{1+\mu^2d}=\frac7{8+d}$, as claimed.
  - Spot checks:
    - $d=1$: exact $\lambda_{\min}=1-\mu\approx0.646\le7/9$.
    - $d=8$: exact $\lambda_{\min}=(T-\sqrt{T^2-4\cdot\frac78})/2\approx0.346\le7/16$.
- **Hidden case $d=0$.** For $d=0$ the star is $W=\{0\}$, with $\lambda_{\min}=1>7/8$. The bound needs $d\ge1$, and the proof uses $d\ne0$ in $c$. It also needs $W\subseteq\{0,1\}^m$ with $m\ge d$.

### Part (5)

- **In-span bases.** On an independent closed list $L$, an in-span basis of unit stabilizer states consists of elements $c\,a_i$ with $|c|=1$. There are $k=\dim V_L$ of them, so they form a permutation of the list with phases. The Gram matrix changes by $DPGP^TD^*$, so its spectrum is unchanged.
- **Applying S43822.** Apply S43822 to $V_L$ with $k=|L|=\dim V_L$; any other spanning family has more members, which only weakens the bound. So the hypothesis of (3) holds, and (3) gives $A=1$.
- **The bound $C\ge1$.** From $(d+1)^{-C}\le\frac7{8+d}$ we get $C\ge\log\frac{8+d}7/\log(d+1)\to1$. Even without (3), $A^{-1}(d+1)^{-C}\le\frac7{8+d}$ gives $C\ge1$ in the limit.
- **Wording.** "$A=1$ on closed lists" is proved only for *linearly independent* closed lists. For a dependent closed list, an in-span basis is a sublist that spans $V$ but need not be closed: the other list elements are extra rays in $V$. So (3) does not apply to it.

### Hidden assumptions

- Signs and phases are handled correctly.
- $k=1$ is handled.
- There is no hidden dependence on $n_1$ or $n_2$.
- The closedness definition uses unit states, which matches S43820.

### Verdict

Correct with minor fixes:
- (i) In card part (4), add $d\ge1$, since $d=0$ gives $\lambda_{\min}=1>7/8$. Also add $W\subseteq\{0,1\}^m$ with $m\ge d$.
- (ii) In card part (5), "with $A=1$ on closed lists" should read "on linearly independent closed lists".
- (iii) In card part (3), state that the lists range over every number of qubits, since the proof uses $L^{\otimes m}$ on $mn$ qubits.

Optional: note in the card that $C\ge1$ follows from (4) even without (3).

# 04-referee-s44222

## Referee report: S44222 (IN-SPAN implies WORD_poly)

Fresh-context referee, 2026-12-03.

### Files read

Cards S44222, S43822, S44221, S44220, S43820, S43821; proof file `README.md#01-tensor-closure`. No other file of this round.

### The claim

If S43822 holds with $(A,C)$, then for every $m\ge1$ and nonempty $W\subseteq\{0,1\}^m$, $\lambda_{\min}(K_W)\ge|W|^{-C}$, where $K_W=(\mu^{d(u,v)})_{u,v\in W}$, $\mu=2^{-3/2}$. This is S44221 with constants $(1,C)$; $A=1\ge1$ and $C\ge0$ are admissible.

### Check 1: constants (A, C) to (1, C)

Fix $W$, $k=|W|$, $V=\mathrm{span}\{w_u:u\in W\}$ on $n=3m\ge3$ qubits. $V$ is spanned by $k$ stabilizer states, so S43822 applies with this $k$. (Since $\dim V=k$, no smaller spanning set exists, and $A^{-1}k^{-C}$ is the bound for exactly this $k$.) It gives a basis of unit stabilizer states in $V$ with $\lambda_{\min}\ge A^{-1}k^{-C}$; Check 3 identifies its Gram matrix with $K_W$ up to unitary conjugation, so $\lambda_{\min}(K_W)\ge A^{-1}k^{-C}$. Check 4 removes $A$. Correct.

### Check 2: word lists are independent closed lists with the stated Gram matrix

- $\langle0^3|{+}^3\rangle=(2^{-1/2})^3=2^{-3/2}=\mu$, real and positive, so $j=3$ in S43821 and the pair $(a,b)$ is closed; it is independent since $\mu<1$.
- Gram: $\langle w_u|w_v\rangle=\prod_i\langle x_{u_i}|x_{v_i}\rangle$, a factor $1$ where $u_i=v_i$ and $\mu$ where they differ, so $\mu^{d(u,v)}$. Independence: $K_W$ is a principal submatrix of $\begin{pmatrix}1&\mu\\\mu&1\end{pmatrix}^{\otimes m}$, which is positive definite with $\lambda_{\min}=(1-\mu)^m$.
- Closedness: S44220(2) by induction on $m$ (the factor $(a,b)^{\otimes(m-1)}$ is independent closed by the induction hypothesis), then S44220(1) for the sublist. I re-read the closedness proof of (2) as a sanity check, though its Statement is given: Steps 1-4 are sound (the reduced range is a stabilizer code inside $V_1$; a code of dimension $\ge2$ holds at least three, in fact six, distinct stabilizer rays in a plane, which closedness and independence forbid; so $\psi$ is a product of in-span stabilizer states). Applied correctly here.

### Check 3: the only in-span stabilizer basis is the list up to phases

Let $(\psi_1,\dots,\psi_k)$ be a basis of $V$ of unit stabilizer states in $V$. Closedness gives $\psi_r=\omega_r w_{\sigma(r)}$ with $|\omega_r|=1$ (both unit). $\sigma$ is injective: two basis vectors that are multiples of the same $w_u$ would be dependent. So $\sigma$ is a bijection onto $W$, and the Gram matrix is $P^{T}D^*K_WDP$ with $D=\mathrm{diag}(\omega)$ unitary and $P$ a permutation: a unitary conjugate of $K_W$, same spectrum. Correct.

The card cites this fact as "S44220(5)". In the card S44220 the fact sits in the proof of (5), not in its Statement; the Statement of S44220(5) gives the needed consequence directly ("the bound holds with $A=1$ on closed lists"), so nothing is missing, but the citation is to a proof step. The argument above is two lines and could be stated in S44222 itself.

### Check 4: tensor-power trick

S44220(3) needs the bound $A^{-1}k^{-C}$ on every independent closed list, not only word lists. IN-SPAN supplies exactly this (Check 3 applies to any independent closed list), so the application is legitimate. It is also internal to the family: for $W\subseteq\{0,1\}^m$, the $r$-th tensor power of the word list of $W$ is (after the natural reordering of qubits, which preserves Gram matrices) the word list of $W^{r}\subseteq\{0,1\}^{mr}$, since Hamming distance adds over blocks: $K_{W^r}=K_W^{\otimes r}$, $|W^r|=k^r$, $\lambda_{\min}(K_{W^r})=\lambda_{\min}(K_W)^r$. So $\lambda^r\ge A^{-1}k^{-Cr}$ for all $r$, hence $\lambda\ge k^{-C}$. Even WORD_poly alone self-improves to $A=1$.

### Hidden assumptions

- $m\ge1$, $n=3m$: S43822 holds for every $n\ge1$, so no restriction.
- $k=1$: $K_W=(1)$, $\lambda_{\min}=1=1^{-C}$. Fine (S44220(3) treats $k=1$ separately).
- $C\ge0$, $A\ge1$ carried over unchanged. No use of $C\ge1$ (S44220(5)) is needed.
- Numbering: S44222 cites S44220 by the card's item numbers ((4) word lists, (5) consequence), but its `proofs` pointer is `README.md#01-tensor-closure`, where word lists are item (5) and the closed-list-basis argument is in the proof of item (4). Harmless, but a reader following the pointer meets shifted numbers.

### Verdict

Correct with minor fixes:
1. Replace "([[S44220]](5))" for the in-span basis fact by the two-line argument of Check 3 (or cite the Statement of S44220(5), which already gives the bound with $A=1$ on closed lists).
2. Note in the Description that the proof file `README.md#01-tensor-closure` numbers the items differently (its (4)-(5) are the card's exponent floor and word lists), or point to the card S44220 instead.
3. Optional: remark that tensor powers of word lists are word lists ($K_{W^r}=K_W^{\otimes r}$), so the removal of $A$ stays inside the word family.
