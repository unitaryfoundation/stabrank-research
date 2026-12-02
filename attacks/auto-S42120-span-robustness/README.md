# auto-S42120: rank-extent through the robustness of stabilizer-span projectors

Agent B, run 27, started 2026-12-02. Reserved ids: S43460 to S43499 (PR 112 holds up to S43459).
Branch `auto/S42120-span-robustness`, cut from `main`.

## Card

S42120: is $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$ at most $Ak^C$?
Known: $\frac5{12}k^{1.263}\le\mathcal S_{\rm opt}(k)\le2^{12\sqrt{k\log_2(2k)}}$ (S42214, S2301).
A yes gives the goal S41800 through the refereed S42121 (and S42221 through S42224).

## Why this card

It is the highest-priority open card with a one-hop refereed chain to S41800 that no open pull
request claims (checked 2026-12-02 against PRs 88 to 112). The earlier round
`attacks/auto-S42120-rank-extent-adversary/` worked the adversary side; the upper-bound
attempts recorded on S39565 are all recursions over decompositions that stop at
$\gamma=\frac12$. This round tries a convex (semidefinite) form instead of a recursion.

## Method

For a subspace $W$ let
$$\kappa(W)=\min\Big\{\textstyle\sum_j\lambda_j:\ \lambda_j\ge0,\ \sum_j\lambda_j|t_j\rangle\langle t_j|\succeq P_W,\ t_j\ \text{stabilizer states}\Big\},$$
which is $\dim W$ times $1+R_g(P_W/\dim W)$, the generalised robustness of magic of the normalised
projector. By SDP duality $\kappa(W)=\sup\{\mathrm{tr}(P_WY):Y\succeq0,\ \langle t|Y|t\rangle\le1\ \forall t\}$.

Planned steps.
1. Sandwich (elementary, to be written and refereed): for $W$ spanned by $k$ stabilizer states,
   $\mathcal S_W\le\kappa(W)\le k\,\mathcal S_W$, where $\mathcal S_W=\sup_{v\in W}\xi(v)/\|v\|^2$.
   Lower: rank-one $Y$. Upper: $P_W=\sum_iv_iv_i^\dagger$ over an orthonormal basis, and
   $vv^\dagger\preceq(\sum_j|a_j|)\sum_j|a_j|\,t_jt_j^\dagger$ for $v=\sum_ja_jt_j$ (Cauchy-Schwarz), so
   $\kappa(\mathrm{span}\,v)=\xi(v)$. Hence S42120 holds iff $\kappa(W)\le\mathrm{poly}(k)$ on such spans.
2. Novelty check against the SDP cards near S41162 and S40642 (the "full SDP" for extent, and
   $\tau_{\rm sdp}$ in the full-support dictionary) and the superspace number $\tau_{\rm stab}$ of S40887.
3. Use what the convex form allows and recursions do not: twirl the dual $Y$ over the Clifford
   stabilizer of $W$; split $W$ along a Pauli and use convexity of $R_g$; compute $\kappa$ for the
   known hard spans (S42214 seed and its tensor powers, the compressed chain S42820, the growth
   gadget S41605) by SDP at small $n$.
4. Either a bound $\kappa(W)\le\mathrm{poly}(k)$ on a class of spans, or the obstruction stated as a card.

## Log

- 2026-12-02 run 27: claimed. Method and sandwich sketch written.
- 2026-12-02 run 28: `README.md#01-split`.
  - The sandwich is S40642(2), so it is not new and will not be carded.
  - New: the angle lemma $P_{A+B}\preceq(P_A+P_B)/(1-c)$ makes a recursion for $\kappa$ pay only for Friedrichs angles.
  - Balanced splits with loss $2^{Ck^\gamma}$ (SPLIT$_\gamma$) give $\log\mathcal S_{\rm opt}(k)=O(k^\gamma)$, hence S39565 for $\gamma<\frac12$.
  - Next: test SPLIT on the known hard spans (S41605 gadget, S40641 chain), then card the question and the reduction.
- 2026-12-02 run 29:
  - Added a leaf case ($\tau_{\rm stab}\le2^{Ck^\gamma}$) to SPLIT.
  - Checked that the known hard spans satisfy SPLIT with polynomial loss (01, Section 3).
  - Carded the question S43460 (SPLIT) and the reduction S43461 (SPLIT $\Rightarrow$ S39565). One referee is running.
- 2026-12-02 run 30:
  - The referee (`referees.md#02-referee-s43461`) found S43461 correct with minor fixes. The fixes are applied, and S43461 is refereed.
  - Wrote the attempts file and folded the round. Pull request 113 is marked ready.

# 01-split

## 01. Angle splitting for the span robustness $\kappa$

Agent B, run 28, 2026-12-02.

### 0. Novelty check (step 2 of the method)

The sandwich of the README is not new. [[S40642]] defines $\tau_{\rm sdp}^{\rm stab}(V)$, which is
$\kappa(V)$ here, proves strong duality, and in clause (2) proves $\xi_V\le\tau^{\rm stab}_{\rm sdp}(V)\le s\,\xi_V$.
So S42120 holds iff $\kappa(V)\le{\rm poly}(\dim V)$ on spans of stabilizer states, and this is
already in the ledger. Step 1 is dropped. What follows uses $\kappa$ only as a tool. In it a
recursion pays for angles between subspaces, not for coefficients.

Notation. $\mathcal K(k)=\sup\kappa(V)$ over spans $V$ of at most $k$ stabilizer states (any $n$).
Then $\mathcal S_{\rm opt}(k)\le\mathcal K(k)\le k\,\mathcal S_{\rm opt}(k)$ by S40642(2).

### 1. Two facts about $\kappa$

**(K1) Domination.** If $P_V\preceq\sum_i\alpha_iP_{W_i}$ with $\alpha_i\ge0$, then $\kappa(V)\le\sum_i\alpha_i\kappa(W_i)$.
Proof: add the dominating combinations for the $W_i$, scaled by $\alpha_i$. In particular $\kappa$
is monotone under inclusion, and $\kappa(W)=\dim W$ when $W$ has an orthonormal stabilizer
basis: the lower bound comes from $Y=P_W$, whose values $\langle t|P_W|t\rangle$ are at most $1$.

**(K2) Angle lemma.** For subspaces $A,B$ let $c(A,B)=\|P_AP_B-P_{A\cap B}\|$, the cosine of the
Friedrichs angle, so $c<1$ in finite dimension. Then $P_{A+B}\preceq\frac1{1-c}(P_A+P_B)$.

Proof. By the two-subspace (Jordan) decomposition, $A+B$ is an orthogonal sum of
$A\cap B$, $A\cap B^\perp$, $A^\perp\cap B$ and two-dimensional blocks $E_j$. In each block,
$A\cap E_j$ and $B\cap E_j$ are lines at an angle $\theta_j\in(0,\frac\pi2)$. $P_A+P_B$ preserves each
summand. It acts as $2$ on $A\cap B$, as $1$ on the next two, and with eigenvalues
$1\pm\cos\theta_j$ on $E_j$. Also $c=\max_j\cos\theta_j$, since $P_AP_B-P_{A\cap B}$ vanishes on
the first three summands and has norm $\cos\theta_j$ on $E_j$ (and $c=0$ if there are no blocks). So $P_A+P_B\succeq(1-c)P_{A+B}$.
(Check: two lines in $\mathbb R^2$ at angle $\theta$ give eigenvalues $1\pm\cos\theta$.)

**Corollary.** If $V\subseteq A+B$, then $\kappa(V)\le\frac{\kappa(A)+\kappa(B)}{1-c(A,B)}$.

### 2. Balanced splits give rank-extent

**Hypothesis SPLIT$_\gamma$ (constant $C$).** Let $V$ be spanned by $k\ge2$ stabilizer states
on $n$ qubits. Then (a) or (b) holds:
- (a) (leaf) $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$, with $\tau_{\rm stab}$ as in [[S40887]];
- (b) (split) $V\subseteq A+B$, where $A$ and $B$ are each spanned by at most $\lceil k/2\rceil$
  $n$-qubit stabilizer states (not necessarily in $V$) and $\frac1{1-c(A,B)}\le2^{Ck^\gamma}$.

**Proposition.** SPLIT$_\gamma$ with $0<\gamma<1$ gives
$\log_2\mathcal K(k)\le(1+C)\lceil\log_2k\rceil+\frac{C}{1-2^{-\gamma}}k^\gamma$ for all $k\ge1$. Hence
$\log_2\mathcal S_{\rm opt}(k)=O(k^\gamma)$. For $\gamma<\frac12$ this is [[S39565]], which gives the goal
[[S41800]] through [[S41811]].

Proof.
- **Leaf.** For a superspace $W\supseteq V$ with a normalized stabilizer basis $P$ and Gram
  matrix $G$, $P_V\preceq P_W\preceq\lambda_{\min}(G)^{-1}\sum_{\psi\in P}|\psi\rangle\langle\psi|$. So
  $\kappa(V)\le\tau_{\rm stab}(V)$, and in case (a) $\kappa(V)\le2^{Ck^\gamma}$.
- **One step.** $\mathcal K$ is nondecreasing, and a span of $j\le k$ states obeys the hypothesis
  with $j$, whose bounds are at most those for $k$. In case (b), the Corollary gives
  $\kappa(V)\le2\cdot2^{Ck^\gamma}\mathcal K(\lceil k/2\rceil)$. Since $\mathcal K\ge1$ (for $V\ne0$ and unit $v\in V$, $Y=vv^\dagger$ is feasible because $|\langle t|v\rangle|\le1$, so $\kappa(V)\ge1$), both cases give
  $\mathcal K(k)\le2^{1+Ck^\gamma}\mathcal K(\lceil k/2\rceil)$. Also $\mathcal K(1)=1$ by (K1).
- **Unrolling.** Set $k_0=k$ and $k_{j+1}=\lceil k_j/2\rceil$. Then $k_j\le k/2^j+1$, and $k_L=1$ for
  $L=\lceil\log_2k\rceil$. Use $(x+1)^\gamma\le x^\gamma+1$:
$$\log_2\mathcal K(k)\le\sum_{j<L}\big(1+C(k/2^j)^\gamma+C\big)\le(1+C)L+\frac{Ck^\gamma}{1-2^{-\gamma}}.$$
- **Extent.** Finally $\mathcal S_{\rm opt}(k)\le\mathcal K(k)$ by S40642(2), and $\lceil\log_2k\rceil\le C''k^\gamma$. $\square$
- **Exponents $\gamma\le0$.** The question S43460 allows them. A positive answer with $\gamma\le0$ also
  holds with $\gamma'=\frac14$ and the same $C$, since $k^\gamma\le k^{1/4}$ for $k\ge2$. So every positive
  answer to S43460 gives the Proposition with some $\gamma\in(0,\frac12)$, hence S39565.

**Remarks.**
- A polynomial $p(k)$ in place of $2^{Ck^\gamma}$ gives $\mathcal K(k)\le(2p(k))^{\lceil\log_2k\rceil}$, which is quasi-polynomial.
  That is enough for every $\gamma>0$ in S39565, but not for S42120 itself or for the degree-3
  thresholds of PR 104 (pending; named only).
- The recursion pays only for angles. Coefficients, residual norms and Gram eigenvalues of the
  lists never enter. This is the difference from the recursions recorded on S39565 (block elimination,
  code merging), whose $\gamma=\frac12$ barriers S40761 and S41000 are about coefficient identities.
- Without superspaces, partition splits fail on ill-conditioned lists. A near-dependency
  $\sum_ic_is_i=r$ with $\|c\|\gg\|r\|$ that crosses the partition gives $c(A,B)$ close to $1$.
  The freedom to choose $A$ and $B$ is the whole content.

### 3. The known hard spans satisfy SPLIT with polynomial loss

- **Growth gadget** (S41605, S41606). Its spans lie in one orthonormal stabilizer basis on at
  most $2k+2$ points (`attacks/auto-S42120-rank-extent-adversary/01-constructions.md`), so
  $\tau_{\rm stab}\le2k+2$: case (a).
- **Compressed chain** (S40641, S42820). Its span has a stabilizer basis whose Toeplitz Gram
  matrix is bounded below by a constant (`attacks/auto-S39565-dual-witness/README.md`), so
  $\tau_{\rm stab}=O(k)$: case (a).
- **Tensor powers of the S42214 seed.** $V_1={\rm span}(|000\rangle,|{+}{+}{+}\rangle)$ has Gram eigenvalues $1\pm2^{-3/2}$.
  - Case (a): $V_1^{\otimes j}$ has the product basis with $\lambda_{\min}=(1-2^{-3/2})^j$, so for $k=2^j$
    we get $\tau_{\rm stab}\le k^{1+\log_2(1/(1-2^{-3/2}))}=k^{1.630}$.
  - Case (b): the split $A=|000\rangle\otimes V_1^{\otimes(j-1)}$, $B=|{+}{+}{+}\rangle\otimes V_1^{\otimes(j-1)}$ has $c(A,B)=2^{-3/2}$
    and gives the same exponent through the recursion.
- **General position.** If the Gram matrix of the spanning list has $\lambda_{\min}\ge\mu$, then
  $\tau_{\rm stab}\le k/\mu$. A balanced partition of the list also gives $1-c\ge\mu/\lambda_{\max}\ge\mu/k$.
  Proof: for unit $x=\sum_Aa_is_i$ and $y=\sum_Bb_is_i$, $\|x-y\|^2\ge\mu(\|a\|^2+\|b\|^2)\ge2\mu/\lambda_{\max}$.
  (Here $c$ is the largest cosine over $x$ and $y$ orthogonal to $A\cap B$. A partition of a
  linearly independent list has $A\cap B=0$.)

So no known span needs more than polynomial loss in SPLIT. The open cases are spans with no
well-conditioned superspace basis of dimension $2^{o(\sqrt k)}$ (S40887 gives $2^{O(k^{2/3}\log k)}$
in general and $2^{O(\sqrt{k\log k\log n})}$ with $n$). For these one needs a balanced split
whose two halves meet at a non-tiny Friedrichs angle.
