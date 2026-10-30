# Round 35 referee R12

Batch: S3004, S3005 (route 36); S3020, S3021, S3022, S3023, S3024, S3026, S3027, S3028 (route 37).

## Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3004 | Wrong | no | Clause 1 correct. Clause 2 false under S2883(2) core-regularity: phantom hub with $U(F)=\emptyset$, $F\cap\Lambda_k\ne\emptyset$. The parenthetical sufficient condition is false too (3-term null relation). |
| S3005 | Overclaimed | no | Inequality (1) drops S3004-absorbed cells with no cost term; $\Omega((n/\log n)^3)$ does not settle S0351 ($\Omega(n^3)$). First implication of (2) follows from S3000(3). |
| S3020 | Correct | yes | Degree from S2620, sparsity from S2303(2) on a $\rho$-term basis, counting and averaging checked; clause 3 is a numeric comparison with S2622(2) and S2882(3), and it holds. |
| S3021 | Minor | yes | Clauses correct. For $\dim F\le T_*$ read $L(F)$ as $\mathcal{A}(F)\setminus F_{\mathrm{full}}^H(F)$, or $\lvert L(F)\rvert+\lvert F_{\mathrm{prop}}^H\rvert\le M-s$ fails. Slicing on $F$ needs S0052 for a general set, which its proof gives. |
| S3022 | Correct | yes | Budget induction checked with skipped $s$ values and overshoot $s_r>\mu_{\max}$; forced Outcome (a) uses $2^{\dim F_r}>M2^{T_*}$, which the hypothesis gives; outer-coset bookkeeping holds. |
| S3023 | Gap | unknown | Clauses (1), (2a), (2c) hold. (2b): $a_{\max}$ is measured against $L_S(V)$, whose rays may be proper subflats, so "rays of dimension $d$ and depth $\le e_{\mathrm{sh}}+a_{\mathrm{full}}(F)$" fails; explicit $\rho=4$ example. |
| S3024 | Correct | yes | (1) is S2620(1) plus S2883(1); (2) is induction on $j$, then a lattice statement per block; the $\Delta\rho_j\le3$ slicing uses only the rays of S3023(2a), not the faulty (2b). |
| S3026 | Wrong | no | Clauses (1), (2) correct with root convention $F_{\mathrm{prop}}^{\mathrm{deep}}(F_{\mathrm{root}})=H_{\mathrm{deep}}$. Clause (3) false: $g_J\equiv0$ does not remove discrepancy; a 3-term null relation puts an $(n-2)$-flat in $\Delta_3^{\mathrm{out}}$. |
| S3027 | Overclaimed | unknown | Inheritance and clause (2) correct. The threshold formula in $a_{\mathrm{full}}(\Delta\rho_i)$ goes beyond S3024(2), which gives slicing only for $\Delta\rho_i\le3$, and "which is $T_*+3$" does not match the formula. |
| S3028 | Wrong | no | (1), (3) correct. (2) false as sealed: $\Delta F_1$ omits $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_0)$; all-character decomposition plus a null pair gives $\binom{n_1}{k}\le0$. Definition slip: with S3024's $\Delta F_1$ the clause holds. |

## Notes

### S3004

Clause 1: correct. $x\in F_q$ in a cell forces $T=\{l_{1,q},l_{2,q},l_3\}$; $A_{T,a}\ni x$ gives $\dim A_T\le T_*+2\le T_*^{\mathrm{sub}}$.
Clause 2, parenthetical. $e_{\mathrm{sh}}=0$, $F=\mathbb{F}_2^n$, $f=x_1$. Add to $\sum_{x\in\Lambda_k}\delta_x$ the null relation $\varpi^{-3}(\mathbf{1}_F+(-1)^f\mathbf{1}_F-2\cdot\mathbf{1}_{f=0})=0$. Then $H_{\mathrm{deep}}=\{l_1,l_2,l_3\}$, $\mathrm{Ov}_4=\emptyset$, $F\cap\Lambda_k\ne\emptyset$, $F_{\mathrm{full}}^{\mathrm{deep}}(F)=\{l_1,l_2\}$, but $g_{\mathrm{full},F}^{\mathrm{deep}}=2\varpi^{-3}\notin R$ on $x_1=0$: the S2883(2) hypothesis fails.
Clause 2, conclusion. Core-regular means the S2883(2) hypotheses (S2887 leaf, S2889(2)). Take $r=T_*^{\mathrm{sub}}+1$, $F=\{x_1=x_2=0\}$, $A_1=\{x_2=0\}$, $A_2=\{x_1=0\}$, null relation $\varpi^{-3}(\mathbf{1}_{A_1}-\mathbf{1}_{A_2}-\mathbf{1}_{F+e_1}+\mathbf{1}_{F+e_2})=0$. For $x\in\Lambda_k$ pick an $r$-flat $B_x\ni x$, inside $F$ if $x\in F$, disjoint from $F$ otherwise, and expand $\delta_x$ as $2^r$ characters on $B_x$ with coefficients $2^{-r}$. All pieces have $\dim>T_*^{\mathrm{sub}}$, so $L_{T_*^{\mathrm{sub}}}(F)=\emptyset$; $g_{\mathrm{full},F}^{\mathrm{deep}}=0$; $\dim F=n-2$ is large. So $F$ is core-regular, $U_{\le T_*^{\mathrm{sub}}}(F)=\emptyset$, $F\cap\Lambda_k\ne\emptyset$; both displayed conclusions fail. S2883(2) itself survives through its $\Delta_3$ term, which the route drops.
Route's error: "$\mathrm{Ov}_4$ containment $\iff \mathrm{Ov}_2(F_{\mathrm{prop}})$ empty" is correct, but it is never joined to the global congruence, which is a separate hypothesis.
True form: assume both $g_{\mathrm{full},F_q}^{\mathrm{deep}}\in R$ on $F_q$ and $F_q\cap\mathrm{Ov}_4\subseteq U_{\le T_*^{\mathrm{sub}}}(F_q)$; then S2883(2a) empties 1-cells, $\Delta_3\subseteq U_{\le T_*^{\mathrm{sub}}}(F_q)$, and the bound follows.

### S3005

(1) Theorem S3000 gives the inequality with $E_3$ the full ambient-low locus; the $\mathcal{P}_{\mathrm{lo}}^{\max}$ and hull cover is correct. But $\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}$ excludes cells "eliminated by S3004", and the displayed sum has no term for them. Even by the route's own account their cost is $\sum_q|L(F_q)|D_k(T_*^{\mathrm{sub}})>0$, not zero, and S3004(2) is wrong. Exclusions via S3001(2)(b),(c) are also not shown simultaneous with one web (one anchor per component). Repair: drop the exclusion clause, or add the cost term.
(2) First implication is correct: S3000(3) for the modified decomposition gives $|L'|\ge\delta\binom{n}{k}/D_k(T_*)$. "Settling S0351" is overclaimed: S0351 is $\Omega(n^3)$, this gives $\Omega(n^3/\log^3 n)$. S0045, S0622 follow. The "Moreover" clause rests on (1) and needs $d_2^*=O(\log n)$, which "fix $d_2^*\ge T_*+3$" does not give.

### S3020

(1) $\deg\le2(\rho-1)+r$ is S2620(1) with $\mathcal{S}=\mathbb{C}\setminus\{0\}$; the second bound is S2303(2) for the $\rho$-term basis expansion. If $d<2(\rho-1)+r$ the RM term is trivial. Chain $\psi_*(\rho,r)\le\psi_*(s)$ checked.
(2) The hypothesis forces $d\ge\psi_*+2$. $|U_{\mathrm{prop}}|>2^{d-\psi_*-1}$, the Kraft sum and averaging are correct; strictness gives $\mathrm{codim}\le\psi_*+\lceil\log_2|F_{\mathrm{prop}}|\rceil+1$. $\rho\le s-1$ in Branch A needs $c_l\ne0$, the route's standing assumption.
(3) As sealed this is a comparison of cutoffs. The termwise gap $\psi-\psi_*=3$ holds while $3s\le\lceil12\sqrt{s\log_2(2s)}\rceil$; $\Theta(\mu_0^2)\to\tilde{O}(\mu_0^{3/2})$ is correct at fixed $m$. The route's induction is also sound ($D_k(d+1)\le2D_k(d)$ covers $d>d^*_{\mathrm{cut}}(1)+1$).

### S3021

(1), (3): direct substitution; (3) is S2620(1) on the $\Delta s$-term sum, with $P\equiv0$ when $\Delta s=0$.
Clause at fault in (1): the sealed text allows "all $\dim F\ge0$", but $L(F)$ comes from S3020, which assumes $d>T_*$. For $\dim F\le T_*$ the S3020 definition puts $F_{\mathrm{full}}^H(F)$ inside $L(F)$ and breaks $\le M-s$. Repair in one line: $L(F):=\mathcal{A}(F)\setminus(F_{\mathrm{full}}^H(F)\cup F_{\mathrm{prop}}^H(F))$.
(2): S2880, S2669 and S2624 are stated for $\mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, not for $\mathbf{1}_{F\cap\Lambda_k}$ on $F$. The transfer is valid: S0052's Gauss-sum argument uses only values in $R$ and $|S|\le2^{a_N}$; degree-$\le k$ polynomials on $F$ are restrictions of ambient ones. Same move as the refereed S2883(2).

### S3022

Steps $j<i$ have distinct $s_j\in[s_0,s_i-1]$, so total codimension $\le\mathrm{Codim}_{\max}^*(s_0,s_i)$, and in all cases $\le\mathrm{Codim}_{\max}^*(s_0,\mu_{\max})$ since every step has $s_j<\mu_{\max}$; this covers $s_r>\mu_{\max}$. For $s_i<\mu_{\max}$ the remaining budget gives $\dim F_i>T_*+\psi_*(s_i)+\lceil\log_2 M\rceil+2$, hence the S3020(2) hypothesis. $r\le\mu_{\max}-s_0$ from $s_i\ge s_0+i$.
Forced (a): $\dim F_r>T_*+\lceil\log_2M\rceil$ gives a point of $F_r$ off $U_{\le T_*}$ in $\ge\mu_{\max}$ high flats.
(2): $L(F_i)$ and $F_{\mathrm{full}}^H(F_i)$ cannot enter $F_{\mathrm{prop}}^H(F_{i,j})$, and $l'$ leaves it.

### S3023

(1): S2620(1) with $\mathcal{S}=\mathbb{C}\setminus\varpi^{-e_{\mathrm{sh}}}R$; the two hypotheses give total size $\le M2^{d-A-\lceil\log_2M\rceil-1}<2^{d-A}$ for $A=2(\rho-1)+r$. Correct.
(2a): $\rho\le2$: two distinct ratio values give full-support depth $\le2$ directly. $\rho=3$: $\mu_4$ matrices have $v(\text{3-minor})\le4$ (Hadamard, $N\le27$) and $v(\text{2-minor})\ge1$, so full-support basis depth $\le3$; S0183 gives depth 2 with rays of codimension $\le2$ (its three exchange types). Correct.
(2c): S2900(1) after multiplying by $\varpi^{e_{\mathrm{sh}}}$ (no parity loss); $s_{\mathbb{R}}(3)=2$, $s_{\mathbb{R}}(4)=s_{\mathbb{R}}(5)=4$, S2162(3), S2221(2) are character or basis rays, full support on $F_a$. Correct. Threshold: S0052's proof needs $d'\ge a+\frac{k}{2}(e+3)$; the sealed $a_N-1+\lceil\cdot\rceil$ is rescued by integrality of $v$ for $k\ge3$, not at $k=2$. Same off-by-one sits in S2883(2).
(2b) step at fault: the route says S0425, S2161, S2465, S2902, S2904 "represent $g$ on $F$ by stabilizer rays of dimension $d$ and depth $\le e_{\mathrm{sh}}+a_{\mathrm{full}}(F)$". Those cards bound $L_V/L_S(V)$, and $L_S(V)$ contains subflat rays. Example, $e_{\mathrm{sh}}=0$: on $F=\mathbb{F}_2^{4}\times\mathbb{F}_2^{2}\times G$, $q=x_1x_2+x_3x_4$, $o=y_1\vee y_2$, $g=\frac14(1+(-1)^q)(1+(-1)^o)$. Then $\rho=4$, $r=0$, $g$ is $R$-valued, $a_{\max}(V)=2$, but the only full-support rays in $V$ are the four products, so full-support depth is 4; the depth-2 rays live on $\{y=0\}$, codimension 2. So $a_{\mathrm{full}}=2$ does not give an unsplit replacement at the threshold in (b). S2883(2) makes the same claim; formally (b) inherits it, but its proof step is false as written. The inequality itself is not refuted. Repair: define $a_{\mathrm{full}}$ by full-support rays, or add the ray codimension to the threshold.

### S3024

(1): $\varpi^{-e_{\mathrm{sh}}}R$ is a group, so the two bad loci agree; S2620(1) on $\Delta F_j^{\mathrm{deep}}$ over $F_j$; emptiness as in S3023(1).
(2): induction gives $\Delta g_j\in\varpi^{-e_{\mathrm{sh}}}R$ on $F_j$. The depth display is S0100 applied to $V_{\Delta F_j}(F_m)$ and claims no support dimension, so the S3023(2b) fault does not enter. "In particular": $\Delta\rho_j\le2$ full-support depth 2; $\Delta\rho_j=3$ rays of codimension $\le2$ in $F_m$, hence dimension $\ge T_*+1$ at $\dim F_m\ge T_*+3$. Restriction can only lower the rank.

### S3026

(1) Induction on the tree is correct, given S2880 at the root and hub-regularity below. Literal root: if some $A_l=\mathbb{F}_2^n$ is deep, $F_{\mathrm{prop}}^{\mathrm{deep}}(F_{\mathrm{root}})\ne H_{\mathrm{deep}}$ and (1) fails (all $2^n$ characters: $L=\emptyset$, $F_{\mathrm{prop}}=\emptyset$). The route's "(with $F_{\mathrm{prop}}^{\mathrm{deep}}(F_{\mathrm{root}})=H_{\mathrm{deep}}$)" was dropped from the sealed text.
(2) Correct.
(3) Counterexample. $e_{\mathrm{sh}}=0$, $\mu_0\ge3$ fixed, $n$ large, $E=\{x_n=0\}$, $f=x_1$, $E_0=E\cap\{f=0\}$, $c=\varpi^{-3}$. Pieces: $\delta_x$ ($x\in\Lambda_k$, coefficient 1); $p,p'=\pm\mathbf{1}_{\mathbb{F}_2^n}$; $a=c\mathbf{1}_E$, $b=c(-1)^f\mathbf{1}_E$, $h=-2c\mathbf{1}_{E_0}$. Sum is $\mathbf{1}_{\Lambda_k}$. Tree: root only, phantom-regular through $\{p,p'\}$; $F_{\mathrm{prop}}^{\mathrm{deep}}=\{a,b,h\}$ ($e_h=1$). $a,b$ share a 2-cell on $f=1$, so $\tilde{c}_a=\tilde{c}_b=0$, $\tilde{c}_h=c_h$. S2880(2) gives discrepancy $c(1+1)=2c\ne0$ on $E_0\setminus\Lambda_k$. So $E_0\setminus\Lambda_k\subseteq\Delta_3^{\mathrm{out}}$, multiplicity 3, and the smallest intersection flat through these points is $E_0$, of dimension $n-2>d^*_{\mathrm{cut}}(3)=O_{\mu_0}(\log n)$. Yet $g_J\equiv0$ on $E_0$, as (3) says: vanishing of $g_J$ does not give vanishing of the web discrepancy.
The same example refutes S2889(3) (refereed, outside this batch): its step "$\mathbf{1}_{\Lambda_k}(x)=0=g_T^H(x)$" is trivial off the layer and confines nothing.

### S3027

(1) first bullet: restriction of an identity to a subflat; correct. Second bullet: the congruence restricts, so $g_{\mathrm{full},F_v}^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$; correct.
Clause at fault: "hub-regular whenever $\dim F_v\ge a_N-1+\lceil\frac{k}{2}(e_{\mathrm{sh}}+\max_ia_{\mathrm{full}}(\Delta\rho_i)+3)\rceil$". The route cites S3024(2), which gives a slicing threshold only for $\Delta\rho_i\le3$. For $\Delta\rho_i\ge4$ depth $a_{\mathrm{full}}$ may need subflat rays (S3023 note, $\Delta\rho=4$). The parenthetical is not the formula: $a_{\mathrm{full}}(3)=2$ gives $T_*$, not $T_*+3$; at $\dim F_v\in\{T_*+1,T_*+2\}$, $\Delta\rho_i=3$ regularity is not proved. The parenthetical thresholds alone are proved.
(2): $\mathbb{F}_2^n=\bigsqcup F_v$ (S2887(1)); $\lvert L(F_v)\rvert\le M-s_{\mathrm{full}}^H(F_v)$ since $\dim F_v>T_*$ on $\mathcal{L}_{\mathrm{reg}}$; S3021(2b) on phantom leaves. Correct on leaves that are regular by the proved thresholds.

### S3028

(1): if $g\not\equiv0$, S3020(1) gives $2^{s_0-\psi_*}$ points, while $\binom{s_0}{k}+\lvert L\rvert2^{T_*}<2^{s_0-\psi_*-1}$ and the proper union is $\le2^{s_0-\psi_*-2}$. Then S3021(1)-(2a) with $\lvert\mathcal{Q}_T\cap\Lambda_k\rvert=\binom{s_0}{k}$. The rank inequality needs $M=\chi(D^n_k)$, as in S2884. Correct.
(3): S3020(2) on $\mathcal{P}_v(x_0)$ with $d=s_v-1$; its proof uses $\lvert F\cap\Lambda_k\rvert=\binom{s_v}{r_0}$. If $d\le T_*$ the hypothesis forces $L=\emptyset$ and the case is vacuous by S3020(1). Correct.
(2) counterexample. $e_{\mathrm{sh}}=0$, $T_*<n_1<n$, $\mathcal{Q}_1=\mathbb{F}_2^{n_1}\times\{0\}$. Decomposition: all characters, $\mathbf{1}_{\Lambda_k}=\sum_\alpha b_\alpha\chi_\alpha$, plus $\pm\varpi^{-1}\mathbf{1}_{\mathcal{Q}_1}$ (pieces $l,l'$). $L=\emptyset$; $T_1=\{l\}$, $R=1$. $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_0)\ne\emptyset$ ($b_0=\binom nk2^{-n}$), so $\Delta F_1=\{l,l'\}$, $\Delta s_1=2$. $g_{\mathrm{full},\mathcal{Q}_1}^{\mathrm{deep}}$ equals $\mathbf{1}_{\Lambda_k}$ minus an $R$-valued shallow sum, hence is $R$-valued: core-regular. Then $L(\mathcal{Q}_1)=\emptyset$, $F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_1)=\emptyset$, and the bound reads $\binom{n_1}{k}\le0$.
Repair, one line: set $\Delta F_1:=F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_1)$ as S3024 does. Then (2) holds: after the last phantom step only blocks with $\Delta s_j\le2$ (or $\le3$) remain, each $R$-valued on $\mathcal{Q}_R$, and S3024(2) applies. The sealed text is still false, so a successor card is needed.

## Findings outside this batch

- S2883(2), proof: "$g$ can be written as $\sum\hat{c}_l\tau_l\mathbf{1}_F$ with depth $\le e_{\mathrm{sh}}+a_{\mathrm{full}}(F)$" is false (S3023 note); repeated in S2884(3) and S2886(3) thresholds.
- S2889(3): refuted by the S3026 example.
- S2883(2) threshold is one below S0052's proof at $k=2$.
