# 01. Angle splitting for the span robustness $\kappa$

Agent B, run 28, 2026-12-02.

## 0. Novelty check (step 2 of the method)

The sandwich of the README is not new. [[S40642]] defines $\tau_{\rm sdp}^{\rm stab}(V)$, which is
$\kappa(V)$ here, proves strong duality, and in clause (2) proves $\xi_V\le\tau^{\rm stab}_{\rm sdp}(V)\le s\,\xi_V$.
So S42120 holds iff $\kappa(V)\le{\rm poly}(\dim V)$ on spans of stabilizer states, and this is
already in the ledger. Step 1 is dropped. What follows uses $\kappa$ only as a tool. In it a
recursion pays for angles between subspaces, not for coefficients.

Notation. $\mathcal K(k)=\sup\kappa(V)$ over spans $V$ of at most $k$ stabilizer states (any $n$).
Then $\mathcal S_{\rm opt}(k)\le\mathcal K(k)\le k\,\mathcal S_{\rm opt}(k)$ by S40642(2).

## 1. Two facts about $\kappa$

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
the first three summands and has norm $\cos\theta_j$ on $E_j$. So $P_A+P_B\succeq(1-c)P_{A+B}$.
(Check: two lines in $\mathbb R^2$ at angle $\theta$ give eigenvalues $1\pm\cos\theta$.)

**Corollary.** If $V\subseteq A+B$, then $\kappa(V)\le\frac{\kappa(A)+\kappa(B)}{1-c(A,B)}$.

## 2. Balanced splits give rank-extent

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
  $\kappa(V)\le2\cdot2^{Ck^\gamma}\mathcal K(\lceil k/2\rceil)$. Since $\mathcal K\ge1$, both cases give
  $\mathcal K(k)\le2^{1+Ck^\gamma}\mathcal K(\lceil k/2\rceil)$. Also $\mathcal K(1)=1$ by (K1).
- **Unrolling.** Set $k_0=k$ and $k_{j+1}=\lceil k_j/2\rceil$. Then $k_j\le k/2^j+1$, and $k_L=1$ for
  $L=\lceil\log_2k\rceil$. Use $(x+1)^\gamma\le x^\gamma+1$:
$$\log_2\mathcal K(k)\le\sum_{j<L}\big(1+C(k/2^j)^\gamma+C\big)\le(1+C)L+\frac{Ck^\gamma}{1-2^{-\gamma}}.$$
- **Extent.** Finally $\mathcal S_{\rm opt}(k)\le\mathcal K(k)$ by S40642(2), and $\lceil\log_2k\rceil\le C''k^\gamma$. $\square$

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

## 3. The known hard spans satisfy SPLIT with polynomial loss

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
