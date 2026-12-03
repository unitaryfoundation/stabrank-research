# auto-S43742-product-frames (agent E, run 29, 2026-12-03)

## Card

S43742, Conj HF: every span of $t$ stabilizer states lies in the span of at most $At^C$ unit
stabilizer states with Gram matrix $\lambda_{\min}\ge A^{-1}t^{-C}$, with constants independent of $n$.
Chain: S43743 (refereed) gives S42120, which gives S41800 through S42121 (refereed).
Reserved ids: S44100-S44139. The first choice, S44060-S44099, was given up to PR 127.

## Why

The orthogonal Pauli-split frames of S43860 (block-product lists) and of PR 125 (S43900, bounded
block entanglement; pending, named only) have size $(n+1)^{O(\ln t)}$: they depend on $n$. Even
$t=2$ ($|0^n\rangle,|{+}^n\rangle$) gives $n+1$ orthonormal vectors, while the pair itself is a frame
with $\lambda_{\min}\ge1-2^{-1/2}$. HF asks for frames independent of $n$. Product lists are the
simplest case where this is not known, and a quasi-polynomial frame $2^{\mathrm{polylog}\,t}$ there
would already be the shape that S39565 (EXT_gamma) needs.

## Method

1. For product stabilizer lists the Gram matrix is the entrywise product of the one-qubit Gram
   matrices. $|G_{ij}|=2^{-d_{ij}/2}$ or $0$, where $d_{ij}$ counts the qubits where $a_i,a_j$ are
   unbiased. By Gershgorin, a list with all $d_{ij}\ge2\log_2(2t)$ is its own frame ($\lambda_{\min}\ge\frac12$).
2. Ill-conditioning sits in clusters of close pairs. A cluster of $c$ states that is connected
   at distance $D$ differs from one reference on at most $(c-1)D$ qubits, so the orthogonal frame
   on those qubits alone has size independent of $n$.
3. Clusters at mutual distance much larger than their internal radius are combined by
   Gershgorin on the cross Gram matrix, using multiple scales.

Target: a frame of size and conditioning $2^{O(\log^2t)}$ (or better) for product lists, uniform in $n$.
Then extend it to block-product lists with blocks of $\ell$ qubits.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 Proved S44100 (`README.md#01-qp-frames`): block-product lists have frames of size
  $2^{O(c_b\log k\log(bk))}$ with Gram eigenvalues in $(\frac12,\frac32)$, uniformly in $n$. The method
  merges clusters while they differ on fewer than $M$ blocks outside their active sets; [[S43860]]
  is applied on the active blocks only, and Gershgorin handles the rest. Stated HF_qp (S44101).
  Proved the reduction HF_qp ⇒ S39565 (S44102, `README.md#02-hf-qp`).
- 2026-12-03 Both refereed Correct (`referees.md`); optional fixes applied. Round folded.
- Next: polynomial frames (HF itself) for product lists need a splitting of constant depth.
  Open: is $\lambda_{\min}$ of a closed product list at least $1/\mathrm{poly}(k)$?

# 01-qp-frames

## 01 Quasi-polynomial frames for block-product lists, uniform in n (S44100)

### Setting

$b\ge1$, and $\mathfrak B$ is a partition of $[n]$ into nonempty blocks of at most $b$ qubits. A
block-product stabilizer state is $\phi=\bigotimes_{B\in\mathfrak B}w_B$, where each letter $w_B$ is a
stabilizer state on $B$. As in [[S43860]]: $\theta_b=1-1/(2^{b+1}+2)$, $d_b(k)=\lfloor\log_{1/\theta_b}k\rfloor$
and $c_b=2^{b+1}+2$, so $d_b(k)\le c_b\ln k$, since $-\ln\theta_b\ge1-\theta_b$.

For $k\ge1$ let $M_b(k)$ be the least integer $M\ge2$ with
$$M\ \ge\ 2+2\log_2k+2\,d_b(k)\log_2(bkM+1).\qquad(\ast)$$

**Theorem.** Let $\phi_1,\dots,\phi_k$ ($k\ge1$) be block-product stabilizer states for $\mathfrak B$, let
$V=\mathrm{span}\{\phi_i\}$ and $M=M_b(k)$. Then there is a family $U$ of unit block-product stabilizer
states for $\mathfrak B$ with $V\subseteq\mathrm{span}\,U$,
$$|U|\le k\,(bkM+1)^{d_b(k)}\le2^{M/2-1},$$
and every eigenvalue of the Gram matrix $G(U)$ lies in $(\frac12,\frac32)$. In particular $U$ is linearly
independent. Every $v\in V$ has $\xi(v)\le2|U|\,\|v\|^2$, and $\tau_{\rm stab}(V)\le2|U|$. Finally
$$M_b(k)\le\big\lceil8\,c_b\log_2(2k)\,\log_2\!\big(bk\,c_b\log_2(2k)\big)\big\rceil,$$
so $\log_2|U|=O(c_b\log k\,\log(bk))$. For $b=1$ (product states):
$\log_2|U|\le24\log_2(2k)\log_2(6k\log_2(2k))$. None of these bounds depends on $n$.

### Facts used

(F1) Two unit stabilizer states $a,a'$ on the same $m$ qubits that are not proportional have
$|\langle a|a'\rangle|^2\le\frac12$ (Aaronson-Gottesman; García, Markov and Cross). The overlap is $0$
if some Pauli lies in both stabilizer groups with opposite signs. Otherwise it is $2^{-s/2}$, where
$2^{m-s}$ is the order of the common subgroup, and $s=0$ would mean equal groups with equal signs,
that is, proportional states.

(F2) [[S43860]]: block-product lists on $m$ qubits ($m\ge0$) have orthonormal block-product frames
of size at most $\sum_{i\le\min(d_b(k),m)}\binom mi\le(m+1)^{d_b(k)}$.

### Proof

**Conventions.** Letters are taken as unit stabilizer states, so each $\phi_i$ is a nonzero scalar
times a unit block-product state; scalars change neither $V$ nor the claim. Proportional states
need no special treatment: they merge in the first round ($e=0$).

**Groups.** A group is a nonempty $g\subseteq[k]$ with a reference $r_g\in\{\phi_i:i\in g\}$ and its
active set $A_g$: the blocks $B$ on which two members of $g$ have non-proportional letters. Every
member of $g$ has, on each block outside $A_g$, the letter of $r_g$ up to a phase. For groups $g\ne h$
let
$$E(g,h)=\{B\notin A_g\cup A_h:\ \text{the letters of }r_g,r_h\text{ at }B\text{ are not proportional}\},\quad e(g,h)=|E(g,h)|.$$

**Merging.** Start from the $k$ singletons ($A=\emptyset$). While two groups have $e(g,h)\le M-1$,
replace them by $g\cup h$ with reference $r_g$. Outside $A_g\cup A_h$, the members of $g$ carry the
letters of $r_g$ and those of $h$ carry the letters of $r_h$, so $A_{g\cup h}=A_g\cup A_h\cup E(g,h)$ and
$|A_{g\cup h}|\le|A_g|+|A_h|+M-1$. By induction on merges,
$$|A_g|\le(|g|-1)(M-1)\quad\text{for every group}.$$
There are at most $k-1$ merges. At the end, $e(g,h)\ge M$ for all groups $g\ne h$.

**Frames inside groups.** Fix a final group $g$. Let $\rho_g=\bigotimes_{B\notin A_g}(\text{letter of }r_g\text{ at }B)$.
Each member is $\phi_i=\omega_i\,\beta_i\otimes\rho_g$, with $\omega_i\ne0$ and $\beta_i$ block-product on the blocks
of $A_g$. These blocks hold $m_g\le b|A_g|\le bkM$ qubits. (F2) gives an orthonormal block-product
family $U'_g$ on them with $\mathrm{span}\{\beta_i\}\subseteq\mathrm{span}\,U'_g$ and
$|U'_g|\le(bkM+1)^{d_b(|g|)}\le(bkM+1)^{d_b(k)}$. Put $U_g=\{x\otimes\rho_g:x\in U'_g\}$ and $U=\bigcup_gU_g$.
Then $V\subseteq\mathrm{span}\,U$, and $|U|\le k(bkM+1)^{d_b(k)}$, because there are at most $k$ groups.
Taking $\log_2$, $(\ast)$ gives $\log_2|U|\le\log_2k+d_b(k)\log_2(bkM+1)\le M/2-1$.

**Cross overlaps.** Let $u=x\otimes\rho_g\in U_g$ and $u'=y\otimes\rho_h\in U_h$ with $g\ne h$, and $E=E(g,h)$.
The blocks of $E$ lie outside $A_g$ and $A_h$. On them, $u$ carries the letters of $r_g$ and $u'$
those of $r_h$. So $u=\bigotimes_{B\in E}w^g_B\otimes\tilde x$ and $u'=\bigotimes_{B\in E}w^h_B\otimes\tilde y$, with unit
vectors $\tilde x,\tilde y$ on the remaining qubits, and by (F1)
$$|\langle u|u'\rangle|=\prod_{B\in E}|\langle w^g_B|w^h_B\rangle|\,|\langle\tilde x|\tilde y\rangle|\le2^{-e(g,h)/2}\le2^{-M/2}.$$

**Gram matrix.** Order $U$ by groups. Then $G(U)=I+E'$, where $E'$ vanishes on the diagonal blocks
(each $U_g$ is orthonormal) and $|E'_{uu'}|\le2^{-M/2}$ elsewhere. Hence
$\|E'\|\le\max_u\sum_{u'}|E'_{uu'}|<|U|\,2^{-M/2}\le\frac12$, and every eigenvalue of $G(U)$ lies in $(\frac12,\frac32)$.

**Consequences.** For $v\in V$ write $v=\sum_uc_uu$. Then $\|v\|^2\ge\frac12\|c\|_2^2$, and
$\xi(v)\le\|c\|_1^2\le|U|\,\|c\|_2^2\le2|U|\,\|v\|^2$ (extent as in [[S2301]]). With $W=\mathrm{span}\,U$ and the basis
$U$ of $W$, the definition in [[S40887]] gives $\tau_{\rm stab}(V)\le|U|/\lambda_{\min}(G(U))\le2|U|$. NORM-BASED.

**Size of $M$.** Put $X=c_b\log_2(2k)$ and $Y=\log_2(bkX)$. Then $X\ge6$, $bkX\ge6$ and $Y\ge2.58$. Let
$M^*=\lceil8XY\rceil$. Since $\log_2y\le y$, we have $bkM^*+1\le bk(8XY+1)+1\le8(bkX)^2+2bk\le10(bkX)^2$, so
$\log_2(bkM^*+1)\le2Y+3.33\le3.29\,Y$. With $d_b(k)\le c_b\ln k\le0.694\,c_b\log_2k\le0.694\,X$ and
$2+2\log_2k=2\log_2(2k)\le X/3\le0.13\,XY$, the right side of $(\ast)$ at $M^*$ is at most
$(0.13+2\cdot0.694\cdot3.29)XY\le4.7\,XY\le M^*$. So $M^*$ satisfies $(\ast)$, $M_b(k)\le M^*$, and
$\log_2|U|\le M^*/2-1\le4XY$. For $b=1$, $c_1=6$ gives $\log_2|U|\le24\log_2(2k)\log_2(6k\log_2(2k))$. $\square$

### Remarks

- Uniformity in $n$ is the point. [[S43860]] alone gives $(n+1)^{c_b\ln k}$, which already exceeds
  any function of $k$ for $k=2$ and large $n$ (the pair $|0^n\rangle,|{+}^n\rangle$ gives $n+1$ orthonormal
  vectors). Here the orthogonal splitting is used only on the active blocks of clusters whose
  members are close, and the Gram matrix handles everything else.
- This is HF ([[S43742]]) for block-product lists, with a quasi-polynomial bound in place of a
  polynomial one: $|U|$ and $1/\lambda_{\min}$ are at most $2^{O(\log^2k)}$ at fixed $b$. The square of the
  logarithm comes from the depth $d_b(k)=O(\log k)$ of the splitting times the logarithm of the
  active size $O(kM)$.
- Every list of $k$ product stabilizer states is covered ($b=1$), and the frame consists of product
  stabilizer states.

# 02-hf-qp

## 02 HF_qp: quasi-polynomial frames, and the reduction to EXT_gamma (S44101, S44102)

### Conjecture HF_qp (S44101)

There are constants $A\ge1$ and $a\ge1$ with the following property. For every $n\ge1$ and every list
of $t\ge1$ stabilizer states $s_1,\dots,s_t$ on $n$ qubits, there is a list $U$ of unit stabilizer states on
$n$ qubits such that
- $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$,
- $|U|\le2^{A\log_2^a(2t)}$, and
- $\lambda_{\min}(G(U))\ge2^{-A\log_2^a(2t)}$.

HF ([[S43742]]) implies HF_qp with $a=1$ and $A'=\max(1,\log_2A+C)$, since $At^C\le2^{(\log_2A+C)\log_2(2t)}$. The same holds for $1/\lambda_{\min}$.
[[S44100]] proves HF_qp with $a=2$ for lists of block-product stabilizer states with blocks of
bounded size, uniformly in $n$.

### Reduction (S44102): HF_qp implies EXT_gamma ([[S39565]])

**Claim.** If HF_qp holds with constants $A$ and $a$, then
$\log_2\mathcal S_{\rm opt}(k)\le2A\log_2^a(2k)$ for every $k\ge1$. Hence, for every
$\gamma\in(0,\frac12)$, there is $C_\gamma$ with $\log_2\mathcal S_{\rm opt}(k)\le C_\gamma k^\gamma$, and S39565 holds.

**Proof.** Let $v\neq0$ with $\chi(v)\le k$. Then $v=\sum_{i\le t}c_is_i$ with $t\le k$ stabilizer states $s_i$.
HF_qp applied to $s_1,\dots,s_t$ gives $U$ with $v\in\mathrm{span}\,U$. Write $v=\sum_{u\in U}b_uu$.
- Since $\lambda_{\min}(G(U))>0$, $U$ is linearly independent, and $\|v\|^2=b^*G(U)b\ge\lambda_{\min}\|b\|_2^2$.
- Every $u$ is a unit stabilizer state, so $\xi(v)\le\|b\|_1^2$. Here $\xi=\Lambda_S^2$ as in [[S2301]], and the only property of the stabilizer norm $\Lambda_S$ used is $\Lambda_S(\sum_ub_uu)\le\sum_u|b_u|$ for unit stabilizer states $u$, which holds by its definition as a minimum of $\sum|c_i|$ over stabilizer decompositions ([[S2300]]).
- By Cauchy-Schwarz, $\|b\|_1^2\le|U|\,\|b\|_2^2$.

Therefore $\xi(v)\le|U|\lambda_{\min}^{-1}\|v\|^2\le2^{2A\log_2^a(2t)}\|v\|^2\le2^{2A\log_2^a(2k)}\|v\|^2$, because $t\le k$.
Taking the supremum over $v$ gives the first claim. For fixed $\gamma>0$, the function
$k\mapsto2A\log_2^a(2k)/k^\gamma$ is bounded on $k\ge1$, because a power of $\log k$ grows slower than
$k^\gamma$. Taking $C_\gamma$ to be its supremum and $\gamma=\frac14$ gives S39565. $\square$ NORM-BASED.

Through [[S41811]] (refereed), S39565 gives the goal [[S41800]]. So HF_qp is a goal-reaching
weakening of HF. It asks only for quasi-polynomial frames, which is the shape that [[S44100]]
achieves for block-product lists.

### Why state it

- The splitting method of [[S44100]] (and of [[S43860]], [[S43900]]) loses one $\log k$ factor in the
  exponent from the depth of the recursion. A polynomial frame (HF) would need a recursion of
  constant depth. HF_qp is the form this method can plausibly reach for general lists.
- The obstacle for general lists is the one S43900 names: lists without a heavy Pauli contain terms
  with large block entanglement for every partition into small blocks.
