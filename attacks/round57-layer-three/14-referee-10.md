# Round 57, referee of line 10 (exchange): file 14

Status: DONE. Referee of `10-exchange-sharing.md` and cards S37970–S37977 (`cards-10/`); ids S38130–S38159, used S38130–S38132. All eight Statements are correct as written (S37975, S37976 well posed). Every PROVED proof re-derived and closes. Main defect: the "narrow versus wide" dichotomy (Section 1.4, S37973 Description, Section 2.2, hand-back "pair kills need narrow terms") holds only for the contraction $\langle00|_{ij}$; the admissible move $\langle00|_{ij}\frac12(I-\epsilon P)$ ($P$ with $C$-part of its $X$-part $e_i+e_j$) kills every $\epsilon P$-fixed term, and such terms can meet three or more slices (S38131). Further fixes: a converse up to a factor $3$ makes the kill form of ESM *equivalent* to a large $Z$-type antisymmetric optimal summand (S38130); restatement checks of S37975/S37976 are wrong in one point, since the exact product law implies NS and R (S38132); several slogans ("exchange never creates a drop", "made of wide terms", "cannot be run with one $T$") overclaim. No exponent above $\frac{32}{25}$ at layer 3, as the line says.

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave2.md`; the line file `10-exchange-sharing.md` in full; cards S37970–S37977 in `cards-10/`.
- Sources: `cards-09/S37942` (ESM), `cards-09/S37941` (descent, admissible moves, move lemma), `cards-09/S37940` (spread decompositions), `cards-07/S37881` (SH$_\exists$), `cards-07/S37883` (box decomposition), `cards-02/S37700` (slice service).
- Ledger (via `ledger/INDEX.md` and `ledger/cards/`): S0337 (drop of a projector), S0141 (sub-web exchange), S0401 (pieces in the affine hull), S4221 (projection exchange), S4223 (Pauli-symmetric targets), S37385 ($\gamma(m,m)\ge m^{6/5}2^{-O(\sqrt{\log m})}$), INDEX rows of S0316, S0318, S0321, S0363–S0366, S0373, S0622, S0623, S0314; `ledger/TEMPLATE.md`.

## 1 Checks

### 1.1 S37970 (drops are span invariants; superadditivity; local exchange)

*Definition.* S0337 defines the drop of a projector $\Pi$ on any decomposition $T$ as $|T|-\dim\operatorname{span}\{\Pi s\}$; S37941 uses $|T|-\dim\operatorname{span}\{Mt\}$ for admissible $M$. Line 10's $\operatorname{dr}_M(T)=|T|-\dim MV_T$ is the same number, since $\operatorname{span}\{Mt\}=MV_T$. Zero images contribute nothing, in all three.

*(a) The identity.* For any finite $T$: $\operatorname{dr}_M(T)=(|T|-\dim V_T)+\dim(V_T\cap\ker M)$ (rank–nullity on $V_T$). So $\operatorname{dr}_M(T)=\dim(V_T\cap\ker M)$ iff $T$ is linearly independent. An optimal $T$ is independent: a dependent $T$ has a proper subset with the same span, containing $\psi$, so $\chi(\psi)<|T|$; a zero coefficient likewise. So the identity holds on optimal $T$ and the drop is a function of $V_T$. Correct. (On non-optimal $T$, e.g. in S0337's general setting, the extra term $|T|-\dim V_T$ appears; line 10 never uses the identity there.)

*(b)* $V_T=\bigoplus_lV_{U_l}$ by independence; the $V_{U_l}\cap\ker M$ are independent subspaces of $V_T\cap\ker M$, and $\operatorname{dr}_M(U_l)=\dim(V_{U_l}\cap\ker M)$ since $U_l$ is independent. Upper bound: project $V_T\to V_{T\setminus U_1}$ along $V_{U_1}$; on $V_T\cap\ker M$ the kernel is $V_{U_1}\cap\ker M$. Correct.

*(c)* For $U\subseteq T$: $\chi(\psi)\le\chi(w_U)+\chi(\psi-w_U)\le|U|+|T\setminus U|$, equality throughout. Conversely for $u\in\mathcal O(\psi)$ the union of optimal $U'$, $U''$ has $\chi(\psi)$ members with multiplicity and spans $\psi$; a repeated ray would give fewer, so it is a set of $\chi(\psi)$ distinct rays, optimal, and by uniqueness of the expansion (independence) the sub-sum over $U'$ is $u$. Edge cases $u=0$, $u=\psi$ fine. Correct.

*(d)* Superadditivity: (b) on $U'\sqcup U''$ with drop-maximal parts (the maximum exists: drops are integers in $[0,\chi]$). Upper bound $D_M(v)\le\chi(v)-\chi(Mv)$: $Mv\in MV_T$, spanned by the nonzero $Mt$, each a multiple of a stabilizer state; this is the move lemma of S37941. Correct.

*(e)* $T'$ is optimal by (c) ($w_U\in\mathcal O(\psi)$ with optimal complement $T\setminus U$); $|U'|=\chi(w_U)=|U|$; both drops lie in $[\operatorname{dr}(T\setminus U),\operatorname{dr}(T\setminus U)+|U|]$ by (b). Correct.

*(f)* S0401 (refereed; via S4223 applied to $Z^b$ for every hyperplane $\{b\cdot x=c\}\supseteq F$) puts every piece of every optimal decomposition of $u\ne0$ inside $F$, so all $\chi(u)$ pieces are killed; then (b)/(d). Correct.

*Slogans.* (1) "Exchange can carry a drop but never create one" is not a theorem and is false as worded: exchanging $U$ for $U'$ can raise the drop by up to $|U|$, and exchanging $U=T$ reaches every optimal decomposition, hence $D_M$ itself. What (e) proves is "an exchange raises a drop by at most the exchanged size". (2) "Every exchange proof of ESM proves the increment law" is true for every proof of ESM, because ESM implies the increment law by (d) (already in S37942's Description); it says nothing specific about exchange. (3) Section 2.1's "there is no target strictly between ESM and the increment law that keeps optimality and still finishes, except the walk-averaged form" is unproved and should be labelled heuristic or dropped.

Verdict S37970: **Correct**; Description fix for slogan (1).

### 1.2 S37971 (Pauli-symmetric optimal summands)

*(a)* "$\le$": the $\epsilon Q$-fixed set $F\subseteq T$ has $w_F\in\mathcal O(\psi)$, $\chi(w_F)=|F|$ (S37970(c)), $\epsilon Qw_F=w_F$. "$\ge$": for $u\ne0$ with $Qu=\epsilon u$, S4223 (hypotheses $u\ne0$, $Q\ne\pm I$ Hermitian) makes every piece of every optimal $U'$ an $\epsilon$-eigenvector; complete by S37970(c). Correct.

*SH$_\exists$ equivalence (Description).* S37881 asks $Qt=t$ for a Hermitian Pauli whose $X$-part has two ones in one block (any support elsewhere). (a) gives $\epsilon Q$, and $-Q$ is a Hermitian Pauli with the same $X$-part, so the equivalence holds with the same $c_0$. The phrases "single-block $Q$" and "$X$-type single-block-symmetric" must be read as "$X$-part with at least two ones in one block", not "supported in one block". Wording fix.

*(b)* $Z_iZ_ju=-u$ puts $u$ in $\{x_i+x_j=1\}$, killed by $\langle00|_{ij}$; S37970(f). $Z_iu=-u$ with $\langle0|_i$ (admissible, length 1: $\langle0|_i\phi_c=\phi_{c-1}$) likewise. The stated converse ("terms supported in $\{x_i\ne x_j\}$ sum to such a $u$") is true but is not the converse of the kill statement: a term killed by $\langle00|_{ij}$ has $(x_i,x_j)$-projection an affine flat of $\mathbb F_2^2$ missing $00$, i.e. one of $\{01\},\{10\},\{11\},\{01,10\},\{01,11\},\{10,11\}$, so it lies in $\{x_i=1\}$, $\{x_j=1\}$ or $\{x_i+x_j=1\}$. Sorting the killed terms into these three classes and applying S37970(c) to each gives the reverse inequality up to a factor $3$: the kill form of ESM at a pair is **equivalent** (factor $3$, $r\in\{1,2\}$) to a large optimal summand antisymmetric under $Z_i$ or $Z_iZ_j$ (card S38130). This replaces the line's "both are stronger than ESM ... neither is smaller" (2.3(c)) for the $Z$ form: kill-ESM and the $Z$-antisymmetric summand are the same statement up to constants.

*(c)* $U=P\otimes R$ has $\chi(v)\chi(\tau)=\chi(u)$ terms, so it is optimal for $u$; $V_U=V_P\otimes V_R$; $\ker(I\otimes N)\cap(V_P\otimes V_R)=V_P\otimes(V_R\cap\ker N)$ since $I\otimes N$ restricted is $I_{V_P}\otimes N|_{V_R}$; dimension $\chi(v)d$; S37970(d). Correct. Product case: if the product decomposition of $\phi_c$ is optimal then (sub-sum over the terms with $C$-factor $\psi_{ij}\otimes|0^{c-2}\rangle$) $\gamma=\lceil m/2\rceil^2$ and the split is optimal too (from $K_c\le K_{c-2}+\gamma$ and $K_{c-2}\le$ product count), so drop $=\gamma=K_c-K_{c-2}$. Consistent.

*Remark of 1.2.* The Pauli symmetries of $\phi_c$: an $X$-part must map $\{|x_X|=1\}$ to itself in each block, forcing it to vanish when the block has $\ge3$ qubits (at $m=2$, $X_1X_2$ is a symmetry of $W_2$); a $Z$-part must be constant on unit vectors of each block. So $\pm Z^{\otimes A},\pm Z^{\otimes B},\pm Z^{\otimes C}$ generate them for $m,c\ge3$, as claimed. $\langle00|_{ij}U=U'\langle00|_{ij}$ for a $CZ$ circuit $U$ on $C$, $U'$ invertible: correct, so drops are $CZ$-invariant; permutations of $C$ move the pair. Correct.

*Chain in the Description.* "Product summand $\Rightarrow$ $Z$-antisymmetric summand" holds for the summand $\Phi\otimes\psi_{ij}\otimes|0^{c-2}\rangle$, not for a general product summand $v\otimes\tau$. Wording fix.

Verdict S37971: **Correct with fixes** (Description wording; add the factor-$3$ converse, S38130).

### 1.3 S37972 (pair-averaged drops of one decomposition)

*$|J_t|\le2$.* The $C$-projection of a term is an affine flat inside the weight-one vectors; a flat of dimension $\ge2$ contains $y_1+y_2+y_3$ for three distinct points, of weight $3$. Correct.

*Drop formula.* Fix $\{i,j\}$, $C'=C\setminus\{i,j\}$, $M=\langle\sigma|_{ij}$. For $y$ with $|y_{C'}|=1$: $(Mt)(y)=\sum_{ab}\sigma(ab)t(y,ab)$ and $t(y,ab)\ne0$ forces $a=b=0$ (the support lies in $|x_C|=1$), so $(Mt)(y)=\sigma(00)t(y,00)$, nonzero for some $y$ when $J_t\not\subseteq\{i,j\}$. Terms with $J_t\subseteq\{i,j\}$ have images supported on $x_{C'}=0$. Disjoint supports then force every linear relation among the images to vanish on the terms with $J_t\not\subseteq\{i,j\}$, and these images are independent of the rest. So the drop equals the drop on $T_{ij}=\{t:J_t\subseteq\{i,j\}\}$, at most $|T_{ij}|$, with equality for $\sigma=\langle00|$. Counting: $\sum_{\{i,j\}}|T_{ij}|=|T_2|+(c-1)|T_1|$. Correct.

*Values.* Product ($m,c$ even): $|T|=\frac c2(\frac m2)^2$, average $\frac{m^2}{4(c-1)}<\frac m2$ iff $c>\frac m2+1$. Spread (S37940(b), $c=m=2^r$, disjoint supports, products of pairs): average $\frac{(m/2)^3}{\binom m2}=\frac{m^2}{4(m-1)}$, as in the card's Statement. The line file (1.3) and the card *title* say "$\frac m4$": inconsistent with the Statement; replace by $\frac{m^2}{4(m-1)}$. Box decomposition (S37883): also products of pairs with disjoint supports, same value.

*Corollary.* The universal law PA would be violated by the product decomposition, so PA forces $K_c<\frac c2(\frac m2)^2$. Correct. *Overclaim:* the Description's "cannot be run with one $T$ for all pairs" is not proved. Only the universal form and the named decompositions are covered; the existential averaged form ("some optimal $T$ has pair-average $\ge c_0m^{1+\epsilon}$") is untouched (it implies ESM and is open). Scope: Prop 1.3 covers pure-$C$ pair bras only, not Pauli projectors with $X$-part on $A\cup B$ or moves of length $r\ne2$.

Verdict S37972: **Correct with fixes** (title value; scope sentence).

### 1.4 S37973 (twists; narrow versus wide; slice count) — the main defect

*(a), (b).* $g=g_A\otimes g_B$ commutes with Paulis on $C$ and intertwines $C$-contractions ($\langle b|_ig=g'\langle b|_i$, $g'$ the same circuit on the remaining qubits), so $Ms=0\Leftrightarrow M(gs)=0$ and $M(gs)=g'Ms$. $\langle0^R|g_C=\langle0^R|$ when every $CZ$ of $g_C$ meets $R$; $CZ_{il}X_iCZ_{il}=X_iZ_l$. Correct.

*(c)* A term meeting slice $e_k$, $k\notin\{i,j\}$, has a support point with $x_i=x_j=0$, so it survives $\langle00|_{ij}$. Correct *as stated* (only $\langle00|_{ij}$).

*(d)* Slice count: $\langle e_k|_C$ sends stabilizer states to stabilizer states or $0$ and $\phi_c$ to $\Phi$, so at least $\gamma$ terms meet slice $k$; sum over $k$. $\sum_t|J_t|\le2|T|+\sum_{|J_t|\ge3}(|J_t|-2)$ gives the $2\Delta$ clause. With $K_m\le m^{2+\epsilon}$ and S37385, mean $\ge m\gamma/K_m\ge m^{1/5-\epsilon-o(1)}$. Correct; NORM-BASED through S37385 (tag missing).

*The break.* Section 1.4 of the line says "terms with $|J_t|\ge3$ are never killed by any pair move and contribute to drops only by merges of restrictions"; the card's Description says "for block-$C$ kills only narrow terms count ... ESM would have to come from merges among wide terms or from a minority of narrow terms"; Section 2.2 and the hand-back repeat it ("pair kills need narrow terms"). This is false for the moves of S37941. Let $P$ be any Hermitian Pauli whose $X$-part restricted to $C$ is $e_i+e_j$ and $M_P=\langle00|_{ij}\frac12(I-\epsilon P)$. Since $P$ maps $v\otimes|00\rangle_{ij}$ into $\cdot\otimes|11\rangle_{ij}$ and $v\otimes|01\rangle,v\otimes|10\rangle$ into $\cdot\otimes|10\rangle,\cdot\otimes|01\rangle$, $\langle00|_{ij}P\phi_c=0$, so $M_P\phi_c=\frac12\phi_{c-2}$: $M_P$ is admissible of length $2$. It kills every term with $Pt=\epsilon t$. Such terms can be wide: $u_{ijk}=|e_i\rangle+|e_j\rangle+|e_k\rangle+|e_i+e_j+e_k\rangle$ (uniform on the odd-weight vectors of $\{i,j,k\}$, $|0\rangle$ elsewhere in $C$) is a stabilizer state, $X_iX_ju_{ijk}=u_{ijk}$, and $J=\{i,j,k\}$. They occur at the product count: for odd $c$, $W_c=\sum(\text{pairs on }c-3\text{ qubits})+\frac12u_{ijk}+\frac12v_{ijk}$ ($v=u$ with sign $-1$ at $e_i+e_j+e_k$, $v=CZ_{ij}u$) has $\lceil c/2\rceil$ terms, and $P_A\otimes P_B\otimes R$ has $\lceil m/2\rceil^2\lceil c/2\rceil$ terms, of which $\lceil m/2\rceil^2$ have $C$-factor $u_{ijk}$, meet three slices, and are killed by $M_{X_iX_j}$. So kills of wide terms by pair moves are exactly SH-type sharing on block $C$ (S37881), and the narrow/wide dichotomy governs only the contraction $\langle00|_{ij}$ (and bras supported on $\{00\}$). Card S38131 records this. The Statement of S37973 stands; its Description, line Sections 1.4, 2.2 and the hand-back need the qualifier "$\langle00|_{ij}$-kills".

*Second overclaim.* "In the regime where the goal fails, optimal decompositions are made of wide terms, universally": the slice count bounds the *mean* $\mu=\frac1{|T|}\sum|J_t|$. What follows is $\sum_{|J_t|\ge3}|J_t|\ge(1-\frac2\mu)\sum_t|J_t|$ (wide terms carry almost all slice incidences) and $\#\{t:|J_t|\ge3\}\ge\frac{\mu-2}{c-2}|T|$, which may be a fraction $m^{-4/5-\epsilon-o(1)}$ of $T$: a few very wide terms ($C$-dimension $\ge|J_t|-1$, since unit vectors are affinely independent) could carry all of it. Replace "made of wide terms" by "carry all but a $2/\mu$ fraction of their slice incidences on wide terms".

Verdict S37973: **Correct with fixes** (Statement correct; Description wrong in two places; NORM-BASED tag; S38131).

### 1.5 S37974 (invariance defect)

$V'=V_T+Z_iZ_jV_T$ is $Z_iZ_j$-invariant, so $V'=\Pi_+V'\oplus\Pi_-V'$, and $\Pi_\pm V'=\Pi_\pm V_T$ (as $\Pi_\pm Z_iZ_j=\pm\Pi_\pm$) is spanned by the images $\Pi_\pm t$, stabilizer or $0$. $\Pi_+\phi_c$ lives on $x_i=x_j$, i.e. $x_i=x_j=0$ on the support: $\phi_{c-2}\otimes|00\rangle$, rank $K_{c-2}$; $\Pi_-\phi_c=\Phi_0\otimes\psi_{ij}$, rank $\gamma$. So $\dim V'\ge K_{c-2}+\gamma$, and $\dim V_T=K_c$ by independence. "$\ge0$" by the split decomposition. The $X_iX_j$ aside: $\Pi_{+X_iX_j}W_c=\frac12W_{c-2}\otimes(|00\rangle+|11\rangle)+|0^{c-2}\rangle\otimes\psi_{ij}$; after $\mathrm{CNOT}_{ij}$ it is $|+\rangle_i\otimes(\frac12W_{c-2}\otimes|0\rangle_j+|0^{c-2}\rangle\otimes|1\rangle_j)$ up to normalisation. Correct. The "Role" paragraph agrees with S4221 (whole-web invariance gives $|W|=\chi(\Pi_+w)+\chi(\Pi_-w)$, i.e. the split is optimal) and, on an invariant sub-web, $\Pi_-w_W\in\mathcal O(\phi_c)$ is an S37971(b)/S38130 summand. Minor: the proof does not use S4221; move it from `uses` to `related`.

Verdict S37974: **Correct**.

### 1.6 S37975 (question R$(\kappa)$)

Well posed: "some optimal $T$ of $\phi_c$ with $\operatorname{dr}_{\langle00|_{ij}}(T)\ge\kappa(K_c-K_{c-2})$" for all large $m$ and $c$ in the window. The left side is $\le K_c-K_{c-2}$ (S37970(d)). R$(\kappa)$ plus $K_c-K_{c-2}\ge\frac{2c_0}{\kappa}m^{1+\epsilon}$ gives ESM with $r=2$: drop $\ge2c_0m^{1+\epsilon}=c_0rm^{1+\epsilon}$. Correct. $\kappa=1$ where the split is optimal (drop of the split decomposition is exactly $\gamma=K_c-K_{c-2}$: the $\Phi_0\otimes\psi_{ij}$ terms are killed, the $t\otimes|00\rangle$ images are the independent $t$). Where the product decomposition is optimal the split is optimal too (1.2 above), so also $\kappa=1$.

Restatement check, two corrections. (1) "Not implied by a lower bound on $\chi$": the exact product values $K_c=\lceil m/2\rceil^2\lceil c/2\rceil$ on the window (a lower bound, matched by the product upper bound) imply R$(1)$; correct to "not implied by any lower bound short of the exact product values". (2) "If the answer is negative ... ESM should be replaced by the increment law": R concerns the single move $\langle00|_{ij}$. ESM allows every admissible move, including $M_P$ of 1.4 (kills of $P$-fixed terms) and length-$1$ moves $\langle0|_i$. Failure of R does not make ESM fail or the template weaker than the increment law. Either restate R with $\max_M D_M(\phi_c)/\Delta_c(M)$ over admissible $M$, or weaken the sentence to "the contraction $\langle00|_{ij}$ alone cannot carry ESM". "The only thing an exchange argument could prove without proving a lower bound" is rhetoric.

Verdict S37975: **Correct with fixes** (restatement check (1), (2)).

### 1.7 S37976, S37977 (NS and its reduction)

*Re-derivation of the reduction.* For every $T$ spanning $W_a\otimes W_b\otimes W_c$ and every $k\in C$, $\langle e_k|_C$ (contraction of all of $C$ with the unit vector $e_k$) maps stabilizer states to stabilizer states or $0$ and the target to $W_a\otimes W_b$; the nonzero images span it, so $N_k:=\#\{t:k\in J_t\}\ge\gamma(a,b)$ and $\sum_t|J_t|=\sum_kN_k\ge c\gamma(a,b)$. This is the brief's slice count with $|J_t|$ in place of $\pi_C(t)+1$ (sharper, since $|J_t|\le\dim\pi_C(t)+1$ by affine independence of unit vectors; S37700's slice service is the weaker form). Under NS$(\eta)$: $m^{1/5-\eta}\chi\ge\sum_t|J_t|\ge m\gamma(m,m)\ge m^{11/5}2^{-O(\sqrt{\log m})}$ (S37385), so $\chi(W_m^{\otimes3})\ge m^{2+\eta-o(1)}$. Transfer: $\prod_{X}\frac12(I-Z^{\otimes X})$ over the three blocks sends $D^{3m}_3$ to $W_m^{\otimes3}$ (odd weight in three blocks summing to $3$ forces $(1,1,1)$) and stabilizer states to stabilizer states or $0$; $\chi(D^n_3)$ is nondecreasing in $n$ (S0314); so $\chi(D^n_3)\ge\chi(W_{\lfloor n/3\rfloor}^{\otimes3})\ge n^{2+\eta'}$ for $\eta'<\eta$, large $n$. That is S0622 at $k=3$ (statement: some fixed layer with $\chi(D^n_k)\ge n^{2+\epsilon}$), hence S0023 by S0623. **S37977 is correct.** Its `uses` should add S0314 (monotonicity) and its tags NORM-BASED (S37385).

*Well posed.* $J_t$, optimality and the threshold are all defined; NS needs NS$(\eta)$ for every $m\ge m_0$, which the reduction uses. Meaningful only for $0<\eta<\frac15$ (with $\gamma\ge m^\beta$: $\eta<\beta-1$).

*Not vacuous either way.* Not trivially false: the only a priori lower bound on the mean multiplicity is $m\gamma/\chi$, which is $\le2$ once $\chi\ge m\gamma/2$; nothing rules out a narrow optimal decomposition when $\chi$ is large. Not trivially true: NS$(\eta)$ fails at every $m$ with $\chi(W_m^{\otimes3})\le m^{2+\eta-\delta}$, $\delta>0$, $m$ large.

*Restatement check, item by item.* (i) "No lower bound on $\chi$ implies NS" is false as worded: $\chi(W_m^{\otimes3})\ge\lceil m/2\rceil^3$ makes the product decomposition optimal, with every $C$-factor a pair or a basis state, so $\sum|J_t|\le2|T|$ and NS$(\eta)$ holds for all $\eta<\frac15$ (card S38132). The correct statement: NS lies between the cubic product law and the superquadratic bound; no lower bound below $\lceil m/2\rceil^3$ is known to imply it; a bound $\chi\ge m^{2+\delta}$ says nothing about $J_t$. So NS is a genuine structural hypothesis, not the goal restated. (ii) Fine (it gives $m^{2+\eta}$, so it is not implied by present knowledge). (iii) Product: multiplicity $\le2$; spread (S37940(b)) and box (S37883): products of pairs, multiplicity $2$; $(3,3)$ identity: terms $u\otimes u$, $v\otimes v$ ($|J|=3$), $j\otimes j$ ($|J|=0$), mean $2$; all consistent (the latter is a two-block, constant-size model and does not bear on NS directly). Checked: $\frac12(u\otimes u+v\otimes v)-j\otimes j=W_3\otimes W_3$, $\frac12(u\otimes v+v\otimes u)+j\otimes j=W_3\otimes W_3$, $v=CZ_{12}u$ is the stabilizer state $(-1)^{x_1x_2}$ on the odd-weight flat. (iv) "Implies neither stagewise statement and is implied by neither" asserts unproved non-implications; replace by "no implication is known in either direction". (v) "Negation forced whenever $\chi\le m^{2+\eta}$" loses the $m^{o(1)}$ of S37385: correct to $\chi\le m^{2+\eta-\delta}$ for some $\delta>0$ and $m$ large.

*Description of S37976.* "What a proof needs": wide terms carry odd-weight junk on their $C$-projection (pieces are odd in $C$ by S4223 with $-Z^{\otimes C}$; a flat containing three unit vectors contains their weight-$3$ sum). Correct. The (3,3) "cannot be narrowed" claim follows from S0321 (exactly two three-term decompositions). Correct.

Verdicts: S37976 **Correct with fixes** (restatement check (i), (iv), (v)); S37977 **Correct** (uses/tag additions).

### 1.8 Other sections of the line file

- 1.3 Corollary 1.3' and the kill version: $\sum_{\{i,j\}}\#\mathrm{kill}_{ij}\le|T_2|+(c-1)|T_1|+\binom c2|T_0|$ for $\langle00|_{ij}$-kills, and the resulting $|T_0|\ge g-\frac{2|T_1|}c-|T|/\binom c2$, are correct ($\frac{c-1}{\binom c2}=\frac2c$). "Terms that the slice count does not see" is true of $T_0$ only; $T_1$ terms are counted once.
- 2.1: $0\le D_M(\phi_c)\le\Delta_c(M)$ correct. $\kappa_c(M)=1$ where split or product is optimal: correct for $M=\langle00|_{ij}$. "No target strictly between ESM and the increment law ... except the walk-averaged form": unproved (1.1 above).
- 2.2: the definition "wide and non-merging at scale $g$" quantifies over all admissible stabilizer $\sigma$, correctly; but its name and the sentence "ESM must then come from merges among wide terms or from a minority of narrow terms" inherit the defect of 1.4: drops of $M_P$ come from $P$-fixed terms, narrow or wide.
- Hand-back items "pair kills need narrow terms" and "exchange transports drops, never creates them": fix as in 1.4 and 1.1.

## 2 Verdicts per card

| card | verdict | reason |
|---|---|---|
| S37970 | **Correct** | (a)–(f) re-derived; identity needs independence, which optimality gives; Description slogan "never creates a drop" to be replaced by "raises it by at most the exchanged size" |
| S37971 | **Correct with fixes** | Statement correct; Description: "single-block" means "$X$-part with two ones in one block"; chain link holds for $\Phi\otimes\psi_{ij}\otimes|0\rangle$ only; the converse holds up to a factor $3$ with $Z_i$ added (S38130) |
| S37972 | **Correct with fixes** | Statement correct; title "$m/4$" should be $\frac{m^2}{4(m-1)}$; Description "cannot be run with one $T$" overclaims (existential averaged form untouched); scope: pure-$C$ pair bras |
| S37973 | **Correct with fixes** | Statement (a)–(d) correct; Description wrong: wide terms are killed by the admissible moves $\langle00|_{ij}\frac12(I-\epsilon P)$ (S38131), and "made of wide terms" overstates a mean bound; add NORM-BASED |
| S37974 | **Correct** | direct proof; S4221 belongs in `related` |
| S37975 | **Correct with fixes** | well posed; restatement check: exact product values imply R$(1)$; failure of R concerns one move, not ESM |
| S37976 | **Correct with fixes** | well posed, not vacuous, consistent with products, spread, box and $(3,3)$; restatement (i) false as worded (S38132), (iv) unproved non-implications, (v) needs $m^{2+\eta-\delta}$ |
| S37977 | **Correct** | slice count and reduction re-derived; add S0314 to `uses`, tag NORM-BASED |

No card is Wrong; no Statement needs superseding. The three new cards are additions (S38130 sharpens S37971(b), S38131 corrects the Description of S37973, S38132 corrects the restatement check of S37976).

## 3 Fixes

Description and title edits (Statements unchanged), for the coordinator:

1. **S37973 Description** (and line Sections 1.4, 2.2, hand-back): replace "for block-$C$ kills only narrow terms count" by "for kills by the contraction $\langle00|_{ij}$ only narrow terms count; kills by $\langle00|_{ij}\frac12(I-\epsilon P)$, $P$ with $X$-part $e_i+e_j$ on $C$, are the $\epsilon P$-fixed terms and may be wide ([[S38131]])". Delete "ESM would have to come from merges among wide terms or from a minority of narrow terms". Replace "made of wide terms, universally" by "carry all but a $2/\mu$ fraction of their slice incidences on wide terms ($\mu$ the mean multiplicity); the number of wide terms is only $\ge\frac{\mu-2}{c-2}|T|$". Add tag NORM-BASED (clause (d) uses [[S37385]]).
2. **S37971 Description**: "single-block $Q$" means "a Hermitian Pauli whose $X$-part has at least two ones in one block"; the chain link "product summand $\Rightarrow$ $Z$-antisymmetric summand" is for $\Phi\otimes\psi_{ij}\otimes|0^{c-2}\rangle$; add "conversely, up to a factor $3$ and with $Z_i$ included, the kill form of ESM gives such a summand ([[S38130]])". Line 2.3(c): kill-ESM and the $Z$-antisymmetric summand are equivalent up to constants, not "stronger".
3. **S37970 Description**: replace "exchange only transports drops ..., it never creates one" by "an exchange of a sub-web of size $s$ changes a drop by at most $s$; lower bounds on $D_M$ from exchange come from optimal summands with known $D_M$". The sentence "every exchange proof of ESM proves the increment law" should read "ESM itself implies the increment law ((d)), so any proof of ESM proves it". Line 2.1's "no target strictly between ESM and the increment law ..." is heuristic, not PROVED.
4. **S37972**: title "resp. m/4" $\to$ "resp. $m^2/(4(m-1))$" (also line 1.3); Description "cannot be run with one $T$ for all pairs" $\to$ "cannot be run with the product, spread or box decomposition, and its universal form implies products are not optimal; the existential averaged form is open and implies ESM"; add "pure-$C$ pair bras only".
5. **S37975 Description**: "Not implied by a lower bound on $\chi$" $\to$ "not implied by any lower bound below the exact product values, which imply R$(1)$ ([[S38132]](b))"; "If the answer is negative, ... ESM should be replaced by the increment law" $\to$ "if negative, the contraction $\langle00|_{ij}$ alone cannot carry ESM; moves $\langle00|_{ij}\frac12(I-\epsilon P)$ and $\langle0|_i$ remain".
6. **S37976 Description**: (i) $\to$ "no lower bound below $\lceil m/2\rceil^3$ is known to imply NS; the cubic product law does ([[S38132]](a))"; (iv) $\to$ "no implication with the increment law or ESM is known in either direction"; (v) $\to$ "negation forced whenever $\chi(W_m^{\otimes3})\le m^{2+\eta-\delta}$, $\delta>0$, $m$ large".
7. **S37977**: add S0314 (monotonicity of $\chi(D^n_3)$ in $n$) to `uses`; tag NORM-BASED.
8. **S37974**: move S4221 from `uses` to `related` (the proof is direct).

What stands after the fixes: the exchange calculus (S37970) is a correct and useful bookkeeping lemma; the targets are pinned to optimal summands (S37971, S38130); one-decomposition pair averages are linear on the known product-count decompositions (S37972); NS (S37976) is a legitimate, well-posed target that finishes ([[S37977]]), sits strictly between the cubic product law and $m^{2+\eta}$, and is consistent with every known decomposition. Nothing in the line raises the layer-3 exponent above $\frac{32}{25}$.

## Hand-back

Referee of line 10 (exchange). All eight Statements correct; every PROVED proof re-derived.
- S37970 Correct (drop $=\dim(V_T\cap\ker M)$ needs independence, which optimality gives; same drop as S0337/S37941; superadditivity and local exchange $\le s$ check). Slogan "exchange never creates a drop" false as worded: fix to "raises it by at most the exchanged size".
- S37971 Correct with fixes; S38130 adds the converse: max kills by $\langle00|_{ij}$ lie between $\max(s(Z_i),s(Z_iZ_j))$ and $2s(Z_i)+s(Z_iZ_j)$, so kill-ESM equals a $Z$-antisymmetric optimal summand up to a factor $3$.
- S37972 Correct with fixes (title $m/4\to m^2/(4(m-1))$; existential averaged form untouched).
- S37973 Correct with fixes. Main defect: "pair kills need narrow terms" holds only for $\langle00|_{ij}$. $\langle00|_{ij}\frac12(I-\epsilon P)$ is admissible and kills every $\epsilon P$-fixed term, and these can meet three slices, also at the product count (S38131). Also "made of wide terms" overstates a mean bound.
- S37974 Correct. S37975 Correct with fixes (exact product values imply R(1); R concerns one move).
- S37976 Correct with fixes: well posed, not vacuous, consistent with product, spread, box and (3,3). Restatement (i) false: the cubic product law implies NS (S38132). (iv) unproved non-implications; (v) needs $m^{2+\eta-\delta}$.
- S37977 Correct: slice count and reduction to S0622 re-derived; add S0314, NORM-BASED.
Cards (`cards-14/`): `S38130-kill-form-of-ESM-equivalent-to-Z-antisymmetric-optimal-summand-up-to-three.md`, `S38131-Pauli-projected-pair-moves-kill-wide-terms.md`, `S38132-product-law-implies-NS-and-R.md`.
