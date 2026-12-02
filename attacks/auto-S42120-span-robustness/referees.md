# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s43461

## Referee report on S43461

Card: S43461 (reduction SPLIT => EXT_gamma by angle splitting of the span robustness).
Proof file: attacks/auto-S42120-span-robustness/README.md#01-split, Sections 1 and 2.
Referee: independent agent, 2026-12-02. Not the prover.

### What is claimed

Hypothesis (S43460 with fixed $0<\gamma<1$, $C\ge0$): every $V$ spanned by $k\ge2$ stabilizer
states satisfies (a) $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$ or (b) $V\subseteq A+B$ with $A,B$ each spanned
by at most $\lceil k/2\rceil$ stabilizer states and $1/(1-c(A,B))\le2^{Ck^\gamma}$.
Conclusion: for $\chi(v)\le k$, $\log_2(\xi(v)/\|v\|^2)\le(1+C)\lceil\log_2k\rceil+\frac{C}{1-2^{-\gamma}}k^\gamma$,
and a positive answer to S43460 gives S39565.

The tool is $\kappa(V)=\tau^{\rm stab}_{\rm sdp}(V)=\min\{\sum_j\lambda_j:\lambda_j\ge0,\ \sum_j\lambda_j|t_j\rangle\langle t_j|\succeq P_V\}$,
$t_j$ ranging over normalized $n$-qubit stabilizer states (a finite set, so the minimum is attained:
the feasible set is closed, nonempty, and the objective is bounded below and coercive).

### Step 1: domination property (K1)

**(K1).** Let $P_V\preceq\sum_i\alpha_iP_{W_i}$, $\alpha_i\ge0$, and let $\lambda^{(i)}$ be optimal for $W_i$. Then
$P_V\preceq\sum_i\alpha_i\sum_j\lambda^{(i)}_j|t_j\rangle\langle t_j|$, a feasible point of total weight $\sum_i\alpha_i\kappa(W_i)$.
Correct. Monotonicity under inclusion is the case of one $W$ with $\alpha=1$ ($V\subseteq W\Rightarrow P_V\preceq P_W$).

**$\kappa(W)=\dim W$ for an orthonormal stabilizer basis $(e_i)$.** Upper bound: $P_W=\sum_i|e_i\rangle\langle e_i|$
is feasible. Lower bound (weak duality, no need for the strong duality of S40642(1)): if
$\sum_j\lambda_j|t_j\rangle\langle t_j|\succeq P_W$, take the trace against $P_W\succeq0$:
$\sum_j\lambda_j\langle t_j|P_W|t_j\rangle\ge{\rm Tr}P_W=\dim W$, and $\langle t_j|P_W|t_j\rangle\le1$, so $\sum_j\lambda_j\ge\dim W$.
Correct.

**$\kappa=1$ on ${\rm span}(t)$, $t$ one stabilizer state.** The case $\dim W=1$ above. So $\mathcal K(1)=1$
(the empty span has $\kappa=0$, so the sup is $1$).

**$\kappa\ge1$ on every $V\ne0$.** For unit $v\in V$, $P_V\succeq|v\rangle\langle v|$, so
$\sum_j\lambda_j|\langle t_j|v\rangle|^2\ge1$ with $|\langle t_j|v\rangle|\le1$. Hence $\mathcal K(k)\ge1$ for $k\ge1$,
which the proof uses in "Since $\mathcal K\ge1$". The proof file says only "by (K1)" for
$\mathcal K(1)=1$; the lower bound $\kappa\ge1$ is the one-line argument here. Fine.

### Step 2: angle lemma

**Decomposition.** In finite dimension (Halmos / CS decomposition) $H=(A\cap B)\oplus(A\cap B^\perp)\oplus
(A^\perp\cap B)\oplus(A^\perp\cap B^\perp)\oplus\bigoplus_jE_j$, all summands invariant under $P_A$ and $P_B$,
$\dim E_j=2$, $A\cap E_j={\mathbb C}a_j$, $B\cap E_j={\mathbb C}b_j$, $|\langle a_j|b_j\rangle|=\cos\theta_j$, $\theta_j\in(0,\frac\pi2)$.
Then $A=(A\cap B)\oplus(A\cap B^\perp)\oplus\bigoplus_j{\mathbb C}a_j$, similarly for $B$, and since $a_j,b_j$ are
independent they span $E_j$; so $A+B$ is the sum of all summands except $A^\perp\cap B^\perp$. As in the proof.

**Eigenvalues of $P_A+P_B$.** $2$ on $A\cap B$; $1$ on $A\cap B^\perp$ and on $A^\perp\cap B$; $0$ on
$A^\perp\cap B^\perp$. On $E_j$, with $a=(1,0)$, $b=(\cos\theta,\sin\theta)$ (phase absorbed into $b$):
$P_A+P_B=\begin{pmatrix}1+\cos^2\theta&\cos\theta\sin\theta\\ \cos\theta\sin\theta&\sin^2\theta\end{pmatrix}$, trace $2$, determinant
$(1+\cos^2\theta)\sin^2\theta-\cos^2\theta\sin^2\theta=\sin^2\theta$, eigenvalues $1\pm\sqrt{1-\sin^2\theta}=1\pm\cos\theta$. Recomputed; correct.
So $\lambda_{\min}(P_A+P_B|_{A+B})=1-\max_j\cos\theta_j$ (and $\ge1$ if there are no blocks).

**$c$ equals the max block cosine.** $P_AP_B-P_{A\cap B}$ is block diagonal for the decomposition. On
$A\cap B$: $1-1=0$. On $A\cap B^\perp$ and $A^\perp\cap B^\perp$: $P_B=0$. On $A^\perp\cap B$: $P_AP_B=P_A\cdot1=0$.
On $E_j$: $|a\rangle\langle a|b\rangle\langle b|=\langle a|b\rangle\,|a\rangle\langle b|$, norm $\cos\theta_j$. So $c=\max_j\cos\theta_j$, with the
convention $c=0$ if there are no blocks (the proof file leaves this case implicit; then
$P_A+P_B\succeq P_{A+B}$ directly). Finitely many blocks, each $\theta_j>0$, so $c<1$. Hence
$P_A+P_B\succeq(1-c)P_{A+B}$ and $P_{A+B}\preceq(P_A+P_B)/(1-c)$. Correct.

**Hand test 1: two lines in $\mathbb R^2$ at angle $\theta\in(0,\frac\pi2)$.** $A\cap B=0$, $c=\|P_AP_B\|=\cos\theta$,
$A+B=\mathbb R^2$, eigenvalues $1\pm\cos\theta$ as computed above. Lemma tight. At $\theta=\frac\pi2$: $c=0$, $P_A+P_B=I$.

**Hand test 2: two planes in $\mathbb C^3$ meeting in a line.** $A={\rm span}(e_1,e_2)$,
$B={\rm span}(e_1,\ \cos\theta\,e_2+\sin\theta\,e_3)$, $0<\theta<\frac\pi2$. $A\cap B={\mathbb C}e_1$. $A\cap B^\perp$: $x=\alpha e_1+\beta e_2$
with $\alpha=0$, $\beta\cos\theta=0$, so $0$; likewise $A^\perp\cap B=0$. One block $E={\rm span}(e_2,e_3)$ with lines $e_2$
and $b_2=\cos\theta e_2+\sin\theta e_3$. $P_AP_B=|e_1\rangle\langle e_1|+\cos\theta|e_2\rangle\langle b_2|$, so $P_AP_B-P_{A\cap B}=\cos\theta|e_2\rangle\langle b_2|$,
$c=\cos\theta$. $P_A+P_B$ has eigenvalues $2,\ 1+\cos\theta,\ 1-\cos\theta$, and $A+B=\mathbb C^3$; so
$I\preceq(P_A+P_B)/(1-c)$, tight. Note $\|P_AP_B\|=1$ here: subtracting $P_{A\cap B}$ is essential, and the
lemma uses it correctly.

**Corollary.** $V\subseteq A+B\Rightarrow P_V\preceq P_{A+B}\preceq\frac1{1-c}(P_A+P_B)$; (K1) with $\alpha_1=\alpha_2=\frac1{1-c}$
gives $\kappa(V)\le(\kappa(A)+\kappa(B))/(1-c)$. Correct.

### Step 3: leaf bound

Let $W\supseteq V$ have a basis $P=(\psi_1,\dots,\psi_m)$ of normalized stabilizer states, $m=\dim W$, and let
$\Psi:\mathbb C^m\to H$ have columns $\psi_i$, so $G=\Psi^*\Psi$ and $M:=\sum_i|\psi_i\rangle\langle\psi_i|=\Psi\Psi^*$. The nonzero
spectra of $\Psi\Psi^*$ and $\Psi^*\Psi$ agree; ${\rm range}(M)=W$ because $P$ spans $W$; so on $W$ every eigenvalue
of $M$ is an eigenvalue of $G$, hence $\ge\lambda_{\min}(G)>0$. Thus $M\succeq\lambda_{\min}(G)P_W\succeq\lambda_{\min}(G)P_V$, and
$\lambda_j=1/\lambda_{\min}(G)$ on $P$ is feasible for $\kappa(V)$ with weight $m/\lambda_{\min}(G)$. Minimizing over $(W,P)$
gives $\kappa(V)\le\tau_{\rm stab}(V)$ with $\tau_{\rm stab}$ exactly as defined in S40887. In case (a),
$\kappa(V)\le2^{Ck^\gamma}$. Correct.

### Step 4: recursion

$\mathcal K(k):=\sup\kappa(V)$ over $V$ spanned by at most $k$ normalized stabilizer states, any $n$.
Nondecreasing: the class for $j\le k$ is contained in the class for $k$. Finiteness is not needed (if
$\mathcal K(\lceil k/2\rceil)=\infty$ the inequality is empty), and in any case follows by induction, or from S40887(2).

Fix $k\ge2$ and $V$ in the class of $\mathcal K(k)$, spanned by $j\le k$ states.
- $j\le1$: $\kappa(V)\le1\le2^{1+Ck^\gamma}\mathcal K(\lceil k/2\rceil)$, using $\mathcal K(\lceil k/2\rceil)\ge\mathcal K(1)=1$.
- $2\le j\le k$: apply the hypothesis with $j$. (a) gives $\kappa(V)\le2^{Cj^\gamma}\le2^{Ck^\gamma}$ (as $C\ge0$, $\gamma>0$),
  which is $\le2^{1+Ck^\gamma}\mathcal K(\lceil k/2\rceil)$ since $\mathcal K\ge1$. (b) gives $A,B$ each spanned by at most
  $\lceil j/2\rceil\le\lceil k/2\rceil$ $n$-qubit stabilizer states, so each lies in the class of $\mathcal K(\lceil k/2\rceil)$
  (the class allows any $n$, and does not require $A,B\subseteq V$), and $1/(1-c)\le2^{Cj^\gamma}\le2^{Ck^\gamma}$.
  The Corollary gives $\kappa(V)\le2^{Ck^\gamma}\cdot2\mathcal K(\lceil k/2\rceil)$.

Taking the sup: $\mathcal K(k)\le2^{1+Ck^\gamma}\mathcal K(\lceil k/2\rceil)$ for $k\ge2$, $\mathcal K(1)=1$. Correct. (For $k=1$
the recursion would be circular, $\lceil1/2\rceil=1$; it is never used there, see Step 5.)

### Step 5: unrolling and the passage to S39565

**Sequence.** $k_0=k$, $k_{j+1}=\lceil k_j/2\rceil$. In fact $k_j=\lceil k/2^j\rceil$ (since $\lceil\lceil x\rceil/2\rceil=\lceil x/2\rceil$ for real $x$),
so $k_j<k/2^j+1$. The proof's induction also works: $k_{j+1}\le k_j/2+\frac12\le k/2^{j+1}+1$.

**Levels.** $L=\lceil\log_2k\rceil$: $0<k/2^L\le1$, so $k_L=1$. For $j<L$: $j\le L-1<\log_2k$, so $k/2^j>1$ and
$k_j\ge2$; the recursion applies at every level used. Checks: $k=3$: $3,2,1$, $L=2$; $k=4$: $4,2,1$, $L=2$;
$k=5$: $5,3,2,1$, $L=3$. For $k=1$, $L=0$ and the bound reads $0\le0$, true as $\mathcal K(1)=1$.

**Sum.** $\log_2\mathcal K(k)\le\sum_{j<L}(1+Ck_j^\gamma)+\log_2\mathcal K(1)$. Subadditivity of $x\mapsto x^\gamma$ on $[0,\infty)$ for
$0<\gamma\le1$ gives $(x+1)^\gamma\le x^\gamma+1$, so $k_j^\gamma\le(k/2^j)^\gamma+1$ and
$\log_2\mathcal K(k)\le(1+C)L+Ck^\gamma\sum_{j\ge0}2^{-j\gamma}=(1+C)\lceil\log_2k\rceil+\frac{C}{1-2^{-\gamma}}k^\gamma$. Correct.

**To S39565.** Since $(1+C)\lceil\log_2k\rceil\le(1+C)(1+\log_2k)$ and $\sup_{k\ge1}(1+\log_2k)/k^\gamma<\infty$ for $\gamma>0$,
$\log_2\mathcal S_{\rm opt}(k)\le C'k^\gamma$ for all $k\ge1$ with $C'=(1+C)\sup_k\frac{1+\log_2k}{k^\gamma}+\frac C{1-2^{-\gamma}}$; at $k=1$ both
sides are compatible ($\mathcal S_{\rm opt}(1)=1$). With $\gamma<\frac12$ this is S39565 verbatim (same $\mathcal S_{\rm opt}$, same
quantifiers "for all $k\ge1$").

**Gap (minor).** S43460 asks for "$\gamma<\frac12$" without $\gamma>0$, while S43461 assumes $0<\gamma<1$ and the
unrolling uses $\gamma>0$ (the factor $1/(1-2^{-\gamma})$, and $\lceil\log_2k\rceil\le C''k^\gamma$). The fix is one line: for
$k\ge2$ one has $k^\gamma\le k^{1/4}$ when $\gamma\le\frac14$, so a positive answer with any $\gamma<\frac12$ is also one with
$\gamma'=\max(\gamma,\frac14)\in(0,\frac12)$ and the same $C$. The card's "In particular" is therefore true; the proof
file should say this.

### Step 6: stated inequality versus proved inequality

Let $v\ne0$ with $\chi(v)\le k$: $v=\sum_{i\le r}c_is_i$, $r\le k$, so $v\in V={\rm span}(s_i)$, in the class of $\mathcal K(k)$.
S40642(2) (refereed) gives $\xi(v)/\|v\|^2\le\xi_V\le\tau^{\rm stab}_{\rm sdp}(V)=\kappa(V)\le\mathcal K(k)$. (Independent check of the
first step: for the extent dual witness $y$ with $\max_t|\langle t|y\rangle|=1$, $Y=|y\rangle\langle y|$ is dual-feasible and
${\rm Tr}(P_VY)\ge|\langle y|v\rangle|^2/\|v\|^2$, so weak duality suffices.) Hence $\log_2(\xi(v)/\|v\|^2)\le\log_2\mathcal K(k)$, and the
bound of Step 5 is exactly the card's inequality: same constants $(1+C)$, $\lceil\log_2k\rceil$, $C/(1-2^{-\gamma})$, $k^\gamma$.
The card's hypothesis ("(a) or (b) of S43460 with these $\gamma$ and $C$", $k\ge2$) is exactly SPLIT$_\gamma$ of
Section 2. Also the side claim $\mathcal K(k)\le k\,\mathcal S_{\rm opt}(k)$ (line 14) checks: $\kappa(V)\le\dim V\cdot\xi_V\le k\,\mathcal S_{\rm opt}(k)$,
as every $v\in V$ has $\chi(v)\le k$. It is not used.

### Step 6: stated inequality versus proved inequality

### Section 3 (brief)

Evidence for S43460 only; not needed for S43461.
- Tensor seed: $\langle000|{+}{+}{+}\rangle=2^{-3/2}$, Gram eigenvalues $1\pm2^{-3/2}$; product basis of $V_1^{\otimes j}$ has
  $\lambda_{\min}=(1-2^{-3/2})^j$, so $\tau_{\rm stab}\le2^j/(1-2^{-3/2})^j=k^{1+\log_2(1/0.6464)}=k^{1.630}$. Checked. Split
  $A=a\otimes X$, $B=b\otimes X$ with $a,b$ independent: $A\cap B=0$ and $\|P_AP_B\|=|\langle a|b\rangle|\,\|P_X\|=2^{-3/2}$. Checked.
- General position: $\|x-y\|^2\ge\mu(\|a\|^2+\|b\|^2)$ and $\|a\|^2\ge1/\lambda_{\max}(G_A)\ge1/\lambda_{\max}(G)$ (interlacing), so
  ${\rm Re}\langle x|y\rangle\le1-\mu/\lambda_{\max}$; rotating the phase of $y$ gives $c\le1-\mu/\lambda_{\max}$, and $\lambda_{\max}\le{\rm Tr}G=k$. Checked.
- Growth gadget and compressed chain rest on other notes; not checked here.

### Fixes

1. (Proof file, step "Extent".) Add: if S43460 holds with some $\gamma\le0$, it holds with $\gamma'=\frac14$ and the
   same $C$ (as $k^\gamma\le k^{1/4}$ for $k\ge2$), so one may assume $0<\gamma<\frac12$ before applying the
   Proposition. Without this line the "In particular" of the card is not literally covered by the
   Proposition, which assumes $\gamma>0$.
2. (Proof file, (K2).) State $c=0$ when there are no two-dimensional blocks; then $P_A+P_B\succeq P_{A+B}$.
3. (Proof file, "One step".) $\mathcal K(1)=1$ and $\mathcal K\ge1$ use both halves of the one-state case:
   $\kappa\le1$ from (K1) and $\kappa\ge1$ from $|\langle t|v\rangle|\le1$ (Step 1 above). Worth one clause.

None of these touches the Statement of S43461; no new card is needed.

Verdict: Correct with minor fixes
