# Referee batch N88

Referee: Claude (Opus 5.5), round 36. Date 2026-10-30. Cards: S3825, S3826, S3832, S3842, S3845, S3848, S3878, S3888. Every verdict below was written before any History section was read. The only referee file opened was R12, the proof pointer of S3888.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3825 | Correct | yes | $r\ge w_0(\bar A)\ge2$ and $j+2p+r=3$ leave only $(j,p,r)=(1,0,2),(0,0,3)$; this gives the identity, and $w_{\min}\ge3$ kills $N_2^{\mathrm{odd}}$. |
| S3826 | Correct | yes | S3825 with S2721(3) at $s_1=0$ and S2561(2) at $r=3$; the algebra sums exactly to $s_{\max}(n-s_0)(n+2s_0-1)/6$. |
| S3832 | Correct | yes | S2243 at $T_1$, drop low pairs, S4170(3) with $e=4$, $a=a_N$, exception $E=U^{\mathrm{pair}}\cup E_{\mathrm{ov}}$, then subadditivity. The note's S0052 citation is covered by S4170. |
| S3842 | Correct | yes | S3841 on the hull, S2621(1) off the punctures, S4090(1) for the layer, union bound; the codimension-2 and Kraft steps were rechecked. |
| S3845 | Minor | yes | Main bound is a term count. The $m=4$ factor 4 needs S2943(2), stated for normalized phases; normalization moves only $\kappa_l$, not $\lambda_l$, so $A_{T,a}$ and the fibres are unchanged. |
| S3848 | Correct | yes | Tier step mod $\varpi^3$ rechecked: lower pairs land in $\varpi^{\delta_j+1}R$, $e_{2j}\ge e_{\mathrm{sh}}+3$ follows from the gaps, each stated congruence closes its tier, and clause 3 follows. |
| S3878 | Correct | yes | Sign matrix with 3 columns has invariant factors dividing $(1,2,2)$, so $f_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$; hulls of the two slices are disjoint; pointwise case split at $|T_{\mathrm{deep}}(x)|\in\{0,2,3\}$ holds. |
| S3888 | Correct | yes | S3020(1) against the size hypotheses forces $g\equiv0$; S4119(2) at $F=\mathcal Q_T$ gives the slicing bound; restriction to $\mathcal Q_T$ with $s_{\mathrm{full}}$ pieces dropped gives the rank bound. |

## 2. Clauses that stand

No card is below Minor, so every clause of all eight cards stands.

## 3. `uses` corrections

- S3825, S3826, S3832, S3845, S3848, S3888: none.
- S3842: none needed. S0001 is definitional only.
- S3878: `uses` is right. The Description says "By [[S2401]]" where the step is S4080(5); the card already lists S4080.

## 4. Notes

**S3825.** Each $x\in A\cap\Lambda_3$ has odd-class word $u\in\bar A$ of weight $r\ge w_0(\bar A)\ge2$ (S2561), and $w_0\ge2$ follows from $0\notin A$, $s_b=0$ (S2721(1)). So $2p=3-j-r\le1$ and $p=0$. S2700(2) at $s_b=0$ gives the identity, with $P_b=N_2^{\mathrm{odd}}$ since $b\ne0$ makes $v\ne w$. S2700 assumes $n\ge3$; the direct count $(j,r)=(1,2),(0,3)$ needs no such range, and at $n\le2$ both sides are $0$. Tests: $A=\{111\}$ gives $1=0+1$; $A=\{110,111\}$ gives $1=1\cdot1+0$.

**S3826.** $s_0\cdot\frac{s_{\max}}2(n-s_0)+\frac{s_{\max}}3\binom{n-s_0}2=s_{\max}(n-s_0)\frac{3s_0+n-s_0-1}6$. The bound $3N_3^{\mathrm{odd}}\le s_{\max}\binom{n-s_0}2$ counts transversal triples through pairs. $s_{\max}\ge1$ holds as $b\ne0$. Tight at $A=\{111\}$.

**S3832.** Off $E$ one has $x\notin U_{\le T_1}$, $x\notin\mathrm{Ov}_3$ and $x$ in no dropped $A_P$, so $W(x)=\widetilde G(x)=\mathbf 1_{\Lambda_k}(x)$. I rederived S2243(2): with $\zeta=\bar\tau_1\tau_2$ on the good set, one value gives coefficient $c_1+c_2\zeta_0\in\varpi^{-2}R$; two values give $c_1,c_2\in\varpi^{-4}R$ as $v(\zeta-\zeta')\le2$. All pieces of $W$ have $\dim>T_2\ge T_*$ and $v\ge-4$. $T_*\ge a_N-1+\frac72k$, so S4170(3) gives $N\le h_E(k)$ directly, with no point pieces needed. S0047 gives $h_{U^{\mathrm{pair}}}(k)\le|L_{T_1}|D_k(T_1)+\binom{|H|}2D_k(T_2)$. The note names S0052, refuted only at $k=1$; here $k\ge2$.

**S3842.** On $F\subseteq A_{T,a}$, S3841 with $\mathcal S=\mathbb C\setminus\{0\}$ gives degree $\le2(m-1)$, and $g(x_*)=1$ at $x_*\in\Omega$ makes it non-zero. A point of $F$ off $\Lambda_k$, off $U_{\le T_*}$ and off all $A_l$, $l\in H\setminus T$, lies in $(C_T^H\setminus U_{\le T_*})\setminus\Lambda_k$, so $g=0$. Codimension: $\Omega$ avoids $A_l$, so a puncture of codimension $0$ or $1$ would put $\Omega$ in a proper subflat of its hull. Kraft: $D_k(d)<X/4$ and $|L|2^{T_*}\le X/4$ with $X=2^{d-2(m-1)}$. If every codimension were $\ge2(m-1)+\lceil\log_2|H\setminus T|\rceil+1$, the sum would be $\le2^{-2(m-1)-1}$, a contradiction, so the sealed bound holds with room. At $L=\emptyset$ the sealed $\log_2$ term is undefined; the Description's reading is right, and the claim is easier there.

**S3845.** Repair: replacing $\tau_l$ by $\omega_l\tau_l$, $\omega_l\in\mu_4$, changes $\kappa_l$ only, so $\lambda_l$, $W_T$, $\Omega_{T,a}^\circ$, $F_*$ and depths are unchanged, and S2943(2) bounds $|W_T^{\mathrm{act}}|$ with no normalization assumed. I rechecked the cap with arbitrary units. Type $(4)$: the sum lies in $\varpi^2R$, so the number of $\pm i$ among $u_j\tau_j$ is even, which fixes an affine hyperplane of $W_T$. Types $(2+2)$, $(2+1+1)$: $u_1\tau_1+u_2\tau_2$ has forced class mod $\varpi^2$, so $b_{12}$ is fixed; $e_1\ge e_{\mathrm{sh}}+2$ is automatic. A realized $T$ not of Type $(4)$ is one of these by the even-leader law (S2400(1)).

**S3848.** Multiply the tail by $\varpi^{e_{2j}}$. Lower tiers: pair sum in $\varpi R$ times $\varpi^{\ge\delta_j}$ lies in $\varpi^3R$. So $\tau_{2j-1}+\tau_{2j}\in\varpi^3R$ and $\tau_{2j}=-\tau_{2j-1}$ ($v(1+\zeta)=\infty,2,1,1$). Then $(c_{2j-1}-c_{2j})\tau_{2j-1}\in\varpi^{-e_{\mathrm{sh}}}R$ by the stated congruence, and induction runs. Well-posed: $e_{2j}\ge e_{\mathrm{sh}}+3$ for $j\le m-1$, so $\equiv_{\mathrm{sh}}$ applies. Clause 3: same class gives $\tilde c_{2j-1}-\tilde c_{2j}=c_{2j-1}-c_{2j}$; at bottom depth $\le e_{\mathrm{sh}}+2$, $\tilde c=c$. Only $T$ is active at $x$ and $x\notin U_{\le T_*}$, so $\widetilde G_H^{(2)}(x)=\mathbf 1_{\Lambda_k}(x)$. Case $m=1$ checked.

**S3878.** S4080(5) makes $\lambda_{l_1}\oplus\lambda_{l_2}$ constant on $\Omega_T^\circ$, so every point of $\Omega_T^\circ$ lies in one slice, and both parities are constant on each hull. Smith over $\mathbb Z_{(2)}$: $2\times2$ minors of $\pm1$ matrices are in $\{0,\pm2\}$, $3\times3$ in $\{0,\pm4\}$, so $(d_1,d_2,d_3)$ divides $(1,2,2)$, including rank $<3$. The target $\bar\tau_{l_1}t_{\mathrm{deep}}$ is in the column span, witnessed by $(c_l\eta_l)$. Take $f_l=\bar\eta_lz_l$. If $x\in F_*(T,a)$ off $U_{\le T_*}\cup\mathrm{Ov}_4$, then $T_{\mathrm{deep}}(x)=T$ and $x\in\Omega_{T,a}^\circ$, so one correction applies, exactly when $T_{\mathrm{deep}}(x)$ has size 3. S2343 normalizes phases; $\varpi^{-(e_{\mathrm{sh}}+2)}R$ is $\mu_4$-stable, so nothing changes.

**S3888.** $T\subseteq\mathrm{cl}_{\mathrm{fc}}(T)=F_{\mathrm{full}}(\mathcal Q_T)\subseteq H$ as $s_0>T_*$, so $s=s_{\mathrm{full}}$ and $s_{\mathrm{full}}\ge1$ is automatic. $2^{s_0-\psi_*-1}>\binom{s_0}k\ge1$ gives $d\ge\psi_*(s)\ge\psi_*(\rho,r)$, which S3020(1) needs and the Description omits. Support $<2^{s_0-\psi_*-1}+M2^{s_0-\psi_*-\lceil\log_2M\rceil-2}<2^{s_0-\psi_*}$, a contradiction. S4042 gives $|\mathcal Q_T\cap\Lambda_k|=\binom{s_0}k$, and S4119(2) is the second clause. Rank: the restriction uses at most $M-s_{\mathrm{full}}$ Clifford pieces on $\mathbb F_2^{s_0}$. This gives $M\ge\chi(D^{s_0}_k)+s_{\mathrm{full}}$ for every $M$, so the hypothesis $M=\chi(D^n_k)$ only names the left side. My count agrees with R12 on S3028(1).

## 5. Flags outside the batch

- S2943: its sealed text cites S2344 and S2683, and its `uses` lists neither; not chased.
- S2943(2): Type $(4)$ cap appears to hold already at $e=e_{\mathrm{sh}}+2$ (S3845 note); the card's depth hypothesis looks one stronger than needed.
- `attacks/round35-repair/W2-C-note.md` and `W2-D-note.md` still argue through S0052; S4170 is the citation. Text only.
- S3870, a definition card, has theorem S3000 in `uses`, so S3878's effective status inherits S3000.
