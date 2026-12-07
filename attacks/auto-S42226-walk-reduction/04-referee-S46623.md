# 04-referee-S46623

Referee of card S46623 (commuting rotation walks are lists of full-support stabilizer phases; normal form, distances, converse embedding). Proof in `01-agent-walks.md`: Setting and lemma (R), Proof of Theorem B, Lemma S, Item 3, Remark B4.

Fresh-context referee, 2026-12-07. Read: the card, the proof file (Setting, lemma (R), Theorem B, Lemma S, Item 3, Remark B4), and the cards S46060, S41400, S46620, S4580, S4547, S44940, S40641, S42820. No other file was edited.

## (a) Step-by-step check

### (a1) Splitting off $T$ and the Clifford to $\eta$

- After lazy steps are dropped, $A=\mathrm{span}\{p_t\}$ is isotropic and $T=\{h\in S_{\psi_0}:[h,P_t]=0\ \forall t\}$ has $L_T=L_{\psi_0}\cap A^\perp$ (the map $S_{\psi_0}\to L_{\psi_0}$ is a bijection since $-I\notin S_{\psi_0}$, and commutation depends only on vectors). Correct.
- $h\in T$ fixes every $\psi_t$: $hR_{P_t}\psi_t=R_{P_t}h\psi_t=R_{P_t}\psi_t$. Correct.
- $\dim L_T\ge m-\dim A$ because $A^\perp$ has codimension $\dim A$; so $r=m-\dim L_T\le\dim A\le L-1$. Correct.
- $T$ is a signed stabilizer group with $m-r$ independent generators, so a Clifford maps it to the signed group $\{I\otimes Z^w\}$ of $\eta=|0^{m-r}\rangle$. $\psi_0$ lies in the code of $T$, which goes to $\mathbb C^{2^r}\otimes\eta$, so $U\psi_0=\bar\psi_0\otimes\eta$. Correct.
- A Hermitian Pauli commuting with $T$ goes to $\bar P\otimes h$ with $h$ a phase times a $Z$-string; the phase is moved into $\bar P$ so that $\bar P$ is Hermitian and $h\eta=\eta$. Then $(I-i\bar P\otimes h)(\bar\psi\otimes\eta)/\sqrt2=(R_{\bar P}\bar\psi)\otimes\eta$. Correct; the proof's "acts on $\eta$ by a sign" is the same statement.
- Laziness is preserved both ways: $L_{\psi_t}=U^{-1}(L_{\bar\psi_t}\oplus L_\eta)$ and $Up_t=(\bar p_t,h_t)$ with $h_t\in L_\eta$, so $p_t\in L_{\psi_t}$ iff $\bar p_t\in L_{\bar\psi_t}$.

### (a2) The step span is a Lagrangian transversal to $\bar L_0$

- If $\bar s\in\bar S_{\bar\psi_0}$ commutes with all $\bar P_t$, its preimage $s=U^\dagger(\bar s\otimes h)U\in S_{\psi_0}$ commutes with all $P_t$ ($h$ and $h_t$ are both $Z$-strings), so $s\in T$, so $\bar s\otimes h=I\otimes h'$ and $\bar s=I$. Hence $\bar L_0\cap\bar A^\perp=0$, so $r=\dim\bar L_0\le 2r-\dim\bar A^\perp=\dim\bar A$. With $\bar A$ isotropic, $\dim\bar A=r$, and $\bar L_0\cap\bar A\subseteq\bar L_0\cap\bar A^\perp=0$. Correct.
- The $\bar p_t$ can be dependent and can repeat: $r=\dim\bar A$, and the number of steps $L-1$ can exceed $r$ (this is the loop rank $\delta=L-1-r$ of S46624). Repeats are non-lazy: by (R), after $R_P\psi$ with $p\notin L_\psi$ the new Lagrangian is $L_T+\langle p+g\rangle$, and $p$ lies in it only if $p\in L_T$ or $g\in L_T$, both false. So $R_P^2=-iP$ is two non-lazy steps with $a_t=a_{t+1}$. Nothing in the proof needs independence; only the span is used. $r\le L-1$ is right, with equality iff the $a_u$ are independent (the walk is a geodesic, by item 2).
- Lazy steps: in the normal form a step $\pm Z^a$ is lazy iff $(a,0)\in\{(M_tx,x)\}$ iff $a=0$. So "non-lazy" and "$a_u\ne0$" agree, as the proof says.
- Transitivity: a basis of $\bar A$ and its dual basis in $\bar L_0$ (the pairing is nondegenerate on both sides since both are Lagrangian and transversal) form a symplectic basis; every symplectic map lifts to a Clifford $V$. Then $L_{V\bar\psi_0}=\{(0,x)\}$, so $V\bar\psi_0=e^{i\theta}Z^b|+^r\rangle$, and $V\bar P_tV^\dagger$ is Hermitian with vector $(a_t,0)$, i.e. $\epsilon_tZ^{a_t}$. Correct.
- $Z^b$ commutes with all steps and is absorbed into the Clifford ($U\mapsto (Z^bV\otimes I)U$). Correct; the text says "factors out", which amounts to the same.

### (a3) The rotation formula

$R_{\epsilon Z^a}|y\rangle=\frac{1-i\epsilon(-1)^{a\cdot y}}{\sqrt2}|y\rangle$. For $[a\cdot y]=0$ this is $e^{-i\epsilon\pi/4}$; for $[a\cdot y]=1$ it is $e^{i\epsilon\pi/4}=e^{-i\epsilon\pi/4}e^{i\epsilon\pi/2}=e^{-i\epsilon\pi/4}i^{\epsilon}$. So $R_{\epsilon Z^a}|y\rangle=e^{-i\epsilon\pi/4}i^{\epsilon[a\cdot y]}|y\rangle$, and $g_t(y)=2^{-r/2}i^{N_t(y)}$ with $\omega_t=e^{i\theta}\prod_{u<t}e^{-i\epsilon_u\pi/4}$. Correct.

### (a4) Distances and the geodesic criterion

- With $(z,x)\cdot(z',x')=z\cdot x'+z'\cdot x$, the step vector $(a,0)$ pairs with $(Mx,x)$ to $a\cdot x$. By (R)(2) the new Lagrangian is $L_T+\langle p+g\rangle$ with $L_T=\{(Mx,x):a\cdot x=0\}$; the set $\{((M+aa^T)x,x)\}$ is an $r$-dimensional subspace containing $L_T$ and $(Mg_x+a,g_x)$, so it is the new Lagrangian. Correct, and valid from any full-support start, not only $|+^r\rangle$ (used in item 3).
- $L_s\cap L_t=\{(M_sx,x):(M_t-M_s)x=0\}$, so $d(g_s,g_t)=r-\dim\ker(M_t-M_s)=\mathrm{rank}(M_t-M_s)$. The ancilla adds $L_\eta$ to both Lagrangians, so $d(\psi_s,\psi_t)=d(g_s,g_t)$. Correct.
- $M_t-M_s=BB^T$. Independent columns: $BB^Tx=0\Rightarrow B^Tx\in\ker B=0$, so the rank is $\mathrm{rank}B^T=t-s$. Dependent: $\mathrm{rank}BB^T\le\mathrm{rank}B<t-s$. Correct, with "geodesic" meaning $d(\psi_s,\psi_t)=t-s$ (each step has $d=1$ by (R), so $t-s$ is the maximum by the triangle inequality). See (b) on the definition.

### (a5) Lemma S

- Case $v^TMv=1$, $a=Mv$: $a^Tv=v^TM^Tv=1$, $(M-aa^T)v=0$; $\ker M\subseteq\ker(M-aa^T)$ since $a^Tx=v^TMx=0$ for $x\in\ker M$; $v\notin\ker M$ since $Mv=a\ne0$. A rank-one update changes the rank by at most one, so the rank is exactly $\rho-1$. Correct (the text's "range does not grow" is a second valid reason).
- Alternating case: $a=Mw\ne0$; $M'=M+aa^T$ has range in $\mathrm{range}\,M$, so rank $\rho'\le\rho$; its diagonal is $a\ne0$, so it is non-alternating (and nonzero). Case 1 on $M'$ gives $M'-bb^T$ of rank $\rho'-1\le\rho-1$; so $N(M)\le2+N(M'-bb^T)\le2+2(\rho-1)=2\rho$ by induction on $\rho$. Correct. The choice of $v$ with $a\cdot v=1$ is not needed (diagonal of $aa^T$ is $a$). All summands are nonzero vectors.
- Side note: the parenthetical $\rho+1$ is right (non-alternating rank $\rho$ is congruent to $I_\rho\oplus0$, giving $\rho$ terms; alternating needs one more).

### (a6) Converse length $1+(k-1)(2r+2)$

- Full-support $\phi_i$ has $L_{\phi_i}=\{(M_ix,x)\}$, $M_i$ symmetric. Lemma S writes $M_{i+1}-M_i$ (rank $\le r$) as at most $2r$ terms $a_ua_u^T$, $a_u\ne0$; by (a4), applied from $\phi_i$ itself (not from $|+^r\rangle$), the steps $R_{Z^{a_u}}$ reach $\phi''$ with $L_{\phi''}=L_{\phi_{i+1}}$.
- $\{(c,0)\}$ is a complement of $L_{\phi_{i+1}}$, and $x\mapsto c\cdot x$ runs over all characters of $L_{\phi_{i+1}}\cong\mathbb F_2^r$, so some $Z^c\phi''$ is a phase multiple of $\phi_{i+1}$. $R_{Z^c}^2=\frac{(I-iZ^c)^2}2=\frac{I-2iZ^c-I}2=-iZ^c$. Correct.
- Per transition at most $2r+2$ new states; continuing from a phase multiple yields phase multiples (linearity of $R_P$); the walk starts at $\phi_1$ exactly. All steps are $Z$-type, so commuting. $L\le1+(k-1)(2r+2)$. Correct.

### (a7) Remark B4

- $U\phi$ is full-support iff $L_\phi\cap\Lambda=0$ with $\Lambda=U^{-1}\{(z,0)\}$ Lagrangian. Correct.
- Lagrangians: $|0\rangle\to\langle(1,0)\rangle$, $|+\rangle\to\langle(0,1)\rangle$, $|{+i}\rangle\to\langle(1,1)\rangle$, each $\oplus Z_a$. The key point is that the set union $\bigcup_\ell(\ell\oplus Z_a)$ equals the subspace $\mathbb F_2^2\oplus Z_a$, because $\mathbb F_2^2$ is the union of its three lines. Then $\Lambda\cap(\mathbb F_2^2\oplus Z_a)=\bigcup_\ell\Lambda\cap(\ell\oplus Z_a)=0$, while $(a+1)+(a+2)>2a+2$. Correct.
- What B4 proves is exactly Statement part 4 (full support on all $1+a$ qubits). The class of Theorem B allows a factor $\eta$: $U\phi_i\propto g_i\otimes\eta$ with $g_i$ full-support on $r<1+a$ qubits. B4 does not literally cover that, but the same argument does: put $\Lambda'=U^{-1}(Z_r\oplus L_\eta)$; then $\Lambda'\cap L_i=K:=U^{-1}(0\oplus L_\eta)$ for all $i$, $K\subseteq\bigcap_iL_i=0\oplus Z_a$, so $\mathbb F_2^2\oplus Z_a\subseteq K^\perp$ and $\Lambda'\subseteq K^\perp$, and $\Lambda'\cap(\mathbb F_2^2\oplus Z_a)=K$. Dimensions: $(a+1)+(a+2)-\dim K>2(1+a)-\dim K=\dim K^\perp$. Contradiction. So $|0\rangle,|+\rangle,|{+i}\rangle$ (with any ancilla $|0^a\rangle$) never lie on a commuting walk. Without ancilla ($m=1$) part 4 with $a=0$ already suffices: $r=1$ is forced and $\eta$ is trivial. So the Description's "strict subclass" is correct; the ancilla version needs the extra line above (optional fix O1).

## (b) Statement versus proof

- Part 1 matches Theorem B(1). The card's hypothesis "no lazy steps" is the clean form of the proof's "lazy steps are dropped": with it, the walk has $L-1$ steps, $a_0,\dots,a_{L-2}$ are indexed by all of them, and $r\le L-1$ refers to the actual length. The hypothesis is harmless but not needed: a lazy step with $P_t\psi_t=\lambda\psi_t$ multiplies by $e^{-i\lambda\pi/4}$, which is the formula with $a_u=0$, $\epsilon_u=\lambda$. "Nonzero $a_u$" is equivalent to non-laziness (a2), so it is correctly stated and correctly tied to the hypothesis. Laziness defined as "$P_t$ fixes $\psi_t$ up to sign" is the same as $p_t\in L_{\psi_t}$ (Hermitian Paulis have eigenvalues $\pm1$).
- The Clifford in Part 1 is the composite $(Z^bV\otimes I)U$ of the proof; $\eta=|0^{m-r}\rangle$ in the proof, a general stabilizer state in the card. Consistent.
- $\Psi_2$ is defined in S41400 on unit vectors. The identity in Part 1 is between vectors of equal norm (the map is unitary and $\eta$ is a unit vector), so it holds after normalisation; it also holds for the homogeneous extension, by multiplicativity of Pauli expectations on $g\otimes\eta$. Fine, but "for all coefficients $c_t$" should say "with $\sum_tc_t\psi_t\ne0$" or "after normalisation" (optional O2).
- Part 2 matches. "Geodesic" is not defined in the card; the proof uses $d(\psi_s,\psi_t)=t-s$, which is the notion of S46060(1). In the normal form S46060(1)'s criterion ("no nonempty $S$ with $\sum_{u\in S}p_u\in L_s$") reads $\sum_{u\in S}a_u\ne0$ for all $S\ne\emptyset$, i.e. independence: a consistent cross-check (optional O3).
- Part 3 matches Lemma S and Item 3. The walk starts at $\phi_1$ exactly and passes through phase multiples of the others, as in S46620(3). Degenerate case: if $\phi_{i+1}\propto\phi_i$, the transition adds no state and the two list entries sit at the same walk index; "sublist" then needs repeated indices allowed, or four steps $R_{Z^c}^4=-I$ (still within $2r+2$ for $r\ge1$). Same convention as S46620; optional O4.
- Part 4 matches Remark B4 exactly. The Description's "strict subclass" follows from Part 4 with $a=0$ (on $m=1$ qubit three distinct states force $r=1$ and trivial $\eta$). The ancilla version needs the $K$-argument of (a7) (optional O1).

## (c) Cited cards

- S46060: defines rotation walks ($\psi_0$ unit stabilizer state, $\psi_{t+1}=R_{P_t}\psi_t$, signed Paulis, $R_P=(I-iP)/\sqrt2$) exactly as used, and S46060(1) gives the geodesic notion. Correct citation.
- S41400: item (1) gives Clifford invariance, multiplicativity, and $\Psi_q=1$ on stabilizer states, which is all Part 1 uses. Correct.
- S46620: its Statement fixes $d$, $R_P$ and "commuting"; lemma (R) appears in its Description and is proved in the same proof file. Part 3 of S46623 does not use S46620 at all. Correct as a definitional citation.
- S4580: asks for $\tau(V)\le2^{O(s^c)}$ on spans of $s$ full-support phases. The card only says the commuting case lives in "the setting of S4580" (same objects, different functional: $\Psi_2$ rather than $\tau$). Accurate.
- S40641, S42820: the chain $\psi_k=\prod_{j\le k}i^{\ell_j}$ is $g_k$ with $\epsilon_u=+1$, $a_u=\ell_u$, so $(\psi_k)$ is a commuting walk with steps $R_{Z^{\ell_k}}$ from $|+^n\rangle$ (up to the phases $\omega_t$ and normalisation). S42820's window matrix $A=\sum\ell\ell^T$ and overlap modulus $2^{-\mathrm{rk}A/2}$ agree with Part 2. One nuance: the $\ell_j$ need not span $\mathbb F_2^n$ (for $L<n$ they cannot), so the normal form proper is reached after a CNOT-type Clifford onto $\mathrm{span}\{\ell_j\}$, with $r=\dim\mathrm{span}\{\ell_j\}$ (optional O5).
- S0001: the definition card; harmless.

## (d) Novelty

Checked: S46060, S4547, S44940, S4580 and its attempt lines, S40641, S42820.
- S4547 defines $\tau$ and has no normal form. S4580 is a question. S46060 treats general walks through syndromes and has no Clifford normal form; its item 1 contains the geodesic criterion of Part 2 in another form.
- S44940 (Description, refereed Lemma 1) already has the dictionary "phase of class $B$ = full-support stabilizer state with Lagrangian a graph of a symmetric matrix" and the distance $\mathrm{rank}(B+B')$. So the distance formula for two full-support states is not new; what is new is $M_t=\sum_{u<t}a_ua_u^T$ along a commuting walk.
- S42820 computes the same window ranks for the specific chain of S40641.
- New as a card: the reduction of every commuting walk to a full-support list ($T$ split off, transversal Lagrangian), the converse embedding with length $1+(k-1)(2r+2)$, Lemma S, and strictness. The full-support/graph-state dictionary and the minimal number of terms in $M=\sum aa^T$ over $\mathbb F_2$ ($\rho$ or $\rho+1$, from the classification of symmetric bilinear forms in characteristic $2$) are classical; Lemma S's $2\rho$ is a weaker self-contained version.
- Limitation: without a search tool I could only check the named cards and their neighbours, not every card tagged full-support.

## Required fixes

None. Every step was re-derived and holds; the Statement matches the proof, with the hypotheses it needs.

## Optional remarks

- O1. Extend Part 4 (or the Description) to the form that matches the normal form, with a factor $\eta$: no Clifford $U$ on $1+a$ qubits has $U(\phi\otimes|0^a\rangle)\propto g_\phi\otimes\eta$ with $g_\phi$ full-support on $r$ qubits for $\phi\in\{|0\rangle,|+\rangle,|{+i}\rangle\}$. Proof in (a7): $K=U^{-1}(0\oplus L_\eta)$, $\Lambda'=U^{-1}(Z_r\oplus L_\eta)$, and $\dim\Lambda'+\dim(\mathbb F_2^2\oplus Z_a)-\dim K>\dim K^\perp$. This is what "even with ancillas" in the proof file needs.
- O2. Part 1: "for all coefficients $c_t$ not all giving $0$, after normalisation" (S41400 defines $\Psi_q$ on unit vectors).
- O3. Part 2: define geodesic as $d(\psi_s,\psi_t)=t-s$, and note it is the case of S46060(1).
- O4. Part 3: mention the convention for repeated states (as in S46620(3)).
- O5. Description: the S40641 chain is a commuting walk; its normal form uses $r=\dim\mathrm{span}\{\ell_j\}$ after a CNOT-type Clifford. Add S44940 to `related` (same dictionary and distance formula).
- O6. Description, Part 4: "three Lagrangians whose union spans dimension $a+2$" should read "whose set union is a subspace of dimension $a+2$" (that is the point: $\mathbb F_2^2$ is the union of its three lines; spanning alone would not suffice).
- O7. Lemma S, alternating case: the vector $v$ with $a\cdot v=1$ is not needed; the diagonal of $M+aa^T$ is $a\ne0$. The bound $\rho+1$ is classical and would give length $1+(k-1)(r+3)$.
- O8. The proof pointer `README.md#01-agent-walks` has no heading of that name in the README yet; the note is `01-agent-walks.md`. Follow the run's convention when merging.

Verdict: Correct
