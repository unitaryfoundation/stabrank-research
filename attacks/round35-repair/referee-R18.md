# Referee R18 (round 35)

Batch: S3162, S3163, S3164, S3165, S3166, S3167 (route 44); S3180, S3181, S3182, S3183 (route 45).

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3162 | Wrong | no | Classification proved, but the displayed $\varpi^{-1}(\dots)$ forms of $c_1,c_3$ are false for $\varpi=1+i$ (off by the unit $-i$); explicit $A=\mathbb F_2$ example. Rest holds. |
| S3163 | Minor | yes | All clauses hold. At $\rho=2$ the cited S3161(3), S2781(3) do not cover a subflat with complex $\hat c$; a two-line atom argument repairs it. Needs only $I\subseteq T$. |
| S3164 | Overclaimed | unknown | (1), (2), support bound in (3) proved. Final $\dim A_T$ bound drops the route's hypothesis $2^{T_*-2}>D_k(d_{\mathrm{cut}}(1)+1)$, without which $D_k(d)$ is not absorbed. |
| S3165 | Correct | yes | Every clause checked; hull codim $\ge2$, telescoping partition, anchor hyperplane are elementary and follow from S2420, S2842, S2881, S2483, S3163. |
| S3166 | Wrong | no | (2c): at $e_{\mathcal K}=e_{\mathrm{sh}}+4$, $\tau_1=\tau_2$ is allowed; explicit $n=14$, $k=2$ decomposition has a point of $\Delta_3$ in the cell. Also $s_{\mathbb R}\le6$ contradicts $s_{\mathbb R}(8)=10$. |
| S3167 | Wrong | no | First inequality of (1) false: Fourier expansion on hyperplanes $a^\perp$ has constant phases, so $\Delta^{\mathrm{red}}=\mathcal F^{\mathrm{red}}=\emptyset$, $L=\emptyset$; gives $\binom{20}{3}\le0$. Clause (2) unproved; $T_*(3)$ wrong. |
| S3180 | Correct | yes | Linear algebra of $M_W$, the dimension identity, quotient code, and pigeonhole all verified line by line. |
| S3181 | Overclaimed | no | Dichotomy and branches proved. "$\chi(D^n_k)=M$" and the B2 bound on $\chi$ need $M=\chi(D^n_k)$, not assumed; $n=14$ example with $\pm\mathbf 1_{\mathcal Q}$ fails. Proof gives the bound for $M$. |
| S3182 | Wrong | no | Regime III first term $\frac1\mu\sum_l|\Lambda_k^{(\ge1)}(W_l)|$ is false and unproved: $k=2$, $s_0=4$, $\mu=3$ example gives $3\le1$. Clause (1), Regimes I, II and other terms hold. |
| S3183 | Wrong | no | (1) and the $g_{\mathrm{full}}\equiv0$, $r_{\mathrm{eff}}=r$ cases proved. Deep-web $r_{\mathrm{eff}}=0$ case false: phantom deep pair on $B$, $n=30$, gives $\dim E_{\ker}=27>15$. |

## Notes per card

### S3162

Checked: circle step (1), the bijection $\psi_1\leftrightarrow\psi_2$, rank $\rho\in\{1,2\}$, the three pair types in (2) (both opposite impossible; both adjacent reduces by permuting), $\ell$ from the $i$-exponent parity, $r_{ij}=0$, $c_1/c_3=-i\bar\eta_1$, $|c_1|=|c_3|=|c_2|/\sqrt2$, $e_1=e_3=e_2+1$. All right; the proof derives $2c_1\eta_1=-(1-i)c_2\eta_2$ and $-2c_3=(1+i)c_2\eta_2$.
At fault: the two extra equalities in the Regime II display. With the ledger's $\varpi=1+i$ (S2342, in `uses`), $\varpi^{-1}=(1-i)/2$, so $\varpi^{-1}(-i\bar\eta_1\eta_2)=-\frac{1+i}{2}\bar\eta_1\eta_2\ne-\frac{1-i}{2}\bar\eta_1\eta_2$ and $\varpi^{-1}\eta_2=\frac{1-i}{2}\eta_2\ne-\frac{1+i}{2}\eta_2$. Both are off by the unit $-i$.
Counterexample: $A=\mathbb F_2$, $\tau_3=1$, $\tau_1=(-1)^x$, $\tau_2=i^x$, $c_2=1$, $c_1=-\frac{1-i}{2}$, $c_3=-\frac{1+i}{2}$, $\eta_1=\eta_2=1$. The relation holds at $x=0,1$, yet $c_3\ne\varpi^{-1}$ and $c_1\ne\varpi^{-1}(-i)$.
Repair for a successor: $c_1=\varpi^{-1}(-\bar\eta_1\eta_2)c_2$, $c_3=\varpi^{-1}(-i\eta_2)c_2$ (these do follow). The sealed forms hold only for $\varpi=-1+i$. No other clause is affected.

### S3163

Checked: (1) restriction and superset chains; (2) index set $I$ of size $\rho$ from a minimiser, S2620(1),(3) on $I$ for the degree and RM bound, S2303(2) on $F\cong\mathbb F_2^d$ for $\rho\ge3$, nowhere-vanishing at $\rho=1$; $\psi_{\mathrm{rel}}$ is non-decreasing, so the last inequality holds; (3) S2621(1), S2420(1), Kraft count ($|L|2^{T_*}\le2^{d-\psi-2}$, $D_k(d)<2^{d-\psi-2}$, so $|U_T^H|>2^{d-\psi-1}$; flat-closure gives codim $\ge1$).
Slip repaired: at $\rho=2$ the route cites S3161(3) (only on $A_T$) and S2781(3) (only $c_l\in\mathbb Q(i)$), while here $F$ is a subflat and $\hat c\in\mathbb C$. Repair: $g|_F=0$ iff $\overline{\tau_{l_1}}\tau_{l_2}=-\hat c_1/\hat c_2$; this is empty or one atom $\{\lambda=a,q=b\}$ of a non-constant ratio, of density $\le3/4$. Field of coefficients plays no role.
Note: S3160(2) asserts $I_F(T)\subseteq T_{\mathrm{red}}$, which its proof does not give (the minimiser lies in $T$), and which fails: $T=\{u,v,p,q\}$, $\{p,q\}$ phantom, $c_u\tau_u+c_v\tau_v=\hat c\tau_p$ as in S3162 Regime II. S3163 needs only $I\subseteq T$, $|I|=\rho$, so it is unaffected if S3160 is repaired that way.

### S3164

Checked: (1) $\mu_4$, $R^\times$ invariant, S2620(1),(3), S2621(1) (with $\rho_{\mathrm{eff}}=0$ the polynomial is $0$); (2) (a), (b), (c) ($\varpi^{e_{\max}}g\equiv|\text{top shell}|\pmod\varpi$, and $H_{\mathrm{deep}}$ has $e_l\ge1$); (3) the two-sided support bound: $A_T\cap A_{l'}=A_{\overline{T\cup\{l'\}}^H}$ and supp lies in $\Lambda_k\cup U_{\le T_*}\cup U_T^H$.
At fault: the final "so $\dim A_T\le d_{\mathrm{cut}}(|T|+1)+\dots$". Route Thm 5.1(3) has the hypothesis $2^{T_*-2}>D_k(d_{\mathrm{cut}}(1)+1)$ (also in S2622(2)); the sealed card drops it. Without it the term $D_k(d)$ cannot be absorbed: $2^{d-3(\rho-1)}\le D_k(d)+\dots$ is vacuous when $k\ge d/2$, $\rho\ge2$. With it the bound follows ($D_k(d)<2^{d-3(\rho-1)-1}$ via $D_k(d+1)\le2D_k(d)$). I found no counterexample, so the dropped hypothesis is an overclaim, not a refutation.

### S3165

Checked every clause. (1) $\Omega_T^\circ\subseteq F_*\cap\Lambda_k$, S2420(1); S2623(1) count over $|\Omega_T^\circ|$ sharpens as said; S3163(2) on $F_*$ with $g(x)=1$ at $\Omega_T^\circ$. Codim $\ge2$: $F_*\subseteq A_{l'}$ or a hyperplane puncture would confine $\Omega_T^\circ$ to a proper subflat of its own hull (S2842(2)); covers $L$ too, as $\Omega_T^\circ$ avoids $U_{\le T_*}$. (2) $A_{T'}\subseteq U_T^H$ so $\Omega_T^\circ\cap A_{T'}=\emptyset$; S2881(1) partition; $c\ge2$ on $F_*$ from (1) via any $l'\in T'\setminus T$; anchor hyperplane from a violated equation; rank from S3163(1). "Relative codimension" presupposes $A_{T'}\cap F\ne\emptyset$; read so.

### S3166

(1), (2a), (2b), first half of (2c) proved: S2880(1),(2) give $r_{\mathrm{deep}}\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ off $U_{\le T_*}$ and a common $e_{\mathcal K}$.
At fault, (2c) second half. Proof: "reducing modulo $\varpi^2$ gives $\tau_{l_1}+\tau_{l_2}=0$". But $v(\tau_{l_1}+\tau_{l_2})\ge2$ also allows $\tau_{l_1}=\tau_{l_2}$ ($v(2)=2$); one needs $e_{\mathcal K}\ge e_{\mathrm{sh}}+5$.
Counterexample ($e_{\mathrm{sh}}=0$, $n=14$, $k=2$, $\mu_0=2$, $T_*=11$): $L$ = the 91 singletons of $\Lambda_2$ with coefficient 1. $W=\{x_{14}=0\}$, $W_0=W\cap\{x_{13}=0\}$. $l_1$: $\varpi^{-4}\mathbf 1_W$; $l_2$: $\varpi^{-4}(-1)^{x_{13}}\mathbf 1_W$; $l_3$: $\varpi^{-2}\,i\,\mathbf 1_{W_0}$. These sum to $0$ since $\varpi^{-4}=-1/4$, $\varpi^{-2}i=1/2$. The 2-cell on $W\setminus W_0$ gives $\mathcal K=\{l_1,l_2\}$, $e_{\mathcal K}=4$. For $T=\{l_1,l_2,l_3\}$, $T^{\mathrm{red}}_{\mathrm{deep}}=\{l_1,l_2\}$; at $x=0$: $r_{\mathrm{deep}}(0)=2\varpi^{-4}=-1/2\ne0$, $0\in\Delta_3$.
Also (3): "$s_{\mathbb R}(\mu_0)\le6$ for $\rho\le8$" contradicts $s_{\mathbb R}(8)=10$ (S2221(1)), $s_{\mathbb R}(7)=8$ (S2260). The bound $6$ belongs to $a_{\max}$ and $r(V,V^{\mathrm{acell}})$, not to $s_{\mathbb R}$. The degree bound in (3) is fine.

### S3167

At fault, the first inequality of (1). Take $f=\mathbf 1_{\Lambda_k}$, $k\ge1$. Since $f(0)=0$ and $\chi_a=2\cdot\mathbf 1_{a^\perp}-1$: $f=\sum_{a}2\hat f(a)\mathbf 1_{a^\perp}$, dropping zero terms ($0^\perp=\mathbb F_2^n$). All pieces are subspaces of dimension $\ge n-1$ with constant phases. Take $k=3$, $n=20$: $T_*(2)=18$, so $L=\emptyset$. Constant phases force $\rho_{\mathrm{eff}}\le1$ on every cell, so $\Delta^{\mathrm{red}}_{\mu_0+1}=\emptyset$ and $\mathcal F_{\mathrm{lo}}^{\max,\mathrm{red}}=\emptyset$. With $E=\emptyset$ the inequality says $\binom{20}{3}\le0$. Same for $k=5,7$ and any $\mu_0$ once $T_*(\mu_0)\le n-2$.
Source: route Thm 6.2(1) omits the points with $\rho_{\mathrm{eff}}=1$, $|T^{\mathrm{red}}_{\mathrm{deep}}|\ge\mu_0+1$, $r_{\mathrm{deep}}\ne0$. These leave $\Delta^{\mathrm{red}}$ but are not covered. Also $\rho_{\mathrm{eff}}$ is taken on $A_T$, so any $x$ with $A_{T(x)}=\{x\}$ leaves automatically.
(2): the same example meets the hypothesis with $\delta=1$, so for arbitrary decompositions (2) would give $\chi(D^n_k)=\Omega((n/\log n)^k)$ unconditionally: unproved, and the step from $|L|$ to $\chi$ also needs $M=\chi$, which the setting does not assume. $T_*(3)=a_N-1+18$ at $k=7$ disagrees with S2624: $\bar e(3)\ge2$ gives $a_N-1+25$.
The second inequality of (1) is correct (S3165(1), S2623(1)), with $\operatorname{Ov}^{\mathrm{red}}$ undefined in the card.

### S3180

Checked every clause directly. (1) $M_W$ of rank $c$: distinct non-zero columns span $\mathbb F_2^c$, so $c\le q_{\mathrm{nz}}\le\min(s_0-s_0^{\mathcal Q},2^c-1)$; $\dim G_{\mathrm{sym}}=s_0^{\mathcal Q}+d_{\mathrm{pair}}=s_0-q_{\mathrm{nz}}$; $G_{\mathrm{sym}}=\ker\pi\le\ker M_W$ (S2720(1)), so the quotient has dimension $(s_0-c)-(s_0-q_{\mathrm{nz}})$, in a code with distinct non-zero check columns (distance $\ge3$). (2) Pigeonhole; $q_{\mathrm{nz}}\ge1$ as $c\ge1$, and $s_0-s_0^{\mathcal Q}\ge s_0-s_1+1$ on the second branch.

### S3181

(1) S2620(1),(3) and S2303(2) (via S2545(3)); support inclusion by evaluating off $L\cup F_{\mathrm{prop}}$. (2) Kraft count: $\sum_{l\in F_{\mathrm{prop}}}2^{-c_l}>2^{-\psi_*-1}$. B1: $\mathcal Q'\subseteq W_{l'}$. B2: $i_*\notin C_0$, else $0\in W_{l'}$; $|e_{i_*}+z|=1+|z|$. B3 from S3180(2), S2722(2). The cases are exhaustive. All proved.
At fault: "$\chi(D^n_k)=M$" in Branch A and "giving $\chi(D^n_k)\ge\dots$" in B2. The setting takes any decomposition; the proof gives $M\ge\chi(D^{s_0}_k)+r$, resp. $M\ge\chi(D^{s'_0}_{k-1})+r+1$. Example: $n=s_0=14$, $k=T_*=2$, the 91 singletons plus $\mathbf 1_{\mathcal Q}$, $-\mathbf 1_{\mathcal Q}$. Then $r=2$, $\psi_*(2)=3$, $2^{10}>91+91\cdot4$, $g\equiv0$, and $M=93$ while $\chi(D^{14}_2)\le91$; the display reads $\chi\ge\chi+2$.
So the clause holds only with the added hypothesis $M=\chi(D^n_k)$ (S2884(2) has the same phrase). I class this as an overclaim, not a refutation, since the proof is right once that hypothesis is added. A successor should write $M$ in place of $\chi(D^n_k)$.

### S3182

(1) All proved: $C_0(W_T)=\bigcap_lC_0(W_l)$ on $W_T\ne\emptyset$; (1a), (1b) De Morgan; (1c) $e_{i_*}\in W_l$, then $l\in T^{(0)}$ gives $i_*\in C_0(W_l)$ and $l\in T^{(\ne0)}$ gives $i_*\notin C_0(W_l)$. $R_k$ is the $m\ge2$ sum in S2722(2),(3). Regime I and II double counts hold, with $\mathcal T_t^{(1)}$ as in S2726. Regime III second and third terms hold.
At fault: Regime III first term $\frac1\mu\sum_l|\Lambda_k^{(\ge1)}(W_l)|$. By (1b) $y$ lies in $\Lambda_k^{(\ge1)}(W_l)$ for at least one $l$, not $\mu$ of them; the route never proves it.
Counterexample: $k=2$, $s_0=4$, $\mu=3$, $W_a=\mathcal Q$, $W_b=\{y_4=0\}$, $W_c=\{y_1+y_2+y_3=0\}$, no low pieces. $\operatorname{Ov}_3\cap\Lambda_2=\{1100,1010,0110\}$, all in Regime III ($C_0(W_{abc})=\emptyset$). But $\Lambda_2^{(\ge1)}(W_a)=\Lambda_2^{(\ge1)}(W_b)=\emptyset$, $|\Lambda_2^{(\ge1)}(W_c)|=3$. The bound says $3\le1$.

### S3183

(1) Proved: S2761 inside $\mathcal Q$. (2) Proved for $r_{\mathrm{eff}}=r$ and for $g^H_{\mathrm{full},\mathcal Q}\equiv0$: $g_T(y_0)=1$, supp on $E_0$ lies in $\{y_0\}\cup U\cup\bigcup(E_0\cap W_{l''})$, $1+|L|+|H_{\mathrm{prop}}\setminus T'|\le M$, so $\dim E_0\le d^{\mathrm{SL}}_{\mathrm{cut}}(|T'|;r_{\mathrm{eff}})-2$; the caps and S2722(2),(3) follow.
At fault: $r_{\mathrm{eff}}=0$ "when working on $H^{\mathrm{deep}}_{\mathrm{prop}}$". The route needs $g^{\mathrm{prop,deep}}_{T'}(y_0)\notin\varpi^{-e_{\mathrm{sh}}}R$, but at a deep cell point this sum is integral, and off the layer the deep sum need not vanish.
Counterexample: $k=T_*=2$, $e_{\mathrm{sh}}=0$, $n=s_0=30$, $\mu_0=2$, $y_0=e_1+e_2$, $G=y_0+\langle e_3,e_4,e_5\rangle$, $B=\{y_{30}=0\}$. Pieces: $\mathbf 1_z$ for $z\in\Lambda_2\setminus\{y_0\}$; $\mathbf 1_G$; $-\mathbf 1_z$ for $z\in G\setminus\{y_0\}$; $\varpi^{-1}\mathbf 1_B$, $-\varpi^{-1}\mathbf 1_B$. $M=444$. On $H^{\mathrm{deep}}_{\mathrm{prop}}=\{l_1,l_2\}$, $T'=\{l_1,l_2\}$ is active at $y_0$, no supersets, $g^{\mathrm{deep}}_{\mathrm{full}}=0$. Claim: $\dim E_{\ker}\le2+3+11-1=15$. Actual: $27$. (Add $\pm\mathbf 1_{\mathcal Q}$ if $r\ge1$ is wanted.)
