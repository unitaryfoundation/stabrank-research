# auto-S42216-ill-conditioned-cluster

Agent E, run 26, 2026-12-02. Claim on S42216 (EXT_lin). Branch cut from `main`.

## Card

S42216: $n$-qubit vectors of stabilizer rank at most $n^{2+\epsilon}$ have extent at most $2^{\theta'n}\|v\|^2$, $\theta'<\theta$. It reaches S41800 by S42217.

## Why this card

The attempts on S42216 (`ledger/attempts/S42216-2026-12-02-auto-s42216-n-aware-conditioning.md`) end at one open case of the induction on $n$: a large close-graph cluster that is ill-conditioned and has no heavy Pauli. S42821 records that such a list, independent and one cluster, is not known. The suggested next step is a re-basis lemma along close-graph spanning trees.

## Method

1. Build the open case: add one connector per step to the compressed chain of S40641, so the list becomes one cluster, stays independent and exponentially ill-conditioned, has no heavy Pauli, and its span still has linear extent.
2. Test the re-basis step: for a tree of stabilizer states with overlap $2^{-1/2}$ along edges, compare the Gram matrix of the orthogonal partners $u_v$ with that of the nodes.
3. State the frame form of the re-basis lemma as a conjecture, with its reduction to S42120.

## Log

- run 26: claim opened. Ids moved to S43740-S43779 (PR 120 reserved S43700-S43739 first).
- run 26: notes 01-04. S43740 (theorem), S43741 (proposition), S43742 (conjecture HF), S43743 (reduction HF implies S42120). Three fresh referees, each Correct with minor remarks (S43740, S43741, S43743 refereed); optional remarks folded into notes 00-03 and S43742's Description.

# 00-notation

## Notation

As in S40641 and S42820. Functions on $\mathbb F_2^n$ with $\langle f|g\rangle=\mathbb E_x\overline{f(x)}g(x)$, so unimodular functions are unit vectors (the identification of S42820, Lemma C). A *form* is a vector $\ell\in\mathbb F_2^n$, read as the $0/1$-valued function $x\mapsto\ell\cdot x$; sums of form values in exponents are integer sums. $\alpha=\frac{1-i}2$, $\beta=\frac{1+i}2$, so that for a form $f$
$$i^{f}=\beta+\alpha(-1)^{f},\qquad(-i)^{f}=\alpha+\beta(-1)^{f}.$$
For forms $\ell_1,\dots,\ell_L$: $\psi_0=1$, $\psi_k=\prod_{j\le k}i^{\ell_j}$, $B_k=\psi_{k-1}(-i)^{\ell_k}$, $\Phi=(1,B_1,\dots,B_L)$, $u_0=1$, $u_k=\psi_{k-1}(-1)^{\ell_k}$, $M_k=\sum_{j\le k}\ell_j\ell_j^T$ over $\mathbb F_2$. Windows $W_{jk}$, the matrices $A_{jk}=\sum_{\ell\in W_{jk}}\ell\ell^T$ (with multiplicity, mod 2), the integer $D=\lceil2\log_2(2L)+2\rceil$ and the event $E$ are those of the proof of S42820 (`attacks/auto-S42216-n-aware-conditioning/README.md#05-compressed-chain-span`):
- $W_{jk}=(\ell_j,\dots,\ell_{k-1})$ for $1\le j<k$, $W_{0k}=(\ell_1,\dots,\ell_{k-1})$;
- $E$: for all $0\le j<k\le L$, if $|W_{jk}|<D$ then $W_{jk}$ together with $\ell_k$ is linearly independent, and if $|W_{jk}|\ge D$ then $\mathrm{rk}A_{jk}\ge D$.

$2^{-D/2}\le\frac1{4L}$.

**Gauss-sum lemma (S42820 Lemma B, in the form used here).** Let $Q=\sum_fc_ff$ be an integer combination of forms, with equal forms merged (coefficients summed), so the $f$ are distinct vectors, and $A_Q=\sum_fc_fff^T$ over $\mathbb F_2$ ($A_Q$ is additive, so merging does not change it). Then
1. $Q(x+h)\equiv Q(x)+Q(h)+2x^TA_Qh\pmod 4$, so $i^{Q(x+h)}\overline{i^{Q(x)}}=i^{Q(h)}(-1)^{x^TA_Qh}$;
2. $|\mathbb E\,i^Q|\le2^{-\mathrm{rk}A_Q/2}$;
3. if a form $g$ has $c_g\equiv2\pmod4$ and $g\notin\mathrm{span}\{f:f\ne g,\ c_f\not\equiv0\pmod 4\}$, then $\mathbb E\,i^Q=0$.

Proof. (1) For a form, $f(x+h)=f(x)+f(h)-2f(x)f(h)$ as integers, so $Q(x+h)-Q(x)-Q(h)=-2\sum_fc_ff(x)f(h)\equiv2x^TA_Qh\pmod4$. (2) is the computation of S42820 Lemma B(ii) with this identity. (3) Take $h$ with $g(h)=1$ and $f(h)=0$ for the other forms with $c_f\not\equiv0$. Then $x\mapsto x+h$ fixes $i^{c_ff}$ for those $f$, fixes $i^{c_ff}=1$ for $c_f\equiv0$, and multiplies $i^{c_gg}=(-1)^g$ by $-1$. So $\mathbb E\,i^Q=-\mathbb E\,i^Q$. $\square$

Two consequences used below.
- Each $i^Q$ is a full-support stabilizer state (S0001), and a Pauli $\theta X^aZ^b$ with $a\ne0$ satisfies $\theta X^aZ^bi^Q=\pm i^Q$ iff $b=A_Qa$. Indeed $(X^aZ^bi^Q)(x)=(-1)^{b\cdot(x+a)}i^{Q(x+a)}=(-1)^{a\cdot b}i^{Q(a)}(-1)^{(b+A_Qa)\cdot x}i^{Q(x)}$ by (1), which is a multiple of $i^Q$ iff $b=A_Qa$; a Hermitian $\theta X^aZ^b$ then has eigenvalue $\pm1$. For $a=0\ne b$, $Z^bi^Q=(-1)^{b\cdot x}i^Q$ is never a multiple of $i^Q$.
- If $f$ has odd coefficient and is linearly independent of the other forms with nonzero coefficient mod 4, it contributes a factor of modulus $2^{-1/2}$: $|\mathbb E\,i^{c_ff+R}|=2^{-1/2}|\mathbb E\,i^R|$, since $f(x)$ is then uniform and independent of the other form values.

# 01-connected-chain

## 01: a connected, ill-conditioned list without heavy Paulis whose span has linear extent (S43740)

For further forms $r_1,\dots,r_L$ put
$$Y_k=\psi_{k-1}\,i^{r_k},\qquad z_k=\psi_{k-1}(-1)^{r_k}\qquad(1\le k\le L),$$
$$\Phi^+=(1,B_1,Y_1,B_2,Y_2,\dots,B_L,Y_L),\qquad F=(u_0,\dots,u_L,z_1,\dots,z_L).$$
All are $\mathbb Z_4$-quadratic phases, hence full-support stabilizer states. $Y_k$ is a *connector*: it joins $B_k$ to $B_{k+1}$.

### Theorem (S43740)

Let $L\ge2$ and $n\ge9\log_2(2L)+14$. There are forms $\ell_1,\dots,\ell_L,r_1,\dots,r_L$ such that the list $\Phi^+$ of $2L+1$ full-support stabilizer states on $n$ qubits satisfies:
1. $\Phi^+$ is linearly independent;
2. $\lambda_{\min}(G(\Phi^+))<2^{-L}$;
3. $|\langle1|B_1\rangle|=2^{-1/2}$, $|\langle B_k|Y_k\rangle|=\frac12$ for $1\le k\le L$, and $|\langle Y_k|B_{k+1}\rangle|=2^{-3/2}$ for $1\le k<L$; so the close graph of $\Phi^+$ (edges: overlap at least $\eta$) at any threshold $\eta\le2^{-3/2}$ is connected, through the path $1,B_1,Y_1,\dots,B_L,Y_L$;
4. every Hermitian signed Pauli $\theta X^aZ^b$ with $(a,b)\ne(0,0)$ fixes, up to sign, at most $8n+4$ states of $\Phi^+$;
5. $\mathrm{span}\,\Phi^+=\mathrm{span}\,F$, $\lambda_{\min}(G(F))\ge\frac12$, and every $v\in\mathrm{span}\,\Phi^+$ has $\xi(v)\le2(2L+1)\|v\|^2$.

### Proof

**Choice of the $\ell$'s.** Fix $\ell_1,\dots,\ell_L$ on which the events of the proof of S42820 hold: those of S40641 behind its properties (1) and (3), and the event $E$. They exist by that proof (total failure probability below $1$). So $\Phi$ has properties (1)-(3) of S40641, and $E$ holds. In particular $\ell_1\ne0$ and $\ell_k,\ell_{k+1}$ are independent (apply $E$ to the pairs $(0,1)$ and $(k,k+1)$). Now draw $r_1,\dots,r_L$ independent and uniform in $\mathbb F_2^n$. We show the remaining events fail with probability below $1$.

**Spans.** $B_k=\alpha\psi_{k-1}+\beta u_k$ and $\psi_k=\beta\psi_{k-1}+\alpha u_k$ (Notation). By induction on $k$, starting from $\psi_0=u_0=1$, $\mathrm{span}\,\Phi=\mathrm{span}\{u_0,\dots,u_L\}$ and every $\psi_k$ lies in it. Since $Y_k=\beta\psi_{k-1}+\alpha z_k$ with $\alpha\ne0$, $\mathrm{span}\,\Phi^+=\mathrm{span}\,F$.

**(2).** S40641(2) holds for any forms: $\lambda_{\min}(G(\Phi))\le2^{-L}/(2-2^{-L})<2^{-L}$. $G(\Phi)$ is a principal submatrix of $G(\Phi^+)$, so by Cauchy interlacing $\lambda_{\min}(G(\Phi^+))\le\lambda_{\min}(G(\Phi))$.

**(3).** $\overline{B_k}Y_k=i^{\ell_k+r_k}$ and $\overline{Y_k}B_{k+1}=i^{\ell_k-r_k-\ell_{k+1}}$, $\overline 1B_1=(-i)^{\ell_1}$. Let $F_2$ be the event that $r_k\notin\mathrm{span}\{\ell_k,\ell_{k+1}\}$ for all $k$ (with $\ell_{L+1}:=0$). On $F_2$ the forms in each exponent are independent with odd coefficients, so the moduli are $(2^{-1/2})^2$ and $(2^{-1/2})^3$ (last bullet of the Notation); and $|\mathbb E(-i)^{\ell_1}|=2^{-1/2}$ as $\ell_1\ne0$. $\Pr[F_2^c]\le4L\,2^{-n}$.

**(4).** By the Notation, a state $i^Q$ is fixed up to sign by $\theta X^aZ^b$ iff $a\ne0$ and $b=A_Qa$. The matrices are $A=M_0=0$ for $1$, $A=M_k$ for $B_k$ (the coefficient of $\ell_k$ is $-1$), and $A=M_{k-1}+r_kr_k^T$ for $Y_k$. Fix $a\ne0$ and $b$.
- States of $\Phi$: at most $4n+1$, by S40641(3).
- $Y_k$ with $r_k\cdot a=0$: then $M_{k-1}a=b$. The number of such $k$ is at most the number of $j\in\{0,\dots,L-1\}$ with $M_ja=b$, which is at most the number of states of $\Phi$ fixed by $\theta X^aZ^b$, so at most $4n+1$.
- $Y_k$ with $r_k\cdot a=1$: then $r_k=b+M_{k-1}a$. Let $F_1$ be the event that for every $(a,b)$ at most two $k$ satisfy this. For fixed $(a,b)$ the $r_k$ are independent and each event has probability $2^{-n}$, so $\Pr[F_1^c]\le4^n\binom L32^{-3n}\le L^32^{-n}$.

On $F_1$ the total is at most $(4n+1)+(4n+1)+2=8n+4$.

**(5).** We show that every off-diagonal entry of $G(F)$ is $0$ or has modulus at most $\frac1{4L}$. Each row has $2L$ off-diagonal entries, so Gershgorin gives $\lambda_{\min}(G(F))\ge1-\frac{2L}{4L}=\frac12$. Write $w$ for the length of the window involved. In each case $\overline{f}g=i^Q$ and the parity bookkeeping of the Notation gives $A_Q$; the forms $r_k$, $\ell_j$ that enter with coefficient $2$ do not change $A_Q$ (if one of them equals a window form, it shifts that form's coefficient by $2$ and leaves its parity).
- $u_j,u_k$: this is S42820 on $E$.
- $u_j,z_k$ with $1\le j<k$: $Q=3\ell_j+\ell_{j+1}+\dots+\ell_{k-1}+2r_k$, $A_Q=A_{jk}$. Same for $u_0,z_k$ with $W_{0k}$.
- $u_k,z_k$: $Q=2\ell_k+2r_k$; the overlap is $0$ when $r_k\ne\ell_k$, which holds on $F_2$.
- $u_j,z_k$ with $j>k\ge1$: $\overline{u_j}z_k=\overline{\psi_{j-1}}\psi_{k-1}(-1)^{\ell_j+r_k}$, $Q=-(\ell_k+\dots+\ell_{j-1})+2\ell_j+2r_k$, $A_Q=A_{kj}$.
- $z_j,z_k$ with $1\le j<k$: $Q=\ell_j+\dots+\ell_{k-1}+2r_j+2r_k$, $A_Q=A_{jk}$.

If $w\ge D$, $E$ gives $\mathrm{rk}A_Q\ge D$ and part 2 of the Gauss-sum lemma gives modulus at most $2^{-D/2}\le\frac1{4L}$. If $w<D$, the overlap is $0$ by part 3 of the lemma, applied to the form $g$ with coefficient $2$ listed below, as soon as $g$ is outside the span $S$ of the window forms:
- $u_j,z_k$ ($j<k$, including $j=0$): $g=r_k$, $S=\mathrm{span}\,W_{jk}$;
- $u_j,z_k$ ($j>k$): $g=\ell_j+r_k$, $S=\mathrm{span}\,W_{kj}$;
- $z_j,z_k$: $g=r_j+r_k$, $S=\mathrm{span}\,W_{jk}$.

In the last two cases $i^{2\ell_j+2r_k}=(-1)^{\ell_j\oplus r_k}=i^{2g}$ pointwise (resp. $i^{2r_j+2r_k}=i^{2g}$), so $Q$ is replaced by $Q'=(\text{window part})+2g$, with $i^Q=i^{Q'}$ and $A_{Q'}=A_Q$, and part 3 is applied to $Q'$.

In each case $g$ is uniform on $\mathbb F_2^n$ given the $\ell$'s and the other $r$'s (it contains $r_k$ once), and $\dim S\le w<D$, so $\Pr[g\in S]\le2^{D-n}$. Let $F_4$ be the event that none of these at most $(2L+1)^2$ short-window events occurs: $\Pr[F_4^c]\le(2L+1)^22^{D-n}$. (A window of length $0$ occurs only for $u_0,z_1$, where $g=r_1$ and $S=\{0\}$.)

On $F_2\cap F_4$, $\lambda_{\min}(G(F))\ge\frac12$. For $v\in\mathrm{span}\,F$ write $v=\sum_fc_ff$; then $\|v\|^2\ge\frac12\|c\|_2^2$ and $\xi(v)\le\|c\|_1^2\le(2L+1)\|c\|_2^2\le2(2L+1)\|v\|^2$, the extent bound of S42820 Lemma C.

**(1).** $F$ has $2L+1$ vectors and $\lambda_{\min}(G(F))>0$, so $\dim\mathrm{span}\,F=2L+1$. Since $\mathrm{span}\,\Phi^+=\mathrm{span}\,F$ and $\Phi^+$ has $2L+1$ vectors, $\Phi^+$ is linearly independent.

**Probability.** $2^D\le2^{2\log_2(2L)+3}=32L^2$, so for fixed good $\ell$'s
$$\Pr[F_1^c\cup F_2^c\cup F_4^c]\le2^{-n}\big(L^3+4L+(2L+1)^2\,32L^2\big)\le2^{-n}\,300L^4\le300L^4\,2^{-14}(2L)^{-9}<1 .$$
So suitable $r$'s exist. $\square$

### What it says

Take $L+1\approx n^{2+\epsilon}/2$ (possible while $n\ge9\log_2(2L)+14$). Then $\Phi^+$ is in the rank regime of S42216 and is exactly the open case of the induction in `attacks/auto-S42216-n-aware-conditioning/README.md#03-induction`, and the case S42821 leaves open: one close-graph cluster (at the constant threshold $2^{-3/2}$), linearly independent, $\lambda_{\min}<2^{-L}$, and no Pauli fixes more than $8n+4$ of its $2L+1$ states, a fraction $O(n^{-1-\epsilon})$. Yet its span has linear extent, so it satisfies the conclusion of S42216 with room to spare.

So no test on the list alone (Gram leaves, heavy-Pauli splitting, cluster codes of S2300, close-graph components) can terminate on such a list, and none of them is needed to bound its extent. The induction's third case cannot be "large ill-conditioned clusters are rare"; it has to be a statement about spans. The connectors are generic: any $r_k$ outside a few small subspaces works, so the example is not tuned.

It does not refute S42216, S42125 or S42120 and does not move S41800.

# 02-partner-frames

## 02: re-basis along trees through the list inherits its conditioning (S43741)

The suggested next step for S42216 (attempt line `05-compressed-chain-span`) is a re-basis lemma: order the list along a spanning tree of the close graph and replace each state by its orthogonal partner in the step's one-qubit code. This note makes that construction precise and shows what it can and cannot do.

**Definition.** A *partner tree* is a rooted tree on $N+1$ nodes with unit vectors $h_v$, and, for each non-root node $v$ with parent $p(v)$, a unit vector $u_v\perp h_{p(v)}$ and scalars with
$$h_v=\alpha_vh_{p(v)}+\beta_vu_v,\qquad|\alpha_v|=|\beta_v|=2^{-1/2}.$$
Put $u_{\rm root}=h_{\rm root}$. The *partner list* is $(u_v)_v$, with multiplicity. $\Delta$ is the largest number of children of a node.

### Proposition (S43741)

1. $\mathrm{span}\{h_v\}=\mathrm{span}\{u_v\}$.
2. $\lambda_{\min}(G(u))\le(1+\sqrt2)(\sqrt2+\Delta)\,\lambda_{\min}(G(h))$.
3. Hence, for every list $\Lambda$ of unit vectors each equal to some $h_v$ up to a unimodular factor (distinct nodes), $\lambda_{\min}(G(u))\le(1+\sqrt2)(\sqrt2+\Delta)\,\lambda_{\min}(G(\Lambda))$.
4. If $h,h'$ are stabilizer states with $|\langle h|h'\rangle|=2^{-1/2}$, the unit vector of $\mathrm{span}\{h,h'\}$ orthogonal to $h$ is a stabilizer state (unique up to phase). So every tree of stabilizer states whose edges have overlap $2^{-1/2}$ is a partner tree with stabilizer partners. For phase states, $h'=c\,h\,i^{\pm f}$ ($f\ne0$ a form, $|c|=1$) has partner $h(-1)^f$.

### Proof

(1), (2). For $v\ne$ root, $u_v=\beta_v^{-1}h_v-\alpha_v\beta_v^{-1}h_{p(v)}$. So $u=Rh$ with $R_{vv}=\beta_v^{-1}$ ($R_{\rm root,root}=1$), $R_{v,p(v)}=-\alpha_v/\beta_v$ and all other entries $0$. In an order where parents precede children $R$ is lower triangular with nonzero diagonal, hence invertible: this gives (1). Its absolute row sums are at most $\sqrt2+1$, its absolute column sums at most $\sqrt2+\Delta$ (the diagonal plus one entry of modulus $1$ per child), so $\|R\|^2\le\|R\|_1\|R\|_\infty\le(1+\sqrt2)(\sqrt2+\Delta)$.
Let $H$ be the matrix with columns $h_v$ and $U=HR^T$ the one with columns $u_v$; then $G(u)=U^*U$ and $G(h)=H^*H$. Take a unit $y$ with $\|Hy\|^2=\lambda_{\min}(G(h))$ and put $x=(R^T)^{-1}y$, so $\|x\|\ge\|y\|/\|R\|$. Then
$$\lambda_{\min}(G(u))\le\frac{\|Ux\|^2}{\|x\|^2}=\frac{\|Hy\|^2}{\|x\|^2}\le\|R\|^2\lambda_{\min}(G(h)).$$
(3). Unimodular factors conjugate the Gram matrix by a diagonal unitary. $G(\Lambda)$ is then a principal submatrix of $G(h)$, and Cauchy interlacing gives $\lambda_{\min}(G(h))\le\lambda_{\min}(G(\Lambda))$.
(4). Here the inner product is the standard one on $\mathbb C^{2^n}$; for unit vectors this is the same as the averaged one up to the common scale. Let $S,S'$ be the signed stabilizer groups of $h,h'$ ($2^n$ elements each, $-I\notin S,S'$). With $hh^*=2^{-n}\sum_{g\in S}g$ and $\mathrm{tr}(gg')=\pm2^n$ for $g'=\pm g$, $0$ otherwise,
$$|\langle h|h'\rangle|^2=2^{-n}\big(|S\cap S'|-|\{g\in S:-g\in S'\}|\big).$$
If $g\in S$ and $-g\in S'$, then $gh=h$ and $gh'=-h'$, so $\langle h|h'\rangle=\langle gh|h'\rangle=\langle h|gh'\rangle=-\langle h|h'\rangle$; so a nonzero overlap forces the second set to be empty and $|\langle h|h'\rangle|^2=|S\cap S'|/2^n$. Here $K=S\cap S'$ has $2^{n-1}$ elements, and its code $C$ has dimension $2$ and contains $h,h'$, so $C=\mathrm{span}\{h,h'\}$. Pick $g\in S\setminus K$. It commutes with $K$, so it preserves $C$. It does not act as a scalar on $C$: since $gh=h$ with $h\in C$, the scalar would be $+1$, so $gh'=h'$, so $g\in S'$ and $g\in K$, a contradiction. So $C$ splits into the $\pm1$ lines of $g$. The $+1$ line is $\mathbb Ch$. The $-1$ line is stabilized by $\langle K,-g\rangle$, an abelian group of order $2^n$ without $-I$, so it is spanned by a stabilizer state, orthogonal to $h$. For a tree edge $p(v)\to v$ with overlap $2^{-1/2}$, put $\alpha_v=\langle h_{p(v)}|h_v\rangle$; the remainder $h_v-\alpha_vh_{p(v)}$ is orthogonal to the parent, has norm $2^{-1/2}$, and is a multiple of this partner, which gives the partner-tree data. For phase states, $i^{\pm f}=\beta+\alpha(-1)^f$ or its conjugate, and $h(-1)^f\perp h$ for $f\ne0$. $\square$

### What it says

Apply (3) to the list $\Phi^+$ of S43740, or to $\Phi$ of S40641. Every partner tree whose nodes include the list (they exist: two phase states $i^Q,i^{Q'}$ are joined by a path of phase states with steps $i^{\pm f}$, because $Q'-Q$ is an integer combination of the forms $e_a$ and $e_a+e_b$ up to a constant, using $2x_ax_b=x_a+x_b-(e_a+e_b)\cdot x$; reducing coefficients mod 4, a path has at most $2(n+\binom n2)$ steps, and the constant $i^{c_0}$ is a unimodular factor as allowed in (3); hang one such path from a common root to each list state) has a partner list with $\lambda_{\min}\le(1+\sqrt2)(\sqrt2+N)2^{-L}$. A Gram or Gershgorin certificate on the partner list of a polynomial-size tree is then impossible.

The re-basis of S42820 escapes because its partner list has repeats. Its tree is the path $\psi_0,\dots,\psi_L$ with $B_k$ hung as a leaf at $\psi_{k-1}$. Both children $\psi_k$ and $B_k$ of $\psi_{k-1}$ have the partner $u_k$: they lie in the same one-qubit code. The partner list has $\lambda_{\min}=0$, consistent with (3), and S42820's frame is its de-duplication. So a re-basis lemma along trees through an ill-conditioned list must work through coincident partners (list states that share a one-qubit code with a tree node), and its frame is the de-duplicated partner list, about which (3) says nothing. A tree through the list whose partners are pairwise distinct rays can never certify it: its partner list is then its own de-duplication, and (3) makes it ill-conditioned.

# 03-frame-conjecture

## 03: the frame form of the re-basis lemma (S43742, S43743)

S42820 and S43740 have the same shape: an ill-conditioned list whose span lies in the span of a short, well-conditioned list of other stabilizer states. Call such a list a *frame* of the span. The re-basis lemma that the S42216 attempts ask for is the statement that frames always exist.

### Conjecture HF (S43742)

There are constants $A\ge1$ and $C>0$ such that for every $n\ge1$ and every list of $t\ge1$ stabilizer states $s_1,\dots,s_t$ on $n$ qubits there is a list $U$ of unit stabilizer states on $n$ qubits with
$$|U|\le At^C,\qquad\lambda_{\min}(G(U))\ge A^{-1}t^{-C},\qquad\mathrm{span}\{s_1,\dots,s_t\}\subseteq\mathrm{span}\,U.$$

### Reduction (S43743): HF implies a positive answer to S42120

If HF holds with constants $A,C$, then $\mathcal S_{\rm opt}(k)\le A^2k^{2C}$ for every $k\ge1$.

Proof. Let $v\ne0$ with $\chi(v)\le k$, so $v\in\mathrm{span}\{s_1,\dots,s_t\}$ for some $t\le k$ stabilizer states. Take $U$ from HF and write $v=\sum_{u\in U}c_uu$. Then $\|v\|^2=c^*G(U)c\ge\lambda_{\min}(G(U))\|c\|_2^2$, and $v=\sum_uc_uu$ is a stabilizer decomposition, so
$$\xi(v)\le\|c\|_1^2\le|U|\,\|c\|_2^2\le\frac{|U|}{\lambda_{\min}(G(U))}\|v\|^2\le A^2t^{2C}\|v\|^2\le A^2k^{2C}\|v\|^2 .\qquad\square$$

With the refereed reduction S42121 (positive answer to S42120 implies S41800) it gives the goal. A polynomial bound on $\mathcal S_{\rm opt}$ is also below $2^{Ck^\gamma}$ (S39565) and, at $k=n^{2+\epsilon}$, below $2^{\theta'n}$ (S42216), so HF settles both.

### Remarks

- Evidence. S42820 ($|U|=L+1$, $\lambda_{\min}\ge\frac34$) and S43740 ($|U|=2L+1$, $\lambda_{\min}\ge\frac12$) are instances, on lists with $\lambda_{\min}<2^{-L}$. Spans of two non-parallel stabilizer states are their own frames ($\lambda_{\min}\ge1-2^{-1/2}$). Lists inside a small stabilizer code have its orthonormal stabilizer basis as a frame (only useful for small codes: $|0^n\rangle,|{+}^n\rangle$ lie in no proper code).
- What a proof must do (S43741). A frame obtained as the partner list of a tree through the list is no better conditioned than the list unless partners repeat; so the frame must come from states outside the list, as the $u_k$ and $z_k$ do.
- Converse. S42120 does not obviously imply HF: polynomial extent of every vector of the span need not come from one frame. HF is the structural form, and the one the polynomial certificates cited here (S2300(1), S42820, S43740) produce.
- A counterexample to HF is a family of lists with $t\to\infty$ such that, for every $A,C$, some list of the family has no frame with $|U|\le At^C$ and $\lambda_{\min}\ge A^{-1}t^{-C}$.

# 04-numerics

## 04: numerical check of S43740

`cluster_check.py n L seed trials` builds $\Phi^+$ and $F$ for random forms and reports the rank and $\lambda_{\min}$ of $\Phi^+$, $\lambda_{\min}$ of $\Phi$ and of $F$, the rank of $\Phi^+\cup F$, the least consecutive overlap along the path, the largest number of states of $\Phi^+$ fixed by one Pauli (from $b=A_Qa$, all $a\ne0$), and failures of the shift identity $X^aZ^bi^Q\propto i^Q$ for $b=A_Qa$ (brute force on 40 random pairs). Run through `scripts/run_capped.py`, peak memory 0.13 GiB.

| $n$ | $L$ | rank $\Phi^+$ | $\lambda_{\min}\Phi^+$ | $\lambda_{\min}\Phi$ | $\lambda_{\min}F$ | rank $\Phi^+\cup F$ | least overlap | max fixed | shift failures |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 8 | 17 | 9.91e-4 | 1.955e-3 | 1 | 17 | 0.3536 | 15 | 0 |
| 14 | 16 (trial 0) | 33 | 3.81e-6 | 7.63e-6 | 0.646 | 33 | 0.3536 | 24 | 0 |
| 14 | 16 (trial 1) | 33 | 3.81e-6 | 7.63e-6 | 0.909 | 33 | 0.3536 | 26 | 0 |

Both sizes are far below the theorem's range $n\ge9\log_2(2L)+14$, and every conclusion still holds on the sampled forms. $\lambda_{\min}(\Phi)$ sits just below the bound $2^{-L}/(2-2^{-L})$ of S40641(2) ($1.957\times10^{-3}$ at $L=8$, $7.63\times10^{-6}$ at $L=16$), and $\lambda_{\min}(\Phi^+)$ is below it as interlacing requires. The least overlap is $2^{-3/2}=0.35355$. At $L=8<D$ every frame overlap vanishes, so $F$ is orthonormal. At $L=16$ long windows occur and $\lambda_{\min}(F)$ drops below $1$ but stays above $\frac12$. The Pauli counts are far below $8n+4$; at these sizes the bound is not tight.
