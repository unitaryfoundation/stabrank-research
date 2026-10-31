# Referee N41 (sample, round 36)

Batch: S1643, S1707, S1723, S1922, S2104, S2120, S2165, S2181. Date 2026-10-30.

Independence: I opened no referee file. The card files were read whole, so History lines were on screen, including the S2102 line reporting a flag by N02 and N03 on $\bar e(4)$. Each verdict below rests on my own re-derivation from the proof pointer. No script was run; computed inputs (S2161, S0425) are taken from those cards.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1643 | Correct | yes | Double count with S1640(b), re-derived through information sets and the Johnson step; the $d<k$ case, (a), (b) with the cap bound of 04-fourier Cor 2.2, and (c) for every $M$ all check. |
| S1707 | Minor | yes | (a) and the line restriction in (b) re-derived. The "Hence" clause leaves $\beta$ unquantified and fails for $\beta<0$; it holds for $\beta\ge0$, the range of S1425. |
| S1723 | Correct | yes | (a) to (c) follow from S1722, whose atoms, inclusion-exclusion, ladder and count I re-derived; $(2n+5)(M+1)\le7nM\le(nM)^3$ checked; $K\ge\chi(t)$ holds, so S0821(i) applies. |
| S1922 | Correct | yes | Truncated sums agree off $H_\mu$, the error is integral on $H_\mu$, the count is S1722's; lower bound from S0821(ii) and S0060 with clean constants; Consequence re-derived, including the exclusion of $\mu=0$. |
| S2104 | Overclaimed | unknown | At $\mu=4$ a non-flat $|T|=4$ cell gives only $s(4)=5$, not $\bar e(4)=4$, because the cutoff is not the true multiplicity. Every other $\mu$ and the Consequence stand. |
| S2120 | Minor | yes | All three clauses re-derived. Only slip: the sealed citation "(S1901)" is the tensor lemma, not the cell closure; the object is defined inline, so nothing depends on it. |
| S2165 | Wrong | no | Clause 1's parenthetical and clause 3's chain fail: an $r=1$ cell with no full-rank flat, and $|T|=7$ with $k=4$ forced, so $2k=8>6$. The Gram bound itself stands. |
| S2181 | Wrong | no | $\varphi=(1,-1,-1,-1)$ is fixed by $\mathrm{GL}_2(\mathbb F_2)$ and is not in the list: the elliptic reduction is false. The odd-$k$ split and clause 2 stand, the latter with a corrected factor. |

## 2. Clauses that stand

**S2104.**
- The whole display for every $\mu\ne4$.
- At $\mu=4$: the display with $\bar e(4)$ replaced by $5$, so with $\lceil4k\rceil$ and $\log_2n+5$. The sealed form also holds at $\mu=4$ if no realised non-flat $|T|=4$ cell has $\epsilon_T(V)=5$, for instance if $H_4=\emptyset$.
- The Consequence $\mu\ge\frac k{2+\epsilon}-o(1)$ for all $\mu$. At $\mu=4$ the hypothesis on $|H_4|$ with $\frac92$ is within $1+o(1)$ of the same bound with $5$, so one still gets $L/4\le M+4\sum_{j\le4}\binom Mj$.
- The $k=5$ clause, which uses only $\mu=2$.

**S2165.**
- Clause 1: $\epsilon_T(V)\le\epsilon_T\le\epsilon(N_T|_F)$ for every flat, indeed every subset, $F\subseteq\Omega_T$ of rank $\rho_T$. The parenthetical holds only when $H_1$ is a hyperplane of $A_T$.
- Clause 1, $|T|=5$: $\epsilon_T\le6$ (S2161 if $\rho_T=5$, S2100(ii) with $s(4)=5$ otherwise).
- Clause 1, isotropic case: $\le2\lceil\log_2\rho_T\rceil$, reading "common isotropic coset" as: all ratios $\tau_l/\tau_{l'}$ on $F$ are constants times $\pm1$ characters.
- Clause 2: the congruence $(2^kI_s-G_S)\widehat y_S\in R^s$ and the display, for any orthogonal $F$, without the parenthetical on $k$.
- Clause 3: $\epsilon_T\le2k+2v_2(2^k-|T|)$ for $2^k\ne|T|$; for odd $|T|$, $k\ge1$: $\widehat y(x_*)\in R$ and $\epsilon_T\le2k$.
- Clause 3, last step: $2k\le2\lceil\log_2|T|\rceil$ holds exactly when $k=\lceil\log_2|T|\rceil$. For true characters with larger $k$ the end bound $\epsilon_T\le2\lceil\log_2|T|\rceil$ still holds: apply the one-against-rest functional of S0423 on a coset of dimension $\lceil\log_2|T|\rceil$ avoiding $x_*$.

**S2181.**
- Clause 1 with $A$ affine (CNOT and $X$ gates) and the unit $\lambda$ changed, so $\mathrm{AGL}_k\times\mu_4$. Translation by $c$ with $\ell(c)=0$ adds $\Omega(\cdot,c)$ to $q$; translation with $\ell(c)=1$ adds $\ell+\Omega(\cdot,c)$. These kill the elliptic blocks and the $q(e_1)=1$ case of subcase 2b.
- The $k=2$ sentence on the six $\mathrm{AGL}_2\times\mu_4$ classes of S1681.
- The odd-$k$ sentence, unchanged; proof in Notes.
- Clause 2, all bullets, with the Walsh slices equal to $b_{(u,0)}$ in S1680's normalisation. The factor $2^{k-j}$ belongs to route 26's normalisation $b_z=2^{-k}\sum\dots$ only.

## 3. `uses` corrections

- S1643: none.
- S1707: none. The route cites deprecated S1486 for $\chi(F\circ g)\ge\chi(F)$; the Description re-proves it from S0373(1), which is listed.
- S1723: none.
- S1922: S1723 listed, never invoked (Theorem 1.3 generalises it; the proof uses S1722's atoms and count).
- S2104: S0004 listed, never invoked.
- S2120: none in `uses`. Replace the Statement's label and the Notes' "S1901" by S2100 for the cell closure; S1901 contains neither the closure nor the bound $M2^{\mu-1}$.
- S2165: S0710 listed, never invoked.
- S2181: S0144 listed but it is the even-cancellation lemma, not the normal form it is cited for; invoked and not listed: S0001 (normal form $i^{\ell}(-1)^q$).

## 4. Notes

**S1643.** Lemma 1.0: $\pi_B$ is injective on $A$, and a layer point off $Q_B$ has $|\pi_B(x)|\le k-1$. Theorem 1.1 at $\delta d=\sigma_B\le\sigma$: collisions cost $\binom k2(\sigma-1)/(d-1)\le\binom k2\sigma/d$; without collision the slice code has no weight-2 word, so the last point has one admissible class, at most $\sigma/(d-k+1)$. The free class is covered by §0 of the route. For $d<k$, $2^d=D_{k-1}(d)$. (b) for approximants needs the first inequality of Cor 2.2 (`attacks/round23-capture/04-fourier.md`), which is one line and is proved there, though S0065's Statement records only the second. (c): pieces below threshold cover fewer than $N/(2M)$ points each.

**S1707.** Lower half: $x^j=a_j+z_j(a_j+b_j)$ pushes $\mu_p$ to uniform and $g(x^j(z))=z_j$; averaging fixes $(a,b)$; substitution in $z$ does not raise the degree. Upper half: union bound over blocks; the $(g(x^j))_j$ are $\mu_p$-distributed. (b): an affine bijection sends $a_j,b_j$ to $0,e_1$, then slice (S0373(1)). "Hence": $\deg^{(p)}_\epsilon(F)\ge\deg_\epsilon(F\circ g)/m>(C/m)\chi(F\circ g)^\beta\ge(C/m)\chi(F)^\beta$ needs $\beta\ge0$. For $\beta<0$ it fails: $k=1$, $F(z)=z$, $g=\mathbf 1_{W_3}$ ($m=3$, $\chi=2$, $\deg_{1/16}=3$), $C=3$, $\beta=-1$. Repair: add "$\beta\ge0$".

**S1723.** $\{\tau_l=\zeta\}$ on a flat is a quadric level set on the subflat $\{\lambda_l=a\}$, at most $\lfloor n/2\rfloor+1$ states by S0822 ($r+1$ terms, telescoping checked). Products: S0821(iv). Count: $\sum_{\emptyset\ne T\subseteq T'}(4(\lfloor n/2\rfloor+1))^{|T|}=(4\lfloor n/2\rfloor+5)^{|T'|}-1$. $\binom Mk\le\binom\mu kM^k$ gives $(M+1)^\mu$. (b): $\mu=0$ means no deep piece, and the bound is $M$. (c): independence of a rank-attaining family forces $\mathbb Q(i)$ coefficients, so $t\in L_V$; $t=0$ is trivial. Route D1(c) "is (b) with $W$ everything" is right once the shallow count is $M-|W|$.

**S1922.** For $x\notin H_\mu$ every $T'$ with $x\in A_{T'}$ has $|T'|\le\mu$, so $f_{T,\zeta}(x)=\mathbf 1_{a(T,\zeta)}(x)$; hence $t_W-\sum t_W(a)f_{T,\zeta}$ vanishes off $H_\mu$ and is integral there. States: as S1722, with $T'\subseteq W$, $|T'|\le\mu$. Lower bound: $a_N=\lceil\log_2N\rceil$ in `10-exact.md`; $a_N\le k\log_2n$ needs $k\ge2$; $D_k(T)\le\binom{T+k}k$. Consequence: $\mu=0$ gives $L/2\le M\le n^{2+\epsilon}$, excluded by $\epsilon<k-2$; for $\mu\ge1$, $L/4\le((2n+5)(M+1))^\mu$; for bounded $\mu$ take logarithms. If $\mu$ grows the claim is empty.

**S2104.** Chain: S2102(b) gives $V'$, S0620 applies, S1620's arithmetic gives the clean form; each step is fine once $e^{\min}(V',\mathbf 1_{\Lambda_k})\le\bar e(\mu)$ is known. For $\mu\le3$ and $\mu\ge5$: $\epsilon_T\le s(\rho_T)\le s(\mu)$ with $s$ monotone (border $N'$ by a repeated row and column, Smith form gains a factor $2$), $s(2)=2$, $s(3)\le3$. At $\mu=4$, $\bar e(4)=4$ comes from Cor 1.7 of route 22, where "non-flat $\Rightarrow|T|\le\mu-1$" uses the true multiplicity. In Theorem 2.1 $\mu$ is a cutoff: $T$ with $|T|=4$ can be non-flat, punctured by points of $H_4$, and there only $s(4)=5$ is available. Witness in Flags. I found no counterexample to the sealed inequality and no repair: the $a_{\max}(V_T)\le4$ trick needs an extension integral on the puncture. Verdict Overclaimed.

**S2120.** Clause 1: at $x$, the sum over $T\subseteq S\subseteq T(x)$ is $[T(x)=T]$; empty $A_S$ vanish; $\pm1\in R$. Converse: $A_S=\bigsqcup_{T\supseteq S}C_T$. Clause 2: each generator restricts on $C_T$ to $\tau_l|_{C_T}$ with $l\in T$, or to $0$; the cells are disjoint. Clause 3 is immediate. Independence of $B$ is not used, so the tuple form is fine, and any ring containing $\mu_4$ works, so sealed $R=\mathbb Z[i]$ is fine.

**S2165, clause 1.** $n=3$, $A=\{x_3=0\}$, $\tau_1=1$, $\tau_2=(-1)^{x_1}$, $\tau_3=(-1)^{x_2}$, $s_4=\mathbf 1_{\{x_1=x_2=0\}}$. $T=\{1,2,3\}$, $r=1$, $H_1=\{000\}$, $\mu=4$, $|T|=3\le\mu-1$. On $\Omega_T=\{100,010,110\}$: rows $(1,-1,1),(1,1,-1),(1,-1,-1)$, determinant $-4$, so $\rho_T=3$. Flats in $\Omega_T$ have at most $2$ points, hence rank at most $2$: no $F$ exists, against the "in particular, whenever $r=1$". The route's "coset of $\mathrm{dir}H_1$" has rank $1$ here.

**S2165, clauses 2 and 3.** $S=\{0,e_1,e_2,e_3,e_4,1111,e_1+e_2\}\subset\mathbb F_2^4$; its first six elements already give all $15$ nonzero differences ($4+1+6+4$). $n=5$, $A=\{x_5=0\}$, $\tau_a=(-1)^{a\cdot x}$, eighth piece $\mathbf 1_{\{x_1=\dots=x_4=0\}}$: $|T|=7$, $\mu=8$, $\rho_T=7$, $H_1=\{0\}$. A 3-flat has $U^\perp=\{0,w\}$ with $w=a+b$, so $\tau_a,\tau_b$ are proportional on it: every orthogonal $F$ has $k=4$. With $F=A$, $s=1$, $2^4-7=9$ is odd: the sealed chain reads $\epsilon_T\le8\le6$, false in the last step. The clause 2 parenthetical fails on the same object (at $|T|=6$ already); S0423 gives one-against-rest separation, not pairwise orthogonality.

**S2181.** $\varphi=(-1)^{y_1y_2+y_1+y_2}$ has $\ell=0$, $\lambda=1$. $\mathrm{GL}_2$ fixes $0$ and permutes nonzero points, so $\varphi\circ A=\varphi$; the list at $\ell=0$, $k=2$ is $\lambda(1,1,1,-1)$, $\lambda(1,1,-1,-1)$, $\lambda\mathbf 1$, each with $+1$ at a nonzero point when $\lambda=1$. The route's "$y_1y_2+y_2$" has one nonzero point of $q=1$, the elliptic form three. Also $(1,i)\otimes(1,i)$ has $\ell=y_1\oplus y_2$, $q=y_1y_2$, $k_0=2$, nonzero values $\{i,i,-1\}$ against $\{1,i,-i\}$ for the core. "Irreducible" also fails: $(1,1,i,-i)\sim(1,i)\otimes(1,-i)$ under CNOT. `scripts/r30_26_check.py` tests only the $(k-1)\times1$ split. Odd $k$: $\Omega$ alternating on odd dimension gives $0\ne e\in\mathrm{rad}\,\Omega$. If some $e$ has $\ell(e)=1$ split along $\ker\ell$; otherwise along any complement of $e$. Clause 2 slices: $\Phi_{(\varphi_j)_u}t^{(j)}=\Phi_{\varphi_{(u,0)}}\tilde t=b_{(u,0)}$, as in S1684(1); at $u=0$ the sealed factor would give $2^{k-j}c\ne c$.

## 5. Flags outside the batch

- S2102(a): the bound $e_4(V,B)\le\bar e(4)=4$ is false. Pull an S0425 pattern set with $\epsilon=5$ back to $A\times\mathbb F_2$ and puncture one point with a fifth piece: all four patterns survive, $T$ is non-flat, $\epsilon_T(V)=5$. S2102(b)'s last display at $\mu=4$ then lacks a proof.
- S2105, S2106, S2110 and other users of $\bar e$: check for use of $\mu=4$ with the value $4$.
- Cards citing S2165 (S2220, S2262, S2480 to S2485, S2905, S2950, S2951, S3224, S3847, S1908, S2108): any use of $k\le\lceil\log_2|T|\rceil$ for pairwise orthogonal flats, or of the $r=1$ parenthetical, needs a look.
- S0423 is cited for pairwise separation in route 25 Section 3.2; it gives one-against-rest only. At $|T|=5$ pairwise $k\le3$ does hold by counting; at $|T|\ge6$ it can fail.
- Route 26 normalises $b_z$ with $2^{-k}$ (Lemma 1.1, Prop 1.2, Prop 3.1) while S1680 does not: S2180, S2182 may carry the same factor.
- S2181's Description and Evidence keep the false normal form; route 26's note on $y_1y_2+y_2$ is wrong.
- S2120's Notes credit S1901 with a bound that card does not contain.
