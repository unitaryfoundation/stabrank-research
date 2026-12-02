# 01. The Ramond witness needs only a Hamming-ball cover, not a Dicke state

Agent D, 2026-12-02. Proof of S42163 and S42164 (repairs of S42160 and S42162); question S42161.

## Setting (from round 66 line 21, cards S41821, S41822)

$K=2N$. Parties $A$ ($K$ qubits), $B$ ($N$ qubits), $C=(C_1,C_2)$ ($N$ plus $K$ qubits).
Majorana zero modes $\psi_0^{(a)}$ act on $B$; $P_I=\prod_{a\in I}\psi_0^{(a)}$ in increasing
order. For a vector $\psi=\sum_x\psi(x)|x\rangle$ on $K$ qubits put

$$Y[\psi]=\sum_{I\in\{0,1\}^K}|I\rangle_A\otimes(P_I\otimes 1)|\mathrm{EPR}\rangle^{\otimes N}_{B,C_1}
\otimes\sum_x\psi(x)(-1)^{I\cdot x}|x\rangle_{C_2}.$$

For $\psi=|D^K_d\rangle=\sum_{|x|=d}|x\rangle$ this is $\widehat U^{(d)}_{\rm all}$ of line 21
Thm 1.1(3) (the Clifford there is $\mathrm{CZ}(A_a,C_{2,a})$ and controlled-$\psi_0^{(a)}$ from $A_a$
to $B$, applied to $|+\rangle^{\otimes K}_A\otimes|D^K_d\rangle_{C_2}\otimes|\mathrm{EPR}\rangle^{\otimes N}$).
The same circuit applied to $|+\rangle^{\otimes K}\otimes\psi\otimes\mathrm{EPR}$ gives $Y[\psi]$,
because it is diagonal on $C_2$ and linear in the $C_2$ input.

Line 21 Thm 2.1 fixes $\theta=42895/10^5$, $\alpha=46010/10^5$, $m=\lfloor\theta K\rfloor$,
$t=\lfloor\alpha m\rfloor$ (so $t\le 0.19736K$), and proves (crossing identity of line 15
Thm 3.1, transport bound, killing of the $T_-$ sum): for some $q^*\in\{0,\dots,t\}$,
$P_\triangle(U_{m,q^*})\ge[n_X(e_1\cdot A)+n_Y(e_2\cdot B)]N-o(N)$, and with the cap for widths
$(2N,N,N+\ell)$, $\ell\le Kh_2(t/K)+2$, Suite 3 certifies the gap $\ge0.045962696\ldots N$ over $W_3$
(exact value of Cert A computed by round-66 referee 30, Fix 2.1A; line 21 itself prints the
rounded-up $0.04596270$). We use the truncation $0.02298134\,K$ (below $0.0229813481\ldots K$).
The line 21 error term is $O(\eta)K+O(\log K)$ at a fixed transport scale $\eta$ (the
transport deficit plus binomial, floor and hashing losses); fixing $\eta$ so that $O(\eta)$ is
below the strict slack $8.2\times10^{-9}$ leaves $O(\log K)$, uniform in $\psi$.

## Lemma 1 (diagonal filter on $C_2$)

If $\psi(x)\neq0$ for every $|x|\le t$, then for each $q\le t$ there is a linear map $L_q$ on
$C_2$ alone with $(1_{ABC_1}\otimes L_q)Y[\psi]=\sum_{d=0}^{q}\widehat U^{(d)}_{\rm all}$.

*Proof.* $L_q|x\rangle=\psi(x)^{-1}|x\rangle$ if $|x|\le q$ and $0$ otherwise. It is diagonal,
so it acts on each term $\psi(x)(-1)^{I\cdot x}|x\rangle$ separately and leaves
$\sum_I|I\rangle(P_I\otimes1)|\mathrm{EPR}\rangle\sum_{|x|\le q}(-1)^{I\cdot x}|x\rangle
=\sum_{d\le q}Y[D^K_d]$. $\square$

## Lemma 2 (no pigeonhole needed)

$F_\triangle(Y[\psi])\ge F_\triangle(U_{m,q^*})$ for every tripartite spectral point.

*Proof.* Apply in turn local maps (monotonicity of spectral points under local linear maps,
S41561): $L_{q^*}$ on $C_2$ (Lemma 1); the projector $\Pi_{|I|=m}$ on $A$, which turns
$\widehat U^{(d)}_{\rm all}$ into $\widehat U^{(d)}_m$; the map $R_{C_2}$ of line 21 Thm 1.1(3),
which sends $\sum_{d\le q^*}\widehat U^{(d)}_m$ to $\widetilde U_{m,q^*}$; the inverse of the local
Clifford $W_C$ on $C$, giving $U_{m,q^*}$. $\square$

Line 21 used subadditivity here and lost $\log_2(q^*+1)$; that loss is now absent but is
$O(\log K)$ anyway.

## Lemma 3 (hashing a general support)

Let $\mathcal S=\mathrm{supp}\,\psi$ with $|\mathcal S|\le 2^{\ell-1}$. There are at most $2K+1$
linear hashes $h:\mathbb F_2^K\to\mathbb F_2^\ell$ with
$Y_h[\psi]=\sum_I|I\rangle(P_I\otimes1)|\mathrm{EPR}\rangle\sum_x\psi(x)(-1)^{I\cdot x}|h(x)\rangle$
such that $\log_2F_\triangle(Y_h)\ge\log_2F_\triangle(Y[\psi])-\log_2(2K+1)$ for one of them.

*Proof.* The isolation argument of S41805 uses only the label set: a random linear hash puts
another element of $\mathcal S$ in the bucket of a fixed $x$ with probability at most
$(|\mathcal S|-1)2^{-\ell}<1/2$, so $2K+1$ independent hashes isolate every $x\in\mathcal S$
at least once with positive probability. Assign each $x$ to one isolating hash; the local map
$M_h$ on the hashed register sends the singleton bucket $|h(x)\rangle$ of an assigned $x$ to
$|x\rangle$ and every other bucket to $0$. Then $\sum_hM_hY_h=Y[\psi]$, and subadditivity plus
monotonicity give the claim. $\square$

## Lemma 4 (physical preparation)

$2^{-N}Y_h[\psi]=U_{\rm Cl}\bigl(\psi_A\otimes|0^\ell\rangle_{C_2}\otimes|\mathrm{EPR}\rangle^{\otimes N}_{B,C_1}\bigr)$
for the unitary Clifford circuit of line 21 Thm 2.1(1): CNOTs computing $h(x)$ from $A$ into
$C_2$, then $H^{\otimes K}$ on $A$, then controlled-$\psi_0^{(a)}$ from $A_a$ to $B$ for
$a=K,\dots,1$. Hence $\chi(Y_h[\psi])=\chi(\psi)$.

*Proof.* The circuit is linear, and line 21 verifies it on every basis input $|x\rangle_A$
(it is stated there for $\sum_{|x|=d}|x\rangle$, but each step acts on $|x\rangle$ alone:
$|x\rangle|0\rangle\mapsto|x\rangle|h(x)\rangle\mapsto2^{-N}\sum_I(-1)^{I\cdot x}|I\rangle|h(x)\rangle$,
then $B$ receives $P_I$). Unitary Cliffords and tensoring with stabilizer states preserve $\chi$
(S0001). $\square$

## Theorem (S42163)

Put $t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$ and $\beta=h_2(\alpha\theta)$
($\alpha\theta=0.1973598\ldots$, $\beta=0.71661\ldots$). Let $K$ be even and large, and let $\psi$
be a $K$-qubit vector with $\psi(x)\ne0$ whenever $|x|\le t_K$ and $|\mathrm{supp}\,\psi|\le2^{\beta K}$.
Then $\log_2\chi(\psi)\ge0.02298134\,K-O(\log K)$, with the certified constant of line 21 Thm 2.1.

*Proof.* Take $\ell=\lceil\log_2|\mathrm{supp}\,\psi|\rceil+1\le\beta K+2$, which is the width
bound used in the Suite 3 certificate. By Lemmas 2 and 3,
$\log_2F_\triangle(Y_h)\ge\log_2F_\triangle(U_{m,q^*})-\log_2(2K+1)$ for one hash. For widths
$(2N,N,N+\ell)$ every stabilizer state has price at most the BFG cap used in line 21 (S41806:
$P(s)\le r_An_A+r_Bn_B+r_Cn_C$ from S41567 and S41801), and
subadditivity gives $\log_2\chi(Y_h)\ge(P_\triangle(Y_h)-\mathrm{cap})/W_3$. The certified
inequality of line 21 Suite 3 bounds this below by $0.04596269N-O(\log N)$. Lemma 4 transfers it
to $\chi(\psi)$. $\square$

**Repair (2026-12-02).** The first version of this theorem (card S42160) and of the corollary
(card S42162) used the rounded-up constant $0.02298135$. Both referees (files 02 and 03) gave
Gap on that constant only. The constant here and in the corollary is now $0.02298134$, carded
as S42163 and S42164; S42160 and S42162 are deprecated. Referees C and D (files 04 and 05)
confirmed S42163 and S42164 Correct.

For $\psi=|D^K_d\rangle$ with $d\le t_K$ the theorem fails (no nonzero amplitude below $d$);
line 21 handles that case through the surviving slice $d^*$. The theorem is the version for a
single state that covers the whole ball, which removes the unknown $d^*$.

## Corollary (the reduction into S41810)

If for all large even $K$ such a $\psi_K$ is the output, up to a nonzero scalar, of a
postselected stabilizer circuit on $\tau K+o(K)$ copies of $|T\rangle$, or a sum of $2^{o(K)}$
such outputs, then $c_T\ge0.02298134/\tau$. In particular $\tau<1.6415$ gives $c_T>0.014$.

*Proof.* Postselected stabilizer circuits map stabilizer states to multiples of stabilizer
states or zero, so $\chi(\psi_K)\le2^{o(K)}\chi(T^{\otimes n})$ with $n=\tau K+o(K)$. Divide by $n$
and use that $c_T$ is a limit (S0300). $0.02298134/1.6415=0.0140002\ldots>0.014$. $\square$

## What the relaxation buys, and what it does not

- Exact Dicke synthesis ($\tau_{\rm Dicke_2}$ of S41822) is replaced by: any amplitudes, any
  support of size at most $2^{\beta K}$, as long as the Hamming ball of radius $t_K$ is covered.
  The ball itself has size $2^{h_2(t_K/K)K+o(K)}\le2^{\beta K}$, so a ball-supported state with
  arbitrary nonzero amplitudes qualifies.
- It does not remove the need for nonlinear support shaping: the support must contain the ball,
  which spans $\mathbb F_2^K$, so no affine support works, and the reduced state of $C_2$ in
  $Y[\psi]$ is $\mathrm{diag}|\psi(x)|^2$, so the support size, not the stabilizer nullity of
  $\psi$, is what the cap sees. The best known preparation is still a Hamming-weight comparator
  (about $4K$ $T$-states via AND gadgets).
