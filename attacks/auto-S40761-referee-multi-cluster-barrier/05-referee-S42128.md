# Referee report on S42128 (independent)

Card: `ledger/cards/S42128-noncode-multi-cluster-elimination-barrier-with-explicit-m4-floors.md`
Referee: independent agent, 2026-12-02. I did not read any `*referee-S4*` file. Every step below was
re-derived by hand; no sentence of the sources saying "checked" was relied on.

Sources read: `04-successor-S42128.md` (whole); `round62-dicke-beyond-32-25/13-...md` Section 1.2
(Theorem 2 and its proof, lines 82-116) and Theorem 1 (S40880) for context; the `uses` cards
S2301, S39690, S40761, S40880. The hypothesis $d_*\in[0,n]$ (from `16-referee-13.md`) is checked
below on its own merits (it is exactly what the rank-one case needs).

Notation: $M=2^n$ (dimension), $\Lambda_S$ the stabilizer $\ell_1$ norm (extent $=\Lambda_S^2$),
$F_S(u)=\max_{\sigma\in\mathrm{Stab}_n}|\langle\sigma|u\rangle|^2$, $S(s)=\sum_\alpha|\lambda_\alpha|\|M_\alpha s\|$.

## (a) Frobenius-extent law

1. Duality. If $w=\sum_i c_i\sigma_i$ with normalized stabilizer $\sigma_i$, then
   $|\langle u|w\rangle|\le\sum|c_i||\langle u|\sigma_i\rangle|\le(\sum|c_i|)\sqrt{F_S(u)}$; minimizing gives
   $|\langle u|w\rangle|\le\Lambda_S(w)\sqrt{F_S(u)}$. Hence for unit $u$,
   $\|A^\dagger u\|=\sup_{\|v\|=1}|\langle u|Av\rangle|\le\sqrt{D_{\rm abs}F_S(u)}$. Correct.
2. Small $n$. $\|w\|\le\Lambda_S(w)$ (triangle inequality), so $\|A\|_{op}^2\le D_{\rm abs}$ and
   $\|A\|_F^2\le2^nD_{\rm abs}$; $2^n\le n^2+4n$ for $n\le5$ ($32\le45$), and fails at $n=6$ ($64>60$),
   so the split at $n=6$ is needed and correct.
3. Haar average. $\mathbb E_u|u\rangle\langle u|=I/M$ gives $\mathbb E_u\|A^\dagger u\|^2=\|A\|_F^2/M$, so
   $\|A\|_F^2\le D_{\rm abs}\,M\,\mathbb E_uF_S(u)$. Correct.
4. Tail. For fixed unit $\sigma$, $|\langle\sigma|u\rangle|^2\sim\mathrm{Beta}(1,M-1)$, tail $(1-t)^{M-1}\le e^{-(M-1)t}$.
   $F_S$ depends only on rays; the number of stabilizer rays is $2^n\prod_{j=1}^n(2^j+1)
   =2^{(n^2+3n)/2}\prod(1+2^{-j})$, and $\prod_{j\ge1}(1+2^{-j})<e<4$ (true value about $2.384$).
   Union bound and $\int_0^1\Pr[F\ge t]dt\le t_0+|\mathrm{Stab}_n|e^{-(M-1)t_0}/(M-1)$ with
   $t_0=\ln|\mathrm{Stab}_n|/(M-1)$ gives $\mathbb EF_S\le(\ln|\mathrm{Stab}_n|+1)/(M-1)$. (If $t_0\ge1$ the bound
   is trivial since $F_S\le1$, so the side claim $t_0<1$ is not even needed.)
5. Constants. $\ln|\mathrm{Stab}_n|<\frac{n^2+3n+4}2\ln2$; for $n\ge6$, $M/(M-1)\le64/63$;
   $\frac{\ln2}2\cdot\frac{64}{63}=0.35207<0.353$, $64/63=1.0159<1.016$. So
   $M\,\mathbb EF_S<0.353n^2+1.059n+2.428<n^2+4n$ (difference $0.647n^2+2.94n-2.43>0$). Correct.

(a) is proved as stated.

## (b) common step and moments

- Trace: $|\mathrm{Tr}A|=|\langle I,A\rangle_F|\le\sqrt M\|A\|_F=\delta M$, so $|\mathrm{Tr}(I-A)|\ge(1-\delta)M>0$.
  Then $\sum_\alpha|\lambda_\alpha||\mathrm{Tr}M_\alpha|\ge|\mathrm{Tr}\sum\lambda_\alpha M_\alpha|\ge(1-\delta)M$. Correct.
- Moments (stabilizer states, uniform over rays, form a 2-design): with $H=M_\alpha^\dagger M_\alpha$,
  $\mathbb E_s\|M_\alpha s\|^2=\mathrm{Tr}H/M$ and $\mathbb E_s\|M_\alpha s\|^4=((\mathrm{Tr}H)^2+\mathrm{Tr}H^2)/(M(M+1))$.
- Hoelder: $X^2=X^{2/3}X^{4/3}$ with exponents $3/2,3$ gives $\mathbb EX^2\le(\mathbb EX)^{2/3}(\mathbb EX^4)^{1/3}$,
  i.e. $(\mathbb EX^2)^3\le(\mathbb EX)^2\mathbb EX^4$. Correct.

## (b)1, first inequality

Each $M_\alpha$ maps $\mathrm{Stab}_n$ into $\mathbb C\cdot\mathrm{Stab}_n$ (which contains $0$): exactly the
hypothesis of S40880 with $m=n$. Cases:
- rank $\ge2$: $M_\alpha=c_\alpha W_\alpha\Pi_{\mathcal K_\alpha}$, $c_\alpha>0$, $W_\alpha$ isometric on the stabilizer
  code $\mathcal K_\alpha$. Then $\ker M_\alpha=\mathcal K_\alpha^\perp$, so $M_\alpha|_W=0$ gives $\mathcal K_\alpha\perp W$ and
  $R_\alpha:=\dim\mathcal K_\alpha\le2^{n-d_*}=R$ (real inequality; $d_*$ need not be an integer).
  $H=c^2\Pi_{\mathcal K}$: $\mathbb EX^2=c^2R_\alpha/M$, $\mathbb EX^4=c^4R_\alpha(R_\alpha+1)/(M(M+1))$, so
  $\mathbb EX\ge cR_\alpha\sqrt{M+1}/(M\sqrt{R_\alpha+1})\ge cR_\alpha/\sqrt{M(R+1)}$, and
  $|\mathrm{Tr}M_\alpha|\le c\|W\Pi_{\mathcal K}\|_1=cR_\alpha$.
- rank $1$: $M_\alpha=|a\rangle\langle b|$ with $\|a\|=1$ (S40880(1)); $\|M_\alpha s\|=|\langle b|s\rangle|$,
  $|\mathrm{Tr}M_\alpha|\le\|b\|$, and the moments give $\mathbb EX\ge\|b\|\sqrt{M+1}/(M\sqrt2)$. This is
  $\ge\|b\|/\sqrt{M(R+1)}$ iff $(M+1)(R+1)\ge2M$, which holds because $R\ge1$, i.e. $d_*\le n$.
  Remark: the source writes this case as "$c_\alpha W_\alpha\Pi_{\mathcal L_\alpha}$ of rank 1", which is
  loose ($b$ need not be a stabilizer vector), but only the partial-isometry form
  $\|b\|\,|a\rangle\langle\hat b|$ is used, so the step is valid. The constraint $d_*\le n$ is genuinely
  needed here: with $d_*>n$ (allowed only when no stabilizer state is orthogonal to $W$) a
  rank-one $M_\alpha$ with $b\perp W$ is not bounded by $R<1$.
- $M_\alpha=0$ contributes nothing.

So $\mathbb ES\ge(1-\delta)M/\sqrt{M(R+1)}$ and $\max_sS^2\ge(\mathbb ES)^2\ge(1-\delta)^2M/(R+1)
=(1-\delta)^2 2^{d_*}/(1+2^{d_*-n})$. Correct.

## (b)1, residual-normalized inequality

$Y(s)=\|(I-A)s\|^2$; $\mathbb EY=\|I-A\|_F^2/M\le(1+\delta)^2$ by $\|I-A\|_F\le\sqrt M+\delta\sqrt M$;
$\mathbb EY>0$ since $\mathrm{Tr}(I-A)\ne0$. Under $\ker(I-A)\subseteq\bigcap\ker M_\alpha$, $Y(s)=0\Rightarrow S(s)=0$, so
$\mathbb ES=\mathbb E[(S/\sqrt Y)\sqrt Y\,1_{Y>0}]\le(\mathbb E[S^2/Y\,1_{Y>0}])^{1/2}(\mathbb EY)^{1/2}$. Hence
$\mathbb E[S^2/Y\,1_{Y>0}]\ge(\mathbb ES)^2/\mathbb EY\ge\frac{(1-\delta)^2}{(1+\delta)^2(1+2^{d_*-n})}2^{d_*}$. The integrand is
$\ge0$ and vanishes off $\{Y>0\}\neq\emptyset$, so some $s_0$ with $Y(s_0)>0$ attains at least the
average. This is exactly the stated inequality with the $(1+\delta)^2$ factor. Correct.

## (b)2

$\mathbb EX^4\le2\|a\|_2^4/(M(M+1))$ (as $\|a\|_4\le\|a\|_2$), so Hoelder gives
$\mathbb EX\ge\|a\|_2^3M^{-3/2}\sqrt{M(M+1)}/(\sqrt2\|a\|_2^2)=\sqrt{(M+1)/(2M^2)}\,\|a\|_2$.
$|\mathrm{Tr}M_\alpha|\le\|a\|_1\le\sqrt{R_\alpha}\|a\|_2\le\sqrt R\|a\|_2$. Summing,
$(\mathbb ES)^2\ge(1-\delta)^2M^2(M+1)/(2RM^2)=\frac{(1-\delta)^2}2(1+2^{-n})2^{d_*}$. Correct. (This part uses
neither $W$ nor the code hypothesis; only $R=2^{n-d_*}>0$.)

## (c) codimension bound

Read $H_i$ as the stabilizer group of $\phi_i$ (the Statement does not define it; this is the
reading of the proof in `04-successor`, "$g\in\pm H_i$", and of S40761). Let $\mathcal K$ have group $G$,
$-I\notin G$, $|G|=2^d$, $\dim\mathcal K=2^{n-d}$, $\Pi_{\mathcal K}=\mathbb E_{g\in G}g$.
- Orthogonality criterion (re-proved): $\langle\phi|\Pi_{\mathcal K}|\phi\rangle=\mathbb E_g\langle\phi|g|\phi\rangle$, and
  $\langle\phi|g|\phi\rangle\in\{0,\pm1\}$, nonzero iff $\pm g\in H_\phi$. $G'=\{g\in G:\pm g\in H_\phi\}$ is a subgroup
  and $g\mapsto\langle\phi|g|\phi\rangle$ is a character on it ($\phi$ is a common eigenvector), so the
  average is $0$ iff that character is nontrivial iff some $g\in G$ has $g\phi=-\phi$.
- Such $g$ has $-g\in H_i$, so $\bar g\in\overline{H_i}$; $g\ne I$, and $\bar g\ne0$ because the only
  scalar in $G$ is $I$. Choose one $g_i$ per $i$; $g_i=g_j$ ($i\ne j$) would put
  $\bar g_i\in\overline{H_i}\cap\overline{H_j}=\{0\}$. So $m\le2^d-1$, $d\ge\lceil\log_2(m+1)\rceil$. Correct
  ($\mathcal K\perp W$ iff $\mathcal K\perp$ each $\phi_i$). If $\lceil\log_2(m+1)\rceil>n$ the claim holds vacuously.

## (c)1

$m=4$: $d_*=3$. $n\ge3$ gives $d_*\in[0,n]$; $\dim W\le4<2^n$ gives $W$ proper. (Such 4-tuples exist
at $n=3$: a symplectic spread of $\mathbb F_2^6$ has $9$ pairwise transversal Lagrangians, so the
clause is not vacuous.) Then (b)1 with $d_*=3$ gives cost $\ge8(1-\delta)^2/(1+2^{3-n})$. Correct.

## (c)2

S40761(a) "in particular": $m=4$ phases with $4\le2d_{\max}+1$, i.e. $d_{\max}\ge2$, give codimension
$\ge\lceil4/2\rceil=2$ for every code orthogonal to them; so $d_*=2$ is admissible. (Check of the
"in particular" from the main clause: codim $d\le d_{\max}$ forces $4\le2d$; codim $d>d_{\max}$ gives
$d\ge d_{\max}+1\ge2$.) Since $s\ge2$, $d_{\max}\ge2$: $n>(2d_{\max}+1)(\log_2s+d_{\max})+4\ge19$, so
$d_*=2\le n$ and $\dim W\le4<2^n$. (`04-successor` says "$\ge4$"; true, just weaker.) (b)1 gives cost
$\ge4(1-\delta)^2/(1+2^{2-n})$. Correct. "4 phases of $\Phi$" should be read as 4 distinct elements of
$\Phi$; S40761(a) makes them pairwise non-proportional.

## Side checks

- The counterexample in `04-successor` to S41000's last sentence ($A=I-2^{-n}(I-P_W)$,
  $M_\sigma=|\sigma\rangle\langle\sigma|(I-P_W)$, $\lambda_\sigma=1/|\mathrm{Stab}_n|$, using $\sum_\sigma|\sigma\rangle\langle\sigma|=(|\mathrm{Stab}_n|/2^n)I$)
  is valid and consistent with S42128: there $1-\delta=\Theta(2^{-n})$, so the floors are tiny.
- Sanity: any admissible identity has $A|_W=\mathrm{id}_W$, so $\delta^2\ge\dim W/2^n$; e.g. $n=1$,
  $W=\mathrm{span}|0\rangle$, $A=P_W$, $M=|1\rangle\langle1|$: cost $1\ge(1-2^{-1/2})^2\cdot2/2$. No conflict found.

## Summary

All clauses are proved exactly as stated: (a) (duality, Haar average, ray count
$2^n\prod(2^j+1)$, constants $0.353$, $1.016$, small-$n$ split); (b)1 both inequalities (S40880 applied
with its hypothesis met, rank-one case covered because $d_*\le n$, Hoelder and 2-design moments,
the $(1+\delta)^2$ factor from $\|I-A\|_F\le(1+\delta)\sqrt M$); (b)2; (c) and both floors with the
quantifiers $n\ge3$, $d_*\le n$, $W$ proper, $d_{\max}\ge2$. Minor presentational remarks, none
affecting validity: $\overline{H_i}$ is not defined in the Statement (stabilizer group of $\phi_i$ is
meant); the source's rank-one case is labelled as a code projector though it need not be; the
bound $n\ge4$ in `04-successor` (c)(ii) is in fact $n\ge20$.

Verdict: Correct
