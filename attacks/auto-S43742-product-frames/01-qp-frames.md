# 01 Quasi-polynomial frames for block-product lists, uniform in n (S44100)

## Setting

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

## Facts used

(F1) Two stabilizer states $a,a'$ on the same qubits that are not proportional have
$|\langle a|a'\rangle|^2\le\frac12$. The overlap is $0$ or $2^{-s/2}$, where $s\ge1$ is the number of
generators of the stabilizer group of $a$ outside the group of $a'$ (Aaronson-Gottesman; García,
Markov and Cross). If $s=0$ the groups coincide up to signs and, since the states are not
proportional, they are orthogonal.

(F2) [[S43860]]: block-product lists on $m$ qubits ($m\ge0$) have orthonormal block-product frames
of size at most $\sum_{i\le\min(d_b(k),m)}\binom mi\le(m+1)^{d_b(k)}$.

## Proof

**Reduction.** Removing a $\phi_i$ proportional to another changes neither $V$ nor the claim.
Every bound is nondecreasing in $k$, so assume the $\phi_i$ are pairwise non-proportional.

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
Each member is $\phi_i=\omega_i\,\beta_i\otimes\rho_g$, with $|\omega_i|=1$ and $\beta_i$ block-product on the blocks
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

## Remarks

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
