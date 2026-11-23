# Referee line 05 (round 52): review of line 02, `02-fixed-a-slope.md` and cards S32830 to S32835

Status (2026-11-21, complete): no claim of line 02 is Wrong. Every PROVED claim checks line by line; three remarks overstate (fixes below, all outside Statements). One strengthening card S32920 (proved). Theorem 3 at $a=3$ is weaker than [[S0367]] on the class $T_E=\emptyset$ and is implied by line 01's S32800 (if that card is upheld); at general $a$ it is new.

## 0 Inputs read

- `00-brief.md`; `02-fixed-a-slope.md` (whole); `cards-02/S32830` to `S32835`.
- `attacks/dicke-program/proofs/separability_3b/REPORT.md` (Sections 0 to 7); `attacks/dicke-program/proofs/quadratic_weight2.tex` (Lemma `lem:slices`, Theorem `thm:sector`, Corollaries `cor:rows`, `cor:common`).
- Cards S0030, S0031, S0032, S0301, S0316, S0317, S0318 (title), S0320 (title), S0326, S0345, S0350, S0363, S0364, S0367, S0368; `ledger/TEMPLATE.md`; INDEX entries S0336, S0338, S0339.
- Parallel lines, for overlap only: `cards-01/S32800` (statement and Description), `cards-04/S32890` (statement and Description); titles of all round-52 cards.

## 1 Verdicts, claim by claim

### 1.1 Lemma 1 (absence count): Correct

- $\Sigma(T)=\sum_s|A_s\cap E_a|=\sum_{i\le a}|\{s:e_i\in A_s\}|$, and each inner count is at least $B$ by `cor:rows` item 1 (restriction to $x_L=e_i$ is $\delta_{b,1}$, of rank $B$; restricted terms are stabilizer or zero; valid for every spanning set). So $\Sigma\ge aB$, $\Phi=a|T|-\Sigma\le a(|T|-B)$, and the number of non-full terms is at most $\Phi$ since each has $a-m_s\ge1$. Checked.
- Full term in $\mathcal D(a,b)$: a flat containing $E_a$ contains $\mathrm{aff}(E_a)=O_a$, and $Z_Ls=-s$ gives $A_s\subseteq O_a$. Checked.
- Novelty: Lemma 1 is `cor:rows` item 1 summed over rows; the new step is to use it termwise (absence $a-m_s$). The Remark is right that it is sharper than REPORT Theorem 5 (i), which in absence terms charges a point term $a-1$ and every non-point term $0$. It is sharper also for point terms at a junk point (e.g. the term $|111\rangle\otimes\cdots$ of the block decompositions has $m_s=0$, absence $3$).
- Tight case: on the block decomposition of $\psi_{3,3}$, $\tfrac12(u\otimes u'+w\otimes w')-|111\rangle|111\rangle$ with $u=W_3+|111\rangle$, $w=W_3-|111\rangle$: $m=3,3,0$, $\Sigma=6=aB$, $\Phi=3=a(|T|-B)$. Equality.

### 1.2 Lemma 2 (slice structure, Schmidt rank, characterisation of $T_{\max}$): Correct

- (a) Slices are Pauli translates (`lem:slices`), so they share one Lagrangian; the orthogonality computation $\langle t|Pt\rangle=-\langle t|Pt\rangle$ for $P\notin\mathcal L_t$ is right and uses that a Pauli commuting with a Lagrangian lies in it. Equal norms: Pauli translates are unitary images. Checked.
- (b) The $X$-parts of $\mathcal L_s$ are the direction space of the support, whose $L$-projection is $V_s$, so elements with $L$-$X$-part $h$ exist. Two of them differ by $(0,v_L+v'_L;g+g')$, whose $R$-part fixes every slice up to sign, so $g+g'\in\mathcal L^R_s$: $\ell_s$ is well defined and additive. Applying $\langle x_0+h|\otimes\mathbb 1$ to $Qs=\pm s$ gives $\sigma_s(x_0+h)\propto Q_g\sigma_s(x_0)$ for any base point. The "exactly when $\mathcal L_s\cap\mathcal P_L$ has $X$-part $h$" step uses (c), and (c) uses only the first half of (b), so there is no circularity. Checked.
- (c) $h\mapsto\omega(g,\ell_s(h))$ is well defined on $V_s$ (isotropy of $\mathcal L^R_s$) and linear; extending it to $z\in\mathbb F_2^a$ gives $(Z^z\otimes Q_g)s=\eta_0s$. Checked.
- (d) Schmidt rank $=\dim\mathrm{span}\{\sigma_s(x)\}$ $=$ number of $H_s$-cosets in $A_s$ (proportional within a coset, orthogonal across by (a)). Rank-nullity of the $X$-part map on $\mathcal L_s\cap\mathcal P_L$ (kernel dimension $a-\dim A_s$ by `lem:slices`) gives $2^{a-\dim(\mathcal L_s\cap\mathcal P_L)}$. This is the standard entanglement formula for stabilizer states (rank $2^{|L|-\dim S_L}$); correct, not new.
- (e) In $\mathcal D(a,b)$, $(0,\mathbf 1_L)\in\mathcal L_s\cap\mathcal P_L$, so rank $\le2^{a-1}$ with equality iff $\mathcal L_s\cap\mathcal P_L=\{0,(0,\mathbf 1_L)\}$, iff ($A_s=O_a$ and $s\notin T_X$): the forward direction from $\dim A_s=a-1$ and $A_s\subseteq O_a$; the converse from $E^\perp=\{0,\mathbf 1_L\}$. Checked.
- The equivalence quoted in the S32830 Statement ("Schmidt rank $2^{a-1}$ iff $L$-support $O_a$ and no $L$-local Pauli with nonzero $X$-part fixes $s$ up to sign") is correct for $s\in\mathcal D(a,b)$, which is the only setting where the card uses it. Outside $\mathcal D(a,b)$ ranks up to $2^{\min(a,b)}$ occur and the equivalence is not claimed.
- Hand test (twisted block term of [[S32890]], line 04): $D_{\mathsf B^\star}(u\otimes u_{B_1})$ has slices $u_{B_1},Z_{j_1}u_{B_1},Z_{j_2}u_{B_1},Z_{j_1}Z_{j_2}u_{B_1}$ at $e_1,e_2,e_3,111$: four pairwise orthogonal sign patterns on the four odd strings of the triple; $\ell_s(e_1+e_2)=Z_{j_1}$, $\ell_s(e_1+e_3)=Z_{j_2}$ are nonzero modulo $\mathcal L^R_s$ ($Z_{j_1}$ anticommutes with $X_{j_1}X_{j_2}\in\mathcal L^R_s$), so $H_s=0$ and the rank is $4$, as (d), (e) predict.

### 1.3 Theorem 3 (S32830): Correct; one pointer fix

Step by step.
1. $T_{\max}=F\setminus T_X$: by Lemma 2 (e), for $s\in\mathcal D(a,b)$, full means $A_s=O_a$, and rank $2^{a-1}$ means ($A_s=O_a$ and $s\notin T_X$). So $|F|\le|T_{\max}|+|T_X|$ and $|T_{\max}|\ge|T|-|N|-|T_X|$. Checked.
2. $|N|\le a(|T|-B)$: Lemma 1. Checked.
3. Pigeonhole (REPORT Proposition 4, general $a$): for $s\in\mathcal D(a,b)$ every $L$-local $(u,v)$ in $\mathcal L_s$ has $|u|$ even (isotropy with $(0,\mathbf 1_L)$); the classes $\{(u,v),(u,v+\mathbf 1_L)\}$ with $u\ne0$ even number $(2^{a-1}-1)2^{a-1}$, and both members lie in $\mathcal L_s$ when one does; with two signs that is $K_a=(2^{a-1}-1)2^a$ pairs. Some pair is shared by $\ge|T_X|/K_a$ terms, all annihilated by one projection with $|u_L|\ge2$, so its drop is $\ge|T_X|/K_a$. Checked ($K_3=24$).
4. Cap [[S0363]] (any decomposition, $a\ge2$): drop $\le|T|-\gamma(a-2,b)$. So $|T_X|\le K_a(|T|-\gamma(a-2,b))$. Checked.
5. Algebra: $|T_{\max}|\ge|T|-a|T|+aB-K_a|T|+K_a\gamma(a-2,b)$, which is the first inequality. Checked.
6. $\gamma(a-2,b)\ge B$: $a=3,4$ by [[S0318]] ($\gamma(1,b)=\gamma(2,b)=B$), $a\ge5$ by [[S0317]] ($\lceil\frac{a-2}2\rceil\ge2$). Then $(a-1+K_a)|T|\ge(a+K_a)B-|T_{\max}|$, i.e. $|T|\ge B+\frac{B-|T_{\max}|}{a-1+K_a}$. Checked.

Fix F1 (pointer, not Statement): Lemma 1 and Lemma 2 (d) rest on `cor:rows` and `lem:slices` of `attacks/dicke-program/proofs/quadratic_weight2.tex`; that file should be added to `proofs` of S32830 (the REPORT pointer covers the row count only at $a=3$, in the proof of Theorem 5 (i)).

Tests by hand.
- Block decomposition of $\psi_{3,3}$ (REPORT Section 4, profile $(1,2,0)$): $T_{\max}=\emptyset$; $26\cdot3=78\ge54$.
- Block decomposition of $\psi_{3,6}$ (profile $(1,4,0)$): terms $u\otimes u_{B_j}$, $w\otimes w_{B_j}$ (full, in $T_X$, rank $1$) and $|111\rangle\otimes(|111000\rangle+|000111\rangle)$ ($m=0$). $\Sigma=12\ge9$, $\Phi=3\le6$, $|T_X|=4\le48$, $T_{\max}=\emptyset$; $130\ge81$.
- Pairing decomposition $\{(|e_1\rangle+|e_2\rangle)\otimes p_j,\ |e_3\rangle\otimes p_j\}$, $p_j=|f_{2j-1}\rangle+|f_{2j}\rangle$, $b$ even, $|T|=2B$: $\Sigma=3B=aB$ and $\Phi=3B=a(|T|-B)$ (Lemma 1 tight); the $B$ terms with $X_1X_2$ are annihilated by $(1-X_1X_2)/2$, drop $B=|T|-\gamma(1,b)$ (cap tight). Inequality $52B\ge27B$.
- Twisted block decomposition of $\psi^{\mathsf B^\star}_{3,6}$ ([[S32890]]): $|T|=5$, $|T_{\max}|=4$, $|T_X|=0$. All inputs of Theorem 3 (row counts, $\mathcal D(3,b)$, pigeonhole, cap) are the same for every signing $\psi^{\mathsf B}$, so Theorem 3 holds for it: $130\ge77$. See 1.8 for what this means for Q1.
- (3,4), (4,4): $|T|=4$, $B=2$; the inequality is far from binding ($104\ge54-|T_{\max}|$, $460\ge232-|T_{\max}|$), so the data cannot contradict it.

Comparison with [[S0367]] (line 02 says "comparable"; precisely): on the class $T_E=\emptyset$, S0367 gives $|T|\ge\frac{51}{49}B$ and Theorem 3 gives $\frac{27}{26}B$; $\frac{51}{49}>\frac{27}{26}$, so S0367 is stronger there. Theorem 3 wins only through its larger class (line-entangled terms allowed) and through general $a$.

### 1.4 Corollaries (i), (ii), (iii): Correct

- (i) $\Pi^-_{Z_L}\Pi^-_{Z_R}$ fixes $\psi_{a,b}$, maps stabilizer states to stabilizer states or $0$ with $Z_L=Z_R=-1$, so $T'\subseteq\mathcal D(a,b)$, $|T'|\le|T|$; it is a product operator, so Schmidt ranks do not increase and $T'_{\max}=\emptyset$. Checked. (For $b<a$ no term of $\mathcal D(a,b)$ has rank $2^{a-1}$, and the corollary is an unconditional but weak bound, consistent with $\gamma(a,1)=\gamma(a,2)=\lceil a/2\rceil\ge2$.)
- (ii) $a=3$: $a-1+K_3=26$, $3B+24\gamma(1,b)=27B$. $T_{\max}$ = terms with $A_s=O_3$ and four pairwise orthogonal slices ($|A_s|/|H_s|=4$ iff $|A_s|=4$, $H_s=0$). $T_{\max}\subseteq T_E$: yes. In $\mathcal D(3,b)$ the Schmidt ranks are $1,2,4$, and $T_E=T_{\max}\sqcup T_{E,\mathrm{line}}$ with the line terms of rank $2$ ($H_s=0$, $|A_s|=2$). A term outside $T_E$ is a point (rank 1) or has $\dim(\mathcal L_s\cap\mathcal P_L)\ge2$ (rank $\le2$). Checked.
- Strict containment of the classes: witness the entangled pairing variant of REPORT Section 3 (rows $e_1,e_2$ covered by $|e_1f_j\rangle+|e_2f_{\pi(j)}\rangle$, $\pi$ fixed-point-free; row $e_3$ by the pairing of $W_b$): all ranks $\le2$, $T_E\ne\emptyset$. Line 02 does not name a witness; this one works. In $\mathcal D(3,b)$ "all ranks $\le2$" is exactly "$T_{\max}=\emptyset$".
- (iii) $\gamma(a,b)=\gamma(b,a)$ and [[S0350]] monotonicity give $\gamma(a,b)\ge\gamma(a',b)$, $a'\le a$; so $\lambda$ is nondecreasing. Checked.

### 1.5 Corollary 4 (S32833) and S32834: Correct; S32833 can be strengthened

- S32833: optimal decompositions lie in $\mathcal D(a,b)$ ([[S0326]]); Theorem 3 with $B\ge b/2$ and $B-|T_{\max}|\ge\varepsilon b$ gives $\gamma(a,b)\ge\frac b2+\frac{\varepsilon b}{a-1+K_a}$; the limit is [[S0350]]; $\chi(D^n_2)\ge\gamma(a,n-a)$ is [[S0320]]. Constant $\varepsilon/26$ at $a=3$. Checked.
- Strengthening (card S32920, proved below in Section 4): the hypothesis "every optimal decomposition, all $b\ge b_0$" is far more than the proof uses. Theorem 3 is applied to one decomposition, and $\lambda(a)$ is a limit and an infimum ([[S0350]]). So it suffices that for infinitely many $b$ some optimal decomposition has $|T_{\max}|\le(\frac12-\varepsilon)b$; the conclusion is then $\gamma(a,b)\ge(\frac12+\frac{\varepsilon}{a-1+K_a})b$ for every $b\ge1$. Equivalently, without any open hypothesis: every optimal decomposition has $|T_{\max}|\ge B-(a-1+K_a)(\gamma(a,b)-B)$ and $|T\setminus T_{\max}|\le(a+K_a)(\gamma(a,b)-B)$. Line 01 makes the same observation at $a=3$ (S32800, Description).
- S32834: $T_{\max}\subseteq T_E$ at $a=3$ (1.4), so $|T_{\max}|\le|T_E|$. Checked; it is a one-line inclusion. Its Description says the missing lemma can be weakened "with constant $\frac\varepsilon{26}$ in place of $\frac{2\varepsilon}{49}$": correct, but note $\frac{2}{49}>\frac1{26}$, so the weaker hypothesis costs constant; if line 01's S32800 ($51|T|\ge56B-5t_4$) is upheld, the same weaker hypothesis gives $\frac{5\varepsilon}{51}$, better than both.
- Overlap: S32800 implies the $a=3$ case of S32830 (checked: from S32800, $26|T|+t_4\ge\frac{1456B-79t_4}{51}\ge27B$ when $t_4\le B$, and the claim is trivial when $t_4>B$). So at $a=3$ the S32830/S32833/S32834 constants are dominated by line 01; the coordinator should keep S32830 for general $a$ and cross-link.

### 1.6 Proposition 5 (S32835, NORM-BASED): Correct; Description overstates

- $\langle\psi|\hat s\rangle=\sum_{i:e_i\in A_s}\langle w|\sigma_{\hat s}(e_i)\rangle$; slices have norm $|A_s|^{-1/2}$ (equal norms, squares sum to $1$); $F(W_b)=\frac9{4b}$ for $b\ge3$ ([[S0032]], stated there for $n\ge3$) gives $|\langle w|t\rangle|\le\frac32\|t\|$. Affine independence of $e_1,\dots,e_a$ gives $|A_s|\ge2^{m-1}$. $f(m)=\frac{3m}2 2^{-(m-1)/2}$: ratio $f(m+1)/f(m)=\frac{m+1}{m\sqrt2}>1$ iff $m\le2$, so $\max f=f(3)=\frac94$. For $|A_s|=2^{a-1}$, $m=a$: $3a\,2^{-(a+1)/2}$. Summation from $ab=\sum c_s\langle\psi|\hat s\rangle$. All checked.
- The hypothesis $\hat s\in\mathcal D(a,b)$ in the S32835 Statement is not needed for the last bound: any stabilizer state of Schmidt rank $\ge2^{a-1}$ has $|A_s|\ge2^{a-1}$ (rank $\le|A_s|$). Harmless.
- Test (tight): block decomposition of $\psi_{3,3}$ in unit form, $2\,\widehat{u\otimes u'}+2\,\widehat{w\otimes w'}-\widehat{|111\rangle|111\rangle}$: overlaps $\frac94,\frac94,0$, equal to the bound; $\sum|c_s|\cdot$bound $=9=ab$. So Proposition 5 is sharp.
- Novelty: the bound $\frac94$, i.e. $F(W_a\otimes W_b)=\frac{81}{16ab}$, is Note 6c, quoted in [[S0345]] (Description). The row-weighted form $\frac{3m_s}{2\sqrt{|A_s|}}$ is new to the ledger and elementary.
- Fix F2 (Description of S32835 and Remark (2), not Statement): "decompositions made mostly of such terms need $\ell_1$ mass exponential in $a$" is not proved: the few terms outside $T_{\max}$ may carry arbitrarily large coefficients. What is proved: if $T\subseteq T_{\max}$ then $\|c\|_1\ge\frac{2b}3 2^{(a-1)/2}$ (row $e_1$) and $\lambda_{\min}(G)\le\frac{9a|T|}{4b\,2^{a-1}}$ (from $ab=c^*Gc\ge\lambda_{\min}\|c\|_1^2/|T|$; checked); for mixed $T$ only the dichotomy $\frac94\|c|_{T\setminus T_{\max}}\|_1\ge\frac{ab}2$ or $3a2^{-(a+1)/2}\|c|_{T_{\max}}\|_1\ge\frac{ab}2$. Replace "made mostly of" by "made entirely of", or state the dichotomy. The same applies to "A decomposition dominated by them" in the Hand-back.

### 1.6 Proposition 5 / S32835 (NORM-BASED)

### 1.7 Proposition 6 (file only, claimed PROVED): Correct; the equivalence is formal

- $\rho(\psi_{a,b})=\frac12\psi_{a,b-2}$: $Q\psi$ lives on $x+u$ with $(x+u)_p=x_p+1$, $(x+u)_q=x_q+1$, and $x_p=x_q=1$ is impossible for $|x_R|=1$. Checked.
- "Only if": if $\lambda(a)\ge\frac12+2\eta$ then $\gamma(a,b)\ge\lambda(a)b>(\frac12+\eta)b$ for every $b$ ($\lambda=\inf$), so no decomposition has $|T|\le(\frac12+\eta)b$ and the condition holds vacuously. Correct, but vacuous: Proposition 6 is in substance a sufficient condition, not a reformulation.
- "If": with $k_0=|T_0|-B$, $k_0+1\le\eta b/2$, steps keep $|T_j|-B_j\le k_0$ ($B_{j+1}=B_j-1$), and $|T_j|\le\frac{b_j+1}2+k_0\le(\frac12+\eta)b_j$ while $b_j\ge b/2$ (needs $k_0+\frac12\le\eta b_j$; holds). $P_j=\Sigma(T_j)-aB_j\ge0$ by Lemma 1 at $b_j$; $P_0\le ak_0$; $P_{j+1}=P_j-(\ell_j-a)\le P_j-1$. Steps $j=0,\dots,\lfloor b/4\rfloor-1$ all have $b_j>b/2$, so $\lfloor b/4\rfloor\le ak_0$. Hence $k_0\ge\min(\frac{\eta b}2-1,\frac{\lfloor b/4\rfloor}a)$ and $\lambda(a)\ge\frac12+\min(\frac\eta2,\frac1{4a})$. Checked. The proof reads "has an R-step with $|T'|<|T|$ and $\ell\ge a+1$" as "for some step and some choice of basis $T'$"; both readings work, as the forward direction is vacuous.
- Fix F3 (Description of S32832): "A local equivalent (Proposition 6)" should read "A local sufficient condition (Proposition 6; the converse holds only vacuously)".
- Remark (Pauli sharing): the one-row argument is right ($\Pi^\epsilon_g$ with the better sign kills $\ge\lceil N/2\rceil$ of the $N$ row-$e_i$ slices, and $r_{pq}\Pi^\epsilon_gW_b=\frac12W_{b-2}$ needs $B-1$ survivors). Fix F4: the conclusion is "at most $2(k+1)$ of the terms present in any one row share $g$" (so at most $2(k+1)$ terms of $T_{\max}$, which are present in every row), not "at most $2(k+1)$ terms" overall; terms present in different rows can give up to $2a(k+1)$, plus junk-only terms. The Hand-back sentence "at most $2(k+1)$ terms share any $R$-Pauli" needs the same qualifier.

### 1.8 Section 2 (obstruction, hand checks, Q1, Q1$^0$)

- "All but $(a+K_a)k$ terms lie in $T_{\max}$" at $|T|=B+k$, $T\subseteq\mathcal D(a,b)$: $|N|\le ak$, $|T_X|\le K_ak$ (cap with $\gamma(a-2,b)\ge B$). Correct (carded as part of S32920).
- "$T_{\max}$ terms exist only for $b\ge a$": rank $\le2^{\min(a,b)-1}$ in $\mathcal D(a,b)$. Correct.
- 2.2 item 1: a $T_{\max}$ term is present in $2^{m-\dim(S\cap\mathcal L_s)}$ sectors (`thm:sector`), i.e. every sector unless $Z_L\in S$, then in every sector with $Z_L=-1$. Minor imprecision; "$\langle\phi|_Ls\ne0$ for every nonzero odd-supported $\phi$" is right (slices on $O_a$ are orthogonal and nonzero).
- 2.3 hand check (pairing in row $e_1$, all terms in $T_{\max}$, $a=3$): the cycle argument is right (each junk slice is a Pauli translate of $|f_p\rangle+|f_q\rangle$, supported on a line of direction $f_p+f_q$ with both amplitudes nonzero; a vanishing combination needs every point covered twice, hence a cycle, hence a dependency among the directions, which are independent for distinct pairs). But the configuration is vacuous: a $T\subseteq T_{\max}$ has every term present in row $e_1$, so "the row-$e_1$ slices are the pairing decomposition" forces $|T|=b/2=B<B+1\le\gamma(3,b)$ ([[S0317]]). If several terms share a pair, repeated directions allow $2$-cycles and the argument stops. So the check does not show that the junk rows bite beyond the additive bound. Fix F5 (Description of S32831): add "(such a $T$ has $B$ terms and is already excluded by S0317)".
- (3,3) consistency check: correct, with one step to fill. From $c_1V_1+c_2V_2$ of rank one, $U=V_2^\dagger V_1=\alpha\mathbb 1+|\phi\rangle\langle W_3|$ is unitary on $\mathcal O_3$; unitarity forces $U=\alpha$ on $W_3^\perp$ and so $U=\alpha(\mathbb 1-P)+\beta P$, $P$ the projector on $\hat W_3$; only then do the Pauli coefficients $(\beta-\alpha)\frac1{12}$ on $Z_1$ and $(\beta-\alpha)\frac16$ on $X_1$ (from $\langle Z_1\rangle=\frac13$, $\langle X_1\rangle=\frac23$ on $g_2$; rechecked) contradict Cliffordness unless $\beta=\alpha$, which gives rank $0$ or $4$. As line 02 says, this is subsumed by $\gamma(3,3)=3$ ([[S0321]]).
- Q1$(a)$ (S32831) and Q1$^0(a)$: well posed, open, and new (no card bounds $|T_{\max}|$). Q1$(3)$ is implied by [[S0368]]; whether it is strictly weaker on optimal decompositions is not known (line 02 says so).
- Twist caveat for S32831 (not raised by line 02): every input of Theorem 3 is the same for all signings $\psi^{\mathsf B}_{a,b}=D_{\mathsf B}\psi_{a,b}$ (1.3), while $T_{\max}$ is not twist-invariant: the optimal twisted block decomposition of $\psi^{\mathsf B^\star}_{3,6}$ has $|T_{\max}|=4>b/2$ ([[S32890]]). So, exactly as S32890 says for [[S0368]], a proof of Q1$(3)$ in the "every optimal decomposition" form must use the all-ones signing beyond the inputs of Theorem 3. The S32920 form ("some optimal decomposition, infinitely many $b$") is not touched by S32890, which exhibits one bad optimal decomposition at one cell. Recommended addition to the S32831 Description.

## 2 Tests on known decompositions (summary of the hand checks above)

| decomposition | $|T|$, $B$ | $\Sigma$ vs $aB$ | $|T_X|$, $|T_{\max}|$ | Thm 3: $26|T|$ vs $27B-|T_{\max}|$ | Prop 5 |
|---|---|---|---|---|---|
| block, $\psi_{3,3}$ | 3, 2 | 6 = 6 (tight) | 2, 0 | 78 vs 54 | tight ($\frac94,\frac94,0$; sum $=ab$) |
| block, $\psi_{3,6}$ | 5, 3 | 12 vs 9 | 4, 0 | 130 vs 81 | not binding |
| pairing, $\psi_{3,b}$, $b$ even | $2B$, $B$ | $3B=3B$ (tight) | $B$, 0 | $52B$ vs $27B$; cap tight | not binding |
| twisted block, $\psi^{\mathsf B^\star}_{3,6}$ | 5, 3 | 12 vs 9 | 0, 4 | 130 vs 77 | at $a=3$ no loss (bound $\frac94$) |

No test contradicts a claim. The two tight cases (Lemma 1 on the $\psi_{3,3}$ block and on the pairing decomposition; Proposition 5 on the $\psi_{3,3}$ block) show that those two ingredients cannot be improved as stated; the slack of Theorem 3 comes entirely from the pigeonhole constant $K_a$.

## 3 Novelty

- No existing card bounds $|T_{\max}|$ or uses Schmidt rank in the $W$-product setting (Grep of `ledger/cards` for "Schmidt rank": only [[S0123]], unrelated). Theorem 3 at general $a$ (S32830), Q1 (S32831) and the reductions S32833, S32834 are new to the ledger.
- Not new in substance: Lemma 1 (= `cor:rows` item 1 of `quadratic_weight2.tex`, summed); Lemma 2 (d) (standard stabilizer entanglement formula); the $\frac94$ bound of Proposition 5 (= $F(W_a\otimes W_b)=\frac{81}{16ab}$, Note 6c, quoted in [[S0345]]).
- S32832 ($\lambda(a)>\frac12$ for some $a$) is not a duplicate: S0368 is a structural statement; the $a=3$ question is line 01's S32804, which implies S32832 by monotonicity (1.4 (iii)); [[S0339]] ($\gamma\ge ab/4$) would also imply it. The coordinator may merge S32832 with S32804 as line 02 suggests, keeping the existential form in the Description.
- Parallel overlap: line 01's S32800 implies the $a=3$ case of S32830 with a better constant (1.5); line 04's S32890 supplies the twist caveat for S32831 (1.8).

## 4 Fix cards

No Statement of S32830 to S32835 is wrong, so no superseding card is needed. Fixes F1 to F5 are to `proofs`, Descriptions and remarks:
- F1: add `attacks/dicke-program/proofs/quadratic_weight2.tex` to `proofs` of S32830.
- F2: S32835 Description, "made mostly of such terms" $\to$ "made entirely of such terms" (or the dichotomy of 1.6).
- F3: S32832 Description, "A local equivalent" $\to$ "A local sufficient condition (the converse holds vacuously)".
- F4: line 02 Remark after Proposition 6 and Hand-back: "at most $2(k+1)$ terms present in any one row share an $R$-Pauli".
- F5: S32831 Description: the pairing hand check concerns a $B$-term $T$, already excluded by [[S0317]]; add the twist caveat of 1.8 with a pointer to [[S32890]].

One strengthening card, `cards-05/S32920-max-entangled-structure-of-optimal-decompositions.md` (theorem, proved here):

**S32920 (PROVED).** Let $a\ge3$, $B=\lceil b/2\rceil$, $K_a$, $T_{\max}$ as in S32830. Every optimal decomposition $T$ of $\psi_{a,b}$ satisfies (1) $|T\setminus T_{\max}|\le(a+K_a)(\gamma(a,b)-B)$ and (2) $|T_{\max}|\ge B-(a-1+K_a)(\gamma(a,b)-B)$. (3) If there are $\varepsilon>0$ and infinitely many $b$ for each of which some optimal decomposition of $\psi_{a,b}$ has $|T_{\max}|\le(\frac12-\varepsilon)b$, then $\gamma(a,b)\ge(\frac12+\frac{\varepsilon}{a-1+K_a})b$ for every $b\ge1$. (4) If $\lambda(a)=\frac12$ then every optimal decomposition has $|T\setminus T_{\max}|=o(b)$ and $|T_{\max}|=\frac b2+o(b)$.

Proof. Optimal $T$ lies in $\mathcal D(a,b)$ ([[S0326]]). (1): $T\setminus T_{\max}\subseteq N\cup T_X$ (1.3, step 1); $|N|\le a(|T|-B)$ (Lemma 1); $|T_X|\le K_a(|T|-\gamma(a-2,b))\le K_a(|T|-B)$ (steps 3, 4, 6). (2): the first inequality of S32830 with $\gamma(a-2,b)\ge B$ reads $|T_{\max}|\ge(a+K_a)B-(a-1+K_a)|T|$. (3): for each such $b$, (2) gives $\gamma(a,b)-B\ge\frac{B-|T_{\max}|}{a-1+K_a}\ge\frac{\varepsilon b}{a-1+K_a}$ (as $B\ge b/2$), so $\gamma(a,b)/b\ge\frac12+\frac\varepsilon{a-1+K_a}$ along an infinite set of $b$; $\lambda(a)=\lim_b\gamma(a,b)/b$ exists ([[S0350]]), so $\lambda(a)\ge\frac12+\frac\varepsilon{a-1+K_a}$, and $\lambda(a)=\inf_b\gamma(a,b)/b$ gives the bound at every $b$. (4): $\lambda(a)=\frac12$ means $\gamma(a,b)-B=o(b)$; apply (1) and (2). $\square$

It contains S32833 (whose hypothesis is the special case "every optimal decomposition, all $b\ge b_0$") and turns the Section 2.1 "equivalent picture" into a carded statement. It needs no open card, so it is a theorem, not a reduction.

## Hand-back

Referee line 05 on line 02 (`02-fixed-a-slope.md`, cards S32830 to S32835). Nothing is Wrong. Ids used: S32920 (S32921 to S32939 free).
- Lemma 1 (absence count $\sum_s(a-m_s)\le a(|T|-B)$): Correct. It is `cor:rows` item 1 summed, used termwise. Tight on the $\psi_{3,3}$ block decomposition and on the pairing decomposition.
- Lemma 2 (a) to (e), and "Schmidt rank $2^{a-1}$ iff $L$-support $O_a$ and no $L$-local $X$-symmetry": Correct for $s\in\mathcal D(a,b)$, which is the only place it is used. (d) is the standard stabilizer entanglement formula.
- Theorem 3 / S32830: Correct; each of the 6 steps checked. Fix F1: add `quadratic_weight2.tex` to `proofs`. At $a=3$ it is weaker than S0367 on $T_E=\emptyset$ ($\frac{27}{26}<\frac{51}{49}$), and line 01's S32800 implies it (checked). New at general $a$.
- Corollaries (i) to (iii): Correct. At $a=3$, $26|T|\ge27B-|T_{\max}|$ is right. The class "ranks $\le2$" ($=T_{\max}=\emptyset$ in $\mathcal D(3,b)$) strictly contains $T_E=\emptyset$; a witness is the entangled pairing variant of REPORT Section 3.
- S32833: Correct, constant $\varepsilon/(a-1+K_a)$ ($\varepsilon/26$ at $a=3$). S32834: Correct (the inclusion $T_{\max}\subseteq T_E$), but its constant is below the direct S0367 route ($\frac1{26}<\frac2{49}$).
- S32835 (NORM-BASED): Correct and sharp (tight on the $\psi_{3,3}$ block). Fix F2: "made mostly of such terms" is not proved; only "made entirely of" or a dichotomy is.
- Proposition 6: Correct, but the "only if" is vacuous, so it is a sufficient condition. Fix F3 in the S32832 Description. Pauli-sharing remark, fix F4: the $2(k+1)$ bound holds per row.
- Section 2: the "all but $(a+K_a)k$ terms are in $T_{\max}$" picture is Correct. The pairing junk-row hand check is Correct but vacuous: such a $T$ has $B$ terms, which S0317 already excludes (fix F5). The (3,3) check is Correct once the unitarity step is filled in.
- Q1 / S32831, S32832: well-posed open questions, and new. Caveat: Theorem 3's inputs do not change under a signing of the state, but $T_{\max}$ does; the optimal twisted $\psi_{3,6}$ decomposition of S32890 has $|T_{\max}|=4>b/2$. So a proof of Q1 in its "every optimal" form must use the all-ones signing.
- Proposed card S32920 (`cards-05/`, theorem, proved in the file): every optimal $T$ has $|T\setminus T_{\max}|\le(a+K_a)(\gamma(a,b)-B)$. One good optimal decomposition at infinitely many $b$ already gives $\gamma(a,b)\ge(\frac12+\frac{\varepsilon}{a-1+K_a})b$ for all $b$, which strengthens S32833. If $\lambda(a)=\frac12$, then optimal decompositions are $T_{\max}$ up to $o(b)$ terms.
- No Statement needs superseding; F1 to F5 are pointer and Description edits for the coordinator.
