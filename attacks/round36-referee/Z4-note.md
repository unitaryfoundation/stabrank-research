# Round 36, Z4 note: the repaired Moebius step for S4115 and S4116

Cards S4115 and S4116 in `cards-Z4/`. Cards outrank this note. Nothing was run; every proof is by hand.

## 1. S4115(2) {#sec-1}

Notation of S4115. N05 records the repair in one line ("the route's argument gives"). This is that argument on $H_{\mathrm{deep}}$, with S4060 for the closure.

Write $T(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$, $U=U_{\le T_*(\mu_0)}$, $\Omega=\Omega_{\mu_0}$, and $C_T^{\mathrm{deep}}=\{x:T(x)=T\}$. Let $\widetilde G=\sum_{l\in H\setminus H_{\mathrm{deep}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{l\in H_{\mathrm{deep}}}\tilde c_l\tau_l\mathbf 1_{A_l}$. Off $U$, $\mathbf 1_{\Lambda_k}=\widetilde G+r_{\mathrm{deep}}$.

*Step 1.* If $x\in\Omega$ and $|T(x)|\le2$ then $r_{\mathrm{deep}}(x)=0$, by clause 1.

*Step 2, local replacement.* Let $T\subseteq H_{\mathrm{deep}}$, $3\le|T|\le\mu_0$. On $C_T^{\mathrm{deep}}\cap\Omega$ we have $r_{\mathrm{deep}}=\sum_{l\in T}\hat c_l\tau_l$, with values in $\varpi^{-(e_{\mathrm{sh}}+2)}R$ by clause 1. Take a maximal nonsingular submatrix $N'$ of the matrix $(\tau_l(x))_{x,l}$, $x$ in the cell, of order $r\le|T|\le\mu_0$. Solving on it loses at most $v_\varpi(d_{\mathrm{top}}(N'))\le s_{\mu_4}(\mu_0)$, and the other rows follow by rank. This is the proof of S4104(1), with $\hat c_l$ for $c_l$ and $e_{\mathrm{sh}}+2$ for $e_{\mathrm{sh}}$. It gives $\tilde f_T=\sum_{l\in T}\tilde c_{T,l}\tau_l|_{A_T}$ with coefficients in $\varpi^{-e_*}R$, equal to $r_{\mathrm{deep}}$ on the cell. On $A_{T,a}$ the phases are real up to constants, and the same step gives $s_{\mathbb R}(\mu_0)$. Put $\tilde f_T=0$ for $|T|\le2$. Nothing here uses $T\subseteq H_{\ge e_{\mathrm{sh}}+3}$; the route's restriction to that set is the error.

*Step 3, recombination.* With $\tilde g_S$ as in the card, and $x\in\Omega$, Moebius inversion on the subsets of $T(x)$ gives $\sum_{S\subseteq T(x)}\tilde g_S(x)=\tilde f_{T(x)}(x)=r_{\mathrm{deep}}(x)$, using Step 1 when $|T(x)|\le2$. All $S\subseteq T(x)$ have $|S|\le\mu_0$ and $A_S\ni x$. This is the identity of S2102, S4104(2) from size 3 on.

*Step 4, closure.* Put $G=\widetilde G+\sum_{\dim A_S>T_*(\mu_0)}\tilde g_S\mathbf 1_{A_S}$. Every term has a coefficient in $\varpi^{-e_*}R$: shallow pieces are in $\varpi^{-e_{\mathrm{sh}}}R$, exchanged ones in $\varpi^{-(e_{\mathrm{sh}}+2)}R$, and $\tilde g_S$ is a sum of terms from Step 2. Every support has dimension $>T_*(\mu_0)$. Let $\mathcal F=\{A_l\}_{l\in L}\cup\mathcal F_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}},[3,\mu_0],T_*(\mu_0))$. A point off $\bigcup\mathcal F\cup E_{\mathrm{ov}}$ lies in $\Omega$, and every $S$ with $\dim A_S\le T_*(\mu_0)$ misses it, so $G(x)=\widetilde G(x)+r_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)$, on and off the layer. S4060 with $e=e_*$, whose threshold is $T_*(\mu_0)$, gives the first inequality; the second is $|\mathcal F_{\mathrm{lo}}^{\max}|\le\sum_j\binom{|H_{\mathrm{deep}}|}j$.

For $e_*=e_{\mathrm{acell}}^*(\mu_0)$ use the sub-flats $A_{S,b}$: there are at most $2^{|S|-1}$ for each $S$, they refine $A_S\cap A_{T,a}$ (S4104, Description (c)), and those of dimension $\le T_*(\mu_0)$ go into $\mathcal F$.

At $\mu_0=2$ there is no $S$, $G=\widetilde G$, and this is S2343 plus S4060 at $e=e_{\mathrm{sh}}+2$. $\square$

Example E3 of N05 does not contradict this: there $S=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$ carries the discrepancy.

## 2. S4116(1c) {#sec-2}

Let $T=\{l_1,l_2,l_3\}\in\binom{H_{\ge3}}3$, $d=\dim A_{123}>T_*+\lceil\log_2M\rceil+8$, and $\dim(A_{123}\cap A_l)\le T_*$ for $l\in H_{\ge3}\setminus T$. Let $\mathcal S=\mathbb C\setminus\varpi^{-2}R$, which is $\mu_4$-invariant, and let $P$ be the indicator of $r_T\in\mathcal S$ on $A_{123}$. By S2620(1), $\deg P\le6$.

At $x\in A_{123}$ off $U_{\le T_*}$ and off every $A_l$, $l\in H_{\ge3}\setminus T$, the active pieces of $H_{\ge3}$ are exactly $T$. Since $\hat c_l=0$ off $H_{\ge3}$ at $e_{\mathrm{sh}}=0$, $r_{\mathrm{deep}}(x)=r_T(x)$, and $r_T(x)\in\varpi^{-2}R$ by S4115(1). So $\mathrm{supp}\,P$ lies in a union of at most $M$ sets of size $\le2^{T_*}$. If $P\not\equiv0$, S2620(3) gives $|\mathrm{supp}\,P|\ge2^{d-6}>M2^{T_*}$, a contradiction. Hence $r_T\in\varpi^{-2}R$ on all of $A_{123}$.

The route's depth "$\le4$" is $2+a_{\max}\le4$ with $a_{\max}\le2$ from S0183, on the span of three stabilizer states; S0425 alone gives $4$, hence depth $6$ (N05). By the correction of S2421(3) in N02, the states may live on subflats of $A_{123}$. So S4116 says "$R$-combination of stabilizer states of the span" and does not say "on the single flat". This does not affect clause 2 of S4115, whose web uses $\tilde f_T$ of Step 2 above. $\square$
