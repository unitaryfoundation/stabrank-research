# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46580

## 02-referee-S46580

Fresh-context referee of card S46580. Proof: `attacks/auto-S42125-qubit-budget-frames/README.md#01-agent-qubit-budget`, sections Setting (Fact R), "Proof of Theorem 1", "Proof of Theorem 2". I read the card, the proof file, the cards S0001 (via the S42125 dossier), S1710, S44620, S45180, S45300, S45420, S45860, S46060, and the tool list (E), (B), (Gersh) in `attacks/auto-S44101-heavy-splits/README.md` and Lemmas 2 and 3 of `attacks/auto-S44101-far-gluing/README.md`.

### (a) Step-by-step check

**Fact R.** With $R_P=(I-iP)/\sqrt2$, $R_P^\dagger=(I+iP)/\sqrt2$ and $R_P^2=(I-2iP+(iP)^2)/2=-iP$. If $W$ commutes with $P$, it commutes with $R_P$. If $WP=-PW$, then $W(I+iP)=W+iWP=W-iPW=(I-iP)W$, so $WR_P^\dagger=R_PW$ and $R_PWR_P^\dagger=R_P^2W=-iPW$. This is Hermitian, since $(-iPW)^\dagger=iWP=-iPW$, and it is $\pm W(v+q)$. So a stabilizer $\sigma W(v)$ of $\psi$ maps to the stabilizer $\sigma R_PW(v)R_P^\dagger$ of $R_P\psi$, and $L_{R_P\psi}=\tau_q(L_\psi)$. If $q\in L_t$, then $\langle v,q\rangle=0$ on $L_t$ and $\tau_q$ is the identity there. Correct. Theorems 1 and 2 do not use Fact R; only Theorem 3 does.

**Theorem 1.** Let $g\in K=L_0\cap A^\perp$. Since $g\in L_0$, there is a sign $\sigma_g$ with $\sigma_gW(g)\psi_0=\psi_0$. Since $\langle g,q_s\rangle=0$ for every $s$, $W(g)$ commutes with every $P_s$ and every $R_{P_s}$. Induction gives $\sigma_gW(g)\psi_t=\psi_t$ for all $t$. The operators $\{\sigma_gW(g):g\in K\}$ form the subgroup of the stabilizer group of $\psi_0$ lying over $K$, so they form a signed copy of $K$. Their joint $+1$ eigenspace is one $K$-sector, of dimension $2^{m-\dim K}$.
- Dimension count: $\dim(L_0\cap A^\perp)\ge\dim L_0+\dim A^\perp-2m=m+(2m-r)-2m=m-r$, so $\mathrm{codim}\,K\le r$. Correct.
- $K\subseteq L_0$, so $K$ is isotropic. The case $K=0$ is allowed: the sector is then the whole space and $m\le r$.
- Orthonormal stabilizer basis: by (E), which is Lemma 2 of S45300, quoted as a tool in the proof file of S45860, a Clifford maps the sector onto $(\mathbb C^2)^{\otimes c}\otimes|b\rangle$ with $c=\mathrm{codim}\,K$. The pulled-back computational basis consists of $2^c$ orthonormal stabilizer states. Correct.
- Extent: if $v=\sum_{u\in U}c_uu$ with $U$ orthonormal, then $\xi(v)\le(\sum|c_u|)^2\le|U|\sum|c_u|^2=|U|\,\|v\|^2$. Correct.
- Windows: the sub-walk from $\psi_a$ with $w$ steps has step span of dimension at most $w$. Correct.

Sanity checks:
- $m=1$, $\psi_0=|0\rangle$, $P_0=X$: $R_X|0\rangle=(|0\rangle-i|1\rangle)/\sqrt2$, $K=\langle z\rangle\cap x^\perp=0$, and $\mathrm{codim}\,K=1=r$.
- $m=2$, $\psi_0=|00\rangle$, $P_0=X_1$: $K=\langle Z_2\rangle$, and the sector $Z_2=+1$ contains $(|0\rangle-i|1\rangle)|0\rangle/\sqrt2$.

**Theorem 2.** Every $\psi_t$ lies in some window, and by Theorem 1 window $j$ lies in one $K_j$-sector $\mathcal C_j$ with $\dim\mathcal C_j=2^{\mathrm{codim}K_j}\le2^{\dim A_j}\le2^w$. Let $U_j$ be an orthonormal stabilizer basis of $\mathcal C_j$, viewed as an isometry. Then $U_j=\Pi_{\mathcal C_j}U_j$ and $G_{ij}=U_i^*\Pi_{\mathcal C_i}\Pi_{\mathcal C_j}U_j$, so $\|G_{ij}\|\le\|\Pi_{\mathcal C_i}\Pi_{\mathcal C_j}\|$.

I re-derived (B) for single sectors independently.
- Let $K_1''=K_1\cap K_2^\perp$, of dimension $\dim K_1-a$, and $K_2''=K_2\cap K_1^\perp$. Choose complements spanned by $e_1,\dots,e_a$ and $f_1,\dots,f_a$ with $\langle e_i,f_j\rangle=\delta_{ij}$.
- The Paulis over $K_1''$ and $K_2''$ commute with both groups. So $\Pi_1\Pi_2=Q\,\Pi_{\langle e\rangle}\Pi_{\langle f\rangle}$, with $Q$ a projection commuting with the other two factors.
- The pairs $(e_i,f_i)$ are mutually orthogonal hyperbolic pairs. A Clifford makes them $(Z_i,X_i)$ on $a$ virtual qubits, so $\|\Pi_{\langle e\rangle}\Pi_{\langle f\rangle}\|=|\langle0|+\rangle|^a=2^{-a/2}$.

Hence $\|\Pi_1\Pi_2\|^2\le2^{-a}$, with equality or $0$. This matches (B) of S45180 at $s_1=s_2=1$.

**Block Gershgorin.** Take $Gx=\lambda x$ and $i$ maximising $\|x_i\|$. Then $|\lambda-1|\,\|x_i\|\le\sum_{j\ne i}\|G_{ij}\|\,\|x_j\|\le(g-1)2^{-T/2}\|x_i\|$. So every eigenvalue lies in $[\frac12,\frac32]$. In particular $U$ is linearly independent: if two windows had the same sector, then $a=0$, which is excluded unless $g=1$.

**Extent.** For $v=Uc$: $\|v\|^2=c^*Gc\ge\frac12\|c\|^2$, so $\xi(v)\le|U|\,\|c\|^2\le2|U|\,\|v\|^2\le2g2^w\|v\|^2$. Correct.

**MESO arithmetic.** Assume $g=m$ windows and $T=2\log_2m+2$. Then $(m-1)2^{-T/2}=(m-1)/(2m)\le\frac12$, as the Description says. With $k=m^{2-\epsilon}$ and windows of $w+1$ states, $w=m^{1-\epsilon}$, the number of windows is $\lceil(k+1)/(w+1)\rceil\le m$. This needs $w$ to be an integer, which matters only in the Description. The bound is $\log_2(2g2^w)\le1+2\log_2m+m^{1-\epsilon}$. Correct.

### (b) Statement versus proof

- Part 1 of the card matches Theorem 1 exactly: hypotheses, $K=L_0\cap A^\perp$, $\mathrm{codim}\,K\le r$, at most $2^r$ orthonormal stabilizer states, and $\xi\le2^r\|v\|^2$.
- Part 2 matches Theorem 2. The hypotheses $a(K_i,K_j)\ge T$ for $i\ne j$ and $(g-1)2^{-T/2}\le\frac12$ are exactly the ones used.
- The "step span" $A_j$ of a window is not defined in symbols. The proof uses the span of the $q_s$ with $s$ and $s+1$ both in the window. This is the natural reading, so it is not an error (see optional remark 1).
- The MESO sentence of Theorem 2 is in the Description only, and is correct there.

### (c) Cited cards

- **S46060**: defines rotation walks exactly as used, $R_P=(I-iP)/\sqrt2$ and $P=\pm W(p)$ with Hermitian $W$. Only the definition is used.
- **S45180**: (B) is its Lemma B. The Description of S45180 states $\|\Pi_1\Pi_2\|^2\in\{0,2^{-a}\}$ for two sectors, and the proof-file tool list states the sector-sum form. This is used with $s_i=s_j=1$, and I re-derived it above.
- **S45860**: (E) and (Gersh) appear in its proof file, under "Tools from the ledger". (E) is attributed there to Lemma 2 of S45300, and (Gersh) is proved inline. Both say what is used.
- **S1710**: its Statement is phrased for Boolean $f$ and independent states. The general inequality $\xi(v)\le|U|\lambda_{\min}^{-1}\|v\|^2$ is the same two-line argument, $c^*Gc\ge\lambda\|c\|^2$ plus Cauchy-Schwarz. The proof file repeats that argument, so nothing rests on the restricted wording (see optional remark 2).
- **S44620**: supplies the Lagrangian $L_\phi$ and the notation. That suffices.
- **S0001**: the definitions.
- **S45300**: the source of (E) and of the gluing pattern. It is listed under `related`, not `uses`. It enters the `uses` cone through S45860, so the effective status is unaffected (see optional remark 3).

### (d) Novelty

- **Part 1.** None of S45300, S45420, S46060, S45180 or S45860 states it.
  - S46060 is about Gram matrices of walks.
  - S45420 thickens around given centres and pays $N(16L^2N^2)^{L-1}$.
  - S45860 has the step "factor out common stabilizers", (F), but not the walk statement.
  - Part 1 is elementary but not carded, as far as these cards and the extent and conditioning tag pages of S0001 show.
- **Part 2.** It is not a card statement either. It is the gluing step, Lemma 3 of S45300 or Lemma 4 of S45860, with single sectors, full sector bases as frames, and threshold $T$ in place of $\tau_k$.
  - It is not an instance of the Statement of S45300. The window codes $K_j$ are not intersections $K_P$ over a partition of $\mathcal L(X)$: one Lagrangian can occur in two windows. Also, the threshold there is $\tau_k=\log_2(64k^5)$.
  - The card's own Description already says "Part 2 is the gluing lemma of S45300 applied to windows". So Part 2 is a routine corollary, honestly labelled, and not a duplicate.

### Required fixes

None.

### Optional remarks

1. In Part 2, say explicitly that $A_j=\mathrm{span}\{q_s: s,s+1\in I_j\}$, and that the windows cover $\{0,\dots,k\}$.
2. For the frame inequality, S45180 or S45860 (Description) state it in the general form. Alternatively, keep S1710 and note that the inequality is re-proved inline.
3. Consider adding S45300 to `uses`, since (E) is its Lemma 2. S45860 only quotes it.
4. The `proofs` pointer `README.md#01-agent-qubit-budget` resolves only after `scripts/consolidate_round.py` folds `README.md#01-agent-qubit-budget` into `README.md`. Until then the README has no such section.
5. Part 1 actually shows $K\subseteq L_t$ for every $t$, which is slightly more than what is stated. Theorem 1 does not use Fact R.

Verdict: Correct

# 03-referee-s46581

## 03-referee-S46581

Referee of card S46581 (barrier: random rotation walks). Proof source: `attacks/auto-S42125-qubit-budget-frames/README.md#01-agent-qubit-budget`.

### (a) Probabilistic steps

**Fact R.** For $W=W(v)$ anticommuting with $P=\pm W(q)$: $W(I+iP)=(I-iP)W$, so $WR_P^\dagger=R_PW$ and $R_PWR_P^\dagger=R_P^2W$. Since $(I-iP)^2=I-2iP-I=-2iP$, $R_P^2=-iP$, and $-iPW$ is Hermitian ($(-iPW)^\dagger=iWP=-iPW$) and proportional to $W(v+q)$. Commuting $W$ are fixed. The stabilizer group of $R_P\psi$ is $R_P\,\mathrm{Stab}(\psi)\,R_P^\dagger$, so $L_{t+1}=\tau_{q_t}(L_t)$. Correct; $q_t=0$ (the signed identities, which are among the $2\cdot4^m$ signed Paulis) is covered, $R_{\pm I}$ being a phase. A uniform signed Pauli has uniform $q_t\in\mathbb F_2^{2m}$, independent of $\mathcal F_t$. Correct.

**Conditional probabilities.** $\tau_q$ is an involution, so $p\in L_{t+1}\iff\tau_{q_t}p\in L_t$.
- $p\in L_t$, $p\ne0$: stays iff $\langle p,q_t\rangle=0$ (if $\langle p,q_t\rangle=1$ and $p+q_t\in L_t$ then $q_t\in L_t$, contradicting isotropy). Since the form is nondegenerate, $q\mapsto\langle p,q\rangle$ is a nonzero functional, so the probability is exactly $\frac12$. Correct.
- $p\notin L_t$: entry needs $\langle p,q_t\rangle=1$ and $q_t\in p+L_t$, so the probability is **at most** $2^{-m}$ (it is less when some $q\in p+L_t$ has $\langle p,q\rangle=0$). The proof file and the Description say "of probability $2^{-m}$"; only the upper bound is used, so this is a wording fix.

**Runs.** By the tower property and the exact $\frac12$, $\Pr[p\in L_t\cap\dots\cap L_{t+r-1}]=\Pr[p\in L_t]\,2^{-(r-1)}$. Summing over $p\ne0$ gives $(2^m-1)2^{-(r-1)}$ per start $t$, and there are at most $k+1$ starts. With $r=m+\lceil\log_2(k+1)\rceil+4$: $(k+1)2^m2^{-m-\lceil\log_2(k+1)\rceil-3}\le\frac18$. Correct.

**Entries.** Let $E_e$ be "$e$ is an entry time of $p$", $e\in\{1,\dots,k\}$; $E_e\in\mathcal F_e$ and $\Pr[E_e\mid\mathcal F_{e-1}]\le2^{-m}$. For $e_1<e_2<e_3$, $E_{e_1}\cap E_{e_2}\in\mathcal F_{e_3-1}$, so conditioning successively gives $\le2^{-3m}$. (The proof file writes "conditioning on $\mathcal F_{t_3},\mathcal F_{t_2},\mathcal F_{t_1}$"; with $t_j$ the entry times it should be $\mathcal F_{t_j-1}$. Cosmetic.) Union over $\binom k3$ triples and fewer than $4^m$ vectors: $\binom k3 2^{-m}\le(k+1)^32^{-m}/6\le\frac1{48}$ using $2^{-m}\le(k+1)^{-3}/8$. Correct.

**Item 2 assembly.** Off both events, $\{t:p\in L_t\}$ is a union of maximal runs, each starting at $0$ or at an entry time, so at most $3$ runs, each of length at most $r-1$: total $\le3(m+\lceil\log_2(k+1)\rceil+3)$. A stabilizer state $\psi_t$ is an eigenvector of $W(p)$ iff $\pm W(p)$ stabilizes it iff $p\in L_t$ (otherwise $\langle\psi_t,W(p)\psi_t\rangle=0$). Correct.


**Item 3.** [[S46060]](1) reads: for $i\le j$, $D(L_i,L_j)=j-i$ iff no nonempty $S\subseteq\{i,\dots,j-1\}$ has $\sum_{s\in S}p_s\in L_i$; the quotation is exact. For nonempty $S$, $\sum_{s\in S}q_s$ is uniform on $\mathbb F_2^{2m}$ and independent of $\mathcal F_i$, so it lies in $L_i$ with probability $2^m/4^m=2^{-m}$. With $j=i+\ell_0$ there are $2^{\ell_0}-1$ subsets and at most $k+1$ starts: failure $\le(k+1)2^{\ell_0-m}=(k+1)2^{-\lceil\log_2(k+1)\rceil-3}\le\frac18$. Correct. Two small points:
- "The criterion is inherited by sub-segments" is true but the reason is not the criterion itself (it refers to $L_s$, not $L_i$). The clean reason: for $i\le s<t\le j$, the triangle inequality ([[S44620]]) and $D\le$ index difference give $j-i=D(L_i,L_j)\le(s-i)+D(L_s,L_t)+(j-t)$, so $D(L_s,L_t)=t-s$.
- If $k<\ell_0$, the only segment is $\{0,\dots,k\}$, with fewer subsets; the bound still holds. Worth one clause.

**Item 4.** On the event of item 3: if $L_s,L_t$ lie in the ball $B(\Lambda,d)$ and $|s-t|\le\ell_0$, then $|s-t|=D(L_s,L_t)\le2d$, so each window of $\ell_0+1$ consecutive indices meets $B$ in at most $2d+1$ indices. With $k\ge\ell_0$, $\{0,\dots,k\}$ is covered by $\lceil x\rceil$ such windows, $x=(k+1)/(\ell_0+1)\ge1$, and $\lceil x\rceil\le2x$. So one ball holds at most $2(2d+1)(k+1)/(\ell_0+1)$ indices, and $|\mathcal S|\ge(\ell_0+1)/(2(2d+1))$. Correct, including $k\ge\ell_0$ (needed for $x\ge1$ and for windows of full length) and the ceiling bound.

**Total.** $\frac18+\frac1{48}+\frac18+\frac1{16}=\frac{16}{48}=\frac13<\frac12$. Correct (the theorem in fact holds with probability at least $\frac23$).

### (b) Item 1 and hypotheses on $m$

[[S46060]](3), first bullet: for $k\ge1$, fixed $\psi_0$, independent uniform signed Paulis (over all $2\cdot4^n$, as here), and $n\ge2\lceil\log_2(k+1)\rceil+24$, every Gram eigenvalue lies in $[\frac1{10},6]$ with probability at least $\frac{15}{16}$. With $n=m$ this is item 1 verbatim, failure $\le\frac1{16}$.

Hypotheses used: item 1 needs $m\ge2\lceil\log_2(k+1)\rceil+24$; the entry bound needs $m\ge3\log_2(k+1)+3$; the run bound needs nothing; item 3 needs $\ell_0\ge0$, which follows from the first hypothesis ($\ell_0\ge\lceil\log_2(k+1)\rceil+21$); item 4 needs $k\ge\ell_0$, which is assumed in its statement. So the two hypotheses on $m$ suffice for every item.

### (c) Statement versus proof; Description

The Statement is Theorem 3 of the proof file word for word in content (item 3 phrased as "whenever $|s-t|\le\ell_0$", which is what the proof gives). Constants agree: $3(m+\lceil\log_2(k+1)\rceil+3)=3(r-1)$, $\ell_0=m-\lceil\log_2(k+1)\rceil-3$, $(\ell_0+1)/(2(2d+1))$.

MESO regime ($k=\lfloor m^{2-\epsilon}\rfloor$):
- $k+1\le m^2$ for $m\ge2$, so $\lceil\log_2(k+1)\rceil\le2\log_2m+1$; both hypotheses are at most $6\log_2m+27\le m$ for $m\ge2^{10}$, and $k\ge m\ge\ell_0$. Correct.
- Item 2 gives at most $3m+6\log_2m+12$ states per Pauli, a fraction $(3+o(1))m^{-1+\epsilon}$ of $k+1$, and below $m^{1+\delta}$ for large $m$. Correct.
- Item 4 at $d=\lfloor m^{1-\epsilon}\rfloor$, $\ell_0\ge m-2\log_2m-4$: $|\mathcal S|\ge(m-2\log_2m-3)/(2(2m^{1-\epsilon}+1))=(1-o(1))m^\epsilon/4$. Correct.
- [[S45420]](2) gives $|U|\le N(16L^2N^2)^{L-1}$, $N=k2^d$, for $|\mathcal S|\le L$. Any admissible $L$ has $L\ge|\mathcal S|$, so the bound is at least $N^{2L-1}\ge2^{2(L-1)d}$ with $2(L-1)d\ge(\frac12-o(1))m$. So the Description's "exceeds $2^{\Omega(m)}$" is correct, and it is correctly described as a bound on that method, not on frames.
- "Yet the list is its own well-conditioned frame": by item 1, $\xi(v)\le10(k+1)\|v\|^2$ on the span. Correct.
- The logical conclusion (a node dichotomy "Pauli fixing a fraction $m^{-1+\delta}$, $\delta>\epsilon$, or $m^{1+\delta}$ states, or a few-centre thickening at radius $m^{1-\epsilon}$" is false as a statement about all lists in the MESO regime) follows: the root list satisfies none of the alternatives with probability $\ge\frac12$.


### (c) Statement versus proof; Description

### (d) Novelty

- [[S46060]]: item 1 is quoted from it (credited). Its proof already makes segments of length about $\log_2(k+1)+15$ geodesic by the same union bound; item 3 pushes the same bound to length $m-\lceil\log_2(k+1)\rceil-3$. Routine, but not in S46060's Statement. (The same union bound appears in [[S46140]], "random rotation trees of diameter at most $n-2\log_2k-4$".) Items 2 and 4 are not in S46060.
- [[S45940]]: random CSS lists with no Pauli fixing $(m+2)/\log_2k$ states, but all within distance $\lceil2\log_2k\rceil$ of one Lagrangian, so a one-centre thickening frames them. S46581 differs exactly in item 4; the Description says so correctly.
- [[S42821]]: the psi-chain is already a well-conditioned list in the MESO rank regime with no Pauli fixing more than $4n+1$ states (and [[S4555]] earlier gave the connected no-heavy-Pauli part). It is also a rotation walk with commuting $Z$-type steps ($i^{\ell(x)}$ is $R_{Z(\ell)}$ up to a phase). So "no heavy Pauli, yet its own frame" in the MESO regime is not new; the new content is item 4 (far from every few-centre family, so the thickening leaf also fails) on top of items 1 and 2, with a random rather than explicit list. S42821 says nothing about thickening. The card's Description credits only S45940; it should also say that items 1 and 2 together are already realized by S42821 (required fix 1).
- [[S46542]]: **not checkable here.** No card S46542 exists in `ledger/cards/` on this branch (the generated `INDEX.md` of 2026-12-07 stops at S46340 among recent ids, and the block S46540-S46579 belongs to the open PR 194). I could not compare against it. See required fix 2.

Overall: the result is correct and its new part (item 4 together with items 1-2) is, as far as the ledger on this branch shows, new. It is a modest barrier: a union-bound computation on top of S46060.

### Required fixes

1. Description, novelty sentence: add that a well-conditioned MESO-regime list with no heavy Pauli already exists ([[S42821]], $4n+1$; it is a commuting rotation walk), so what S46581 adds is item 4 (the thickening leaf fails too) on the same list. Suggested: "Items 1 and 2 alone are realized by the psi-chain [[S42821]]; the new point is item 4."
2. `related: [..., S46542]` names a card that is not on this branch. Either merge PR 194 first, or drop S46542 from `related` until it exists; otherwise `build.py` will report a dangling id (or the link will be dead). Novelty against S46542 should be checked by whoever can read it.
3. Description, second proof bullet (and the proof file, "of probability $2^{-m}$"): entry has probability **at most** $2^{-m}$, not exactly. Only the upper bound is used.

None of these touches the Statement.

### Optional remarks

1. Proof file, item 3: replace "The criterion is inherited by sub-segments" by the triangle-inequality argument above, and add "if $k<\ell_0$ the single segment $\{0,\dots,k\}$ is used".
2. Proof file, entries: condition on $\mathcal F_{t_3-1},\mathcal F_{t_2-1},\mathcal F_{t_1-1}$ (the entry event at time $t$ is decided by $q_{t-1}$).
3. The failure probabilities sum to $\frac13$, so "at least $\frac23$" is available; $\frac12$ is fine.
4. The thickening conclusion holds at every radius, not only $d=m^{1-\epsilon}$: by item 4, any admissible $L\ge1$ satisfies $(2L-1)d\ge Ld\ge(\ell_0+1)d/(2(2d+1))\ge(\ell_0+1)/6$ for $d\ge1$, and for $d=0$, $L\ge(\ell_0+1)/2$; so the [[S45420]](2) bound $N^{2L-1}$ is $2^{\Omega(m)}$ at every radius. The Description could say "at any radius".
5. `uses` lists [[S45420]] and [[S45940]], which are only cited for interpretation and comparison; [[S45420]] could move to `related` with S45940. Harmless.
6. Item 2 counts eigenvectors of either sign, so it is slightly stronger than "fixes"; the Description's "no Pauli fixes" is implied.

Verdict: Correct

# 04-referee-s46582

## 04-referee-S46582

Fresh-context referee of card S46582 (walk embedding). Proof checked: "Proof of Proposition 4" and "Setting" in `attacks/auto-S42125-qubit-budget-frames/README.md#01-agent-qubit-budget`. Also read: the card, the S42125 dossier (statement of MESO and of S2301), and the cards S44620, S45220, S45420, S46060.

### (a) Symplectic linear algebra

Let $L=L_\phi$, $L'=L_{\phi'}$, $I=L\cap L'$, $D=m-\dim I$.
- $\dim I^\perp=2m-(m-D)=m+D$. The radical of the form restricted to $I^\perp$ is $I^\perp\cap(I^\perp)^\perp=I^\perp\cap I=I$, so the form descends to a nondegenerate alternating form on $I^\perp/I$, of dimension $(m+D)-(m-D)=2D$. Correct.
- $I\subseteq L$ and $L=L^\perp$ give $L\subseteq I^\perp$; likewise $L'$. So $\bar L=L/I$ and $\bar L'=L'/I$ are isotropic of dimension $D$, i.e. Lagrangian in $I^\perp/I$.
- Transverse: if $x+I\in\bar L\cap\bar L'$ with $x\in L$, then $x\in L'+I=L'$, so $x\in I$. Hence $\bar L\cap\bar L'=0$. Correct.
- Dual bases: if $\bar x\in\bar L$ pairs to zero with all of $\bar L'$, then $\bar x\in\bar L'^\perp=\bar L'$, so $\bar x=0$. The pairing $\bar L\times\bar L'\to\mathbb F_2$ is a nondegenerate bilinear pairing of two $D$-dimensional spaces, so for any basis $e_i$ of $\bar L$ there is a dual basis $f_j$ of $\bar L'$ with $\langle e_i,f_j\rangle=\delta_{ij}$. Correct.
- $V_j=\langle f_1,\dots,f_j,e_{j+1},\dots,e_D\rangle$ is isotropic: $e$'s pair to zero among themselves, $f$'s too, and $\langle f_a,e_b\rangle=\delta_{ab}=0$ for $a\le j<b$; the form is alternating, so $\langle x,x\rangle=0$ throughout (no characteristic-2 issue). It has dimension $D$: pairing a vanishing combination with $e_a$ ($a\le j$) kills the coefficient of $f_a$, and pairing with $f_b$ ($b>j$) kills that of $e_b$.
- Preimage $\Lambda_j\subseteq I^\perp$ of $V_j$: dimension $D+(m-D)=m$, and isotropic because the form on $I^\perp$ is pulled back from the quotient. So $\Lambda_j$ is Lagrangian. $\Lambda_0=L$ (preimage of $\bar L$, which contains $I$) and $\Lambda_D=L'$.
- Steps: $\Lambda_j\cap\Lambda_{j+1}$ contains the preimage of $\langle f_1,\dots,f_j,e_{j+2},\dots,e_D\rangle$, of dimension $m-1$, so $D(\Lambda_j,\Lambda_{j+1})\le1$; it equals $1$ because $f_{j+1}\notin V_j$ ($\langle f_{j+1},e_{j+1}\rangle=1$ and $V_j$ is Lagrangian in the quotient). Correct.
- Bonus check: $\Lambda_0\cap\Lambda_j$ is the preimage of $\langle e_{j+1},\dots,e_D\rangle$, so $D(L,\Lambda_j)=j$ and the interpolation is a geodesic. Not needed for the statement.
- "Put one stabilizer state on each": every Lagrangian of $\mathbb F_2^{2m}$ is $L_\psi$ for some stabilizer state (choose signs on a basis of Hermitian Paulis; this is the basis $\mathcal B(\Lambda)$ used in [[S45420]]). Standard; the proof does not say it, see Optional remarks.
- Case $D=0$ (same Lagrangian, possibly different signs): nothing is inserted, and the step has $D=0\le1$. Fine.

### (b) Count

Between consecutive list members the proof inserts $D-1\le m-1$ states and then the next member, so each of the $k'-1$ gaps adds at most $m$ states. Total $N+1\le1+(k'-1)m\le k'(m+1)$ (indeed $\le k'm$ for $m\ge1$). The list is an order-preserving sublist. Correct.

### (c) Consequence for MESO and use of S2301(2)

- MESO ([[S42125]]): $\chi(u)\le n^{2-\epsilon}\Rightarrow\xi(u)\le2^{Cn^{1-\epsilon}}\|u\|^2$. "MESO for unit-step walks of length $K$" reads: the conclusion for $u$ in the span of a unit-step walk of at most $K$ states. A vector in the span of $k'$ stabilizer states lies in the span of the walk, which has at most $k'(m+1)$ states. So walk-MESO at $K=m^{2-\epsilon}$ yields the conclusion for $k'\le m^{2-\epsilon}/(m+1)<m^{1-\epsilon}$. Correct.
- In that range, [[S2301]](2) gives $\xi(u)\le(2^{k'}-1)\|u\|^2$ whenever $\chi(u)\le k'$, as quoted in the S42125 dossier. So $\xi(u)<2^{m^{1-\epsilon}}\|u\|^2$, MESO with $C=1$. The citation and the arithmetic are correct.
- The sentence "unit-step walks are a special case of MESO, not a reduction target" is an interpretation: it is right for this embedding, and nothing in the card proves that walk-MESO cannot imply MESO by another route. The Description should say "through this embedding" (Optional remark 1). The loss is essentially forced for any walk embedding, which supports the reading (Optional remark 2).

### (d) Novelty

- [[S44620]]: overlap law and the triangle inequality for $D$. It has no interpolation and no walk statement.
- [[S45220]](1): $D$ is a metric, and a Clifford sends the interval between $\Lambda_0,\Lambda_\infty$ (at distance $D$) to the Lagrangians $\Lambda_W$, $W\le\mathbb F_2^D$. A full flag $0=W_0<W_1<\dots<W_D=\mathbb F_2^D$ then gives a unit-step geodesic from $\Lambda_0$ to $\Lambda_\infty$. So the interpolation step of S46582 is a direct corollary of S45220(1), and is the classical fact that $D$ is the distance of the dual polar graph of $Sp(2m,2)$. S45220 does not state it, and does not state the embedding or the count.
- [[S45420]]: thickening around a set of Lagrangians. Different statement.
- [[S46060]]: rotation walks, and $D(L_i,L_j)\le j-i$ along a walk (the converse direction: walks stay within distance their length). It has no embedding of arbitrary lists.

S46582 is not a duplicate of any of these. Its content is small: S45220(1) plus a count, with the MESO reading in the Description. I find it worth keeping as a proposition. I recommend citing S45220(1) for the interpolation (Optional remark 3).

### Required fixes

1. **Proof pointer.** The card's `proofs` is `attacks/auto-S42125-qubit-budget-frames/README.md#01-agent-qubit-budget`, but `README.md` has no section with that anchor yet: the proof is only in `README.md#01-agent-qubit-budget`. Before the status `proved` stands, either append the note to README under the heading `# 01-agent-qubit-budget`, as the other auto rounds do (e.g. `auto-S44101-rotation-walks/README.md#01-walks`), or point `proofs` at `README.md#01-agent-qubit-budget` directly.

No mathematical fix is required.

### Optional remarks

1. Description, MESO paragraph: write "through this embedding, MESO for unit-step walks of length $m^{2-\epsilon}$ covers general lists only below $m^{1-\epsilon}$ states". "Not a reduction target" is a judgement about this route, not a theorem. The title's "covers general lists only below" should be read the same way.
2. Sharpness of the factor $m$ (a sketch, constants not checked). A walk with $D\le1$ per step that contains Lagrangians that are pairwise at distance $\ge\delta$ has at least $(k'-1)\delta+1$ states, in any order, by the triangle inequality. For a fixed $\Lambda$, the fraction of Lagrangians $\Lambda'$ with $\dim(\Lambda\cap\Lambda')\ge c$ is $O(2^{-c(c+1)/2})$. So $k'$ random stabilizer states are pairwise at distance $\ge m-O(\sqrt{\log k'})$ with high probability, and every unit-step walk through them has about $k'm$ states. One sentence on this would justify "only".
3. Cite [[S45220]](1) (interval = subspace lattice, so a flag is a unit-step geodesic) next to the dual-basis argument, or in place of it. Also add one clause saying that every Lagrangian carries a stabilizer state (e.g. $\mathcal B(\Lambda)$ of [[S45420]]). If S45220 is cited, add it to `uses`.
4. Card Description, first bullet: "the two Lagrangians are transverse" should read "their images $L_\phi/I$, $L_{\phi'}/I$ are transverse".
5. The bound can be stated as $N+1\le1+(k'-1)m$; $k'(m+1)$ is fine but loose.
6. Tags: `stabilizer-geometry` fits better than `extent` for the Statement itself. That is a matter of taste.

### Summary

(a) Every step of the symplectic linear algebra is correct: $\dim I^\perp/I=2D$, the images are transverse Lagrangians, dual bases exist, the preimages are Lagrangian, consecutive distances are exactly $1$, and the interpolation is even geodesic. (b) $N+1\le1+(k'-1)m\le k'(m+1)$ is correct. (c) The MESO consequence and the use of S2301(2), $\xi\le(2^{k'}-1)\|u\|^2$, are correct; the "not a reduction target" reading holds for this embedding. (d) Not already a card; the interpolation is implicit in S45220(1). One bookkeeping fix: the proof pointer does not resolve yet.

Verdict: Correct
