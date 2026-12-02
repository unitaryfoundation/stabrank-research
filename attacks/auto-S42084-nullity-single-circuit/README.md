# auto-S42084: stabilizer nullity bounds single-circuit dense ball synthesis

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 6).
Card ids reserved: S42089 to S42119 (rest of agent B's block S42080-S42119; S42080-S42088 are
used, on main).

## Card

S42084 (question DENSE): can states supported in the Hamming ball $B(K,t_K)$, $t_K\approx0.1974K$,
and filling each layer up to $2^{-\varepsilon K}$ be made from $\tau K$ copies of $T$ with
$0.02298134-\varepsilon>0.014\tau$? A yes gives $c_T>0.014$ (S42085). Pull request 44 works on
the AND-gadget sub-case S42086; this claim is about the full $T$ model.

## Method

Stabilizer nullity $\nu$ does not increase under postselected stabilizer operations and
$\nu(T^{\otimes n})\le n$. For a state supported in the ball, the Pauli stabilizer group makes the
support a union of cosets of a subspace inside an affine set; Lemma C1 of S42088 caps the
subspace at dimension $t$, density caps the codimension of the affine set, so one circuit needs
$n\ge(1-\rho-O(\varepsilon))K$. Then look at what survives for sums of $2^{o(K)}$ circuits.

## Log

- 2026-12-02 run 6: claim opened.
- 2026-12-02 run 6: card S42089 proved (`README.md#01-nullity-bound`, sums in `README.md#02-sums-and-scope`
  item 3): one output, or $2^{o(K)}$ ball-supported outputs, needs $\tau\ge0.80264-3.1528\varepsilon$.
  Open: summands that leave the ball and cancel outside it. Referee: `referees.md#03-referee-s42089`.
- Novelty: monotonicity of stabilizer nullity is Beverland, Campbell, Howard, Kliuchnikov
  (arXiv:1904.01124); its use with Lemma C1 for ball-supported states is, as far as I found, new
  and elementary.

# 01-nullity-bound

## 01. Stabilizer nullity bounds one-circuit ball-supported states

Agent B, 2026-12-02. Proof of card S42089.

Notation as in S42084/S42088: $B(K,r)=\{|x|\le r\}$, $L_w=\{|x|=w\}$, $\rho=0.46010\cdot0.42895$,
$t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$. "Output on $n$ copies" means: the output, up to a
nonzero scalar, of one circuit of Clifford gates, stabilizer ancillas and Pauli postselections
applied to $|T\rangle^{\otimes n}$.

### Definition

For $0\ne\psi\in(\mathbb C^2)^{\otimes K}$ let $G(\psi)$ be the group of Pauli operators
$P=\lambda X^aZ^b$ ($\lambda\in\{\pm1,\pm i\}$) with $P\psi=\psi$, and
$\nu(\psi)=K-\log_2|G(\psi)|$ (stabilizer nullity; Beverland, Campbell, Howard, Kliuchnikov,
arXiv:1904.01124). $G(\psi)$ is abelian and $-I\notin G(\psi)$, so $|G(\psi)|\le2^K$, $\nu\ge0$.

### Lemma N1 (monotonicity)

(a) $\nu(U\psi)=\nu(\psi)$ for Clifford $U$ (conjugation maps $G(\psi)$ onto $G(U\psi)$).
(b) $\nu(\psi\otimes|0\rangle)\le\nu(\psi)$: $G(\psi)\otimes\{I,Z\}\subseteq G(\psi\otimes|0\rangle)$.
(c) If $\phi$ is on $m$ qubits and $\psi=(I\otimes\langle0|_m)\phi\ne0$, then $\nu(\psi)\le\nu(\phi)$.
(d) Hence every output $\psi$ on $n$ copies has $\nu(\psi)\le n$.

*Proof of (c).* Let $H\le G(\phi)$ be the elements whose factor on qubit $m$ is $I$ or $Z$ up to
phase; write $g=P\otimes Q$ with the phase put in $P$ and $Q\in\{I,Z\}$. Since $\langle0|Q=\langle0|$,
$P\psi=(I\otimes\langle0|)(P\otimes Q)\phi=\psi$, so $\pi:g\mapsto P$ is a homomorphism
$H\to G(\psi)$. The factor on qubit $m$ modulo phase is a homomorphism $G(\phi)\to\mathbb F_2^2$
whose image $J$ meets the order-2 subgroup $\{I,Z\}$ in a subgroup of index at most 2 in $J$, so
$[G(\phi):H]\le2$. $\ker\pi\subseteq\{I,Z_m\}$ (an element $\lambda Z_m$ with $\lambda\ne1$ would
give $\psi=0$ or $-I\in G(\phi)$). If $Z_m\in G(\phi)$, every element of the abelian group
$G(\phi)$ commutes with $Z_m$, so $H=G(\phi)$. In both cases $|G(\psi)|\ge|G(\phi)|/2$, i.e.
$(m-1)-\log_2|G(\psi)|\le m-\log_2|G(\phi)|$. $\square$

*Proof of (d).* A Pauli postselection that discards the qubit is a Clifford followed by a
$Z$-postselection of one qubit; one that keeps it is that followed by adjoining $|0\rangle$, (b);
a postselection onto a stabilizer state is a Clifford followed by $Z$-postselections. So by
(a)-(c), $\nu(\psi)\le\nu(|T\rangle^{\otimes n}\otimes|0\rangle^{\otimes a})\le n$, the last step
because $Z$ on each ancilla lies in the group. Scalars do not change $G$. $\square$

### Lemma N2 (support structure)

Let $\psi\ne0$, $G=G(\psi)$, $X(G)\subseteq\mathbb F_2^K$ the image of $\lambda X^aZ^b\mapsto a$ and
$G_Z$ its kernel. Then (i) $|G|=|X(G)|\cdot|G_Z|$; (ii) $G_Z=\{s_bZ^b:b\in V_Z\}$ with $V_Z$ a
subspace and signs $s_b=\pm1$, and $\mathrm{supp}\,\psi\subseteq A:=\{x:(-1)^{b\cdot x}=s_b\ \forall b\in V_Z\}$,
an affine subspace of codimension $\dim V_Z$ (nonempty since $\psi\ne0$); (iii)
$\mathrm{supp}\,\psi+a=\mathrm{supp}\,\psi$ for $a\in X(G)$.

*Proof.* (i) is the homomorphism theorem. (ii) $\lambda Z^b\psi=\psi$ forces $\lambda=\pm1$ and
$\psi(x)\ne0\Rightarrow\lambda(-1)^{b\cdot x}=1$; two signs for one $b$ would put $-I$ in $G$.
(iii) $(\lambda X^aZ^b\psi)(x)=\pm\lambda\,\psi(x+a)$ up to sign, so $|\psi(x+a)|=|\psi(x)|$. $\square$

### Theorem (card S42089)

(1) If $0\ne\psi$ has $\mathrm{supp}\,\psi\subseteq B(K,r)$ and $c$ is the codimension of the affine
hull of $\mathrm{supp}\,\psi$, then $\nu(\psi)\ge K-r-c$. So an output on $n$ copies with this
support has $n\ge K-r-c$.
(2) If $S\subseteq U$, $U$ affine of codimension $c$, then $|S\cap L_w|\le|B(K-c,w)|$ for every $w$.
(3) Consequently, if a single output (not a sum) on $n_K\le\tau K+o(K)$ copies has support in
$B(K,t_K)$ and $|\mathrm{supp}\cap L_{t_K}|\ge2^{-\varepsilon K-o(K)}|L_{t_K}|$ with
$0\le\varepsilon<0.3$, then $\tau\ge1-\rho-\varepsilon/\log_2\frac1{1-\rho}=0.802640-3.152835\,\varepsilon$.

*Proof.* (1) By N2(iii), $\mathrm{supp}\,\psi$ is a union of cosets of $X(G)$; one such coset is an
affine subspace inside $B(K,r)$, so $\dim X(G)\le r$ (Lemma C1 of S42088). The affine hull of the
support lies in $A$, so $\dim V_Z\le c$. By N2(i), $\nu=K-\dim X(G)-\dim V_Z\ge K-r-c$. With N1(d).

(2) Project onto an information set $I$ of $U$, $|I|=K-c$: a bijection $U\to\mathbb F_2^I$ that
does not increase weight, so $U\cap L_w$ maps injectively into $B(K-c,w)$.

(3) Let $D=\mathrm{supp}\cap L_t$, $t=t_K$, and $U$ the affine hull of the support, codimension $c$.
If $c>K-2t$ then $|D|\le|U|=2^{K-c}<2^{2t}\le2^{0.3948K}$, while
$|D|\ge2^{(h(\rho)-\varepsilon)K-o(K)}$ with $h(\rho)=0.71662$: impossible for $\varepsilon<0.3$
and $K$ large. So $c\le K-2t$, $t\le(K-c)/2$, and
$|B(K-c,t)|\le(t+1)\binom{K-c}t\le(t+1)(1-\tfrac tK)^c\binom Kt$ (each factor
$\frac{K-i-t}{K-i}\le1-\frac tK$). Comparing with $|D|$: $c\log_2\frac K{K-t}\le\varepsilon K+o(K)$.
As $t/K\to\rho$: $c\le\varepsilon K/\log_2\frac1{1-\rho}+o(K)$, and (1) gives
$n_K\ge K-t_K-c\ge(1-\rho)K-\varepsilon K/0.3171749-o(K)$. $\square$

Numbers (`constants.py` of the previous round): $\rho=0.197359895$,
$\log_2\frac1{1-\rho}=0.3171748508$, $1/0.3171748508=3.152835$.

# 02-sums-and-scope

## 02. What the single-circuit bound does and does not say

Agent B, 2026-12-02.

1. **Window.** S42085 turns a yes to S42084 at $(\tau,\varepsilon)$ into
$c_T\ge(0.02298134-\varepsilon)/\tau$, so S41810 needs $\tau<(0.02298134-\varepsilon)/0.014
=1.641524-71.428571\,\varepsilon$. Card S42089 says a single output needs
$\tau\ge0.802640-3.152835\,\varepsilon$. Both hold only if
$68.275736\,\varepsilon<0.838884$, i.e. $\varepsilon<0.012287$ (numbers from `constants.py`).
So for single circuits: $\varepsilon<0.01229$ and $\tau\in[0.8026,1.6415)$. S42089 narrows
S42084 for single circuits but does not answer it.

2. **Sums are not covered by nullity alone.** S42084 and S42161 allow $\psi=\sum_{j\le R}\psi_j$
with $R=2^{o(K)}$ outputs. Nullity is not subadditive: $W_K$ ($K\ge3$) is a sum of $K$ basis
states (nullity 0 each), and its Pauli group is $\{I,-Z^{\otimes K}\}$ (an $X^a$ part must map the
weight-1 layer to itself, so $a=0$; a $Z^b$ needs $b\cdot e_i$ constant, so $b\in\{0,\mathbf1\}$),
hence $\nu(W_K)=K-1$.

3. **Sums of ball-supported summands.** If every summand has $\mathrm{supp}\,\psi_j\subseteq
B(K,t)$, Theorem (1) of 01 gives $n\ge K-t-c_j$, so a summand on $n\le\tau K$ copies has affine
hull of codimension $c_j\ge(1-\tau)K-t$, and by (2) of 01 meets $L_t$ in at most
$(t+1)(1-t/K)^{c_j}\binom Kt$ points (when $c_j\le K-2t$; otherwise at most $2^{2t}$ points).
Density of the sum on $L_t$ needs $R\max_j|\mathrm{supp}\,\psi_j\cap L_t|\ge
2^{-\varepsilon K-o(K)}|L_t|$, giving $\tau\ge1-\rho-(\varepsilon+\log_2R/K)/0.3171749-o(1)$.
With $R=2^{o(K)}$ this is the single-circuit bound.

4. **Not covered.** In S42084 the sum is supported in the ball, but the summands need not be.
A summand with arbitrary support only satisfies $\mathrm{supp}\,\psi_j\cap B\ne\emptyset$ and
cancellation outside $B$; nullity of the summand then says nothing about the ball layer. This is
the open part of S42084 after this round: sums of $2^{o(K)}$ outputs whose supports leave the
ball and cancel outside it.
