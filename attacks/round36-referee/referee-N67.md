# Referee N67: S0380, S0381, S0391

Date 2026-10-30. Proof pointer for all three: `attacks/round26-towers/02-tall-towers.md`. Each verdict was reached before reading the card's History.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0380 | Minor | yes | Lemma 1.1 and (1)-(4) re-derived. Slip: (4) applies S0101 to non-integral $t_0$, but S0101 is sealed for $t\in L_V$; the route 01 proof extends verbatim to all $t\in V$. |
| S0381 | Correct | yes | Both inequalities and the "more precisely" clause re-derived. $u$ clears denominators, S4180 gives $e^{\min}\le a_{\max}$, and S0380 is applied only to the integral vector $ut_0$. |
| S0391 | Minor | yes | All four items re-derived. Route Prop 3.4's equality $h=v(\sum\gamma_i\sigma_i)$ fails for the proof's $\zeta$; only $h\le v(\cdot)$ holds, and items 3 and 4 need only that. |

## 2. Clauses that stand

Not needed: no card is below Minor. Every clause of all three cards stands.

## 3. `uses` corrections

- S0380: nothing invoked is missing. S0041 is listed but never invoked directly (notation, already reached through S0100); optional removal, harmless. S0140 is reached through S0141.
- S0381: none. S0100, S0101, S0380, S0392, S4180 are each invoked. The sealed text cites S0106 only for a symbol it defines inline.
- S0391: none. S0100 and S0164 give notation, S0144 gives the parity, S0380 gives item 1.

## 4. Notes

**S0380.**
- Lemma 1.1: each nonzero affine function on the grid $\{0,\dots,K\}^M$ has at most $(K+1)^{M-1}$ zeros, and $K(K+1)^{M-1}<(K+1)^M$. Correct.
- (1), (2): $\mathcal H$ is finite and every member is proper in $V$, including $S$ of size $M$ with dependent states. Taking $|S|=M-1$ also forces all $b_l+k_l\ne0$. $\chi(t)\le M$ holds in the variant too, because $V$ keeps its stabilizer basis.
- $e^{\min}(t)=e^{\min}(V,t)$: any $V'$ in the S0100 minimum is a span of $M$ stabilizer states, so $V'=V$.
- (3): ultrametric, $v(k_l)\ge0>v(b_l)$.
- (4), the slip: S0101 gives $e^{\min}(V,t)=\min\{e\ge0:\varpi^et\in L_S(V)\}$ only for $t\in L_V$, while $t_0$ may be non-integral. Repair: for $t\in V$ and any stabilizer basis $B$, $\varpi^{e(B,t)}t\in L_B\subseteq L_{B^\ast}$ with $B^\ast$ lattice-maximal, so $e(B^\ast,t)\le e(B,t)$. The formula therefore holds on all of $V$, and $e^{\min}(V,\cdot)$ is constant on classes mod $L_S(V)$.
- Variant, (1): if the $\lambda_l$ are not stabilizer states, "$t=\sum(b_l+k_l)\lambda_l$ is rank-attaining" is ill-typed. Read it as $\chi(t)=M$, with the rank-attaining decomposition being the expansion of $t$ in a stabilizer basis of $V$. "Integral" in the variant means $R$-integral, as in S0100.

**S0381.**
- ($\le$): a rank-attaining decomposition of $t\in\mathbb Z[i]^{2^n}$ is independent, so Cramer puts its coefficients in $\mathbb Q(i)$. Thus $t\in L_{V'}$, the minimum in S0100 is over a nonempty set, and $e^{\min}(V',t)\le a_{\max}(V')\le A(M)$ by S4180.
- ($\ge$): $t_0\in L_V$ with $e^{\min}(V,t_0)=a_{\max}(V)$ exists by S4180. The odd integer $u$ is a unit of $R$. Stabilizer states lie in $\mathbb Z[i]^{2^n}$, so $t=ut_0+\sum k_ls_l\in\mathbb Z[i]^{2^n}$. All three vectors $t,ut_0,t_0$ are in $L_V$, so S0101 applies as sealed.
- Check at $M=1$: $t=cs$ forces $c\in\mathbb Z[i]$ on unit entries, so $e^{\min}=0=A(1)$.

**S0391.**
- Item 1: (SC') $\Rightarrow$ (SC): the sum over $J_0$ equals $t$ minus shallow integral terms, so $h(J_0,g)\ge e$. (SC) $\Rightarrow$ (SC'): for $h\ge1$, $b=\varpi^{-h}g$ and S0380 (1), (3) give a single-class decomposition with $J_0=J$, depth $h$. $t_0$ is $R$-integral; for $\mathbb Z[i]$ scale by an odd integer, which leaves $h$ unchanged. $h=0$ is trivial. (SC') is `stated` as S0390, as claimed.
- Item 2: S0144 with $m(x)=0$; distinct elements of $\mu_4$ differ by valuation at most $2$. Correct.
- The slip: Prop 3.4 writes $h(J,g)=v(\sum\gamma_i\sigma_i)$, from "$h$ depends only on $g\bmod\varpi^h$". Only $\ge h$ survives reduction. Example, repeatable by hand: $n=1$, $s_1=(1,1)$, $s_2=(1,-1)$, $g=(1,i)$: $u=(1+i,1-i)$, $h=1$. Lemma 3.3(2) at $x=0$ gives $\zeta=-1$, $\sigma=(0,2)$, $v(\sigma)=2$. Repair: replace the equality by $h\le v(\sum\gamma_i\sigma_i)$ throughout, including "$h=\min_iv(\sigma_i)$" in Cor 3.5(1).
- Item 3: with $h\le v(\sigma_1)$, a nonzero entry of modulus at most $\mu^\ast$ gives the bound. Exact 2-cover: components have disjoint supports (every covered point is a 2-point), each $\sigma_i\ne0$, and units force each $\sigma_i\equiv0$ mod $\varpi^h$, so $h\le2$. $|J|\le3$: parity excludes triple points, reducing to the exact 2-cover.
- Item 4: $\sigma_i$ independent, entries of modulus at most $\mu^\ast$; adjugate gives $v(D)\ge h$ since $\gamma_1$ is a unit; Hadamard gives $|D|^2\le(c\mu^{\ast2})^c$. Correct.
- Not sealed, but wrong: the Description (and the sentence after Prop 3.7) says the quadric Hadamard towers have $c=1$ and are tight for items 3 and 4. For $d\ge2$ every point of the flat lies in all $2^d$ pieces, so $\Gamma_J$ has no edges and $c=2^d$: item 3 does not apply and item 4 gives $3d2^d$. Only $d=1$ is tight; for $d\ge2$ the tight bound is Cor 3.5(3).

## 5. Flags outside the batch

- S0391 Description and S0390-style tightness remarks: replace "$c=1$" by a citation of route Cor 3.5(3); see Notes.
- S0390, S0391 Evidence: logs `attacks/round26-towers/data/r26_02_sc_*.log` are absent (only `r26_02_quadric_chain.log` exists); the script is present. S0390's "verifies" clause for $|J|\le4$ has no log.
- S0101: sealed for $t\in L_V$, while S0380 (4) needs all $t\in V$. The route 01 proof gives it. The route's own applications of S0380 (Thm 1.4, Props 2.1, 3.2, 4.2) all have integral $t_0$, so none is affected.
- Route §6 Hand-back calls S0390 "Proved"; the card is `stated`. The card outranks.
- Route Def 3.1: "$h$ depends only on $g\bmod\varpi^h$" is false as an equality (same example as in Notes); any card quoting it should read $\ge$.
