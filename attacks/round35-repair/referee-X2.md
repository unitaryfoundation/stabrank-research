# Referee X2 (round 35): S2883, S2884, S2886, S2887, S2889, S3025

Read, not run. Sources: route 30 sections 1, 3, 4, 5; route 37 sections 3, 4; `referee-R12.md`; `W2-A-*`, `W2-F-*`; the cards in `uses`. $D_2(11)=67$ with S2420's $D_k$.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2883 | Wrong | no | (2) false: the all-character decomposition at $n=12$, $k=2$ meets every hypothesis with $a_{\mathrm{full}}=0$, and the display reads $66\le0$. R12's example breaks a proof step only. (1) stands. |
| S2884 | Wrong | no | (3) false: same decomposition, $\mathcal{Q}_T=\mathbb{F}_2^{12}$, $66\le0$. (1), (2) stand; (2) reads $M=\chi(D^n_k)$ as a convention. |
| S2886 | Wrong | no | (3a) false, W2-A did not classify it: $n=13$, all 4096 characters on $\mathcal{Q}_1$, $L(\mathcal{Q}_1)=\emptyset$, $4096\ge\frac{66}{67}+4096$. (1), (2), (3b) stand. |
| S2887 | Wrong | no | (2) false: one-node tree at $n=12$, or a real split at $n=14$ giving $91\le0$. Last sentence of (1) also false for a non-adapted equation basis. First sentence of (1) stands. |
| S2889 | Wrong | no | (3) false: R12's example holds at $n=64$, $k=2$: $E_0\setminus\Lambda_2\subseteq\Delta_3^{\mathrm{out}}$, dimension 62 against cutoff 37. (2) false by the $n=12$ example. (1) stands. |
| S3025 | Gap | unknown | Hub-regular admits S3023(2b) and the $k=2$ thresholds, where no slicing proof exists. $\rho\le8$ blocks the all-character example; no counterexample found. (3) needs a repair at $s_{\mathrm{deep}}=3$, given below. |

## Counterexample checks

**R12's $\rho=4$ remark (the source of W2-A's claim).** The computation is right: $a_{\max}(V)=2$, full-support depth 4. But it is a span, not a decomposition, and it does not violate the display: W2-F is right that R12 does not refute it. So "false as written" needs a real example. Here is one, and it is much cheaper than R12's.

**Example E.** $k=2$, $n=12$, $e_{\mathrm{sh}}=0$. Take the Fourier expansion $\mathbf{1}_{\Lambda_2}=\sum_{\alpha\in\mathbb{F}_2^{12}}b_\alpha\chi_\alpha$, $b_\alpha=2^{-12}K_2(|\alpha|)$, $K_2(w)=((12-2w)^2-12)/2$, with values $66,44,26,12,2,-4,-6$ at $w=0,\dots,6$, symmetric in $w\mapsto12-w$.

- Legal: exact, 4096 distinct pieces, all $b_\alpha\ne0$ (12 is not a square), so $c_l\in\mathbb{Q}(i)^\times$. $v_2(K_2)\le2$, so $e_l\in\{20,22\}$, and S2342(1) normalizes after absorbing a sign.
- Parameters: $a_N=7$, $T_*=6+5=11$, $d=12>T_*$. Every piece has $\dim A_l=12$: $L=\emptyset$, $H=H_{\mathrm{deep}}$.
- On $F=\mathbb{F}_2^{12}$: $F_{\mathrm{full}}^{\mathrm{deep}}(F)=H$, $F_{\mathrm{prop}}^{\mathrm{deep}}(F)=\emptyset$, $L(F)=\emptyset$, $g_{\mathrm{full},F}^{\mathrm{deep}}=\mathbf{1}_{\Lambda_2}\in R$.
- $V$ is the space of all functions on $F$. Points are flats in S0100, so $\delta_x\in\Sigma(V)$, $L_S(V)=R^F=L_V$, and $a_{\mathrm{full}}(F)=0$. Threshold: $7-1+\lceil\frac22\cdot3\rceil=9\le12$.
- Conclusion of S2883(2): $66=|F\cap\Lambda_2|\le0\cdot D_2(11)+h_\emptyset(2)=0$. False. The sentence "replacement has support dimension $d$" also fails: the depth-0 expansion is $\sum_{x\in\Lambda_2}\delta_x$, of dimension 0.

**Attempts to break E.**

1. Definition of $a_{\max}$: S0100 takes $\Sigma(V)$ over all flats, so subflat rays count. The sealed Statement cites it with no change. A definition by full-support rays would be a different card; E would then miss the threshold, since summing over a flat isolating one layer point forces full-support depth $\ge n-a_N=5$.
2. Is $k=2$ special (the off-by-one)? No, the failure is not by one. $k=3$, $n=19$: $a_N=10$, $T_*=17$, threshold 14, $K_3=t(t^2-55)/6$ with $t=19-2w$ odd, never 0, $|K_3|\le969$, so all pieces are deep, and the display reads $969\le0$. For other $(n,k)$ a vanishing $b_\alpha$ is filled by a pair $\pm\varpi^{-1}\chi_\alpha$.
3. Minimality: $M=4096$ is far from $\chi(D^{12}_2)$. No sealed card here assumes $M=\chi$ in the failing clause; S2884(2), S2887(2) write it only in the final rank line. R12 used non-minimal decompositions the same way. If the cards were restricted to minimal decompositions, these clauses would be unproved rather than false.
4. Size: E needs $\rho=2^n$. Small $\rho$ does not fail this way; see S3025 below.

**Example E' (S2886).** $k=2$, $n=13$, $e_{\mathrm{sh}}=0$: $a_N=7$, $T_*=11$. Pieces: $b_\alpha\chi_\alpha\mathbf{1}_{\mathcal{Q}_1}$, $\mathcal{Q}_1=\{x_{13}=0\}$, as in E; and $\delta_x$ for the 12 points $x=(e_i,1)$. Exact, $M=4108$. Chain $\mathcal{Q}_0\supsetneq\mathcal{Q}_1$, $T_1$ the 4096 pieces: $T_*<12<13$, $0\in A_{T_1}$, $S_1=[12]$, $n_1=12>T_*$. All are deep.

**Example E'' (S2887, real split).** $k=2$, $n=14$: $a_N=7$, $T_*=11$. Pieces: the character expansions of $\mathbf{1}_{\Lambda_2^{13}}$ on $\{x_{14}=0\}$ and of $\mathbf{1}_{\Lambda_1^{13}}$ on $\{x_{14}=1\}$. $K_2^{(13)}\ne0$ (13 not a square), $K_1^{(13)}=13-2w$ odd; all deep, $M=2^{14}$, $L=\emptyset$. Root splits along two pieces of the first family, $m_u=1$. Both leaves are as in E with $a_{\mathrm{full}}=0$, dimension $13\ge9$.

**Example E''' (S2889(3), R12's, re-checked).** $k=2$, $n=64$, $e_{\mathrm{sh}}=0$, $\mu_0=3$: $a_N=11$, $T_*=15$. $E=\{x_{64}=0\}$, $E_0=E\cap\{x_1=0\}$, $c=\varpi^{-3}$. Pieces: $\delta_x$, $x\in\Lambda_2$; $a=c\mathbf{1}_E$; $b=c(-1)^{x_1}\mathbf{1}_E$; $h=-2c\mathbf{1}_{E_0}$. $a+b+h=0$, $M=2019$, $U=\Lambda_2$, $e_a=e_b=3$, $e_h=1$. Edge $\{a,b\}$ (Type I, on $x_1=1$), so $\tilde c_a=\tilde c_b=0$, $\tilde c_h=c_h$. On $E_0\setminus\Lambda_2$ the sum of S2880(2) is $c(1+1)=2c\ne0$. Multiplicity 3, so these points survive $\setminus\operatorname{Ov}_4$. Their only intersection flats are $E$, $E_0$. $d_{\mathrm{cut}}^{\mathrm{SL}}(3)=15+\psi(3)+(11+2)=37<62$. R12's $p,p'$ are not needed here.

**Example E'''' (S2887(1), last sentence).** $k=2$, $n=64$. $A_1=\{x_2=0\}$, $A_2=\{x_1=0\}$, $F_0=A_1\cap A_2$, $c=\varpi^{-3}$. Pieces: $\delta_x$; $c\mathbf{1}_{A_1}$, $-c\mathbf{1}_{A_2}$, $-c\mathbf{1}_{F_0+e_1}$, $c\mathbf{1}_{F_0+e_2}$ (null sum). Split $T_u=\{A_1,A_2\}$ with S2881's equations $x_1+x_2=0$, $x_1=0$. Outer child $\{x_1+x_2=1\}$ meets $A_1$, $A_2$ in disjoint flats of dimension 62. So $T_u\subseteq F_{\mathrm{prop}}^{\mathrm{deep}}$ on that leaf. All three leaves satisfy the leaf hypotheses ($g\equiv0$).

## S2883

(1) stands. Inclusion: route step checked; a low-dimension deep piece at $x$ lands in $L(F)$. Degree: the indicator is a Boolean function of $s$ affine and $s$ quadratic bits, so degree $\le3s$ (S2142(1) is not literally the bad locus; S2620(1) is sharper). Emptiness: $(|L(F)|+|F_{\mathrm{prop}}^{\mathrm{deep}}(F)|)2^{d-3s-\lceil\log_2M\rceil-1}\le2^{d-3s-1}<2^{d-3s}$, then S2421(1). The proof never uses S2363.

(2) false by E. Route step at fault: "$g=\sum\hat c_l\tau_l\mathbf{1}_F$ with depth $\le e_{\mathrm{sh}}+a_{\mathrm{full}}(F)$". The first half of the route's step (S2880 on $F$, proper web) is fine.

Also unproved inside (2), independent of E: "$a_{\mathrm{full}}(F)\le2s$". No card gives it: S0103 gives $s\log_2s$, S0541 only for atom-cutting steps. The $k=2$ off-by-one (R12) is real but minor beside E.

## S2884

(1) stands. Line by line with S2560(2) and $\mathrm{dir}(A_l\cap\mathcal{Q}_T)=\mathrm{dir}(A_l)\cap\mathbb{F}_2^{C_0(A_T)}$. Column classes of $A_l\cap\mathcal{Q}_T$ sit inside those of $A_l$.

(2) stands. The first hypothesis forces $s_0>T_*$: otherwise $T\subseteq L(\mathcal{Q}_T)$ and $2^{s_0-\psi-1}>2^{T_*}$ fails. S2882(2) is cited with $D_k$ replaced by $\binom{s_0}{k}$, which its proof allows. Branch B contradicts the second hypothesis. Hence $\mathrm{cl}_{\mathrm{fc}}(T)\subseteq H$ and $M-s_{\mathrm{full}}\ge\chi(D^{s_0}_k)$. Slip: "$\chi(D^n_k)=M$" is not a hypothesis; what is proved is $M\ge\chi(D^{s_0}_k)+s_{\mathrm{full}}$, and the card's rank line follows when $M=\chi(D^n_k)$. $\psi(0)$ is undefined, so read $s_{\mathrm{full}}\ge1$.

(3) false by E with $T$ any one piece: $0\in A_T=\mathbb{F}_2^{12}$, $C_0(A_T)=[12]$, $s_0=12$, $\mathcal{Q}_T=\mathbb{F}_2^{12}$, threshold 9. The display reads $66\le0$.

## S2886

(1), (2) stand: direct from the definitions; $\mathcal{Q}_{j+1}\subseteq A_l$ for $l\in T_{j+1}$ since $S_{j+1}\subseteq C_0(A_{T_{j+1}})$.

(3b) stands. $\mathrm{supp}\subseteq(\mathcal{Q}_R\cap\Lambda_k)\cup$ cover, size $\le2^{n_R-\kappa+1}$, so S2545(3) gives $12\sqrt{s\log_2(2s)}\ge\kappa-1$. If $1\le s<Y:=(\kappa-1)^2/(288\log_2(\kappa+1))$, then $2s<(\kappa+1)^2$, so $s\log_2(2s)<2Y\log_2(\kappa+1)=(\kappa-1)^2/144$, a contradiction. The threshold on $n_R$ is not used.

(3a) false by E': $a_{\mathrm{full}}(\mathcal{Q}_1)=0$, $12\ge9$, $g=\mathbf{1}_{\Lambda_2^{12}}\in R$, $\delta=1$, $\Delta_3=\emptyset$, $L(\mathcal{Q}_1)=\emptyset$ (the 12 $\delta_x$ miss $\mathcal{Q}_1$), $s_{\mathrm{full},1}=r_1=4096$. Sealed: $4096\ge\frac{66}{67}+4096$. The value of $D_2$ is irrelevant, as it is finite. The proof gets $|L(\mathcal{Q}_R)|\ge\delta\binom{n_R}{k}/D_k(T_*)$ from S2884(3), which is what fails.

The weaker $M\ge$ right side also fails. $n=301$: put the 150-piece decomposition of $W_{300}$ (S0030) on $\{x_{301}=1\}$ in place of the deltas, and all $2^{300}$ characters on $\mathcal{Q}_1$. $a_N=16$, $T_*=20$, $D_2(20)=211$, $\binom{300}{2}/211>212>150$, so $M<\delta\binom{300}{2}/D_2(20)+r_1$.

## S2887

(1), first sentence, stands: S2881(2), (3), for any choice of equations. Last sentence false by E'''': emptiness of the common intersection on an outer leaf does not stop every $l\in T_u$ from lying in $F_{\mathrm{prop}}^{\mathrm{deep}}$ of that leaf. It is true if the equations list those of each $A_l$ in turn, or if read as "$T_u$ is no overlap tuple on the leaf". The sealed card does not fix the equations.

(2) false. E as a one-node tree (root in $\mathcal{L}_{\mathrm{reg}}$): $66\le0$. E'' with a genuine split: $91=78+13\le0$. Route step at fault: S2883(2) on $\mathcal{L}_{\mathrm{reg}}$. The equality $\binom nk=\sum_v|F_v\cap\Lambda_k|$ and the $\mathcal{L}_{\mathrm{lo}}$ bound (S2420) are fine. "$\chi=M$" as in S2884(2). The "In particular" survives at $a_{\mathrm{full}}(F_v)\le2$ by the repair below.

## S2889

(1) stands: S2880(3), S0047, and $h_S(k)\le|S|$. S2880(3) checked at dimension $\ge T_*+1$, depth $\le e_{\mathrm{sh}}+2$: margin $1$ for every $k\ge2$.

(2) false by E, $B=1$, $A_*^{(1)}=\mathbb{F}_2^{12}$. No edges in $\widehat\Gamma_2^{\mathrm{deep}}$ (no point lies in only two or three pieces), so every $l$ is its own component, $\tilde c_l=0$, and the discrepancy is $\sum_lc_l\tau_l=\mathbf{1}_{\Lambda_2}$. So $\Delta_3^{\mathrm{in}}=\Lambda_2$, $\Delta_{3,\mathrm{rem}}^{\mathrm{in}}=\emptyset$, and the first display reads $66\le0$. The right end of the second display, with $(B+1)M$, holds in E and survives by the repair below at $a_{\mathrm{full}}\le2$.

(3) false by E'''. The hypothesis on cells is met ($T=\{a,b,h\}$, $g_T^H\equiv0$), and it does not bear on the conclusion: $\Delta_3^{\mathrm{out}}$ is defined by the sum over a component, not by $g_T^H$. W2-A is right. Route's step "$\mathbf{1}_{\Lambda_k}(x)=0=g_T^H(x)$" is the fault.

## S3025

Not refuted. E does not apply: S3023(2) has $\rho_{\mathrm{deep}}\le8$ in every regime. This assumes "$d$ satisfies S3024(2)" means its stated thresholds with $\Delta\rho_j\le3$. If the bare depth display of S3024(2) counted, with no threshold, E (with $l_1,l_2$ any two pieces, $F=A_{12}=\mathbb{F}_2^{12}$) would refute (1). The sealed wording should not be left ambiguous.

Missing step (W2-F is right): the slicing inequality in regime S3023(2b), for the same reason as S2883(2). Second missing step, not in W2-F's S3025 note: at $k=2$ the regimes $a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+6)\rceil$ of (2a) and all of (2c) are one below what S0052's proof gives (R12; W2-F section 1). Those are the only unproved regimes; S3885 covers the rest.

Why no counterexample at small $\rho$. With no exceptional set, summing over a flat isolating a layer point needs a piece of depth $\ge\dim-a_N$; with $e_{\mathrm{sh}}=0$, $\bar g$ (reduction mod $\varpi$) has degree at most $2(\rho-1)+r$, while $\mathbf{1}_{F\cap\Lambda_k}$ has high degree: $\deg=11$ at $k=2$, $n=12$. So E does not scale down to $\rho\le4$ at $n=12$ ($9<11$), nor R12's $V$ at $k=3$, $n=18$ ($9<15$). $\rho\in\{5,\dots,8\}$ is not excluded by this count. This is evidence, not a proof.

Clauses (1), (2): cell statements checked. 3-cells empty: at such $x$, $c_{l_3}\tau_{l_3}(x)\in\varpi^{-e_{\mathrm{sh}}}R$, in case (i) because $g^{\mathrm{deep}}=-g^{\mathrm{sh}}$. 4-cells: S2880 on $F$. $\Delta_3$ containment is immediate. $|L(F)|\le M-|T|$ since $d>T_*$. "Eliminated" for $J=\emptyset$ means outside $\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$, not empty. The parentheticals ($s_{\mathrm{deep}}=2$: $d\ge T_*+1$; $s_{\mathrm{deep}}=3$: $d\ge T_*+3$ in (ii)) are proved: S3881.

Clause (3) holds, but the route does not prove it. A leader pair comes with a realized cell, so $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})\subseteq T=\{l_1,l_2,l_3\}$ and $s_{\mathrm{deep}}\in\{2,3\}$. $s_{\mathrm{deep}}=2$ is the route's argument (S3023(1), degree $\le3$), checked. $s_{\mathrm{deep}}=3$: the route takes $l_3'\in F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$, which is not the sealed (b), as (b) requires $l_3'\in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12})$. Repair: if (b) fails, then $B_{\mathrm{full}}^{\mathrm{bad}}(A_{12})=\emptyset$, so (a) holds with $\rho\le3$, $d>T_*+3$. Proof: write $W=\tau_2/\tau_1$, $Y=\tau_3/\tau_1$, $\delta=e_1-e_3\ge1$, $n_1=e_1-e_{\mathrm{sh}}\ge\delta+1$. A good point needs $v(u_1+u_2W+\varpi^\delta u_3Y)\ge n_1$, $u_j\equiv1\pmod{\varpi^3}$.
- $\delta\ge2$: good forces $W=\omega$ for one fixed $\omega$. If $W\not\equiv\omega$, $B$ contains a non-empty set of degree $\le3$. If $W\equiv\omega$, $\rho\le2$ and $B$ has degree $\le3$.
- $\delta=1$: good forces $W=\pm i$. If not constant, $B$ contains a hyperplane. If $W=i(-1)^q$ on $F$ and $n_1=2$, $B=\emptyset$. If $n_1\ge3$, good forces $\lambda_Y=q$; if this fails $B$ contains a set of degree $\le2$; if not, $(W,Y)$ depends on one affine and one quadratic bit, so $B$ has degree $\le3$.

So $B=\emptyset$ or $|B|\ge2^{d-3}$. If (b) fails, $U\cup\bigcup_{F_{\mathrm{prop}}}$ has size $\le2^{d-5}$ (using $d>d_2^*$). Hence $B=\emptyset$. Caveat: S2803 is stated in the setting $f|_{\Lambda_k}=\delta_{0^n}$; (3) needs its leader pairs read for the decomposition of $\mathbf{1}_{\Lambda_k}$, with $e_3\ge e_{\mathrm{sh}}+1$ or $s_{\mathrm{deep}}=2$.

## Repair of the slicing inequality, for the coordinator

Unconditional replacement for S2883(2). It is new and not yet refereed. Assume $d>T_*$, $g_{\mathrm{full},F}^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $F$, $V=V_{\mathrm{full}}(F)$, $\rho=\dim V$, $a=a_{\mathrm{full}}(F)$, $\tau_a:=a_N+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil$. Then
$$|F\cap\Lambda_k|\le|L(F)|\,D_k(T_*)+\rho\,D_k(\tau_a-1)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k).$$
Proof. By Nakayama over the DVR $R$, $\rho$ rays of $\Sigma(V)$ form an $R$-basis of $L_S(V)$, so $g=\sum_{i\le\rho}b_is_i$ with $v(b_i)\ge-(e_{\mathrm{sh}}+a)$. Rays of dimension $\ge\tau_a$ have margin $\ge1$ in W2-F Lemma 1.1 at every $k\ge2$. Put the others in the exceptional set; each costs at most $D_k(\tau_a-1)$ (S0047). The rest is W2-A section 11. $\square$

For $a\le2$, $\tau_a-1\le T_*$, so the cost is $(|L(F)|+\rho)D_k(T_*)$, and $|L(F)|+\rho\le M$. This keeps the end of S2889(2) with $(B+1)M$, the "In particular" of S2887(2), and $M\ge|L(\mathcal{Q}_R)|+s_{\mathrm{full},R}\ge\delta\binom{n_R}{k}/D_k(T_*)$ in S2886(3a) without the $+\sum r_i$; E, E', E'' all obey it. Unlike S3798 it needs no expansion hypothesis. Consequence: lower bounds on $M$ survive; bounds on $|L(F)|$ alone do not.

## Clauses that stand

| id | stand | false | unproved |
|---|---|---|---|
| S2883 | (1) | (2) | inside (2): $a_{\mathrm{full}}\le2s$ |
| S2884 | (1), (2) (with $M=\chi(D^n_k)$ or as $M\ge\dots$) | (3) | |
| S2886 | (1), (2), (3b) | (3a) | |
| S2887 | (1) first sentence | (2); (1) last sentence as literal containment | |
| S2889 | (1) | (2), (3) | |
| S3025 | (1), (2) in S3885's regimes; (3) with the repair above | none shown | (1), (2) in S3023(2b), and at $k=2$ in the $(e_{\mathrm{sh}}+6)$ branch of (2a) and in (2c) |

## Notes for the coordinator

- W2-A's actions on S2884, S2887, S2889 are confirmed. Change S2883 from "clause (2) to stated" to `refuted`, counterexample E in Evidence; add S2886 (E'), not classified by W2-A.
- W2-F's treatment of S3023(2b) stands: unlike S2883(2) it has $\rho\le8$, and it is not refuted. W2-F's closing remark that the two "are the same step" is right for the proof, not for the truth value.
- `refuted` on S2883 taints all 20 cards with it in `uses`, so W2-A's order (S3797, S3880 first) matters. Same for the users of S2884, S2886, S2887, S2889.
- S3025: Gap, so its `refereed` status (coordinator review, section 2) rests on a check that did not catch (2b). It leaves only by the coordinator's decision: the brief keeps the status on Gap; W2-F asks for `stated`.
