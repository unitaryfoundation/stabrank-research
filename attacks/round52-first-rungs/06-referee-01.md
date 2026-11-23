# Referee line 06 (round 52): review of line 01 (`01-lambda3-entangled.md`, cards S32800–S32807)

Status: complete. Every mathematical claim of line 01 checks: Theorem A, Lemmas 1–4, Corollaries A1–A4, Proposition B, Corollaries B1–B2, the reduction. Fixes concern wording, attribution and one card statement (S32807, needs $Z_L$/$Z_R$-oddness for its "equivalently"). Fix card S32940; referee observation card S32941 (a sharper count for product terms, and $\chi(W_3\otimes\phi)=2\iff\chi(\phi)=1$). Pure reasoning, no code.

## 0 Inputs read

`00-brief.md`; `01-lambda3-entangled.md` (all, including Section 1.8, which appeared while I was reading); `cards-01/S32800`–`S32807`; `02-fixed-a-slope.md` (Sections 1.0–1.3); `attacks/dicke-program/proofs/separability_3b/REPORT.md` (all); ledger cards S0030, S0301, S0316, S0317, S0318, S0321, S0326, S0350, S0363, S0366, S0367, S0368, S0373; for novelty, `ledger/INDEX.md` (grep), and the unadopted cards `attacks/unadopted-rounds41-45/cards/S4812`, `S5399` (read, not relied on).

Conventions are line 01's: $L=\{1,2,3\}$, $\mathcal O$ the odd space of $L$, $P=\{e_1,e_2,e_3,111\}$, $\operatorname{sr}$ the Schmidt rank across $L\mid R$, $e=|T|-\chi(\phi)$, $B=\lceil b/2\rceil$.

## 1 Verdicts, claim by claim

### 1.1 Lemma 1 ($L$-range, $\operatorname{sr}\in\{1,2,4\}$) — Correct

Checked: $\operatorname{Tr}_R(Q_L\otimes Q_R)=2^bQ_L$ if $Q_R\propto\mathbb 1$ and $0$ otherwise, so $\rho_L=2^{-3}\sum_{g\in S^L_s}\eta_s(g)Q_g=2^{k-3}\Pi$; $\rho_L=MM^\dagger$ with $M_{x,y}=s(x,y)$, so $\operatorname{ran}\rho_L$ is the column space; $-Z_L$ is in the stabilizer group, so the range lies in $\mathcal O$; $S^L_s$ is isotropic in a 6-dimensional symplectic space, so $1\le k\le3$.

The translation to the classes of [[S0367]] also checks. The $Z$-type $L$-local symmetries are exactly $(0,v)$ with $v\perp\operatorname{dir}A^L_s$, a space of dimension $3-\dim A^L_s$. So: $k=2$ with only $Z$-type elements gives $\dim A^L_s=1$ (two points, $T_E$, orthogonal slices); $k=2$ with an $X$-part gives $A^L_s=P$ and $T_X$; $k=1$ gives $A^L_s=P$ with no $X$-symmetry, so $T_4\subseteq T_E$. Also $T_{pt}\cap T_X=\emptyset$, since a one-point $L$-support forces $u_L=0$ on all of $\mathcal L_s$.

### 1.2 Lemma 2 (a): $60$ states in $\mathcal O$, $4$ orthogonal to $W_3$, $|\mathcal B|=56$ — Correct

$U_3$ sends $e_1,e_2,e_3,111$ to $1\,00,\ 1\,10,\ 1\,01,\ 1\,11$ and $W_3$ to $|1\rangle\otimes g_2$. Stabilizer states in $|1\rangle\otimes\mathbb C^4$ correspond one to one with two-qubit stabilizer states ([[S0373]] (1) one way, the product the other way). The count $60=36+8+16$ is right: there are $32$ full-support states, $16$ of them products.

The orthogonality count also checks. No full-support state works, since three fourth roots of unity never sum to $0$ (the real and imaginary counts would both have to be even, but they add to $3$). Among the $28$ states without full support, only $|11\rangle$ and the three pairs inside $\{00,10,01\}$ with relative sign $-1$ work. Pulled back these are $|111\rangle$ and $(|e_i\rangle-|e_j\rangle)/\sqrt2$. So $|\mathcal B|=56$.

### 1.3 Lemma 2 (b): at least $5$ killing bras for $\operatorname{sr}\le2$ — Correct

$V\subseteq V_1$, $V_1'=\mathcal O\ominus V_1$ is a one-logical-qubit code, and it holds exactly $6$ stabilizer states. Any two of them span $V_1'$. So two of them orthogonal to $W_3$ would give $W_3\in V_1$, i.e. $PW_3=\eta W_3$. That is impossible: a translation by $u\ne0$ is a fixed-point-free involution and cannot preserve a $3$-set, and $Z^v$ needs $v\in\{000,111\}$. The bound $5$ is attained: for $P=Z_1$, $\eta=+1$, $V_1'=\operatorname{span}\{e_1,111\}$ contains $|111\rangle$.

Rank-1 terms do better than $5$ (Section 3 below). That does not affect the lemma.

### 1.4 Theorem A: $51|T|\ge56\chi(\phi)-5t_4$ — Correct

Each step checks:

- $\langle\beta|\otimes\mathbb 1$ sends the target to $\langle\beta|W_3\rangle\phi$, with $\langle\beta|W_3\rangle\ne0$.
- On a term it equals $\langle000|\otimes\mathbb 1$ after the Clifford $C^\dagger$ on $L$, so the image is zero or a scalar multiple of a stabilizer state.
- Hence at least $\chi(\phi)$ images are nonzero, and $k_\beta\le e$.
- The image is $0$ exactly when $\beta$ is orthogonal to every column, i.e. $\beta\perp\operatorname{ran}_L(s)$.
- Double counting gives $5(|T|-t_4)\le\sum_\beta k_\beta\le56e$, which rearranges to $51|T|\ge56\chi-5t_4$.

The argument uses neither optimality nor coefficients, and it needs only $W_3\otimes\phi\in\operatorname{span}T$.

Remark (1), the cap $\frac1{10}$ for weighted bras, is correct as a statement about this method. There are $15$ classes of nontrivial Paulis commuting with $Z_L$ modulo $Z_L$, and $2$ signs, so there are $30$ two-dimensional codes. Each stabilizer state of $\mathcal O$ lies in $3$ of them (the $3$ nontrivial classes of its stabilizer group modulo $\langle-Z_L\rangle$). So the code weights average $\frac1{10}$. Bras outside $\mathcal O$ act through their $\mathcal O$-component, which is zero or a multiple of a stabilizer state, so they give nothing new. Remark (3) and the small-cell remark are right: with $t_4=0$ the class bound first exceeds [[S0317]] at $b=21$ ($\lceil616/51\rceil=13>12$).

### 1.5 Corollaries A1–A4 — Correct (A3 wording: Correct with fix)

- A1 (implies [[S0367]]). Correct. $T_4\subseteq T_E$ by 1.1. For $t_4\le B$: $\frac{49}{51}(56B-5t_4)+2t_4=\frac{2744B-143t_4}{51}\ge\frac{2601B}{51}=51B$, with $2601=51^2$. For $t_4>B$: $49|T|+2|T_E|\ge51t_4>51B$.
- A2. Correct. $(56-5\varepsilon)|T|\ge56B$ in the class $t_4\le(1-\varepsilon)|T|$. The class $t_4=0$ contains $T_E=\emptyset$ and the product decompositions, and $\frac{56}{51}>\frac{51}{49}$.
- A3. Correct. Optimal $T$ are $Z_L$-odd ([[S0316]]; a $Z_L$-even term would be removed by $\Pi^-_{Z_L}$). Theorem A gives $\gamma(3,b)\ge B+\frac{5\kappa}{56}b$ on an infinite set, and the limit exists ([[S0350]]). The implication from [[S0368]] holds: $|T|-t_4\ge B-|T_E|\ge\varepsilon b$, and $\frac5{56}>\frac2{49}$. Fix (wording): "strictly weaker than [[S0368]]" (also in the Status line) is not proved. Proved: [[S0368]] implies the hypothesis of A3, and that hypothesis implies R1. Whether the converse fails is unknown, since both are open. Say "weaker (implied by [[S0368]])".
- A4. Correct; the second sentence is Theorem A applied to the image set $T'$. Fix (minor): "a multiple" should read "a nonzero multiple". The $o(b)$ conclusion for $T'$ needs $|T'|-\lceil b'/2\rceil=o(b)$, which holds only when $b-b'=o(b)$. The displayed inequality is what is proved.

### 1.6 Lemma 3, Corollary 3' (anatomy, S32801) — Correct

- (a) The fibres of an affine $\Sigma$ are cosets of $0\oplus\Delta_0$, and $\Delta/(0\oplus\Delta_0)$ is the graph of $\bar a$.
- (b) The $X$-parts of $\mathcal L_s$ are exactly $\Delta$. Stripping the $R$-part $a\in\Delta_0$ leaves $Q_g=\alpha X^\delta Z^v\otimes Z^w$. Then $\langle x|X^\delta Z^v|x'\rangle=(-1)^{v\cdot x'}$, so $s_{x'}=\eta\alpha^{-1}(-1)^{v\cdot x'}Z^ws_x$ and $\theta\in\{\pm1,\pm i\}$.
- (c) The fibre over $y$ is a coset of $\{\delta:(\delta,0)\in\Delta\}=\ker\bar a$.
- (d) $\dim\Delta=\dim A^L_s+d_s$, and the projection to $\mathbb F_2^b$ has kernel $\ker\bar a$.
- Corollary 3': $e_k+111=e_i+e_j$, so $\ker\bar a\ni e_i+e_j$ gives $A_{111}=A_{e_k}$.

The card statement's trichotomy (Z)/(M)/(X), by $|\ker\bar a|=4,2,1$, is exhaustive and exclusive, and the claims "pairwise disjoint" in (X) and "$A_{e_i}=A_{e_j}$" in (M) hold. Four nonzero slices: a zero slice would put $\operatorname{ran}_L$ inside a hyperplane of $\mathcal O$.

The compressed descriptions ("(Z) is CZ-couplings applied to $\tau\otimes r$", "(X) is CNOT-couplings") are plausible but I did not check them. They are used nowhere, so the verdict is Unchecked and harmless; they appear only as Description text.

### 1.7 Lemma 4 (two Schmidt-rank-4 terms never collapse, S32803) — Correct; its $\psi_{3,3}$ consequence: Correct with fix (attribution)

Each step was rechecked.

1. For unit $s_i$ with $k=1$, $\rho_L=\frac14\Pi_{\mathcal O}$, so $\langle(s_i)_{x'}|(s_i)_x\rangle=\frac14\delta_{xx'}$. Then $J_i$ is an isometry onto $V_i=\operatorname{ran}_R(s_i)$, a stabilizer code of dimension $\operatorname{sr}=4$ (Lemma 1 with the sides exchanged).
2. For $\xi\in K=\mathcal O\cap W_3^\perp$ (closed under conjugation because $W_3$ is real), contraction gives $c_1J_1\xi+c_2J_2\xi=0$.
3. The intersection of two stabilizer codes is the fixed space of the generated group: zero if that group is nonabelian or contains $-\mathbb 1$, otherwise a code of dimension a power of $2$. Since $\dim\ge3$, $V_1=V_2$.
4. Partners exist because the $L$-projection of a Lagrangian is the symplectic complement of its $L$-local part.
5. $Q'J_i=\eta J_iQ^T$: write $s_i=(\mathbb 1\otimes J_i)\Omega$ with $\Omega=\frac12\sum_{x\in P}|x\rangle|x\rangle$, use $(Q\otimes\mathbb 1)\Omega=(\mathbb 1\otimes Q^T)\Omega$ for $Q$ preserving $\mathcal O$, and note that $X\mapsto(\mathbb 1\otimes X)\Omega$ is injective; for a Hermitian Pauli $(Q^T)^{-1}=Q^T$.
6. A Pauli preserving a code commutes with its stabilizers. The $16\leftrightarrow16$ matching is injective, because a partner acting as a scalar on $V$ forces $Q^T$ scalar on $\mathcal O$, i.e. $Q\in\{\mathbb 1,Z_L\}$ up to phase. Hence $U=J_2^\dagger J_1$ satisfies $UQ^TU^\dagger=\eta^{-1}J_2^\dagger Q'J_2$, a phase times a Pauli of $\mathcal O$, using $J_1J_1^\dagger J_2=J_2$.
7. $U=\lambda$ on $K$ and $U$ fixes the line $\mathbb CW_3$, so $U=\lambda(\mathbb 1+(\mu-1)\Pi_w)$.
8. The trace: $\operatorname{Tr}(Z^2)=4$, $\operatorname{Tr}(Z\Pi Z)=\operatorname{Tr}(\Pi Z^2)=1$, $\operatorname{Tr}(\Pi Z\Pi Z)=\langle w|Z_2|w\rangle^2=\frac19$. With $2\operatorname{Re}(\mu-1)=-|\mu-1|^2$ the value is $4-\frac89|\mu-1|^2\in[\frac49,4)$.
9. For Clifford $U$, $UZU^\dagger$ is Hermitian with square $\mathbb 1$, a phase times a Pauli of $\mathcal O$. Its product with $Z$ has trace $0$ on $\mathcal O$ unless it is proportional to $\mathbb 1$ or $Z_L$ there, in which case the trace is $\pm4$. So the trace value above cannot occur. The case $\mu=1$ gives $c_1s_1+c_2s_2=0$.

The consequence "a decomposition of $\psi_{3,3}$ by Schmidt-rank-4 terms needs at least 4 terms" is true. But Lemma 4 plays no role in it, contrary to S32803 (Description), S32807 and Section 2 of the route file. No two-term decomposition of $\psi_{3,3}$ exists at all ($\gamma(3,3)=3$). Every three-term decomposition is optimal and one of the two of [[S0321]], which contain product terms. So [[S0321]] alone gives $N\ge4$.

More generally, a pure decomposition over $\mathcal D(3,b)$ needs a $4$-dimensional code inside the odd sector of $R$, of dimension $2^{b-1}$, so $b\ge3$. There $N\ge B+1\ge3$ by [[S0317]]. So "$N\ne2$ for every $b$" in S32807 is vacuous for $\psi_{3,b}$.

The genuine content of Lemma 4 is for general $\phi$. Combined with Theorem A it gives $\chi(W_3\otimes\phi)=2\iff\chi(\phi)=1$ (Section 3.2, PROVED there). Fix: S32803's `uses` should cite [[S32800]] (Lemma 1, whose proof is in S32800's pointer) rather than [[S32801]] (Lemma 3 is not used). Its Description and S32807's should attribute $N\ge4$ at $b=3$ to [[S0321]] and state the $\chi(\phi)=1$ use.

### 1.8 Proposition B: $\sum_{T_4}2^{-\tilde d_s}\le14e$ — Correct

**(F1).** $Q_L=X_iX_j$ and $iX_iZ_iX_j=Y_iX_j$ are Hermitian. Since $X^{e_i+e_j}$ sends only $111$ to $e_k$, $\langle e_k|\otimes\mathbb 1$ applied to $(\mathbb 1+\epsilon Q_L\otimes Z^c)s$ is $s_{e_k}+\epsilon\langle e_k|Q_L|111\rangle Z^cs_{111}$. The matrix elements are $\langle e_k|X_iX_j|111\rangle=1$ and $\langle e_k|Y_iX_j|111\rangle=-i$, so all four $\omega$ occur. The map is a Pauli projection followed by restrictions, so it is zero or a stabilizer state up to scalar. On the target it gives $\phi$, because $\psi_{111}=0$. Each $F$ therefore annihilates at most $e$ terms.

**(F2).** $Z_jW_3=W_3-2|e_j\rangle$, so $\langle e_i+e_j|Z_jW_3\rangle=0$ and $\langle e_i+e_j|W_3\rangle=2$. Hence $G(W_3\otimes\phi)=2\phi$. The bra $(|e_i\rangle+|e_j\rangle)/\sqrt2$ is a stabilizer state.

**(i).** $s_{111}=\theta Z^{c_s}s_{e_k}$, with $c_s$ defined modulo $\Delta_0^\perp$. Then $F(s)$ vanishes iff $\omega\theta(-1)^{(c+c_s)\cdot y}=-1$ on the coset $A$, iff $c\in c_s+\Delta_0^\perp$ and $\omega$ takes the one value forced. That is $2^{b-d_s}$ pairs out of $4\cdot2^b$, so the kill probability is exactly $2^{-d_s-2}$.

**(ii).** The column of $(\mathbb 1+\epsilon Z_j\otimes Z^\alpha)s$ at $y$ is $\kappa(y)(1+\epsilon(-1)^{x(y)_j+\alpha\cdot y})|x(y)\rangle$. The map $(\epsilon,\alpha)\mapsto\epsilon(-1)^{\alpha\cdot y}|_{\tilde A_s}$ is a surjective homomorphism onto the $2^{\tilde d_s+1}$ affine sign functions on $\tilde A_s$, since an affine function on a flat extends to $\mathbb F_2^b$. Its fibres have size $2^{b-\tilde d_s}$. So the probability is at least $2^{-\tilde d_s-1}$; "at least" because columns with $x(y)\notin\{e_i,e_j\}$ are killed anyway.

**(iii).** Corollary 3' gives the cover, and $d_s\le\tilde d_s$; $3\cdot4+2=14$.

Hand check on the block decomposition of $\psi_{3,3}$, both forms: $\frac12(u\otimes u+v\otimes v)-|111\rangle|111\rangle$ and $\frac12(u\otimes v+v\otimes u)+|111\rangle|111\rangle$ (expanded by hand, both equal $W_3\otimes W_3$).
- (F2): the point term is killed by every $G$, since $\beta(111)=0$. The product terms are never killed, since $G(u\otimes r)=\langle\beta|u\rangle r=2r$ because $\langle\beta|Z_ju\rangle=0$, and likewise for $v$. So equality holds with $e=1$.
- (F1): $F(u\otimes u)=(\mathbb 1+\omega Z^c)u$ and $F(v\otimes v)=(\mathbb 1-\omega Z^c)v$, which never vanish together, and the point term is never killed. So each $F$ kills at most $1=e$, as required. The route file's "contribute $\frac1{16}$ each" is the kill probability $2^{-d-2}$ with $d=2$; the contribution to the sum in (i) is $2^{-d}=\frac14$. Fix (wording only).

### 1.9 Corollaries B1, B2 and the constant $25.2$ — Correct

From $|T|-t_4\le\frac{56}5e$ and $t_4\le2^d\sum_{T_4}2^{-\tilde d_s}\le14\cdot2^de$ we get $|T|\le K_de$, hence $|T|\ge\frac{K_d}{K_d-1}\chi$. Next, $\frac{56}5+14=25.2$. For fixed $d$, the number of rank-4 terms with $\tilde d_s\le d$ is at most $14\cdot2^de=o(b)$ when $\lambda(3)=\frac12$. "R1 in every class where a fraction $\kappa$ of terms has $\operatorname{sr}\le2$ or $\tilde d\le d$" follows: $e\ge\kappa|T|/(25.2\cdot2^d)$.

### 1.10 Reduction S32806 — Correct; Description should record the converse

Negating the hypothesis of Q4 gives more than $\delta|T|$ terms with $\operatorname{sr}\le2$ or ($\operatorname{sr}=4$, $\tilde d_s\le d_0-1$). Each of these contributes at least $2^{-d_0}$ to $(|T|-t_4)+\sum_{T_4}2^{-\tilde d_s}$, so $e\ge\frac{\delta|T|}{25.2\cdot2^{d_0}}$. With $|T|\ge B\ge\frac b2$, $|T|\ge\frac b2+\frac{\delta b}{50.4\cdot2^{d_0}}$, and $\frac1{50.4}>\frac1{51}$. The constant is right (slightly lossy).

Fix (Description of S32805 and S32806). The converse is trivial. If $\lambda(3)>\frac12$, then every decomposition has $|T|\ge\gamma(3,b)\ge\lambda(3)b$, because $\lambda=\inf_b\gamma(3,b)/b$ by subadditivity ([[S0350]]). So Q4 holds with $\varepsilon=\lambda(3)-\frac12$. Hence S32805 is equivalent to S32804, and S32806 is a localisation of R1, not a weakening. The value of S32805 is that it names where a counterexample must live (Corollary B2). "The smallest statement that finishes R1" should read "an equivalent form of R1 restricted to the only class that can fail".

### 1.11 Minor remarks — wording only

- Section 1.8 of the route file says Proposition B does not use the junk-row identity $\sum_sc_ss_{111}=0$. Every functional that reads the row $111$ uses it through linearity: (F1) is the row $e_k$ plus $\omega Z^c$ times the row $111$, and it sees $W_b$ only because $\psi_{111}=0$; Theorem A's bras do the same. What is true is that no argument uses that identity on its own.
- "The rank of $\alpha|0\rangle+W_{b-m}$ with $\alpha\ne0$ is $\lceil(b-m+1)/2\rceil$" (Section 2, "why stuck"). I did not check this for general $\alpha$. For $\alpha=1$ it is the $g_n$ computation of [[S0030]]. For general $\alpha$ only the weighted lower bound $\lceil(b-m)/2\rceil$ is carded ([[S0317]], Lean `w_weighted_lower`). It is informal and not used.

## 2 Hand tests on known decompositions

All by hand; $e=|T|-B$; "pairs" means $\sum_\beta k_\beta$ in Theorem A.

1. **$\psi_{3,3}$, both block forms** ($|T|=3$, $t_4=0$, $e=1$). In the compressed picture the $L$-ranges are $u\mapsto2|{+}{+}\rangle$, $v\mapsto$ the CZ state, and $|111\rangle\mapsto|11\rangle$. Each is orthogonal to $15$ two-qubit stabilizer states, and $3$ of these are $W_3$-orthogonal, so each term is killed by exactly $12$ bras: $36$ pairs. Theorem A: $15\le36\le56$, and $153\ge112$. No bra kills two terms: being orthogonal to two of the three ranges means being orthogonal to $g_2$ (for example $u+v\mapsto2g_2$ and $2|{+}{+}\rangle-|11\rangle=g_2$), so $k_\beta\le1=e$ as required. Proposition B: checked in 1.8.
2. **Block decomposition of $\psi_{3,6}$** ($|T|=5$, all products, $e=2$). The $12$ bras orthogonal to $u$ kill both $u\otimes u_{B_j}$, giving $k_\beta=2=e$, so the per-bra bound is attained. In all, $60$ pairs, and $25\le60\le112$. (F1) with $c=0$, $\omega=-1$ kills both $u$-terms ($c|_{B_j}\in\{000,111\}$ is the killing set), which is the drop $2=d_L$ of REPORT 4.2. The $v$-terms give $2v_{B_j}\ne0$, and the point term is never killed.
3. **Pairing decomposition** ($W_3=(|e_1\rangle+|e_2\rangle)+|e_3\rangle$ times the pair decomposition of $W_b$; $|T|=2B$, $e=B$). A bra orthogonal to $e_1+e_2$ kills $B$ terms, so $k_\beta=B=e$ is tight. It cannot also kill an $e_3$-term, since that would make it orthogonal to $W_3$. (F2) with $(i,j)=(1,2)$ kills exactly the $B$ terms $e_3\otimes r_c$ (tight) and never kills $(e_1+e_2)\otimes r_c$ ($G=2r_c$). Theorem A reads $102B\ge56B$.
4. **Entangled variant of the pairing** (REPORT Section 3, terms $|e_1f_j\rangle+|e_2f_{j'}\rangle$). These have $\operatorname{sr}=2$ and $t_4=0$; with $|T|\approx\frac32b$ everything is slack.
5. **A Schmidt-rank-4 term** ($b=2$): $s=\frac12\sum_{x\in P}|x\rangle|x_2x_3\rangle$, class (X), $\tilde d=2$. No bra on $L$ kills it, since its range is $\mathcal O$. $G$ with $(i,j)=(1,2)$ kills it iff $\epsilon=-1$ and $\alpha_1=1$: $2$ of $8$ pairs, $\ge2^{-3}$ as claimed.
6. **Small cells of REPORT 4.3** ($|T_E|\le2$ at (3,4), $0$ at (3,6)). Theorem A is slack there, as line 01 says.

No test strains any inequality. The tests attain the per-bra and per-functional caps $k\le e$, which shows that the double counting is the only loss.

## 3 Comparison with line 02, and two observations

### 3.1 Line 02, Theorem 3 at $a=3$

Line 02's $T_{\max}$ at $a=3$ is the set of terms with $\mathcal L_s\cap\mathcal P_L=\{0,(0,\mathbf 1_L)\}$ (its Lemma 2 (e)). That is $k=1$ in Lemma 1, i.e. $T_{\max}=T_4$.

Theorem A implies $26|T|\ge27B-t_4$. I rechecked the route file's derivation: $\frac{26}{51}(56B-5t_4)+t_4=\frac{1456B-79t_4}{51}\ge27B$ iff $t_4\le B$, and the case $t_4>B$ is trivial since $|T|\ge t_4$.

Theorem A is stronger on every count:
- per unit of $B-t_4$ it gives $\frac5{51}\approx0.098$ against $\frac1{26}\approx0.038$;
- the class bound at $t_4=0$ is $\frac{56}{51}$ against $\frac{27}{26}$;
- under line 02's Q1(3) the slope gain is $\frac{5\varepsilon}{56}$ against $\frac{\varepsilon}{26}$.

The scopes differ. Theorem A is for $a=3$ and any $\phi$; line 02 is for $\phi=W_b$ and any $a\ge3$. So at $a=3$ line 02's Theorem 3 (S32830) is subsumed, but S32830 stays needed for $a\ge4$. The proofs are independent: line 02 uses row absence, the pigeonhole over $24$ (class, sign) pairs and the cap [[S0363]]; line 01 uses $56$ contractions. I did not referee line 02's proof (that is line 05's job). Nothing in line 01 depends on it.

### 3.2 Observations (PROVED here; card S32941)

**(a) Rank-1 terms are killed by at least $12$ bras.** Let $s$ be $Z_L$-odd with $\operatorname{sr}(s)=1$, so $\operatorname{ran}_L(s)=\mathbb C\lambda$ for a stabilizer state $\lambda\in\mathcal O$. In the compressed picture, exactly $15$ two-qubit stabilizer states are orthogonal to a given one: for $|00\rangle$ there are $3$ basis states and $3$ lines avoiding $00$ times $4$ phases, and Clifford maps act transitively.

At most $3$ of these $15$ are orthogonal to $W_3$. The $4$ states orthogonal to $W_3$ (Lemma 2 (a)) span $K=\mathcal O\cap W_3^\perp$, so a $\lambda$ orthogonal to all four would lie in $\mathbb CW_3$. But $W_3$ has a $3$-point support, so it is not proportional to a stabilizer state. Hence at least $12$ bras of $\mathcal B$ kill $s$. With $n_1,n_2$ the numbers of terms of Schmidt rank $1,2$, the double count of Theorem A becomes
$$12\,n_1+5\,n_2\ \le\ 56\,(|T|-\chi(\phi)).$$
For a product decomposition ($n_1=|T|$) this gives $|T|\ge\frac{14}{11}\chi(\phi)$, and for $\psi_{3,b}$, $|T|\ge\frac{14}{11}\lceil b/2\rceil$.

That beats the product-class bounds $\frac{27}{25}$ (REPORT, Remarks after Theorem 5), $\frac{56}{51}$ (A2) and $\frac54$ (unadopted S4812). Checks: at $\psi_{3,3}$, $\lceil28/11\rceil=3=\gamma(3,3)$, tight. At the block decomposition of $\psi_{3,6}$, $\lceil42/11\rceil=4\le5$. On the block family $b=3l$, $(2l+\lceil l/2\rceil)\ge\frac{14}{11}\lceil\frac{3l}2\rceil$. At the pairing decomposition, $2B\ge\frac{14}{11}B$. In test 1 each product term has exactly $12$ killers.

**(b) $\chi(W_3\otimes\phi)=2$ iff $\chi(\phi)=1$.** "If" holds because $W_3\otimes\phi$ is not a stabilizer state and $\chi(W_3)=2$. For "only if", let $T$ be optimal with $|T|=2$; it is $Z_L$-odd by [[S0316]]. Theorem A gives $102\ge56\chi(\phi)-5t_4\ge56\chi(\phi)-10$, so $\chi(\phi)\le2$. If $\chi(\phi)=2$, the same inequality forces $t_4=2$. Both coefficients are nonzero, since one term of Schmidt rank $4$ cannot equal a product. Lemma 4 then gives $\phi=0$, a contradiction.

So $W_3\otimes\phi$ costs at least one more term than $\phi$ whenever $\chi(\phi)=2$. Nothing in the ledger gave this for general $\phi$; for $\phi=W_b$ it is [[S0317]]. This is the one place where Lemma 4 adds to Theorem A.

## 4 Novelty against the cards

**Adopted ledger** (searched in `INDEX.md` and `ledger/cards/` for Schmidt rank, entangled terms, $\psi_{3,b}$, $W_3\otimes$, and bras on $L$). The only cards on this question are [[S0363]], [[S0366]], [[S0367]] and [[S0368]].
- Theorem A strictly strengthens [[S0367]] and implies it (A1).
- (F1) at $c=0$ is the computation inside [[S0363]]. The $Z^c$-twisted, averaged form and the $2^{-d}$ charging are not in any adopted card.
- Proposition B, Lemma 3 and Lemma 4 are new relative to the adopted ledger.

**Unadopted rounds 41–45** (the user decided not to adopt them; line 01 lists S4812 and S5399 as skimmed).
- S4812 already has an inequality of the same shape: $14|T|\ge15B-|S_{2,E}|$, with $S_{2,E}$ the Schmidt-rank-4 terms with four-point support. Only the rank-4 terms enter negatively. Its composite slices $s(e_k)+\omega s(111)$ are (F1) at $c=0$. Theorem A is independent of S4812 and sharper per unit of $B-t_4$ ($\frac5{51}$ against $\frac1{14}$), and it holds for any $\phi$. S4812's product bound $\frac54B$ beats A2 but not 3.2 (a).
- S5399 localises R1 on a sum of $R$-pair dimensions, a dimension-type obstruction resembling Corollary B2. It is unverified here.

Fix: S32800's Description should name S4812 as an earlier unadopted relative, so that the priority record is honest.

## 5 The proposed cards

| card | verdict | fix |
|---|---|---|
| S32800 | Correct | Description: "strictly weaker" to "weaker (implied by [[S0368]])"; cite unadopted S4812 as relative; optionally point to S32941 |
| S32801 | Correct | Description: the compressed forms of classes (Z), (X) are Unchecked (not used) |
| S32802 | Correct | none (route-file wording: in the $\psi_{3,3}$ check, "$\frac1{16}$" is the kill probability, not the contribution) |
| S32803 | Correct | `uses`: [[S32800]] (Lemma 1) instead of [[S32801]]; Description: $N\ge4$ at $b=3$ is [[S0321]] alone; the real use is 3.2 (b) |
| S32804 | Correct (question) | merge into the coordinator's R1 card if one exists |
| S32805 | Statement fine | Description: equivalent to [[S32804]] (1.10); it localises R1, it does not weaken it |
| S32806 | Correct | Description: record the trivial converse, so S32805 is equivalent to S32804 |
| S32807 | Statement needs fix | first form lacks $Z_L$-, $Z_R$-oddness, so "Equivalently" fails as written; replace by S32940 |

**S32807 in detail.** The first form quantifies over decompositions into arbitrary stabilizer states with a rank-4 reduced state on $L$. Such terms need not be $Z_L$-odd: the $L$-marginal group may be $\langle Z_1\rangle$, say. The operator form quantifies over Clifford encoders of $\mathcal O$ into the odd sector, i.e. over $\mathcal D(3,b)$-terms.

Projecting a general pure decomposition by $\Pi^-_{Z_L}\Pi^-_{Z_R}$ lands in $\mathcal D(3,b)$ but can lower Schmidt ranks, so the image need not be pure. Hence the first form implies the second, and the converse is not shown. S32940 states the question over $\mathcal D(3,b)$, where the two forms are equivalent.

**Proof of that equivalence (PROVED).**
- From a term to an encoder: $s\in\mathcal D(3,b)$ with $\operatorname{sr}=4$ gives $J_s=2\sum_x(s)_x\langle x|$, a Clifford encoder into the odd sector (Lemma 4, steps 1, 4–6). Since $s_x$ is $Z_R$-odd, so is its range.
- From an encoder to a term: a Clifford encoder $J$ onto a code $V$ gives $(\mathbb 1\otimes J)\Omega$. It is fixed by $-Z_L\otimes\mathbb 1$, by the $b-2$ generators of the stabilizer group of $V$, and by $Q_a\otimes Q'_a$ for $4$ independent Paulis $Q_a$ of $\mathcal O$. Here $Q'_a$ represents $JQ_a^TJ^\dagger$, and the sign is forced to be $\pm1$ because $Q'_aJQ_a^T\propto J$. Operators with a common eigenvector commute, and the $b+3$ of them are independent. So it is a stabilizer state, of Schmidt rank $4$ and $Z_R$-odd.
- The sums match: $\sum_\nu c_\nu(\mathbb 1\otimes J_\nu)\Omega=W_3\otimes W_b$ iff $\sum_\nu c_\nu J_\nu=2|W_b\rangle\langle W_3|$ on $\mathcal O$, because $(\mathbb 1\otimes2|W_b\rangle\langle W_3|)\Omega=W_3\otimes W_b$ and $X\mapsto(\mathbb 1\otimes X)\Omega$ is injective.

S32807's Description also needs fixing. "$N\ne2$ for every $b$ ([[S32803]])" is vacuous here: pure terms need $b\ge3$, and then $N\ge B+1\ge3$ by [[S0317]]. "At $b=3$, $N\ge4$" is [[S0321]] alone.

## 6 Cards written (`cards-06/`)

- S32940 (question): S32807 restated over $\mathcal D(3,b)$, with the equivalence to the operator form proved in Section 5. Adopt it instead of S32807.
- S32941 (proposition, proved here, unrefereed): (1) $12n_1+5n_2\le56(|T|-\chi(\phi))$, so product decompositions need $\frac{14}{11}\chi(\phi)$ terms; (2) $\chi(W_3\otimes\phi)=2\iff\chi(\phi)=1$. Optional; it needs its own referee.

Ids S32942–S32959 are unused. Nothing in `ledger/` was edited.

## Hand-back

All proofs of line 01 check. Verdicts:
- Lemma 1, Lemma 2 (a) (60 states in $\mathcal O$, 4 orthogonal to $W_3$, $|\mathcal B|=56$), Lemma 2 (b) (at least 5 of the 6 states of the complementary code kill a term of Schmidt rank at most 2; attained): **Correct**.
- Theorem A, $51|T|\ge56\chi(\phi)-5t_4$ (S32800): **Correct**. Every step is rechecked; no optimality is used; the cap $\frac1{10}$ remark is right.
- A1 (implies S0367; $2601=51^2$), A2, A4: **Correct**. A3: **Correct with fix**: "strictly weaker than S0368" is unproved; say "implied by S0368".
- Lemma 3 and Corollary 3' (S32801): **Correct**. The compressed CZ/CNOT forms are Unchecked and unused.
- Lemma 4 (S32803): **Correct**; the Clifford trace $4-\frac89|\mu-1|^2\in[\frac49,4)$ is rechecked. The $\psi_{3,3}$ claim ($N\ge4$) is **Correct with fix**: it follows from S0321 alone. "$N\ne2$" is vacuous for $\psi_{3,b}$ (S0317 already gives $N\ge3$). `uses` should cite S32800, not S32801.
- Proposition B (S32802): **Correct**. The kill probabilities are exactly $2^{-d-2}$ for (F1) and at least $2^{-\tilde d-1}$ for (F2); $12+2=14$. B1, B2, the constant $25.2$: **Correct**.
- Reduction S32806, constant $\delta/(51\cdot2^{d_0})$: **Correct**. Fix (Descriptions of S32805, S32806): the converse is trivial ($\gamma(3,b)\ge\lambda(3)b$), so S32805 is **equivalent** to R1. It localises R1; it does not weaken it.
- S32807: **statement needs fix**. Its first form lacks $Z_L$/$Z_R$-oddness, so "Equivalently" fails. Replaced by S32940.
- Hand tests: both forms of the $\psi_{3,3}$ block (36 pairs, each $k_\beta\le1$), the $\psi_{3,6}$ block (60 pairs, $k_\beta=2=e$ attained), pairing ($k_\beta=B=e$ attained), and one rank-4 term ($2/8\ge1/8$). All consistent; none strains.
- Line 02 comparison: $T_{\max}=T_4$. Theorem A implies line 02's Theorem 3 at $a=3$ and is stronger ($\frac5{51}$ vs $\frac1{26}$ per unit, $\frac{56}{51}$ vs $\frac{27}{26}$, $\frac{5\varepsilon}{56}$ vs $\frac\varepsilon{26}$). S32830 is still needed for $a\ge4$.
- Novelty: new against the adopted ledger. The unadopted S4812 (round 42) has the same shape, $14|T|\ge15B-|S_{2,E}|$, with a weaker constant; S32800 should cite it.
- Fix cards: S32940 (S32807 restated over $\mathcal D(3,b)$, equivalence proved); S32941 (observation: rank-1 terms are killed by 12 bras, so product decompositions need $\frac{14}{11}\chi(\phi)$ terms; $\chi(W_3\otimes\phi)=2\iff\chi(\phi)=1$; needs a referee).
