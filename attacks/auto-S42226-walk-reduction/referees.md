# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46620

## 02-referee-S46620

Fresh-context referee of card S46620 (rotation-walk embedding). Proof checked: `README.md#01-agent-walks`, sections Setting (with lemma (R)) and "Proof of Theorem 1". Everything below was re-derived independently.

### (a) Step-by-step check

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

### (b) Statement versus proof

- Parts 1 and 2 of the Statement are items 1 and 2 of Theorem 1 verbatim, with the hypotheses (unit stabilizer states on $m$ qubits; nonzero, resp. zero, overlap). Matches.
- Part 3 states only the two closed bounds, not the finer $1+\sum\ell_i$; that is a weakening and is fine. The Statement's $D$ is "the largest distance between consecutive members"; the proof file says "diameter of the list". The proof only uses $d_i\le D$, so it proves the Statement's stronger (consecutive) form. Matches; align the wording (remark O3).
- The Statement never says what the "length" $L$ of a walk is. The proof file's Setting defines it as the number of states, and the bound $1+(k-1)(m+1)$ is only right in that convention (S46060 indexes walks $\psi_0,\dots,\psi_k$, so "length" could be read as $k$, the number of steps). Fix R1.
- "Commuting segments" is not defined in the Statement (maximal runs of consecutive steps whose Paulis pairwise commute). Fix R1.
- The card has no `statement_sha`, so the Statement is not sealed yet and these clarifications can go in before the first build, as for S42229.
- Title and Description agree with the proof. The filename's "geodesics are commuting rotation walks" is justified by the extra check in (a).

### (c) Cited cards

- **S46060** (refereed): its Statement defines $W(a,b)=i^{a\cdot b}Z(a)X(b)$, signed Paulis $\pm W(p)$, $R_P=(I-iP)/\sqrt2$ and rotation walks exactly as used. Its "does not cover" remark (distance-one chains are walks with Pauli corrections $Q_tR_{P_t}$) is quoted correctly in the Description. Only definitions are used. OK.
- **S44620** (refereed): Statement (1) gives $|\langle\phi|\psi\rangle|^2\in\{0,2^{-D}\}$ and the triangle inequality; both are used correctly. It does **not** state the sign criterion (nonzero overlap iff the signed groups agree on $L_\phi\cap L_\psi$), which the Setting attributes to it ("S44620, standard"); its Description only mentions the character sum. The proof needs one direction, which is the one-line argument in (a). Fix R2.
- **S42229** (refereed): defines $d(\phi,\phi')=n-\dim(G_\phi\cap G_{\phi'})$ with $G$ the Lagrangian. Same as here. OK.
- **S45220** (refereed, listed as related, not used): its item 1 (Clifford normal form of an interval, $D$ a metric) is the geometry behind part 1, but the proof of S46620 does not use it. Correct as `related`.
- **S0001**: definitions. OK.
- The `proofs` pointer `attacks/auto-S42226-walk-reduction/README.md#01-agent-walks` does not resolve: the README has no such heading, and the proof is in `README.md#01-agent-walks`. Fix R3.

### (d) Novelty

- No card on `main` states part 1. S45220(1) gives the Clifford normal form of an interval, from which part 1 follows by a one-qubit computation: in those coordinates $Q_j\propto Y_j$. But S45220 neither states the rotation form nor the sign-matching condition. S46060 goes the other way (walks to Gram matrices). S46140 and S46180 assume walks or geodesic lists and do not construct them.
- Part 1 at $d=1$ (non-orthogonal neighbours are $\pi/4$ Pauli rotations up to phase) is folklore in stabilizer geometry. Garcia, Markov and Cross (*On the geometry of stabilizer states*, 2014) study the graph of stabilizer states at overlap $2^{-1/2}$. I did not check whether they state this, or the geodesic version, in this form. A literature remark in the Description is advised (remark O2); it does not affect correctness.
- Part 3 overlaps S46582 (PR 195), which is not on this branch, so I could not compare. The Description already states the relation. If S46582 lands first, part 3 remains a strengthening (no Pauli corrections, commuting segments).
- Part 2 is new as a card and elementary.

### Required fixes

- **R1 (Statement, before sealing).** Say that the length $L$ is the number of states of the walk, and define a commuting segment (a run of consecutive steps whose Paulis pairwise commute).
- **R2 (proof file).** In the Setting, do not attribute the sign criterion to S44620's Statement. Either add the one-line proof of the direction used (if $h\in S_\psi$ and $-h\in S_\phi$, then $\langle\psi|\phi\rangle=\langle\psi|h|\phi\rangle=-\langle\psi|\phi\rangle$), or cite it as standard.
- **R3 (frontmatter).** Point `proofs` at `attacks/auto-S42226-walk-reduction/README.md#01-agent-walks` (or copy the note into the README under a heading `01-agent-walks`).
- **R4 (Statement, before sealing; minor).** "Sublist" should allow equal positions when consecutive members coincide up to phase, e.g. "the walk passes through phase multiples of $\phi_1,\dots,\phi_k$ in this order, at non-decreasing positions".

### Optional remarks

- **O1.** Part 1 could say that the walk is geodesic, $d(\chi_i,\chi_j)=|i-j|$, so its Gram matrix is exactly the KMS matrix $2^{-|i-j|/2}$ by S46060(1). The proof is three lines (see (a)) and is what later cards use.
- **O2.** Add the folklore and literature remark of (d) to the Description.
- **O3.** In the proof file, replace "diameter of the list" by "largest distance between consecutive members", as in the Statement (the proof already gives this stronger form). In item 2, "Trivially $d\le m$" should read "trivially $d(R_P\psi,\phi)\le m$".
- **O4.** The bound $1+(k-1)(m+1)$ is attained ($m=1$, $|0\rangle,|1\rangle$; see (a)).

The result is right. All required fixes are wording, a pointer, or a one-line citation repair; none touches the mathematics.

Verdict: Correct

# 03-referee-s46622

## 03-referee-S46622

Referee of card S46622 (reduction WALK_qp $\Rightarrow$ SRE_qp), proof "Proof of Theorem A" in `README.md#01-agent-walks`.

### (a) The qubit reduction from S41400(5)

S41400(5) (refereed) defines $\Psi_q^{\min}(s,m)=\inf\{\Psi_q(f):f\in(\mathbb C^2)^{\otimes m},\|f\|=1,\chi(f)\le s\}$, $\Psi_q^{\min}(s)=\inf_{n\ge1}\Psi_q^{\min}(s,n)$, $m(s)=\lfloor2(s-1)\log_2(2s)\rfloor$, and states, for every $q\ge1$ and $s\ge2$, $\Psi_q^{\min}(s)\ge(2s)^{-2q}\Psi_q^{\min}(s,m(s))$. At $q=2$ this is exactly $\Psi_2^{\min}(s)\ge(2s)^{-4}\Psi_2^{\min}(s,m)$, with the same $m$. Confirmed.
- The use is sound: $\Psi_2(f)\ge\Psi_2^{\min}(s)$ for every unit $f$ with $\chi(f)\le s$ (any $n$), by definition of the infimum.
- It then suffices to bound $\Psi_2(f')$ from below uniformly over unit $f'$ on exactly $m(s)$ qubits with $\chi(f')\le s$, which is what the proof does.
- $m(s)\ge\lfloor2\cdot1\cdot2\rfloor=4\ge1$ for $s\ge2$, so WALK (which quantifies over $m\ge1$) applies.
- The factor is $(2s)^{-4}=\frac1{16s^4}$, matching the prefactor of the display.

### (b) Length bound and constants

- Theorem 1(3) (S46620, assumed) with $k\le s$ terms gives $L\le1+(k-1)(m+1)\le1+(s-1)(m+1)=s+(s-1)m$.
- With $m\le2(s-1)\log_2(2s)$: $L\le s+2(s-1)^2\log_2(2s)$.
- $\le2s^2\log_2(2s)$ iff $s\le2(s^2-(s-1)^2)\log_2(2s)=2(2s-1)\log_2(2s)$. For $s\ge1$, the right side is at least $2(2s-1)\ge s$. Correct.
- So $\log_2L\le1+2\log_2s+\log_2\log_2(2s)$; since $L\ge2$ gives $\log_2L\ge0$ and $x\mapsto2^{-c_1x^2}$ decreases on $x\ge0$, WALK gives the display. The case $L=1$ gives $\Psi_2(f')=1$, above the display since $A_1\ge1$.
- The phases: $f'=\sum c_i\phi_i=\sum c_ie^{i\theta_i}\psi_{t_i}$, so $f'$ is in the walk span. Correct.
- Constant. With $x=\log_2s\ge1$, the total exponent is $E(x)=4+4x+\log_2A_1+c_1(1+2x+\log_2(1+x))^2=4c_1x^2+O(x\log x)$. For $c>4c_1$, $E(x)-cx^2\to-\infty$, so $\sup_{x\ge1}(E(x)-cx^2)=:\log_2A<\infty$, and $A$ depends only on $(A_1,c_1,c)$. For $\chi(f)\ge2$ take $s=\chi(f)$; for $\chi(f)=1$, $\Psi_2(f)=1\ge A^{-1}$ (indeed $A\ge2^{E(1)-c}$ and one can take $A\ge1$). Every $c>4c_1$ works. Correct.
- Threshold. $4c_1<\frac1{8\log_215}$ iff $c_1<\frac1{32\log_215}\approx1/125.0\approx0.0080$; then any $c\in(4c_1,\frac1{8\log_215})$ gives S42226. Correct.

### (c) Part 2 via S42227(1)

S42227's Statement assumes only $A_0\ge1$ and $c>0$ with the SRE bound for all $n$ and all unit $f$; clause (1) uses nothing else; the threshold enters only clauses (2) and (3). Part 1 supplies exactly that hypothesis with $(A_0,c)=(A,c)$ for every $c>4c_1$ (and $A\ge1$ may be assumed). So part 2 holds. Domain: S42227(1) is stated for $\lambda k>\log_2(13A)$; at equality the right side is $0$ and the bound $\log_2\chi\ge0$ is trivial. So "for all $k$ where the right side is defined" is correct.

I also read the proof of S41400(5) (`attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Theorem 1 (5)): cluster codes of S41160(1) with $m_a\le m(s)$, a code $\mathcal C_{a^*}$ with $\|P_{\mathcal C_{a^*}}f\|^2>\frac1{2s}$, then coset splitting (3) and monotonicity of $\Psi_q^{\min}(s,\cdot)$ in the qubit number. The projection keeps $\chi\le s$ (a code projection sends a stabilizer state to a multiple of one, or to $0$). This is the form used.

### (d) Converse and frame-route constants

**Converse.** Each walk state is a stabilizer state (lemma (R)), so a unit $f$ in the span of a walk of length $L$ has $\chi(f)\le L$. The bound $A^{-1}2^{-c\log_2^2\chi}$ decreases in $\chi\ge1$, so SRE$(A,c)$ gives $\Psi_2(f)\ge A^{-1}2^{-c\log_2^2L}$: WALK$(A,c)$. Correct. As the Description says, this loses nothing but does not turn a positive S42226 into a positive S46621 (threshold four times smaller); "up to the factor $4$" is the right phrasing.

**Frame route.** S44140(1) (refereed): $\Psi_2(f)\ge(\sum_ip_i)^4/(kS^2)$. For a frame $U$ of unit stabilizer states with Gram eigenvalues in $[\lambda,\Lambda]$ and $f\in\mathrm{span}\,U$: $\sum_up_u=\langle f|VV^*|f\rangle\ge\lambda$ (nonzero spectrum of $VV^*$ = that of $G$), and $S=\|G\|_F^2\le|U|\Lambda^2$. So $\Psi_2\ge\lambda^4/(|U|^3\Lambda^4)$. Correct. Window $(\frac12,\frac32)$ gives $\frac1{81}|U|^{-3}$; with $|U|\le2^{A\log_2^2(2s)}=2^{A(\log_2s+1)^2}$ this is SRE at every $c>3A$ (and no better from this bound). $3A<\frac1{8\log_215}$ iff $A<\frac1{24\log_215}\approx0.0107$. Correct, read as a statement about what S44140(1) delivers.

### (e) Well-formedness of the Statement

- WALK$(A_1,c_1)$ is well defined: the inequality of S46621 with its quantifiers ($m\ge1$, walks of length $L\ge2$, unit $f$ in the span), constants $A_1\ge1$, $c_1>0$, threshold dropped. Parts 1 and 2 are stated for WALK, so they hold for any $c_1>0$, as proved.
- "In particular" is correct: a positive answer to S46621 gives WALK$(A_1,c_1)$ with $c_1<\frac1{32\log_215}$, so $4c_1<\frac1{8\log_215}$; pick $c$ strictly between and part 1 gives the inequality of S42226 with constants $(A,c)$, $0<c<\frac1{8\log_215}$. So `assumes: [S46621]`, `concludes: [S42226]` are right.
- The Statement is not yet sealed (no `statement_sha`), so the optional wording changes below can still be made.
- Header: `kind: theorem` with `assumes`/`concludes` matches the reduction convention (as S42227). `uses` covers S0001, S41400, S46620, S42227; S46060 enters only through the definition in S46621.

### Required fixes

No mathematical fix is required. One bookkeeping fix:
1. The `proofs` pointer `attacks/auto-S42226-walk-reduction/README.md#01-agent-walks` does not resolve: README.md has no anchor `01-agent-walks` and does not contain the proof (it is in `README.md#01-agent-walks`, section "Proof of Theorem A"). Either point to `attacks/auto-S42226-walk-reduction/README.md#01-agent-walks` or add the anchor and the proof to README.md (as in `attacks/auto-S42226-sre-quasipoly-wte/README.md`) before the card is built.

### Optional remarks

1. Statement: spell out the quantifiers of WALK ("for every $m\ge1$, every rotation walk of length $L\ge2$ on $m$ qubits, and every unit $f$ in its span") rather than "the inequality of S46621", so the card reads on its own.
2. Statement, "In particular": add the reason, $4c_1<\frac1{8\log_215}$ iff $c_1<\frac1{32\log_215}$.
3. Part 2: "where the right side is defined" means $\lambda k\ge\log_2(13A)$; S42227(1) states it for $>$, and equality is trivial. Writing $\lambda k>\log_2(13A)$ would match S42227 exactly.
4. Part 1 "Hence": $A\ge1$ can be assumed (needed for $\chi(f)=1$ and for S42227's hypothesis $A_0\ge1$); a word in the proof would close this.
5. Description, frame route: say "through S44140(1)" before "only if", since other arguments on frames are not excluded.

Verdict: Correct

# 04-referee-s46623

## 04-referee-S46623

Referee of card S46623 (commuting rotation walks are lists of full-support stabilizer phases; normal form, distances, converse embedding). Proof in `README.md#01-agent-walks`: Setting and lemma (R), Proof of Theorem B, Lemma S, Item 3, Remark B4.

Fresh-context referee, 2026-12-07. Read: the card, the proof file (Setting, lemma (R), Theorem B, Lemma S, Item 3, Remark B4), and the cards S46060, S41400, S46620, S4580, S4547, S44940, S40641, S42820. No other file was edited.

### (a) Step-by-step check

#### (a1) Splitting off $T$ and the Clifford to $\eta$

- After lazy steps are dropped, $A=\mathrm{span}\{p_t\}$ is isotropic and $T=\{h\in S_{\psi_0}:[h,P_t]=0\ \forall t\}$ has $L_T=L_{\psi_0}\cap A^\perp$ (the map $S_{\psi_0}\to L_{\psi_0}$ is a bijection since $-I\notin S_{\psi_0}$, and commutation depends only on vectors). Correct.
- $h\in T$ fixes every $\psi_t$: $hR_{P_t}\psi_t=R_{P_t}h\psi_t=R_{P_t}\psi_t$. Correct.
- $\dim L_T\ge m-\dim A$ because $A^\perp$ has codimension $\dim A$; so $r=m-\dim L_T\le\dim A\le L-1$. Correct.
- $T$ is a signed stabilizer group with $m-r$ independent generators, so a Clifford maps it to the signed group $\{I\otimes Z^w\}$ of $\eta=|0^{m-r}\rangle$. $\psi_0$ lies in the code of $T$, which goes to $\mathbb C^{2^r}\otimes\eta$, so $U\psi_0=\bar\psi_0\otimes\eta$. Correct.
- A Hermitian Pauli commuting with $T$ goes to $\bar P\otimes h$ with $h$ a phase times a $Z$-string; the phase is moved into $\bar P$ so that $\bar P$ is Hermitian and $h\eta=\eta$. Then $(I-i\bar P\otimes h)(\bar\psi\otimes\eta)/\sqrt2=(R_{\bar P}\bar\psi)\otimes\eta$. Correct; the proof's "acts on $\eta$ by a sign" is the same statement.
- Laziness is preserved both ways: $L_{\psi_t}=U^{-1}(L_{\bar\psi_t}\oplus L_\eta)$ and $Up_t=(\bar p_t,h_t)$ with $h_t\in L_\eta$, so $p_t\in L_{\psi_t}$ iff $\bar p_t\in L_{\bar\psi_t}$.

#### (a2) The step span is a Lagrangian transversal to $\bar L_0$

- If $\bar s\in\bar S_{\bar\psi_0}$ commutes with all $\bar P_t$, its preimage $s=U^\dagger(\bar s\otimes h)U\in S_{\psi_0}$ commutes with all $P_t$ ($h$ and $h_t$ are both $Z$-strings), so $s\in T$, so $\bar s\otimes h=I\otimes h'$ and $\bar s=I$. Hence $\bar L_0\cap\bar A^\perp=0$, so $r=\dim\bar L_0\le 2r-\dim\bar A^\perp=\dim\bar A$. With $\bar A$ isotropic, $\dim\bar A=r$, and $\bar L_0\cap\bar A\subseteq\bar L_0\cap\bar A^\perp=0$. Correct.
- The $\bar p_t$ can be dependent and can repeat: $r=\dim\bar A$, and the number of steps $L-1$ can exceed $r$ (this is the loop rank $\delta=L-1-r$ of S46624). Repeats are non-lazy: by (R), after $R_P\psi$ with $p\notin L_\psi$ the new Lagrangian is $L_T+\langle p+g\rangle$, and $p$ lies in it only if $p\in L_T$ or $g\in L_T$, both false. So $R_P^2=-iP$ is two non-lazy steps with $a_t=a_{t+1}$. Nothing in the proof needs independence; only the span is used. $r\le L-1$ is right, with equality iff the $a_u$ are independent (the walk is a geodesic, by item 2).
- Lazy steps: in the normal form a step $\pm Z^a$ is lazy iff $(a,0)\in\{(M_tx,x)\}$ iff $a=0$. So "non-lazy" and "$a_u\ne0$" agree, as the proof says.
- Transitivity: a basis of $\bar A$ and its dual basis in $\bar L_0$ (the pairing is nondegenerate on both sides since both are Lagrangian and transversal) form a symplectic basis; every symplectic map lifts to a Clifford $V$. Then $L_{V\bar\psi_0}=\{(0,x)\}$, so $V\bar\psi_0=e^{i\theta}Z^b|+^r\rangle$, and $V\bar P_tV^\dagger$ is Hermitian with vector $(a_t,0)$, i.e. $\epsilon_tZ^{a_t}$. Correct.
- $Z^b$ commutes with all steps and is absorbed into the Clifford ($U\mapsto (Z^bV\otimes I)U$). Correct; the text says "factors out", which amounts to the same.

#### (a3) The rotation formula

$R_{\epsilon Z^a}|y\rangle=\frac{1-i\epsilon(-1)^{a\cdot y}}{\sqrt2}|y\rangle$. For $[a\cdot y]=0$ this is $e^{-i\epsilon\pi/4}$; for $[a\cdot y]=1$ it is $e^{i\epsilon\pi/4}=e^{-i\epsilon\pi/4}e^{i\epsilon\pi/2}=e^{-i\epsilon\pi/4}i^{\epsilon}$. So $R_{\epsilon Z^a}|y\rangle=e^{-i\epsilon\pi/4}i^{\epsilon[a\cdot y]}|y\rangle$, and $g_t(y)=2^{-r/2}i^{N_t(y)}$ with $\omega_t=e^{i\theta}\prod_{u<t}e^{-i\epsilon_u\pi/4}$. Correct.

#### (a4) Distances and the geodesic criterion

- With $(z,x)\cdot(z',x')=z\cdot x'+z'\cdot x$, the step vector $(a,0)$ pairs with $(Mx,x)$ to $a\cdot x$. By (R)(2) the new Lagrangian is $L_T+\langle p+g\rangle$ with $L_T=\{(Mx,x):a\cdot x=0\}$; the set $\{((M+aa^T)x,x)\}$ is an $r$-dimensional subspace containing $L_T$ and $(Mg_x+a,g_x)$, so it is the new Lagrangian. Correct, and valid from any full-support start, not only $|+^r\rangle$ (used in item 3).
- $L_s\cap L_t=\{(M_sx,x):(M_t-M_s)x=0\}$, so $d(g_s,g_t)=r-\dim\ker(M_t-M_s)=\mathrm{rank}(M_t-M_s)$. The ancilla adds $L_\eta$ to both Lagrangians, so $d(\psi_s,\psi_t)=d(g_s,g_t)$. Correct.
- $M_t-M_s=BB^T$. Independent columns: $BB^Tx=0\Rightarrow B^Tx\in\ker B=0$, so the rank is $\mathrm{rank}B^T=t-s$. Dependent: $\mathrm{rank}BB^T\le\mathrm{rank}B<t-s$. Correct, with "geodesic" meaning $d(\psi_s,\psi_t)=t-s$ (each step has $d=1$ by (R), so $t-s$ is the maximum by the triangle inequality). See (b) on the definition.

#### (a5) Lemma S

- Case $v^TMv=1$, $a=Mv$: $a^Tv=v^TM^Tv=1$, $(M-aa^T)v=0$; $\ker M\subseteq\ker(M-aa^T)$ since $a^Tx=v^TMx=0$ for $x\in\ker M$; $v\notin\ker M$ since $Mv=a\ne0$. A rank-one update changes the rank by at most one, so the rank is exactly $\rho-1$. Correct (the text's "range does not grow" is a second valid reason).
- Alternating case: $a=Mw\ne0$; $M'=M+aa^T$ has range in $\mathrm{range}\,M$, so rank $\rho'\le\rho$; its diagonal is $a\ne0$, so it is non-alternating (and nonzero). Case 1 on $M'$ gives $M'-bb^T$ of rank $\rho'-1\le\rho-1$; so $N(M)\le2+N(M'-bb^T)\le2+2(\rho-1)=2\rho$ by induction on $\rho$. Correct. The choice of $v$ with $a\cdot v=1$ is not needed (diagonal of $aa^T$ is $a$). All summands are nonzero vectors.
- Side note: the parenthetical $\rho+1$ is right (non-alternating rank $\rho$ is congruent to $I_\rho\oplus0$, giving $\rho$ terms; alternating needs one more).

#### (a6) Converse length $1+(k-1)(2r+2)$

- Full-support $\phi_i$ has $L_{\phi_i}=\{(M_ix,x)\}$, $M_i$ symmetric. Lemma S writes $M_{i+1}-M_i$ (rank $\le r$) as at most $2r$ terms $a_ua_u^T$, $a_u\ne0$; by (a4), applied from $\phi_i$ itself (not from $|+^r\rangle$), the steps $R_{Z^{a_u}}$ reach $\phi''$ with $L_{\phi''}=L_{\phi_{i+1}}$.
- $\{(c,0)\}$ is a complement of $L_{\phi_{i+1}}$, and $x\mapsto c\cdot x$ runs over all characters of $L_{\phi_{i+1}}\cong\mathbb F_2^r$, so some $Z^c\phi''$ is a phase multiple of $\phi_{i+1}$. $R_{Z^c}^2=\frac{(I-iZ^c)^2}2=\frac{I-2iZ^c-I}2=-iZ^c$. Correct.
- Per transition at most $2r+2$ new states; continuing from a phase multiple yields phase multiples (linearity of $R_P$); the walk starts at $\phi_1$ exactly. All steps are $Z$-type, so commuting. $L\le1+(k-1)(2r+2)$. Correct.

#### (a7) Remark B4

- $U\phi$ is full-support iff $L_\phi\cap\Lambda=0$ with $\Lambda=U^{-1}\{(z,0)\}$ Lagrangian. Correct.
- Lagrangians: $|0\rangle\to\langle(1,0)\rangle$, $|+\rangle\to\langle(0,1)\rangle$, $|{+i}\rangle\to\langle(1,1)\rangle$, each $\oplus Z_a$. The key point is that the set union $\bigcup_\ell(\ell\oplus Z_a)$ equals the subspace $\mathbb F_2^2\oplus Z_a$, because $\mathbb F_2^2$ is the union of its three lines. Then $\Lambda\cap(\mathbb F_2^2\oplus Z_a)=\bigcup_\ell\Lambda\cap(\ell\oplus Z_a)=0$, while $(a+1)+(a+2)>2a+2$. Correct.
- What B4 proves is exactly Statement part 4 (full support on all $1+a$ qubits). The class of Theorem B allows a factor $\eta$: $U\phi_i\propto g_i\otimes\eta$ with $g_i$ full-support on $r<1+a$ qubits. B4 does not literally cover that, but the same argument does: put $\Lambda'=U^{-1}(Z_r\oplus L_\eta)$; then $\Lambda'\cap L_i=K:=U^{-1}(0\oplus L_\eta)$ for all $i$, $K\subseteq\bigcap_iL_i=0\oplus Z_a$, so $\mathbb F_2^2\oplus Z_a\subseteq K^\perp$ and $\Lambda'\subseteq K^\perp$, and $\Lambda'\cap(\mathbb F_2^2\oplus Z_a)=K$. Dimensions: $(a+1)+(a+2)-\dim K>2(1+a)-\dim K=\dim K^\perp$. Contradiction. So $|0\rangle,|+\rangle,|{+i}\rangle$ (with any ancilla $|0^a\rangle$) never lie on a commuting walk. Without ancilla ($m=1$) part 4 with $a=0$ already suffices: $r=1$ is forced and $\eta$ is trivial. So the Description's "strict subclass" is correct; the ancilla version needs the extra line above (optional fix O1).

### (b) Statement versus proof

- Part 1 matches Theorem B(1). The card's hypothesis "no lazy steps" is the clean form of the proof's "lazy steps are dropped": with it, the walk has $L-1$ steps, $a_0,\dots,a_{L-2}$ are indexed by all of them, and $r\le L-1$ refers to the actual length. The hypothesis is harmless but not needed: a lazy step with $P_t\psi_t=\lambda\psi_t$ multiplies by $e^{-i\lambda\pi/4}$, which is the formula with $a_u=0$, $\epsilon_u=\lambda$. "Nonzero $a_u$" is equivalent to non-laziness (a2), so it is correctly stated and correctly tied to the hypothesis. Laziness defined as "$P_t$ fixes $\psi_t$ up to sign" is the same as $p_t\in L_{\psi_t}$ (Hermitian Paulis have eigenvalues $\pm1$).
- The Clifford in Part 1 is the composite $(Z^bV\otimes I)U$ of the proof; $\eta=|0^{m-r}\rangle$ in the proof, a general stabilizer state in the card. Consistent.
- $\Psi_2$ is defined in S41400 on unit vectors. The identity in Part 1 is between vectors of equal norm (the map is unitary and $\eta$ is a unit vector), so it holds after normalisation; it also holds for the homogeneous extension, by multiplicativity of Pauli expectations on $g\otimes\eta$. Fine, but "for all coefficients $c_t$" should say "with $\sum_tc_t\psi_t\ne0$" or "after normalisation" (optional O2).
- Part 2 matches. "Geodesic" is not defined in the card; the proof uses $d(\psi_s,\psi_t)=t-s$, which is the notion of S46060(1). In the normal form S46060(1)'s criterion ("no nonempty $S$ with $\sum_{u\in S}p_u\in L_s$") reads $\sum_{u\in S}a_u\ne0$ for all $S\ne\emptyset$, i.e. independence: a consistent cross-check (optional O3).
- Part 3 matches Lemma S and Item 3. The walk starts at $\phi_1$ exactly and passes through phase multiples of the others, as in S46620(3). Degenerate case: if $\phi_{i+1}\propto\phi_i$, the transition adds no state and the two list entries sit at the same walk index; "sublist" then needs repeated indices allowed, or four steps $R_{Z^c}^4=-I$ (still within $2r+2$ for $r\ge1$). Same convention as S46620; optional O4.
- Part 4 matches Remark B4 exactly. The Description's "strict subclass" follows from Part 4 with $a=0$ (on $m=1$ qubit three distinct states force $r=1$ and trivial $\eta$). The ancilla version needs the $K$-argument of (a7) (optional O1).

### (c) Cited cards

- S46060: defines rotation walks ($\psi_0$ unit stabilizer state, $\psi_{t+1}=R_{P_t}\psi_t$, signed Paulis, $R_P=(I-iP)/\sqrt2$) exactly as used, and S46060(1) gives the geodesic notion. Correct citation.
- S41400: item (1) gives Clifford invariance, multiplicativity, and $\Psi_q=1$ on stabilizer states, which is all Part 1 uses. Correct.
- S46620: its Statement fixes $d$, $R_P$ and "commuting"; lemma (R) appears in its Description and is proved in the same proof file. Part 3 of S46623 does not use S46620 at all. Correct as a definitional citation.
- S4580: asks for $\tau(V)\le2^{O(s^c)}$ on spans of $s$ full-support phases. The card only says the commuting case lives in "the setting of S4580" (same objects, different functional: $\Psi_2$ rather than $\tau$). Accurate.
- S40641, S42820: the chain $\psi_k=\prod_{j\le k}i^{\ell_j}$ is $g_k$ with $\epsilon_u=+1$, $a_u=\ell_u$, so $(\psi_k)$ is a commuting walk with steps $R_{Z^{\ell_k}}$ from $|+^n\rangle$ (up to the phases $\omega_t$ and normalisation). S42820's window matrix $A=\sum\ell\ell^T$ and overlap modulus $2^{-\mathrm{rk}A/2}$ agree with Part 2. One nuance: the $\ell_j$ need not span $\mathbb F_2^n$ (for $L<n$ they cannot), so the normal form proper is reached after a CNOT-type Clifford onto $\mathrm{span}\{\ell_j\}$, with $r=\dim\mathrm{span}\{\ell_j\}$ (optional O5).
- S0001: the definition card; harmless.

### (d) Novelty

Checked: S46060, S4547, S44940, S4580 and its attempt lines, S40641, S42820.
- S4547 defines $\tau$ and has no normal form. S4580 is a question. S46060 treats general walks through syndromes and has no Clifford normal form; its item 1 contains the geodesic criterion of Part 2 in another form.
- S44940 (Description, refereed Lemma 1) already has the dictionary "phase of class $B$ = full-support stabilizer state with Lagrangian a graph of a symmetric matrix" and the distance $\mathrm{rank}(B+B')$. So the distance formula for two full-support states is not new; what is new is $M_t=\sum_{u<t}a_ua_u^T$ along a commuting walk.
- S42820 computes the same window ranks for the specific chain of S40641.
- New as a card: the reduction of every commuting walk to a full-support list ($T$ split off, transversal Lagrangian), the converse embedding with length $1+(k-1)(2r+2)$, Lemma S, and strictness. The full-support/graph-state dictionary and the minimal number of terms in $M=\sum aa^T$ over $\mathbb F_2$ ($\rho$ or $\rho+1$, from the classification of symmetric bilinear forms in characteristic $2$) are classical; Lemma S's $2\rho$ is a weaker self-contained version.
- Limitation: without a search tool I could only check the named cards and their neighbours, not every card tagged full-support.

### Required fixes

None. Every step was re-derived and holds; the Statement matches the proof, with the hypotheses it needs.

### Optional remarks

- O1. Extend Part 4 (or the Description) to the form that matches the normal form, with a factor $\eta$: no Clifford $U$ on $1+a$ qubits has $U(\phi\otimes|0^a\rangle)\propto g_\phi\otimes\eta$ with $g_\phi$ full-support on $r$ qubits for $\phi\in\{|0\rangle,|+\rangle,|{+i}\rangle\}$. Proof in (a7): $K=U^{-1}(0\oplus L_\eta)$, $\Lambda'=U^{-1}(Z_r\oplus L_\eta)$, and $\dim\Lambda'+\dim(\mathbb F_2^2\oplus Z_a)-\dim K>\dim K^\perp$. This is what "even with ancillas" in the proof file needs.
- O2. Part 1: "for all coefficients $c_t$ not all giving $0$, after normalisation" (S41400 defines $\Psi_q$ on unit vectors).
- O3. Part 2: define geodesic as $d(\psi_s,\psi_t)=t-s$, and note it is the case of S46060(1).
- O4. Part 3: mention the convention for repeated states (as in S46620(3)).
- O5. Description: the S40641 chain is a commuting walk; its normal form uses $r=\dim\mathrm{span}\{\ell_j\}$ after a CNOT-type Clifford. Add S44940 to `related` (same dictionary and distance formula).
- O6. Description, Part 4: "three Lagrangians whose union spans dimension $a+2$" should read "whose set union is a subspace of dimension $a+2$" (that is the point: $\mathbb F_2^2$ is the union of its three lines; spanning alone would not suffice).
- O7. Lemma S, alternating case: the vector $v$ with $a\cdot v=1$ is not needed; the diagonal of $M+aa^T$ is $a\ne0$. The bound $\rho+1$ is classical and would give length $1+(k-1)(r+3)$.
- O8. The proof pointer `README.md#01-agent-walks` has no heading of that name in the README yet; the note is `README.md#01-agent-walks`. Follow the run's convention when merging.

Verdict: Correct

# 05-referee-s46624

## 05-referee-S46624

Fresh-context referee of card S46624 (loop formula). Proof checked: `README.md#01-agent-walks`, "Proof of Theorem C", "Addendum C1", "Addendum C2", "Proof of Corollary D". Theorem B (S46623(1)) is assumed, as instructed: the $a_u$ are nonzero and span $\mathbb F_2^r$, $g_t(y)=2^{-r/2}i^{N_t(y)}$, lazy steps dropped. Cards read: S46623, S46060, S44140, S44100, S41400, and S45420 for novelty.

### (a) The lift and the entry formula

**Code.** $Y(y)=(a_u\cdot y)_u$ is injective because the $a_u$ span $\mathbb F_2^r$, so $C=Y(\mathbb F_2^r)$ has dimension $r$ and codimension $\delta=L-1-r$. And $h\in C^\perp$ iff $(\sum_uh_ua_u)\cdot y=0$ for all $y$, iff $\sum_uh_ua_u=0$. So $C^\perp$ is the loop space, of dimension $\delta$. Correct.

**Clifford.** An invertible $\hat Y$ extending $Y$ (via any complement of $C$) permutes basis states linearly, so $U_{\hat Y}$ is a CNOT circuit. And $U_{\hat Y}(g\otimes|0^\delta\rangle)=\sum_yg(y)|Yy\rangle$. Correct.

**Staircase.** $\sigma_t(w)=2^{-(L-1)/2}\prod_{u<t}\nu_u^{w_u}$. At $w=Yy$ this is $2^{-(L-1)/2}\prod_{u<t}i^{\epsilon_u[a_u\cdot y]}=2^{-(L-1)/2}i^{N_t(y)}$. So $\Pi_C\sigma_t=2^{-(L-1)/2}\sum_yi^{N_t(y)}|Yy\rangle$, and the ratio of normalisations $2^{-r/2}/2^{-(L-1)/2}=2^{\delta/2}$ gives $\tilde g_t=2^{\delta/2}\Pi_C\sigma_t$. Correct.

**Projector.** $\langle w|2^{-\delta}\sum_{h\in C^\perp}Z^h|w\rangle=2^{-\delta}\sum_{h\in C^\perp}(-1)^{h\cdot w}=\mathbf 1[w\in(C^\perp)^\perp=C]$, and the operator is diagonal. Correct. Then $G_{st}=\langle\tilde g_s|\tilde g_t\rangle=2^\delta\langle\sigma_s|\Pi_C|\sigma_t\rangle=\sum_{h\in C^\perp}\langle\sigma_s|Z^h|\sigma_t\rangle$, by unitarity of $U_{\hat Y}$ and $\Pi_C^2=\Pi_C$. Correct.

**Entries, $s\le t$.** Qubit $u$ carries $|\nu_u\rangle$ in $\sigma_s$ iff $u<s$, and in $\sigma_t$ iff $u<t$.
- $u<s$: $\langle\nu|Z^h|\nu\rangle=\frac{1+(-1)^h|\nu|^2}2=\mathbf 1[h=0]$.
- $u\ge t$: $\langle+|Z^h|+\rangle=\mathbf 1[h=0]$.
- $s\le u<t$: $\langle+|Z^h|\nu\rangle=\frac{1+(-1)^h\nu}2$, of modulus $|1\pm i|/2=2^{-1/2}$.

So the $h$-term is $\mathbf 1[\mathrm{supp}\,h\subseteq[s,t)]\prod_{u\in[s,t)}\frac{1+(-1)^{h_u}\nu_u}2$.
- $h=0$ gives $\prod_{[s,t)}\beta_u=K_{st}$.
- For a loop $h\ne0$, $\mathrm{supp}\,h\subseteq[s,t)$ iff $s\le\ell_h$ and $t\ge\rho_h$. The product then splits over $[s,\ell_h)$, $[\ell_h,\rho_h)$ and $[\rho_h,t)$ as $p_{\ell_h}(s)\gamma_hq_{\rho_h}(t)$.

Since $\ell_h<\rho_h$, these terms live strictly above the diagonal. For $s>t$, Hermitian symmetry gives $E_h^*$, also strictly below the diagonal. The diagonal is $1=K_{ss}$. The formula of part 1 is correct.

**Sizes.** $|\gamma_h|=2^{-(\rho_h-\ell_h)/2}$. $\|p_\ell\|^2=\sum_{j=0}^{\ell}2^{-j}<2$ and $\|q_\rho\|^2=\sum_{j=0}^{L-1-\rho}2^{-j}<2$. Correct.

**KMS.** $\beta_u=\frac{1+i^{\epsilon_u}}2=2^{-1/2}e^{i\epsilon_u\pi/4}$. So for $s\le t$, $K_{st}=e^{i(\theta_t-\theta_s)}2^{-(t-s)/2}$ with $\theta_t=\frac\pi4\sum_{u<t}\epsilon_u$, and the same formula holds for $s>t$ by conjugation. Hence $K=D^*\,\mathrm{KMS}(2^{-1/2})\,D$ with $D=\mathrm{diag}(e^{i\theta_t})$. Correct.

**Spectrum.** S46060 applies to the staircase walk: the steps $\pm Z_u$ are independent, so every segment is geodesic. Its item 2 holds with every $\tau\ge L$, where the far part is empty and $\varepsilon=(4+2\sqrt2)2^{-(\tau+1)/2}\to0$. That gives the closed interval $[3-2\sqrt2,3+2\sqrt2]$.

I also checked this directly. $\mathrm{KMS}(\rho)^{-1}=\frac1{1-\rho^2}\,\mathrm{tridiag}(-\rho,1+\rho^2,-\rho)$, with corner entries $1$. By Gershgorin its eigenvalues lie in $[\frac{1-\rho}{1+\rho},\frac{1+\rho}{1-\rho}]$; the corner discs $[\frac1{1+\rho},\frac1{1-\rho}]$ lie inside. This interval is closed under $x\mapsto1/x$, and at $\rho=2^{-1/2}$ it is $[(\sqrt2-1)^2,(\sqrt2+1)^2]=[3-2\sqrt2,3+2\sqrt2]$. Correct.

The sentence "K is exactly the Gram matrix of the staircase list $(\sigma_t)$, a geodesic walk" is right with one caveat: the $\sigma_t$ are walk states only up to the phases $e^{-i\theta_t}$. The walk itself has Gram matrix exactly KMS, and $(\sigma_t)$ has Gram matrix $K$. This is harmless.

### (b) Addendum C1

**Grouping.** Every loop has exactly one window, so $\sum_{h\ne0}(E_h+E_h^*)=\sum_{(\ell,\rho)}B_{\ell\rho}$ with $B_{\ell\rho}=\Gamma_{\ell\rho}p_\ell q_\rho^T+\overline{\Gamma_{\ell\rho}}\,\bar q_\rho p_\ell^*$. Here $(\gamma p q^T)^*=\bar\gamma\,\bar q\,p^*$. Windows with $\Gamma_{\ell\rho}=0$ contribute $0$. Correct.

**One negative eigenvalue.** $B_{\ell\rho}$ is Hermitian, and its range lies in $\mathrm{span}\{p_\ell,\bar q_\rho\}$, so its rank is at most $2$. Its diagonal is zero, since $p_\ell$ is supported on $[0,\ell]$ and $q_\rho$ on $[\rho,L)$ with $\rho>\ell$. So the trace is zero. Its nonzero eigenvalues $\lambda_1,\lambda_2$ therefore satisfy $\lambda_1+\lambda_2=0$, and at most one is negative. Correct.

**Weyl step.**
- Subadditivity of the negative inertia, $n_-(A+B)\le n_-(A)+n_-(B)$ (Courant-Fischer), gives $n_-(B)\le J$ for $B=\sum B_{\ell\rho}$. So $\lambda_{J+1}(B)\ge0$ in increasing order.
- Weyl in the form $\lambda_{i+j-1}(K+B)\ge\lambda_i(K)+\lambda_j(B)$, at $i=1$ and $j=J+1$, gives $\lambda_{J+1}(G)\ge\lambda_{\min}(K)\ge3-2\sqrt2$.
- If $J\ge L$ the claim is empty.

Correct.

**Bound on $J$.** Distinct windows come from distinct nonzero loops, so $J\le|C^\perp|-1=2^\delta-1$. A window is a pair $0\le\ell<\rho\le L-1$, so $J\le\binom L2$. Since loops have weight at least $2$ (the $a_u$ are nonzero), in fact $\rho\ge\ell+2$ and $J\le\binom{L-1}2$. The stated bound is correct and slightly loose.

### (c) Addendum C2

**Frame operator.** With $V:c\mapsto\sum_tc_tg_t$ we have $V^*V=G$, and $\Phi=VV^*=\sum_t|g_t\rangle\langle g_t|$.
- If $Gc=\mu c$, then $\Phi Vc=VGc=\mu Vc$.
- For orthonormal eigenvectors $c,c'$, $\langle Vc|Vc'\rangle=\mu'\langle c|c'\rangle$. So $V$ maps an orthonormal eigenbasis to an orthogonal family, $\|Vc\|^2=\mu$, and the kernel eigenvectors map to $0$.
- Hence $\Phi$ acts as $\mu$ on $Vc$. $V_{\rm good}$ is the span of the $Vc$ with $\mu\ge\lambda_0$, and $\Phi\ge\lambda_0$ on $V_{\rm good}$.
- For $f$ in the span, write $f=P_{V_{\rm good}}f+f'$ with $f'$ in the span of the other images. Then $\langle f|\Phi|f\rangle\ge\lambda_0\|P_{V_{\rm good}}f\|^2\ge\lambda_0\eta$, and the left side is $\sum_t|\langle g_t|f\rangle|^2$.

Correct.

**Constant.** S44140(1), with the $L$ stabilizer states $g_t$ (full-support stabilizer states on $r$ qubits, by S46623(1)) and $f$ a unit vector, gives $\Psi_2(f)\ge(\lambda_0\eta)^4/(LS^2)$ with $S=\sum_{s,t}|G_{st}|^2$. Since $|G_{st}|\le1$, $S\le L^2$. So $\Psi_2(f)\ge\lambda_0^4\eta^4L^{-5}$, exactly as stated, with $\lambda_0=3-2\sqrt2$. Correct.

(The bound $S\le L^2$ is crude; $S=\|G\|_F^2$ could be estimated from the loop formula for a better power of $L$. This is not needed for the card.)

### (d) Corollary D

**Lift of $f$.** For $f=\sum_tc_tg_t$ we have $\tilde f=U_{\hat Y}(f\otimes|0^\delta\rangle)=\sum_tc_t2^{\delta/2}\Pi_C\sigma_t=2^{-\delta/2}\sum_{h\in C^\perp}\sum_tc_tZ^h\sigma_t$. Each $Z^h\sigma_t$ is a product of single-qubit stabilizer states ($Z|\nu\rangle=|-\nu\rangle$, $Z|+\rangle=|-\rangle$). So $\tilde f$ lies in the span of $k\le2^\delta L$ product stabilizer states on $L-1$ qubits. Correct.

**Frame.**
- S44100 with $b=1$ gives a list $U$ of unit product stabilizer states with span containing those states, Gram eigenvalues in $(\frac12,\frac32)$, and $\log_2|U|\le24\log_2(2k)\log_2(6k\log_2(2k))$.
- Check: $c_1=2^2+2=6$; $M_1(k)\le\lceil48X\rceil$ with $X=\log_2(2k)\log_2(6k\log_2(2k))$; $\log_2|U|\le M_1/2-1<24X$.
- $K_1$ is increasing in $k$, so $|U|\le K_1(2^\delta L)$, and $K_1$ as defined in the card matches S44100. Correct.

**Frame-Renyi.** The Gram eigenvalues exceed $\frac12$, so the frame operator of $U$ is at least $\frac12$ on $\mathrm{span}\,U\ni\tilde f$, which gives $\sum_u|\langle u|\tilde f\rangle|^2\ge\frac12$. And $\|G(U)\|_F^2=\sum\lambda_i^2\le\frac94|U|$. S44140(1) then gives $\Psi_2(\tilde f)\ge\frac{2^{-4}}{|U|\cdot\frac{81}{16}|U|^2}=\frac1{81}|U|^{-3}$. Correct.

**Transfer.** $\Psi_2(f)=\Psi_2(\tilde f)$ by Clifford invariance, multiplicativity and $\Psi_2(|0^\delta\rangle)=1$ (S41400(1)). The asymptotics $\log_2K_1(k)^3=72\log_2^2k(1+o(1))$ with $\log_2k=\delta+\log_2L$ are right.

**Floor.** $f$ is a unit vector on $r$ qubits, so $\Psi_2(f)=2^{-r}\sum_P|\langle f|P|f\rangle|^4\ge2^{-r}$ from $P=I$ alone. This is S41400(3) for the trivial code, with $D=2^r$. Correct.

### (e) Statement versus proof; novelty

**Match.** Each part of the Statement is proved, with the same constants.
- Part 1 is Theorem C: the formula, $|\gamma_h|$, $\|p_\ell\|^2$, $\|q_\rho\|^2$, KMS up to a diagonal unitary, and the spectrum.
- Part 2 is C1.
- Part 3 is C2, with the constant $(3-2\sqrt2)^4\eta^4L^{-5}$.
- Part 4 is Corollary D, with the constant $\frac1{81}$, $K_1$ exactly as in S44100 for $b=1$, and the floor $2^{-r}$.

**Conventions.** $L$ is the length after dropping lazy steps, as in S46623(1), which assumes no lazy steps. The span in parts 3 and 4 is that of the $g_t$ on $r$ qubits, which S46623(1) identifies with the walk span up to the phases $\omega_t$. The Description's claims check out:
- for $\delta=0$, part 3 gives $\lambda_0^4L^{-5}$, since then $J=0$ and $\eta=1$;
- part 4 has constant about $72$, quasi-polynomial for $\delta=O(\log L)$.

`uses` lists every card the proof uses.

**Novelty.**
- *Against S46060.* That card proves exact KMS entries only on geodesic segments, and approximate spectral bounds when far pairs are separated. It gives nothing exact for non-geodesic walks. The exact decomposition "KMS plus one trace-free rank-two term per loop window", and the count of at most $J$ eigenvalues below $3-2\sqrt2$, are new.
- *Against S44140.* S44140 is only a tool here (parts 3 and 4).
- *Part 4 and S45420(3).* Part 4 is, in substance, a special case of S45420(3) combined with S44140(1). The states $\tilde g_t\propto\Pi_C\sigma_t$ are within Lagrangian distance $\delta$ of the geodesic chain $\{L_{\sigma_t}\}$: their groups contain $Z^h$ for $h\in C^\perp$ and a subgroup of $S_{\sigma_t}$ of index at most $2^\delta$. S45420(3) with $k=L$ and $d=\delta$ gives $\log_2|U|\le24(\delta+\log_2(2L))\log_2(6\cdot2^\delta L(\delta+\log_2(2L)))$, which is exactly $\log_2K_1(2^\delta L)$. The lift gives a short direct proof, but the bound is not new. The card does not claim it is, so this is a remark, not a fix.

### Required fixes

None. Every step of (a)-(d) checks, and every constant was recomputed.

### Optional remarks

1. Add S45420 to `related`, and note in the Description that part 4 equals S45420(3) plus S44140(1) applied to the lift, with the same frame size.
2. In the Statement, "nonzero $h$ ... forming a space $C^\perp$" should read "the space $C^\perp$ of $h$ with $\sum_uh_ua_u=0$; its nonzero elements are the loops". This is wording only; the Statement is immutable, and nothing changes mathematically.
3. In C1, $\rho_h\ge\ell_h+2$ because loops have weight at least $2$, so $J\le\binom{L-1}2$. The stated $\binom L2$ is correct but loose.
4. In the proof file, add the one-line KMS spectral check. $\mathrm{KMS}(\rho)^{-1}$ is tridiagonal, and Gershgorin gives $[\frac{1-\rho}{1+\rho},\frac{1+\rho}{1-\rho}]$. Alternatively, say that S46060(2) is applied to the staircase walk with $\tau\ge L$ and $\varepsilon\to0$. Also note that $(\sigma_t)$ is the staircase walk only up to the phases $e^{-i\theta_t}$.
5. The Results section of the proof file cites S46580 (PR 195, not on this branch) for the code floor. The proof and the card use S41400(3), which suffices. Drop the S46580 citation or mark it "also".
6. The pointer `README.md#01-agent-walks` follows the repository convention. The proof itself is in `README.md#01-agent-walks` in the same directory.

Verdict: Correct
