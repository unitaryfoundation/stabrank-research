# Referee report on S47301 (robust Lemma Q), fresh-context referee

Card: `ledger/cards/S47301-robust-lemma-Q-fourier-sparse-sums-stay-far-from-few-unaligned-pieces.md`. Proof: `attacks/auto-S0046-robust-layer-capture/04-proof-S47301.md`. The dossier `ledger/dossiers/dossier-S47301.md` does not exist yet (new card), so I worked from the uses list.

Read: the card, the proof, cards S2303, S35820, S36820, S37571, S37570, and `attacks/round55-beyond-linear/11-polynomial-gap.md` section 1.2. Nothing else was used.

## Step 1. Parameters, inequality (*), random subspace

Checked, correct.

- $R_j\le V_j\le V_W$ and S35820(b) give $0\le\dim R_j\le\dim\mathrm{Inv}\,\psi_j+1\le D-\tau-G+1$, so $D\ge\tau+G-1$ (uses $N\ge1$, so at least one piece exists).
- $\rho=\lceil\sqrt{2\log_2(16N)}\rceil+1$ gives $\rho-1\ge\sqrt{2\log_2(16N)}$, so $\binom\rho2=\rho(\rho-1)/2\ge(\rho-1)^2/2\ge\log_2(16N)$. Also $\rho\ge4$ (at $N=1$: $\lceil\sqrt8\rceil+1=4$), so $\rho\ge1$ as S37571(ii) requires.
- $x=\tau+G-3-\lceil\log_2N\rceil$ is an integer. $x\le(D+1)-3-\lceil\log_2N\rceil\le D-2$.
- (*): $\lceil\log_2N\rceil<\log_2N+1$ gives $x>\tau+G-4-\log_2N$ (the proof writes $\ge$, also true). With $G\ge\Lambda(N)-4+\log_2(r+1)+\kappa=4+\log_2N+12\sqrt{s_N\log_2(2s_N)}+\log_2(r+1)+\kappa$ this is $x\ge\tau+\log_2(r+1)+12\sqrt{s_N\log_2(2s_N)}+\kappa>0$. I re-expanded $\Lambda$: the $8$ and the $-4$ combine to $4$, which cancels the $-4$ from $-3-\lceil\log_2N\rceil\ge-4-\log_2N$; the $\log_2N$ terms cancel. No off-by-one. Hence $1\le x\le D-2$, so a uniform $x$-subspace of $V_W$ ($\dim V_W=D$) exists and S37571 applies with its $n=D$.
- S37571(i) with $R=R_j$: $2^{\dim R_j+x-D}\le2^{(D-\tau-G+1)+(\tau+G-3-\lceil\log_2N\rceil)-D}=2^{-2-\lceil\log_2N\rceil}\le\frac1{4N}$. Correct.
- S37571(ii) with $V_P=V_j\le V_W$, $\beta=\beta_j$ (symmetric bilinear on $V_j$ by S35820; S37571 allows any symmetric form, degenerate or not), $r=\rho$: $\Pr[E_j,\ \dim\mathrm{rad}(\beta_j|_{V_j\cap V_X})\ge\rho]\le3.47\cdot2^{-\binom\rho2}\le3.47/(16N)<\frac1{4N}$ ($3.47/16\approx0.217$). Correct; the S37571 constant 3.47 (refereed) replaces the constant 4 of S36820, either suffices.
- Union bound: failure probability $\le N(\frac1{4N}+\frac1{4N})=\frac12<1$. On the good event, $E_j$ holds and the bad event of (ii) fails, so $\dim\mathrm{rad}(\beta_j|_{V_j\cap V_X})\le\rho-1$ for all $j$. Only existence of $V_X$ is used.
- The choice of $V_X$ depends only on $(D,\tau,G,N)$ and the forms $\beta_j$, radicals $R_j$, directions $V_j$; not on $f$, the $h_i$, or $c$. Confirmed: no use of any identity.

## Step 2(i). Aligned side

Checked, correct. Identify $X=w+V_X$ with $\mathbb F_2^x$ by $v\mapsto w+v$ and a basis of $V_X$; the dual variable $\xi$ ranges over $\mathbb F_2^x$. $h_i|_X$ is invariant under $L_i\cap V_X$, and $V_X/(L_i\cap V_X)\hookrightarrow V_W/L_i$ gives codimension $\le\tau$ in $V_X$. Substituting $v\mapsto v+\ell$, $\ell\in L_i\cap V_X$, gives $\mathcal F(h_i|_X)(\xi)=(-1)^{\xi\cdot\ell}\mathcal F(h_i|_X)(\xi)$, so the transform vanishes off $(L_i\cap V_X)^\perp$, of size $2^{\mathrm{codim}}\le2^\tau$. By linearity $a=\sum_i\mathcal F(h_i|_X)$ is supported in the union $\Sigma$, $|\Sigma|\le(r+1)2^\tau$. The normalisation of $\mathcal F$ is irrelevant to supports. At $\tau=0$ each $h_i$ is constant on $W$ and $\Sigma\subseteq\{0\}$.

## Step 2(ii). Unaligned side

Checked, correct.

- If $P_j\cap X\ne\emptyset$ it is a coset of $V_j\cap V_X$ (intersection of two flats). With base point $y_1=y_0+w_1$, $D_v\psi_j(y_1+w')=\kappa_v(-1)^{\beta_j(v,w_1)}(-1)^{\beta_j(v,w')}$, so the restricted phase has form $\beta_j|_{V_j\cap V_X}$ with modified constants; its radical has dimension $\le\rho-1$ by Step 1.
- S35820(c), applied with $W'=X\cong\mathbb F_2^x$ and $F=P_j\cap X$: the (unnormalised) Walsh transform of $g_j|_X$ is a stabilizer function supported on a coset of $(\mathrm{rad})^\perp$, codimension $c_j=\dim\mathrm{rad}\le\rho-1$. The unitary $\mathcal F$ differs by the scalar $2^{-x/2}$, which is harmless.
- From support codimension $c_j$ to $2^{c_j}$ full-support $\mathbb Z_4$-quadratic phases: this is S37570(c), not S35820(c). S37570 is cited in the proof text ("equivalently [[S37570]](a),(c)") but is not in the card's `uses`, and its status is `proved` (no referee). I re-derived (c): put the support in adapted coordinates $(u,w)$ with support $\{w=0\}$ by an affine change of variables; on the support the function is a constant times $i^{m\cdot u+2q(u)}$; extend by the same formula in $(u,w)$; $\mathbf 1_{w=0}=2^{-c}\sum_{b\in\mathbb F_2^c}(-1)^{b\cdot w}$; each product $i^{m\cdot u+2q(u)}(-1)^{b\cdot w}=i^{m\cdot u+2(q(u)+b\cdot w)}$ is $\mathbb Z_4$-quadratic. An affine change of coordinates keeps the class up to scalars: translation gives $i^{m_k(z_k\oplus e_k)}=i^{m_ke_k}i^{m_kz_k}(-1)^{m_ke_kz_k}$ (a linear sign), and a linear change gives integer lifts of XORs, which $i^{a\oplus b}=i^ai^b(-1)^{ab}$ turns into extra quadratic signs. So S37570(c) holds and the step is correct (the same argument is written out inline in the refereed proof of S36820, step (ii)).
- If $P_j\cap X=\emptyset$, $g_j|_X=0$ and contributes nothing.
- Count: $s\le\sum_j2^{c_j}\le N2^{\rho-1}$, and $\rho-1=\lceil\sqrt{2\log_2(16N)}\rceil\le1+\sqrt{2\log_2(16N)}$, so $s\le N2^{1+\sqrt{2\log_2(16N)}}=s_N$. Correct.
- The phases are functions of $\xi\in\mathbb F_2^x$ and $b=\sum_jc_j\mathcal F(g_j|_X)$ is a linear combination of them; the coefficients $c_j$ and the $2^{-x/2}$ are absorbed. Exactly the class of S2303(2) (with its $n$ equal to $x$).

## Step 2(iii). S2303(2) in sup-norm form, Cauchy-Schwarz

Checked, correct.

- S2303(2) as stated: for nonzero $g$ on $\mathbb F_2^n$ that is a combination of $s\ge1$ $\mathbb Z_4$-quadratic phases, $\max|g|^2\le\mathcal B(s)\,\mathbb E_x|g(x)|^2$. Both sides are quadratic in $g$, so any normalisation of the transform (unitary or not) is fine. With $n=x$ and $\|b\|^2=\sum_{\xi\in\mathbb F_2^x}|b(\xi)|^2$ (a sum, as the proof declares), $\mathbb E_\xi|b|^2=2^{-x}\|b\|^2$. Normalisations match.
- If $b\ne0$ the number $s'$ of phases with nonzero coefficient satisfies $1\le s'\le s\le s_N$; $\mathcal B(k)=2^{12\sqrt{k\log_2(2k)}}$ is increasing for real $k\ge1$ and $s_N>1$, so $\mathcal B(s')\le\mathcal B(s_N)$. If $b=0$ the bound is trivial.
- $\log_2\theta=\log_2(r+1)+\tau+12\sqrt{s_N\log_2(2s_N)}-x\le-\kappa$ by (*). So $\theta\le2^{-\kappa}<1$.
- $|\langle a,b\rangle|=|\sum_{\xi\in\Sigma}a(\xi)\overline{b(\xi)}|$ since $a$ vanishes off $\Sigma$; then $\le(\sum_\Sigma|a|^2)^{1/2}(\sum_\Sigma|b|^2)^{1/2}\le\|a\|\,|\Sigma|^{1/2}\|b\|_\infty\le\|a\|\,((r+1)2^\tau\mathcal B(s_N)2^{-x})^{1/2}\|b\|=\theta^{1/2}\|a\|\|b\|$. Correct.

## Step 2(iv). The two inequalities on a coset

Checked, correct. $\mathcal F$ is unitary and linear, so $\|f+g\|_X=\|a+b\|$, $\|f\|_X=\|a\|$, $\|g\|_X=\|b\|$. Then $\|a+b\|^2=\|a\|^2+\|b\|^2+2\mathrm{Re}\langle a,b\rangle\ge\|a\|^2+\|b\|^2-2\theta^{1/2}\|a\|\|b\|$.
First: AM-GM gives $\ge(1-\theta^{1/2})(\|a\|^2+\|b\|^2)$. Second: $t^2-2\theta^{1/2}\|a\|t\ge-\theta\|a\|^2$ for all real $t$, so $\ge(1-\theta)\|a\|^2$. Both need only $\theta\le1$ to be meaningful and hold regardless.

## Step 3. Sum over cosets

Checked, correct. The cosets of the single fixed $V_X$ partition $W$; squared $\ell^2$ norms add over the partition. The per-coset bounds use the same $\theta$ (and in fact only the uniform bound $\theta\le2^{-\kappa}$, which depends on $(r,\tau,N,x)$ only; $\Sigma$ and $s$ vary with the coset but are bounded uniformly). Summing gives $\|f+g\|_W^2\ge(1-\theta^{1/2})(\|f\|_W^2+\|g\|_W^2)\ge(1-2^{-\kappa/2})(\cdots)$ and $\|f+g\|_W^2\ge(1-2^{-\kappa})\|f\|_W^2$.

## Edge cases and hidden exactness

- $r=0$: $\log_2(r+1)=0$, $|\Sigma|\le2^\tau$. Fine.
- $\tau=0$: every $h_i$ is constant on $W$, $\Sigma\subseteq\{0\}$, $|\Sigma|\le r+1$. Fine.
- $b=0$ on a coset (in particular a coset meeting no $P_j$): $\langle a,b\rangle=0$, both inequalities hold since $1-\theta^{1/2},1-\theta\le1$. Fine.
- Cosets missing some $P_j$: those $g_j|_X$ vanish; the count $s\le s_N$ only improves.
- Every $c\in\mathbb C^N$, including $c=0$ ($g=0$): fine; $c$ enters only through $b$, never through $V_X$.
- $f=0$: the inequalities read $\|g\|^2\ge(1-2^{-\kappa/2})\|g\|^2$ and $\|g\|^2\ge0$. Fine.
- Small $D$: not an issue; the hypothesis forces $D\ge\tau+G-1\ge x+2$. The hypothesis $G\ge1$ is implied by the threshold.
- Real $\kappa>0$ and non-integer $s_N$: only monotonicity of $\mathcal B$ on reals $\ge1$ is used.
- Hidden exactness: none. The only probabilistic or structural inputs (S37571, S35820, S37570) are about the pieces alone; the identity $f+g\equiv0$ of S36820 is never invoked. The only place S36820 used the identity was step (iii) ($\widehat{f|_X}=-b$); here it is replaced by the inner-product bound.

## Remarks of the proof

- Remark 1 (exact case): with $\kappa=G-\Lambda(N)+4-\log_2(r+1)>0$ the hypothesis holds with equality and the second inequality with $f+g\equiv0$ gives $(1-2^{-\kappa})\|f\|^2\le0$, so $f\equiv0$. This recovers S36820 at the same strict threshold. Correct. $\kappa=1$ gives $\|f\|^2\le2\|f+g\|^2$. Correct.
- Remark 2: $\|g\|^2\le\|f+g\|^2/(1-2^{-\kappa/2})$ follows from the first inequality. Correct.
- Remark 3: S2303(2) does state the sup-norm form, and the support form follows from it. Correct.

## Errors

No mathematical error found.

1. (Fixable, bookkeeping only; not a gap in the argument.) Step 2(ii) needs S37570(c) (support codimension $c$ gives $2^c$ full-support $\mathbb Z_4$-quadratic phases); S35820(c) gives only the support statement. S37570 is cited in the text but is missing from the card's `uses` (it is only in `related`), and S37570 is itself `proved`, not refereed. I re-derived S37570(c) above, and the same expansion appears inline in the refereed proof of S36820. Fix: add S37570 to `uses`, or copy the two-line expansion of S36820 step (ii) into the proof. Either way the dependency status should be visible to `build.py`.
2. (Cosmetic.) In (*) the first inequality may be written strict ($\lceil\log_2N\rceil<\log_2N+1$); the proof's $\ge$ is also true and is what is used.

Verdict: Correct
