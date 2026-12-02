# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s33171

## Referee report: S33171 (weighted W with an origin term)

Referee: independent agent, 2026-12-02. Prover: author of attacks/round52-first-rungs/20-referee-13.md.

### 0. Statement under review

Card `ledger/cards/S33171-weighted-W-with-origin-term.md`, Statement: for every $m\ge1$, every $\zeta\in\mathbb C$ and all nonzero $\alpha_1,\dots,\alpha_m\in\mathbb C$,
$$\chi\Bigl(\zeta|0^m\rangle+\sum_{i=1}^m\alpha_i|e_i\rangle\Bigr)\ge\lceil m/2\rceil .$$
Here $\chi$ is the stabilizer rank of [[S0001]] (least $r$ with $\psi=\sum_{j\le r}c_js_j$, $s_j$ stabilizer states, $c_j\in\mathbb C$), and $|e_i\rangle$ is the weight-one basis string with its $1$ in position $i$ (the support of $W_m$, [[S0004]]).

Inputs read: the card; [[S0001]]; [[S0004]]; [[S0317]] (Statement and History); `attacks/round52-first-rungs/20-referee-13.md`, line 34 (Section 1.2 (ii)) and lines 130-131 (the Lemma and its proof).

### 1. Proof under review

Lines 130-131 of `20-referee-13.md`: put $P=\frac12(\mathbb 1-Z^{\otimes m})$. Then $P|0^m\rangle=0$ and $P|e_i\rangle=|e_i\rangle$. A decomposition $\sum_jc_js_j$ of the target maps to $\sum_jc_jPs_j=\sum_i\alpha_i|e_i\rangle$, each $Ps_j$ a stabilizer state or $0$ by (P1) of `writeup/wstate/main.tex`. Hence $\chi(\text{target})\ge\chi(\sum_i\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ by [[S0317]] at $k=1$.

The proof has three ingredients: (P1) for this one projector, the action of $P$ on the target, and [[S0317]] at $k=1$. The cited file for (P1) is not in the repository, so Section 2 proves (P1) for $P$ from scratch.

### 2. Fact (P1) for P = -Z^{(x)m}

Claim. Let $Q=-Z^{\otimes m}$ and $P=\frac12(\mathbb 1+Q)=\frac12(\mathbb 1-Z^{\otimes m})$. For every $m$-qubit stabilizer state $s$, $Ps$ is $0$ or a nonzero multiple of a stabilizer state.

Proof 1 (stabilizer group). $Q$ is a Hermitian Pauli operator with $Q^2=\mathbb 1$, so $P$ is the orthogonal projector onto the $+1$ eigenspace of $Q$. Let $S$ be the stabilizer group of $s$: abelian, $|S|=2^m$, $-\mathbb 1\notin S$, and $s$ is the unique (up to scalar) common $+1$ eigenvector. Its centralizer in the Pauli group is $\langle S,i\mathbb 1\rangle$ (standard: $S$ is a maximal abelian subgroup modulo phases). Three cases.
- (a) $Q\in S$: $Qs=s$, so $Ps=s$.
- (b) $-Q\in S$: $Qs=-s$, so $Ps=0$.
- (c) $\pm Q\notin S$. Since $Q$ is Hermitian, $\pm iQ\notin S$ as well (Hermitian elements of $S$ only; $\pm iQ$ is anti-Hermitian), so $Q$ is not in the centralizer and anticommutes with some $g\in S$. Then $\langle s|Q|s\rangle=\langle s|Qg|s\rangle=-\langle s|gQ|s\rangle=-\langle s|Q|s\rangle$, so $\langle s|Q|s\rangle=0$ and $\|Ps\|^2=\langle s|P|s\rangle=\frac12\ne0$. Let $S'=\{h\in S:hQ=Qh\}$, a subgroup of index $2$ (kernel of the character $h\mapsto\pm1$ given by commutation with $Q$, which is onto because of $g$). Every $h\in S'$ fixes $Ps$: $hPs=Phs=Ps$. Also $QPs=Ps$. So $Ps$ is a common $+1$ eigenvector of $G=\langle S',Q\rangle=S'\cup S'Q$, abelian, of order $2^m$ ($Q\notin S'$). $-\mathbb 1\notin G$: $-\mathbb 1\notin S'$, and $hQ=-\mathbb 1$ with $h\in S'$ would give $-Q=h^{-1}\in S$, excluded in case (c). An abelian Pauli group of order $2^m$ without $-\mathbb 1$ has a one-dimensional common $+1$ eigenspace, spanned by a stabilizer state. So $Ps$ is a nonzero multiple of a stabilizer state.

Proof 2 (support form, cross-check). Write $s=c\sum_{x\in A}i^{l(x)}(-1)^{q(x)}|x\rangle$ with $A\subseteq\mathbb F_2^m$ affine, $q$ quadratic and $l$ linear in affine coordinates of $A$ (the form recalled in [[S0001]]'s Description). $Z^{\otimes m}|x\rangle=(-1)^{|x|}|x\rangle$, so $P|x\rangle=[\,|x|\text{ odd}\,]|x\rangle$ and $Ps$ is $s$ restricted to $A\cap H$, $H=\{x:\sum_ix_i=1\}$, an affine hyperplane for $m\ge1$. The functional $x\mapsto\sum x_i$ is affine on $A$, so $A\cap H$ is $A$ (then $Ps=s$), empty (then $Ps=0$), or an affine hyperplane of $A$. In the last case, substitute affine coordinates $u=u_0+Mv$ of the sub-flat: $q$ stays quadratic in $v$, and each bit $u_k$ is an $\mathbb F_2$-affine function of $v$; the identity $i^{a\oplus b}=i^{a+b}(-1)^{ab}$ for bits rewrites $i^{l(u(v))}$ as $i^{(\text{linear in }v)}(-1)^{(\text{quadratic in }v)}$ up to a constant. So $Ps$ again has stabilizer form on the flat $A\cap H$. The two proofs agree case by case ((a) $\leftrightarrow A\subseteq H$, (b) $\leftrightarrow A\cap H=\emptyset$, (c) $\leftrightarrow$ hyperplane, and $\|Ps\|^2=\frac12$ matches half of the uniform-modulus support).

(P1) for this $P$ holds.

### 3. Action of the projector on |0^m> and |e_i>

$Z^{\otimes m}|x\rangle=(-1)^{|x|}|x\rangle$. For $x=0^m$: $|x|=0$, $P|0^m\rangle=\frac12(1-1)|0^m\rangle=0$. For $x=e_i$: $|x|=1$, $P|e_i\rangle=\frac12(1+1)|e_i\rangle=|e_i\rangle$. By linearity
$$P\Bigl(\zeta|0^m\rangle+\sum_i\alpha_i|e_i\rangle\Bigr)=\sum_i\alpha_i|e_i\rangle$$
for every $\zeta$. Correct.

### 4. Projected decomposition and term count

Let $\psi=\zeta|0^m\rangle+\sum_i\alpha_i|e_i\rangle$ and $r=\chi(\psi)$, with $\psi=\sum_{j=1}^rc_js_j$. Applying $P$: $\sum_i\alpha_i|e_i\rangle=\sum_jc_jPs_j$. Let $J=\{j:Ps_j\ne0\}$. By Section 2, for $j\in J$, $Ps_j=\lambda_jt_j$ with $t_j$ a stabilizer state and $\lambda_j\ne0$; so $\sum_i\alpha_i|e_i\rangle=\sum_{j\in J}(c_j\lambda_j)t_j$, a decomposition with $|J|\le r$ stabilizer states. Hence $\chi(\sum_i\alpha_i|e_i\rangle)\le|J|\le\chi(\psi)$. The normalization of $Ps_j$ (norm $1/\sqrt2$ in case (c)) is absorbed in the coefficient, which [[S0001]] allows. Repeated or proportional $t_j$ only help. Correct.

### 5. Edge cases

- $m=1$: $\psi=\zeta|0\rangle+\alpha_1|1\rangle\ne0$, bound $\lceil1/2\rceil=1$, true for every nonzero vector. In the proof $P=|1\rangle\langle1|$ and everything goes through. ($m=2$: bound $1$, likewise trivial.)
- $\zeta=0$: $P\psi=\psi$; the Statement is then literally [[S0317]] at $k=1$.
- Terms mapped to $0$ (case (b), e.g. $s_j=|0^m\rangle$ or any stabilizer state supported on even-weight strings): dropped from $J$, which only lowers the count; the inequality $|J|\le r$ is all that is used.
- $J\ne\emptyset$: $P\psi=\sum_i\alpha_i|e_i\rangle\ne0$ since $m\ge1$ and $\alpha_1\ne0$, so not every term can vanish; there is no zero-vector convention to worry about on either side.
- $\zeta$ arbitrary complex, including $|\zeta|$ large: $P$ removes it exactly, no hypothesis on $\zeta$ needed.

### 6. The bound from S0317 at k = 1

[[S0317]] Statement with $k=1$: $n=m$, $B_1=\{1,\dots,m\}$, $m_1=m\ge1$, and $\phi=\sum_{i\in B_1}\alpha_i|e_i\rangle$ with every coefficient nonzero gives $\chi(\phi)\ge\lceil m/2\rceil-(1-1)=\lceil m/2\rceil$. The Statement also states this explicitly ("for $k=1$, $\chi(\sum_{i\le m}\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ for nonzero $\alpha_i$").
- Hypothesis on the weights: [[S0317]] needs all $\alpha_i\ne0$, which is exactly the hypothesis of S33171; the projected vector has precisely these weights (Section 3), so the hypothesis transfers unchanged.
- Number of qubits: the projected vector lives on the same $m$ qubits, with $B_1$ all of them; no re-indexing or padding.
- No circularity: [[S0317]] History F1 records that it does not cover the $|0^m\rangle$ term, which is exactly what this card adds. [[S0317]] is refereed; taken as given.

Chaining Sections 4 and 6: $\chi(\psi)\ge\chi(\sum_i\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$.

### 7. Verdict

The Statement is true and the proof is complete once (P1) is supplied; Section 2 proves (P1) for $P=\frac12(\mathbb 1-Z^{\otimes m})$ two ways. Fix (outside the Statement, for History): the proof's pointer for (P1) is to `writeup/wstate/main.tex`, which is not in the repository; cite Section 2 of this report instead. `uses` might also list the Pauli projection fact if it gets a card ([[S0317]] History F4 notes it has none). Remark: the bound is the same as for $\zeta=0$, so no loss from the origin term.

Verdict: Correct
