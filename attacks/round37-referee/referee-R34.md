# Referee R34 (round 37): S4194, S4195

Date 2026-10-31. Method: `attacks/round36-referee/00-brief.md`. Bash was not used. Each card was read only up to `## History`. `referee-N39.md` and `referee-N40.md` were opened only as the cards' own proof pointers, after my own derivation. The predecessors S0130 and S1621 were also read only up to `## History`.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4194 | Correct | yes | Cell values, the hyperplane repair, the pair-span classification via S4181, and clause 2 by dimension count were all re-derived; the corrected support-$A$ clauses hold. |
| S4195 | Correct | yes | All consequences of S1620 at $e=2$ and general $e$ rechecked; $T_e=a_N+e+2$ at $k=2$; the $T$ bound holds for every $m\ge1$, including $k<2$; the fixed-layer clause holds. |

## 2. Clauses that stand

Not needed: both cards are Correct.

## 3. `uses` corrections

- **S4194:** nothing is missing. S0122 is redundant: S4181(iii),(iv) give both directions of the pair criterion without it. It is refereed, so leaving it costs nothing.
- **S4195:** add S0041, which the sealed text needs for $\Lambda_k$, $N$ and $D_2$. It is a definition card, already reached through S1620, so status does not change. $a_N$ is defined in S1620, which is listed. Nothing to remove.

## 4. Notes

**S4194.** With $v_{\epsilon\eta}=c_1+(-1)^\epsilon c_2+(-1)^\eta c_3$: $4c_2=v_{00}+v_{01}-v_{10}-v_{11}$, $4c_3=v_{00}-v_{01}+v_{10}-v_{11}$, $2c_1=v_{00}+v_{11}=v_{01}+v_{10}$.
Support $A$: values $r(1,\beta,\gamma,\alpha)$ in $r\mu_4$ with $1+\alpha=\beta+\gamma$. $\alpha=-1$ gives $c_1=0$; $\alpha=1$ gives $c_2=c_3=0$; $\alpha=\pm i$ gives $\{\beta,\gamma\}=\{1,\alpha\}$, hence $c_3=0$ or $c_2=0$.
Proper support: two zero cells force some $c_j=0$, so a full ray has exactly one zero cell $C$ and $F=A\setminus C$. If $\mathrm{codim}_AF\ge2$, then $q_2+\epsilon$, $q_3+\eta$ have degree $\le2$ and are supported on $F$, so each is $0$ or $\mathbf 1_F$, leaving at most 2 cells. So $C=\{\ell=1\}$ and $q_2+\epsilon=(1+\ell)g$, $\deg g\le1$; by S4181(iii),(iv) the pair $(s_1,s_2)$ is non-rigid.
Third sentence: on a pair span, $ab\ne0$ and support $A$ give ratio $\pm i$, so the ray is a real phase times $i^{\pm q}$. Its square is $(-1)^q$ up to sign, and a Clifford phase has square $(-1)^{\mathrm{affine}}$, so $q$ is affine. S4181(iii) also gives this directly.
Clause 2: independence gives at least 3 cells, an empty cell at most 3, so $V$ is the 3-dimensional cell-constant space and the rest is the definition of rigid.
The pair gloss matches S4181: non-affine $q$ gives rigid iff neither $q$ nor $q+1$ is a product; affine non-constant $q$ gives $L_S(V)=L_V\ne L_B$, so extra rays. Check: Description's two examples of the false S0130 clause verified; both are consistent with this statement.

**S4195.** S1620 at $e=2$ gives the display. At $k=2$: $T_e=a_N-1+\lceil e+3\rceil=a_N+e+2$, so $T_2=a_N+4$. $D_2(T)\sim T^2/2$, $T\sim2\log_2n$ give $\Theta(n^2/\log^2n)$. S0624 at $k=3$: $e\le n^{1/3-\delta}$ for $\delta<1/3$, large $n$.
$T$ bound: $n=\lfloor m/4\rfloor+1$ satisfies $m/4<n\le m$ for $m\ge1$, and $4n-4\le m$. With $L=\log_2n+\frac{e+5}2\ge\frac52$, $k=\lfloor n/(4L)\rfloor$: if $k\ge2$, then $kL\le n/4$ gives $(n-k+1)/(kL)\ge4-1/L\ge3$, so $\chi(T^{\otimes m})\ge\chi(D^n_k)\ge3^k\ge3^{m/(16L_m)-1}$ by S0302 and one-qubit projection. If $k<2$, $m/(16L_m)\le n/(4L)<2$, so the right side is below $1\le\chi$.
Sample: $m=316$, $n=80$, $k=2$ gives ratio about $4.02$.
Fixed layer: S1620 at that $k$, then $n>m/4$; $k$ constant gives $(m/4)^{k-\epsilon}$, exponent $k-\epsilon'$ for any $\epsilon'>\epsilon$.
$e^{\min}$ is an integer, so $e$ may be read as an integer in $D_2(a_N+e+2)$. S1620's clean form needs no integrality: $\lceil y\rceil<y+1$ and $a_N-1\le k\log_2n-1$ suffice.
S0023 is concluded in its exact form, as in S0623; the approximate variant in its text is not claimed.

## 5. Flags outside the batch

- No new flags. The route-text flags in `referee-N39.md` (route 02 Thm 2.5(2), Reading, Hand-back item 3) and `referee-N40.md` (route 01 Cor 1.3, $k=2$) still apply to those files; neither affects the sealed S4194 or S4195.
