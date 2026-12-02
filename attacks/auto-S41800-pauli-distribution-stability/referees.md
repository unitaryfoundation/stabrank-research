# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s42234

## Referee report: S42234 (Pauli-distribution stability of T powers with loss 2n)

Referee: fresh-context agent, 2026-12-02. Scope: the `## Statement` of
`ledger/cards/S42234-pauli-distribution-stability-of-T-powers-with-loss-2n.md`, against
`attacks/auto-S41800-pauli-distribution-stability/README.md`, section 01 only.
Definitions checked: S0001 (stabilizer rank, $|T\rangle$), S0040 ($\mathrm{cap}_M$, $\chi_\delta$).

### Summary

Every step re-derives. The marginal formula, the per-qubit bound $1-\langle b_j|\rho_j|b_j\rangle\le2t_j$,
the operator union bound and the Pauli invariance of $\mathrm{cap}_M$ and $\chi_\delta$ are all correct, at the
stated constants. The Statement claims no more than the proof gives, and no hypothesis is missing.
Testing small cases ($n=1$ basis and Bloch-axis states, $n=2$ Bell state) turns up no counterexample.

### Step checks

#### 1. Setup and $t_j\le t$

For a unit $f$, $\sum_P\langle P\rangle_f^2=2^n\,\mathrm{tr}\rho^2=2^n$, so $\Xi_f$ is a probability distribution. Each
$\langle f|P|f\rangle$ is real because $P$ is Hermitian. $\Xi_{T^{\otimes n}}$ is the product of the one-qubit law
$p_1=(\frac12,\frac14,\frac14,0)$ on $(I,X,Y,Z)$, since $\langle X\rangle_T=\langle Y\rangle_T=2^{-1/2}$ and $\langle Z\rangle_T=0$. So its
marginal at position $j$ is $p_1$. Taking a marginal is a deterministic map, so it does not increase TV.
Hence $t_j\le t$. The Statement puts this fact inside the definition of $t_j$, and it is true.

#### 2. One-qubit marginal formula

$m_j(\sigma)=2^{-n}\sum_{Q}\langle f|\sigma\otimes Q|f\rangle^2$, where $Q$ runs over the $4^{n-1}$ strings on the
other qubits. With $A_\sigma=\mathrm{tr}_j((\sigma\otimes I)|f\rangle\langle f|)$ we have $\langle f|\sigma\otimes Q|f\rangle=\mathrm{tr}(QA_\sigma)$. The adjoint
is $\mathrm{tr}_j(|f\rangle\langle f|(\sigma\otimes I))$, which equals $A_\sigma$ because the partial trace over factor $j$ is cyclic
for operators supported on factor $j$. Pauli Parseval for a Hermitian operator on $n-1$ qubits,
$\sum_Q\mathrm{tr}(QA)^2=2^{n-1}\mathrm{tr}A^2$, gives $m_j(\sigma)=\frac12\mathrm{tr}A_\sigma^2$.

Schmidt form $f=\sum_k\sqrt{\lambda_k}|a_k\rangle|g_k\rangle$:
$A_\sigma=\sum_{k,l}\sqrt{\lambda_k\lambda_l}\langle a_l|\sigma|a_k\rangle\,|g_k\rangle\langle g_l|$. So
$\mathrm{tr}A_\sigma^2=\sum_{k,l}\lambda_k\lambda_l|\langle a_l|\sigma|a_k\rangle|^2=\mathrm{tr}(\rho_j\sigma\rho_j\sigma)$, with $\rho_j=\sum_k\lambda_k|a_k\rangle\langle a_k|$.
Conjugating by a Pauli letter keeps the component along that letter and flips the other two. So
$\mathrm{tr}(\rho\,\sigma\rho\sigma)=\frac12(1\pm r_x^2\pm r_y^2\pm r_z^2)$, with $+$ on the coordinate of $\sigma$ (and on all three
for $\sigma=I$). Halving gives
$m_j=\frac14(1+u+v+w,\,1+u-v-w,\,1-u+v-w,\,1-u-v+w)$, as stated. The entries sum to $1$. At $T$
($u=v=\frac12$, $w=0$) the formula gives $p_1$. Correct.

#### 3. Per-qubit inequality and its constant

These are the term-by-term differences $m_j-p_1$:
- $I$: $\frac14(u+v+w-1)$, with absolute value $\frac14(1-u-v-w)$ since $|r|\le1$.
- $Z$: $\frac14(1-u-v+w)\ge0$.
- $X$: $\frac14(u-v-w)$.
- $Y$: $\frac14(v-u-w)$.

The $I$ and $Z$ terms sum to $\frac12(1-u-v)$, and $|a|+|b|\ge|a-b|$ gives at least $\frac12|u-v|$ from $X$ and $Y$.
So $2t_j\ge\frac12[(1-u-v)+|u-v|]$, which is the stated $(1-u-v)+|u-v|\le4t_j$.

Pauli images: conjugation by $X$ maps $(r_x,r_y,r_z)\mapsto(r_x,-r_y,-r_z)$, by $Z$ to $(-r_x,-r_y,r_z)$, and by $Y$ to
$(-r_x,r_y,-r_z)$. So $T,XT,ZT,YT$ have Bloch vectors $(1,1,0)/\sqrt2$, $(1,-1,0)/\sqrt2$, $(-1,-1,0)/\sqrt2$ and $(-1,1,0)/\sqrt2$.
That is all four sign choices. With $\langle b|\rho|b\rangle=\frac12(1+r\cdot\hat b)$ the best one gives $\frac12(1+x)$, where
$x=(|r_x|+|r_y|)/\sqrt2\ge0$.

Chain: $x^2=\frac{u+v}2+\sqrt{uv}$, and $\sqrt{uv}\ge\min(u,v)$ since both are nonnegative. Also
$\frac{u+v}2+\min(u,v)=u+v-\frac{|u-v|}2$, which is at least $u+v-|u-v|=1-[(1-u-v)+|u-v|]$, which is at least $1-4t_j$.
For $t_j\le\frac14$: $x\ge\sqrt{1-4t_j}\ge1-4t_j$. For $t_j>\frac14$: $x\ge0>1-4t_j$. Hence $1-\langle b_j|\rho_j|b_j\rangle=\frac12(1-x)\le2t_j$.
The constant $2$ is right. In fact the chain gives the sharper $\frac12(1-\sqrt{1-4t_j})$, which is about $t_j$ for
small $t_j$. The card does not need it.

#### 4. Union bound (clause 1)

The $\Pi_j=|b_j\rangle\langle b_j|\otimes I$ act on distinct tensor factors, so they commute and have a joint eigenbasis.
In that basis, $1-\prod e_j\le\sum(1-e_j)$ for $e_j\in\{0,1\}$ gives the operator inequality $I-\prod_j\Pi_j\le\sum_j(I-\Pi_j)$.
Here $\prod_j\Pi_j=|b\rangle\langle b|$ with $b=\bigotimes_jb_j$, and $\langle f|\Pi_j|f\rangle=\langle b_j|\rho_j|b_j\rangle$. So
$|\langle f|b\rangle|^2\ge1-\sum_j(1-\langle b_j|\rho_j|b_j\rangle)\ge1-2\sum_jt_j\ge1-2nt$.
Each $b_j=Q_j|T\rangle$ up to a global phase, with $Q_j\in\{I,X,Y,Z\}$, so $b=QT^{\otimes n}$ up to phase, and the fidelity
ignores phase. Clause 1 holds exactly as stated, including the middle term $1-2\sum_jt_j$.

#### 5. Rank consequence (clause 2) and Pauli invariance

Let $r=\chi(f)\ge1$ and $f=\sum_{i\le r}c_i\phi_i$. Minimality makes the $\phi_i$ distinct (indeed independent), so
$S=\{\phi_i\}$ is a set of $r$ stabilizer states. Let $V=\mathrm{span}\,S$. Since $f\in V$ is a unit vector,
$\|P_V\psi\|\ge|\langle f|\psi\rangle|$. With $\psi=QT^{\otimes n}$ and clause 1 this gives $\|P_V\psi\|^2\ge1-2nt\ge1-\delta^2$. So
$\mathrm{cap}_r(\psi)\ge1-\delta^2$, and $\chi_\delta(\psi)\le r$ straight from the S0040 definition, with no monotonicity needed.

Invariance. $Q$ is a Clifford unitary, so it maps each stabilizer state to a stabilizer state, possibly
with a phase. Only spans enter $\mathrm{cap}_M$, so the phase does not matter. $Q$ is injective, so $QS$ is again a
set of $M$ distinct stabilizer states, and $P_{\mathrm{span}\,QS}=QP_SQ^\dagger$. Then
$\|P_{\mathrm{span}\,QS}Q\psi\|=\|P_S\psi\|$, which gives $\mathrm{cap}_M(Q\psi)\ge\mathrm{cap}_M(\psi)$. Applying the same with $Q^{-1}=Q$ gives
equality. So $\chi_\delta(QT^{\otimes n})=\chi_\delta(T^{\otimes n})\le\chi(f)$. Correct.

#### 6. Statement versus proof; hypotheses

- The Statement uses only "unit vector $f$" in clause 1, and also $0<\delta<1$ and $2nt\le\delta^2$ in clause 2. The
  proof uses nothing else. The bound $\delta<1$ is not needed (for $\delta\ge1$ the conclusion is trivial,
  since $\chi_\delta=1\le\chi(f)$), so the Statement is weaker than what is proved, never stronger.
- The objects match S0001 and S0040: $T^{\otimes n}=|T\rangle^{\otimes n}$, and $\mathrm{cap}_M$ and $\chi_\delta$ are as defined there.
- The anchor `#01-per-qubit-stability` in `proofs` exists and points at section 01.
- The title ("fidelity at least $1-2nt$", "$2nt\le\delta^2$") agrees with the Statement.

#### 7. Counterexample search at the stated constants

- $n=1$, $f=|0\rangle$: $m=(\frac12,0,0,\frac12)$ and $t=\frac12$. Then $F_{\max}=\frac12$, and $1-F_{\max}=\frac12\le2t=1$.
- $n=1$, $f=|+\rangle$: $m=(\frac12,\frac12,0,0)$ and $t=\frac14$. Then $1-F_{\max}=\frac12(1-2^{-1/2})\approx0.146\le\frac12$. The first
  inequality of step 3 is an equality here ($(1-u-v)+|u-v|=1=4t_j$).
- $n=2$, Bell state $\Phi^+$: $\rho_j=I/2$, $m_j$ uniform, $t_j=\frac14$, and $1-\langle b_j|\rho_j|b_j\rangle=\frac12=2t_j$. So the
  per-qubit constant $2$ is attained by a mixed marginal and cannot be lowered. Here $t=\frac58$
  ($\Xi=\frac14$ on $II,XX,YY,ZZ$), and clause 1 reads $F_{\max}\ge0$, which is true.
- $n=1$ in general: $1-F_{\max}\le\frac12(1-\sqrt{1-4t})\le2t$ on $[0,\frac14]$ and $\frac12\le2t$ beyond. No violation is
  possible.

No counterexample exists, because every inequality is proved. The Bell case shows the per-qubit
constant is sharp.

### Findings

None that require a change to the Statement or the proof.

Optional, minor (not needed for the verdict). In the proof's per-qubit paragraph, the step from
$\frac12(|r_x|+|r_y|)^2\ge1-4t_j$ to $(|r_x|+|r_y|)/\sqrt2\ge1-4t_j$ could spell out $x\ge\sqrt{1-4t_j}\ge1-4t_j$ for $t_j\le\frac14$.
Fix: insert "$\ge\sqrt{1-4t_j}$" before "$\ge1-4t_j$" in that sentence. This is a presentation change only.

Verdict: Correct

# 02-referee-s42237

## Referee report: S42237 (reduction LIN_D => STAB)

Referee: fresh-context agent, 2026-12-02. Proof read: `README.md`, section "02 A linearity test on D gives
uniform stability (S42237)". Hypothesis card S42235, conclusion card S42236, definition of $\Xi_f$ from S42234.

### Summary

Every step checks. The four steps (Bhattacharyya, spectral bound on $\mathrm{tr}\,O_s^3$, trace identity,
closing via the character) are correct as written, and the constants in the Statement,
$1-(2+3K)t-2\sqrt2Kt^{3/2}\ge1-(2+6K)t$, follow. I verified the trace identity and the value of $\epsilon$
by hand on explicit sign patterns at $n=1$ and $n=2$, and found no counterexample. Only cosmetic remarks.

Notation: $a_P=\langle P\rangle_{T^{\otimes n}}$, $b_P=\langle P\rangle_f\in\mathbb R$, $p=\Xi_{T^{\otimes n}}$, $t=\mathrm{TV}(\Xi_f,p)$.

### Step checks

#### Step 1: Bhattacharyya bound

- $t=\frac12\sum_P|b_P^2-a_P^2|/2^n$, so $2^{-n}\sum_P|b_P^2-a_P^2|=2t$. The sum runs over all $4^n$ strings,
  including those with a $Z$, where $a_P=0$.
- For $a\ge0$: $||b|-a|\le|b|+a$, so $(|b|-a)^2\le||b|-a|(|b|+a)=|b^2-a^2|$. Correct.
- Parseval: $\sum_P b_P^2=2^n\,\mathrm{tr}\rho_f^2=2^n$ for a pure state; for $T^{\otimes n}$,
  $2^{-n}\sum_{P\in D}2^{-w(P)}=2^{-n}(1+\frac12+\frac12)^n=1$. Also $a_P=2^{-w(P)/2}$ on $D$, $0$ off $D$, since
  $\langle X\rangle_T=\langle Y\rangle_T=2^{-1/2}$, $\langle Z\rangle_T=0$.
- Expanding: $2-2\,\mathrm{BC}\le2t$, so $\mathrm{BC}=2^{-n}\sum a_P|b_P|=\sum_P\sqrt{\Xi_f(P)p(P)}\ge1-t$. Correct; this is
  the standard bound $\mathrm{BC}\ge1-\mathrm{TV}$.

#### Step 2: eigenvalue bound on $\mathrm{tr}\,O_s^3$

- $O_s=2^{-n}\sum_{P\in D}s_Pa_PP$ is Hermitian (real coefficients, Hermitian Paulis).
  $\langle f|O_s|f\rangle=2^{-n}\sum s_Pa_Pb_P=2^{-n}\sum a_P|b_P|=\mathrm{BC}$ with $s_P=\mathrm{sign}\,b_P$ (the convention at
  $b_P=0$ is irrelevant). $\mathrm{tr}\,O_s^2=2^{-2n}\sum_{P,P'}s_Ps_{P'}a_Pa_{P'}\mathrm{tr}(PP')=2^{-n}\sum a_P^2=1$. Correct.
- $\lambda_1\ge\langle f|O_s|f\rangle\ge1-t\ge0$ and $\lambda_1\le\|O_s\|_F=1$. Then
  $\sum_{i\ge2}\lambda_i^2=1-\lambda_1^2\le1-(1-t)^2=2t-t^2\le2t$ (squaring is legitimate since $1-t\ge0$).
- $\sum_{i\ge2}\lambda_i^3\ge-\max_{i\ge2}|\lambda_i|\sum_{i\ge2}\lambda_i^2$ holds for any signs, and
  $\max_{i\ge2}|\lambda_i|\le(\sum_{i\ge2}\lambda_i^2)^{1/2}\le\sqrt{2t}$. So $\mathrm{tr}\,O_s^3\ge\lambda_1^3-(2t)^{3/2}$. This does
  not need $\lambda_1$ to be the eigenvalue of largest modulus. Correct.
- $(1-t)^3=1-3t+t^2(3-t)\ge1-3t$ for $0\le t\le1$, and $(2t)^{3/2}=2\sqrt2\,t^{3/2}$. Correct (uses $t\le1$, true for TV).

#### Step 3: trace identity $\mathrm{tr}\,O_s^3=1-2\epsilon(s)$

- $\mathrm{tr}\,O_s^3=2^{-3n}\sum_{(P,Q,R)\in D^3}s_Ps_Qs_Ra_Pa_Qa_R\,\mathrm{tr}(PQR)$, a sum over ordered triples, matching
  $\mu$, which is a law on ordered triples.
- $\mathrm{tr}(PQR)=\prod_j\mathrm{tr}(P_jQ_jR_j)$. One qubit, letters in $\{I,X,Y\}$ ($27$ triples): $\sigma_1\sigma_2\sigma_3\propto I$
  iff $\sigma_3\propto\sigma_1\sigma_2$. If $\sigma_1=\sigma_2$ the product $\sigma_1\sigma_2=I$ forces $\sigma_3=I$; if one of
  $\sigma_1,\sigma_2$ is $I$ and the other is $a$, then $\sigma_3=a$; if $\{\sigma_1,\sigma_2\}=\{X,Y\}$ then $\sigma_1\sigma_2=\pm iZ\notin\{I,X,Y\}$.
  So exactly the seven triples $(I,I,I),(I,a,a),(a,I,a),(a,a,I)$, $a\in\{X,Y\}$, and in each the product is
  exactly $I$ (since $a^2=I$, no phase). Every other triple has product $\pm\sigma$ or $\pm i\sigma$ with $\sigma\ne I$, trace $0$.
  Hence $\mathrm{tr}(PQR)=2^n$ on the support of $\mu$ and $0$ elsewhere in $D^3$. Correct.
- Weights per qubit: $a_I=1$, $a_X=a_Y=2^{-1/2}$. $a_Pa_Qa_R$ is $1$ on $(I,I,I)$ and $\frac12$ on each of the six others
  (two letters $a$, one $I$); total $1+6\cdot\frac12=4$. So $2^{-2}a_{\sigma_1}a_{\sigma_2}a_{\sigma_3}=\frac14,\frac18$, which is the
  one-letter law of $\mu$, and $2^{-2n}a_Pa_Qa_R=\mu(P,Q,R)$. Therefore $\mathrm{tr}\,O_s^3=\mathbb E_\mu[s_Ps_Qs_R]=1-2\epsilon(s)$. Correct.
- Marginals: under the one-letter law of $\mu$, the first letter is $I$ with probability $\frac14+\frac18\cdot4=\frac12$ and
  each $a$ with $\frac18\cdot2=\frac14$; same for the others. So each coordinate has law $p_D$, as stated.
- Combined with step 2: $1-2\epsilon\ge1-3t-2\sqrt2t^{3/2}$, i.e. $\epsilon(s)\le\frac32t+\sqrt2t^{3/2}$. Correct.

#### Characters and Pauli images

- For a Hermitian Pauli string $Q=\bigotimes Q_j$: $QPQ^\dagger=\bigotimes_jQ_jP_jQ_j$, so $\chi_Q(P)=\prod_j\chi_{Q_j}(P_j)$ with
  $\chi_{Q_j}(I)=1$. One-qubit sign pairs $(c(X),c(Y))$: $Q_j=I$: $(+,+)$; $Z$: $ZXZ=-X$, $ZYZ=-Y$, $(-,-)$;
  $X$: $XXX=X$, $XYX=-Y$, $(+,-)$; $Y$: $YXY=-X$, $YYY=Y$, $(-,+)$. All four pairs occur, so
  $Q\mapsto\chi_Q|_D$ is a bijection from the $4^n$ Pauli strings (mod phase) onto the characters of S42235. Correct.
- $\langle P\rangle_{QT^{\otimes n}}=\langle T^{\otimes n}|Q^\dagger PQ|T^{\otimes n}\rangle$, and $Q^\dagger PQ=QPQ^\dagger=\chi_Q(P)P$ for Hermitian $Q$
  (a phase on $Q$ cancels). So $\langle P\rangle_{QT^{\otimes n}}=\chi_Q(P)a_P$. Correct.

#### Step 4: closing inequality and constants

- $p$ restricted to $D$ is $p(P)=a_P^2/2^n=2^{-n}2^{-w(P)}=(\frac12)^{n-w}(\frac14)^w=p_D(P)$, so LIN$_D$ applies to $s|_D$ and
  gives $Q$ with $p(B)\le K\epsilon(s)$, $B=\{P\in D:s_P\ne\chi_Q(P)\}$.
- $F_Q=\mathrm{tr}(\rho_f\,\sigma_Q)$ with $\sigma_Q=|QT^{\otimes n}\rangle\langle QT^{\otimes n}|$; both expanded as $2^{-n}\sum\langle P\rangle P$ and
  $\mathrm{tr}(PP')=2^n\delta_{PP'}$ give $F_Q=2^{-n}\sum_{P\in D}\chi_Q(P)a_Pb_P$. Correct.
- $\mathrm{BC}-F_Q=2^{-n}\sum_{P\in D}a_P(|b_P|-\chi_Q(P)b_P)$. Off $B$, $\chi_Q(P)b_P=s_Pb_P=|b_P|$, term $0$. On $B$,
  $\chi_Q(P)=-s_P$, term $2a_P|b_P|$. AM-GM: $2a|b|\le a^2+b^2$, so $\mathrm{BC}-F_Q\le p(B)+\Xi_f(B)\le2p(B)+t$, the last
  since $|\Xi_f(B)-p(B)|\le\mathrm{TV}$. Correct.
- $F_Q\ge(1-t)-2K\epsilon-t=1-2t-2K\epsilon\ge1-2t-2K(\frac32t+\sqrt2t^{3/2})=1-(2+3K)t-2\sqrt2Kt^{3/2}$. This is the
  first inequality of the Statement. Then $t^{3/2}\le t$ ($t\le1$) and $K\ge0$ give
  $\ge1-(2+3K+2\sqrt2K)t\ge1-(2+6K)t$ since $3+2\sqrt2\approx5.83<6$. Correct.
- $K\ge0$ is automatic: LIN$_D(K)$ with $K<0$ is false (at $n=1$, $s\equiv-1$ has $\epsilon=1$, while the distance is $\ge0$).
- The TV in S42236 is $\frac12\sum_P|\Xi_f(P)-\Xi_{T^{\otimes n}}(P)|$ over all $4^n$ strings, the same $t$. $K$ in S42235 is
  independent of $n$, so $2+6K$ is too, and S42236 follows with constant $2+6K$. Correct.

#### Small-n checks

Since the argument is a chain of exact identities and elementary inequalities, a counterexample would have to
break one of them. I checked the identities by hand.
- $n=1$, $s=(s_I,s_X,s_Y)$. $s=(+,+,+)$: $O_s=|T\rangle\langle T|$, $\mathrm{tr}\,O_s^3=1$, $\epsilon=0$. $s=(-,+,+)$:
  $O_s=\frac12(-I+(X+Y)/\sqrt2)$ has eigenvalues $0,-1$, so $\mathrm{tr}\,O_s^2=1$, $\mathrm{tr}\,O_s^3=-1$. Directly, each of the
  seven triples of $\mu$ has an odd number of $I$'s (one or three), so $s_Ps_Qs_R=-1$ on all of them and $\epsilon=1$. Consistent. The best character is at distance $p(I)=\frac12$, so $K=\frac12$ suffices at $n=1$.
- $n=2$, $s\equiv+1$ except $s(XX)=-1$. Then $O_s=|TT\rangle\langle TT|-\frac14XX$, and
  $\mathrm{tr}\,O_s^3=1-\frac34\langle XX\rangle_{TT}+\frac3{16}-0=1-\frac38+\frac3{16}=\frac{13}{16}$; also $\mathrm{tr}\,O_s^2=1-\frac14+\frac14=1$.
  Directly: $\Pr_\mu[P=XX]=\frac1{16}$ for each slot, two slots equal $XX$ with probability $\frac1{64}$ each pair, three
  impossible, so $\epsilon=\Pr[\text{exactly one}]=\frac3{16}-\frac6{64}=\frac3{32}$ and $1-2\epsilon=\frac{13}{16}$. Consistent. Distance to
  the trivial character is $p(XX)=\frac1{16}$, ratio $\frac23$, matching the reported exhaustive maximum $0.667$ at $n=2$.
- $n=1$, $f=|0\rangle$: $t=\frac12$, $\max_QF=\frac12$; the Statement's bound is vacuous there (right side $<0$), no conflict.
- $n=1$, $f$ with Bloch vector $(\cos\phi,\sin\phi,0)$, $\phi=\frac\pi4+\delta$: $t=|\sin2\delta|/4$, $1-F_{\max}=(1-\cos\delta)/2\approx\delta^2/4$,
  well inside $(2+3K)t$.

### Findings

1. (minor, cosmetic) README step 2 states $(1-t)^3-(2t)^{3/2}\ge1-3t-2\sqrt2t^{3/2}$ without noting it uses $t\le1$;
   $t\le1$ is only invoked in the final paragraph. Fix: append "(as $t\le1$)" after that inequality in step 2.
2. (minor, cosmetic) The last step multiplies $t^{3/2}\le t$ by $2\sqrt2K$, which uses $K\ge0$. Fix: add "with
   $K\ge0$, which LIN$_D(K)$ forces" to the final paragraph of the README. The Statement is unaffected.
3. (minor, not in the Statement) The "Exact case" remark writes $s_P=\prod_js_{P_j}$ with $s_{P_j}$ undefined. Fix:
   "$s_P=\prod_js(P_j\text{ at position }j,\ I\text{ elsewhere})$", and note $s(I^n)=1$ from the triple $(I^n,I^n,I^n)$.

None of these is an error. All three are optional wording improvements to the README, and none touches the
Statement of S42237 or its constants, so the verdict is Correct rather than "with minor fixes".

Verdict: Correct
