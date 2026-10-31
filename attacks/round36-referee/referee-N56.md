# Referee batch N56 (S0740, S0743, S0744)

Date 2026-10-30. Proof pointer for all three: `attacks/round29-depth/07-target-lever.md`. Verdicts written before reading any History or referee file.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0740 | Correct | yes | Representation clause is S4170(4) with $e=e_{\rm hi}$, same threshold; the shell only adds $D_{k-1}(n)$. Span clause: a basis attaining $e^{\min}$. Gauss bound, isolation, pairing and count re-derived by hand. |
| S0743 | Minor | yes | Items 1 to 4 all check. Item 3's proof needs $F^{L-1}$, undefined at $L=0$; repaired with cells $T^0_a$ and $V'=V$, $\dim\le M\le M^2/2$. The sealed $KK'$ form is the route's $K^2$ proof verbatim. |
| S0744 | Minor | yes | S0740 at $T_n$, constants and S0303 all check. S0745 does not say the low coefficients lie in $\mathbb Q(i)$, which S0740 assumes; repaired in one line, since low coefficients never enter. |

## Clauses that stand

All three cards are Correct or Minor; nothing to list.

## `uses` corrections

- S0740: none. S0101 is invoked only for the span clause, where the definition of $e^{\min}$ ([[S0100]]) already suffices; keep it. S0054 is rightly in `related`: it is $k=5$ only, and the general-$k$ dependence is S4170.
- S0743: none. S0584 is not needed (S0583 gives $e^{\min}=2$). S0546 in the route text is correctly replaced by S0940, S0589 by S1860.
- S0744: none.

## Notes

### S0740

- First clause. Hypothesis $e_{\rm hi}\le\frac2k(T+1-a_N)-3$ is exactly $T\ge a_N-1+\frac k2(e_{\rm hi}+3)$, the threshold of S4170(4), and $e_{\rm hi}$ is an integer. That clause gives $N\le h_U(k)\le|\mathcal F_{\rm lo}|D_k(\lfloor T\rfloor)$ with $U$ the low supports only; the term $D_{k-1}(n)$ is slack.
- The route's own proof (with the shell) checked: $G=u\varpi^{e}\sum_{\rm hi}c_ss$ is integral, $v(G(y))=e$ on $\Lambda\setminus U$, and pairing with $p_1p_2$ gives $v(G(y))\ge\lceil2d'/k\rceil-2$ with $d'\ge T+1-a$. Since $e\le\frac2k(T+1-a)-3$ this is a contradiction unless $y\in\mathrm{cl}_k(U)$.
- Re-derived independently: S4170(1) by expanding $i^{y_j}=1+(i-1)y_j$ and $(-1)^{\rm mono}=1-2\,{\rm mono}$, rate $\min(1,2/k)$, which is where $k\ge2$ enters; isolation (02 Lemma 2.1); $|\mathrm{cl}_k(U)\cap\Lambda|\le h_U(k)$ by monomial separation; $h_\Sigma(k)\le|\Sigma|=D_{k-1}(n)$.
- Edge cases: no high pieces (empty minimum, $e_{\rm hi}=0$, $\Lambda\subseteq U$); $n<k$ ($N=0$, $a_N$ undefined, statement vacuous); real $T$ works by S4170(3)'s strict-inequality argument.
- Sanity: $k=2$, $n=12$, $T=11$, full-cube pieces at depth $\le2$ are excluded, and the card's $k=1$ failure is genuine, so the range $k\ge2$ is needed and is sealed.
- Second clause: take a stabilizer basis attaining $e^{\min}(V,t)$; then $|\mathcal F_{\rm lo}|\le K$, $e_{\rm hi}\le e^{\min}$.

### S0743

- Item 1: $\varpi^et_0\in L_S(V')$ and $\varpi^e(t-t_0)\in L_S(V_0)$ both lie in $L_S(V'+V_0)$, and $t$ is integral, so S0101 applies. Sums: same. Tensor: $\varpi^{e_a+e_b}a\otimes b\in L_S(W_a\otimes W_b)$, and $s\otimes s'$ is a stabilizer state of the product, $\dim\le KK'$. The route writes $e^{(K^2)}$ with a common $K$; the proof does not use $K=K'$.
- Item 2: $R^{2^n}=\bigoplus R\delta_x\subseteq L_S(\mathbb Q(i)^{2^n})\subseteq R^{2^n}$. With $n_0=5$ in S0125, $2^{5m}=M^5$; with S0940, $2^{4m}=M^2$.
- Item 3, $L\ge1$: $M\ge|T^L|+|F^{L-1}|$ (terms $k=L$, $k=L-1$ of the two sums in S0562), so at most $M^2/4$ cells $C$, each a flat. On $C$, $\epsilon_L\equiv e_j$, and pointwise $\epsilon_L\mathbf 1_{Z_L}=\frac12(e_j+(-1)^{q^L_a})$: value $e_j$ if $(-1)^q=e_j$, else $0$. So $2t\in L_S(V')$, $\dim V'\le M^2/2$, and $\varpi^2=2i$. The perturbation clause is item 1 with $V_0=V$, $\dim V\le M$, plus monotonicity.
- Item 3, $L=0$ (missing from the route): S0562 allows $L=0$, where $F^{-1}$ does not exist. Then $t=\pm\mathbf 1_{Z_0\times0}$, $2\mathbf 1_{Z_0\cap T^0_a}=\mathbf 1_{T^0_a}+(-1)^{q^0_a}\mathbf 1_{T^0_a}$, so $V'=V$, $\dim\le M\le M^2/2$ since $M\ge2$.
- Item 3 leaves $V$ undefined; it is the span of the chain's $M$ pieces, as in S0562.
- Item 4: both identities verified; the $4$ and $6$ states are independent (evaluate at $0000$, $1100$, $0011$, $1111$, resp. at the points). $u'$ of S0583 is $\mathbf 1-\delta_{11}$. $e^{\min}=e^{(3)}=2$ by S0583 with $\chi=3$; $e^{\min}(\mathbf 1_{\{|x|\le2\}})=2$ by S1860.

### S0744

- Item 2 of S0745 reads $-v(c_s)\le\frac2k(T_n+1-a_N)-3$ on high pieces. The right side is positive for large $n$ because $\delta<1$ and $a_N=O(\log n)$, so $e_{\rm hi}$ meets the hypothesis of S0740 also when there are no high pieces.
- Count: $(n\chi)^C\ge(N-D_{k-1}(n))/D_k(T_n)$, with $D_k(T_n)\le(T_n+1)^k\le(2n^{1-\delta})^k$ and $N-D_{k-1}(n)\ge\frac12(n/k)^k$, so $(n\chi)^C\ge n^{k\delta}/(2(2k)^k)$ and $c=(2(2k)^k)^{-1/C}$.
- Rest: $c\,n^{k\delta/C-1}\ge n^{2+\epsilon}$ for large $n$ when $\epsilon<k\delta/C-3$; S0303 at $\alpha=2+\epsilon$; $\Omega(m^{2+\epsilon})$ gives the exact half of S0023 with any smaller exponent.
- The slip: S0745 fixes no field for the low coefficients. Repair: with the high coefficients fixed, the low coefficients solve a linear system over $\mathbb Q(i)$, so may be taken in $\mathbb Q(i)$. Alternatively apply S4170(3) to the high part with $E$ the low supports.

## Flags outside the batch

- S4170 sealed text defines $h_E(k)$ as restrictions to $E$ of "such polynomials", which literally means polynomials vanishing on $E$, so dimension $0$. The intended meaning is all polynomials of degree $\le k$ (02 Def 2.0 context). Wording only.
- S0745 Statement: no field given for the coefficients $c_s$ of low pieces (see S0744 note). Harmless.
- S0741 Statement fixes $K\ge\chi(t)$; S0743 item 3 uses non-integer $K=M^2/2$ when $M$ is odd. Harmless.
