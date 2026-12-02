# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 05-referee-s43147-s43148

## Referee report: S43147 and S43148

Referee of: [[S43147]] (theorem, configuration bound) and [[S43148]] (reduction, assumes [[S43146]], concludes [[S43105]]).
Proof checked: `attacks/auto-S43146-configuration-tensors/README.md#04-reduction`, Sections 0 to 2, and its Remarks.
Facts used: F1 to F4 of `attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Section 0, re-derived here from the definition in [[S41561]]. Lemma 1 of that file (Section 3) was read as the model for the stabilizer step.
Statements read: [[S41561]] (definition, via its object index), [[S0001]], [[S0300]], [[S43101]] (taken as given, not refereed), [[S43102]], [[S43105]], [[S43146]].
Written by a fresh-context referee subagent, not by the prover. Reading and reasoning only, no computation.

### Summary

Both proofs are complete and correct. Every step was redone independently: F4' (degeneration of any degree), the power identity $\Lambda_{G^m}(\psi^{\otimes m})=(\Lambda_G\psi)^{\otimes m}$, the parallel-or-orthogonal dichotomy, the class count and the concavity bound, the decomposition step, the value $\phi(M_{P,Q})$, the constant $c\ge27/64$, the choice $k=27/32$, the arithmetic $121/1728$, and the passage to $c_T$ through [[S0300]]. The Statement of S43147 is exactly what Section 1 proves. The hypothesis of S43148 is exactly the Statement of S43146, and its conclusion is exactly S43105 (both of its forms). As for [[S43103]], S43148 rests on the unchecked import [[S43101]], and the card says so.

The findings are minor: a convention for $\phi(W)=0$, two wording points in the proof file, and one wrong attribution in the Descriptions of S43148 and S43146 (the necessary condition $Q\ge\frac85P$ comes from the lower half of VW26, not the upper half). No Statement needs to change.

### Step-by-step check

#### S43147

**Definitions.** In [[S41561]] a restriction is $(\bigotimes_aL_a)V$ with arbitrary linear $L_a$ (dimensions may change, zero maps allowed). A spectral point is monotone under restriction, normalized, additive on $\oplus$ and multiplicative on $\otimes$. From this: invariance under invertible local maps (monotone both ways), invariance under nonzero scalars ($cU$ and $U$ restrict to each other), $\phi=1$ on nonzero product vectors, $\phi(U+V)\le\phi(U)+\phi(V)$ ($U+V$ is a restriction of $U\oplus V$), and $\phi(U)\ge1$ for every $U\ne0$ (a nonzero tensor restricts to the scalar $1$). F1, F2, F3 were re-derived as in the S41810 note; all correct.

**Degeneration and F4'.** The card's definition (same $W_j$ for all $\epsilon$, restriction maps allowed to depend on $\epsilon$ arbitrarily) is at least as general as the usual one: a usual degeneration $\epsilon^qW+O(\epsilon^{q+1})$ becomes this form after the scalar $\epsilon^{-q}$, which a restriction absorbs. The proof:
- $(W+\sum_{j\le e}\epsilon^jW_j)^{\otimes N}$ is a polynomial in $\epsilon$ of degree at most $Ne$ with constant term $R_0=W^{\otimes N}$. Correct.
- The $(Ne+1)\times(Ne+1)$ matrix $(\epsilon_l^i)$ with distinct $\epsilon_l$ is an invertible Vandermonde matrix, so $\lambda_l$ with $\sum_l\lambda_l\epsilon_l^i=\delta_{i0}$ exist, and $\sum_l\lambda_l\sum_i\epsilon_l^iR_i=R_0$. Correct; the $\epsilon_l$ must be nonzero, and they are chosen so.
- Each $(W+\sum_j\epsilon_l^jW_j)^{\otimes N}$ is a restriction of $V^{\otimes N}$ (tensor power of the restriction maps), and $\lambda_l$ times a restriction is again a restriction, whatever $\lambda_l$ is (absorb it in $L_A$). So zero and nonzero multiples are both covered; the case split in the note is not needed but is not wrong.
- Subadditivity over $Ne+1$ terms, monotonicity and multiplicativity give $\phi(W)^N\le(Ne+1)\phi(V)^N$; $(Ne+1)^{1/N}\to1$. Correct. For $e=0$ it is plain monotonicity.

**(i) Powers.** For $g=(g_1,\dots,g_m)$, $P_g\psi^{\otimes m}=\bigotimes_iP_{g_i}\psi$, so
$$(\Lambda_G\psi)^{\otimes m}=\sum_{g\in G^m}\Big(\bigotimes_iP_{g_i}\psi\Big)_A\otimes|g\rangle_B\otimes|g\rangle_C=\Lambda_{G^m}(\psi^{\otimes m})$$
under $V_A^{\otimes m}=(\mathbb C^2)^{\otimes bm}$ and $(\mathbb C^G)^{\otimes m}=\mathbb C^{G^m}$, which are invertible local maps. The tuple-to-operator map is injective because $A_1\otimes A_2=\lambda B_1\otimes B_2$ with nonzero factors forces $A_i\propto B_i$; so $G^m$ consists of $|G|^m$ pairwise non-proportional Paulis and the index sets agree. This is the one place where non-proportionality is used. Multiplicativity and F4' give $\phi(\Lambda_{G^m}\psi^{\otimes m})=\phi(\Lambda_G\psi)^m\ge\phi(W)^m$. Correct.

**(ii) Stabilizer states.** Let $s$ be a (normalized) $n$-qubit stabilizer state, $n=bm$, with stabilizer group $\mathcal S$ ($2^n$ Hermitian Paulis, $-I\notin\mathcal S$, joint $+1$ eigenspace spanned by $s$).
- Parallel or orthogonal. $R=P^\dagger Q$ is a Pauli up to a phase, so it commutes or anticommutes with each $M\in\mathcal S$. If it commutes with all, $MRs=RMs=Rs$, so $Rs$ lies in the one-dimensional joint eigenspace, $Rs\propto s$ with $Rs\ne0$ ($R$ unitary), hence $Qs=PRs\propto Ps$. Otherwise take $M$ anticommuting with $R$; since $M$ is Hermitian and $Ms=s$, $\langle s|M=\langle s|$, so $\langle s|Rs\rangle=\langle s|MRs\rangle=-\langle s|RMs\rangle=-\langle s|Rs\rangle=0$, and $\langle Ps|Qs\rangle=\langle s|Rs\rangle=0$. Correct. (The note's first equality uses $\langle s|M=\langle s|$ without saying so; [[S43102]]'s source writes $\langle Ms|Rs\rangle$, which is clearer. Finding 3.)
- Classes. "$P_gs\propto P_hs$" is an equivalence relation on $G^m$ (all $P_gs$ are unit vectors). Different classes are orthogonal, so choosing $e_x$ as one unit vector of the class gives an orthonormal family, at most $2^n$ of them, with $P_gs=c_ge_x$, $|c_g|=1$. Correct.
- Value. $\Lambda_{G^m}s=\sum_xe_x\otimes\sum_{g\in x}c_g|g\rangle_B|g\rangle_C$. At $A$ the lines $\mathbb Ce_x$ are independent (orthonormal); at $B$ and $C$ the coordinate subspaces $\mathrm{span}\{|g\rangle:g\in x\}$ are independent (disjoint index sets). F3 applies. The diagonal map $|g\rangle\mapsto c_g^{-1}|g\rangle$ is invertible on all of $\mathbb C^{G^m}$ and turns each summand into $e_x\otimes E^{(m_x)}_{BC}$ (after relabelling the basis), whose value is $\phi(E^{(m_x)}_{BC})=m_x^{t_A}$ by F2 (a product vector at $A$ restricts to and from $\mathbb C$). So $\phi(\Lambda_{G^m}s)=\sum_xm_x^{t_A}$. Correct.
- Bound. With $N\le2^n$ classes and $\sum_xm_x=|G|^m$, Jensen for the concave $t\mapsto t^{t_A}$ ($0\le t_A\le1$, F1) gives $\sum_xm_x^{t_A}\le N^{1-t_A}|G|^{mt_A}\le2^{n(1-t_A)}|G|^{mt_A}$; the last step uses $1-t_A\ge0$. At $t_A=0$ the sum is $N\le2^n$, consistent. Correct. (The note skips the middle expression; Finding 4.)

**(iii) Decomposition.** $\psi\ne0$ gives $\psi^{\otimes m}\ne0$, so $r=\chi(\psi^{\otimes m})\ge1$ in the sense of [[S0001]], with $\psi^{\otimes m}=\sum_{i\le r}c_is_i$, $c_i\ne0$ (minimality). Linearity of $\Lambda_{G^m}$, subadditivity, scalar invariance and (ii) give $\phi(\Lambda_{G^m}\psi^{\otimes m})\le r\,2^{bm(1-t_A)}|G|^{mt_A}$. With (i), $\phi(W)^m\le r\,2^{bm(1-t_A)}|G|^{mt_A}$, and $\log_2$ gives
$$\log_2\chi(\psi^{\otimes m})\ge m\big(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|\big),\qquad t_A=d_\phi(B,C),$$
which is the displayed inequality of the Statement, with the same quantifiers (every $b\ge1$, nonempty $G$ of pairwise non-proportional $b$-qubit Paulis, every $\psi\ne0$, every degeneration $W$, every spectral point, every $m\ge1$). The only case outside the computation is $W=0$, where $\phi(W)=0$ and the right side is $-\infty$ (Finding 1).

**Uses.** The proof needs only [[S41561]] (the definition, hence F1 to F4') and [[S0001]]; it does not use Li's inequality [[S43100]], correctly, because no semidirect sum is bounded here. The `uses` field is right.

**Description of S43147.** "Border rank at most $|G|$, so $\phi(W)\le|G|$": $\Lambda_G\psi$ is a sum of $|G|$ product vectors, $W$ is a limit of restrictions of it, so $\underline R(W)\le|G|$; and $\phi(W)\le\phi(\Lambda_G\psi)\le|G|$ by F4' and subadditivity. Correct. The sentence "[[S43102]] is the case $b=1$, $G=\{I,X,Z\}$" holds only for equal factors $\psi_j=\psi$, and the lower bound on $\phi(W)$ there needs [[S43100]] (Finding 6).

#### S43148

**Hypothesis = S43146.** A positive answer to [[S43146]] gives integers $P\ge1$, $Q\ge0$ and a set $G$ of pairwise non-proportional $2P$-qubit Paulis with $32\log_2|G|\le32Q+37P$ such that $M_{P,Q}$ is a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$, with the same definitions of $\Lambda_G$, degeneration and $M_{P,Q}$ word for word. These are conditions 1 and 2 of Section 2. S43146 does not say "nonempty", which S43147 requires; it is automatic: $\Lambda_\emptyset\psi=0$, every restriction of $0$ is $0$, and $W+\sum_j\epsilon^jW_j=0$ for all $\epsilon\ne0$ forces $W=0\ne M_{P,Q}$ (also $\log_2|G|$ would be undefined). Finding 5. Also $\psi=|T\rangle^{\otimes2P}\ne0$.

**Value of the target.** $\phi(M_{P,Q})=\phi(E_{AB})^P\phi(E_{AC})^P\phi(E_{BC})^Q=2^{Pt_C+Pt_B+Qt_A}$ with $t_C=d_\phi(A,B)$, $t_B=d_\phi(A,C)$, $t_A=d_\phi(B,C)$. Correct. (Side check: $V_A=(\mathbb C^4)^{\otimes P}=(\mathbb C^2)^{\otimes2P}$, $V_B,V_C$ of dimension $2^{P+Q}$; the identification with $\langle2^P,2^Q,2^P\rangle$ is right, A carrying the $2^P\times2^P$ factor.)

**Apply S43147** with $b=2P$, $\psi=|T\rangle^{\otimes2P}$, $W=M_{P,Q}$, so $\psi^{\otimes m}=|T\rangle^{\otimes2Pm}$:
$$\log_2\chi(|T\rangle^{\otimes2Pm})\ge m\big(P(t_B+t_C)+Qt_A-2P(1-t_A)-t_A\log_2|G|\big).$$
Dividing by $2Pm$: $\frac{t_B+t_C}2-1+t_A\big(1+\frac{Q-\log_2|G|}{2P}\big)$. This is the displayed line with $c=1+\frac{Q-\log_2|G|}{2P}$. Correct.

**The constant.** Condition 2 is $\log_2|G|-Q\le\frac{37}{32}P$, so $\frac{Q-\log_2|G|}{2P}\ge-\frac{37}{64}$ and $c\ge\frac{27}{64}$. With $t_A\ge0$ (F1), $c\,t_A\ge\frac{27}{64}t_A$, and the rate is at least $\frac12\big(\frac{27}{32}t_A+t_B+t_C\big)-1$. Correct; $t_A\ge0$ is exactly what is needed, since $c$ may exceed $27/64$.

**The spectral point.** $k=\frac{27}{32}=0.84375\in(\frac12,1]$, so [[S43101]] applies as stated and gives $\phi$ with $k\,d_\phi(B,C)+d_\phi(A,B)+d_\phi(A,C)=k\,t_A+t_C+t_B\ge1+k+\frac1{4k}$; the party labels match. $\frac1{4k}=\frac{32}{108}=\frac8{27}$. Over $864=32\cdot27$: $1+\frac{27}{32}+\frac8{27}=\frac{864+729+256}{864}=\frac{1849}{864}$, half of it is $\frac{1849}{1728}$, minus $1$ is $\frac{121}{1728}=0.0700231\ldots$. Correct. ($1849=43^2$.)

**The exponent.** [[S0300]]: $c_T=\lim_n\frac1n\log_2\chi(|T\rangle^{\otimes n})$ exists and equals $\inf_n$. Every term of the subsequence $n=2Pm$ is at least $\frac{121}{1728}$, so the limit is too; then for every $n\ge1$, $\frac1n\log_2\chi(|T\rangle^{\otimes n})\ge c_T\ge\frac{121}{1728}$. Comparison: $121\cdot100=12100>12096=7\cdot1728$, so $\chi(|T\rangle^{\otimes n})\ge2^{121n/1728}\ge2^{7n/100}$. Correct.

**Conclusion = S43105.** [[S43105]] asks for $c_T\ge7/100$, equivalently $\chi(|T\rangle^{\otimes n})\ge2^{7n/100}$ for every $n\ge1$. S43148 concludes both, so `concludes: [S43105]` is right. The conclusion holds given [[S43101]], an unchecked import listed in `uses`; the Statement does not repeat this, which is the convention of [[S43103]]. Not a fix, but the frontier should keep showing S43148 as resting on S43101.

**Remarks of Section 2.** Remark 1: the $B$ flattening of $M_{P,Q}$ has rank $2^{P+Q}$, flattening rank is lower semicontinuous and at most $|G|$ on $\Lambda_G\psi$, so $|G|\ge2^{P+Q}$ and then $c\le\frac12$. Correct. Remark 2: with $k=2c$, $\frac12(1+2c+\frac1{8c})-1=c-\frac12+\frac1{16c}$, valid for $2c\in(\frac12,1]$. Correct; and $0.0804$ at $c=\frac7{16}$ (from $Q=2P$, $\log_2|G|=P+Q+\frac{P^2}{4Q}$) checks: $\frac7{16}-\frac12+\frac17=0.080357$. The first half of Remark 1 is misattributed; see Finding 7.

### Findings

1. **Minor (S43147, Statement).** If $W=0$ (always a degeneration) then $\phi(W)=0$ and $\log_2\phi(W)=-\infty$; the inequality holds only with the convention $\log_20=-\infty$. Every $W\ne0$ has $\phi(W)\ge1$, so nothing else is affected, and S43148 uses $W=M_{P,Q}\ne0$. The Statement is immutable and true under the standard convention; at most add a sentence to the Description.
2. **Minor (04, F4').** "Each summand is a nonzero multiple of a restriction of $V^{\otimes N}$, or zero": any scalar multiple of a restriction is a restriction, so no case split is needed. The next line uses monotonicity under restriction as well as subadditivity and multiplicativity; say so.
3. **Minor (04, Section 1 (ii)).** $\langle s|Rs\rangle=\langle s|MRs\rangle$ uses $\langle s|M=\langle s|$, i.e. that elements of the stabilizer group are Hermitian with $Ms=s$. Write $\langle Ms|Rs\rangle$ as in Lemma 1 of the S41810 note.
4. **Minor (04, Section 1 (ii)).** The concavity step should show $\sum_xm_x^{t_A}\le N^{1-t_A}|G|^{mt_A}\le2^{n(1-t_A)}|G|^{mt_A}$; the second inequality is where $t_A\le1$ enters.
5. **Minor (S43146/S43148 interface).** S43146 does not require $G$ nonempty, S43147 does. Harmless: an empty $G$ gives $\Lambda_G\psi=0$, which degenerates only to $0\ne M_{P,Q}$. One sentence in the proof of Section 2 would close it.
6. **Minor (S43147, Description; 04, closing Remark).** "[[S43102]] is the case $b=1$, $G=\{I,X,Z\}$": only for equal factors $\psi_j=\psi$ (S43102 allows different qubits), and recovering S43102 also needs [[S43100]] to bound $\phi(W)$ from below. Suggest "S43147 with $b=1$, $G=\{I,X,Z\}$ and the semidirect sum of Lemma 2 gives S43102 for equal factors, given S43100".
7. **Minor (S43148, Description "What it rests on", second bullet; also S43146 Description and 04 Remark 1).** The necessary condition $Q\ge\frac85P$ comes from $|G|\ge\underline R(M_{P,Q})\ge\tilde R(M_{P,Q})=2^{P\,\omega(1,Q/P,1)}$ and a LOWER bound $\omega(1,k,1)\ge1+k+\frac1{4k}$, i.e. the lower half of VW26, and at $k=Q/P\ge\frac85>1$, outside the range $(\frac12,1]$ of [[S43101]]. The upper half of VW26 only says the condition might be attainable ("border rank permits", note 03). So "The upper-bound half of VW26 is not used. It enters only the Description of S43146, to say how many Paulis a positive answer needs" should read: the necessary count uses VW26's lower bound at $k=Q/P>1$ (not carded); its upper bound enters only the statement that the count could be met. This is a Description error; it does not touch the reduction, which uses S43101 only at $k=27/32$.

No errors and no gaps. Nothing found affects a Statement or a step of either proof.

Verdict S43147: Correct with minor fixes
Verdict S43148: Correct with minor fixes
Verdict: Correct with minor fixes

# 06-referee-s43147-s43148-second

## Second referee: S43147 and S43148

Referee: independent (did not read referees.md#05-referee-s43147-s43148).
Proof checked: `README.md#04-reduction`, Sections 0-2.

Read: the Statements of S0001, S0300 and S43105 (from the dossier of S43105), S41561 (from its object index), S43101, S43146, and the summary of S43102 in `attacks/auto-S41810-rectangular-exponent/README.md`, Sections 0 and 3 to 6. The dossiers of S43147 and S43148 are not built in this worktree, so the cards themselves were read.

### 1. What the cards state

- **S43147.** For $b\ge1$, nonempty $G$ of pairwise non-proportional $b$-qubit Paulis, $\psi\ne0$, $W$ a degeneration of $\Lambda_G\psi$, every spectral point $\phi$ and every $m\ge1$: $\log_2\chi(\psi^{\otimes m})\ge m(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|)$, with $t_A=d_\phi(B,C)$.
- **S43148.** If S43146 has a positive answer, then $c_T\ge121/1728>7/100$ and $\chi(|T\rangle^{\otimes n})\ge2^{7n/100}$ for every $n\ge1$.

The proof (`README.md#04-reduction`, Sections 0 to 2) was checked line by line. Conventions: spectral points as in S41561 (monotone under restriction, additive on $\oplus$, multiplicative on $\otimes$, $\phi(1)=1$); scale invariance and subadditivity follow, since $cU\le U$ for $c\ne0$ both ways and $U+V\le U\oplus V$.

### 2. S43147: degeneration and the Vandermonde step (a)

Definition used: $W+\sum_{j=1}^e\epsilon^jW_j\le V$ for every $\epsilon\ne0$, with $W_j$ in the spaces of $W$. Only the tensor is required to be polynomial in $\epsilon$; the restriction maps may depend on $\epsilon$ arbitrarily (Lemma 2 of S43102 has $\epsilon^{-1}$ in $g_B$). This is the right generality: a standard degeneration $(A(\epsilon)\otimes B(\epsilon)\otimes C(\epsilon))V=\epsilon^hW+O(\epsilon^{h+1})$ with polynomial maps becomes one of this form after multiplying by the scalar $\epsilon^{-h}$, which is itself a restriction.

F4' checked:
- $X_\epsilon:=W+\sum_j\epsilon^jW_j$. Then $X_\epsilon^{\otimes N}=\sum_{i=0}^{Ne}\epsilon^iR_i$ is a polynomial of degree at most $Ne$ in $\epsilon$ with tensor coefficients, and $R_0=W^{\otimes N}$.
- For $Ne+1$ distinct nonzero $\epsilon_l$ the Vandermonde matrix $(\epsilon_l^i)_{0\le i,l\le Ne}$ is invertible, so $\lambda$ with $\sum_l\lambda_l\epsilon_l^i=\delta_{i0}$ exists. Then $\sum_l\lambda_lX_{\epsilon_l}^{\otimes N}=\sum_iR_i\sum_l\lambda_l\epsilon_l^i=R_0$. Correct; nonzero $\epsilon_l$ are needed because the restriction is only assumed for $\epsilon\ne0$, and the proof takes them nonzero.
- $X_{\epsilon_l}\le V$ gives $X_{\epsilon_l}^{\otimes N}\le V^{\otimes N}$ (tensor the maps), so $\phi(\lambda_lX_{\epsilon_l}^{\otimes N})\le\phi(V)^N$, also when $\lambda_l=0$.
- Subadditivity over $Ne+1$ terms: $\phi(W)^N\le(Ne+1)\phi(V)^N$, and $(Ne+1)^{1/N}\to1$ with $e$ fixed. Correct.
- $e=0$ is plain restriction. Dimensions of $W$ and $V$ may differ; restriction maps between different spaces are allowed by S41561. No problem.

Adversarial check: could the definition admit something that is not a genuine degeneration, e.g. $W$ not in the closure of the orbit? No: $X_\epsilon\to W$ as $\epsilon\to0$, so $W$ is in the closure of the set of restrictions of $V$; and F4' does not need more. Nothing missing.

### 3. S43147: stabilizer bound (b), hand checks

**Parallel or orthogonal.** $s$ any $n$-qubit stabilizer state, entangled or not, with stabilizer group $\mathcal S$ ($2^n$ Hermitian signed Paulis, $-I\notin\mathcal S$). For Paulis $P,Q$ (any phases), $R=P^\dagger Q$ is a Pauli up to a phase, so it commutes or anticommutes with each $M\in\mathcal S$.
- If it commutes with all: $MRs=RMs=Rs$, the joint $+1$ eigenspace is the line of $s$, $Rs\ne0$, so $Rs=\theta s$ with $|\theta|=1$ ($R$ unitary) and $Qs=\theta Ps$.
- Else $MR=-RM$ for some $M\in\mathcal S$; since $M$ is Hermitian with $Ms=s$, $\langle s|=\langle s|M$, and $\langle s|Rs\rangle=\langle s|MRs\rangle=-\langle s|RMs\rangle=-\langle s|Rs\rangle$. So $\langle Ps|Qs\rangle=0$.

Parallelism of unit vectors is an equivalence relation, so the classes $x$, the orthonormal $e_x$ and unit $c_g$ exist, and the number $N$ of classes is at most $2^n$. Nothing uses that $s$ is a product.

**Value.** At $A$ the lines $\mathbb Ce_x$ are independent (orthonormal); at $B$ and $C$ the coordinate spans of disjoint subsets of $G^m$ are independent. F3 applies. The invertible diagonal map at $B$ acts on the whole tensor at once. Each summand is $e_x\otimes E^{(m_x)}_{BC}$, and a one-dimensional factor at $A$ does not change $\phi$ (the tensor and its copy with $V_A=\mathbb C$ are restrictions of each other), so F2 gives $m_x^{t_A}$. Correct: $\phi(\Lambda s)=\sum_xm_x^{t_A}$.

**Bound.** For $t\in[0,1]$, Jensen for the concave $m\mapsto m^t$ gives $\sum_xm_x^t\le N^{1-t}(\sum_xm_x)^t\le2^{n(1-t)}|G|^{mt}$, the second step because $1-t\ge0$. The endpoints: $t=0$ gives $N\le2^n$, $t=1$ gives $|G|^m$. The proof writes the two steps as one sentence; the step $N^{1-t}\le2^{n(1-t)}$ is implicit but immediate. Correct for every $t_A\in[0,1]$, which is F1.

**Hand check 1: $n=1$, $G=\{I,X,Y,Z\}$.**
- $s=|0\rangle$: $Is=Zs=|0\rangle$, $Xs=|1\rangle$, $Ys=i|1\rangle$. Classes $\{I,Z\},\{X,Y\}$, sizes $2,2$.
- $s=|+\rangle$: classes $\{I,X\},\{Y,Z\}$. $s=|{+i}\rangle$: $X|{+i}\rangle=i|{-i}\rangle$, $Z|{+i}\rangle=|{-i}\rangle$, so classes $\{I,Y\},\{X,Z\}$.
- In all six cases (the other three by signs) $\phi(\Lambda s)=2\cdot2^{t}=2^{1+t}$, and the bound is $2^{1-t}4^t=2^{1+t}$. Equality: the bound is sharp here.

**Hand check 2: Bell pair $s=(|00\rangle+|11\rangle)/\sqrt2$, $G=\{I,X,Z\}^2$, $n=2$, $|G|=9$.** $\mathcal S=\{II,XX,ZZ,-YY\}$, and $(\sigma\otimes\tau)s=(\sigma\tau^T\otimes I)s$ with $X^T=X$, $Z^T=Z$. So the class of $\sigma\otimes\tau$ is fixed by $\sigma\tau$ up to phase:
- $\sigma\tau\propto I$: $II,XX,ZZ$ (3);
- $\propto X$: $IX,XI$ (2); $\propto Z$: $IZ,ZI$ (2); $\propto Y$: $XZ,ZX$ (2).

Sizes sum to 9 and there are 4 classes ($=2^n$). $\phi(\Lambda s)=3^t+3\cdot2^t$ against the bound $4(9/4)^t$: equal at $t=0$ (4) and $t=1$ (9); at $t=\frac12$, $1.7321+4.2426=5.9747\le6$. Consistent with Jensen. For comparison the product state $|00\rangle$ gives classes of sizes $4,2,2,1$ (by the $X$-pattern), $4^t+2\cdot2^t+1$, also below $4(9/4)^t$ ($=9$ at $t=1$).

**Sanity check of the whole theorem.** If $\psi$ is a stabilizer state, (ii) with $m=1$ and F4' give $\phi(W)\le\phi(\Lambda_G\psi)\le2^{b(1-t_A)}|G|^{t_A}$, so the right side of S43147 is $\le0$: no false positive bound for stabilizer $\psi$, as it must be. With $b=1$, $G=\{I,X,Z\}$ and the $W$ of S43102 Lemma 2 the theorem returns the S43102 bound exactly.

### 4. S43147: multiplicativity (c)

$(\Lambda_G\psi)^{\otimes m}=\sum_{g_1,\dots,g_m}(P_{g_1}\psi\otimes\dots\otimes P_{g_m}\psi)_A\otimes|g_1\dots g_m\rangle_B\otimes|g_1\dots g_m\rangle_C=\Lambda_{G^m}(\psi^{\otimes m})$, party by party, with $P_g=P_{g_1}\otimes\dots\otimes P_{g_m}$. So yes, the step needs the $n$-qubit Pauli set to be exactly $G^m$ (indexed by $m$-tuples, operators the tensor products), and that is how $\Lambda$ is defined in the proof. Two side points:
- The products are pairwise non-proportional: $A_1\otimes A_2=cB_1\otimes B_2$ with nonzero factors forces $A_i\propto B_i$. In fact non-proportionality is never used: (ii) only partitions the index set, and proportional Paulis would land in one class. The hypothesis is harmless.
- The stabilizer side (ii) is applied to $n=bm$-qubit stabilizer states $s_i$ that may be entangled across blocks. (ii) uses nothing about $G^m$ except $|G^m|=|G|^m$, so this is fine. This is the point where a block-wise argument could have failed, and it does not.

(iii) checked: $\psi^{\otimes m}=\sum_{i\le r}c_is_i$, linearity of $\Lambda$, subadditivity and scale invariance give $\phi(\Lambda\psi^{\otimes m})\le r\,2^{n(1-t_A)}|G|^{mt_A}$; with (i), $\phi(W)^m\le r\,2^{bm(1-t_A)}|G|^{mt_A}$, and $\log_2$ gives the Statement exactly. The spectral point is fixed before $m$, as it should be.

Edge cases. If $\phi(W)=0$ (for instance $W=0$) the right side is $-\infty$ and the Statement is vacuous; it would read more cleanly with "$W\ne0$" or the convention $\log_20=-\infty$, but nothing is wrong. $\chi(\psi^{\otimes m})\ge1$ since $\psi\ne0$.

### 5. S43148: arithmetic (d)

**Value of the target.** $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$, so by multiplicativity $\phi(M_{P,Q})=\phi(E_{AB})^P\phi(E_{AC})^P\phi(E_{BC})^Q=2^{Pt_C+Pt_B+Qt_A}$ with $t_C=d(A,B)$, $t_B=d(A,C)$, $t_A=d(B,C)$. Correct with the stated naming. Its $V_A$ is $\mathbb C^{4^P}$, the $V_A$ of $\Lambda_G(|T\rangle^{\otimes2P})$; $V_B=V_C=\mathbb C^{2^{P+Q}}$ need not equal $\mathbb C^G$, which a degeneration allows.

**S43147 with $b=2P$.** $\log_2\chi(|T\rangle^{\otimes2Pm})\ge m\big(P(t_B+t_C)+Qt_A-2P(1-t_A)-t_A\log_2|G|\big)$. Dividing by $2Pm$:
$$\tfrac{t_B+t_C}2-1+t_A\Big(1+\tfrac{Q-\log_2|G|}{2P}\Big).$$
Matches $c=1+\frac{Q-\log_2|G|}{2P}$.

**The constant.** $32\log_2|G|\le32Q+37P$ gives $\log_2|G|-Q\le\frac{37}{32}P$, so $\frac{Q-\log_2|G|}{2P}\ge-\frac{37}{64}$ and $c\ge\frac{27}{64}$. With $t_A\ge0$, $c\,t_A\ge\frac{27}{64}t_A$ and the right side is at least $\frac12(k t_A+t_B+t_C)-1$, $k=\frac{27}{32}=0.84375\in(\frac12,1]$. (When $c>\frac{27}{64}$ the slack is simply dropped; this needs $t_A\ge0$ only, which is F1.)

**S43101 at $k=27/32$.** Its Statement is $k\,d(B,C)+d(A,B)+d(A,C)\ge1+k+\frac1{4k}$, which is $k t_A+t_C+t_B$: the naming matches. $\frac1{4k}=\frac{32}{108}=\frac8{27}$. Over $864$: $1=\frac{864}{864}$, $\frac{27}{32}=\frac{729}{864}$, $\frac8{27}=\frac{256}{864}$, sum $\frac{1849}{864}$; half is $\frac{1849}{1728}$, minus 1 is $\frac{121}{1728}=0.070023\ldots$ Correct. (Also $1849=43^2$, and the general formula $c-\frac12+\frac1{16c}$ at $c=\frac{27}{64}$ gives $-\frac5{64}+\frac4{27}=\frac{-135+256}{1728}=\frac{121}{1728}$, the same.)

**Comparison.** $121\cdot100=12100$, $7\cdot1728=12096$, so $\frac{121}{1728}>\frac7{100}$ (margin $4/172800$). Correct.

**Every $n$ via S0300.** S0300 (refereed): $c_T=\lim_n\frac1n\log_2\chi(T^{\otimes n})$ exists and equals $\inf_n$. The bound holds for all $n=2Pm$, a subsequence of a convergent sequence, so $c_T\ge\frac{121}{1728}$; then $\frac1n\log_2\chi(T^{\otimes n})\ge c_T$ for every $n\ge1$ gives $\chi(T^{\otimes n})\ge2^{121n/1728}\ge2^{7n/100}$. Correct; the non-multiples of $2P$ are covered by the infimum, not by the subsequence.

**Remarks of 04 and the Description (not part of the Statements, checked anyway).**
- B flattening: rank of the $B$ flattening is lower semicontinuous, so it is at most $|G|$ for a degeneration of $\Lambda_G\psi$, and equals $2^{P+Q}$ for $M_{P,Q}$. Hence $|G|\ge2^{P+Q}$ and $c\le\frac12$, i.e. $k\le1$, consistent with the range of S43101.
- Calibration: at $c=\frac7{16}$, $c-\frac12+\frac1{16c}=-\frac1{16}+\frac17=\frac9{112}=0.0804$; with $Q=2P$ and $\log_2|G|=P+Q+\frac{P^2}{4Q}=\frac{25}8P$, $c=1-\frac{9}{16}=\frac7{16}$. Correct.
- $\phi(W)\le|G|$ in the S43147 Description: $\phi(W)\le\phi(\Lambda_G\psi)\le R(\Lambda_G\psi)\le|G|$. Correct.

### 6. Statements versus proofs

- **S43147.** The Statement is exactly Theorem 1 of `README.md#04-reduction`, with the definitions of $\Lambda_G$ and of degeneration written in. Hypotheses: nonempty $G$ and $\psi\ne0$ are stated; nothing else is used. Non-proportionality is stated but not needed (Section 4); harmless.
- **S43148.** The hypothesis "S43146 has a positive answer" is exactly conditions 1 and 2 of the theorem in Section 2: $P\ge1$, $Q\ge0$, pairwise non-proportional $2P$-qubit Paulis, $32\log_2|G|\le32Q+37P$, $M_{P,Q}$ a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$, with the same degeneration definition as S43147. S43146 does not say $G$ is nonempty while S43147 does; an empty $G$ gives $\Lambda_G=0$, whose only degeneration is $0\ne M_{P,Q}$ (a polynomial in $\epsilon$ vanishing at every $\epsilon\ne0$ has $W=0$), so the gap is empty.
- **Answers S43105.** S43105 asks for $c_T\ge7/100$, equivalently $\chi(|T\rangle^{\otimes n})\ge2^{7n/100}$ for all $n\ge1$. The S43148 Statement concludes both. Correct.
- **Dependence on S43101.** The Statement of S43148 does not name S43101, but S43101 is in `uses` and the Description says it is an unchecked import (VW26 lower bound, which at $k=1$ is $\omega\ge9/4$). That is the ledger convention already used for S43103, and status propagation will carry it. I did not referee S43101, as instructed. A reader should know that the reduction is only as good as S43101; the card says so.
- **Kind.** S43148 is `kind: theorem` with `assumes`/`concludes` and a pointer to a proof in the repository, as CLAUDE.md asks of a reduction card.

Small editorial points (none affects correctness):
1. S43147 Statement: $\log_2\phi(W)$ is $-\infty$ when $\phi(W)=0$; "with $\log_20=-\infty$" or "$W\ne0$" would make it tidy.
2. `README.md#04-reduction` Section 1 (ii), "Bound": the step $N^{1-t_A}\le2^{n(1-t_A)}$ with $N$ the number of classes could be written out, as in Lemma 1 of the S41810 README.
3. The hypothesis "pairwise non-proportional" in S43147 is unused; it can stay.

No counterexample found. Every adversarial test asked for — polynomial degenerations of any degree with $\epsilon$-dependent maps, entangled stabilizer states (Bell pair), all four single-qubit Paulis, $t_A$ at both endpoints, the product structure $G^m$, the naming of $t_A,t_B,t_C$, the constants $27/64$, $27/32$, $8/27$, $121/1728$ against $7/100$, and the passage to every $n$ — goes through.

### 7. Verdict

S43147: Correct.
S43148: Correct (conditional, as stated, on the imported S43101, which was not refereed here).

Verdict: Correct
