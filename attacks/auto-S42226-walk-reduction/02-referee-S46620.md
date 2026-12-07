# 02-referee-S46620

Fresh-context referee of card S46620 (rotation-walk embedding). Proof checked: `01-agent-walks.md`, sections Setting (with lemma (R)) and "Proof of Theorem 1". Everything below was re-derived independently.

## (a) Step-by-step check

**Lemma (R)(1).** If $p\in L_\psi$, the element of $S_\psi$ with vector $p$ is $\pm W(p)$, so $P=\pm h$ with $h\in S_\psi$, $P\psi=\pm\psi$ and $R_P\psi=\frac{1\mp i}{\sqrt2}\psi$. Correct.

**Lemma (R)(2).** Let $p\notin L_\psi$.
- $h\mapsto$ (commutation sign of $h$ with $P$) is a character of $S_\psi$, trivial iff $p\in L_\psi^\perp=L_\psi$. So $T$ has index $2$. Correct.
- $R_P$ is unitary: $(I+iP)(I-iP)=I+P^2=2I$.
- For $g\in S_\psi\setminus T$: $(-iPg)^\dagger=igP=-iPg$, and $(-iPg)^2=-PgPg=P^2g^2=I$. Since $g(I-iP)=(I+iP)g$, one gets $-iPg(I-iP)\psi=-iP(I+iP)\psi=(I-iP)\psi$. Checked.
- $T\cup T(-iPg)$ is abelian ($T$ commutes with $P$ and with $g$). It has $2^m$ elements, because the vector $p+\bar g$ of $-iPg$ is not in $L_\psi\supseteq L_T$. It fixes the nonzero vector $R_P\psi$, so it contains no scalar except $I$, and it is the stabilizer group of $R_P\psi$.
- $L_{R_P\psi}\cap L_\psi=L_T$ exactly (the extra vector $p+\bar g\notin L_\psi$), of dimension $m-1$: distance exactly $1$.
- $\langle\psi|P|\psi\rangle=\langle\psi|Pg|\psi\rangle=-\langle\psi|gP|\psi\rangle=-\langle\psi|P|\psi\rangle$, so it is $0$ and $\langle\psi|R_P\psi\rangle=2^{-1/2}$ exactly (positive real). Correct.

**Item 1: sign agreement.** If $h\in S_\psi$ and $-h\in S_\phi$, then $\langle\psi|\phi\rangle=\langle\psi|h|\phi\rangle=-\langle\psi|\phi\rangle=0$. So a nonzero overlap forces equal signs over $\Lambda=L_\psi\cap L_\phi$, and $\Sigma$ (the elements of $S_\psi$ over $\Lambda$, equal to those of $S_\phi$) is a common signed subgroup of order $2^{m-d}$. Correct. Only this direction of the overlap rule is used (see fix R2).

**Item 1: dual bases.** The pairing $(L_\psi/\Lambda)\times(L_\phi/\Lambda)\to\mathbb F_2$ is well defined since $\Lambda\subseteq L_\psi\cap L_\phi$ is isotropic against both. Left kernel: $x'\in L_\phi$ orthogonal to $L_\psi$ lies in $L_\psi^\perp=L_\psi$, so in $\Lambda$; same on the right. Both quotients have dimension $d$, so dual bases $\bar g_j,\bar g'_j$ exist. Lifting each class to the unique element of $S_\psi$ (resp. $S_\phi$) with that vector gives $g_j,g'_j$; commutation of Paulis is the symplectic pairing, so $g_j$ anticommutes with $g'_k$ iff $j=k$, and $S_\psi=\langle\Sigma,g_1,\dots,g_d\rangle$, $S_\phi=\langle\Sigma,g'_1,\dots,g'_d\rangle$ because $S\cong L$. Correct.

**Item 1: the $Q_j$.**
- $Q_j^\dagger=-ig_jg'_j=ig'_jg_j=Q_j$ (anticommutation), and $Q_j^2=-g'_jg_jg'_jg_j=g'^2_jg_j^2=I$. A Hermitian scalar multiple of $W(a+b)$ of modulus one is $\pm W(a+b)$, so $Q_j$ is a signed Pauli in the sense of S46060. Correct.
- For $j\ne k$, the commutation sign of $g'_jg_j$ with $g'_kg_k$ is the product of the signs of $(g'_j,g'_k)$ (both in $S_\phi$), $(g_j,g_k)$ (both in $S_\psi$), $(g'_j,g_k)$ and $(g_j,g'_k)$ ($j\ne k$): all $+1$. Correct.

**Item 1: induction.** Hypothesis: $S_{\chi_{j-1}}=\langle\Sigma,g'_{<j},g_{\ge j}\rangle$, a stabilizer group of order $2^m$ (true at $j=1$).
- $Q_j$ commutes with $\Sigma$ (common to $S_\psi$ and $S_\phi$), with $g'_k$ for $k<j$ ($g'_k$ commutes with $g'_j$ and, as $k\ne j$, with $g_j$), with $g_k$ for $k>j$ (symmetrically), and anticommutes with $g_j$ (commutes with $g_j$, anticommutes with $g'_j$). So $q_j\notin L_{\chi_{j-1}}$ and (R)(2) applies with $T=\langle\Sigma,g'_{<j},g_{>j}\rangle$, which is the index-$2$ subgroup because these $m-1$ generators are independent in a group of order $2^m$.
- New generator $-iQ_jg_j=-i\cdot i\,g'_jg_j^2=g'_j$. So $S_{\chi_j}=\langle\Sigma,g'_{\le j},g_{>j}\rangle$, of order $2^m$ by (R). Correct.
- At $j=d$: $S_{\chi_d}=S_\phi$ as signed groups, so $\chi_d=e^{i\theta}\phi$. Each step is non-lazy, with distance $1$ and overlap $2^{-1/2}$ by (R). The case $d=0$ is the empty walk ($\psi=e^{i\theta}\phi$, as $S_\psi=\Sigma=S_\phi$). Correct.
- Extra check: $L_{\chi_j}\cap L_\psi=\Lambda+\mathrm{span}\{\bar g_{>j}\}$ (a combination of $\bar g'_{\le j}$ lying in $L_\psi$ pairs trivially with every $\bar g_l$, so it is $0$). So $d(\psi,\chi_j)=j$: the walk is a geodesic, and by S46060(1) its Gram matrix is exactly $2^{-|i-j|/2}$. Not claimed in the Statement; see remark O1.

**Hand checks of item 1.**
- $m=1$, $\psi=|0\rangle$, $\phi=|+\rangle$: $g=Z$, $g'=X$, $Q=iXZ=Y$, and $R_Y|0\rangle=(|0\rangle-i\cdot i|1\rangle)/\sqrt2=|+\rangle$; new generator $-iYZ=X$.
- $\phi=|-\rangle$: $g'=-X$, $Q=-Y$, $R_{-Y}|0\rangle=|-\rangle$.
- $m=2$, $\psi=|00\rangle$, $\phi=|0{+}\rangle$: $\Sigma=\{I,Z_1\}$, $Q=Y_2$. All as claimed.

**Item 2.** The $W(x)\psi$, $x$ over coset representatives of $\mathbb F_2^{2m}/L_\psi$, carry the characters $h\mapsto\pm1$ of $S_\psi$ given by pairing with $x$; distinct cosets give distinct characters (kernel $L_\psi^\perp=L_\psi$), so they are $2^m$ orthonormal joint eigenvectors, a basis. Some $x$ has $\langle W(x)\psi|\phi\rangle\ne0$, and $x\notin L_\psi$ since otherwise $W(x)\psi\propto\psi\perp\phi$. With $P=W(x)$ (Hermitian by the $i^{z\cdot x}$ convention), $\langle\phi|R_P\psi\rangle=-i\langle\phi|W(x)\psi\rangle/\sqrt2\ne0$. By (R), $d(\psi,R_P\psi)=1$, and the triangle inequality (S44620(1); the Setting's dimension count $\dim(A\cap C)\ge\dim(A\cap B)+\dim(B\cap C)-m$ is also right) gives $d(R_P\psi,\phi)\le d+1$; the bound by $m$ is trivial. Correct. The case $d=0$ (same Lagrangian, different signs) is included.
- Hand check: $\psi=|0\rangle$, $\phi=|1\rangle$. $P=X$ gives $R_X|0\rangle=|{-i}\rangle$; item 1 from there has $g=-Y$, $g'=-Z$, $Q=iZY=X$, and $R_X|{-i}\rangle=-i|1\rangle$. Walk of $3$ states $=1+(k-1)(m+1)$ with $k=2$, $m=1$: the bound is attained.

**Item 3.** The walk is built transition by transition; the current state is always $e^{i\alpha_i}\phi_i$, and by linearity of $R_P$ the walk from $e^{i\alpha}\phi_i$ is the walk from $\phi_i$ times $e^{i\alpha}$. So it is one rotation walk with $\psi_0=\phi_1$, passing through phase multiples of $\phi_1,\dots,\phi_k$ in order.
- Non-orthogonal transition: $\ell_i=d_i\le\min(m,D)$ steps, one commuting segment.
- Orthogonal transition: one step, then item 1 from $R_P\phi_i$ with at most $\min(m,d_i+1)$ steps; $\ell_i\le1+\min(m,d_i+1)$, two commuting segments.
- Number of states $L=1+\sum_{i<k}\ell_i$. Since $\ell_i\le m+1$ and $\ell_i\le D+2$ in both cases ($d_i\le D$ with $D$ the largest consecutive distance), $L\le1+(k-1)(m+1)$ and $L\le1+(k-1)(D+2)$. At most $2(k-1)$ segments. For $k=1$ the walk is $\phi_1$ alone. Correct.
- Nit: if $\phi_{i+1}\propto\phi_i$ ($d_i=0$, nonzero overlap), both members sit at the same walk position, so "sublist" must allow equal indices (fix R4).

## (b) Statement versus proof

- Parts 1 and 2 of the Statement are items 1 and 2 of Theorem 1 verbatim, with the hypotheses (unit stabilizer states on $m$ qubits; nonzero, resp. zero, overlap). Matches.
- Part 3 states only the two closed bounds, not the finer $1+\sum\ell_i$; that is a weakening and is fine. The Statement's $D$ is "the largest distance between consecutive members"; the proof file says "diameter of the list". The proof only uses $d_i\le D$, so it proves the Statement's stronger (consecutive) form. Matches; align the wording (remark O3).
- The Statement never says what the "length" $L$ of a walk is. The proof file's Setting defines it as the number of states, and the bound $1+(k-1)(m+1)$ is only right in that convention (S46060 indexes walks $\psi_0,\dots,\psi_k$, so "length" could be read as $k$, the number of steps). Fix R1.
- "Commuting segments" is not defined in the Statement (maximal runs of consecutive steps whose Paulis pairwise commute). Fix R1.
- The card has no `statement_sha`, so the Statement is not sealed yet and these clarifications can go in before the first build, as for S42229.
- Title and Description agree with the proof. The filename's "geodesics are commuting rotation walks" is justified by the extra check in (a).

## (c) Cited cards

- **S46060** (refereed): its Statement defines $W(a,b)=i^{a\cdot b}Z(a)X(b)$, signed Paulis $\pm W(p)$, $R_P=(I-iP)/\sqrt2$ and rotation walks exactly as used. Its "does not cover" remark (distance-one chains are walks with Pauli corrections $Q_tR_{P_t}$) is quoted correctly in the Description. Only definitions are used. OK.
- **S44620** (refereed): Statement (1) gives $|\langle\phi|\psi\rangle|^2\in\{0,2^{-D}\}$ and the triangle inequality; both are used correctly. It does **not** state the sign criterion (nonzero overlap iff the signed groups agree on $L_\phi\cap L_\psi$), which the Setting attributes to it ("S44620, standard"); its Description only mentions the character sum. The proof needs one direction, which is the one-line argument in (a). Fix R2.
- **S42229** (refereed): defines $d(\phi,\phi')=n-\dim(G_\phi\cap G_{\phi'})$ with $G$ the Lagrangian. Same as here. OK.
- **S45220** (refereed, listed as related, not used): its item 1 (Clifford normal form of an interval, $D$ a metric) is the geometry behind part 1, but the proof of S46620 does not use it. Correct as `related`.
- **S0001**: definitions. OK.
- The `proofs` pointer `attacks/auto-S42226-walk-reduction/README.md#01-agent-walks` does not resolve: the README has no such heading, and the proof is in `01-agent-walks.md`. Fix R3.

## (d) Novelty

- No card on `main` states part 1. S45220(1) gives the Clifford normal form of an interval, from which part 1 follows by a one-qubit computation: in those coordinates $Q_j\propto Y_j$. But S45220 neither states the rotation form nor the sign-matching condition. S46060 goes the other way (walks to Gram matrices). S46140 and S46180 assume walks or geodesic lists and do not construct them.
- Part 1 at $d=1$ (non-orthogonal neighbours are $\pi/4$ Pauli rotations up to phase) is folklore in stabilizer geometry. Garcia, Markov and Cross (*On the geometry of stabilizer states*, 2014) study the graph of stabilizer states at overlap $2^{-1/2}$. I did not check whether they state this, or the geodesic version, in this form. A literature remark in the Description is advised (remark O2); it does not affect correctness.
- Part 3 overlaps S46582 (PR 195), which is not on this branch, so I could not compare. The Description already states the relation. If S46582 lands first, part 3 remains a strengthening (no Pauli corrections, commuting segments).
- Part 2 is new as a card and elementary.

## Required fixes

- **R1 (Statement, before sealing).** Say that the length $L$ is the number of states of the walk, and define a commuting segment (a run of consecutive steps whose Paulis pairwise commute).
- **R2 (proof file).** In the Setting, do not attribute the sign criterion to S44620's Statement. Either add the one-line proof of the direction used (if $h\in S_\psi$ and $-h\in S_\phi$, then $\langle\psi|\phi\rangle=\langle\psi|h|\phi\rangle=-\langle\psi|\phi\rangle$), or cite it as standard.
- **R3 (frontmatter).** Point `proofs` at `attacks/auto-S42226-walk-reduction/01-agent-walks.md` (or copy the note into the README under a heading `01-agent-walks`).
- **R4 (Statement, before sealing; minor).** "Sublist" should allow equal positions when consecutive members coincide up to phase, e.g. "the walk passes through phase multiples of $\phi_1,\dots,\phi_k$ in this order, at non-decreasing positions".

## Optional remarks

- **O1.** Part 1 could say that the walk is geodesic, $d(\chi_i,\chi_j)=|i-j|$, so its Gram matrix is exactly the KMS matrix $2^{-|i-j|/2}$ by S46060(1). The proof is three lines (see (a)) and is what later cards use.
- **O2.** Add the folklore and literature remark of (d) to the Description.
- **O3.** In the proof file, replace "diameter of the list" by "largest distance between consecutive members", as in the Statement (the proof already gives this stronger form). In item 2, "Trivially $d\le m$" should read "trivially $d(R_P\psi,\phi)\le m$".
- **O4.** The bound $1+(k-1)(m+1)$ is attained ($m=1$, $|0\rangle,|1\rangle$; see (a)).

The result is right. All required fixes are wording, a pointer, or a one-line citation repair; none touches the mathematics.

Verdict: Correct
