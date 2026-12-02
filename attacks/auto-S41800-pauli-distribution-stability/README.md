# auto-S41800: stability of the Pauli distribution of T powers

Agent E, run 22, 2026-12-02. Card ids S42234-S42239 (rest of block S42200-S42239).

## Target and link to the goal

[[S41800]]. In run 21 (PR 102, not merged: cards S42231-S42233), the Pauli-distribution rank was
introduced: $\chi^\Xi_t(\psi)$ is the least rank of a state whose Pauli distribution
$\Xi_P=\langle P\rangle^2/2^n$ is within total variation $t$ of that of $\psi$. That run also proved
that a superquadratic $\chi^\Xi$ at polynomially small $t$ gives the goal.

The question left open there was stability. Does
$\mathrm{TV}(\Xi_f,\Xi_{T^{\otimes n}})\le t$ force $f$ to be close to a Pauli image $QT^{\otimes n}$, uniformly in $n$?

Hypothesis (mechanism): if it does, then $\chi^\Xi_t(T^{\otimes n})\ge\chi_{\delta}(T^{\otimes n})$ with
$\delta^2=g(t)$. The relaxation then loses nothing, and the goal is equivalent to its
Pauli-distribution form. An argument through Bell sampling or stabilizer entropies is then not
weakened by seeing only $\Xi$.

## Method

1. Bhattacharyya. $\mathrm{BC}(\Xi_f,\Xi_T)=2^{-n}\sum_P|\langle P\rangle_f|a_P$ with $a_P=\langle P\rangle_T$. Then
   $\mathrm{BC}\ge1-t$ when TV is at most $t$. BC is the maximum over sign patterns $s$ of
   $\langle f|O_s|f\rangle$, where $O_s=2^{-n}\sum_Ps_Pa_PP$. A Pauli image corresponds to $s$ being a character.
2. Candidate inequality (checked numerically first): $\mathrm{BC}(\Xi_f,\Xi_T)\le\max_QF(f,QT^{\otimes n})$.
   Equality holds on product states. If true, stability holds with $g(t)=t$.
3. Fallback: $\mathrm{Tr}\,O_s^3$ is the acceptance of a BLR-type test on $D=\{I,X,Y\}^n$, so stability is
   a linearity-testing lemma. A per-qubit argument gives the weaker $g(t)=O(n\sqrt t)$.

## Log

- (start) Notes file and claim.
- `bc_vs_fidelity.py`: the exact inequality $\mathrm{BC}\le F_{\max}$ is false in general. Hill climbing finds
  gaps $0.21,0.32,0.41$ at $n=2,3,4$, all at BC far from 1. For $n=2$, every sign pattern $s$ has
  $\lambda_{\max}(O_s)\le F_{\max}$ of its top eigenvector (exhaustive, 256 patterns).
- `stability_ratio.py`: sup of $(1-F_{\max})/\mathrm{TV}$ found is $1.00,1.24,1.43,1.31$ for $n=1,\dots,4$. Sup of
  $(1-F_{\max})/(1-\mathrm{BC})$ is $1,2.00,2.23,2.63$. Both maximisers sit at TV near $0.4$ to $0.5$.
- `lin_test.py`: sup of dist/eps for the linearity test on $D$ is $0.667$ at $n=2$ (exhaustive) and $1.19$,
  $1.17$ at $n=3,4$ (local search).
- Proved: stability with loss $2n$ (section 01) and the reduction from the linearity test (section 02).

<a id="01-per-qubit-stability"></a>
## 01 Stability with loss linear in n (S42234)

Notation. $P$ ranges over the $4^n$ Hermitian Pauli strings (tensor products of $I,X,Y,Z$),
$\Xi_f(P)=\langle f|P|f\rangle^2/2^n$, which is a probability distribution by Pauli Parseval. Write
$p=\Xi_{T^{\otimes n}}$ and $t=\mathrm{TV}(\Xi_f,p)$. For qubit $j$, $t_j$ is the TV distance of the marginals of
$\Xi_f$ and $p$ on the letter at position $j$. Then $t_j\le t$, since grouping does not increase TV.

**Marginal formula.** Let $m_j(\sigma)=\sum_{P:P_j=\sigma}\Xi_f(P)$ and let $\rho_j=\frac12(I+r\cdot\vec\sigma)$ be the reduced state of $f$
on qubit $j$. Put $A_\sigma=\mathrm{tr}_j((\sigma\otimes I)|f\rangle\langle f|)$. It is Hermitian: the adjoint is $\mathrm{tr}_j(|f\rangle\langle f|(\sigma\otimes I))$,
and cyclicity of the partial trace for an operator on the traced factor makes the two equal.
Since $\langle f|\sigma\otimes Q|f\rangle=\mathrm{tr}(A_\sigma Q)$, Parseval on $n-1$ qubits gives
$m_j(\sigma)=2^{-n}2^{n-1}\mathrm{tr}A_\sigma^2$. From a Schmidt decomposition $f=\sum_k\sqrt{\lambda_k}|a_k\rangle|g_k\rangle$ we get
$\mathrm{tr}A_\sigma^2=\sum_{k,l}\lambda_k\lambda_l|\langle a_l|\sigma|a_k\rangle|^2=\mathrm{tr}(\rho_j\sigma\rho_j\sigma)$. With $\sigma\rho\sigma$ computed letter by letter
(for example $X\rho X=\frac12(I+r_xX-r_yY-r_zZ)$), this gives, with $u=r_x^2$, $v=r_y^2$, $w=r_z^2$:
$$m_j=\tfrac14\big(1+u+v+w,\ 1+u-v-w,\ 1-u+v-w,\ 1-u-v+w\big)\quad\text{on }(I,X,Y,Z).$$
For $T$ ($u=v=\frac12$, $w=0$) this is $(\frac12,\frac14,\frac14,0)$.

**Per-qubit bound.** $2t_j=\sum_\sigma|m_j(\sigma)-p_1(\sigma)|$. The $I$ and $Z$ terms are $\frac14(1-u-v-w)$ and $\frac14(1-u-v+w)$,
both nonnegative since $u+v+w\le1$. The $X$ and $Y$ terms add up to at least $\frac14|(u-v-w)-(v-u-w)|=\frac12|u-v|$. Hence
$(1-u-v)+|u-v|\le4t_j$. The four Pauli images $T,XT,YT,ZT$ have Bloch vectors $(\pm1,\pm1,0)/\sqrt2$, all four
sign choices, so the best one $b_j$ has $\langle b_j|\rho_j|b_j\rangle=\frac12(1+(|r_x|+|r_y|)/\sqrt2)$. Now
$\frac12(|r_x|+|r_y|)^2=\frac{u+v}2+\sqrt{uv}\ge\frac{u+v}2+\min(u,v)=u+v-\frac{|u-v|}2\ge1-\big((1-u-v)+|u-v|\big)\ge1-4t_j$,
so $(|r_x|+|r_y|)/\sqrt2\ge\sqrt{1-4t_j}\ge1-4t_j$ for $t_j\le\frac14$ (and trivially $\ge0>1-4t_j$ if $t_j>\frac14$). Thus $1-\langle b_j|\rho_j|b_j\rangle\le2t_j$.

**Union bound.** The projectors $\Pi_j=|b_j\rangle\langle b_j|\otimes I$ commute. In their joint eigenbasis
$1-\prod_je_j\le\sum_j(1-e_j)$ for $e_j\in\{0,1\}$, so $I-\prod_j\Pi_j\le\sum_j(I-\Pi_j)$. With $b=\bigotimes_jb_j=QT^{\otimes n}$
up to phase, $Q=\bigotimes Q_j$:
$$|\langle f|QT^{\otimes n}\rangle|^2\ \ge\ 1-\sum_j\big(1-\langle b_j|\rho_j|b_j\rangle\big)\ \ge\ 1-2\sum_jt_j\ \ge\ 1-2n\,t.$$

**Rank consequence.** Let $0<\delta<1$ and $2nt\le\delta^2$. Write $f=\sum_{i\le r}c_i\phi_i$ with $r=\chi(f)$ stabilizer states, and
let $V$ be their span. Then $\|P_VQT^{\otimes n}\|^2\ge|\langle f|QT^{\otimes n}\rangle|^2\ge1-\delta^2$, so
$\mathrm{cap}_r(QT^{\otimes n})\ge1-\delta^2$ and $\chi_\delta(QT^{\otimes n})\le r$ ([[S0040]]). A Pauli string maps the set of stabilizer states
onto itself (it conjugates stabilizer groups to stabilizer groups, and it is invertible), and $P_{QV}=QP_VQ^\dagger$.
So $\mathrm{cap}_M(Q\psi)=\mathrm{cap}_M(\psi)$, and $\chi_\delta(QT^{\otimes n})=\chi_\delta(T^{\otimes n})$. Hence $\chi(f)\ge\chi_\delta(T^{\otimes n})$. $\square$

<a id="02-linearity-test"></a>
## 02 A linearity test on D gives uniform stability (S42237)

$D=\{I,X,Y\}^n$. The test distribution $\mu$ on triples $(P,Q,R)\in D^3$ is a product over qubits. On one qubit,
$(I,I,I)$ has probability $\frac14$, and each of $(I,a,a)$, $(a,I,a)$, $(a,a,I)$ for $a\in\{X,Y\}$ has probability $\frac18$.
Each of $P,Q,R$ then has law $p_D=(\frac12,\frac14,\frac14)^{\otimes n}$, which is $p$ restricted to its support $D$.

For $s:D\to\{\pm1\}$ put $\epsilon(s)=\Pr_\mu[s_Ps_Qs_R=-1]$. A character is $\chi_Q(P)=\pm1$ defined by $QPQ^\dagger=\chi_Q(P)P$, for $Q$ a Pauli string.
These are exactly the products $\prod_jc_j(P_j)$ with $c_j(I)=1$ used in the card S42235. On one qubit, the sign pair
$(c(X),c(Y))$ is $(+,+)$ for $Q_j=I$, $(-,-)$ for $Z$, $(+,-)$ for $X$ and $(-,+)$ for $Y$.

LIN$_D(K)$ says: every $s$ has a character $\chi_Q$ with $\Pr_{p_D}[s\ne\chi_Q]\le K\epsilon(s)$.

Let $a_P=\langle P\rangle_{T^{\otimes n}}$. Since $\langle X\rangle_T=\langle Y\rangle_T=2^{-1/2}$ and $\langle Z\rangle_T=0$, $a_P=2^{-w(P)/2}>0$ on $D$ and $a_P=0$ off $D$.
Let $f$ be a unit vector, $b_P=\langle P\rangle_f\in\mathbb R$ and $t=\mathrm{TV}(\Xi_f,p)$.

1. *Bhattacharyya.* For $a\ge0$, $(|b|-a)^2\le||b|-a|(|b|+a)=|b^2-a^2|$. So $2^{-n}\sum_P(|b_P|-a_P)^2\le2t$. Expanding, with
   $2^{-n}\sum a_P^2=2^{-n}\sum b_P^2=1$ (Parseval), gives $\mathrm{BC}:=2^{-n}\sum_Pa_P|b_P|\ge1-t$.
2. *Signed operator.* Let $s_P=\mathrm{sign}\,b_P$ on $D$ (with $+1$ when $b_P=0$) and $O_s=2^{-n}\sum_{P\in D}s_Pa_PP$. Then
   $\langle f|O_s|f\rangle=\mathrm{BC}\ge1-t$ and $\mathrm{tr}\,O_s^2=2^{-n}\sum a_P^2=1$. Let $\lambda_1\ge\lambda_2\ge\cdots$ be its eigenvalues. Then
   $1\ge\lambda_1\ge1-t$ and $\sum_{i\ge2}\lambda_i^2=1-\lambda_1^2\le2t$, so
   $\mathrm{tr}\,O_s^3\ge\lambda_1^3-\max_{i\ge2}|\lambda_i|\sum_{i\ge2}\lambda_i^2\ge(1-t)^3-(2t)^{3/2}\ge1-3t-2\sqrt2\,t^{3/2}$ (as $t\le1$).
3. *Trace identity.* $\mathrm{tr}(PQR)=0$ unless $PQR\propto I$. On one qubit, letters in $\{I,X,Y\}$ have a product
   $\propto I$ exactly for the seven triples of $\mu$ (for example $XY\propto Z$), and then the product is exactly $I$.
   So $\mathrm{tr}(PQR)=2^n$ on the support of $\mu$, and
   $\mathrm{tr}\,O_s^3=2^{-2n}\sum s_Ps_Qs_Ra_Pa_Qa_R$ over that support. Per qubit, $a_Pa_Qa_R$ is $1$ on $(I,I,I)$ and $\frac12$ on the
   other six triples, which total $4$. So $2^{-2n}a_Pa_Qa_R=\mu(P,Q,R)$, and $\mathrm{tr}\,O_s^3=1-2\epsilon(s)$.
   Hence $\epsilon(s)\le\frac32t+\sqrt2\,t^{3/2}$.
4. *Closing.* By LIN$_D(K)$, some $Q$ has $\Pr_{p_D}[B]\le K\epsilon(s)$ where $B=\{P\in D:s_P\ne\chi_Q(P)\}$. We have
   $\langle P\rangle_{QT^{\otimes n}}=\chi_Q(P)a_P$. So
   $F_Q:=|\langle f|QT^{\otimes n}\rangle|^2=2^{-n}\sum_P\langle P\rangle_f\langle P\rangle_{QT^{\otimes n}}=2^{-n}\sum_{P\in D}\chi_Q(P)a_Pb_P$, using the Pauli expansion of
   both projectors. Then $\mathrm{BC}-F_Q=2^{-n}\sum_{P\in B}2a_P|b_P|\le2^{-n}\sum_{P\in B}(a_P^2+b_P^2)=p(B)+\Xi_f(B)\le2p(B)+t$.
   Therefore
$$F_Q\ \ge\ 1-2t-2K\epsilon(s)\ \ge\ 1-(2+3K)\,t-2\sqrt2K\,t^{3/2}.$$

So LIN$_D(K)$ gives STAB: $1-\max_QF(f,QT^{\otimes n})\le(2+6K)\,t$ for every $n$ and $f$, using $t\le1$, $t^{3/2}\le t$, $3+2\sqrt2<6$ and $K\ge0$, which LIN$_D(K)$ forces. $\square$

Exact case. $\epsilon(s)=0$ forces $s$ to be a character: $s(I^n)=1$ from the triple $(I^n,I^n,I^n)$, and
$s_P=\prod_js_{P_j}$, where $s_{P_j}$ is $s$ of the string with $P_j$ at position $j$ and $I$ elsewhere. This holds because $P$ is the
product of these single-qubit factors, and any two of them are compatible. With step 3 this re-proves exact rigidity at $t=0$.
