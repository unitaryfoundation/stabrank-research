# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s33460-s33461

## Referee report: S33460 and S33461 (pencil rank sigma(b))

Referee: independent agent (not the prover). Proof file: attacks/round52-first-rungs/27-referee-17.md.

### 0. Statements judged

Notation: $B=\lceil b/2\rceil$, $x=|0\rangle\otimes W_b$, $y=|1\rangle\otimes W_b$, $U_b=\mathbb C^2\otimes W_b=\operatorname{span}\{x,y\}$, $\theta_t=|0\rangle+t|1\rangle$, $\sigma(b)$ as in the Statement of [[S33342]] (least number of stabilizer states whose span contains $x$ and $y$).

- S33460: $\sigma(b)\ge B+2$ for $b\ge3$; $\sigma(3)=\sigma(4)=4$; $\chi(\theta_t\otimes W_b)=4$ for $b\in\{3,4\}$, $t\notin\mathbb Q(\zeta_8)$; $\chi(\theta_2\otimes W_3)=3$.
- S33461: for $b\ge1$, $t\notin\mathbb Q(i)$: $\chi(\theta_t\otimes W_b)=\sigma(b)=\max_{\phi\in\mathbb C^2}\chi(\phi\otimes W_b)$; for $|T\rangle=|0\rangle+e^{i\pi/4}|1\rangle$ this holds, and the values at $b=3,4$ are $4$.

Inputs taken as given (Statements read): [[S0001]] (definition of $\chi$), [[S0030]] ($\chi(W_n)=\lceil n/2\rceil$), [[S0316]] (Pauli symmetry of target passes to every term of every optimal decomposition), [[S0373]] (slice lemma; item (1): slices of a stabilizer state are $0$ or stabilizer), [[S33120]] (item (4): $\chi(\phi\otimes W_b)\ge B+1$ for non-stabilizer qubit $\phi$, any $b\ge1$), [[S33342]] ((a) upper bound and equality off $\mathbb Q(\zeta_8)$; (c) $\sigma(b)\ge B+1$), [[S0335]] ($S(U)=\max_{\psi\in U}\chi(\psi)$), [[S33341]] ($\chi(\theta_2\otimes W_3)=3$).

One standing fact used several times (call it (K)): for a stabilizer qubit state $\varphi$ and a stabilizer state $s$ on $1+b$ qubits, $(\langle\varphi|\otimes I)s$ is $0$ or a stabilizer state. Proof: a one-qubit Clifford $G$ with $G\varphi\propto|0\rangle$ gives $\langle\varphi|\propto\langle0|G$, $(G\otimes I)s$ is stabilizer, and its $0$-slice is $0$ or stabilizer by [[S0373]](1). Consequently $\chi(\varphi\otimes W_b)=\chi(W_b)=B$ for every stabilizer qubit $\varphi$ (upper bound by tensoring an optimal decomposition of $W_b$; lower bound by contracting with $\langle\varphi|$ and [[S0030]]).

### 1. S33460 clauses

#### 1.1 Reduction to excluding $r=B+1$
By [[S33342]](c) (refereed), $\sigma(b)\ge B+1$ for all $b$. So $\sigma(b)\ge B+2$ is equivalent to: no $B+1$ stabilizer states $s_1,\dots,s_{B+1}$ span a space $V\supseteq U_b$. Correct.

#### 1.2 Independence and the coefficient functionals (Step 1)
- Independence: if $s_1,\dots,s_{B+1}$ were dependent, $V$ would be spanned by $B$ of them, against $\sigma(b)\ge B+1$. Correct.
- Linearity: for $\varphi\in\mathbb C^2$, $\varphi\otimes W_b\in V$ and the coordinates in the basis $(s_j)$ are unique; $\varphi\mapsto\varphi\otimes W_b$ is linear, so each $c_j:\mathbb C^2\to\mathbb C$ is linear. Correct.
- Nonvanishing: if $c_j\equiv0$ then $U_b\subseteq\operatorname{span}\{s_k:k\ne j\}$, $B$ states, against $\sigma(b)\ge B+1$. Correct.

#### 1.3 The projective zero of $c_1$ and [[S33120]] (Step 2)
$c_1$ is a nonzero functional on $\mathbb C^2$, so its kernel is a line $\mathbb C\varphi_1$, $\varphi_1\ne0$. Then $\varphi_1\otimes W_b=\sum_{j\ge2}c_j(\varphi_1)s_j$, a combination of $B$ stabilizer states, so $\chi(\varphi_1\otimes W_b)\le B$. [[S33120]](4) applies to any non-stabilizer qubit $\varphi$ and any $b\ge1$ (scalars are irrelevant), and gives $\ge B+1$; so $\varphi_1$ is (a multiple of) one of the six stabilizer qubit states. By (K), $\chi(\varphi_1\otimes W_b)=B$, so the $B$-term expression is an optimal decomposition; in particular every $c_j(\varphi_1)$, $j\ge2$, is nonzero (otherwise fewer than $B=\chi$ terms), and the $s_j$ are distinct. Within hypotheses. Correct.

#### 1.4 [[S0316]] and the first contraction (Step 3)
$\varphi_1$ is a $\pm1$ eigenvector of a one-qubit Hermitian Pauli $P\in\{X,Y,Z\}$; $P_0\otimes I$ is a Hermitian Pauli on $1+b$ qubits fixing $\varphi_1\otimes W_b\ne0$ up to sign, and $Q_0\otimes I$ with $Q$ a one-qubit Pauli anticommuting with $P$ anticommutes with it. These are exactly the hypotheses of [[S0316]], and the decomposition of 1.3 is optimal, so each $s_m$ ($m\ge2$) is a $\pm1$ eigenvector of $P_0\otimes I$, i.e. lies in $\varphi_1\otimes\mathbb C^{2^b}$ or $\varphi_1^\perp\otimes\mathbb C^{2^b}$; so $s_m=\varphi_1\otimes w_m$ or $\varphi_1^\perp\otimes w_m$ (with $w_m$ stabilizer by (K)). Contracting $\varphi_1\otimes W_b=\sum_{m\ge2}c_m s_m$ with $\langle\varphi_1|\otimes I$ gives $\|\varphi_1\|^2W_b=\sum c_m\langle\varphi_1|s_m$; the $\varphi_1^\perp$-type terms vanish, the others give $\|\varphi_1\|^2w_m$. Since $\chi(W_b)=B$ ([[S0030]]), no term may vanish: every $s_m=\varphi_1\otimes w_m$, $m\ge2$. Correct.

#### 1.5 The second contraction (Step 4)
$\varphi_1^\perp$ is again a stabilizer qubit state, and $\varphi_1^\perp\otimes W_b=\sum_jc_j(\varphi_1^\perp)s_j$. Applying $\langle\varphi_1^\perp|\otimes I$ kills $s_2,\dots,s_{B+1}$ and leaves $\|\varphi_1^\perp\|^2W_b=c_1(\varphi_1^\perp)\langle\varphi_1^\perp|s_1$, where the right side is $0$ or a multiple of a stabilizer state by (K). Since $W_b\ne0$ this says $\chi(W_b)\le1$. For $b\ge3$, $\chi(W_b)=\lceil b/2\rceil\ge2$ ([[S0030]]). Contradiction, so $\sigma(b)\ge B+2$ for $b\ge3$. Correct. (Sanity: at $b=2$, $W_2$ is a stabilizer state and indeed $\sigma(2)=2=B+1$; the argument correctly fails there.)

#### 1.6 Upper bound $2B$ and $\sigma(3)=\sigma(4)=4$
If $W_b=\sum_{k=1}^Ba_kw_k$ is optimal, the $2B$ stabilizer states $|0\rangle\otimes w_k$, $|1\rangle\otimes w_k$ span a space containing $x$ and $y$. So $\sigma(b)\le2B$. At $b=3,4$: $B=2$, lower bound $B+2=4$, upper bound $2B=4$. Correct.

#### 1.7 $\chi=4$ for $b\in\{3,4\}$, $t\notin\mathbb Q(\zeta_8)$
[[S33342]](a) states $\chi(\theta_t\otimes W_b)=\sigma(b)$ for every $b$ and every $t\notin\mathbb Q(\zeta_8)$; with 1.6 this is $4$. Applied within its hypotheses. Correct.

#### 1.8 $\chi(\theta_2\otimes W_3)=3$
This is verbatim in the Statement of [[S33341]]. I also rechecked it: CNOTs from qubits $1,2$ into $3$ send $W_3$ to $g_2\otimes|1\rangle$ (Clifford on $R$, so $\chi$ preserved), the slices of the identity $\theta_2\otimes g_2=\theta_1\otimes|{+}{+}\rangle'-|0\rangle|11\rangle+|1\rangle\otimes h'$ (unnormalized $|{+}{+}\rangle'=(1,1,1,1)$, $h'=(1,1,1,-1)=CZ\,|{+}{+}\rangle'$) are $h-|11\rangle=g_2$ and $h+h'=2g_2$, and all three terms are stabilizer states; the lower bound $3$ is [[S33120]](4) at $b=3$ ($\theta_2$ is not a stabilizer qubit state). Correct. Comparison with 1.6 gives the title's "strictly cheaper" ($3<4$).

### 2. S33461 clauses

#### 2.1 Upper bound
$\chi(\theta_t\otimes W_b)\le\sigma(b)$ for every $t$: a span containing $x,y$ contains $x+ty$ ([[S33342]](a), first clause). Correct.

#### 2.2 The parameter set is a point or all of $\mathbb C$
Fix an optimal decomposition $T=\{s_1,\dots,s_r\}$ of $x+ty$, $V=\operatorname{span}T$, $\Theta=\{\tau\in\mathbb C:x+\tau y\in V\}$. If $\tau_1,\tau_2\in\Theta$ and $\lambda\in\mathbb C$, then $(1-\lambda)(x+\tau_1y)+\lambda(x+\tau_2y)=x+((1-\lambda)\tau_1+\lambda\tau_2)y\in V$, so $\Theta$ is an affine subspace of $\mathbb C$; it contains $t$, so it is $\{t\}$ or $\mathbb C$. If $\Theta=\mathbb C$, then $(\tau_1-\tau_2)y\in V$ for $\tau_1\ne\tau_2$, so $y\in V$, then $x\in V$, so $r\ge\sigma(b)$ and with 2.1 $\chi=\sigma(b)$. Correct.

#### 2.3 $\mathbb Q(i)$-rationality of a single point
- Scaling: a stabilizer state is a nonzero multiple of $z\mapsto i^{\ell(z)}(-1)^{q(z)}\mathbf 1_A(z)$ ($A$ affine, $\ell$ linear, $q$ quadratic over $\mathbb F_2$; the standard form recalled in [[S0001]]'s Description), so after rescaling each $s_j$ by a nonzero scalar its entries lie in $\{0,\pm1,\pm i\}$. Rescaling columns does not change $V$ or $\Theta$. $x,y$ have entries in $\{0,1\}$. Correct.
- The system: $\Theta$ is the image under $(\lambda,\tau)\mapsto\tau$ of the solution set of $S\lambda-\tau y=x$, with $S$ the matrix of the rescaled $s_j$. All data lie in $F=\mathbb Q(i)$. The system is solvable over $\mathbb C$ (at $\tau=t$), so $\operatorname{rank}[S\,|\,{-y}]=\operatorname{rank}[S\,|\,{-y}\,|\,x]$; rank of a matrix over $F$ is the same over $F$ and over $\mathbb C$ (it is the size of the largest nonvanishing minor), so the system is solvable over $F$. The $\tau$-coordinate of an $F$-solution lies in $\Theta=\{t\}$, so $t\in F$. Correct.
- Hence for $t\notin\mathbb Q(i)$ the case $\Theta=\{t\}$ is impossible, $\Theta=\mathbb C$, and $\chi(\theta_t\otimes W_b)=\sigma(b)$ for every $b\ge1$. Correct. The key point that distinguishes this from [[S0335]] (which needs transcendence over $\mathbb Q(i)$ for the nonlinear family $\phi_z^{\otimes m}$) is that the pencil $x+\tau y$ is affine-linear in $\tau$, so the exceptional point is a solution of a linear system and is rational; this is right, and it sharpens the field of [[S33342]](a) without conflict.

#### 2.4 The max form
$S(U_b)=\sigma(b)$ by the definition of the spanning number ([[S0300]]), and $U_b=\{\phi\otimes W_b:\phi\in\mathbb C^2\}$, so [[S0335]] gives $\sigma(b)=\max_{\phi}\chi(\phi\otimes W_b)$. Within hypotheses (any subspace $U$). It also follows directly without [[S0335]]: $\chi(\phi\otimes W_b)\le\sigma(b)$ for every $\phi$ (2.1, also for $\phi\propto|1\rangle$ and $\phi=0$), with equality at any $t\notin\mathbb Q(i)$ (2.3). Correct.

#### 2.5 The $T$ state
$e^{i\pi/4}=(1+i)/\sqrt2$. If it were in $\mathbb Q(i)$ then $\sqrt2=(1+i)e^{-i\pi/4}\in\mathbb Q(i)\cap\mathbb R=\mathbb Q$, false. So $e^{i\pi/4}\notin\mathbb Q(i)$, and 2.3 applies to $|T\rangle=\theta_{e^{i\pi/4}}$ (the normalization $1/\sqrt2$ of [[S0001]] is a scalar and does not change $\chi$). Correct.

#### 2.6 Values at $b=3,4$
$\chi(|T\rangle\otimes W_3)=\sigma(3)=4$ and $\chi(|T\rangle\otimes W_4)=\sigma(4)=4$ by 2.5 and S33460 (Section 1.6 above). Correct. No circularity: S33460's proof uses only [[S33342]], [[S33120]], [[S0316]], [[S0030]], [[S33341]]; its Description's pointer to S33461 is a remark, not an input.

### 3. Remarks outside the Statements (non-blocking)

- R1 (S33460 `uses`): the last clause of the Statement, $\chi(\theta_2\otimes W_3)=3$, rests on [[S33341]] (or on [[S33120]] plus the identity), but [[S33341]] is listed only under `related`. Suggest moving it to `uses`. [[S0373]] is in `uses` though only the cross-check proof at $b=3$ needs it; the main proof uses it only through (K), which is harmless.
- R2 (S33460): the second proof at $b=3$ in the proof file (Section 1.8, via [[S33340]], [[S33341]], [[S0373]](4)) is not needed for the Statement. I read it and found no error (support-size and product/entangled argument in its Step 3 is sound), but did not recheck the D1-D6 list of [[S33340]].
- R3 (S33461): the Description's attribution "Proof as in [[S33342]](a)" is accurate; the only change is the field, justified in 2.3.

### 4. Verdicts

Verdict S33460: Correct

Verdict S33461: Correct
