# Referee T13 (round 39, line L07)

Date 2026-10-31. Cards S4510-S4514, proof note `attacks/round39-fullsupport/L07-note.md`, Sections 0-3. I did not write these proofs. Cited cards reread: S0001, S0100 (definitions), S1481, S3506, S0420, S2107, S4374 (context).

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4510 | Correct | yes | Ring, generators, the converse $\prod_{k\in T}(1-i^{x_k})=(-i\pi)^{\lvert T\rvert}x^T$, invariance and $\pi^Dt\in L_n$ all rechecked. Linear substitution needs $\phi\circ P=i^{x^TP^TSPx}$, which the shift-law proof contains. |
| S4511 | Correct | yes | $G=g(a\oplus b)\in L_{2n}$, $M_g=Z\Pi C\Pi Z^T$, minors give $e_1+\dots+e_k\ge2(\tau_1+\dots+\tau_k)$, then $\ell_m$ follows. Exponents of $M_{\phi^*}$ rechecked by hand on $A=\{00,10,01\}$: $\{0,2,2\}$. |
| S4512 | Correct | yes | $\mathbb E(-1)^{u^T\bar Sv}=\mathbf 1[u=0\text{ or }v=0]$, second moment $\lvert A\rvert\lvert B\rvert(\lvert A\rvert+\lvert B\rvert-1)$, Cauchy-Schwarz on eigenvalues, strict $>\frac12\min$: all rechecked, including $\lvert A\rvert=\lvert B\rvert=1$. |
| S4513 | Correct | yes | All three clauses proved; Abel summation and generator count in clause 3 checked. Sealed text is fine, but the Description's "depth at most 3" hypothesis can never hold; see the flag. |
| S4514 | Correct | yes | Hadamard, Markov, $\ell_\mu\le\mu\min(\lvert A\rvert,\lvert B\rvert)$, and both "in particular" numbers rechecked, including $\rho=1$, $D=0$. Add S4511 to `uses` for $\ell_m$. |

## Notes

**S4510.** Section 0 facts reread. $i-1=i\pi$ and $v(2)=2$ put the generators in $L_n$. For $f\in L_n$, $f=\sum_T(f_T\pi^{-\lvert T\rvert})\pi^{\lvert T\rvert}x^T$ gives the span. Translates use the shift law plus $(-1)^{c\cdot x}=i^{x^T\mathrm{diag}(2c)x}$. For $GL_n$: $w^TSw$ mod 4 depends only on $w$ mod 2, which is inside the shift-law proof, so $\phi(Px)=i^{x^TP^TSPx}$. Spot check: $\pi x_1\mapsto\pi(x_1+x_2-2x_1x_2)$ has $x_1x_2$ coefficient of valuation 3. The value $\max(0,\max_T(\lvert T\rvert-v(t_T)))$ in the Description is right and agrees with S3506 ($v\ge\lvert J\rvert$).

**S4511.** $(-1)^{a\cdot b}=\sum_T(-2)^{\lvert T\rvert}a^Tb^T$ with only $T\in\mathcal T_A$ surviving needs the down-set property, which is used correctly. $M_{\phi^*}=DZ\,\mathrm{diag}((-2)^{\lvert T\rvert})Z^TD$. By hand, $n=2$, $A=\{00,10,01\}$: row reduction gives exponents $\{0,2,2\}$, $\det=4$. Test $g=\pi x_1+\pi x_2$: exponents $(1,1,5)$; partial sums dominate $2(0,1,2)$ and $\ell_m$ stays below the bound for $m=1,2,3,4,6$. Test $n=1$, $g=\pi x$: exponents $(1,1)$, equality at $m=2,3,4$. Corollary 1.5 and the tightness sum $\sum_{i<u}\binom ni(2u-2i)$ rechecked.

**S4512.** $Y(a,a')^2=\sum_{b,b'}(-1)^{(a+a')^T\bar S(b+b')}$, and the count $\lvert A\rvert\lvert B\rvert^2+\lvert A\rvert^2\lvert B\rvert-\lvert A\rvert\lvert B\rvert$ is inclusion-exclusion. The strict inequality reduces to $\lvert B\rvert>\lvert A\rvert-1$ for $\lvert A\rvert\le\lvert B\rvert$. Example $A=B=\{0,u\}$: bound $4/3$, $\det=1-\phi(u)^2=2$. Johnson example $J-2I$ has eigenvalues $n-2,-2$, so rank $n$ for $n\ge3$. $f=0$ is fine since $\max_\phi$ rank is at least 1.

**S4513.** Clause 1: $r_j=\pi^Dc_j$ is forced by independence on $E$. Zero target gives depth 0. Clause 2: $g=\sum r_j\phi_j$ is global in $L_n$, $\Sigma_C(g)=\pm g'_{[d]}$ after an affine change, and $\Sigma_C(g)=\pi^D\Sigma_C(t)$. Case $d=0$ gives $\mathcal D_E\ge-v(t(x_0))$, fine. Clause 3: if $H\equiv PQ$ mod $\pi^m$ with $P$ having $N$ columns, the image lies in an $N$-generated module, and a submodule of one has at most $N$ cyclic summands by counting $\pi$-torsion, so $\#\{e_j<m\}\le N$. With $N_i=\#\{e_j\le2i\}\le\binom n{\le i}$ and weights decreasing by 2, Abel summation gives the sum. Check $n=1$, $\bar S=1$, $A=B=\mathbb F_2$: exponents $\{0,2\}$, $\ell_3=4$, $\ell_4=6$, both equal the bound. Lemma 3.2, the BCH example and Corollary 3.3 rechecked; constant $n^{3+\epsilon}/(4(n+1))\ge n^{2+\epsilon}/8$ holds for $n\ge1$.

**S4514.** $M_\phi$ and $H_{\bar S}$ have one Smith form. Least $\rho$-minor valuation is $e_1+\dots+e_\rho$; a nonzero integer minor has $2$-adic valuation at most $\log_2\rho^{\rho/2}$. The hypothesis $D+1>\log_2\rho$ makes the denominator positive. $h(D)=2(D+1)/(D+1-\log_2\rho)$ decreases in $D$; at $D=n$, $\log_2\rho\le n$ gives $2(n+1)$. For $\rho\le2^{n/2}$, $\log_2\rho/(D+1)<\frac12$. Example $n=1$, $A=B=\mathbb F_2$, $g=\delta_0$, $D=\mu=1$, $\phi=i^x$: ratio 1, middle 2, right 4.

## `uses` corrections

- S4514: add S4511. Its Statement takes $\ell_m$ (and $R$) from there. No cycle.
- S4512: S0001 is nominal, the Statement is self-contained. Harmless.
- S4510, S4511, S4513: as listed.

## Flags

No new card outside this batch is taken as given: S4510 and S4512, the only new cards cited in a proof, are refereed above. S0001 and S0100 are definitions.

**Flag 1, the main one: clause 3 of S4513 can never prove more than $s\ge2$, and the "depth at most 3" hypothesis is false for every set.** The sealed clause stays true. What fails is its use in the S4513 and S4514 Descriptions, L07-note lines 107 and 111, and the second candidate in L07-report line 58.

Let $A,B$ be arbitrary, $g\in L_n$, $m\ge0$. The first step of Lemma 1.2 needs no down-set, and it gives $M_g=\sum_{T,U}\pi^{\lvert T\rvert+\lvert U\rvert}C_{T,U}\,z_T\,z_U^{\mathsf T}$ with $C_{T,U}\in R$, $z_T=(a^T)_{a\in A}$, $z_U=(b^U)_{b\in B}$. Group the pairs with $\lvert T\rvert\le\lvert U\rvert$ by $T$ and the others by $U$. This writes $M_g=\sum_i\pi^{2i}W_i+\sum_i\pi^{2i+1}W_i'$ with $W_i,W_i'$ over $R$ of rank at most $\binom ni$. By facts (a), (c) of Section 0,
$$\ell_m(M_g)\le\sum_i\binom ni\big((m-2i)_++(m-1-2i)_+\big).$$
Take $g=\sum_jc_j'\phi_j$ with $g=\pi^dt$ on $A+B$ and $m=d+1$. For every $R$-valued $t$ and every decomposition,
$$\mathrm{rank}_{\mathbb F_2}(M_t^{A,B}\bmod\pi)\le\sum_{i\le d/2}\binom ni(2d+1-4i)<2\sum_{i\le d/2}\binom ni(d+1-2i).$$
So clause 3 read as a lower bound gives $s\ge$ a number below 2, whether or not the phases are dependent on $E$.

For $\delta_0$ and $A=B$, $d\le3$ forces $\lvert A\rvert\le3n+7$. Hence for $n\ge3$ no set of size $n^{3+\epsilon}$ has $\mathcal D_{A+A}\le3$, for any decomposition. The bound on $\mathcal D_E$ here depends on $\lvert A\rvert$ alone and beats the cube bound, so "a parameter of the decomposition, not of the set" (note line 111) is wrong. Also wrong: "then the flattening gives a real bound" (line 111), and "the escape" in the S4514 Description as far as S4513 supplies it.

Checks of the display: $n=1$, $g=i^x$, $A=B=\mathbb F_2$, $\ell_3=4\le6$. $g=\pi\delta_0$: $\ell_2=2\le3$, $\ell_3=4\le6$. $m=1$: bound 1, and $g$ mod $\pi$ is constant.

Not closed by this: the test with the true $\max_\phi\ell_{d+1}(M_\phi^{A,B})$ on a given pair, which can be smaller than the binomial expression. The display is the arbitrary-set form of S4511 up to a factor 2, and it is worth its own card.

**Flag 2.** L07-note line 109 lists the conjecture S2107 as a depth law for phase decompositions. S2107 bounds $a_{\max}(V)$ against $L_S(V)$, which contains every stabilizer state in $V$, so this is the reading of brief Fact 6. It is in no sealed text and in no card of this batch. The $M\log_2M$ bound of S0420 does hold, by its own proof, for $L_V/L_B$.

**Flag 3.** L07-note line 75 says "for any $A,B$" for $\mathbf 1_{\Lambda_k}$, but with $D\ge n-2k$ the cap needs the parenthesis ($\min(\lvert A\rvert,\lvert B\rvert)\le2^{n-2k-1}$ or a down-set). Lucas and $D\ge n-2k$ themselves are correct. Not sealed.

**Flag 4.** S4513 and S4514 Descriptions should be appended with Flag 1. S4514's first sentence, "for any sets $A,B$", is fine for $\delta_0$.
