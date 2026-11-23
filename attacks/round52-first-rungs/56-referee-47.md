# Referee line 56 (round 52): review of line 47

Status: DONE. Every proved claim of line 47 checks: S34130–S34134, S34137, S34139. No counterexample found. The fixes: S34136 duplicates [[S33281]], so the two reductions are re-pointed (S34370, S34371); S34134 uses an undefined $\omega$ (restated as S34372); S34130 is [[S3796]] apart from unequal blocks; and there are scope and wording corrections to the barrier readings of C1, C4 and SC. One new observation (PROVED, 4.4(b)): SC also excludes optimal decompositions made of the sieve pair plus an $L_3$-avoiding remainder.

Object: `47-fresh-quadratic-third-layer.md`, cards `cards-47/` S34130–S34139. Fix cards in `cards-56/`, ids S34370–S34399.

## 0 Inputs read

- `00-brief.md`; line 47 in full; its ten cards.
- Ledger: [[S0182]], [[S0302]], [[S0311]], [[S0312]], [[S0316]], [[S0320]], [[S0348]] (deprecated), [[S3796]] (its successor), [[S0314]], [[S0373]], [[S0134]], [[S0064]], [[S1125]], `ledger/TEMPLATE.md`; [[S0001]] (notation, by grep).
- `31-quadratic-third-layer.md` (S33563, S33564), `36-referee-31.md`, `cards-15/` S33280, S33281, S33284, S33285.
- Grep of `ledger/cards/` for doubly-even counts, the mod-4 sieve and junk reformulations, and $W^{\otimes3}$ statements (novelty checks below).

All checks by hand, no computation, no 2-adic arguments.

## 1 S34131 (essential junk lemma)

Verdict: **Correct.** Statement, proof and corollary all check. No fix card.

Face dimension. $A=a+V$ with $\mathbf 1_\tau\in A$, so $A=\mathbf 1_\tau+V$, and $\mathbf 1_\tau+v\in F_\tau$ iff $v_i=0$ for $i\in\tau$. Hence $A\cap F_\tau=\mathbf 1_\tau+V_\tau$, $V_\tau=\ker(V\to\mathbb F_2^\tau)$, $\dim V_\tau\ge d-3$. If $A\cap F_\tau=\{\mathbf 1_\tau\}$ then $V_\tau=0$ and $d\le3$. Checked. The bound $d\le3$ is attained inside $L_3$: $A=\{x:x_i+x_{i+3}=1,\ i=1,2,3\}\subseteq\mathbb F_2^6$ (8 points, all of weight 3, $V=\langle e_1+e_4,e_2+e_5,e_3+e_6\rangle$ maps onto $\mathbb F_2^\tau$ for $\tau=\{1,2,3\}$).

Evenness. $A\subseteq\mathrm{Odd}$ and $a$ odd force every $v\in V$ even. For optimal decompositions of $\delta_{n,3}$, $3<n$, this is [[S0316]] (weight $\equiv k$ mod 2). Checked.

The quadratic form. For even $u,v$: $|u+v|=|u|+|v|-2|u\cap v|$, so with $Q(v)=\frac{|v|}2\bmod2$ one gets $Q(u+v)=Q(u)+Q(v)+u\cdot v$. So $Q$ is a quadratic form with polar form the dot product, which is alternating on an even code ($v\cdot v=|v|\bmod2=0$). Hence $d':=\dim V_\tau=2h+\rho$, $\rho$ the dimension of the radical $R$. Zero counts, rederived:
- $Q|_R\ne0$ (it is linear on $R$): for $r\in R$ with $Q(r)=1$, $v\mapsto v+r$ swaps zeros and non-zeros, so exactly $2^{d'-1}$ zeros.
- $Q|_R=0$: $Q$ is constant on cosets of $R$ and induces a nondegenerate form on $V_\tau/R$; zeros $2^\rho(2^{2h-1}\pm2^{h-1})$ for $h\ge1$, and $2^{d'}$ for $h=0$.
- Minimum: $2^\rho2^{h-1}(2^h-1)\ge2^{\rho+2h-2}$ since $2^h-1\ge2^{h-1}$. So always $\ge2^{d'-2}$, attained by the elliptic plane ($h=1$, minus sign).

A nonzero zero $v$ has $|v|\equiv0$ (4), $|v|\ge4$, so $|\mathbf 1_\tau+v|=3+|v|\in\{7,11,\dots\}$, i.e. a point of $E$. Count $\ge2^{d'-2}-1\ge2^{d-5}-1$. Checked. The lemma is about the support only; a stabilizer state has constant modulus on its support, so every such point is junk of the term. No amplitude or valuation enters.

Sharper form (PROVED, same proof): the count is $\ge2^{\dim V_\tau-2}-1$; so a covering term with no point of $E$ above $\tau$ has $\dim V_\tau\le2$, hence $d\le5$. (A 3-dimensional even code always has a nonzero doubly-even word: if $Q\equiv1$ off $0$, then $B(u,v)=1$ for all distinct nonzero $u,v$, contradicting $B(u,v+w)=B(u,v)+B(u,w)$.)

### 1.1 Check on the S0312 tile ($k=3$)

$A=\{x\in\mathbb F_2^8:x_8=0,|x|\text{ odd}\}$, $d=6$; both sieve terms $\pm\frac12(\cdot)\mathbf 1_A$ cover every $\tau\subseteq[7]$. $V_\tau$ = even words on the four coordinates $[7]\setminus\tau$, $\dim3=d-3$; $\rho=1$ ($R=\langle1111\rangle$), $h=1$, $Q(1111)=0$, zeros $2(2-1)=2$: the words $0$ and $1111$. So exactly one point of $E$ above $\tau$, namely $1^70$, and the lemma's bound $2^{6-5}-1=1$ is **attained**. This point is precisely the one the third tile term $|f\rangle-|1^70\rangle$ cancels. That term has support $\{f,1^70\}$, $d=1$, covers only $f=\{1,2,8\}$, and $A\cap F_f=\{f\}$: a pure cover, consistent with $d\le3$. All three tile terms are odd-supported.

### 1.2 Check on the odd Hamming halves (S33563)

$n=7$ ($m=3$): $A_H$ = 7 Fano lines and $\mathbf 1$, $d=3$; above a line $\tau$, $V_\tau=\{0,\mathbf 1+\mathbf 1_\tau\}$ ($\dim1>d-3$, because the line lies in $V^\perp$, see 36-referee-31 4), and $|\mathbf 1+\mathbf 1_\tau|=4$ is doubly even: one point of $E$ (namely $\mathbf 1$, weight 7). The lemma is vacuous at $d=3$ ($2^{-2}-1<0$); the sharper form gives $2^{1-2}-1<0$, also vacuous. Consistent.

$m\ge4$: $\dim V_\tau=d-3=n-m-4$ (the three coordinates are independent on $V$, since $V^\perp=\mathrm{simplex}+\langle\mathbf 1\rangle$ has minimum weight $2^{m-1}-1\ge7$; checked in 36-referee-31 3.4). The lemma gives $\ge2^{n-m-6}-1$ points of $E$ above each line, out of $2^{n-m-4}$ junk-or-target points there. Structure check: on $V$ (the even Hamming code) the radical is $V\cap V^\perp=$ simplex code, of dimension $m$, whose words have weight $2^{m-1}\equiv0$ (4), so $Q|_R=0$ on $V$ itself; no contradiction with the bound. At $n=15$ ($d=10$, $\dim V_\tau=7$): $\ge31$ points of $E$ above each line, out of $128$, among them $\mathbf 1$ ($\mathbf 1+\mathbf 1_\tau\in V$, weight 12). Consistent.

Corollary (pure covers have $d\le3$): **Correct**. The file's numerical reading ("for $d\ge6$ at least one point of $E$; at $d=(2-\varepsilon)\log_2n$ at least $n^{2-\varepsilon}/32-1$") checks. C2(d) (a point of weight $w$ lies on $\binom w3$ triple faces) checks.

## 2 S34132 (mod-4 barrier)

Verdict: **Correct** (Statement). The barrier reading is **Correct with wording fixes** (file only; the card is right). No fix card.

Rank $\le2$. On the parity class $P$ of $k$, $|x|-k$ is even, so $i^{|x|-k}=\pm1$, and $\frac12(1+i^{|x|-k})=\mathbf 1_{\{|x|\equiv k\,(4)\}}$ there. $\mathbf 1_P$ has affine support and constant phase; $i^{|x|}\mathbf 1_P=\frac12(1\pm Z^{\otimes n})S^{\otimes n}|{+}\rangle^{\otimes n}$ (unnormalised), a nonzero Pauli projection of a stabilizer state. Checked. Edge cases: if $\{|x|\equiv k\ (4)\}=\emptyset$ (e.g. $n=1$, $k=2$) the two terms cancel and the rank is $0$. For $k=3$ on $P=\mathrm{Odd}$: $(-1)^{\binom{|x|}2}=(-1)^t=-i\cdot i^{|x|}$ for $|x|=2t+1$, so this is the sieve pair $\frac12(\mathbf 1_{\rm odd}-(-1)^{e_2}\mathbf 1_{\rm odd})$, the sign-flipped form of [[S0182]]'s decomposition, and at $n=7$ the first two terms of the [[S0312]] tile (padded by $x_8=0$). Both citations are accurate.

Identity and difference bound. The weights $\equiv3$ (4) are $3,7,11,\dots$, so $\mathbf 1_{\{\equiv3\}}=\delta_{n,3}+\mathbf 1_{E_n}$; subadditivity both ways gives $|\chi(D^n_3)-\chi(\mathbf 1_{E_n})|\le2$. For $3\le n\le6$, $E_n=\emptyset$, $\chi(0)=0$, and the identity says $\chi(D^n_3)\le2$. Checked.

Barrier reading, checked as a logical statement: if a proof derives $\chi(\phi)\ge B$ for every $\phi$ with $\phi(x)=\delta_{n,3}(x)$ for $x\in S$, where $S\cap E_n=\emptyset$, then it applies to $\phi=\mathbf 1_{\{\equiv3\}}$, so $B\le2$. The same holds if the proof also uses the target's $S_n$-symmetry or its $Z^{\otimes n}$-symmetry (hence [[S0316]] odd support), since the sieve vector shares both. It does **not** cap arguments that restrict the class of terms: the sieve terms have direction space the even-weight code, which contains weight-2 words, so e.g. the singleton-class bound $n-2$ of [[S33563]] and the question HW ([[S33565]]) are outside the barrier. The card's wording ("hypotheses on the target") is correctly scoped; keep it.

Wording fixes in the file (no card): (a) C1 "Equivalently $|\chi(D^n_3)-\chi(\mathbf 1_E)|\le2$": the difference bound and the barrier are two consequences of the same identity, not equivalent statements; read "Also". (b) C1 "exact small values … follow from C1 with [[S0311]]": at $n=4$ [[S0311]] gives only $\lceil2/2\rceil=1$; the lower bound $2$ there is that $D^4_3$ has non-affine support ($1110+1101+1011=1000$), or $D^4_3=X^{\otimes4}W_4$. At $n=5,6$ [[S0311]] gives $2$, and at $n=7$ C1 gives $\le3$ with [[S0311]] giving $\ge3$. (c) Section 2, "the only constraints with lower-bound power are the vanishing equations on $E$": read "every set of pointwise constraints with lower-bound power above $2$ must include points of $E$" (necessary, not sufficient: the equations on $E$ alone are satisfied by $\phi=0$, so they have power only together with the values off $E$). Likewise C1's "a method is junk-aware … iff it uses the equations on $E$" is a definition, not a criterion.

Novelty: $\chi\le2$ is [[S0182]]'s sieve with a sign flip; the barrier reading (target values off $E_n$ cap at $2$) is not stated in a ledger card that I found (grep for the sieve and junk reformulation hits [[S0109]], [[S0182]], [[S4234]], [[S4508]], none of which states it for $\delta_{n,3}$). It is a useful bookkeeping card.

## 3 S34130 (block parity) and S34133 (field obstruction)

### 3.1 S34130: Correct (largely known; citation fixes)

Proof checked. $\Pi=\prod_b\frac12(1-Z_{B_b})$ is a product of commuting projectors keeping the strings with odd weight in every block. A weight-$k$ string with $k$ odd (so $\ge1$) block weights summing to $k$ has all block weights $1$; such strings are exactly the supports of $W_{a_1}\otimes\cdots\otimes W_{a_k}$ (unnormalised, $W_a=\sum_ie_i$). $\Pi\delta_{n,k}\ne0$ as all $a_b\ge1$. A Pauli projector sends a stabilizer state to $0$ or a stabilizer state, so $\chi(\Pi\psi)\le\chi(\psi)$. Checked.

Overlap. The equal-block case $\chi(D^{km}_k)\ge\chi(W_m^{\otimes k})$ is the first clause of [[S3796]] (refereed; successor of the deprecated [[S0348]], Note 7 Theorem 4, same projector), and $k=2$ with any bipartition is [[S0320]]. The only new content is unequal blocks for $k\ge3$, by the same one-line proof. [[S33284]] (line 15) uses only the equal-block clause, citing the deprecated [[S0348]]; nothing in S33284 needs or contradicts S34130. Its $c^{(k)}$ is an infimum over all compositions, and S34130 gives the matching lower bound $\chi(D^n_k)\ge c^{(k)}\max\prod a_b$ for every $n$, which adds nothing to S33284's limit statement.

Fixes (wording, no card): add [[S3796]] to `uses` or `related` and say "the equal-block case is [[S3796]]"; item 1 of [[S0373]] is the single-qubit slice, not the multi-qubit Pauli projection. Either cite the Note 0 projection lemma as [[S0316]] does (Lean `Dicke.W.PauliProj.stabRankP_pauliProj_le`), or reduce: a CNOT ladder computes $|x_B|\bmod2$ into one qubit of $B$, so $\frac12(1-Z_B)=C^{-1}(|1\rangle\langle1|_q\otimes I)C$ with $C$ Clifford, and item 1 applies.

C3 side claims, checked: the three symmetries $Z_{B_b}$ (with anticommuting $X_i$, $i\in B_b$) pass to terms by [[S0316]], sign $-1$ each, so supports have block parities (odd, odd, odd). $\gamma(m,m)\le\chi(W_m^{\otimes3})$ (restrict one block to $e_1$) and $\le\gamma(m,m)\lceil m/2\rceil$ (product, [[S0030]]). The product of three sieves $\prod_b\mathbf 1_{\{|x_{B_b}|\equiv1\,(4)\}}$ has rank $\le8$ and differs from $W_m^{\otimes3}$ only where every block weight is $\equiv1$ (4) and one is $\ge5$; the file's "some block weight $\ge5$ and $\equiv1$" describes a superset, which is fine for "agrees except where".

### 3.2 S34133: Correct (Statement); the file's conclusion overreaches

Proof checked. Every Clifford unitary is a global phase times a word in $H,S,\mathrm{CNOT}$, so it is $\lambda2^{-h/2}M$ with $M$ over $\mathbb Z[i]$. Hermitian Paulis have entries in $\{0,\pm1,\pm i\}$, so $\frac12(1\pm P)$ is over $\mathbb Q(i)$; postselections and appended $|0\rangle$ are $0/1$ matrices. So $\Lambda=\lambda'2^{-h/2}M'$ with $M'$ over $\mathbb Q(i)$ and $M'v\in\mathbb Q(i)^N$. If $\Lambda v=\kappa CT^{\otimes m}$, then $C^{-1}\Lambda$ is in the class and $C^{-1}\Lambda v=\kappa T^{\otimes m}$; the entries at $0$ and $e_1$ give $e^{i\pi/4}\in\mathbb Q(i)$, false ($\mathbb Q(i)\cap\mathbb R=\mathbb Q$ and $\cos\frac\pi4=\frac{\sqrt2}2$). Needs $m\ge1$, stated. The H-type state $\cos\frac\pi8|0\rangle+\sin\frac\pi8|1\rangle$ (ratio $\sqrt2-1$) is excluded directly and as a Clifford image. Output on more qubits, $C(T^{\otimes m}\otimes|0^j\rangle)$, is excluded too (postselect the $j$ qubits after $C^{-1}$); the Statement could say so, cosmetic.

Scope (wording fix for the card Description and file C4, no card). The obstruction is about $T$ only, and about this map class only. It does **not** exclude exact pull-back from $\mathbb Q(i)$-rational magic targets: the CCZ state $\sum_x(-1)^{x_1x_2x_3}|x\rangle$ has integer amplitudes, and [[S0302]] itself runs through Toffoli gadgets, so the natural companion target $|\mathrm{CCZ}\rangle^{\otimes m}$ is not blocked, nor is any product $(|0\rangle+2|1\rangle)^{\otimes m}$. Whether published lower-bound methods for $T^{\otimes m}$ apply to such targets I cannot check here (no web). So "the published lower bounds for $T^{\otimes m}$ do not transfer back to Dicke layers" should read "cannot be transferred back by an exact map of this class", and the file's "a lower bound for $D^n_3$ has to be intrinsic" should be dropped or marked SKETCH.

## 4 S34134, S34137, S34139; well-posedness of S34135, S34136, S34138

### 4.1 S34134 (face-local cancellation): Correct, Statement needs a notation fix

Proof checked. Pivot coordinates $p_1,\dots,p_D$ make $U\to\mathbb F_2^{\{p_1,\dots,p_D\}}$ a bijection, so for $u\ne0$ the first $i$ with $u_{p_i}=1$ exists and is unique: the $C_i$ partition $U\setminus0$, and each $C_i$ is nonempty, affine, of dimension $D-i$, cut out by the equations $x_{p_1}=\dots=x_{p_{i-1}}=0$, $x_{p_i}=1$. Each $\omega^q\mathbf 1_{C_i}$ is a nonzero image of $\omega^q\mathbf 1_U$ under the projectors $\frac12(1\pm Z_p)$, hence a stabilizer state. The identity $\omega^q\mathbf 1_U-\sum_i\omega^q\mathbf 1_{C_i}=\omega^{q(0)}e_0=e_0$ holds pointwise. Lifted by $|111\rangle_\tau$, every cleaner is supported at weights $\ge4$, so it covers no triple. Checked.

Notation fix (card S34372). The Statement uses $\omega$ undefined, with $q$ $\mathbb Z_4$-valued. In [[S0001]] (Lean note) $\omega=e^{i\pi/4}$ is the $T$ phase, for which $\omega^q$ with $q\in\mathbb Z_4$ is not well defined. The intended reading is $i^{q}$. S34372 restates the card for an arbitrary stabilizer state $s$ with linear support and $s(0)=1$, which is all the proof uses.

Relation to line 31 (not read by line 47). This identity is the sharpness case of the Jamison junk lemma [[S33564]]: if $s_0$ is the only cover of $\tau$, at least $\dim(A_{s_0}\cap F_\tau)$ other terms meet $F_\tau$ (S33564), and S34134 shows that exactly that many suffice on the face. So per face the cleaner count is exactly $D$. The card should cite [[S33564]].

The consequence "per-face accounting cannot force more than linearly many terms" is labelled SKETCH in the file (C5) but stated flat in the card Description. It is a heuristic about a class of proofs that is not defined. It should be marked heuristic (S34372 does so). Its intended content is also visible from S33564's own remark: that charge sums to a linear bound.

### 4.2 S34137 (SC implies superlinear): Correct; conclusion should be S33281

Each term with $|A_j\cap L_3|\le n^{2-\varepsilon}$ covers at most $n^{2-\varepsilon}$ triples, so at least $\theta\binom n3n^{\varepsilon-2}$ such terms exist in an optimal decomposition, whose size is $\chi(D^n_3)$. Then $\binom n3\ge n^3/7$ once $(1-\frac1n)(1-\frac2n)\ge\frac67$, i.e. $n\ge21$. Checked. "In particular [[S34136]]" holds with any smaller exponent; fine.

Duplicate. [[S34136]] restates [[S33281]] (line 15, conjecture): "there is $\epsilon>0$ with $\chi(D^n_3)\ge n^{1+\epsilon}$ for all large $n$", the same statement. Fix: do not adopt S34136, and point both reductions at S33281. Since S34137's Statement names S34136, I give a replacement reduction, **S34370** (same content, `concludes: [S33281]`).

### 4.3 S34139 (triple W product implies superlinear): Correct; same re-pointing

$m=\lfloor n/3\rfloor\ge\frac{n-2}3>\frac n3-1$. Iterating [[S0314]] (restricting a qubit to $|0\rangle$, valid while $3\le n'-1$) gives $\chi(D^n_3)\ge\chi(D^{3m}_3)$. Then $\chi(D^{3m}_3)\ge\chi(W_m^{\otimes3})$ (equal blocks, so [[S3796]] suffices and S34130 is not needed), which is $\ge m^{1+\varepsilon}\ge(\frac n3-1)^{1+\varepsilon}$. Checked. Replacement **S34371** has `concludes: [S33281]` and `uses` [[S3796]].

### 4.4 Well-posedness of the questions

**S34136**: well-posed, but a duplicate of [[S33281]] (above). Not to be adopted.

**S34138**: well-posed; the trivial sandwich $\gamma(m,m)\le\chi(W_m^{\otimes3})\le\gamma(m,m)\lceil m/2\rceil$ checks (3.1). Fix (wording, no card). The card says "if $\gamma(m,m)$ is linear it may well be negative", and the file says "if $\gamma(m,m)$ is linear it could be [true]". The correct statement: $\gamma(m,m)\ge m^{1+\varepsilon}$ implies S34138 at once, so [[S0338]] (equivalently $\gamma(m,m)=\Omega(m^2)$, [[S0320]]) implies it. If $\gamma(m,m)$ is linear, the sandwich $[\Theta(m),\Theta(m^2)]$ decides nothing. S34138 is far weaker than the cubic equivalent of [[S33284]] ($\Omega(m^3)$, i.e. $c^*_3>0$), so it is not a duplicate of anything I found.

**S34135 (SC)**: **well-posed.** Quantifiers: $\exists\varepsilon,\theta,n_0\ \forall n\ge n_0\ \forall$ optimal decompositions, $\#\{x\in L_3:\exists j,\ x\in A_j,\ |A_j\cap L_3|\le n^{2-\varepsilon}\}\ge\theta\binom n3$. Optimal decompositions exist and have nonzero coefficients, so "supports $A_j$" is unambiguous. It is a structural statement about all optimal decompositions, not implied by any rank bound. Three corrections to how the file and card read it:

(a) *Sufficient, not "exactly".* The file says SC "says exactly that this essential junk cannot be cancelled on all but a vanishing fraction of the triple faces" and "is the precise claim that the obstruction does not lift". SC is only a sufficient condition for [[S33281]]. Optimal decompositions dominated by dense terms are compatible with $\chi(D^n_3)\ge n^{1+\varepsilon}$, so the failure of SC would not refute superlinearity. The junk phrasing is an interpretation: $\neg$SC says dense terms alone cover all but $o(\binom n3)$ triples in some optimal decomposition, and their essential junk ([[S34131]]) then cancels. Read "a sufficient structural form of 'the obstruction does not lift'".

(b) *SC also constrains the sieve, not only the Hamming halves (PROVED here).* Let $n$ be large, with $\chi(\mathbf 1_{E_n})=\chi(D^n_3)-2$ (the extreme case allowed by [[S34132]]). Let $\mathbf 1_{E_n}=\sum_{j\le r'}c_js_j$ be optimal. Then $\delta_{n,3}=\frac12\mathbf 1_{\rm odd}-\frac12(-1)^{e_2}\mathbf 1_{\rm odd}-\sum_jc_js_j$ has $r'+2=\chi(D^n_3)$ terms, so it is optimal (no $s_j$ can equal a sieve term, or fewer terms would suffice). The two sieve terms meet $L_3$ in $\binom n3>n^{2-\varepsilon}$ points, so under SC the sparse $s_j$ must cover at least $\theta\binom n3$ weight-3 points. At those points their values cancel, since $\mathbf 1_{E_n}$ vanishes on $L_3$. Hence SC at $n$ implies: *either $\chi(\mathbf 1_{E_n})\ge\chi(D^n_3)-1$, or every optimal decomposition of $\mathbf 1_{E_n}$ has sparse supports covering $\ge\theta\binom n3$ points of $L_3$.* The second alternative looks unnatural ($E_n$ sits at weights $\ge7$). So SC in effect contains the claim that the sieve pair never saves two terms. This is not a defect of well-posedness, but it should be in the card's Description: SC excludes sieve-plus-remainder optima as well as Hamming-half optima.

(c) *"Known constructions satisfy SC with $\theta=1$".* Correct for tilings by the [[S0312]] tile (every term meets $L_3$ in $\le35$ points) and by single-triple terms. But SC quantifies over *optimal* decompositions, and none of these is known to be optimal for large $n$. So this is a consistency check only. Also, at $\varepsilon=1$ "sparse" means meeting $L_3$ in at most $n$ points, not "bounded-size covering terms" (file, section 2).

The reading through [[S34131]] in the card ("a term covering more than $n^{2-\varepsilon}$ triples carries $\ge n^{2-\varepsilon}/32-1$ points of $E_n$ on every face it covers") checks: $2^d\ge|A\cap L_3|>n^{2-\varepsilon}$, and the odd support comes from [[S0316]].

### 4.5 Other items of the file

- C2(d), C3 side claims: checked above. Section 2 items 1–4 (flattening ranks $\le4$, Fourier transform $e_3$, pushforward remarks, NORM-BASED remark): **Unchecked**. They are motivation, not carded, and no verdict depends on them. One spot check: the Schmidt rank of $\delta_{n,3}$ across any cut is at most $4$ ($\sum_{a=0}^3\delta_{A,a}\otimes\delta_{B,3-a}$). Correct.
- Inputs: line 47 cites [[S0351]] for the cubic conjecture and [[S0302]] for transfer, correctly. It read no round-52 files, so it missed [[S33281]] (duplicate), [[S33564]] (Jamison, the lower half of C5), [[S33563]] (the Hamming halves it invokes by name), and [[S3796]] (the equal-block C3).

## 5 Fix cards (`cards-56/`)

- **S34370** (reduction): SC [[S34135]] $\Rightarrow$ [[S33281]], replacing S34137 (same proof, re-pointed from the duplicate S34136).
- **S34371** (reduction): [[S34138]] $\Rightarrow$ [[S33281]] via [[S0314]] and [[S3796]], replacing S34139.
- **S34372** (proposition): the face-local cancellation identity for any stabilizer state with linear support, replacing S34134 (undefined $\omega$; the heuristic consequence is marked as such; cites [[S33564]]).
- Not adopted: S34136 (duplicate of [[S33281]]). Adopt unchanged: S34131, S34132, S34133, S34135, S34138, and S34130 with the citation fixes of 3.1. Description wording for S34133 (3.2), S34135 (4.4(a)–(c)) and S34138 (4.4) as stated above.
- Ids S34373–S34399 unused.

## Hand-back

Referee 56 on line 47 (S34130–S34139). All checks by hand; no numerics, no 2-adic arguments.
- **S34131** (essential junk): **Correct.** $A\cap F_\tau=\mathbf 1_\tau+V_\tau$ with $\dim V_\tau\ge d-3$. $V_\tau$ is even and $|v|/2$ is a quadratic form with alternating polar form $u\cdot v$. Every case of the zero count gives at least $2^{d'-2}$ zeros, so there are at least $2^{d-5}-1$ points of $E$. A pure cover has $d\le3$, and that is attained. Sharper form: no point of $E$ above $\tau$ forces $d\le5$. On the S0312 tile the bound is attained: one point $1^70$ per triple, exactly the point the third tile term cancels. Odd Hamming halves are consistent ($n=7$ vacuous; $n=15$ gives $\ge31$ per line).
- **S34132** (mod-4 barrier): **Correct.** The rank-$\le2$ sieve is S0182 with a sign flip. The barrier is correctly scoped to target values (and the $S_n$ and $Z^{\otimes n}$ symmetries). It does not cap term-class arguments such as HW. File wording: "Equivalently" should be "Also"; at $n=4$ the value 2 needs non-affine support, not S0311; "only E-equations have power" is necessary, not sufficient.
- **S34130**: **Correct, mostly known.** The equal-block case is S3796 (and k=2 is S0320); only unequal blocks for $k\ge3$ are new, by the same proof. No conflict with S33284. Fix the citation: S0373(1) is the single-qubit slice; use the Note 0 projection lemma or a CNOT ladder.
- **S34133**: **Correct** (field obstruction). Fix the scope: it does not exclude pull-back from $\mathbb Q(i)$-rational magic targets (CCZ, $(|0\rangle+2|1\rangle)^{\otimes m}$). "Has to be intrinsic" should be dropped or marked SKETCH.
- **S34134**: **Correct with fixes.** $\omega$ is undefined (it clashes with S0001's $e^{i\pi/4}$); the flat "cannot force more than linear" is heuristic. It is the sharpness case of Jamison S33564. Fix card **S34372**.
- **S34137**, **S34139**: **Correct.** Both conclude S34136, which duplicates S33281. Fix cards **S34370**, **S34371** re-point them (S34371 uses S3796, not S34130).
- **S34135** (SC): **well-posed**, but only sufficient for S33281, not "exactly" the obstruction. PROVED here: SC forces $\chi(\mathbf 1_{E_n})\ge\chi(D^n_3)-1$, or sparse $L_3$-coverage by every optimal decomposition of $\mathbf 1_{E_n}$. So it also excludes sieve-plus-remainder optima. "Known constructions satisfy SC" is a consistency check only.
- **S34136**: well-posed; a duplicate of S33281, do not adopt. **S34138**: well-posed. The card and the file contradict each other on the linear-$\gamma$ case. Correct reading: $\gamma(m,m)\ge m^{1+\varepsilon}$ (so S0338) implies it; linear $\gamma$ decides nothing.
- Unchecked: section 2 items 1–4 of the file (motivation, uncarded).
- File: `attacks/round52-first-rungs/56-referee-47.md`; fix cards `cards-56/` S34370–S34372 (S34373–S34399 unused).
