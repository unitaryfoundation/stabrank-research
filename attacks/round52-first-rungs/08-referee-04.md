# Referee line 08: review of line 04 (adversary)

Status: DONE. No claim of line 04 is Wrong in substance. One proof step is false: Proposition 10's junk-rank bound $\lceil N/2\rceil$, which fails for unequal coefficients. It changes the finite bound and wrongly excludes candidates; corrected in S32980, with new question S32982. Theorem 6 is correct but implied for $\psi$ by line 01's Theorem A and Proposition B (S32981). Several wording and hypothesis fixes are listed below.

Object: `attacks/round52-first-rungs/04-adversary.md`, cards `cards-04/` (S32890 to S32898). Referee ids S32980 to S32999, fix cards in `cards-08/`. Pure reasoning, no code, no numerics. I did not write the file under review.

## 0 Inputs read

Brief `00-brief.md`; the file `04-adversary.md` (all) and its nine cards; `attacks/dicke-program/proofs/separability_3b/REPORT.md` (all); `writeup/series/06b_two_w_states.tex` (block construction, lines 300 to 380); cards S0301, S0319, S0323, S0326, S0350, S0363, S0366, S0367, S0368, S0373, `ledger/TEMPLATE.md`; line 01's file `01-lambda3-entangled.md` Sections 1.3 to 1.8 (Theorem A, Corollaries A1 to A4, Lemma 3, Proposition B, Corollary B2), its card S32802, and the verdict lines of line 06's referee file `06-referee-01.md` (which finds Theorem A and Proposition B Correct).

## 1 Verdicts

### 1.1 Lemma 1 (slices of a term; prerequisite for everything below): Correct

(i) The $X$-parts of $\mathcal L_s$ are the direction space of $\operatorname{supp}s$; their $L$-projection is $\operatorname{dir}A_L$, so for $d\in\operatorname{dir}A_L$ there is $g\in\mathcal L_s$ with $u_L(g)=d$, and comparing the $|p+d\rangle$-components of $Q_gs=\eta s$ gives $\eta s_{p+d}=\omega_pQ_Rs_p$ for every $p$ with $p,p+d\in A_L$. Checked. (ii) The anticommutation argument is standard and correct (a Pauli commuting with all of $\Lambda_s$ lies in it, $\Lambda_s$ being Lagrangian). (iii) I recomputed the dimensions: $\dim G^0=3+b-\dim\operatorname{dir}A_L$, kernel $\{(0,v_L;0,0):v_L\perp\operatorname{dir}A_L\}$ of dimension $3-\dim\operatorname{dir}A_L$, so $\dim H=b$ and $H=\Lambda_s$. Correct. Only the trivial direction of (iii) (an $L$-local symmetry with $X$-part $d$ forces $s_{p+d}\propto s_p$) is needed for the $T_E$ claims of Proposition 3.

Definition of Z-directions: the map $d\mapsto u_R(g)+D_s$ is well defined, because two choices of $g$ differ by an element of $G^0$ whose $R$-$X$-part lies in the $X$-parts of $\Lambda_s$, which are $D_s$. It is linear. Subtracting an element of $G^0$ with the same $u_R$ makes $Q_R$ a $Z$-Pauli $Z^\zeta$. $Z^v$ fixes a stabilizer state with support direction $D_s$ up to a scalar iff $v\in D_s^\perp$. All correct.

### 1.2 S32890: Propositions 2, 3, Corollary 4, Proposition 5

Proposition 2: Correct. (1) $D_{\mathsf B}$ is a diagonal Clifford unitary and an involution, and it commutes with $Z_L$, $Z_R$. So $T\mapsto D_{\mathsf B}T$ is a bijection of decompositions that keeps coefficients and $\mathcal D(3,b)$, and $\chi(\psi^{\mathsf B})=\gamma(3,b)$. (2) $D_{\mathsf B}|p,y\rangle=(-1)^{(\mathsf B^\top p)\cdot y}|p,y\rangle$, so the slices are $Z^{\mathsf B^\top p}s_p$. (3) I rechecked each input for $\psi^{\mathsf B}$.
- The row count: row $e_i$ is $Z^{\mathsf B^\top e_i}W_b$, of rank $B$.
- The pigeonhole (report Prop. 4) uses only $T'\subseteq\mathcal D(3,b)$.
- The cap: $Q\psi^{\mathsf B}$ is still supported on $x+u$ with $|x_L|=1$, so it vanishes on $x_p=x_q=0$. The restriction of $\Pi\psi^{\mathsf B}$ is $\frac12|e_r\rangle\otimes Z^{\mathsf B^\top e_r}W_b$, of rank $B$.

So (i), (ii) and (iii) of [[S0367]] hold verbatim. A cleaner way to say it: $D_{\mathsf B}$ conjugates every Pauli to a Pauli with the same $X$-part. So every drop statement (types (L) and (R), hence also [[S0364]]) transfers through the bijection. The only thing that does not transfer is $L$-locality: $X^d_L\mapsto\pm X^d_L\otimes Z^{\mathsf B^\top d}_R$. This is exactly the content of Corollary 4.

Proposition 3: Correct. The block identity ([[S0319]], 06b eq. (block33)) is $\delta_L\otimes\delta_{B_j}=\frac12(u\otimes u_{B_j}+w\otimes w_{B_j})-|h\rangle\otimes|f_{B_j}\rangle$. Applying $D_{\mathsf B^\star}$ gives the displayed identity once $D_{\mathsf B^\star}$ fixes $|h,f_{B_j}\rangle$. The phase is $(\mathsf B^\star_{2\cdot}+\mathsf B^\star_{3\cdot})\cdot f_{B_j}=1+1=0$. Checked.

The instance $b=6$, by hand. $R=\{1,\dots,6\}$, $B_1=\{1,2,3\}$, $B_2=\{4,5,6\}$, $\mathsf B^\star_{1\cdot}=0$, $\mathsf B^\star_{2\cdot}=f_1+f_4$, $\mathsf B^\star_{3\cdot}=f_2+f_5$, so $D_{\mathsf B^\star}=CZ_{2,1}CZ_{2,4}CZ_{3,2}CZ_{3,5}$ ($L$-qubit, $R$-qubit). The target is $\psi^{\mathsf B^\star}_{3,6}=\sum_j|e_1f_j\rangle+\sum_j(-1)^{[j\in\{1,4\}]}|e_2f_j\rangle+\sum_j(-1)^{[j\in\{2,5\}]}|e_3f_j\rangle$. On block $B_1$, with $R$-strings in the order $(f_1,f_2,f_3,f_{B_1})$, the sign of $Z^{\mathsf B^{\star\top}p}$ is $(+,+,+,+)$ at $p=e_1$, $(-,+,+,-)$ at $e_2$, $(+,-,+,-)$ at $e_3$ and $(-,-,+,+)$ at $h$. Multiplying $u_{B_1}=(1,1,1,1)$ and $\epsilon_pw_{B_1}=\epsilon_p(1,1,1,-1)$ by these signs gives:

| $p$ | slice of $a_1$ | slice of $a'_1$ | $\frac12(a_1+a'_1)$ | row of $\psi^{\mathsf B^\star}$ on $B_1$ |
|---|---|---|---|---|
| $e_1$ | $(1,1,1,1)$ | $(1,1,1,-1)$ | $(1,1,1,0)$ | $(1,1,1,0)$ |
| $e_2$ | $(-1,1,1,-1)$ | $(-1,1,1,1)$ | $(-1,1,1,0)$ | $(-1,1,1,0)$ |
| $e_3$ | $(1,-1,1,-1)$ | $(1,-1,1,1)$ | $(1,-1,1,0)$ | $(1,-1,1,0)$ |
| $h$ | $(-1,-1,1,1)$ | $(1,1,-1,1)$ | $(0,0,0,1)$ | $(0,0,0,0)$ |

All entries agree with the file. The $h$-row excess $(0,0,0,1)$ is $|h,f_{B_1}\rangle$, and the fifth term $-|h\rangle\otimes(|f_{B_1}\rangle+|f_{B_2}\rangle)$ cancels it. Block $B_2$ is identical. No term has support outside $P\times\{f_1,f_2,f_3,f_{B_1},f_4,f_5,f_6,f_{B_2}\}$. So the five-term identity holds at every string.

The four slices of $a_1$ (the rows of the table) are pairwise orthogonal: I checked the six inner products, all $0$. So are those of $a'_1$ (six more, all $0$); they form two $4\times4$ Hadamard sign patterns.

The terms are stabilizer states and lie in $\mathcal D(3,6)$. Each is a Clifford image of a product of stabilizer states, the $L$-support is $P$, and the $R$-strings have weights $1$ and $3$. The fifth term is a two-point stabilizer state on the line $\{f_{B_1},f_{B_2}\}$, tensored with $|h\rangle$.

Each $a_j$, $a'_j$ has four nonzero, pairwise orthogonal slices on the four orthonormal $|p\rangle$, so it has Schmidt rank $4$. No two slices are proportional, so there is no $L$-local symmetry with $u\ne0$ (trivial direction of Lemma 1 (iii)), and the term is in $T_E$. The profile is $(|T_{pt}|,|T_X|,|T_E|)=(1,0,4)$.

Optimality: $\chi(\psi^{\mathsf B^\star}_{3,6})=\gamma(3,6)=5$ by Proposition 2 (1) and [[S0323]] (status proved, computational, two independent enumerations; not refereed). So it is an optimal decomposition with $|T_E|=4>3=b/2$.

Consistency check: the inequalities of [[S0367]] hold for it: $5\ge9-2\cdot4$, $5\ge3+0$, $245\ge153-8$. Untwisted, it is the block decomposition, whose profile $(1,4,0)$ is the one on the partial $(3,6)$ list (report, Section 4.3).

Corollary 4. (a) Correct with a wording fix. [[S0368]] has no "finite form". It is asymptotic: $(\frac12-\varepsilon)b$ for $b\ge b_0$. What fails at $b=6$ is the bound $|T_E|\le b/2$, which all computed optimal decompositions of $\psi$ satisfy (report, Section 4.3). The sentence should say that. (b) Correct: with $b=6m$ the twisted block has $5m$ terms and $|T_E|=4m=\frac23b$, so the hypothesis $\gamma(3,6m)\ge5m-C$ makes it a $C$-near-optimal witness.

(c) Correct as a diagnosis: the classes $T_X$, $T_E$, $T_4$ are not twist-invariant. The sentence "any proof of [[S0368]] for $\psi$ must use the all-ones signing" is a methodological claim, not a theorem. The precise content: a proof using only twist-invariant inputs would also prove the same statement for every $\psi^{\mathsf B}$. That statement is refuted for $\psi^{\mathsf B^\star}$ in the bound $|T_E|\le b/2$ at $b=6$, and in the robust form only conditionally, by (b). The asymptotic optimal-decomposition form for $\psi^{\mathsf B^\star}$ is not refuted unconditionally. Only "the proof of line 01's Theorem A does not transfer" is checked, not that Theorem A fails for $\psi^{\mathsf B^\star}$ (at $b=6$ it holds trivially). With that qualification it is sound.

Proposition 5: Correct with fixes. Three issues.

(1) "$X^\alpha Z^v$ preserves $W_b$ up to a scalar only if $\alpha=0$" needs $b\ne2$. For $b=2$, $X\otimes X$ and $Y\otimes Y$ fix $W_2=|10\rangle+|01\rangle$. For $b\ge3$ a nonzero translation cannot map $\{f_j\}$ to itself, since $f_j+\alpha$ would have weight $1$ for all $j$. Fix: assume $b\ge3$ (for $b=1$ the claim also holds).

(2) The step "hence $Cs\propto s$ or $Cs\propto CZ_{12}s$" is not argued. Once $P(h)\in\Lambda_s$, the state $Cs$ has slices $cs_{e_1},cs_{e_2},cs_{e_3},c\theta s_h$ for one scalar $\theta$. Lemma 1 (i) with $d=e_1+e_2$, applied to $s$ and to $Cs$, fixes the ratio between $s_{e_2}/Q_Rs_{e_1}$ and $s_h/Q_Rs_{e_3}$ up to the factor $\omega_{e_3}/\omega_{e_1}=\pm1$ (a Hermitian $L$-Pauli). Replacing $Q_R$ by $Q_R\lambda$ with $\lambda\in\Lambda_s$ changes it only by the ratio of the eigenvalues of $\lambda$ on $s_{e_1}$ and $s_{e_3}$, which is $\pm1$. So $\theta=\pm1$. This fills the gap.

(3) Scope. "In particular" (no such $C$ changes the class of a full-support term) already follows from $P(h)\in\Lambda_s$, since the slices of $Cs$ are scalar multiples of those of $s$. The proposition says nothing about pair terms with $L$-support $\{e_i,h\}$. For those, $C$ acts by an arbitrary Pauli $P(h)$ on the $h$-slice. $Cs$ is still a stabilizer state, because on the line $\{e_i,h\}$ the control is affine. So $C$ can move such a term between $T_X$ and $T_E$ (take $s_h\propto s_{e_i}$ and $P(h)\notin\Lambda_s$). The concluding sentence "decompositions of $\psi$ with many entangled terms do not come from the block decomposition by twisting" is right, because the block decomposition has no pair terms. As a general statement about the twist trick on $\psi$, it is limited to full-support terms.

### 1.3 S32891: Theorem 6, Corollary 7, Remarks

Definitions. $k_s=\dim D_s$, where $D_s$ is the common direction of the slice supports. It is well defined, because all slices are Pauli translates of one another (Lemma 1 (i)). $T_Z$ is the set of terms with $|A_L|\ge2$ and a nonzero Z-direction, equivalently two distinct slices with the same support (the card's wording). Both notions are invariant under every $D_{\mathsf B}$, since $Z$-twists do not move supports. Correct.

Theorem 6: Correct. The steps check:
- $(D_{\mathsf B}s)_{p+d}=c_pZ^{\mathsf B^\top d+\zeta}(D_{\mathsf B}s)_p$.
- Proportionality holds iff $\mathsf B^\top d+\zeta\in D_s^\perp$.
- $\mathsf B^\top d$ is uniform for $d\ne0$. The coset $\zeta+D_s^\perp$ has density $2^{-k_s}$.
- A term with two proportional slices and $|A_L|\ge2$ lies in $T_X$ of the twisted decomposition (Lemma 1 (iii), converse direction, which holds).
- Linearity of expectation, then [[S0367]] (ii) for $\psi^{\mathsf B}$ (Proposition 2 (3)).
- The extension to $\psi^{\mathsf B_0}$ is immediate.

Two remarks. Theorem 6 does not contain [[S0367]] (ii): a term of $T_X$ is charged only $2^{-k_s}$, not $1$, so the two bounds are complementary. And Theorem 6 is restricted to $T\subseteq\mathcal D(3,b)$, which covers all optimal decompositions by [[S0326]].

Novelty: not new as a bound. Line 01's Proposition B (i) (in S32802; line 06 found it Correct) proves the same thing. Line 04 had read only Sections 0 to 1.4 of line 01 and did not see it. B (i) says: for each $k$, $\sum_{s\ k\text{-aligned}}2^{-d_s}\le4(|T|-\chi)$. It sums over all $k$-aligned terms of $T$, not only Schmidt-rank-4 ones, with $d_s=\dim A_{e_k}=k_s$. A term of $T_Z$ falls into one of two cases.
- Its $L$-support contains $e_k$ and $h$ with $A_{e_k}=A_h$. This covers full support and $\{e_k,h\}$: a Z-direction $e_i+e_j$ of a full-support term gives $A_h=A_{e_k}$. Then it is $k$-aligned.
- Its $L$-support is $\{e_i,e_j\}$. Then it has Schmidt rank at most $2$ and is charged by Theorem A (S32800).

Hence $\sum_{T_Z}2^{-k_s}\le(|T|-t_4)+12(|T|-B)\le(\frac{56}5+12)(|T|-B)$, which is Theorem 6 with $\frac1{23.2}$ for $\frac1{24}$. The mechanism is also the same. The twist conjugates the pigeonhole's $L$-local $X^d$ into $X^d\otimes Z^{\mathsf B^\top d}$, which is line 01's functional (F1) with $c=\mathsf B^\top d$. Line 01 restricts to the row $e_k$ directly instead of using the pigeonhole and the cap, hence the better constant. The twist-averaging proof is a valid independent proof. Card S32981 records the comparison. One part is genuinely new: the extension of Theorem 6 to the signed targets $\psi^{\mathsf B}$. For those, (F1) still works (the row $e_k$ of $\psi^{\mathsf B}$ is $Z^{\mathsf B^\top e_k}W_b$), but Theorem A, which charges the $\{e_i,e_j\}$-support terms, is not available (Corollary 4 (c)).

Corollary 7: Correct, but superseded. Each step follows from Theorem 6 and line 01's A4. Line 01's Corollary B2 is strictly stronger. If $\lambda(3)=\frac12$, all but $o(b)$ terms have Schmidt rank $4$ and $\tilde d_s>d$ for every fixed $d$. Since $\tilde d_s\le k_s+2$ (line 01, Lemma 3 (d)), every type, X-entangled included, has $k_s\to\infty$ in that sense. So Corollary 7's alternative "X-entangled with bounded $k_s$" is already excluded. Precisely: for each $K$, at most $2^K\cdot\frac{336}5(|T|-B)$ terms have $k_s\le K$ (S32981 (b)).

Remark (3): Unchecked as stated ("probability about $2^{-b}$"). The structural part is correct. The $L$-controlled $X^{\mathsf A^\top p}Z^{\mathsf B^\top p}$ is a Clifford made of CNOTs and CZs from $L$ to $R$. It commutes with $Z_R$ iff the rows of $\mathsf A$ have even weight, and then the rows and the cap behave as claimed. My estimate is that the probability is about $2^{k_s-b+1}$, not $2^{-b}$. It is harmless, since nothing uses it. Line 01's (F2) does charge $L$-classical (X-type) terms, so "X-directions cannot be charged" is true only of this averaging.

Remark (4): Correct. If the three $e$-slices lie on distinct cosets, no $e_i+e_j$ is a Z-direction. The Z-directions form a subgroup, so the $h$-coset $S_{e_1}+S_{e_2}+S_{e_3}$ is a fourth distinct coset. Each column restriction is then a multiple of one $|p\rangle$, and $\delta_L$ needs all three $|e_i\rangle$.

### 1.4 S32892: Proposition 8 (one-qubit reduction): Correct

The projected vector, recomputed.
- $X_1X_2$ maps $100\leftrightarrow010$ and $001\leftrightarrow111$, so $\Pi\delta_L=\frac12(\delta_L+X_1X_2\delta_L)=|100\rangle+|010\rangle+\frac12|001\rangle+\frac12|111\rangle$.
- $\mathrm{CNOT}_{1\to2}$ maps it to $|110\rangle+|010\rangle+\frac12|001\rangle+\frac12|101\rangle=(|0\rangle+|1\rangle)_1\otimes(|10\rangle+\frac12|01\rangle)_{23}$.
- $\mathrm{CNOT}_{2\to3}$ then gives $(|0\rangle+|1\rangle)\otimes(\frac12|0\rangle+|1\rangle)\otimes|1\rangle$.

So $U\Pi\delta_L=(|0\rangle+|1\rangle)\otimes\frac12\phi_2\otimes|1\rangle$ with $U=\mathrm{CNOT}_{2\to3}\mathrm{CNOT}_{1\to2}$, and $\Pi\delta_L=U^{-1}(\cdots)=\mathrm{CNOT}_{1\to2}\mathrm{CNOT}_{2\to3}(\cdots)$. That is the file's $V$ as an operator product, applied right to left. Correct.

$\chi(\Pi\psi)\le\gamma(3,b)$ because a Pauli projector sends stabilizer states to stabilizer states or $0$. Also $\chi(\sigma\otimes\phi)=\chi(\phi)$ for a stabilizer state $\sigma$: $\le$ is clear, and $\ge$ follows by contracting with $\langle\sigma|$. So $\gamma(3,b)\ge\kappa(b)$. Correct, and the direction is the right one for a reduction.

Each $\Pi s$, $s\in\mathcal D(3,b)$, lies in $\Pi\mathcal O\otimes\mathbb C^R$ with $\Pi\mathcal O=\operatorname{span}(e_1+e_2,e_3+h)$. $U$ sends this to $(|0\rangle+|1\rangle)_1\otimes\mathbb C^2_2\otimes|1\rangle_3\otimes\mathbb C^R$. So $U\Pi T$ is literally $|+\rangle\otimes(\text{decomposition of }\frac12\phi_2\otimes W_b)\otimes|1\rangle$ after dropping zeros. Item 6 of Section 1.6 is therefore exact.

The slope range is correct.
- Monotonicity: $\langle0|_jW_b=W_{b-1}$.
- Subadditivity: $W_{b+b'}=W_b\otimes|0\rangle+|0\rangle\otimes W_{b'}$.
- Fekete gives the limit.
- $\kappa(b)\ge B$ from $\langle0|\phi_2\rangle=1$.
- $\kappa\le\gamma(3,\cdot)$ and [[S0350]] give $\frac12\le\kappa_\infty\le\lambda(3)\le\frac56$.

The identity for $\kappa(3l)$ holds: the $|0\rangle$-row is $\sum_ju_{B_j}-F=\sum_j\delta_{B_j}=W_{3l}$ and the $|1\rangle$-row is $\sum_j(u_{B_j}+w_{B_j})=2W_{3l}$. It has $2l+\lceil l/2\rceil$ terms. I also checked that it is $\frac12$ times the $U\Pi$-image of the block decomposition: $\Pi u=u$, $\Pi w=e_1+e_2$, $\Pi h=\frac12(h+e_3)$.

"Structure in the reduced problem": Correct.
- The six overlaps: $\langle0|\phi_2\rangle=1$, $\langle1|\phi_2\rangle=2$, $\langle\pm|\phi_2\rangle=3/\sqrt2,\ -1/\sqrt2$, $\langle\pm i|\phi_2\rangle=(1\mp2i)/\sqrt2$. All are nonzero.
- A product term $t\otimes\sigma$ is killed exactly by $\langle t^\perp|$.
- An entangled term $|0\rangle\sigma+|1\rangle\mu Q\sigma$ with $Q\sigma\perp\sigma$ is killed by none.
- Each bra kills at most $|T|-B$ terms. So there are at most $6k$ product terms.
- A Schmidt-rank-4 term has $L$-range $\mathcal O$, so $\Pi s$ has $L$-range $\Pi\mathcal O$ (dimension $2$) and is entangled across qubit $2\mid R$ after $U$.

Novelty: I found no ledger card with this reduction (searched for $|0\rangle+2|1\rangle$, $X_1X_2$, magic qubit $\otimes W_b$). New. The question S32893 is correctly stated. Its Description facts check: $\kappa(1)=\chi(\phi_2)=2$; $\kappa(2)=2$, since $W_2$ is a stabilizer state.

### 1.5 S32894 (Proposition 9): Correct

(1) Grouping by $L$-factor: $\frac12u\otimes r_1+\frac12w\otimes r_2+|h\rangle\otimes r_3=\delta_L\otimes\frac{r_1+r_2}2+|h\rangle\otimes(\frac{r_1-r_2}2+r_3)$. Since $\delta_L$ and $|h\rangle$ are independent, this forces $r_{1,2}=W\pm F$ and $r_3=-F$. A group needs at least $\chi(r_i)$ terms, and that many suffice. So the minimum is $m(b)$. Correct.

(2) Subadditivity applied to $(W+F)+(W-F)=2W$ and $(W\pm F)\mp F=W$ gives $a+a'\ge B$ and $a,a'\ge B-c$. Hence the two lower bounds, and $\frac32B$ as their average. Correct.

(3) Take $b=3l$ with $l$ even, so $B=\frac{3l}2$. The CNOT circuit sends $F$ to $W_l$ on the first qubits, so $\chi(F)=\frac l2=\frac B3$. Also $\chi(\sum_ju_{B_j})\le l$ and $\chi(\sum_jw_{B_j})\le l$, and both are $\ge B-\chi(F)=l$. The total is $\frac{5l}2=2B-\chi(F)=\frac53B$. Correct.

(4) is arithmetic. Correct.

The 4-block paragraph: Correct. $w_C=\sum_{|x|\text{ odd}}(-1)^{[|x|=3]}|x\rangle$ is a stabilizer state: it equals $-i\,\Pi^-_{Z^{\otimes4}}(|0\rangle+i|1\rangle)^{\otimes4}$, a stabilizer state ($i^{|x|-1}=(-1)^{[|x|=3]}$ on odd $x$). So $F=\frac12(u_C-w_C)=D^4_3$. $J+I$ is an involution over $\mathbb F_2$ ($J^2=0$) with $(J+I)(\mathbf 1+f_j)=f_j$, so $\chi(F)=B$. The total is exactly $b$: $\ge2B$ by (2), and $\le\frac b4+\frac b4+\frac b2$.

Novelty: new (an exact formula for a restricted family). S32896 is correctly stated. Its Description sentence about "three optimal decompositions $T_1\cup T_2,\dots$" holds up to $o(b)$ terms. Decompositions $D_1,D_2,D_3$ of $W\pm F$ and $F$, of sizes $\frac B2+o(b)$, give $D_1\cup D_3$, $D_2\cup D_3$, $D_1\cup D_2$ spanning $W$, $W$, $2W$. So it should read "near-optimal".

### 1.6 S32895 (Proposition 10): Correct with fixes; one fix changes the list of candidates

Two steps of the proof use "$\chi(J)\le\lceil j/2\rceil$" or "the junk on $N$ strings has rank $\le\lceil N/2\rceil$". The justification is that two basis states span a two-point stabilizer state. But $\alpha|x\rangle+\beta|y\rangle$ is a multiple of a stabilizer state only if $\beta/\alpha\in\{\pm1,\pm i\}$. For example, $|x\rangle+2|y\rangle$ has rank $2$. So:

(i) Upper bound. For general $J$, place the copies and pair copy $m$ with copy $m'$ string by string. The vector $J_x(|x^{(m)}\rangle+|x^{(m')}\rangle)$ has equal coefficients, so it is a two-point stabilizer state (or a single string, if $x_R=0$). This gives $\gamma(3,cl)\le lt+j\lceil l/2\rceil$. The file's $lt+\lceil lj/2\rceil$ holds when $l$ is even, or when the nonzero coefficients of $J$ have pairwise ratios in $\{\pm1,\pm i\}$ (Proposition R2 below); for odd $l$ and $j\ge2$ its proof fails, and I do not know whether the bound itself does. The slope $\lambda(3)\le(t+\frac j2)/c$ is unaffected.

(ii) Lower bound. Only $t\ge\gamma(3,c)-\chi(J)\ge\gamma(3,c)-j$ is proved. The file's $t\ge\gamma(3,c)-\lceil j/2\rceil$ is unproved for $j\ge2$ unless the ratio condition holds.

All instances the file uses ($j\le1$) are unaffected.

Consequence that matters. The wrong lower bound excludes candidate schemes that are not excluded. Let $T$ be an optimal decomposition of $\psi_{3,c}$ with $p$ basis-state terms, and $J$ minus their sum. Then $(c,t,j)=(c,\gamma(3,c)-p,p)$, and (i) gives
$$\lambda(3)\ \le\ \frac{\gamma(3,c)-p/2}{c}.$$
Two such basis states $\alpha|x\rangle,\beta|y\rangle$ with $\beta/\alpha\in\{\pm1,\pm i\}$ would merge and contradict optimality. So in this situation the ratios are automatically outside $\{\pm1,\pm i\}$, and the file's lower bound wrongly declares them impossible. The smallest cases below $\frac56$:
- $c=4$, $p\ge2$: at most $\frac34$.
- $c=5$, $p\ge2$: at most $\frac45$.
- $c=6$, $p=1$: $\frac34$. This is S32897.
- $c=6$, $p\ge2$: at most $\frac23$.

At $c=3$ the two complete optimal decompositions have one point term each (report, profile $(1,2,0)$), so nothing new. At $c=4$ the question is decidable from the complete list of [[S0325]]: scan the decompositions with $|T_{pt}|\ge2$, profiles $(2,2,0)$ and $(2,1,1)$, $3{,}973$ in all. I did not decide it by hand. Question card S32982 generalises S32897. Fix card S32980 restates Proposition 10.

Minor. The list "smallest instances with $j=0$" omits $\gamma(3,11)\le9$ ($\frac9{11}<\frac56$; known $\gamma(3,11)\le\gamma(3,6)+\gamma(3,5)=10$). The other entries check: $\gamma(3,8)\in\{6,7\}$, $\gamma(3,9)\in\{7,8\}$, $\gamma(3,10)\le9$, $\gamma(3,12)\le10$. That $b=7$ cannot help ($\gamma(3,7)\ge\gamma(3,5)+1=6>\frac{35}6$, [[S0366]]) is correct.

### 1.7 S32898 (Lemma 11): statement Correct; its use in Section 1.6 item 7, O1 and the card Description: Correct with fix

The steps check:
- $\sum_s\operatorname{cov}(s)\ge3b$: every layer point $(e_i,f_j)$ has coefficient $1$, so some term has it in its support. This holds for every decomposition, in $\mathcal D(3,b)$ or not.
- In a coset of $D_s$ the vectors $f_j+f_{j_0}$, $j\in J\setminus\{j_0\}$, are independent elements of $D_s$.
- For pairwise distinct cosets the classes $J_i$ are disjoint, and each vector $f_j+f_{j_0(i)}$ has the private coordinate $j$. So $\sum_i(|J_i|-1)\le k_s$ over the nonempty classes, giving $\operatorname{cov}\le k_s+3$.
- With exactly one nonzero Z-direction, two rows share a class $J$ and the third has $J'$ disjoint from it, so $|J|+|J'|-2\le k_s$ and $\operatorname{cov}=2|J|+|J'|\le2k_s+3$.
- $|J_i|\le k_s+1$ always.
- The card's generalisation to pair supports also holds.
- If every term is of the last kind, $\sum k_s\ge3b-3|T|$, and the mean is $\ge3-o(1)$ at $|T|=B+o(b)$.

The gap. Section 1.6 item 7, O1 ("if they are almost all the terms") and the card Description ("when they are almost all X-entangled") apply the lemma to decompositions in which only almost all terms are X-entangled. That does not follow. The other $o(b)$ terms have only $\operatorname{cov}\le3(k_s+1)$, and a single term with large $k_s$ can meet a positive fraction of the $3b$ layer points. With only $\operatorname{cov}\le3(k_s+1)$ for them, one gets $\sum_{X}(k_s+3)+3\sum_{\text{other}}(k_s+1)\ge3b$. That bounds a weighted sum, not the mean over X-entangled terms.

Fix: state item 7 for decompositions in which every term is X-entangled (as the Lemma and the card title do), or add the hypothesis that the other terms together meet $o(b)$ layer points. "A typical slice has at least $8$ points" should read "the mean slice dimension is at least $3-o(1)$". A mean says nothing about a typical slice.

In the regime $\lambda(3)=\frac12$ that motivates it, item 7 is anyway superseded by line 01's B2 (S32981 (b)): for every fixed $K$ all but $o(b)$ terms have $k_s>K$. Lemma 11 keeps independent content away from that regime. It is linear in $|T|$, and for $|T|<b$ it still forces mean slice dimension $\ge(3b-3|T|)/|T|$ in all-X-entangled decompositions. B2 says nothing once $|T|-B\ge|T|/25.2$.

Novelty: new, elementary.

### 1.8 Section 1.6, items 1 to 7 (labelled PROVED)

1. ($L$-support) Correct. For $T\subseteq\mathcal D(3,b)$ the $L$-support is a point (at most one $e_i$), a line of $P$ (at most two) or $P$ (three). So $3B\le3|T|-\#\{\text{non-plane}\}$, and at most $3k$ terms are not on the plane. The junk-row identity is right.

2. (Entanglement) Correct. It is line 01's A4, refereed Correct by line 06, and $|T_X|\le24k$ is [[S0367]] (ii).

3. (Twist type) Correct (Theorem 6), but weaker than line 01's B2; see 1.3. The phrase "or has slices of unbounded dimension" should be read with B2's quantifiers: for every fixed $K$, all but $O(2^Kk)$ terms have $k_s>K$, for every type of term.

4. (Pauli symmetries) Correct. Each $(Q,\eta)$ with $|u_L|\ge2$ has at most "drop" eigen-terms, which is at most $|T|-\gamma(1,b)=k$ ([[S0363]]). With $|u_R|\ge2$ the bound is $\Delta_R(3,b)\le2$ ([[S0363]] exchanged, [[S0366]]); this uses $|T|=\gamma(3,b)$, which item 4 assumes. Each $s\in\mathcal D(3,b)$ has $(0,\mathbf 1_R)\in\mathcal L_s$, so isotropy gives $|u_R|$ even for every element of $\mathcal L_s$. Hence "nonzero $u_R$" implies $|u_R|\ge2$, and the count of Lagrangians is at most $2+2=4$.

5. (Rows and bras) Correct with a wording fix. "The $56$ stabilizer bras $\beta$ on $L$ with $\langle\beta|W_3\rangle\ne0$" should be "the $56$ stabilizer states of the odd sector $\mathcal O$ not orthogonal to $W_3$" (line 01's $\mathcal B$, its Lemma 2 (a)). Many more of the $1080$ three-qubit stabilizer states have nonzero overlap with $W_3$. Each of them also gives a decomposition of $W_b$ by contraction, so the statement is true for all of them. Only the count $56$ is mislabelled. The other parts check:
   - The contraction is nonzero on Schmidt-rank-4 terms.
   - "At least $2$ terms per column", since the column restriction of $\psi$ is $\delta_L=W_3$, of rank $2$.
   - "At least $3$ if only X-entangled terms meet it" (Remark (4)).

6. (Reduction) Correct; see 1.4.

7. (Slice size) Correct with fix; see 1.7.

The closing heuristic paragraph ("Is the list contradictory? Not by counting alone") is labelled heuristic, so it gets no verdict. The Obstruction O1 is a correct implication: $\varepsilon b$ terms of Schmidt rank $\le2$, or with a Z-direction and $k_s\le K$, give R1 through Theorem A and Theorem 6. It is weaker than line 01's reduction S32806 (Q4), which also discharges X-entangled terms of bounded slice dimension, so O1 should not be carded separately. O2 is S32893 and is correct. In O3 the list of upper-bound targets should include S32982.

### 1.9 Novelty summary

- New: the sign twists and the twisted block decomposition (Props 2 and 3, Cor 4); Prop 5 (narrow); the one-qubit reduction Prop 8 and question S32893; Prop 9 with question S32896; Prop 10 (after the fix) with S32897/S32982; Lemma 11.
- Not new as a bound: Theorem 6 and Corollary 7, implied (with constant $\frac1{23.2}$) and superseded by line 01's Theorem A and Proposition B (S32800, S32802), which line 04 had not read. Its proof by twist-averaging is new and correct.
- Nothing in the file contradicts a ledger card. Corollary 4 bears on [[S0368]] only as a methodological warning: no proof of it may rest solely on twist-invariant inputs. It does not refute S0368.

## 2 Referee results (proofs for the cards in `cards-08/`)

Proposition R1 (PROVED; S32981). Let $T\subseteq\mathcal D(3,b)$ decompose $\psi_{3,b}$, with $e=|T|-B$, $t_4$ the number of Schmidt-rank-4 terms, and $k_s$, $T_Z$ as in S32891. Then
(a) $\sum_{s\in T_Z}2^{-k_s}\le(\frac{56}5+12)\,e$;
(b) $\sum_{s\in T}2^{-k_s}\le(\frac{56}5+56)\,e=\frac{336}5\,e$; hence for every $K$, at most $2^K\cdot\frac{336}5\,e$ terms have $k_s\le K$.
So Theorem 6 of line 04 holds with $\frac1{23.2}$ in place of $\frac1{24}$. In the regime $\lambda(3)=\frac12$, all but $o(b)$ terms of every optimal decomposition have $k_s>K$, for each fixed $K$ and every type of term.

Proof. Inputs: line 01's Theorem A (S32800), $5(|T|-t_4)\le56e$, and Proposition B (S32802).

For completeness, the part (i) of Proposition B used here. Fix $k$ and $\{i,j\}=L\setminus\{k\}$, and call $s$ $k$-aligned if $e_k,h\in A_L(s)$ and $A_{e_k}=A_h$. Then $s_h=\theta Z^{c_s}s_{e_k}$ for some $c_s$ (Lemma 1 above, Z-direction $e_i+e_j$) and $\theta\in\{\pm1,\pm i\}$ (line 01, Lemma 3 (b)). For $\omega\in\{\pm1,\pm i\}$ and $c\in\mathbb F_2^b$, the map $F_{\omega,c}:s\mapsto s_{e_k}+\omega Z^cs_h$ is a Pauli projection with $L$-$X$-part $e_i+e_j$ followed by the restriction $x_L=e_k$ (line 01, (F1)). It sends stabilizer states to stabilizer states or $0$. It sends $\psi_{3,b}$ to $W_b$, because the $h$-row of $\psi$ is $0$. So for every $(\omega,c)$ the images of $T$ span $W_b$, and at most $e$ terms are killed. On a $k$-aligned $s$, $F_{\omega,c}(s)=(1+\omega\theta(-1)^{(c+c_s)\cdot y})s_{e_k}(y)$ on the support. It vanishes iff $c\in c_s+D_s^\perp$ and $\omega$ takes the one value $-\bar\theta(-1)^{(c+c_s)\cdot y_0}\in\{\pm1,\pm i\}$. This happens with probability $2^{-k_s-2}$ for uniform $(\omega,c)$. Averaging gives $\sum_{k\text{-aligned}}2^{-k_s}\le4e$.

(a) Let $s\in T_Z$. If $A_L(s)=P$ and $e_i+e_j$ is a Z-direction, then $A_h=A_{e_k+e_i+e_j}=A_{e_k}$, so $s$ is $k$-aligned. If $A_L(s)=\{e_k,h\}$, its only direction is $e_i+e_j$, so again $s$ is $k$-aligned. If $A_L(s)=\{e_i,e_j\}$, then $s$ has Schmidt rank at most $2$, and $2^{-k_s}\le1$. Summing, $\sum_{T_Z}2^{-k_s}\le(|T|-t_4)+\sum_{k=1}^3\sum_{k\text{-al}}2^{-k_s}\le\frac{56}5e+12e$.

(b) For $s\in T_4$, line 01's Lemma 3 (d) gives $\tilde d_s=k_s+\operatorname{rank}\bar a\le k_s+2$, so $2^{-k_s}\le4\cdot2^{-\tilde d_s}$. Proposition B (iii) gives $\sum_{T_4}2^{-\tilde d_s}\le14e$, so $\sum_{T_4}2^{-k_s}\le56e$. The other terms number $|T|-t_4\le\frac{56}5e$, each with $2^{-k_s}\le1$. The count follows from $2^{-k_s}\ge2^{-K}$ for $k_s\le K$. $\square$

Proposition R2 (PROVED; S32980, the corrected Proposition 10). Let $J$ be a vector on $3+c$ qubits supported on $j$ strings, with $\chi(\psi_{3,c}+J)\le t$. Then:
- $\gamma(3,cl)\le lt+j\lceil l/2\rceil$ for all $l\ge1$, hence $\lambda(3)\le(t+\frac j2)/c$;
- if the nonzero coefficients of $J$ have pairwise ratios in $\{\pm1,\pm i\}$, then also $\gamma(3,cl)\le lt+\lceil lj/2\rceil$;
- $t\ge\gamma(3,c)-\chi(J)\ge\gamma(3,c)-j$.

In particular, an optimal decomposition of $\psi_{3,c}$ with $p\ge1$ basis-state terms gives $\lambda(3)\le(\gamma(3,c)-\frac p2)/c$, and their pairwise coefficient ratios lie outside $\{\pm1,\pm i\}$.

Proof. The placement is line 04's. Write $J=\sum_{r=1}^jJ_r|x_r\rangle$ and $J^{(m)}$ for its copy on block $m$, with string $x_r^{(m)}$. For $m=1,3,5,\dots$ with $m+1\le l$, the vector $J_r(|x_r^{(m)}\rangle+|x_r^{(m+1)}\rangle)$ is $2J_r|x_r\rangle$ if $x_r$ has zero $R$-part, and otherwise a two-point stabilizer state times $J_r$. A leftover copy (when $l$ is odd) costs at most $j$. Total junk rank $\le j\lceil l/2\rceil$. Under the ratio condition, let $j_0$ be the number of strings $x_r$ with zero $R$-part, and split the junk strings into two kinds. Strings with nonzero $R$-part are distinct across copies: there are $N_1=(j-j_0)l$ of them, with coefficients in $J_1\{\pm1,\pm i\}$. Strings with zero $R$-part coincide across copies: there are $N_0\le j_0$ of them, with coefficients in $lJ_1\{\pm1,\pm i\}$. Two distinct strings of the same kind form one two-point stabilizer state, so the cost is $\lceil N_0/2\rceil+\lceil N_1/2\rceil$. This is $\le\lceil lj/2\rceil$: it is immediate if $j_0=0$ or $l=1$, and otherwise $N_0+N_1\le lj-1$, so the cost is $\le\frac{lj+1}2$, and integrality gives $\le\lceil lj/2\rceil$. Lower bound: $\psi_{3,c}=(\psi_{3,c}+J)-J$. Last claim: let $J=-\sum$ of the $p$ basis-state terms with their coefficients, so $t=\gamma(3,c)-p$ and $j=p$. Two of these terms with ratio in $\{\pm1,\pm i\}$ would merge into one stabilizer state and give $\gamma(3,c)-1$ terms. $\square$

## Hand-back

Referee 08 on line 04 (`04-adversary.md`, cards S32890–S32898). File `attacks/round52-first-rungs/08-referee-04.md`.

- Lemma 1 (slices): Correct.
- **S32890**: Correct.
  - Props 2, 3: the $b=6$ twisted block checked by hand, row by row, with all 12 orthogonalities. It is optimal by $\gamma(3,6)=5$ and has profile $(1,0,4)$, so $|T_E|=4>3$.
  - Cor 4: (a) Correct with a wording fix ("finite form" means $|T_E|\le b/2$; S0368 itself is asymptotic). (b) Correct. (c) Correct as a diagnosis; "any proof must use the signing" is methodological, and it is refuted for $\psi^{\mathsf B^\star}$ only at $b=6$, or conditionally.
  - Prop 5: Correct with fixes. It needs $b\ge3$ ($X\otimes X$ fixes $W_2$), the $\pm1$ step for $CZ_{12}$ is missing, and it covers only full-support terms ($\{e_i,h\}$ terms can change class).
- **S32891** (Thm 6): Correct, with the definitions of $T_Z$ and $k_s$ sound. Not new for $\psi$: it is implied with constant $\frac1{23.2}$ by line 01's Theorem A + Prop B (i) (S32800, S32802), which line 04 had not read. New for the signed targets $\psi^{\mathsf B}$. Cor 7: Correct, but superseded by line 01's B2.
- **S32892** (Prop 8): Correct. The projected vector, $V$, the slope range $[\frac12,\lambda(3)]$, the $\kappa(3l)$ identity and the 6-bra anatomy are all checked. New.
- **S32894** (Prop 9): Correct, including the 4-block paragraph. In S32896 "optimal" should read "near-optimal".
- **S32895** (Prop 10): Correct with fix. The step "junk on $N$ strings has rank $\le\lceil N/2\rceil$" is false ($|x\rangle+2|y\rangle$). The right bounds are $lt+j\lceil l/2\rceil$ and $t\ge\gamma(3,c)-\chi(J)$. The slope is unchanged and the $j\le1$ instances are unaffected. The wrong lower bound had excluded optimal decompositions with two basis-state terms ($c=4,5,6$ give $\frac34,\frac45,\frac23$).
- **S32898** (Lemma 11): Correct. Its use for "almost all X-entangled" (item 7, O1, card Description) does not follow; restrict it to "all". In the $\lambda(3)=\frac12$ regime it is superseded by S32981 (b).
- Section 1.6: items 1, 2, 4, 6 Correct; 3 Correct (weaker than B2); 5 Correct with a wording fix (the 56 bras are line 01's $\mathcal B\subset\mathcal O$); 7 Correct with the fix above. Remark (3) after Thm 6 is Unchecked (its probability estimate looks like $2^{k_s-b+1}$); Remark (4) is Correct.
- Questions S32893, S32896, S32897 are correctly stated.
- My cards (`cards-08/`):
  - S32980 (proved) replaces S32895;
  - S32981 (proved): $\sum_{T_Z}2^{-k_s}\le23.2e$ and $\sum_T2^{-k_s}\le67.2e$;
  - S32982 (question): optimal decompositions of $\psi_{3,c}$ with $p$ basis-state terms. $c=4$ is decidable from the S0325 list.
  - S32983–S32999 are unused.
