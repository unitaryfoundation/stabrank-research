# Line 23 (referee of line 11): W-stability adversary, cards S33060–S33066

Status: DONE. All seven cards checked. S33060, S33061, S33064, S33065 and S33066 are Correct. S33062 is Correct with a proof patch. S33063 stays OPEN. No Statement is false. One fix card: S33230 (the existential form of weak W-stability that S33062 actually assumes).

Ids for fix cards: S33230–S33249 (`cards-23/`).

## 0 Inputs read

- `00-brief.md`, `00-brief-wave2.md`.
- Object: `11-w-stability-adversary.md` (all sections), `cards-11/` S33060–S33066.
- Background: `09-w-stability-proof.md` 1.1–1.2 (gadgets, Theorem B, (G5), Theorem A); `03-d2-slope.md` 1.2–1.5 (Lemma B, Lemma C, Theorem D, Theorem H); `cards-03/` S32863, S32865, S32866, S32868, S32869; `cards-10/S33037`; `writeup/wstate/main.tex` Sections 2–3 ((P1)–(P3), Example W4, Lemmas reduce/sep/xsparse, Proposition weighted); ledger S0031. For (D2) I also read the verdict line of `07-referee-03.md` (S32863 refereed Correct there); I did not read `22-referee-09.md`, so the (G5) recursion below is checked independently of line 22.

All verdicts below are mine, from the proofs as written plus the hand checks shown. No code, no numerics.

## 1 Verdicts

### 1.1 S33060 lifting lemmas and the count (L): Correct

(i) Linear lift. $s=\mathbf 1_Ai^q$, $A=p+V$, $a\notin V$. $\Pi_{\pm X^a}s=\frac12(s\pm X^as)$; $X^as$ is supported on $A+a$, disjoint from $A$, so $X^as\ne\pm s$, and by (P1) both pieces are nonzero stabilizer states. Since $|s|$ is constant and nonzero on $A$, each piece is supported on all of $A\sqcup(A+a)=p+(V+\langle a\rangle)$, a flat of dimension $d+1$. $\Theta$: $2\cdot2^{-d-1}=2^{-d}$. Correct. (The sentence about commuting with $L_s$ in the proof is superfluous but true.)

(ii) Quadratic lift. If $\dim A=d\le m-2$, an affine bijection (CNOT/$X$ circuit, a Clifford preserving flat dimensions) puts $A$ inside $\{x_1=x_2=0\}$, so $s=\phi_*(\delta_{00}\otimes s')$ with $s'$ a stabilizer state (P2). Hand check of the identity: $q(y)=y_1y_2+y_1+y_2$ takes values $0,1,1,1$ at $00,10,01,11$, so $\mathbf 1+(-1)^q=(2,0,0,0)=2\delta_{00}$; $(-1)^q=i^{2y_1y_2+2y_1+2y_2}$ is a full-support stabilizer state. Both pieces have support $\phi(\mathbb F_2^2\times A')$, dimension $d+2$. Charges: $2\cdot2^{-(d+2)/2}=2^{-d/2}$ kept, $2\cdot2^{-d-2}=2^{-d-1}$ (so $\Theta$ halves). Correct.

Count. A term of dimension $d\le w$ reaches dimension $\ge w+1$ with $g=\lceil(w+1-d)/2\rceil$ quadratic steps, i.e. $2^g\le2^{\lceil(w+1)/2\rceil}$ terms (worst case $d=0$), and $d+2g\le w+2\le m$. Replacing each of the $t$ low terms gives a set with no term of dimension $\le w$, still spanning $W_m$, of size $\le|S|+(2^{\lceil(w+1)/2\rceil}-1)t$ (coincidences with existing terms only lower it). So $\mathrm{ex}_w(m)\le\mathrm{ex}(S)+(2^{\lceil(w+1)/2\rceil}-1)t$, which is the stated bound. Checked $w=3$ ($d=0$: two quadratic steps, $4=2^2$ terms) and $w=4$ ($d=0$: three steps, $8=2^3$). $\mathrm{ex}_w(m)$ is finite (the Fourier expansion: $\sum_\ell(-1)^{\ell_i+\ell\cdot x}=2^m[x=e_i]$, all characters full-support), $\ge0$ by S0030, nondecreasing in $w$. Correct.

Cosmetic: the Statement of S33060 does not repeat the range $0\le w<m$ of the file (for $w\ge m$ the minimum is over the empty set); the count bound assumes $m\ge w+2$, which covers it. No fix card needed.

### 1.2 S33061 equivalence of forms: Correct

Write $D_w=2^{\lceil(w+1)/2\rceil}-1$ (the file uses the weaker linear $2^{w+1}-1$; either works).

- (1)⇒(2). Let $S$ span $W_m$ with every dimension $>w$, $m\ge m_0$. It has no low term, while (1) would give $\ge\beta m>0$ of them if $|S|\le(\frac12+\epsilon)m$. So $|S|>(\frac12+\epsilon)m$ and $\mathrm{ex}(S)>\epsilon m-\frac12$; hence $\mathrm{ex}_w(m)\ge\frac\epsilon2m$ for $m\ge\max(m_0,1/\epsilon)$. Same $w$. Correct.
- (2)⇒(1). With $\epsilon=c/2$: $|S|\le(\frac12+\epsilon)m$ gives $\mathrm{ex}(S)\le\epsilon m$, and S33060 gives $t\ge(c-\epsilon)m/D_w=\frac c{2D_w}m$ low terms ($m\ge w+2$). Correct.
- (1)⇒(3). Each low term contributes $\ge2^{-w}$: $\Theta\ge\beta2^{-w}m$. Correct.
- (3)⇒(1). Shrink $\epsilon$ to $\le\frac12$, so $|S|\le m$; terms of dimension $>w$ contribute $\le m2^{-w-1}$; low terms contribute $\le1$ each; so there are $\ge(\theta-2^{-w-1})m\ge\frac\theta2m$ of them once $2^{-w-1}\le\theta/2$. Correct.

Remark (i) (form 3 implies WS of S33037): for a stabilizer state with support $p+V$, $\mathcal L(v)\cap L_Z=\{(0,b):b\in V^\perp\}$, so $\dim_{L_Z}v=m-(m-d)=d$ is the support dimension; take $\mathcal M=L_Z$. Correct. Remark (iii) calibrations rechecked: pairings $\frac m2\cdot\frac12=\frac m4$; $W_4$-blocks $2\cdot\frac18$ per $4$ qubits $=\frac m{16}$; $W_3$ blocks $2\cdot\frac14$ per $3$ qubits $=\frac m6$.

**One false sentence in the file (not in a card).** Remark (ii) says "$\Theta$ is invariant under lifting, so … every decomposition with all dimensions $>w$ obtained by lifting $S_0$ has at least $2^{w+1}\Theta(S_0)$ terms." This holds for the *linear* lift of 1.1 only. With the quadratic lift of 1.4 it fails: lift each pair of a pairing of $W_m$ ($m$ even, $\Theta(S_0)=\frac m4$) once quadratically, giving $m$ terms of dimension $3>w=2$, while $2^{3}\Theta(S_0)=2m$. Fix: insert "linear" in Remark (ii). The card description already says "linear lifting keeps the charge", so S33061 is unaffected.

The card's last sentence ("By [[S33064]] any valid $w$ is $\ge4$") is correct given 1.4 below: $\mathrm{ex}_w\le\mathrm{ex}_3$ for $w\le3$ and $\mathrm{ex}_3(5^H)\le3$, so (2) fails for $w\le3$, hence so does (1) (which gives (2) with the same $w$).

### 1.3 S33062 reduction to S32866: Correct with a proof patch (statement true as written)

Steps, rechecked.
- Slice. $\delta_{n,2}|_{x_1=1}=\mathbf 1_{\{|y|=1\}}=\mathbf 1_{E_{n-1}}$, and $T^{(1)}$ (nonzero slices, one preimage chosen per element) spans it on exactly $n-1$ qubits with $|T^{(1)}|\le r$. With $r\le\frac n2+K$: $\mathrm{ex}(T^{(1)})\le r-\lceil\frac{n-1}2\rceil\le K+\frac12$, so $\le K+1$ as used (for integer $K$ it is in fact $\le K$).
- Low slices. S33060 (needs $n-1\ge w+2$, which the card assumes) gives $t\ge(\mathrm{ex}_w(n-1)-K-1)/(2^{w+1}-1)$ elements of dimension $\le w$. If $\dim A_u\le w$ then $A_s\cap\{x_1=1\}$ is $A_s$ or a hyperplane coset of it, so $d_s\le w+1$ and $\dim U_s\le w+2$; distinct $u$ have distinct chosen preimages.
- Rarity. (D2) = [[S32863]] (refereed Correct in `07-referee-03.md`; I rechecked it: Lemma B with the uniform measure on the $2^n-2$ cuts, $\rho=\lceil\frac n2\rceil-1$ from [[S0317]], kill probability $\ge2^{-u}-2^{2-n}$) with $t=w+2$: at most $2^{w+2}(r-\lceil\frac n2\rceil+1+r2^{2-n})$ terms have $\dim U_s\le w+2$. If $r\le n$ and $n\ge8$, $r2^{2-n}\le8\cdot2^{-6}<1$, so $t\le2^{w+2}(K+2)$. Combining gives the displayed inequality.
- Conclusion. If $\chi(D^n_2)\le\frac n2+K$ along infinitely many $n$ with $K$ fixed, $\mathrm{ex}_w(n-1)$ is bounded along them, contradicting $\mathrm{ex}_w\to\infty$. Correct.

Gap (proof only). The proof assumes $r\le n$; the card's quantitative Statement has no restriction on $K$. For $K>\frac n2$ the inequality holds trivially: lifting a pairing of $W_{n-1}$ (S33060) gives $\mathrm{ex}_w(n-1)\le(2^{\lceil(w+1)/2\rceil}-1)\lceil\frac{n-1}2\rceil<2^{w+1}\frac n2$, below the right side $(2^{w+1}-1)2^{w+2}(K+2)$. For $K\le\frac n2$, $r\le n$ holds. So the Statement is true as written; add this line to the proof.

Bookkeeping fixes for the coordinator (no new card): add [[S32863]] to `uses` of S33062 (it is the (D2) input, not an assumption), and [[S0030]] (the slice excess and the trivial bound). The card writes "If there is $w$ with $\mathrm{ex}_w(m)\to\infty$ ([[S33063]] …)" while S33063 is the case $w=4$; the reduction is proved for every fixed $w$, and `assumes: [S33063]` is a valid special case. The side claim "implied by S32865 whenever $w_K$ is bounded" is correct, but gives $\mathrm{ex}_w(m)\ge K$ for odd $m$, not $>K$ as the file says; irrelevant for $\to\infty$.

### 1.4 S33064 constructions: Correct

Blocks, each checked by hand (a term on block $B$ tensored with $\delta_0$ off $B$ keeps its support dimension).
- $W_3$ block. $O_3=\{100,010,001,111\}$, a $2$-flat; $e_2=x_1x_2+x_1x_3+x_2x_3$ is $0$ on weight $1$ and $1$ at $111$, so $\mathbf 1_{O_3}+(-1)^{e_2}\mathbf 1_{O_3}=2\mathbf 1_{E_3}$; two terms of dimension $2$.
- $W_4$ block. On $O\subset\mathbb F_2^4$ with $y=(x_1,x_2,x_3)$, the weight-one strings are $|y|\le1$ ($e_4\leftrightarrow y=0$) and $e_2(y)\equiv\binom{|y|}2$ is $0,0,1,1$ at $|y|=0,1,2,3$; so $\mathbf 1_O+(-1)^{e_2(y)}\mathbf 1_O=2\mathbf 1_{E_4}$, two terms of dimension $3$.
- (G5). $\binom k2\bmod2$ is $0,1,0$ at $k=1,3,5$; so $\frac12(1+(-1)^{e_2})\mathbf 1_{O_5}=\mathbf 1_{\{|x|\in\{1,5\}\}}=\mathbf 1_{E_5}+\delta_{\mathbf 1_5}$, two terms of dimension $4$.

(a) $\mathrm{ex}_0(m)=0$, $m\ge2$: pairs, plus one $W_3$ block for odd $m$ ($\frac{m-3}2+2=\lceil\frac m2\rceil$). Correct.
(b) $m\equiv0$: $W_4$ blocks; $m\equiv3$: $W_4$ blocks and one $W_3$ block ($\frac{m-3}2+2$). $m=4a+6$: two $W_3$ and $a$ $W_4$ blocks, $2a+4=\lceil\frac m2\rceil+1$; $m=4a+9$: three $W_3$ blocks, $2a+6=\lceil\frac m2\rceil+1$; $m=5$ by hand: the $W_3$ block on $\{1,2,3\}$ and $\mathbf 1_{\{e_4,e_5\}}$ lifted by $X_1$ to support $\{e_4,e_5,e_1+e_4,e_1+e_5\}$ (dimension $2$): $4=\lceil\frac52\rceil+1$ terms, all of dimension $2>1$. This covers every $m\ge5$. Correct.
(c) $W_4$ blocks. Correct.
(d) $g=\lceil\frac{w-2}2\rceil$: $3+2g\ge w+1$; each block gives $2^{g+1}$ terms. Remainder $\rho\in\{1,2,3\}$ qubits: a point costs $2^{\lceil(w+1)/2\rceil}$, a pair $2^{\lceil w/2\rceil}$, a $W_3$ block $2\cdot2^{\lceil(w-1)/2\rceil}=2^{\lceil(w+1)/2\rceil}$, all $\le2^{1+\lceil w/2\rceil}\le2^{(w+3)/2}$. Total $2^{g+1}\lfloor\frac m4\rfloor+2^{(w+3)/2}-\lceil\frac m2\rceil\le(2^g-1)\frac m2+2^{(w+3)/2}$. Correct (for $m\ge w+2$, implicit).
(e) Recursion on $5^H$ qubits, rechecked independently of line 22. Level $0$: (G5) on each block $B$ gives $\mathbf 1_{E_m}=\sum_B(\text{2 terms})-\sum_B\delta_{\mathbf 1_B}$. The exported points have disjoint supports, so they are linearly independent; the weights at level $\ell$ are all equal ($(-1)^{\ell+1}$), so a global sign replaces the phase gates of (F1). For a group $\Gamma=(q_1,\dots,q_5)$, a linear bijection $M$ with $Me_k=q_k$ is a CNOT circuit; it maps $\mathbf 1_{O_5}\otimes\delta_0$ and $(-1)^{e_2}\mathbf 1_{O_5}\otimes\delta_0$ to stabilizer states of support dimension $4$ and exports $\delta_{q_1+\dots+q_5}$. Exports of distinct groups are sums over disjoint sets of independent vectors, hence independent. Count: $2\sum_{\ell<H}5^{H-1-\ell}=\frac{5^H-1}2$ terms of dimension $4$ and one weighted point. Instance $H=1$ by hand: $\mathbf 1_{E_5}=\frac12\mathbf 1_{O_5}+\frac12(-1)^{e_2}\mathbf 1_{O_5}-\delta_{\mathbf 1_5}$, and with $\delta_{11}(y)=\frac12(1-(-1)^{y_1y_2})$ (values $0,0,0,1$ at $00,10,01,11$),
$$\delta_{\mathbf 1_5}=\tfrac14\big(1-(-1)^{x_1x_2}\big)\big(1-(-1)^{x_3x_4}\big)\,\delta_1(x_5),$$
four stabilizer states with support $\{x_5=1\}$, dimension $4$. So $W_5$ is spanned by $6=\lceil\frac52\rceil+3$ states of dimension $4$: $\mathrm{ex}_3(5)\le3$. General $H$ identical: $\frac{5^H-1}2+4=\lceil\frac{5^H}2\rceil+3$. Correct.
General $m$: base-$5$ digits, blocks $5^k$ (at most $4$ per $k$, including $5^0=1$, a point lifted to $4$ terms of dimension $4$); $\sum_j\lceil\frac{n_j}2\rceil\le\frac m2+\frac{\#}2$, so excess $\le\frac72\#=O(\log m)$. Correct. Note that this gives $\liminf_m\mathrm{ex}_3(m)\le3$, which is what refutes weak W-stability at $w\le3$; $O(\log m)$ alone would not.
Higher $w$ (card): lift each dimension-$4$ term by $\lceil\frac{w-3}2\rceil$ quadratic steps (or one linear step for $w=4$): $\frac{5^H-1}2(2^{g'}-1)$ extra terms, $g'=\lceil\frac{w-3}2\rceil$, plus $O_w(1)$ per block; $O(\log m)$ blocks. Correct; it improves (d) exactly at odd $w$. The consequence "$c\le\frac12(2^{\lceil(w-3)/2\rceil}-1)$ in S33061(2)" follows (for $w\ge4$).

Not verified, and not in any card Statement: the Remark after (d) that lifted constructions "refute nothing basis-free". WS (S33037) needs one Lagrangian $\mathcal M$ for all terms at once; a Bell basis on one lifted pair can raise the $\mathcal M$-dimension of other terms whose lifts used other pairs. The per-pair computation itself is right ($X_1X_2\in\mathcal L(|{+}{+}\rangle)$, $\mathcal L((-1)^{y_1y_2+y_1+y_2})=\langle X_1Z_2,Z_1X_2\rangle\ni Y_1Y_2$, each meeting $\langle X_1X_2,Z_1Z_2\rangle$ in dimension $1$). Label: SKETCH.

### 1.5 S33065 Lemma K: Correct (one overstatement in the Description)

(i) Lemma K. If $\sigma_qs=\epsilon s$ then $\Pi_{-\epsilon\sigma_q}s=\frac12(s-\epsilon^2s)=0$; other terms go to stabilizer states or $0$ (P1). The proof of Proposition weighted in `main.tex` states, for $\psi\in\mathcal F_m$ and $Q=\sigma_{(a,b)}$, $a\ne0$, "in all cases $\chi(\Pi_{\epsilon Q}\psi)\ge\mu(m-2)$" (cases $\bar a=0$: lands in $\mathcal F_{m-1}$, and $\mu(m-1)\ge\mu(m-2)$ by restriction; $\bar a=e_k$ or $|\bar a|\ge2$: one restriction to $\mathcal F_{m-2}$). With $\mathbf 1_{E_m}\in\mathcal F_m$ and $\mu(m-2)=\lceil\frac m2\rceil-1$ (needs $m-2\ge1$, i.e. $m\ge3$): $|S|-k\ge\lceil\frac m2\rceil-1$, so $k\le K+1$. Duplicated (proportional) terms are counted with multiplicity and the bound still holds. Correct.

(iii) K1. Commuting Hermitian Paulis satisfy $\sigma_q\sigma_{q'}=\kappa\sigma_{q+q'}$, $\kappa=\pm1$ depending on $q,q'$ only, so $\rho=\mathrm{sign}_s\cdot\mathrm{sign}_{s'}$ is a character of $\mathcal M$. $\rho(q)=+1$ for some $q\in\mathcal M\setminus L_Z$ would give two terms with one sign, against (i) at $K=0$; so $\ker\rho\subseteq\mathcal M\cap L_Z$ and $\dim\mathcal M-1\le\dim(\mathcal M\cap L_Z)$. Correct.

Hand check on the $W_4$ block ($K=0$): $s=\mathbf 1_O$, $s'=(-1)^{e_2}\mathbf 1_O$, $V$ = even-weight vectors. For $|a|$ even, $e_2(x+a)+e_2(x)=a\cdot x+e_2(a)$, so $\mathcal L(s)=\{(a,b):a\in V,\ b\in\{0,\mathbf 1\}\}$ and $\mathcal L(s')=\{(a,b):a\in V,\ b\in a+\{0,\mathbf 1\}\}$. Then $\mathcal M=\{(a,b):a,b\in\{0,\mathbf 1\}\}$, $\dim\mathcal M=2=\dim(\mathcal M\cap L_Z)+1$. At $q=(\mathbf 1,0)$: $X^{\mathbf 1}s=s$, and $e_2(x+\mathbf 1)=e_2(x)+|x|+e_2(\mathbf 1)\equiv e_2(x)+1$ on $O$, so $X^{\mathbf 1}s'=-s'$: opposite signs, as K1 predicts.

(ii) K2. Same Lagrangian $\Rightarrow$ Pauli translates; $\mathrm{sign}_{\sigma_ps}(q)=(-1)^{\omega(q,p)}\mathrm{sign}_s(q)$; one $q\in\mathcal L\setminus L_Z$ (exists, both Lagrangian) splits the class into two sign classes of size $\le K+1$. At $K=0$, K1 with $\mathcal M=\mathcal L$: $m\le(m-d)+1$, so $d\le1$ (and $d=0$ for $\mathcal L=L_Z$). Correct.

K3 (optimal decompositions: terms of dimension $\ge2$ have distinct Lagrangians; no merge inside line 09's families): Correct. Consistency: the two terms of (G5), of the $W_4$ block and of the $W_3$ block are never Pauli translates (on a $2$-flat a function equal to $1$ at exactly one point is not affine), as K2 requires.

Overstatement (Description of S33065 and 1.5 "What this closes"). "Merging raises dimension by at most $\log_2(2K+2)$" is right, but by K2 applied to the *output* class (Lagrangian $(L_s\cap P^\perp)+P\ne L_Z$, since $P$ has nonzero $X$-parts); the *input* class can be $L_Z$, where K2 says nothing. Consequently "at excess $0$ it … never applies" is too strong: K2 allows $g=1$ with input two computational basis vectors $\delta_x,\delta_{x+a}$ and output $\delta_x\pm\delta_{x+a}$ (dimension $1$). Correct wording: "at excess $0$ a merge has $g\le1$ and output dimension $\le1$, so it can only turn two points into two lines." Harmless for every use made of it (raising dimension to $\ge5$). Description edit, no fix card.

### 1.6 S33066 sieve and sectors: Correct (one informal consequence is not a theorem)

(i) For odd $k$, $\binom k2$ is even iff $k\equiv1\pmod4$ ($k=1,3,5,7,9$: $0,3,10,21,36$), so $t_2=\frac12(\mathbf 1_{O_m}+(-1)^{e_2}\mathbf 1_{O_m})=\mathbf 1_{\{|x|\equiv1(4)\}}$, two terms of dimension $m-1$, and $\mathbf 1_{E_m}=t_2-R_m$. For $w<m-1$, adding the two $t_2$ terms to a high-dimensional set spanning one side gives one spanning the other, both ways: $|\chi_{>w}(\mathbf 1_{E_m})-\chi_{>w}(R_m)|\le2$ (also for $m<5$, where $R_m=0$ and $\chi_{>w}(0)=0$). Correct; the block version on $O_B\times0$ is the same identity tensored with $\delta_0$.

(ii) $\frac12(1+(-1)^{\epsilon_j}Z^{B_j})$ keeps exactly the $x$ with $|x_{B_j}|\equiv\epsilon_j$, so $\Pi_\epsilon$ is restriction to the affine subspace $\pi^{-1}(\epsilon)$, $\pi(x)=(|x_{B_j}|\bmod2)_j$; it maps stabilizer states to stabilizer states or $0$ with support $A\cap\pi^{-1}(\epsilon)$, of dimension $\le\dim A$; and $\pi(e_l)$ is the unit vector of the block containing $l$, which gives the formula for $\Pi_\epsilon\mathbf 1_{E_m}$. Correct. Hand check of the file's $8$-qubit example: with $u=\mathbf 1_{\Lambda_1}$, $v=\mathbf 1_{\Lambda_3}$ on $4$ qubits, $\frac12(\mathbf 1_{O_4}\pm(-1)^{e_2}\mathbf 1_{O_4})=u,v$, so $\frac12[\mathbf 1_{O_4}\otimes(z+z')+(-1)^{e_2}\mathbf 1_{O_4}\otimes(z-z')]=u\otimes z+v\otimes z'$ with junk $v\otimes z'\subseteq\Lambda_7$; both terms have dimension $4$ and lie in the sector $(1,0)$. Correct.

Not a theorem: the sentence "every high-dimensional construction must contain terms whose block-parity image has dimension $\ge1$" (file 1.6(b); similar wording in the card Description). Sector-confined terms can have large dimension (the example above has dimension $4$ through the even-parity coordinates of the other block), and for the trivial partition $k=1$ the whole (G5) family of 1.4(e) is confined to the odd sector: every level-$\ell$ support is $\{\sum_ky_kq_k:|y|\text{ odd}\}$ with $|q_k|=5^\ell$ odd and disjoint, and the final point $\mathbf 1_{[m]}$ can be lifted along even-weight directions. What (ii) does prove: if every term is confined to a sector of a fixed partition, then $S$ splits as $\bigsqcup_\epsilon S_\epsilon$, $S_{e_i}$ spans $\Pi_{e_i}\mathbf 1_{E_m}$, the other $S_\epsilon$ span $0$ and can be deleted, so the excess is at least the sum of the excesses of the sector problems (each an affine image of $W_{|B_i|}$ padded with $|0\rangle$'s on $m-k$ qubits). Junk is not exchanged between sectors. That is the correct reading; edit the Description accordingly. No fix card (the Statement is fine).

A caution that follows (for S33063, not an error in line 11): the sector problems are $W_b$ padded with ancillas, and $\mathrm{ex}_w$ is defined on exactly $m$ qubits. Padding can only help a high-dimensional decomposition (terms may spread into ancilla directions), and restricting the ancillas to $0$ can lower dimensions, so $\mathrm{ex}_w$ of a padded $W_b$ is not obviously $\ge\mathrm{ex}_w(b)$. S33062 needs only the unpadded $W_{n-1}$ (the slice lives on exactly $n-1$ qubits), so it is unaffected.

### 1.7 S33063 (OPEN): direction of strength

Not asked, but it affects how S33062 is filed. $\mathrm{ex}_w(m)$ is nondecreasing in $w$, so $\mathrm{ex}_4\to\infty$ implies $\mathrm{ex}_w\to\infty$ for all $w\ge4$. S33063 ($w=4$) is therefore the *strongest* member of the weak-W-stability family, not the weakest; "the threshold $4$ is the least possible" is right in the sense that $w\le3$ is refuted (1.4(e)). The weakest sufficient statement for S32866 is the existential form, which is exactly what the proof of S33062 assumes. Fix card S33230 states it.

No counterexample to S33063 found in this review; it remains OPEN.

## 2 Fix cards

- **S33230** (conjecture, `cards-23/`): there is $w$ with $\mathrm{ex}_w(m)\to\infty$. The hypothesis S33062 actually uses; S33063 is its strongest instance. Proposed: `assumes: [S33230]` on S33062, and the Description edit of S33063 above.

No card Statement in S33060–S33066 is false, so nothing is deprecated. Edits for the coordinator (front matter, Descriptions, proof text):
1. S33062: add [[S32863]] and [[S0030]] to `uses`; add to the proof the case $K>\frac n2$ (trivial bound from a lifted pairing, 1.3).
2. S33061 / file 1.2 Remark (ii): "lifting" must read "linear lifting" (counterexample with quadratic lifts in 1.2).
3. S33065 Description / file 1.5: merging is capped via the output class; at excess $0$ it can still turn two points into two lines, so "never applies" should read "only with $g\le1$ and output dimension $\le1$".
4. S33066 Description / file 1.6(b): replace "high-dimensional constructions need terms whose block-parity image has dimension $\ge1$" by the sector-splitting statement of 1.6 (false as literally stated, e.g. for $k=1$).
5. S33064: add S33000/S33001 (line 09's gadget and recursion) to `related`; the file's Bell-basis remark after (d) is SKETCH.

## Hand-back

Referee line 23 on line 11 (`11-w-stability-adversary.md`, `cards-11/` S33060–S33066). File: `attacks/round52-first-rungs/23-referee-11.md`.
- **S33060** (linear and quadratic lifts, $\mathrm{ex}_w$, low-term count $(\mathrm{ex}_w(m)-e)/(2^{\lceil(w+1)/2\rceil}-1)$): **Correct**. The identity $\delta_{00}=\frac12(1+(-1)^{y_1y_2+y_1+y_2})$ and the cost $2^{\lceil(w+1-d)/2\rceil}$ were checked by hand.
- **S33061** (S32869 $\iff$ $\mathrm{ex}_w(m)\ge cm$ $\iff$ computational charge $\ge\theta m$): **Correct**, all four implications. One sentence outside the card is false: the file's Remark (ii) says charge is invariant under lifting, but that holds only for linear lifting.
- **S33062** (reduction S33063 $\Rightarrow$ S32866): **Correct with a proof patch**. The Statement is true as written, but the proof assumes $r\le n$, so the case $K>\frac n2$ needs a line (trivial bound). It relies on (D2) = S32863, which was refereed Correct by line 07; add S32863 and S0030 to `uses`. It proves the existential form, which is the new card S33230.
- **S33064** (constructions): **Correct**. Hand-checked: the $W_3$, $W_4$ and (G5) identities; (a), (b) including $m=5$; (c); (d); and $\mathrm{ex}_3(5)\le3$ via $\delta_{\mathbf 1_5}=\frac14(1-(-1)^{x_1x_2})(1-(-1)^{x_3x_4})\delta_1(x_5)$. The recursion to $5^H$, $O(\log m)$ for general $m$, and the $w\ge4$ bound $(2^{\lceil(w-3)/2\rceil}-1)\frac m2+O_w(\log m)$ were rechecked. What refutes $w\le3$ is $\liminf_m\mathrm{ex}_3(m)\le3$, not the $O(\log m)$ bound. The Bell-basis remark is only a SKETCH.
- **S33065** (Lemma K and K1–K3): **Correct**. I hand-checked K1 on the $W_4$ block. One overstatement in the Description: at excess $0$ a merge can still turn two points into two lines, so "never applies" is too strong.
- **S33066** (sieve within 2; block-parity sectors): **Correct**. The informal consequence "high-dimensional constructions need terms with block-parity image of dimension $\ge1$" is not a theorem: the partition $k=1$ is a counterexample. Use the sector-splitting reading instead.
- **S33063** (OPEN): it is the strongest instance ($w=4$) of the existential form, not the weakest. No counterexample was found.
- **Fix cards**: S33230 (Conj: there is $w$ with $\mathrm{ex}_w(m)\to\infty$), in `cards-23/`. No card is deprecated.
