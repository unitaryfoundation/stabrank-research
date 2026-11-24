# Round 61, referee 09: second check of the wave-1 referee cards

**Status:** done (2026-11-23). Every PROVED claim of the six referee-written cards re-derived by hand. **No card is Wrong and none has a Gap.**
- Correct: S40100, S40160.
- Correct with fixes: S40130 (its small-case gains $G(5)\le\frac{11}4$, $G(6)\le\frac{13}5$ are true but dominated by S39907's $2$ and $\frac85$), S40131 (scope of the Gauss clause), S40161 (both upper bounds improve).
- S40162 (RDS, OPEN): restatement check Correct with fixes. The live range is $0<\eta<1$, not $\le1$. It is plausible to the same degree as GAIN, and it can fail for reasons unrelated to the goal in two ways.
- New cards in `cards-09/`: S40220 (PROVED: $v\le m(q-1)+1<mq$; simplex hulls give $v\le\lceil m/(\lfloor\log_2m\rfloor+1)\rceil Q(m-\lfloor\log_2m\rfloor)$) and S40221 (OPEN: RFSW, $v(m)\ge m^{2+\epsilon}$).
- Strategic: the most promising single target is RDS in its disjunctive form RFSW (for FSW; for GAIN proper, LGAIN itself). Most likely false: Q-BALL's "yes", then TS$_{o(1)}$; among proof-side conjectures, SOFT-LEV.

## 0 Inputs read

- `00-brief.md`, `README.md` (all).
- Referee reports in full: `05-referee-01.md`, `06-referee-02.md`, `07-referee-03.md`. Line 04 report `04-constructions.md` lines 1–30 and 60–187 (§1.3–Hand-back).
- Cards: S40100 (`cards-05/`); S40130, S40131 (`cards-06/`); S40160–S40162 (`cards-07/`); line cards S39903, S39909 (`cards-01/`), S39941, S39942 (`cards-02/`), S39980, S39981, S39983, S39984 (`cards-03/`).
- Round 60: `README.md`; `04-embedding-adversary.md` Hand-back; S39522, S39526 (`cards-04/`).
- Ledger: `INDEX.md` rows 1760–1854 (S4394–S4531); cards S4455, S4476, S4517, S4460, S2303; `TEMPLATE.md`.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`. No Bash, Glob, Grep, web, code or numerics; no 2-adic depth.

Notation as in the brief and S39900: $Q(n)=\mathrm{fs}(|0^n\rangle)$ ($\mathbb Z_4$ phases), $G(m)=\mathrm{fs}(W_m)/Q(m-1)$, $\beta(n)=\mathrm{fs}(B_n)$, $\rho(n)=\beta(n)/Q(n-1)$; $v(m)$, $q(m)$ as in S39984, S40161.

## 1 Verdicts per card

### 1.1 S40100 (cards-05): Correct (PROVED, re-derived)

Inputs: the card, `05-referee-01.md` (all), S39903, S39909, round 60 S39522 and S39526 (`cards-04/`).

**Normalization against S39526.** S39526 asks, for every fixed $J\ge1$, $F_J(m)\le m^{o(1)}\mathrm{fs}(|0^{J(m-2)}\rangle)$. At $J=1$, $F_1(m)$ is the $\mathrm{fs}$ of $W_m|_O$ on the affine space $O$. In coordinates $y=(x_1,\dots,x_{m-1})$ this is $B_{m-1}$, and $\mathbb Z_4$ phases on $O$ are exactly $\mathbb Z_4$ phases in $y$ (rechecked: $x_m=1-p$ with $p\equiv e_1(y)-2e_2(y)\pmod 4$, so $l_mx_m$ is quadratic in $y$; $2b_{im}x_ix_m$ needs $x_m$ only mod 2). So $F_1(m)=\beta(m-1)$ and EMB at $J=1$ is $\rho(m-1)\le m^{o(1)}$, i.e. $\rho(n)\le n^{o(1)}$. The card's EMB$_1$ is exactly S39526 at $J=1$. Note that S39526 quantifies over all $J$, so "not EMB$_1$" implies "not EMB"; the card only uses $J=1$, which is fine.

**Sandwich used** (S39906(a), re-derived). Restriction to $O$ gives $\beta(m-1)\le\mathrm{fs}(W_m)$. Extending $y$-phases and writing $W_m=\frac12(1-(-1)^{|x|})\sum_j\psi_j(y)$ gives $\mathrm{fs}(W_m)\le2\beta(m-1)$. With $Q(m-2)\le Q(m-1)\le2Q(m-2)$ (the last from $\delta_0^{(n)}=\frac12(1+(-1)^{x_n})\delta_0^{(n-1)}$):
$$\tfrac12\rho(m-1)\le G(m)\le2\rho(m-1).$$

**(a)** $\rho(n)\ge\frac12G(n+1)\ge\frac12(n+1)^\eta\ge\frac12n^\eta$ for $n+1\ge m_0$. This contradicts $\rho(n)\le n^{o(1)}$. Correct.

**(b)** The $m_k$ are distinct integers, so $m_k\to\infty$ and the maximal $k$ with $m_k\le m$ exists for $m\ge m_1$. Then $m<m_{k+1}\le Cm_k$. Monotonicity of $\mathrm{fs}(W_\cdot)$: $W_m|_{x_m=0}=W_{m-1}$ and phases restrict to phases. $Q$ is monotone by restriction. So
$$\mathrm{fs}(W_m)\ge\mathrm{fs}(W_{m_k})\ge m_k^\eta Q(\lceil cm_k\rceil)\ge (m/C)^\eta Q(\lceil cm/C\rceil).$$
Correct. Since $C^{-\eta}m^\eta\ge m^{\eta'}$ for large $m$ and every $\eta'<\eta$, bounded-gap LGAIN$_{\eta,c}$ gives LGAIN$_{\eta',c/C}$ (S39903's form, "all large $m$"). The Meaning's "LGAIN is closed under bounded gaps" is right.

**(c)** $G(m)\le2\rho(m-1)\le m^{o(1)}$; then $Q(m-1)=\mathrm{fs}(W_m)/G(m)\ge m^{2+\epsilon-o(1)}$. Correct.

**Meaning, checked.**
- The no answer to EMB$_1$ is "$\exists\eta>0$: $\rho(n)\ge n^\eta$ infinitely often". Correct negation of $\rho(n)\le n^{o(1)}$. It gives $\mathrm{fs}(W_m)\ge m^{2+\eta-o(1)}$ only infinitely often (through $G\ge\rho/2$ and S2303), which is not FSW. So "GAIN$_\eta$ is the eventual form of the no answer" is right: GAIN$_\eta$ ⇒ no, and the converse is not known.
- $G\asymp\log m$ is compatible with both GAIN$_\infty$ and EMB$_1$ (then $\rho\le2G=m^{o(1)}$), so GAIN$_\infty\not\Rightarrow\neg$EMB$_1$ by any argument that is valid in that world. "No known implication" is the correct wording.
- Range $0<\eta<1$: $\lfloor m/2\rfloor+2<m$ for $m\ge5$. Correct.

**Minor fixes (no Statement change).**
1. `uses` should add S39601 (the range in the Meaning) and S39526 should move from `related` to `uses`, since EMB$_1$ is defined through it.
2. (b) silently uses $\lceil cm/C\rceil\le\lceil cm_k\rceil$; say so. (Cosmetic.)
3. Relation to S39526's own Readings: S39526 says "No, with $\rho_J\ge m^\eta$, gives only $\chi(W_m^{\otimes J})\ge2^{-J}m^\eta$". At $J=1$ that is vacuous ($\chi(W_m)=\lceil m/2\rceil$, S0030). So S39526's "no" reading is uninformative at $J=1$, and S40100(a) is what gives it content: it is the *full-support* content (FSW, infinitely often), not tower rank. Worth one line in the Meaning.

Verdict: **Correct** (cosmetic fixes 1–3).

### 1.2 S40130 (cards-06): Correct with fixes (PROVED, re-derived)

Inputs: the card, `06-referee-02.md` (all), S39941, S39942, S39907 (via `05-referee-01.md` §1.1), S4483.

**(a), any read set, no isolation.** Re-derived.
- $\mathrm{aff}(S')$ is the set of odd vectors supported in $S'$: a flat of codimension $m+1-|S'|$. Two such hulls for disjoint $S',S''$ meet only in a vector supported in $S'\cap S''=\emptyset$, i.e. in $0$, which is not odd. So hulls are disjoint.
- $f_2=\frac12(1+i^{|x|+3})$ is 2 phases ($i^{|x|}$ is a linear $\mathbb Z_4$ phase). On odd $x$: $|x|\equiv1$ gives $i^4=1$, $f_2=1$; $|x|\equiv3$ gives $i^6=-1$, $f_2=0$.
- $p_R(w)=\prod_{s\le R}(1-\frac{w-1}{4s})$: $p_R(1)=1$, $p_R(4s+1)=0$ for $1\le s\le R$. As a function of the bits of $S'$ it has degree $\le R$; each monomial $x_T=2^{-|T|}\prod_{i\in T}(1-(-1)^{x_i})$ lies in the span of characters with support in $T$. So $\binom{|S'|}{\le R}$ characters suffice.
- On $U\cap\mathrm{aff}(S')$ (odd, supported in $S'$, so $|x|=|x_{S'}|$), $\mathbf 1_Af_2p_R$ is $1$ at weight 1, $0$ at weight $\equiv3$, $0$ at $5,\dots,4R+1$, and heavier weights $\equiv1$ are absent by the definition of $R(S')$. The units in the trace are exactly $e_i$, $i\in S'$.
- Summing: a point of $U$ lies in at most one hull. A point of $U$ in no hull is not a unit, because **every** unit in $U$ has its index in $S(U)=\bigsqcup S_j$ and so lies in its own hull. This is the only place S39942 used isolation, and here it is replaced by the definition of $S(U)$. **"Isolation is not needed" is correct.**
- Flat form: with $M_F=L+\langle b_F\rangle+\vec F$, the greedy $V'$ has $V'\cap M_F=0$. If $a+v=b_F+f$ with $a\in\mathrm{aff}(S')\subseteq L$, then $v\in M_F$, so $v=0$. Codimension $\le D+2+\lfloor\log_2N\rfloor$ and $\le m+1-|S'|$ (as $\dim V'\ge0$). The base point $b_F$ need not be a unit. Correct.
- Pricing: an affine flat of codimension $c$ costs $Q(c)$ phases (S4483; affine changes of coordinates preserve $\mathbb Z_4$-quadratic phases since $a\oplus b\equiv a+b-2ab$ mod 4). Products of phases are phases. Correct.

**(b).** Singletons are clean ($\mathrm{aff}\{i\}=\{e_i\}$), cost $Q(m)\le2Q(m-1)$; groups with $|S_j|\ge2$ cost $c(S_j)Q(m+1-|S_j|)\le2\binom{|S_j|}{\le R}Q(m-1)$. Minimizing over partitions gives $2\kappa(U)Q(m-1)$. Pairs: $\mathrm{aff}\{a,b\}=\{e_a,e_b\}$, always clean, cost $Q(m-1)$; so $(\lfloor s/2\rfloor+2(s\bmod2))Q(m-1)$. Clean case, one group: $Q(m+1-s)$. All correct.
- $\kappa(U)\le\chi(\mathcal H_U)$ (colour classes have $R=0$) holds for the generalized heavy hypergraph (edges $B\subseteq S(U)$, $|B|\ge5$, $\equiv1$ (4), $e_B\in U$). So "GAIN$_\eta$ via $U$ needs $\chi(\mathcal H_U)\ge m^\eta/2$" is right.

**(c).** Flat form with $N=t$; isolation gives $S(U_{\mathcal F})=S$, so $\kappa(U_{\mathcal F})=\kappa(\mathcal F)$; then $Q(D+\ell)\le Q(D)Q(\ell)$ and $Q(\ell)\le7^{(\ell+5)/6}\le7^{7/6}t^{\log_27/6}$ with $7^{7/6}=9.68$: $2\cdot9.68\le20$. Correct.

**(d), identities checked by hand.**
- Groups of four: $\mathrm{aff}(S')=\{e_a,e_b,e_c,e_d$ and the four weight-3 sums$\}$, $R=0$, $c=2$, codimension $m-3$; $\mathbf 1_{\mathrm{aff}(S')}f_2$ is 1 on the units and 0 on the weight-3 points. Remainders: singleton $Q(m)$; pair $Q(m-1)$; triple ($\mathrm{aff}$ has $e_a+e_b+e_c$, $R=0$, $c=2$, codim $m-2$) $2Q(m-2)$. Correct.
- $m=3$: $2Q(1)=4=\mathrm{fs}(W_3)$ (S39907), tight. $m=4$: $\mathbf 1_Of_2=\frac14\sum_k i^{k(|x|-1)}=f_4=W_4$ (I multiplied out: coefficients $1,-i,-1,i=i^{-k}$), $2Q(1)=4=\mathrm{fs}(D^4_1)$, tight. $m=5$: $\mathbf 1_{\{x_5=0,\,x_1+\dots+x_4=1\}}f_2+\delta_{e_5}$, cost $2Q(2)+Q(5)=4+Q(5)$. $m=6$: $\{1..4\}$ costs $2Q(3)=8$, the pair $\{5,6\}$ (indicator of $\{x_{1..4}=0,\ x_5+x_6=1\}$, codim 5) costs $Q(5)$. $m=8$: two groups of four, $4Q(5)=\frac82Q(5)$. All correct.
- Arithmetic: $G(5)\le(4+Q(5))/Q(4)\le11/4$ uses $Q(5)\le7$, $Q(4)=4$; $G(6)\le1+8/Q(5)\le13/5$ uses $Q(5)\ge5$. Correct.

**Fix (substantive, Description/Meaning only).** The small-case gains in (d) are **dominated by known bounds**. Line 01 (S39907, confirmed by referee 05) has $\mathrm{fs}(W_5)\le2\beta(4)=8$ and $\mathrm{fs}(W_6)\le2\beta(5)=8$, i.e. $G(5)\le2$ and $G(6)\le\frac85$. I re-derived both: $B_n=[\mathrm{maj}(y_1,y_2,y_3)=0]\cdot B_{n-2}(y_1\oplus y_2\oplus y_3,y_4,\dots)$ with $[\mathrm{maj}=0]=\frac12(1+(-1)^{e_2(y_1,y_2,y_3)})$, so $\beta(n)\le2\beta(n-2)$, $\beta(4),\beta(5)\le4$; and $\mathrm{fs}(W_m)\le2\beta(m-1)$ via $\mathbf 1_O=\frac12(1-(-1)^{|x|})$. So "$G(5)\le\frac{11}4$, $G(6)\le\frac{13}5$" are true but not new information, and the referee's "for line 04" framing should say so. The ball splitting also beats (d) at $m=7$ ($16$ against $8+2Q(5)\ge18$) and $m=8$ ($2\beta(7)\le16$ against $4Q(5)\ge20$). Asymptotically (d) wins, since $\frac m2Q(m-3)\le m\,2^{0.468m+O(1)}$ against the tower $2^{m/2+O(1)}$. The comparison "at least as good as S39601(a) for every $m$" is right.

**Fix (cosmetic).** For LGAIN at normalisation $Q(cm)$ the AND branch returns: through $U$, LGAIN needs $\kappa(U)\ge m^\eta Q(\lceil cm\rceil)/(2Q(m-1))$, which is $\le1$ whenever $Q(m-1)\ge m^\eta Q(cm)$. The Meaning's "no AND alternative" holds for GAIN$_\eta$ only; say so.

Verdict: **Correct with fixes** (Description only; Statement stands).

### 1.3 S40131 (cards-06): Correct with fixes (PROVED, re-derived)

Inputs: the card; `06-referee-02.md` §1.7; ledger S4455, S4476, S4517 (rows 1783, 1802, 1842 of `INDEX.md`, then the card files).

**(a)** S4517's Statement is already a target-free assertion: some list of at most $1.28(\frac{n^2}2+\frac32n+2)+1$ phases has **no** stabilizer state orthogonal to all of its members. A stabilizer certificate against any $f$ on any $U$ is in particular such a state (supported in $U$ only shrinks the class). So no certificate exists for that list, for any target. Correct. S4517's own Description already says "for every target"; (a) is a restatement of S4517 in the card's language, not a new fact.

**(b)** Re-derived. $\Pi=\prod_l\frac12(1-P_l)$ for commuting Hermitian signed Paulis is an orthogonal projector. Then
$$0\ne\|\Pi f\|^2=\langle f,\Pi f\rangle=\sum_x\overline{f(x)}\,\langle\delta_x,\Pi f\rangle=\sum_x\overline{f(x)}\,\langle\Pi\delta_x,f\rangle,$$
so some $x$ with $f(x)\ne0$ has $\langle\Pi\delta_x,f\rangle\ne0$. Each factor $\frac12(1-P)$ maps a stabilizer state to 0, to itself, or to a (rescaled) stabilizer state, so $\Pi\delta_x$ is a nonzero stabilizer state, and $\langle\Pi\delta_x,\phi\rangle=\langle\delta_x,\Pi\phi\rangle=0$. Correct. This is the one genuinely new step: S4455 needed $\Pi\delta_0$ itself, which is a stabilizer state only because the target is.
- "Hermitian" should be stated: the card says "signed Paulis", which must mean signs $\pm1$ (for $\pm i$ the factor is not a projector).

**(c)** Trivially correct: a Gauss cover is by definition a family with $\sum_x\rho\phi\ne0$ for some member, for every $\rho\in\mathcal P_m$. For $W_m$ the test identity is $\sum_i\rho(e_i)=\sum_lc_lG(\rho\phi_l)$. Size bound is S4476's.

**(d)** The caps: (a) gives $0.64m^2+O(m)$; (b) reduces to (a); (c) gives $\mathrm{cov}(m)\le0.66m^2+O(m)$. A superset of a certificate-free list is certificate-free, so for every $s$ above the cap some $s$-list defeats the method. FSW and GAIN$_\eta$ need $s\ge m^{2+\eta-o(1)}$, so these methods cannot reach them. Correct.

**Fixes.**
1. Scope of (c) for $\mathrm{fs}_U$. A Gauss test uses the functional $\sum_x\rho(x)\,\cdot$ over all of $\mathbb F_2^m$, which is not a valid certificate for $\mathrm{fs}_U$ when $U\ne\mathbb F_2^m$ (the identity holds only on $U$). The valid analogue $\rho\mathbf 1_U$ is a stabilizer state when $U$ is a flat (then (a) covers it), but for general $U$ it is neither a phase nor a stabilizer state and no target-free bad list is proved. So (d) should read: "stabilizer certificates and Pauli eliminators, for $\mathrm{fs}$ and every $\mathrm{fs}_U$; Gauss tests, for $\mathrm{fs}$ and for flat $U$". The conclusion about FSW and GAIN is unaffected (they concern $\mathrm{fs}$).
2. Novelty: (a) and the S4455 threshold are S4517/S4455 read with the target left free (S4517's Description says so). The new content is (b) for non-stabilizer targets and the observation that (c) applies to $W_m$. The title is fine.
3. Meaning, third escape: "relative arguments" should be said precisely. A relative proof of GAIN, say "from an $s$-term decomposition of $W_m$ build a decomposition of $\delta_0^{(m-1)}$ with $s/m^\eta$ terms", uses the hypothesis $W_m\in\mathrm{span}\,\Phi$, so it is the second escape. The three escapes are not disjoint.

Verdict: **Correct with fixes** (scope wording only).

### 1.4 S40160 (cards-07): Correct, cosmetic fixes (PROVED, NORM-BASED, re-derived)

Inputs: the card; `07-referee-03.md` (all); S39980, S39981, S39984 (`cards-03/`); ledger S4460, S2303.

**(a)** Re-derived on $\mathbb F_2^n$.
- $P$: $\|g\|_\infty^2\le\sum_x|g(x)|^2=2^n\mathbb E|g|^2$, and $\max\ge$ mean, so $1\le P\le2^n$.
- $1/F_{\rm fs}$: $F_{\rm fs}\le1$ by Cauchy–Schwarz. The $2^n$ characters $(-1)^{z\cdot x}=i^{2z\cdot x}$ are phases and orthonormal for $\mathbb E\bar fg$, so $\sum_z|\mathbb E\bar\chi_zg|^2=\mathbb E|g|^2$ and $F_{\rm fs}\ge2^{-n}$.
- Extents: $\|\mathrm{diag}\,g\|_{\rm op}=\|g\|_\infty\le\Lambda_C(\mathrm{diag}\,g)\le\Lambda_{\rm fs}(g)\le\sum_z|\hat g(z)|$ (triangle inequality; phases are diagonal Cliffords; characters are phases), and $(\sum_z|\hat g(z)|)^2\le2^n\sum_z|\hat g(z)|^2=2^n\mathbb E|g|^2$. So $1\le P\le R_C\le R_{\rm fs}\le R_{\rm W}\le2^n$.
- At $h=\delta^{(c)}_0\otimes\mathbf 1=2^{-c}\sum_{z\in\mathbb F_2^c}\chi_z$: $\|h\|_\infty=1$, $\mathbb E|h|^2=2^{-c}$, all three extents are $1$ (upper by the expansion, lower by $\|h\|_\infty$). For the fidelity, $|\mathbb E\bar\varphi h|=2^{-c}|\mathbb E_y\bar\varphi(0,y)|\le2^{-c}$ with equality at $\varphi=1$, so $F_{\rm fs}(h)=2^{-c}$. All five equal $2^c$. Correct.

**(b)** $c=\lceil\log_2R(g)\rceil\in[0,n]$. $\mathrm{fs}(h)=Q(c)$ exactly (pull back for $\le$; restrict to $\{x_{c+1}=\dots=x_n=0\}$ for $\ge$). Then $\beta(Q(c))\ge R(h)=2^c\ge R(g)$, so the minimum is at most $Q(c)$. No monotonicity of $\beta$ is needed. Correct.

**(c)** Rescaling $\varphi_j\mapsto\overline{\varphi_j(x)}\varphi_j$ keeps phases ($\varphi_j(x)\in\mu_4$ up to the global constant) and conjugates $G$ by a diagonal unitary. S4460(c),(a) give $P(g)\le K_V(x)=\mathbf 1^*G'^{-1}\mathbf 1\le s/\lambda_{\min}$. Frame bound: $\sum_j|\mathbb E\bar\varphi_jg|^2=\|Gc\|^2=c^*G^2c\ge\lambda_{\min}c^*Gc=\lambda_{\min}\mathbb E|g|^2$, and each term is $\le F_{\rm fs}(g)\mathbb E|g|^2$. Correct.

**Consequences, checked.** For $W_m$: $P=1/F_{\rm fs}=2^m/m$, so $c=\lceil m-\log_2m\rceil\le m-1$ and the cap is $Q(m-1)$: gain $\le1$. Extents: $c\le m$, cap $Q(m)\le2Q(m-1)$. Correct.

**Fixes (cosmetic).**
1. Consequences, first bullet. "$\lambda_{\min}$ over optimal decompositions" is capped only when the $\lambda_{\min}$ bound is proved for a class that contains the point pullbacks $\delta^{(c)}_0\otimes\mathbf 1$ (hypothesis of (b)). A $\lambda_{\min}$ bound proved only for decompositions of $W_m$ (or of a class avoiding the pullbacks) is a class-restricted envelope, which S39981's Scope already lists as uncovered. Say so.
2. Dependent lists: an envelope stated for all $s$-lists must pass to a basis of the span (size $\le s$), so take $\beta(s)=\max_{s'\le s}s'/\Lambda(s')$. One line.
3. (c): write $\mathbf 1^*G^{-1}\mathbf 1$ (complex Gram).
4. Novelty: (a)–(b) generalize the proof of S39981(b) from $W_m$ to every target; the card says this ("the reason behind S39981"). Fine.

Verdict: **Correct** (fixes 1–3 cosmetic).

### 1.5 S40161 (cards-07): Correct with fixes (PROVED, NORM-BASED, re-derived)

- **(a)** $q\le v$: translate a span attaining $v$ by $e_1$; translation maps a $\mathbb Z_4$ phase to a constant times a phase (substitute $x_1\mapsto1-x_1$ in the lift), preserves $\mathbb E|g|^2$ and moves $K_V$. $v\le mq$: the sum of the $m$ translates $V_0(\cdot+e_i)$ has $K(e_i)\ge K_{V_0}(0)$ by monotonicity (S4460(a)). Correct.
- **(b)** $K_V(0)\le\mathcal B(s)$ by S2303(2), so $\mathcal B(q)\ge2^m/m$, i.e. $144\,q\log_2(2q)\ge d^2$, $d=m-\log_2m$. If $q<d^2$ then $\log_2(2q)\le1+2\log_2m$ and $q\ge d^2/(288\log_2m+144)$. Upper: $\delta^{(c)}_0\otimes\mathbf 1$, $c=m-\lfloor\log_2m\rfloor$, ratio $2^c\ge2^m/m$, cost $Q(c)$. Correct.
- **(c)** $\delta_0^{([m]\setminus B)}\otimes\mathbf 1_B$ is 1 at each $e_i$, $i\in B$; mean square $2^{|B|-m}$; ratio $2^{m-|B|}\ge2^m/m$ for $|B|\le\log_2m$; cost $Q(m-|B|)\le Q(m-1)$. Correct.
- Consequence $q\ge v/m\ge m^{\eta-1}Q(m-1)$: correct.

**Fixes.**
1. **Both upper bounds improve** (new card S40220, PROVED). Multiply $V_0$ by $\bar\varphi_1$ (a phase; $|g|$ and $K$ unchanged) so that it contains $\mathbf 1$; all translates then share $\mathbf 1$, so $v(m)\le m(q(m)-1)+1<m\,q(m)$. And the simplex hull $\mathrm{aff}\{e_i:i\in B\}$ (dimension $|B|-1$, $|B|-1\le\log_2m$) serves $\lfloor\log_2m\rfloor+1$ units at cost $Q(m-\lfloor\log_2m\rfloor)$, since units are affinely independent and $\mathbf 1_{\mathrm{aff}(B)}$ has ratio $2^{m-|B|+1}$. So $v(m)\le\lceil m/(\lfloor\log_2m\rfloor+1)\rceil\,Q(m-\lfloor\log_2m\rfloor)$, better than (c) in both factors.
2. The Meaning's "No norm argument can prove that without an upper bound on $Q$" is a READING (SKETCH), not proved: label it.
3. The "fail without hurting the goal" sentence is right ($q\ge m^{2-o(1)}$, so $Q(m-1)>m^{1-\eta}q$ forces $Q(m-1)\ge m^{3-\eta-o(1)}$ and $\mathrm{fs}(W_m)\ge Q(m-1)$).

Verdict: **Correct with fixes** (Description only).

### 1.6 S40162 (cards-07, OPEN, NORM-BASED): restatement check Correct with fixes

**Bullets re-derived.**
- *Gives FSW directly:* $W_m\in V$ gives $K_V(e_i)\ge|W_m(e_i)|^2/\mathbb E|W_m|^2=2^m/m$, so $v\le\mathrm{fs}(W_m)$; with S40161(b), $\mathrm{fs}(W_m)\ge m^\eta(m-\log_2m)^2/(288\log_2m+O(1))$, FSW$_\epsilon$ for $\epsilon<\eta$, never passing through $Q$. Correct.
- *Weaker than SOFT-LEV:* $q(m)\le Q(m-\lfloor\log_2m\rfloor)\le Q(m-1)$. Correct.
- *Does not give GAIN:* right as "not known". Addition: it does give LGAIN in the world where FSW is in doubt. If $Q(n)\le n^{2+\eta/2}$ for large $n$, then $\mathrm{fs}(W_m)\ge m^{2+\eta-o(1)}\ge m^{\eta/2-o(1)}Q(\lceil cm\rceil)$. So for FSW it is as good as LGAIN.
- *Live range:* **wrong at the endpoint.** $\eta=1$ is excluded too: $v(m)\le m(q(m)-1)+1<m\,q(m)$ (S40220). The live range is $0<\eta<1$, the same correction referee 05 made for S39901.
- *Not pinned, not capped:* correct. The affine-spread remark is right and sharp: units are affinely independent, so a flat of dimension $d$ with $2^d\le m$ holds at most $d+1$ of them, and the simplex hull attains $d+1$ (S40220).
- *S4484:* correct. The only consistency cap is $v<mq$, which is what fixes the range.
- *Mod-4:* $f_4$ has mean square $\approx\frac14$, ratio $\approx4$. Correct.
- *Unit Gram form:* with $\hat e_i=2^{m/2}\delta_{e_i}$ (unit vectors for $\mathbb E$), $\langle\hat e_i,P_V\hat e_i\rangle=\sum_k|\mathbb E\bar u_k\hat e_i|^2=2^{-m}K_V(e_i)$. And $\hat w\in V$ iff $\langle\hat w,P_V\hat w\rangle=1$ iff $M\hat w=\hat w$. Correct. Note that any unimodular twist $\sum_i\omega_i\delta_{e_i}\in V$ already gives $M_{ii}\ge1/m$, so $v(m)\le\min_{|\omega_i|=1}\mathrm{fs}(\sum_i\omega_i\delta_{e_i})$, with arbitrary complex $\omega_i$, not only $\mu_4$-twists.

**Is it plausible? (SKETCH.)** As plausible as GAIN, and the evidence is of the same kind.
- Every known construction serves at most about $\log_2m+1$ units per span of cost about $q(m)$: translates (one unit), simplex hulls and robust hulls (up to $\lfloor\log_2m\rfloor+1$, S40220). That gives $v/q\le m/\log_2m$ only under "robust point cost depends only on effective dimension $m-\log_2m$", which S40220(a) shows is the natural comparison (every block costs at least $q(m)$).
- Serving $t\gg\log m$ units with one function needs cancellation: a function $h$ on the hull with $|h(e_i)|\ge1$ at $t$ units and $\ell^2$ mass $\le m$, i.e. an $\ell^2$-approximate twisted $W_t$ with relative error $O(m/t)$. The weight-window class of S39944 fails robustly too: $f_4\,p(|x|)$ with $p(1)=1$ and mass $\sum_{w\equiv1(4)}\binom mw|p(w)|^2\le m$ needs $|p(w)|\le2^{-m/2+O(\log m)}$ at the $\approx\sqrt m/2$ weights $\equiv1$ (4) with $|w-\frac m2|\le\sqrt m$. Lagrange interpolation from $R+1$ of them gives $|p(1)|\le2^{O(\sqrt m\log m)-m/2}$ when $R<\sqrt m/2$, so $\deg p\gtrsim\sqrt m/2$ and the class costs $m^{\Omega(\sqrt m)}$ characters.
- No obstruction either: point-extremal scalars are blind to it (S40160).

**Could it fail for reasons unrelated to the goal?** Yes, in two ways.
1. *Robust AND.* If $q(m)\ge m^{2+\epsilon}$, FSW already holds ($\mathrm{fs}\ge v\ge q$), and RDS may fail there without consequence. This is the analogue of GAIN failing where $Q$ is superquadratic. The fix is the disjunctive form RFSW, $v(m)\ge m^{2+\epsilon}$ (new card S40221, OPEN): implied by RDS and by robust AND, and it implies FSW.
2. *Diagonal relaxation.* $v$ may be far below $\mathrm{fs}(W_m)$: the per-unit servers may be cheap approximate twisted $W$'s with arbitrary complex twists while the exact $W_m$ is expensive. Then RDS fails while GAIN and FSW hold. Nothing known rules this out. It is the price of the norm language and cannot be removed inside it.

Neither failure mode is a circularity: RDS is not a growth statement, not pinned, and not a restatement of FSW (S40162's own checks hold).

Verdict: **restatement check Correct with fixes** (live range $0<\eta<1$; add the two failure modes and S40221).

## 2 Strategic note

### 2.1 The three routes have one common cheap mechanism (PROVED pieces, SKETCH synthesis)

In each route the known cheap side is "a flat serves exactly the units it contains", priced by $Q$ of its codimension:
- **Direct sum** (S40130): clean hulls and groups of four with $f_2$ serve units at rate $\frac12$ per $Q(m-3)$; every read-set argument certifies at most $2\kappa(U)Q(m-1)$, so a GAIN proof must read a set whose heavy hypergraph has chromatic number $\ge m^\eta/2$.
- **Norms** (S40160, S40220): point-extremal scalars are capped at $Q$ of the ambient dimension. For the one uncapped object, leverage at the units, simplex hulls serve $\lfloor\log_2m\rfloor+1$ units per span of cost $Q(m-\lfloor\log_2m\rfloor)$, and translates share the constant phase.
- **Translate sharing** (S40024): terms with invertible polar matrix cost $\ge\lceil m/2\rceil$; cheap terms are Pauli eigenvectors (degenerate, flat-like), and on the tower and on products the loss is linear.

So every route reduces to the same core: **can a cancellation mechanism (non-flat functions) serve $m^{1-o(1)}$ affinely spread unit problems at the price of $m^{o(1)}$ points?** GAIN says no for exact decompositions, RDS says no for robust leverage, and TS$_{o(1)}$ says yes through translates. No route has a lever on this core; the round's barriers only say where it is not.

### 2.2 Map of the six candidates (arrows PROVED)

- UNIT-SEP$_\eta$ ⇒ GAIN$_\eta$ ⇒ LGAIN ⇒ FSW.
- SOFT-LEV$_\eta$ ⇒ GAIN$_\eta$; SOFT-LEV$_\eta$ ⇒ RDS$_\eta$ ⇒ RFSW (S40221) ⇒ FSW; SOFT-LEV$_\eta$ ⇒ $q(m)\ge m^{\eta-1}Q(m-1)$.
- Q-BALL "yes" ⇒ $G\le2$ ⇒ not GAIN$_\infty$; TS$_{o(1)}$ ⇒ $G\le m^{o(1)}$ ⇒ not GAIN$_\eta$. Neither refutes LGAIN or FSW: both leave "$Q$ grows fast" open.
- RDS and GAIN: no implication either way. RDS gives LGAIN when $Q(n)\le n^{2+\eta/2}$ (§1.6).
- Live ranges: GAIN, UNIT-SEP, SOFT-LEV and RDS are possible only for $0<\eta<1$ (S39601(a), S39983, S40220). LGAIN is not limited this way, since $Q(m-1)/Q(\lceil cm\rceil)$ may itself be a large power of $m$.

### 2.3 Most promising single target: RDS, in its disjunctive form RFSW (S40221)

Reasons.
1. **No proved barrier touches it.** S40130 caps read-set arguments (RDS is global); S40131 caps absolute certificates (RDS is a norm statement); S40160 caps point-extremal scalars (leverage at $m$ affinely independent points is not one); S39982 pins only threshold $2^m$ (RDS uses $2^m/m$). LGAIN is also untouched by barriers, but only because it is a statement, not a method. Every concrete method tried for it this round either lands in a capped class or, on the canonical read set $O$, is the whole problem again (S39943(e)).
2. **It lives where the only superlinear bounds on $Q$ live.** Sinha–Lovitz is a robust peak bound. RDS asks for the multi-point version of exactly that bound, and the robust side $q(m)$ is controlled by the same theorem (S40161(b)).
3. **It compares like with like.** Unlike SOFT-LEV it contains no robust-versus-exact comparison. In the RFSW form it also cannot fail in the robust-AND world (§1.6, failure mode 1).
4. **It gives what GAIN is for.** RFSW ⇒ FSW with no detour through $Q$, and RDS ⇒ LGAIN exactly in the world where FSW is in doubt.

Caveats. It is not a GAIN statement. And it can fail through cheap approximate twisted $W$'s while GAIN holds (failure mode 2); robust relaxations are typically *easier* for the adversary, so RDS is somewhat less likely to be true than GAIN. If one insists on GAIN/LGAIN proper, the target is **LGAIN itself** (S39903): UNIT-SEP and SOFT-LEV are strictly stronger in form and add no lever, and S40100(b) shows LGAIN is already closed under bounded gaps, so it has no cheaper relative.

The concrete first question for RDS is whether one robust span can serve $\omega(\log m)$ spread units at cost $O(q(m))$, i.e. whether S40220's $\lfloor\log_2m\rfloor+1$ per block is beaten by any cancellation function (OPEN).

### 2.4 Most likely false: Q-BALL (the "yes" answer, S39909)

- It is an exact equality $\beta(n)=Q(n-1)$ at every $n$; one $n$ with a single extra phase kills it.
- It is far stronger than the refutation of GAIN: it forces $G\le2$ for all $m$, while even a world with $G=m^{o(1)}$ need not satisfy it.
- Every natural construction class loses at least $\Theta(m)$ or exponentially: quadric products $2^{0.032N}$ (S40022), block recursions $\ge$ the number of blocks (S40023), translates on full-rank terms $\lceil m/2\rceil$ and on the tower $m/4$ (S40024), groups of four $\frac m2Q(m-3)/Q(m-1)$ (S40130(d)).
- Its only evidence lies at $n\le5$, where $Q$ equals the tower and the mod-4 coincidences hold (referee 05 §2).

Runners-up.
- **TS$_{o(1)}$** (S40025) is the next most likely false. It needs near-optimal point decompositions in which almost all terms are degenerate with cheap column states on every coordinate restriction; the tower and products fail linearly (S40024(d), SKETCH for products).
- **SOFT-LEV** (S39984) is the most likely false of the statements meant to *prove* GAIN. It is the strongest of them and carries the comparison $q(m)\ge m^{\eta-1}Q(m-1)$, which can fail for reasons unrelated to the goal (S40161).

## 3 Fixes

No Statement needs to change, so nothing is superseded. All fixes go to Descriptions, Meanings or History; the coordinator applies them. I edited no other agent's file.

- **G1 (S40100, cosmetic).** Move S39526 from `related` to `uses` and add S39601 (range). In (b), note $\lceil cm/C\rceil\le\lceil cm_k\rceil$. Add to the Meaning: S39526's own "no" reading ($\chi(W_m)\ge m^\eta/2$) is vacuous at $J=1$, so S40100(a) is what gives the no answer content there, and that content is full-support (FSW infinitely often), not tower rank.
- **G2 (S40130, substantive, Meaning and the referee 06 framing).** The small-case gains of (d) are true but **dominated** by S39907: $G(5)\le2$ and $G(6)\le\frac85$ from the ball splitting $\mathrm{fs}(W_m)\le2\beta(m-1)$, $\beta(4)=\beta(5)=4$. The splitting also beats (d) at $m=7,8$. Replace "$G(5)\le\frac{11}4$, $G(6)\le\frac{13}5$ (for line 04)" by "(d) is tight at $m=3,4$ ($\mathrm{fs}(W_3)=\mathrm{fs}(W_4)=4$), is at least as good as S39601(a) for every $m$ and beats the ball splitting for large $m$, but not at $5\le m\le8$; the best known small values are S39907's." The README line for referee 06 repeats the dominated values; fix it there too.
- **G3 (S40130, cosmetic).** "No AND alternative" holds at normalisation $Q(m-1)$ (GAIN). For LGAIN through a read set the requirement is only $\kappa(U)\ge m^\eta Q(\lceil cm\rceil)/(2Q(m-1))$, so the AND branch returns.
- **G4 (S40131).**
  - Scope of (c) and (d): the Gauss test applies to $\mathrm{fs}$ and to flat read sets (via (a)), not to $\mathrm{fs}_U$ for general $U$.
  - "Signed Paulis" means signs $\pm1$.
  - Novelty: (a) and the S4455 threshold are S4517/S4455 with the target left free; the new step is (b) for non-stabilizer targets.
  - The third escape ("relative") overlaps the second (it uses $W_m\in\mathrm{span}\,\Phi$).
- **G5 (S40160, cosmetic).** In Consequences, state that $\lambda_{\min}$ bounds over optimal decompositions are capped only when proved for a class containing the point pullbacks; otherwise they are class-restricted envelopes (S39981 Scope). Pass dependent lists to a basis ($\beta(s)=\max_{s'\le s}s'/\Lambda(s')$). Write $\mathbf 1^*G^{-1}\mathbf 1$.
- **G6 (S40161).** Add the improved bounds of S40220 to the Description. Label "No norm argument can prove that without an upper bound on $Q$" as READING (SKETCH).
- **G7 (S40162).** "Live range $0<\eta\le1$" should read $0<\eta<1$, because $v\le m(q-1)+1<mq$ (S40220). Add both failure modes of §1.6, point to RFSW (S40221) as the disjunctive form, and note that RDS gives LGAIN when $Q(n)\le n^{2+\eta/2}$. In the unit Gram bullet, note that any unimodular complex twist $\sum\omega_i\delta_{e_i}\in V$ already meets the threshold.
- **G8 (referee 07 report §2.4 and README).** "Recommendation: brief RDS as the norm line" stands, but brief it as RFSW (S40221), with S40220's question (beat $\lfloor\log_2m\rfloor+1$ units per robust span) as the first step.
- **History lines.** For the coordinator, once the fixes are in:
  - S40100: "2026-11-23 round 61 referee 09 (`attacks/round61-gain/09-referee-referee-cards.md`): Correct."
  - S40160: Correct (cosmetic G5).
  - S40130: Correct with fixes (G2, G3).
  - S40131: Correct with fixes (G4).
  - S40161: Correct with fixes (G6).
  - S40162: restatement check Correct with fixes (G7).
  
  This file is by someone other than the provers (referees 05, 06, 07), so under `CLAUDE.md` it suffices for `refereed` on the five PROVED cards S40100, S40130, S40131, S40160, S40161 after their fixes. S40220 and S40221 (mine) need their own referee.

## Hand-back

Referee 09, round 61: second check of the wave-1 referee cards. Report `attacks/round61-gain/09-referee-referee-cards.md`. Ids S40220–S40221 used, S40222–S40249 free. No ledger edit, no other agent's file edited. Every PROVED claim was re-derived by hand. **No Wrong, no Gap.**
- `cards-05/S40100-gain-conjectures-versus-EMB-at-J-1-and-closure-of-LGAIN-under-bounded-gaps.md`: **Correct.** It matches S39526 at $J=1$ exactly ($F_1(m)=\beta(m-1)$). Cosmetic: S39526 belongs in `uses`.
- `cards-06/S40130-absolute-trace-bound-for-W-m-on-any-read-set.md`: **Correct with fixes.**
  - $\mathrm{fs}_U(W_m)\le2\kappa(U)Q(m-1)$ holds for every $U$, and isolation is not needed.
  - (d) checked by hand at $m=3,4,5,6,8$; tight at $m=3,4$.
  - But $G(5)\le\frac{11}4$ and $G(6)\le\frac{13}5$ are dominated by S39907 ($G(5)\le2$, $G(6)\le\frac85$, ball splitting).
  - "No AND branch" holds for GAIN only, not for LGAIN.
- `cards-06/S40131-certificate-barriers-are-target-free-and-cap-fs-W-m-at-order-m-squared.md`: **Correct with fixes.** The Gauss clause applies to $\mathrm{fs}$ and to flat read sets only. (a) restates S4517; the new step is (b).
- `cards-07/S40160-point-extremality-caps-sinha-lovitz-scalars-and-gram-certificates-at-Q-of-ambient-dimension.md`: **Correct.** Cosmetic: a $\lambda_{\min}$ bound over optimal decompositions is capped only if proved on a class containing the point pullbacks.
- `cards-07/S40161-leverage-sandwich-v-m-between-robust-point-rank-and-m-times-it.md`: **Correct with fixes.** Both upper bounds improve (S40220). "No norm argument can..." is a READING.
- `cards-07/S40162-Conj-RDS-robust-direct-sum-for-multi-point-leverage.md` (OPEN): **restatement check Correct with fixes.**
  - Live range $0<\eta<1$, not $\le1$.
  - Plausible to the degree GAIN is. Known spans serve $\le\lfloor\log_2m\rfloor+1$ units each; the weight-window class fails robustly.
  - It can fail without hurting the goal (where robust AND holds), or through cheap approximate twisted $W$'s while GAIN holds.
- New cards in `attacks/round61-gain/cards-09/`:
  - `S40220-shared-constant-and-simplex-hull-bounds-for-multi-point-leverage.md` (PROVED): $v\le m(q-1)+1<mq$; $v\le\lceil m/(\lfloor\log_2m\rfloor+1)\rceil Q(m-\lfloor\log_2m\rfloor)$; RDS$_{\eta\ge1}$ false.
  - `S40221-Conj-RFSW-robust-leverage-at-the-units-costs-superquadratically.md` (OPEN, NORM-BASED): $v(m)\ge m^{2+\epsilon}$. It is RDS or robust AND, and it implies FSW.
- Strategic:
  - All three routes share one cheap mechanism: a flat serves only the units it contains.
  - Most promising target: RDS in its RFSW form. It gives FSW, not GAIN; for GAIN proper, LGAIN itself.
  - Most likely false: Q-BALL's "yes", then TS$_{o(1)}$; among proof-side conjectures, SOFT-LEV.
