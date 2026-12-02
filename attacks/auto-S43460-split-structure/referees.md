# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 05-referee-s43820

## 05 Referee report on S43820

Referee: fresh-context agent, 2026-12-02. Proof file: `README.md#01-closure-and-partitions` (Lemma 1,
Corollary 1, Lemmas 2-3). Read also the Statements of S0001 and S43460 (case (b), $c(A,B)$).

### Part (1)
- A space spanned by at most $\lceil k/2\rceil$ vectors has dimension at most $\lceil k/2\rceil$, so
  $\dim(A\cap B)+\dim(A+B)=\dim A+\dim B\le2\lceil k/2\rceil$. Subtract $\dim V$. Correct.
- The hypothesis $V\subseteq A+B$ is not used for the inequality; it only makes the
  middle term $\dim(A+B)-\dim V$ nonnegative. The proof's remark $s\ge0$ holds since $\dim V\le k$.

### Part (2)
- $k$ even, so $\lceil k/2\rceil=k/2$ and case (b) of S43460 asks for at most $k/2$ stabilizer states.
- Independence gives $\dim V=k$, so the right side of (1) is $0$: $A\cap B=0$ and
  $\dim(A+B)=\dim V$; with $V\subseteq A+B$ this gives $A+B=V$, hence $A,B\subseteq V$.
- $\dim A+\dim B=k$ and each is at most $k/2$, so both equal $k/2$. A spanning set of at most $k/2$
  vectors of a $k/2$-dimensional space has exactly $k/2$ elements and is a basis (this also handles
  repeated or scalar-multiple spanning states: they cannot occur).
- Each spanning state lies in $A\subseteq V$, so by closedness it is a scalar multiple (any phase) of
  some $\phi_i$. Distinct spanning states of $A$ give distinct indices (else dependent), so $A=V_J$
  with $|J|=k/2$; likewise $B=V_K$. If $i\in J\cap K$ then $0\ne\phi_i\in A\cap B=0$; so $K=J^c$.
- Converse: $(V_I,V_{I^c})$ with $|I|=k/2$ is spanned by $k/2$ list states each and has sum $V$.
- Edge cases checked: $A=0$ is excluded since it would force $\dim B=k>k/2$; the list elements are
  pairwise non-proportional because the list is independent. Correct.

### Part (3)
- Lemma 2. With $A\cap B=0$, $c=\|P_AP_B\|=\max|\langle a,b\rangle|$ over unit $a\in A,b\in B$
  (finite dimension, max attained). Then
  $\|a+b\|^2\ge\|a\|^2+\|b\|^2-2c\|a\|\|b\|\ge(1-c)(\|a\|^2+\|b\|^2)$ using $c\ge0$ and AM-GM.
  Only this direction ($1-c\le$ ratio for each $(a,b)\ne0$) is needed for (3). The equality case
  (unit maximisers, phase of $b$ rotated so $\langle a,b\rangle=-c$) is also right. If $A$ or $B$ is
  $0$ both sides are $1$. Correct.
- Eigenvalue bound. Take an orthonormal eigenbasis $u_1=z,u_2,\dots$ of $G\succeq0$ (possible even if
  $\lambda_1=\lambda_2$). For any $x\in\mathbb C^k$,
  $\|\Phi x\|^2=x^*Gx=\sum_j\lambda_j|\langle u_j,x\rangle|^2\ge\mu(\|x\|^2-|\langle z,x\rangle|^2)$,
  using $\lambda_1\ge0$. Support on $I$ is not needed here.
- With $x=z_I$ (zero off $I$): $\|x\|^2=\|z_I\|^2$ and $\langle z,x\rangle=\|z_I\|^2$, so
  $\|a\|^2\ge\mu(\|z_I\|^2-\|z_I\|^4)=\mu\|z_I\|^2\|z_{I^c}\|^2$ since $\|z\|=1$. The proof's
  Cauchy-Schwarz step gives the same number. Same for $b$.
- $a+b=\Phi z$, $\|a+b\|^2=z^*Gz=\lambda_1$. If $\mu>0$ then $a\ne0$, Lemma 2 applies with
  $a\in V_I$, $b\in V_{I^c}$, and
  $1-c\le\lambda_1/(\|a\|^2+\|b\|^2)\le\lambda_1/(2\mu\|z_I\|^2\|z_{I^c}\|^2)$. Correct.
- Degenerate case $\mu=\lambda_2=0$. Under the hypotheses of (3), $\lambda_1=0$ forces $\lambda_2=0$:
  $\Phi z=0$ and $V_I\cap V_{I^c}=0$ give $\Phi_Iz_I=0$, so $(z_I,0)$ is a second kernel vector not
  proportional to $z$. Conversely $\lambda_2>0$ forces $\lambda_1>0$. So the only degenerate case is
  $\lambda_1=\lambda_2=0$ (possible: list $|0\rangle,|0\rangle,|1\rangle,|1\rangle$, $I=\{1,2\}$,
  $z=(1,-1,1,-1)/2$, $V_I\cap V_{I^c}=0$), where the right side is $0/0$
  and the proof's appeal to Lemma 2 can have $a=b=0$. Read as $+\infty$ the bound is vacuous and
  true; it is not a mathematical error but the Statement should say $\lambda_2>0$ (see below).

### Small examples
- $\phi_1=|0\rangle,\phi_2=|+\rangle$, $I=\{1\}$: $\lambda_{1,2}=1\mp2^{-1/2}$, $z=(1,-1)/\sqrt2$,
  $\|z_I\|^2=\tfrac12$. RHS $=0.2929/(2\cdot1.7071\cdot\tfrac14)\approx0.343$; true value
  $1-c=1-2^{-1/2}\approx0.293$. Holds.
- $|0\rangle,|1\rangle,|+\rangle$: $\lambda=(0,1,2)$, $z\propto(1,1,-\sqrt2)$; every cut has
  $V_I\cap V_{I^c}\ne0$, consistent with the remark that $\lambda_1=0<\lambda_2$ admits no cut.
- Part (2) in $\mathbb C^2$, $k=2$: $\{|0\rangle,|+\rangle\}$ is not closed ($|1\rangle\in V$); the
  pair $(\mathrm{span}|1\rangle,\mathrm{span}|-\rangle)$ is allowed and is not a partition. So the
  closedness hypothesis is necessary, as the card says.

### Wording fixes (optional; Statement is immutable)
- (3): add "$\lambda_2>0$" (equivalently $G$ nonsingular on the relevant cut, or "read the right
  side as $+\infty$ when $\lambda_2=0$"). Every use in the card (Corollary 2, independent lists) has
  $\lambda_1>0$, so nothing downstream is affected.
- (1): the hypothesis $V\subseteq A+B$ is superfluous for the inequality.
- Description: "$\lambda_2\theta\ge k^{-O(1)}$" vs proof's "$\mu\theta(1-\theta)$" agree up to a
  factor 2 since $\theta\le\tfrac12$; "case (b) fails" in Corollary 2 means for all large $k$.

Verdict: Correct

# 06-referee-s43821

## 06 Referee report on S43821

Fresh-context referee, 2026-12-02. Proof checked: `README.md#02-pair-closure`, Lemmas 4 and 5. Definition of stabilizer states from S0001.

### Part (1): normal form of a pair

- Step 1. $U_0$ exists since stabilizer states are the Clifford orbit of $|0^n\rangle$ (S0001). A normalized stabilizer state has support an affine subspace $S$ and constant modulus $|S|^{-1/2}$ there. Correct.
- Step 2. $|\langle0^n|\psi\rangle|=|\psi(0)|=2^{-j/2}\ne0$, so $0\in S$, $S$ is linear and $|S|^{-1/2}=2^{-j/2}$ gives $|S|=2^j$. (This also forces $j\le n$.) Correct.
- Step 3. A CNOT circuit realizes $|x\rangle\mapsto|Ax\rangle$ for every $A\in GL_n(\mathbb F_2)$ (elementary row additions; swaps are three CNOTs). Choose $A$ with $AS=\mathbb F_2^j\times\{0\}$. It fixes $|0^n\rangle$. Correct.
- Step 5. $S_i^{-a_i}$ multiplies $|x\rangle$ by $i^{-a_ix_i}$ and $CZ_{il}^{b_{il}}$ by $(-1)^{b_{il}x_ix_l}=i^{-2b_{il}x_ix_l}$, so $D$ multiplies by $i^{-L(x)}$, fixes $|0^n\rangle$ and sends $U_1\psi$ to $\omega|{+}^j\rangle|0^{n-j}\rangle$. Correct.

### Phase form of a stabilizer state

Standard form (Dehaene and De Moor; S0001): on its support, parametrized by $x\in\mathbb F_2^j$, a stabilizer state is $c\,i^{\ell(x)}(-1)^{q(x)}$ with $\ell$ an $\mathbb F_2$-linear form taking values in $\{0,1\}$ and $q$ an $\mathbb F_2$-quadratic form. This equals $c\,i^{L(x)}$ with $L=\sum a_ix_i+2\sum_{i<l}b_{il}x_ix_l \bmod 4$, $a_i\in\mathbb Z_4$, $b_{il}\in\{0,1\}$:
- For $y_i\in\{0,1\}$ with $s=\sum y_i$: $(s\bmod2)=s-2\lfloor s/2\rfloor$ and $\lfloor s/2\rfloor\equiv\binom s2\pmod 2$, so $i^{\ell(x)}=i^{\sum c_ix_i}(-1)^{\sum_{i<l}c_ic_lx_ix_l}$. The cross terms go into $b$.
- Diagonal terms of $q$ give $(-1)^{x_i}=i^{2x_i}$, absorbed into $a_i\in\mathbb Z_4$.
- Conversely every such $L$ occurs: $\prod CZ^{b_{il}}\prod S_i^{a_i}|{+}^j\rangle$.
So the form in step 4 is exactly the right general form, and a CNOT change of coordinates keeps it (apply the form to the new state). Correct.

### Reduction to the first $j$ qubits

The proof of Lemma 5 says "the last $n-j$ qubits being $|0\rangle$ throughout" without argument. It is true:
- Clifford $U$ maps stabilizer rays of $\mathrm{span}\{\phi_1,\phi_2\}$ bijectively onto those of $\mathrm{span}\{|0^n\rangle,|{+}^j0^{n-j}\rangle\}$, every vector of which is $v\otimes|0^{n-j}\rangle$ with $v\in\mathrm{span}\{|0^j\rangle,|{+}^j\rangle\}$.
- If $v$ is a stabilizer state, so is $v\otimes|0^{n-j}\rangle$ (product of stabilizer states).
- If $v\otimes|0^{n-j}\rangle$ is a stabilizer state, its support $\mathrm{supp}(v)\times\{0\}$ is affine, so $\mathrm{supp}(v)$ is affine; restricting the linear and quadratic forms of the standard form to the subspace $\{x_{j+1}=\dots=x_n=0\}$ gives forms of the same kind, so $v$ is a stabilizer state. (Alternatively: $Z$-measurement of the last qubits keeps stabilizer states.)
Nothing is lost.

### Part (2): count of extra rays

Rays other than $\mathbb C|0^j\rangle,\mathbb C|{+}^j\rangle$ are exactly $\mathbb Cv$, $v=a|0^j\rangle+b|{+}^j\rangle$, $ab\ne0$. With $\beta=b2^{-j/2}\ne0$: $v(0)=a+\beta$, $v(x)=\beta$ for $x\ne0$. Cases are exhaustive:
- $a+\beta=0$: support $\mathbb F_2^j\setminus\{0\}$, size $2^j-1$, odd and $>1$ for $j\ge2$, so not affine; for $j=1$ it gives $|1\rangle$. Correct.
- $a+\beta\ne0$: full support, equal moduli force $a+\beta=\eta\beta$, $|\eta|=1$, $\eta\ne1$ (as $a\ne0$); conversely each such $\eta$ is realized by $a=(\eta-1)\beta$, and distinct $\eta$ give distinct rays. So one counts the $\eta\ne1$ with $f_\eta=\eta|0\rangle+\sum_{x\ne0}|x\rangle$ stabilizer.

$j=1$: $\eta|0\rangle+|1\rangle$ is stabilizer iff $\eta\in\{\pm1,\pm i\}$, so $\eta\in\{-1,\pm i\}$; with $|1\rangle$ that is $4$ rays. Independent check: the plane is all of $\mathbb C^2$ on qubit 1, which holds the $6$ one-qubit stabilizer rays; $6-2=4$. Correct.

$j\ge2$: $f_\eta=c\,i^{L}$ with $L(0)=0$ gives $c=\eta$ and $i^{L(x)}=\eta^{-1}$ for $x\ne0$, so $\eta=i^e$, $e\in\{1,2,3\}$, $L(x)\equiv-e$.
- $e_i$: $a_i\equiv-e$. $e_i+e_l$: $-2e+2b_{il}\equiv-e$, so $2b_{il}\equiv e\pmod 4$: $e=2$, $b_{il}=1$, $a_i=2$. Correct.
- $j\ge3$, $e_1+e_2+e_3$: $L=6+2\cdot3=12\equiv0\not\equiv2$. No ray. Correct.
- $j=2$: $L=2x_1+2x_2+2x_1x_2$ has values $0,2,2,2$; the state is $(|00\rangle-|01\rangle-|10\rangle-|11\rangle)/2=(-1)^{x_1\vee x_2}$, which is $Z_1Z_2CZ_{12}|{+}{+}\rangle$, a stabilizer state, and it equals $|00\rangle-|{+}{+}\rangle$, so it lies in the plane. Exactly one ray. Independent check: every vector of the plane has equal amplitudes on $01,10,11$; a two-qubit stabilizer state with that property and support $\ge3$ has full support with phases $\eta,1,1,1$; products force $\eta=1$, and $i^{a_1x_1+a_2x_2+2x_1x_2}$ forces $a_1=a_2=2$. Correct.

### Errors, gaps, wording

No error. Two omissions, both filled above and both routine:
1. Lemma 5 does not justify reducing to the $j$-qubit factor (section 3 above).
2. Step 4 of Lemma 4 cites the phase form without saying $a_i\in\mathbb Z_4$, $b_{il}\in\{0,1\}$, or why the $\mathbb F_2$-linear part $i^{\ell}$ fits into it (section 2 above).
Optional wording fix: in Lemma 4 write "$a_i\in\mathbb Z_4$, $b_{il}\in\{0,1\}$" and in Lemma 5 add one sentence that $v\otimes|0^{n-j}\rangle$ is a stabilizer state iff $v$ is. The card's statement needs no change.

Verdict: Correct

# 07-referee-s43823

## 07 Referee report on S43823

Referee: fresh-context agent, 2026-12-02. Not the prover.

### Card and proof

- Card: `ledger/cards/S43823-reduction-IN-SPAN-implies-polynomial-rank-extent.md`.
- Proof: `attacks/auto-S43460-split-structure/README.md#04-in-span-frames`, section "Reduction (S43823)".
- Read: the Statements of S43822 (hypothesis), S40887 (definition of $\tau_{\rm stab}$ and
  $\xi(v)\le\tau_{\rm stab}(V)\|v\|^2$ for $v\in V$), S2301 ($\xi=\Lambda_S^2$), S42120
  (conclusion), and the definition of $\Lambda_S$ (minimum $\ell_1$ norm of coefficients over
  decompositions into normalized stabilizer states) in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md`.

### Checks

1. **Rank and span.** $v\ne0$ and $\chi(v)\le k$, so $k':=\chi(v)$ satisfies $1\le k'\le k$ and
   $v=\sum_{i\le k'}c_i\phi_i$ with stabilizer states $\phi_i$. Then $v\in V:=\mathrm{span}\{\phi_i\}$,
   and $V\ne0$ is spanned by $k'$ stabilizer states. The case $k'<k$ is handled in the proof file
   by applying IN-SPAN with $k'$; alternatively one may pad the list with repeats to length $k$
   (S43822 only asks that $V$ be spanned by $k$ stabilizer states, repeats allowed). Both work.
2. **Dimension.** $\dim V\le k'\le k$, and the basis $P$ has exactly $\dim V$ elements.
3. **Hypothesis with $k'$.** S43822 gives $\lambda_{\min}(G(P))\ge A^{-1}k'^{-C}$. Since $C\ge0$
   and $1\le k'\le k$, $k'^{-C}\ge k^{-C}$, so $\lambda_{\min}(G(P))\ge A^{-1}k^{-C}>0$.
4. **$W=V$ admissible.** The minimum in S40887 ranges over $W\supseteq V$ with $P$ a basis of
   normalized stabilizer states of $W$. $W=V$ satisfies $W\supseteq V$, and $P$ (unit stabilizer
   states, each in $V$, forming a basis of $V$) is such a basis. So
   $\tau_{\rm stab}(V)\le\dim V/\lambda_{\min}(G(P))\le k\cdot Ak^C=Ak^{C+1}$.
   (Whether the "min" is attained does not matter: it is at most the value at any admissible pair.)
5. **Extent bound.** S40887 (refereed) states $\xi(v)\le\tau_{\rm stab}(V)\|v\|^2$ for $v\in V$.
   Independent check, avoiding S40887 entirely: write $v=\sum_j a_jp_j$ in the basis $P$, $m=\dim V$.
   Then $\|v\|^2=a^*G(P)a\ge\lambda_{\min}\|a\|_2^2$, and since the $p_j$ are normalized stabilizer
   states, $\Lambda_S(v)\le\|a\|_1\le\sqrt m\,\|a\|_2$. Hence
   $\xi(v)=\Lambda_S(v)^2\le m\|a\|_2^2\le (m/\lambda_{\min})\|v\|^2\le Ak^{C+1}\|v\|^2$.
6. **Constants.** $A\ge1$ is unchanged; the exponent is $C+1\ge1$. The bound holds for every
   $k\ge1$, every $n$ (S43822 is uniform in $n$), and every nonzero $v$ with $\chi(v)\le k$.
7. **Conclusion matches S42120.** $\mathcal S_{\rm opt}(k)$ is the supremum of
   $\xi(v)/\|v\|^2$ over exactly this set, so $\mathcal S_{\rm opt}(k)\le Ak^{C+1}$ for all
   $k\ge1$. S42120 asks for $A\ge1$ and an exponent $>0$; the pair $(A,C+1)$ qualifies, with $C+1>0$
   even when $C=0$. So it is exactly a positive answer to S42120.

### Errors and gaps

None. Every step of the Statement follows from the Statement of S43822 and the Statement of
S40887 (or from the one-line computation in check 5).

### Optional wording fixes

- Card Description, step 2: write $A^{-1}k'^{-C}\ge A^{-1}k^{-C}$ (using $C\ge0$), as the proof
  file does; the card skips the $k'$ step.
- `uses` could include S0001 (definition of $\chi$), since step 1 uses it; not required.
- The proof-file remark "loss $Ak^{C+1}\le2^{C'k^\gamma}$" holds for $k\ge1$ with $C'$ depending
  on $A,C,\gamma$; it is outside the Statement and was not refereed here.
- The card's "Consequences" bullets (S42121 to S41800; case (a) of S43460) are outside the
  Statement and were not refereed here.

### Verdict

Verdict: Correct
