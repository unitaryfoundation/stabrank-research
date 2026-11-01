# M02 note: the target is special. Flat states and $T$

Round 40, line M02, 2026-10-31. Every proof in full. Cards: `cards-M02/`, ids S4550 to S4556.

## 0. Notation

$v=T^{\otimes n}$ is normalised. $F=\cos^2(\pi/8)=\frac{2+\sqrt2}4$ and $\beta=\log_2(1/F)=0.22844\ldots$.

A *stabilizer group* is an abelian group $H$ of signed Hermitian Paulis with $-I\notin H$. Its rank is $\mathrm{rk}H=\log_2|H|$, its projector is $P_H=\mathbb E_{h\in H}h$, and its code has dimension $2^{n-\mathrm{rk}H}$. Every code has a canonical group, as in S2300.

For a signed Hermitian Pauli $g$ put $P_g=\frac{I+g}2$, $Q_g=\frac{I-g}2$. For a normalised stabilizer state $s$, $Q_gs$ is $0$, $s$ or $2^{-1/2}s'$ with $s'$ a normalised stabilizer state (used in S2301).

A *letter* of a Pauli at qubit $j$ is its tensor factor there, in $\{I,X,Y,Z\}\cong\mathbb F_2^2$. For $w\ne0$ put $\Xi(w)=\xi(w)/\|w\|^2$ and $\Phi(w)=\max_s|\langle s,w\rangle|^2/\|w\|^2$, with $\xi=\Lambda_S^2$ as in S2300. If $w=\sum_ic_is_i$ then $\|w\|^2=\sum_ic_i\langle w,s_i\rangle\le\sum_i|c_i|\sqrt{\Phi(w)}\|w\|$. So $\Xi(w)\ge1/\Phi(w)$.

## 1. Code mass of a product state (S4550)

**Theorem 1.1.** Let $\phi$ be a pure one-qubit state, $\rho=|\phi\rangle\langle\phi|=\frac12(I+r_XX+r_YY+r_ZZ)$ with $r_X^2+r_Y^2+r_Z^2=1$, and $F_\phi=\frac12(1+\max_\sigma|r_\sigma|)$. For every stabilizer group $H$ on $n$ qubits,
$$\|P_H\phi^{\otimes n}\|^2\le F_\phi^{\ \mathrm{rk}H}.$$
For $\phi=T$, $r=(1,1,0)/\sqrt2$, $F_\phi=F$. Equality holds for $H=\langle\sigma_1,\dots,\sigma_\ell\rangle$ with $\sigma_j$ acting on qubit $j$ and $|r_\sigma|=\max$, with the sign of $r_\sigma$.

*Proof.* Induction on $n$. For $n=0$, $H$ is trivial and both sides are $1$. Let $n\ge1$, $\ell=\mathrm{rk}H$, and split off the last qubit: every $h\in H$ is $h'\otimes h_n$ with $h_n\in\{I,X,Y,Z\}$ and $h'$ a signed Hermitian Pauli on $n-1$ qubits. Let $\pi:H\to\mathbb F_2^2$, $h\mapsto h_n$, a homomorphism, and $H_0=\ker\pi$. Then $H_0=H_0'\otimes I$ with $H_0'$ a stabilizer group on $n-1$ qubits. Let
$$\tau=\mathrm{tr}_n\big[(I\otimes\rho)P_H\big]=\frac1{|H|}\sum_{h\in H}r_{h_n}h',\qquad r_I=1,$$
so that $\|P_H\phi^{\otimes n}\|^2=\mathrm{tr}(\tau\rho^{\otimes(n-1)})$. Write $P_0=P_{H_0'}$.

*Case 1: $\pi$ trivial.* $\tau=P_0$ and $\mathrm{rk}H_0'=\ell$. Induction gives $F_\phi^\ell$.

*Case 2: image $\{I,\sigma\}$.* Pick $k=k'\otimes\sigma\in H\setminus H_0$. Then $\mathrm{rk}H_0'=\ell-1$, $k'$ commutes with $H_0'$, and $\tau=\frac12P_0(I+r_\sigma k')$.

If $k'\in\epsilon H_0'$ with $\epsilon=\pm1$, then $P_0k'=\epsilon P_0$ and $\tau=\frac{1+\epsilon r_\sigma}2P_0$. As $\frac{1+\epsilon r_\sigma}2\le F_\phi$, induction gives $F_\phi\cdot F_\phi^{\ell-1}$.

Otherwise $H_\pm=\langle H_0',\pm k'\rangle$ are stabilizer groups of rank $\ell$ (if $-I$ were in $H_\pm$ then $\pm k'\in-H_0'$), and
$$\tau=\frac{1+r_\sigma}2P_{H_+}+\frac{1-r_\sigma}2P_{H_-}.$$
The coefficients are nonnegative with sum $1$, so induction gives $F_\phi^\ell$.

*Case 3: image all of $\mathbb F_2^2$.* Pick $k_\sigma=k_\sigma'\otimes\sigma\in H$ for $\sigma=X,Y,Z$. Then $\mathrm{rk}H_0'=\ell-2$ and $\tau=\frac14P_0(I+B)$ with $B=\sum_\sigma r_\sigma k_\sigma'$. The $k_\sigma$ commute and the $\sigma$ anticommute pairwise, so the $k_\sigma'$ anticommute pairwise. They are Hermitian with square $I$, so $B^2=\sum_\sigma r_\sigma^2=1$, and $\frac{I+B}2$ is an orthogonal projector commuting with $P_0$. Hence $\tau=\frac12P_0\frac{I+B}2\preceq\frac12P_0$ and $\mathrm{tr}(\tau\rho^{\otimes(n-1)})\le\frac12F_\phi^{\ell-2}$. Since $\max_\sigma|r_\sigma|\ge3^{-1/2}$, $F_\phi\ge0.78$ and $F_\phi^2\ge\frac12$. So the bound is at most $F_\phi^\ell$.

Equality: $P_H\phi^{\otimes n}$ is a tensor product and each $\frac{I+\epsilon\sigma_j}2$ contributes $\frac{1+|r_\sigma|}2$. $\square$

**Remarks.** (a) At $\ell=n$ this is $F_S(\phi^{\otimes n})=F_\phi^n$, the fact quoted in S2305(3). (b) For a code of dimension $2^k$ it gives mass at most $F_\phi^{n-k}$, while the fidelity alone gives $2^kF_\phi^n$. For $T$ that is $2^{0.228k}$ against $2^k$ relative to $F^n$. (c) Tests. $n=1$: $\langle X\rangle$ gives $F$, $\langle Z\rangle$ gives $\frac12\le F$. $n=2$, Bell groups $\{I,\epsilon_1XX,\epsilon_2ZZ,-\epsilon_1\epsilon_2YY\}$: mass $\frac14(1+\frac{\epsilon_1}2-\frac{\epsilon_1\epsilon_2}2)\le\frac12\le F^2=0.7286$. (d) If $\phi$ is a stabilizer state, $F_\phi=1$ and the bound is empty; this is why the theorem says nothing on the gadget S4532, whose target $\delta_0=|0^6\rangle$ is a stabilizer state.

## 2. The whole tree on $T$: spectrum, symmetry, $Z$-covered groups (S4551)

**Pauli spectrum.** $|T\rangle\langle T|=\frac12(I+\frac{X+Y}{\sqrt2})$, so for a signed Pauli $g$ with sign $\epsilon$, letters $g_j$ and weight $\mathrm{wt}(g)$:
$$\langle v,gv\rangle=\epsilon\,2^{-\mathrm{wt}(g)/2}\ \text{ if no letter of $g$ is $Z$},\qquad\langle v,gv\rangle=0\ \text{ otherwise}.$$
So $\|Q_gv\|^2=\frac12(1-\langle v,gv\rangle)$, which is $\frac12$ up to $2^{-\mathrm{wt}(g)/2-1}$, and exactly $\frac12$ if $g$ has a letter $Z$. Call such $g$ *balanced*.

**Symmetry.** Let $A_j=(X_j+Y_j)/\sqrt2$. On one qubit, $A=\begin{pmatrix}0&\bar\omega\\\omega&0\end{pmatrix}$ with $\omega=e^{i\pi/4}$. So $A$ is Hermitian and unitary, and $A(1,\omega)^T=(1,\omega)^T$, that is, $A_jv=v$. Direct computation gives $AXA=Y$, $AYA=X$, $AZA=-Z$. So $A_j$ is a Clifford.

**Proposition 2.1.** If $g$ has letter $Z$ at qubit $j$ then $A_jgA_j=-g$, hence $Q_gv=A_jP_gv$. So $P_gv$ and $Q_gv$ are Clifford images of each other, $\chi(P_gv)=\chi(Q_gv)$, $\xi(P_gv)=\xi(Q_gv)$, and $\xi(v)\le4\xi(Q_gv)$, that is, $\Xi(v)\le2\Xi(Q_gv)$.

*Proof.* $A_jP_gA_j=Q_g$ and $A_jv=v$ give $A_jP_gv=Q_gv$. Clifford invariance of $\chi,\xi$. $\Lambda_S(v)\le\Lambda_S(P_gv)+\Lambda_S(Q_gv)=2\Lambda_S(Q_gv)$, and $\|Q_gv\|^2=\frac12$. $\square$

So for balanced $g$ the term $v_+$ of the brief also has rank at most $t-r$ although its list has length $t$, and the term $\sqrt D\|Pv\|$ of S2301(1) is not needed. The factor $2$ remains.

**Definition.** A stabilizer group $A$ is *$Z$-covered by* a set $J$ of qubits if every nonidentity element of $A$ has a letter $Z$ at some qubit of $J$. Example: $A=\langle g_1,\dots,g_a\rangle$ with $J=\{j_1,\dots,j_a\}$, where $g_i$ has letter $Z$ at $j_i$ and letter $I$ at $j_{i'}$ for $i'\ne i$.

**Lemma 2.2.** If $A$ of rank $a$ is $Z$-covered by $J$ then $|J|\ge a$.

*Proof.* The letter map $\pi_J:A\to(\mathbb F_2^2)^J$ is injective, and its image meets the $|J|$-dimensional subspace $\{I,X\}^J$ only in $0$, since a nonzero element there would have no $Z$ on $J$. So $a+|J|\le2|J|$. $\square$

**Theorem 2.3.** Let $A$ of rank $a$ be $Z$-covered by $J$, $\Pi_A=P_A$. Then:

1. $\|\Pi_Av\|^2=2^{-a}$.
2. For every stabilizer group $H\supseteq A$, $\|P_Hv\|^2\le2^{-a}F^{\mathrm{rk}H-2|J|}$.
3. $\Phi(\Pi_Av)\le F^{n-2|J|}$.
4. $F^{-(n-2|J|)}\le\Xi(\Pi_Av)\le F^{-n}$.

*Proof.* (1) Every nonidentity $g\in A$ has a letter $Z$, so $\|\Pi_Av\|^2=\mathbb E_{g\in A}\langle v,gv\rangle=2^{-a}$.

(2) Write $\bar J=[n]\setminus J$, and for an operator $O$ put $E(O)=\mathrm{tr}_J[(I_{\bar J}\otimes(|T\rangle\langle T|)^{\otimes J})O]$, a positive map to operators on $\bar J$. For $g\in A$, $E(g)$ is a scalar multiple of $g|_{\bar J}$, the scalar being $\pm\prod_{j\in J}r_{g_j}$, which vanishes if $g\ne I$ since $r_Z=0$. So $E(\Pi_A)=2^{-a}I$. As $H\supseteq A$, $P_H\preceq\Pi_A$, so $E(P_H)\preceq2^{-a}I$. Let $H_{\bar J}\le H$ be the elements with letter $I$ on all of $J$, regarded as a stabilizer group on $\bar J$, with projector $R$. Then $\mathrm{rk}H_{\bar J}\ge\mathrm{rk}H-2|J|$, and $P_H=(I_J\otimes R)P_H(I_J\otimes R)$, so $E(P_H)=RE(P_H)R\preceq2^{-a}R$. Hence
$$\|P_Hv\|^2=\mathrm{tr}\big(E(P_H)(|T\rangle\langle T|)^{\otimes\bar J}\big)\le2^{-a}\|R\,T^{\otimes\bar J}\|^2\le2^{-a}F^{\mathrm{rk}H_{\bar J}}\le2^{-a}F^{\mathrm{rk}H-2|J|}$$
by Theorem 1.1.

(3) Let $s$ be a stabilizer state with $\Pi_As\ne0$. Then $\Pi_As=cs'$ with $0<c\le1$ and $s'$ a normalised stabilizer state in the code, whose group $L\supseteq A$ has rank $n$. So $|\langle s,\Pi_Av\rangle|^2=c^2|\langle s',v\rangle|^2\le2^{-a}F^{n-2|J|}$ by (2), and we divide by (1).

(4) Left inequality: (3) and $\Xi\ge1/\Phi$. Right inequality: on one qubit, $|T\rangle=\alpha_1|+\rangle+\alpha_2|{+i}\rangle$ with $\alpha_2=\frac{1-\omega}{1-i}$, $\alpha_1=1-\alpha_2$, $|\alpha_1|=|\alpha_2|=2^{1/2}\sin(\pi/8)$, and $|\alpha_1|+|\alpha_2|=F^{-1/2}$. Tensoring, $v=\sum_{\sigma\in\{X,Y\}^n}\alpha_\sigma u_\sigma$ with $\sum_\sigma|\alpha_\sigma|=F^{-n/2}$ and $u_\sigma$ the product of $+1$ eigenstates. For a nonidentity $g\in A$, $\langle u_\sigma,gu_\sigma\rangle=0$, since $g$ has a letter $Z$ and $Z$ anticommutes with $\sigma_j$. So $\|\Pi_Au_\sigma\|^2=2^{-a}$, each $\Pi_Au_\sigma$ is $2^{-a/2}$ times a stabilizer state, $\Lambda_S(\Pi_Av)\le2^{-a/2}F^{-n/2}$, and we divide by (1). $\square$

**Tightness.** $A=\langle Z_1Z_2\rangle$, $J=\{1\}$: $\Pi_Av\propto(|00\rangle+i|11\rangle)\otimes T^{\otimes(n-2)}$ with $\Xi=F^{-(n-2)}$ exactly, by (4) and the product decomposition of $T^{\otimes(n-2)}$. So one generator can cost exactly two qubits, a factor $F^{-2}=1.373$. Test at $n=2$: $H=\langle Z_1Z_2,X_1Y_2\rangle$, $\|P_Hv\|^2=\frac12=2^{-1}F^0$. Test at $n=3$, $g=Z_1Z_2Z_3$: (3) gives $\Phi(Q_gv)\le F=0.854$, and the state $2^{-1/2}(|{+}{+}{+}\rangle\pm|{-}{-}{-}\rangle)$ in the code gives $\Phi(Q_gv)\ge0.625$.

**Reading.** $\Xi(v)=F^{-n}$, by Theorem 1.1 at $\ell=n$ and the product decomposition. The S2301 recursion uses $\Xi(\text{parent})\le D+2\Xi(\text{child})$. On a chain $Z$-covered by $|J|=a$ qubits, the geometric mean over the $a$ generators of the true ratio $\Xi(\text{parent})/\Xi(\text{child})$ lies in $[1,F^{-2}]$, while S2301 charges $2$. For a single balanced $g$ of high weight I expect ratio $1+o(1)$; the proof gives $F^{-2}$.

**Telescoped tree.** Let $g_1,\dots,g_a$ generate a group all of whose nonidentity elements have a letter $Z$. Then $v=P_{g_1}\cdots P_{g_a}v+\sum_iP_{g_1}\cdots P_{g_{i-1}}Q_{g_i}v$ is an orthogonal sum, and by (1), applied to $\langle g_1,\dots,g_i\rangle$ for each $i$, the $i$-th child has mass exactly $2^{-i+1}-2^{-i}=2^{-i}$. So the tree has few relevant children, each with a list of length at most $t-r$ if all $g_i$ fix the block. The sum $\sum_i2^{-i/2}=2.41$ makes this tree no better than the average of S2301 for the triangle inequality.

## 3. The chain theorem for $T$ (S4552)

**Theorem 3.1.** Let $V$ be spanned by $t\ge1$ stabilizer states on $n$ qubits, $\pi=\|P_Vv\|^2>0$, $L=\log_2(2t)$, and $J=\beta n-2L-2-\log_2(1/\pi)$. If $J\ge0$ then
$$t\ \ge\ \max\Big(\lfloor J\rfloor+1,\ \frac{J^2}{8\beta L}\Big).$$
Consequently, for every fixed $\delta<1$, with $t=\chi_\delta(T^{\otimes n})$ as in S0040, $t\log_2(2t)\ge(\frac\beta8-o(1))n^2$, and the same at $\delta=0$.

For comparison, put $w=P_Vv$. From $\pi=\langle v,w\rangle\le\Lambda_S(w)F^{n/2}$ we get $\xi(w)\ge\pi^2F^{-n}$, and S4391 gives $\xi(w)\le2^{2\sqrt2\sqrt{tL}}\pi$. So $tL\ge(\beta n-\log_2(1/\pi))^2/8$, with main term $\frac{\beta^2}8n^2$. So the gain is the factor $1/\beta=4.38$ in $tL$, and the only new input is Theorem 1.1.

*Proof.* Put $\kappa_j=(J-j)/\beta$ for integers $0\le j\le J$. Then
$$F^{n-\kappa_j}=2^{-\beta n+J-j}=\pi\,2^{-j-2}\,(2t)^{-2}.\tag{3.1}$$

*Objects at step $j$.* A stabilizer group $A_j$ with code $\mathcal A_j$ and projector $\Pi_j$, $A_0$ trivial. A list $\mathcal L_j$ of at most $t$ normalised stabilizer states in $\mathcal A_j$, with span $V_j$. Put $v_j=\Pi_jv$, $w_j=P_{V_j}v_j$, $\pi_j=\|w_j\|^2=\langle v_j,w_j\rangle$. At $j=0$, $\mathcal L_0$ is the given list. Claim: as long as $j\le\min(\lfloor J\rfloor,t)$ the objects exist with
$$|\mathcal L_j|\le t-j,\qquad\pi_j\ge\pi\,2^{-j}\big(1-\tfrac1{2t}\big)^{2j}\ge\pi\,2^{-j-2}.\tag{3.2}$$
The last inequality holds since $j\le t$ and $(1-\frac1{2t})^{2t}\ge\frac14$. In particular $\pi_j>0$, so $\mathcal L_j\ne\emptyset$. Applied at $j=t$ this would contradict $|\mathcal L_t|\le0$, so $t>\lfloor J\rfloor$, and every step $j\le\lfloor J\rfloor$ below takes place.

*Clusters.* Fix $j\le\lfloor J\rfloor$, assume (3.2), and write $\kappa=\kappa_j$. Partition $\mathcal L_j$ into clusters, starting from singletons with the codes $\mathbb Cs$. Each cluster $I_a$ carries a code $\mathcal C_a\subseteq\mathcal A_j$ containing its states, with projector $P_a$, dimension $d_a$, and
$$\log_2d_a\le\min(\kappa,\ 2(|I_a|-1)L).\tag{3.3}$$
Singletons satisfy this as $\kappa\ge0$. Repeat: if two clusters have $\|P_aP_b\|\ge(2t)^{-1}$, form $\mathcal C_{ab}$ by S2300(2), the code of the intersection of the canonical groups. It contains both codes, lies in $\mathcal A_j$ because $A_j$ is in both groups, and $d_{ab}\le(2t)^2d_ad_b$. If $\log_2d_{ab}\le\kappa$, merge. Otherwise stop: call $(a,b)$ a *blocked pair*. If no pair has overlap $\ge(2t)^{-1}$, stop: the run is *terminal*.

Every cluster code has rank at least $n-\kappa$ by (3.3), so Theorem 1.1, (3.1), (3.2) give
$$\|P_av\|^2\le F^{n-\kappa}\le\frac{\pi_j}{4t^2}.\tag{3.4}$$

*A terminal run is impossible.* Write $w_j=\sum_av_a$ with $v_a$ in the span of cluster $a$, $x_a=\|v_a\|$. The number of clusters is at most $t$, and $|\langle v_a,v_b\rangle|\le(2t)^{-1}x_ax_b$ for $a\ne b$. So $\pi_j\ge\sum_ax_a^2-\frac1t\sum_{a<b}x_ax_b\ge\frac12\sum_ax_a^2$. Also, since $v_a\in\mathcal C_a$ and $P_av_j=P_a\Pi_jv=P_av$,
$$\pi_j=\langle v_j,w_j\rangle=\sum_a\langle P_av,v_a\rangle\le\Big(\sum_a\|P_av\|^2\Big)^{1/2}(2\pi_j)^{1/2}.$$
So $\pi_j\le2\sum_a\|P_av\|^2\le2t\cdot\frac{\pi_j}{4t^2}=\frac{\pi_j}{2t}<\pi_j$, a contradiction.

*The block.* So there is a blocked pair. Then $\kappa<\log_2d_a+\log_2d_b+2L\le2L(|I_a|+|I_b|-1)$ by (3.3). Let $I$ be the larger of the two clusters, $q=|I|$:
$$q>\frac12+\frac{\kappa}{4L}.\tag{3.5}$$
Let $\mathcal C$ be its code, $H\supseteq A_j$ its canonical group, $P=P_H$.

*Choice of $g$.* For $g\in H$ put $C_g=\langle v_j,Q_gw_j\rangle$, $B_g=\|Q_gw_j\|^2$. Since $\mathbb E_{g\in H}Q_g=\frac12(I-P)$,
$$\mathbb E_gC_g=\tfrac12\big(\pi_j-\langle Pv,Pw_j\rangle\big),\qquad\mathbb E_gB_g\le\tfrac12\pi_j.$$
By (3.4), $|\langle Pv,Pw_j\rangle|\le\frac{\sqrt{\pi_j}}{2t}\sqrt{\pi_j}$, so $|\mathbb E_gC_g|\ge\frac12\pi_j(1-\frac1{2t})$. If $B_g=0$ then $C_g=0$. By Cauchy-Schwarz over $\{g:B_g>0\}$ there is $g\in H$ with $B_g>0$ and
$$\frac{|C_g|^2}{B_g}\ge\frac{|\mathbb E_gC_g|^2}{\mathbb E_gB_g}\ge\frac12\pi_j\big(1-\tfrac1{2t}\big)^2.\tag{3.6}$$

*Update.* $Q=Q_g$. Put $A_{j+1}=\langle A_j,-g\rangle$. As $g\in H\supseteq A_j$ it commutes with $A_j$. Every $s\in I$ has $gs=s$, so $-g\notin A_j$. If $-I\in A_{j+1}$ then $g\in A_j$, so $Q_gw_j=0$, against $B_g>0$. So $A_{j+1}$ is a stabilizer group with $\Pi_{j+1}=Q\Pi_j$. Let $\mathcal L_{j+1}$ be the normalised nonzero vectors $Qs$, $s\in\mathcal L_j\setminus I$. They are stabilizer states in $\mathcal A_{j+1}$. Since $Qs=0$ for $s\in I$, $V_{j+1}=QV_j$ and $|\mathcal L_{j+1}|\le|\mathcal L_j|-q$. Now $Qw_j\in V_{j+1}$ is nonzero and $v_{j+1}=Qv_j$, so
$$\pi_{j+1}\ge\frac{|\langle v_{j+1},Qw_j\rangle|^2}{\|Qw_j\|^2}=\frac{|C_g|^2}{B_g},$$
and (3.6) gives (3.2) at $j+1$, as $q\ge1$.

*Count.* Blocks at different steps are disjoint in the original list, so by (3.5), $t\ge\sum_{j=0}^{\lfloor J\rfloor}q_j\ge\frac1{4L\beta}\sum_{j=0}^{\lfloor J\rfloor}(J-j)\ge\frac{J^2}{8\beta L}$. The bound $t\ge\lfloor J\rfloor+1$ was shown above.

*Consequence.* $\chi_\delta(v)=t$ gives a list with $\pi\ge1-\delta^2$. If $tL>n^2$ we are done. Otherwise $L=O(\log n)$, $J=\beta n-O_\delta(\log n)>0$ for large $n$, and $tL\ge J^2/(8\beta)$. $\square$

**Remarks.** (a) The proof uses $T$ only through Theorem 1.1. So it holds for $\phi^{\otimes n}$ with any non-stabilizer pure qubit state and $\beta=\log_2(1/F_\phi)$, and for any unit vector with $\|P_Hv\|^2\le2^{-\beta\mathrm{rk}H}$ for all stabilizer groups $H$. Fidelity alone, $F_S(v)\le2^{-\beta n}$, gives only the $\beta^2/8$ of S4391.

(b) Tests. $t=1$: $\pi\le F^n$, so $J\le-4$ and the theorem is silent. $t=2$, $V$ in a two-dimensional code: $\pi\le F^{n-1}$, $J<0$. $V$ the product code on $k$ qubits with $t=2^k$: $\pi=F^{n-k}$, $J=\beta k-2k-4<0$. So none of the standard configurations reaches $J\ge0$, as it must be. The zero target is excluded by $\pi>0$. At $n=1000$ the exact case gives $t\ge1890$ where S4391 gives about $630$.

(c) Each generator costs at most $1+o(1)$ bits of $\pi$, that is, at most $1/\beta=4.38$ qubits of budget $\kappa_j$. So "a block costs a bounded number of qubits" is true for every block. The next sections show why this gives only $n^2/\log n$.

## 4. A block with a low-weight element costs exactly its weight (S4553)

**Proposition 4.1.** Let $1\le w<n$, $v=\sum_{i\le t}c_is_i$ with stabilizer states $s_i$, and let $g$ be a signed Pauli of weight $w$ with $gs_i=s_i$ for $q$ indices. Then $\chi(T^{\otimes(n-w)})\le t-q$.

*Proof.* Let $W$ be the support of $g$. On the qubits of $W$, $\|Q_gT^{\otimes W}\|^2=\frac12(1-\langle g\rangle)>0$, as $|\langle g\rangle|\le2^{-w/2}<1$. Expand $Q_gT^{\otimes W}$ in an orthonormal stabilizer basis of the $-1$ eigenspace of $g$ on $W$. Some basis state $b$ has $\langle b,T^{\otimes W}\rangle\ne0$. Contract: $\langle b|_Wv=\langle b,T^{\otimes W}\rangle T^{\otimes(n-w)}$. If $gs_i=s_i$ then $\langle b|_Ws_i=\langle b|_Wgs_i=-\langle b|_Ws_i=0$. Every other $\langle b|_Ws_i$ is zero or a multiple of a stabilizer state. $\square$

So if a cluster group contains an element of weight $w$, the child is $T^{\otimes(n-w)}$ on the nose, with no loss but the $w$ qubits. If this held at every step with bounded $w$, the chain of Section 3 would run to depth $n/w$ with budget $\kappa$ decreasing by $w$ per step, and give $tL\gtrsim n^2/(8w)$. That is a constant again.

Tests. S0011: $\chi(T^{\otimes5})=\chi(T^{\otimes6})=6$. So in any six-term decomposition of $T^{\otimes6}$ no term has a pure qubit: $w=1$ forces $q=0$. With $w=2$ and $\chi(T^{\otimes4})=4$ (S0010), at most two terms share a weight-two stabilizer. With $n=3$, $w=1$, S0005: at most one of three terms has a given pure qubit state. Compare S0018, which removes one term per two qubits for every list.

## 5. Anatomy of every Pauli recursion (S4554)

**Theorem 5.1.** Let $g_1,\dots,g_m$ be signed Hermitian Paulis on $n$ qubits, and $M=Q_{g_m}\cdots Q_{g_1}\ne0$.

1. $M=cU\Pi$ with $c>0$, $U$ a Clifford, and $\Pi$ the projector of a stabilizer code.
2. The kernel of the partial product grows at most $n$ times along the sequence. A term $s$ of a list is killed by $M$ iff $\Pi s=0$.
3. If $M$ kills every term of a list and $Mv\ne0$, then some stabilizer state $\psi$ is orthogonal to every term and has $\langle\psi,v\rangle\ne0$.
4. For every $n\ge1$ and real $t\ge\frac23n^2+2n+3$ there are at most $t$ full-support phases on $\mathbb F_2^n$ to which no stabilizer state is orthogonal. So no sequence as in (3) exists for that list.

*Proof.* (1) Induction on $m$. Suppose $M'=cU\Pi_A$ and let $g'=U^\dagger g_{m}U$, a signed Pauli, so $Q_{g_m}M'=cUQ_{g'}\Pi_A$. If $g'$ commutes with $A$ then $Q_{g'}\Pi_A$ is $0$ (if $g'\in A$), $\Pi_A$ (if $-g'\in A$), or the projector of $\langle A,-g'\rangle$. Otherwise some $a\in A$ anticommutes with $g'$. Let $A_0\le A$ be the index-two subgroup commuting with $g'$, so $\Pi_A=\Pi_{A_0}\frac{I+a}2$. Let $W=(a-g')/\sqrt2$, Hermitian, with $W^2=I$, a Clifford, commuting with $A_0$, and $W\frac{I+a}2W=Q_{g'}$. Since $\frac{I+a}2g'\frac{I+a}2=0$, we get $\frac{I+a}2W\frac{I+a}2=2^{-1/2}\frac{I+a}2$, so
$$Q_{g'}\tfrac{I+a}2=W\tfrac{I+a}2W\tfrac{I+a}2=2^{-1/2}W\tfrac{I+a}2,\qquad Q_{g'}\Pi_A=2^{-1/2}W\Pi_A.$$
So $Q_{g_m}M'=(c/\sqrt2)UW\Pi_A$.

(2) In the anticommuting case the kernel does not change. In the commuting case it grows only if the rank of the group grows, and the rank is at most $n$. $\ker M=\ker\Pi$ by (1).

(3) $Mv\ne0$ gives $\Pi v\ne0$. Expand $\Pi v$ in an orthonormal stabilizer basis of the code, as in S2300(1). Some basis state $\psi$ has $\langle\psi,v\rangle=\langle\psi,\Pi v\rangle\ne0$, and $\langle\psi,s\rangle=\langle\Pi\psi,s\rangle=\langle\psi,\Pi s\rangle=0$ for each term.

(4) This is the proof of S4455 with one change. Let $\psi=\mathbf 1_{x_0+A_0}\tau$ be any stabilizer state, $\dim A_0=k$. Let $\phi$ be uniform among forms with $\phi(0)=1$, as there. The map $\phi\mapsto\phi(x_0+\cdot)/\phi(x_0)$ is a bijective homomorphism of that group, and restriction to $A_0$ is onto. So $y\mapsto\overline{\tau}(x_0+y)\phi(x_0+y)$ on $A_0$ is a scalar times a uniform form, whose symmetric matrix mod $2$ is uniform. If it is invertible, the sum over $A_0$ is nonzero, by Lemma 0.1(b) of `attacks/round39-fullsupport/L01-note.md`, the step used in S4455. So $\Pr[\langle\psi,\phi\rangle=0]\le0.59$. The union bound of S4455 already runs over all stabilizer states up to scalar. With the repair of its referee, $\prod_k(1+2^{-k})<2.4$, it closes for every real $t$ in the range. $\square$

Test of (1): $n=1$, $Q_ZQ_X$ has rank one, with kernel that of $Q_X$. Test of (3): at $n=2$, $g=X_1$ kills all states with $|+\rangle$ on qubit 1, and $\psi$ can be $|-\rangle\otimes|+\rangle$.

**What this says.** A Pauli recursion is one code $\Pi$, one stabilizer state in it. Its depth is at most $n$. For the recursion of S2301 or Section 3 the terminal step is used only to find clusters, so the contradiction at the end has this form: a hypothetical list with $v$ in its span and a code that kills the list but not $v$. Clause (4) says the hypothesis $v\in\mathrm{span}$ must be used at order $n^2$; the cluster step is the only place that uses it.

## 6. A connected list with no popular Pauli (S4555)

**Theorem 6.1.** Let $n\ge5$ and $2\le t\le2^{n-4}$. There are real quadratic phases $\psi_0=1,\psi_1,\dots,\psi_{t-1}$ on $\mathbb F_2^n$, viewed as stabilizer states, with $\langle\psi_i,\psi_{i+1}\rangle=\frac12$ for all $i$, such that every signed Pauli $g\ne I$ fixes at most $1+\frac89(n+1+\log_2t)$ of them.

*Proof.* Let $\alpha_l,\beta_l$, $1\le l\le t-1$, be independent uniform in $\mathbb F_2^n$, $q_i(x)=\sum_{l\le i}(\alpha_l\cdot x)(\beta_l\cdot x)$, $\psi_i=(-1)^{q_i}$. Let $E_1$ be the event that some pair $\alpha_l,\beta_l$ is linearly dependent: $\Pr E_1\le3(t-1)2^{-n}\le\frac3{16}$. Off $E_1$, $\langle\psi_{i-1},\psi_i\rangle=\mathbb E(-1)^{(\alpha_i\cdot x)(\beta_i\cdot x)}=\frac12$.

A signed Pauli $\pm i^{a\cdot b}X^aZ^b$ with $a=0$, $b\ne0$ fixes no phase. For $a\ne0$, if it fixes $\psi_i$ then $B_ia=b$, where $B_i=\sum_{l\le i}(\alpha_l\beta_l^T+\beta_l\alpha_l^T)$ is the polar form of $q_i$, because $\psi_i(x+a)\psi_i(x)=(-1)^{q_i(a)+x^TB_ia}$.

Fix $a\ne0$. Then $Y_i=B_ia=\sum_{l\le i}\theta_l$ with $\theta_l=(\beta_l\cdot a)\alpha_l+(\alpha_l\cdot a)\beta_l$ independent and identically distributed. For $c\in\mathbb F_2^n$,
$$\mathbb E(-1)^{c\cdot\theta_l}=\mathbb E(-1)^{\alpha_l^T(ca^T+ac^T)\beta_l}=2^{-\mathrm{rk}(ca^T+ac^T)},$$
which is $1$ for $c\in\{0,a\}$ and $\frac14$ otherwise. So by Fourier inversion, for $m\ge1$,
$$N_m:=\Pr[\theta_1+\dots+\theta_m=0]=2^{-n}\big(2+(2^n-2)4^{-m}\big)\le2^{1-n}+4^{-m}.$$
For $i_1<\dots<i_q$, independence over disjoint ranges gives $\Pr[Y_{i_1}=\dots=Y_{i_q}]=\prod_jN_{i_{j+1}-i_j}$. Sum over $i_1$ and the gaps:
$$\Pr[\exists\ q\ \text{equal values among}\ Y_0,\dots,Y_{t-1}]\le t\Big(\sum_{m=1}^{t-1}N_m\Big)^{q-1}\le t\big(t2^{1-n}+\tfrac13\big)^{q-1}\le t\big(\tfrac{11}{24}\big)^{q-1}.$$
Since $\log_2\frac{24}{11}>\frac98$, the union over $a$ is at most $2^nt2^{-\frac98(q-1)}$, which is below $\frac12$ when $q-1>\frac89(n+1+\log_2t)$. With $\Pr E_1\le\frac3{16}$ a good choice exists, and then no $(a,b)$ has $q$ indices with $B_ia=b$, for the least such $q$. $\square$

**Sharpness.** For the first $1+\lfloor(n-1)/2\rfloor$ phases there is $a\ne0$ orthogonal to all the $\alpha_l,\beta_l$ used, and $X^a$ fixes them. So the largest popularity is between $n/2$ and $\frac89n+O(\log t)$ for this list.

**Reading.** The overlap graph of this list is connected at overlap $\frac12$, the cheapest scale that exists, for any $t$ up to $2^{n-4}$. So no statement whose hypotheses are about pairwise overlaps can output a single Pauli fixing more than $O(n+\log t)$ terms. I do not claim that the span of this list contains a vector of large extent; a stronger dichotomy may use that hypothesis.

Test: $t=2$ needs $n\ge5$, and any Pauli fixes at most $2$ terms, below $1+\frac89(n+2)$.

## 7. A chain where a full bit is lost (S4556)

**Proposition 7.1.** (1) For every chain of signed Paulis ending in a one-dimensional code, with $\Xi_j$ the value of $\Xi$ at step $j$, $\prod_j\Xi_j/\Xi_{j+1}=F^{-n}$, and the number of proper steps is $n$ at most. So the geometric mean of the cost per step is at least $F^{-1}=1.17$. In particular no bound of the form $\Xi(\text{parent})\le(1+o(1))\Xi(\text{child})$ can hold along a whole chain.

(2) Let $B_1,\dots,B_\ell\subseteq[n]$ be disjoint with $|B_i|=m$, $A=\langle X^{B_1},\dots,X^{B_\ell}\rangle$. Then $\|P_Av\|^2=\big(\frac{1+2^{-m/2}}2\big)^\ell$, the state $u=|+\rangle^{\otimes n}$ lies in the code, and $|\langle u,v\rangle|^2/\|P_Av\|^2=F^n\big(\frac2{1+2^{-m/2}}\big)^\ell$.

*Proof.* (1) telescopes, with $\Xi=1$ on a one-dimensional code, and $\Xi(v)=F^{-n}$. By Theorem 5.1 at most $n$ steps change the code. (2) The $\frac{I+X^{B_i}}2$ act on disjoint blocks, and $\langle X^{B_i}\rangle=2^{-m/2}$. $|\langle u,v\rangle|^2=F^n$ and $X^{B_i}u=u$. $\square$

(3) For the same chain, $F^{-n}\big(\frac{1+2^{-m/2}}2\big)^\ell\le\Xi(P_Av)\le F^{-n}$.

*Proof of (3).* Left: $\Phi(P_Av)\le F^n/\|P_Av\|^2$ by $F_S(v)=F^n$. Right: in the expansion of Theorem 2.3(4) all $|\alpha_\sigma|$ equal $2^{-n}F^{-n/2}$, and $\|P_Au_\sigma\|^2=\prod_i\frac{1+\mathbf 1[\sigma|_{B_i}=X\cdots X]}2$. So $\Lambda_S(P_Av)\le F^{-n/2}\big(2^{-m}+(1-2^{-m})2^{-1/2}\big)^\ell$, and with $x=2^{-m/2}$,
$$\frac{(x^2+(1-x^2)2^{-1/2})^2}{\frac12(1+x)}=\frac{(1+(\sqrt2-1)x^2)^2}{1+x}\le1,$$
because $2(\sqrt2-1)x^2+(\sqrt2-1)^2x^4\le x$ for $0\le x\le1$, with equality at $x=1$. $\square$

So on this chain the conditional mass of a one-dimensional code grows by a factor $\frac2{1+2^{-m/2}}$ per generator: the accounting of Section 3, one bit per generator, is exact here for $m$ large. By (3) the true extent cost per generator is between $1$ and that factor. The mass bound cannot see which. Sign matters: $Q_g$ with $g=+X^{B}$ removes $u$, while $g=-X^B$ keeps it. If a cluster group has rank at least $2$ one can pick $g$ with $-g$ not of the bad form, but the product of two good generators is bad, so the sign cannot be controlled along a chain.

## 8. Where flatness stops helping

**What flatness gives.** The mass of every code is exponentially small in its rank (Theorem 1.1). The two sides of a balanced Pauli are Clifford images (Proposition 2.1). A $Z$-covered generator costs at most two qubits (Theorem 2.3). A weight-$w$ generator costs exactly $w$ qubits (Proposition 4.1). Every generator costs at most $4.38$ qubits of budget (Theorem 3.1). So the factor $2$ of S2301 is not the true cost, and the answer to "does a block cost a bounded number of qubits" is yes.

**Why that is not enough.** S2301 trades $\frac tr$ blocks against $4r\log_2(2t)$ in the exponent, and with branching factor $\gamma$ it gives $\log_2\xi\le\frac tr\log_2\gamma+O(rL)$. Reading this as "$\gamma=1+\epsilon$ gives $t\approx n^2/(\epsilon L)$" is wrong for $T$, because two caps act before that:

- *Depth.* A chain has at most $n$ proper steps (Theorem 5.1). Lowering the cost per step cannot make the chain longer than $n$.
- *Block size.* A cluster certified by merging at threshold $(2t)^{-1}$ has guaranteed size $1+\frac{\log_2d}{2L}$ in a code of dimension $d$, and a proper code in $\mathcal A_j$ has $\log_2d<n-j$. So the guarantee is at most $1+\frac{n-j}{2L}$.

The output of any chain with these guarantees is at most $\sum_{j<n}(1+\frac{n-j}{2L})=n+\frac{n(n+1)}{4L}$, whatever the cost per block, even cost $1$. Theorem 3.1 is within a factor $2/\beta=8.8$ of this cap. So on $T$ the whole gain of flatness is a constant. The exponent $2$ of S2301 at $T$ is not the factor $2$: it is (depth $n$) times (block $n/L$).

**The exact requirement.** Let $c_j=\chi(\Pi_jv)$ along a chain. Then $\log_2c_0-\log_2c_n=\sum_j\log_2(c_j/c_{j+1})$ with $c_n=1$. So $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ needs, on average over the $n$ steps, a step that removes a fraction $\frac{(2+\epsilon)\ln n}n$ of the rank. At rank $n^{2+\epsilon}$ that is a block of about $n^{1+\epsilon}\log n$ terms, against the guarantee $n/L$. Blocks must be proportional to the current rank; additive blocks only finish the end of a chain, once the rank is near $n^2/L$. On a chain where each generator is balanced for a qubit unused by the earlier generators, Proposition 2.1 gives $c_j\le2c_{j+1}$, so each term of the sum is in $[0,1]$.

**The cap can break in one place.** The block of a generator at depth $j$ is the set of terms fixed by some element of the coset $gA_j$, which has $2^j$ elements. A generator can therefore kill up to $2^j$ clusters at once. S2300 certifies one. Theorem 6.1 bounds what one Pauli fixes in the original list; it does not bound a coset. Clause (4) of Theorem 5.1 bounds generic lists at order $n^2$, not lists with $v$ in their span. So the open step is a *multi-cluster generator*: for a list with $v$ in its span, find an isotropic group $A$ of rank at most $n$ whose elements meet the groups of many clusters with the right signs. Greedy choice of commuting representatives gives one cluster per generator, the same $n\cdot\frac nL$. More needs linear dependencies among representatives, and the sign obstruction: three elements with product $I$ cannot all be negated in $A$.

**What was tried and failed.** (a) A conditional form of Theorem 1.1, $\|P_Hv\|^2\le F^{\mathrm{rk}H-\mathrm{rk}A}\|P_Av\|^2$, is false: $A=\langle-X_1X_2\rangle$, $H=\langle A,Z_1Z_2\rangle$ has ratio $1$. Weight-enumerator form: for subspaces $U\le Y\le\mathbb F_2^n$ the inequality $2^{-\dim Y/2}W_Y(\tau)\le2^{-\dim U/2}W_U(\tau)$, $\tau=\sqrt2-1$, fails at $U=\{00,11\}$, $Y=\mathbb F_2^2$. (b) Keeping every chain $Z$-covered fails when cluster groups are diagonal in one product frame $\sigma\in\{X,Y\}^n$: such groups have no $Z$ letter, and these are exactly the groups without a balanced element. (c) The fold $v=v_++v_-$ with all terms eigenstates of $g$ exists for balanced $g$, from any decomposition of $v_+$, but it costs the factor $2$ in length, the same doubling as $\chi(T^{\otimes n})\le2\chi(\mathrm{cat}_n)$ in S3601, and gives no lower bound.

**Pointers to rounds 12 to 14.** S0014 and the Pauli-pair route are upper-bound constructions. I did not redo them. The symmetry $A_j$ is $\omega K_0$ on qubit $j$, with $K_0=XS^\dagger$ the map of S3601 that sends $E_n$ to $O_n$. It is not used beyond Proposition 2.1 and the remark on $c_j\le2c_{j+1}$.
