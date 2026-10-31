# Y15 note (round 37): proofs not already in a repository file

Date 2026-10-31. Agent Y15. Used by S4312, S4313. Math in $...$.

## N1. S2220 fails as sealed; the corrected identity

R10 flagged the dropped orthogonality. Checking it found a second, independent failure in the sealed display. Either one is a Wrong verdict; the first needs no reading of "distinct".

**Counterexample A (the display, off by $2^{k-c}$).** $n=2$, $B=\{s_1=\mathbf 1,\ s_2=\mathbf 1_{\{x_2=0\}}\}$, $T=\{1\}$, $A_T=F=\mathbb F_2^2$, $H_1=\{x_2=0\}$, $C_T=\{x_2=1\}$, $k=2$, $S=H_1$, $c=1$, $x_0=00$, $U_S=\langle e_1\rangle$.

- Hypotheses: $r=1$, so "pairwise distinct" is empty. $\tau_1=1$, one ray. $m_S(\text{trivial})=1$, $m_S(\text{sign})=0$, both $<2^c=2$.
- Take $c_1=1$. Then $y_{F\setminus S}=(1,1)^\top$ and $\widehat y_0=2$.
- Left side of the sealed display: $2^k(2^c-m)c_1=4\cdot1\cdot1=4$.
- Right side: sealed clause 1 has $G_S=M_S^\top M_S\in\mathbb Z^{s\times s}$, so $M_S=(1\ 1)$ and $M_S^\top\widehat y_0=(2,2)^\top$. With $v=(1,1)$, $v^\top M_S^\top\widehat y_0=4$. The right side is $1\cdot2+1\cdot4=6$.
- So $4=6$. The other convention, $M_S$ of shape $S\times T$ as in the card's Proof, does not typecheck with $M_S^\top\widehat y_0$; read as $v^\top M_S\widehat y_0$ it is again $4$ (the Proof says so: $2^{k-c}\sum\sigma_{l'}(\widehat y_0)_{l'}$).
- The Proof's last display is right: $4=2+2$. The sealed text has $v^\top M_S^\top\widehat y_0$ where $2^{-(k-c)}$ of it belongs. The two agree only at $k=c$.

**Counterexample B (the flagged one).** $n=3$, $s_1=\mathbf 1$, $s_2=-(-1)^{x_3}$, $s_3=\delta_{000}$, independent. $T=\{1,2\}$, $A_T=\mathbb F_2^3$, $H_1=\{000\}$, $\Omega_T=C_T=\mathbb F_2^3\setminus\{000\}$, $F=\{x_3=0\}$, $k=2$.

- On $F$: $\tau_1=1$, $\tau_2=-1$, distinct as functions, entries $\pm1$, and $s_1,s_2$ are real affine phases on one flat.
- $S=\{000\}$, $c=2$, $U_S=0$, $m_S=2<4$.
- $M_{F\setminus S}$ has columns $(1,1,1)^\top,(-1,-1,-1)^\top$: rank $1$, not $2$. "Full column rank" fails.
- Identity: $c=(1,1)$ gives $y=0$, $\widehat y_0=0$; the identity would force $c=0$.
- Attack: the only escape is "distinct" meaning distinct up to sign. Sealed clause 3 writes "pairwise distinct on $S$ up to sign" when it means that, and "single affine-phase ray" is defined nowhere. Counterexample A survives that reading in any case.
- The end bound survives here ($\epsilon_T=2\le6$). I have no counterexample to the end bound under the literal reading and no proof of it; the successor assumes distinct linear parts, which is all S2481 uses.

**What S2481 invokes.** Only clause 3 of S2481 cites S2220, and only the end bound of clause 2, on a translate $W$ of a pairwise separating $U$, with $S=W\cap B_{l_*}$ a subflat and $|T|=\rho_T$. Pairwise separation is distinct linear parts of $\tau_j/\tau_{j_0}$ on $W$, so S4312 applies with $F=W$, $\rho=\overline{\tau_{j_0}}|_W$ and $\gamma_j$ the constants. Clause 3 of S2481 stands on S4312.

**Proof of S4312(2).** In the card. Check on A: $w=a_1$, $\widehat y_0=2a_1$, and $2\cdot1\cdot w=2a_1$ as the mode equation says.

## N2. Proof of S4313

Fix $\psi$ and write $c'$ for the coefficient vector. Each $\tau_j|_F$ is an affine character, so $\tau_j(x+u)=\tau_j(x)\psi_j(u)$ for $x\in F$, $u\in U_0$, with $\psi_j$ independent of $x$, and $|U_0|=2^{k-c}$.

**Block-diagonalization (no (O)).** $(M_S^\top v_{p,\psi})_j=\tau_j(x_p)\sum_u\psi_j(u)\psi(u)$ is $2^{k-c}\tau_j(x_p)$ on $T_\psi$ and $0$ off it. So $V_\psi^\top G_SV_{\psi'}=2^{2(k-c)}\delta_{\psi,\psi'}G_\psi$, which with $V_\psi^\top V_{\psi'}=2^{k-c}\delta_{\psi,\psi'}I_q$ gives $G_SV_\psi=V_\psi(2^{k-c}G_\psi)$.

**Equation (E1), under (O).** Put $\widehat y=M_Fc'$. By (O), as in the first display of S4192(2), $2^kc'_j=(\widehat y_0)_j+\sum_{x\in S}\tau_j(x)\widehat y(x)$. Expanding $\widehat y(x_p+u)=\sum_{j'}c'_{j'}\tau_{j'}(x_p)\psi_{j'}(u)$ and summing over $u$ kills every $j'\notin T_{\psi_j}$:
$$2^kc'_{T_\psi}=(\widehat y_0)_{T_\psi}+2^{k-c}A_\psi^\top A_\psi c'_{T_\psi}.\tag{E1}$$
So $2^{k-c}C_\psi c'_{T_\psi}=(\widehat y_0)_{T_\psi}$, the first display.

**Equation (E2).** Apply $A_\psi$ to (E1), with $a=A_\psi c'_{T_\psi}$: $2^{k-c}(2^cI_q-G_\psi)a=A_\psi(\widehat y_0)_{T_\psi}$. If the determinant is nonzero, substitute $2^{k-c}a$ back into (E1). This is the second display.

**Invertibility.** By Sylvester, $\lambda^q\det(\lambda I_m-A^\top A)=\lambda^m\det(\lambda I_q-AA^\top)$, so at $\lambda=2^c$, $\det C_\psi\ne0$ iff $\det(2^cI_q-G_\psi)\ne0$.

**Bounds.** $C_\psi^{-1}$ has entries in $d_m(C_\psi)^{-1}\mathbb Z$, and $(2^cI_q-G_\psi)^{-1}$ in $d_q(\cdot)^{-1}\mathbb Z$, and $\widehat y_0\in R^T$. If $M_{F\setminus S}c'=0$ then $\widehat y_0=0$, so $c'=0$; thus $N_T$ has full column rank, and if $N_Tb$ is integral on $\Omega_T$ its restriction to $F\setminus S$ is integral. This bounds $\epsilon_T$, and $\epsilon_T(V)\le\epsilon_T$ is S2100.

**Clause 2.** $m(\psi)\le1$ forces distinct $\psi_j$, so distinct linear parts, so (O). For $T_\psi=\{j\}$, $C_\psi=2^c-q$. Clause 2 is the first display; $\det(2^cI_q-G_\psi)=2^{c(q-1)}(2^c-q)\ne0$ since $q<2^c$.

**Clause 3.** $G_\psi$ has diagonal $m$ and off-diagonal $m_+-m_-$, so eigenvalues $2m_\pm$. Under (O), put $d=x_1+x_2\notin U_0$. On $\{j\in T_\psi:\tau_j(x_1)\tau_j(x_2)=\sigma\}$ the linear parts agree on $U_0+\langle d\rangle$, which has codimension $c-1$, so $m_\sigma\le2^{c-1}$. Bound: conjugating by the unit diagonal $(\tau_j(x_1))$ gives $A_\psi^\top A_\psi\sim2J_{m_+}\oplus2J_{m_-}$, and $(2^cI-2J_{m_\sigma})^{-1}=2^{-c}(I+J/(2^{c-1}-m_\sigma))$. Now use the first display.

**Clause 4.** $F/U_0\to\prod_iF/\mathrm{dir}(S_i)$ is injective, hence bijective by dimensions, and $S_i$ is the preimage of a point of the $i$-th factor since $\bigcap_iS_i\ne\emptyset$. So the complement of $S$ is $\prod_i(2^{c_i}-1)$ cosets. Apply clause 2.
