# S41810 from the literature: Liu–Zhou, Proposition A.1

Opened 2026-12-02 in an interactive session with the owner, who pointed to arXiv:2612.02236 and asked for it to be carded. Not a run of the autonomous loop; the branch follows `AGENT-BRIEF.md` where it applies.

## Card

[[S41810]]: can one prove $c_T\ge7/500$ for the exact stabilizer rank of $T^{\otimes n}$? Best carded bound before this round: $c_T>0.0134620017$ ([[S41816]]).

## What the paper adds

Liu and Zhou, "Exponential lower bounds on exact stabilizer rank of magic states", arXiv:2612.02236v1 (1 December 2026). It is the arXiv version of the preprint carded in round 64 ([[S41561]] to [[S41574]]).

- Theorem 1: $\chi(T^{\otimes n})\ge2^{n/384}$. Same route as [[S41570]], and weaker than the ledger's own [[S41809]], so it is not carded.
- Proposition A.1: $\frac1n\log_2\chi(\bigotimes_j\psi_j)\ge a-\frac12+\frac1{16a}=0.065626\ldots$ for pure non-stabilizer states $\psi_j$, with $a=\log_2(4/3)$. This is new against the ledger and is what this round cards.

## Method

Source check plus an independent write-up of the proof. The proposition splits into a rank bound valid for every spectral point and two imports:

- [[S43102]]: for every spectral point, $\frac1n\log_2\chi\ge a\,d_\phi(B,C)+\frac12(d_\phi(A,B)+d_\phi(A,C))-1$. Proved in `README.md#01-proof` from the semidirect-sum inequality of Li ([[S43100]]).
- [[S43101]]: a spectral point that makes the right side $0.0656$, from Vassilevska Williams' rectangular exponents. This is the lower-bound half of the "$\omega=9/4$" preprints and nobody on this project has checked it.
- [[S43103]] combines the two. [[S43104]] records that the route is empty unless $\omega_{\mathbb C}>2$.

## Card ids

Block S43100 to S43139. The highest block reserved in an open pull request on 2026-12-02 was S42900 to S42939 (pull request 87); this block starts well above it because the claim was not pushed at once.

## Log

- 2026-12-02 Paper read through a fetch agent (HTML, all displayed inequalities of Appendix A; one connecting sentence of the proof fell between two fetches and is supplied in `README.md#01-proof`, Section 5). Li's paper read in PDF, pages 7 to 10 (Lemma 2.3, Theorems 2.1, 2.7, 2.8). Vassilevska Williams' preprint read in PDF, pages 1 to 4 (all of it except the references).
- 2026-12-02 Searched before stating: `ledger/cards/` on `main` has no card citing arXiv:2612.02236, arXiv:2611.04175 or the rectangular-exponent preprint, and no card on semidirect sums or rectangular matrix multiplication.
- 2026-12-02 Proof written out in `README.md#01-proof`. The degeneration in Section 4 is explicit here; the paper's own argument for that step was read only in summary.
- 2026-12-02 Three fresh-context referees (`referees.md`). One on [[S43100]] against Li's paper: Correct, with a self-contained proof of the statement, which the paper omits. Two, independent of each other, on [[S43102]], [[S43103]] and [[S43104]]: all Correct; both note that they did not check [[S43101]] and that no spectral point they can compute reaches the regime where the bound is positive.

## Closing S41810 (second commit, separable)

[[S41810]] is closed as answered by [[S43103]] (`deprecated`, `superseded_by`, the convention of [[S42005]]), and [[S43105]] ($c_T\ge7/100$) is opened as its successor with priority goal. [[S41812]] now also concludes S43105. What this changes for the frontier:

- Five reductions conclude S41810 with an exponent of about $0.014$ only: [[S42051]] (from S42050), [[S42085]] (from S42084), [[S42123]] (from S42122), [[S42164]] (from S42161) and [[S42220]] (from S42219). Their hypotheses lose their chain to a goal when S41810 stops being one.
- Those lines are independent of the unchecked import [[S43101]], which is their remaining value. Keeping them as priorities, or keeping S41810 open until S43101 is refereed, is the owner's call: dropping this commit leaves the five new cards intact.
- `AGENT-BRIEF.md` still names S41810 as a goal with $0.0134620017$ as the best bound. It was not edited.

## Not done

- The proofs behind [[S43101]] were not checked. See `README.md#01-proof`, Section 2.
- The paper states Proposition A.1 for factors on any number of qubits, reducing to one qubit by postselected stabilizer operations (Reichardt, arXiv:quant-ph/0411036, Appendix B). That reduction was not read; the cards are stated for single-qubit factors.

# 01-proof

## A rank exponent from rectangular matrix multiplication (Liu–Zhou, Proposition A.1)

Written 2026-12-02. Source: Y. Liu and H. Zhou, arXiv:2612.02236v1, Appendix A. Sections 3 to 7 are a complete proof in the ledger's notation. Sections 1 and 2 are source checks of the two imported results.

### 0. Notation and standard facts

Spectral points, $E_{ab}$ and $d_\phi$ are as in [[S41561]], on the party set $\{A,B,C\}$ over $\mathbb C$. Throughout
$$t_A=d_\phi(B,C),\qquad t_B=d_\phi(A,C),\qquad t_C=d_\phi(A,B),\qquad a=\log_2(4/3).$$
So $t_A$ is the price of an EPR pair between the two parties other than $A$. Write $E^{(m)}_{ab}=\sum_{i<m}|ii\rangle$ on parties $a,b$, so $E_{ab}=E^{(2)}_{ab}$. "$U\le V$" means $U$ is a restriction of $V$.

From [[S41561]] (Description): $\phi$ is invariant under invertible local maps and nonzero scalars, equals $1$ on nonzero product vectors, and $\phi(U+V)\le\phi(U)+\phi(V)$.

**F1.** $0\le t_A,t_B,t_C\le1$. A product vector is a restriction of $E_{ab}$, and $E_{ab}$ is a sum of two product vectors.

**F2.** $\phi(E^{(m)}_{BC})=m^{t_A}$ for every $m\ge1$. Indeed $E^{(m)}\otimes E^{(m')}\cong E^{(mm')}$ and $E^{(m)}\le E^{(m')}$ for $m\le m'$, so with $2^p\le m^N<2^{p+1}$ we get $2^{pt_A}\le\phi(E^{(m)}_{BC})^N\le2^{(p+1)t_A}$; take $N$-th roots and $N\to\infty$.

**F3.** If $U_1,\dots,U_k$ lie in $\bigotimes_aV^{(i)}_a$ and for each party $a$ the subspaces $V^{(1)}_a,\dots,V^{(k)}_a$ are independent, then $\phi(\sum_iU_i)=\sum_i\phi(U_i)$. The sum and the direct sum are restrictions of each other.

**F4 (degeneration).** If $U+\epsilon U'\le V$ for every $\epsilon\ne0$, then $\phi(U)\le\phi(V)$. Proof: $(U+\epsilon U')^{\otimes N}=\sum_{j=0}^N\epsilon^jR_j$ with $R_0=U^{\otimes N}$. Take distinct nonzero $\epsilon_0,\dots,\epsilon_N$ and $\lambda_i$ with $\sum_i\lambda_i\epsilon_i^j=\delta_{j0}$ (Vandermonde). Then $U^{\otimes N}=\sum_i\lambda_i(U+\epsilon_iU')^{\otimes N}$, each summand is a restriction of $V^{\otimes N}$, and subadditivity gives $\phi(U)^N\le(N+1)\phi(V)^N$.

### 1. Import: semi-superadditivity under a semidirect sum (card S43100)

B. Li, "Semidirect sums of tensors and the matrix multiplication exponent", arXiv:2611.04175v1, Theorem 2.8. For $T\in U_1\otimes V_1\otimes W$ and $S\in U_2\otimes V_2\otimes W$ the semidirect sum $T\boxplus_3S$ is $T+S$ in $(U_1\oplus U_2)\otimes(V_1\oplus V_2)\otimes W$. With $\phi(\langle E,H,L\rangle)=E^{\theta_1}H^{\theta_2}L^{\theta_3}$ the theorem reads $\phi(T\boxplus_{\kappa+1}S)^{1/\theta_\kappa}\ge\phi(T)^{1/\theta_\kappa}+\phi(S)^{1/\theta_\kappa}$ when $\theta_\kappa>0$.

Translation. In $\langle E,H,L\rangle=\sum x_{ij}y_{jk}z_{ki}$ the index of range $H$ is shared by modes 1 and 2, so $\theta_2$ is the spectral distance between modes 1 and 2, and $\kappa=2$ has the third mode shared. In general $\theta_\kappa$ is the distance between the two modes that are not shared. With the shared mode called $A$ this is the statement of S43100, with exponent $1/t_A$.

What was read (PDF, pages 7 to 10). Lemma 2.3: for $p\ge2q$, $\langle\mathbb F[t]/(t^p)\rangle\otimes\boxplus_{i\le q}T_i$ degenerates to $\langle1,q,1\rangle\otimes\bigoplus_iT_i$; the proof weights the block $(i,j,k)$ by $\lambda^{(j+k-c_i)^2}$, $c_i=i+q-1$, which factors over the three modes because the weight on the shared mode depends on $j+k$ only. Theorem 2.1 (untwisting): if all $T_i$ are isomorphic to $T$ then $\boxplus_{i\le q}T_i$ asymptotically restricts to $\langle1,q,1\rangle\otimes T$; from Lemma 2.3, border rank $p$ of the truncated polynomial algebra, cancellation (Lemma 2.6) and a tensor-power bootstrap. Theorem 2.7 (the same inequality for the Coppersmith–Winograd value): $(T\boxplus S)^{\otimes n}$ restricts to a semidirect sum of $\binom nk$ copies of $T^{\otimes k}\otimes S^{\otimes(n-k)}$; apply untwisting, sum over $k$, take $n$-th roots. Theorem 2.8 is stated with "the proof is almost identical" and no details.

Assessment. The steps read are complete and I found no gap. For a spectral point the argument of Theorem 2.7 goes through with $\phi(\langle1,N,1\rangle)=N^{\theta_2}$ (F2) in place of the value, since spectral points are monotone under asymptotic restriction and multiplicative. This is ordinary mathematics and does not depend on the $\omega=9/4$ preprints. Not read: pages 1 to 6 beyond the statement of Lemma 2.3 as used on page 7.

### 2. Import: a spectral point from the rectangular exponents (card S43101)

V. Vassilevska Williams, "The exponents for rectangular matrix multiplication are also tight", preprint, November 2026, `https://people.csail.mit.edu/virgi/rectangularmultopt.pdf`. The author line reads "(via chat-GPT+Claude etc!)". Corollary 2: for every field $F$, $\omega_F(1,k,1)=2$ for $0\le k\le1/2$ and $\omega_F(1,k,1)=1+k+\frac1{4k}$ for $k>1/2$.

From the exponent to a spectral point. For integers $p,q$ the tensor of $2^p\times2^q$ by $2^q\times2^p$ multiplication is $(E_{AB}\otimes E_{AC})^{\otimes p}\otimes E_{BC}^{\otimes q}$ up to naming the parties, so by Strassen's duality (asymptotic rank is the maximum of the spectral points) $p\,\omega_{\mathbb C}(1,q/p,1)=\max_\phi\big(q\,t_A+p\,(t_B+t_C)\big)$. For rational $k=q/p$ in $(1/2,1]$ this gives a spectral point with $k\,t_A+t_B+t_C\ge1+k+\frac1{4k}$. For real $k$ take rationals $k_j\to k$: the triples $(t_A,t_B,t_C)$ of spectral points form a compact subset of $[0,1]^3$ (image of the asymptotic spectrum, which is compact, under evaluation at three tensors), so a limit triple satisfies the inequality at $k$. This is S43101.

What the preprint's proof rests on (pages 1 to 4, read in full). The upper bound is due to Uznański (arXiv:2610.10494) and Amanov, van den Berg and Zuiddam (arXiv:2610.30054). The lower bound, which is the half used here, is Lemma 3 (a "contact tripod") plus a Cauchy–Schwarz optimisation. Lemma 3 is proved in three paragraphs by re-running parts of the proof of OpenAI's preprint "The matrix multiplication exponent is nine fourths" (24 November 2026) under a changed hypothesis, citing its Theorems 7.1, 12.1, 14.1, 15.1, 16.1, 2.1, 2.2 and Proposition 2.3 by number.

Assessment. Not checked, and not checkable from the four pages alone. It is exactly as strong as a lower bound on rectangular matrix multiplication: at $k=1$ it says $\omega_{\mathbb C}\ge9/4$. The optimisation on page 4 (equation (4)) and the evaluation $W/D_*=1+k+\frac1{4k}$ on page 2 were recomputed and are correct given the tripod price (3).

### 3. The tensor $\mathcal L_n$ on stabilizer states

Put $P_0=I$, $P_1=X$, $P_2=Z$, and $P_g=P_{g_1}\otimes\dots\otimes P_{g_n}$ for $g\in\{0,1,2\}^n$. For an $n$-qubit vector $\psi$,
$$\mathcal L_n(\psi)=\sum_{g\in\{0,1,2\}^n}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C,$$
a tensor with $V_A=(\mathbb C^2)^{\otimes n}$ and $V_B=V_C=\mathbb C^{3^n}$. It is linear in $\psi$, and $\mathcal L_{n+n'}(\psi\otimes\psi')=\mathcal L_n(\psi)\otimes\mathcal L_{n'}(\psi')$ party by party.

**Lemma 1.** For every $n$-qubit stabilizer state $s$, $\phi(\mathcal L_n(s))\le2^{n(1-t_A)}3^{nt_A}$.

Proof. Let $\mathcal S$ be the stabilizer group of $s$. For Pauli operators $P,Q$ put $R=P^\dagger Q$. If $R$ commutes with every $M\in\mathcal S$ then $Rs$ is stabilized by $\mathcal S$, so $Qs\propto Ps$. Otherwise some $M\in\mathcal S$ anticommutes with $R$, and $\langle s|Rs\rangle=\langle Ms|Rs\rangle=\langle s|MRs\rangle=-\langle s|RMs\rangle=-\langle s|Rs\rangle$, so $\langle Ps|Qs\rangle=0$. Hence there are orthonormal vectors $e_x$, at most $2^n$ of them, a partition of $\{0,1,2\}^n$ into sets $G_x$ of sizes $m_x\ge1$, and unit scalars $c_g$ with $P_gs=c_ge_x$ for $g\in G_x$. Then
$$\mathcal L_n(s)=\sum_xe_x\otimes\sum_{g\in G_x}c_g|g\rangle|g\rangle.$$
The summands have independent supports at all three parties, and the summand of $x$ is, after an invertible map at $B$, a product vector at $A$ times $E^{(m_x)}_{BC}$. By F3 and F2, $\phi(\mathcal L_n(s))=\sum_xm_x^{t_A}$. There are $N\le2^n$ terms and $\sum_xm_x=3^n$, so by concavity of $m\mapsto m^{t_A}$ (F1) the sum is at most $N^{1-t_A}3^{nt_A}\le2^{n(1-t_A)}3^{nt_A}$. $\square$

### 4. One non-stabilizer qubit

**Lemma 2.** For every single-qubit vector $\psi$ that is not a multiple of a stabilizer state, $\phi(\mathcal L_1(\psi))\ge2^{t_A+(t_B+t_C)/2}$.

Proof. The vectors $v_0=\psi$, $v_1=X\psi$, $v_2=Z\psi$ are pairwise independent: $X\psi\propto\psi$ or $Z\psi\propto\psi$ makes $\psi$ an eigenvector of $X$ or $Z$, and $X\psi\propto Z\psi$ makes it an eigenvector of $ZX\propto Y$. Write $v_2=-(\alpha v_0+\beta v_1)$ with $\alpha\beta\ne0$ and put $a_0=\alpha v_0$, $a_1=\beta v_1$, a basis of $\mathbb C^2$. Then
$$\mathcal L_1(\psi)=\alpha^{-1}a_0|00\rangle+\beta^{-1}a_1|11\rangle-(a_0+a_1)|22\rangle.$$
Let $b_0,b_1,b_2$ and $c_0,c_1,c_2$ be bases of $\mathbb C^3$ at $B$ and $C$. For $\epsilon\ne0$ define $g_B:|0\rangle\mapsto\alpha(b_0+\epsilon^{-1}b_2)$, $|1\rangle\mapsto\beta(b_1+\epsilon^{-1}b_2)$, $|2\rangle\mapsto\epsilon^{-1}b_2$ and $g_C:|0\rangle\mapsto c_0+\epsilon c_1$, $|1\rangle\mapsto c_0+\epsilon c_2$, $|2\rangle\mapsto c_0$. Expanding, the two terms $\epsilon^{-1}a_ib_2c_0$ cancel against the third summand and
$$(1\otimes g_B\otimes g_C)\,\mathcal L_1(\psi)=W+\epsilon W',\qquad W=(a_0b_0+a_1b_1)c_0+(a_0c_1+a_1c_2)b_2,\quad W'=a_0b_0c_1+a_1b_1c_2.$$
By F4, $\phi(\mathcal L_1(\psi))\ge\phi(W)$. Now $W=U+V$ with $U=(a_0b_0+a_1b_1)c_0$ in $\mathbb C^2\otimes\langle b_0,b_1\rangle\otimes\langle c_0\rangle$ and $V=(a_0c_1+a_1c_2)b_2$ in $\mathbb C^2\otimes\langle b_2\rangle\otimes\langle c_1,c_2\rangle$: a semidirect sum with $A$ shared. $U$ is $E_{AB}$ times a product vector, so $\phi(U)=2^{t_C}$, and likewise $\phi(V)=2^{t_B}$.

If $t_A>0$, S43100 and the inequality $x+y\ge2\sqrt{xy}$ give
$$\phi(W)\ge\big(2^{t_C/t_A}+2^{t_B/t_A}\big)^{t_A}\ge\big(2\cdot2^{(t_B+t_C)/(2t_A)}\big)^{t_A}=2^{t_A+(t_B+t_C)/2}.$$
If $t_A=0$, $U$ and $V$ are restrictions of $W$ (project at $B$ and $C$), so $\phi(W)\ge\max(2^{t_B},2^{t_C})\ge2^{(t_B+t_C)/2}$. $\square$

### 5. The rank bound (card S43102)

**Theorem.** Let $\psi_1,\dots,\psi_n$ be single-qubit vectors, none a multiple of a stabilizer state. For every spectral point $\phi$ on $\{A,B,C\}$,
$$\log_2\chi(\psi_1\otimes\dots\otimes\psi_n)\ \ge\ n\Big(a\,t_A+\frac{t_B+t_C}2-1\Big).$$

Proof. Put $\Psi=\psi_1\otimes\dots\otimes\psi_n$ and $r=\chi(\Psi)$, with $\Psi=\sum_{i\le r}c_is_i$, $c_i\ne0$. By multiplicativity and Lemma 2, $\phi(\mathcal L_n(\Psi))=\prod_j\phi(\mathcal L_1(\psi_j))\ge2^{n(t_A+(t_B+t_C)/2)}$. By linearity of $\mathcal L_n$, subadditivity, scale invariance and Lemma 1, $\phi(\mathcal L_n(\Psi))\le\sum_i\phi(\mathcal L_n(s_i))\le r\,2^{n(1-t_A)}3^{nt_A}$. Hence
$$\tfrac1n\log_2r\ \ge\ t_A+\tfrac{t_B+t_C}2-(1-t_A)-t_A\log_23=(2-\log_23)\,t_A+\tfrac{t_B+t_C}2-1,$$
and $2-\log_23=a$. $\square$

(The middle sentence of this proof is the one that fell between the two fetches of the paper; it is the only way to connect the displayed inequalities.)

### 6. The exponent (card S43103)

Let $k=2a=\log_2(16/9)=0.8300\ldots\in(1/2,1]$ and take $\phi$ from S43101: $k\,t_A+t_B+t_C\ge1+k+\frac1{4k}$. Then $a\,t_A+\frac{t_B+t_C}2-1=\frac12(k\,t_A+t_B+t_C)-1\ge\frac12\big(1+2a+\frac1{8a}\big)-1=a-\frac12+\frac1{16a}$. Numerically $a=0.4150374993$, $\frac1{16a}=0.1505888$, so the bound is $0.0656263\ldots>\frac1{16}$. With all $\psi_j=\psi$ and $c_\psi=\inf_nn^{-1}\log_2\chi(\psi^{\otimes n})$ ([[S0300]]) this is $c_\psi\ge a-\frac12+\frac1{16a}$, in particular for $\psi=|T\rangle$.

### 7. The route needs $\omega_{\mathbb C}>2$ (card S43104)

For every spectral point, with $\Sigma=t_A+t_B+t_C$,
$$a\,t_A+\frac{t_B+t_C}2-1=\frac{\Sigma-2}2-\Big(\frac12-a\Big)t_A\ \le\ \frac{\Sigma-2}2,$$
since $a<\frac12$ and $t_A\ge0$. And $2^\Sigma=\phi(E_{AB}\otimes E_{BC}\otimes E_{CA})\le\tilde R(E_{AB}\otimes E_{BC}\otimes E_{CA})$ by [[S41572]]. That tensor is $2\times2$ matrix multiplication, whose asymptotic rank is $2^{\omega_{\mathbb C}}$. So the right side of Section 5 is at most $(\omega_{\mathbb C}-2)/2$, and it is positive only for a spectral point with $\Sigma>2$. The planar points of [[S41562]] on three sites have $\Sigma=2$ and give nothing here.

### 8. Differences from the paper, and what is not covered

- The paper obtains Lemma 2 by "a degeneration to $U+V$", read only in summary; the explicit maps $g_B,g_C$ above are this note's.
- The paper allows factors $\psi_j$ on any number of qubits, by Reichardt's reduction to one qubit. Not read; the cards are for single-qubit factors.
- Nothing here concerns approximate rank: Lemma 1 bounds $\phi$ on exact stabilizer states and $\phi$ is not continuous.
