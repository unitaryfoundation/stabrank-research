# Referee batch N59 (S0180-S0185)

Date 2026-10-30. Proof pointer for all six: `attacks/round25-exchange/05-small-rank-ground-truth.md` ("the route"). Also read: `attacks/round3-W/01-restriction-linear.md` (Lemma B, for S0185(iv)), `attacks/round25-exchange/06-projections.md` Lemma 1.1, cards S0100, S0041, S4181, S0030, S0031, S0201, S0122. Verdicts written before any History or earlier referee file was opened; the card Descriptions and Evidence, read as part of each card, do carry round 29 referee notes. All checks by hand.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0180 | Minor | yes | Step "sum of two $\mu_4$ elements" is false for units like $(3+4i)/5$; repaired by $\zeta_3\notin\mathbb Q(i)$. All clauses re-derived. Needs S0100's $\mathbb Q(i)$ setting, which "units" and $v_\varpi$ presuppose. |
| S0181 | Correct | yes | Every clause follows from S0180 by taking depths over all rank-2 decompositions; the size bound gives the criterion; the converse is the explicit same-flat pair. |
| S0182 | Correct | yes | $\chi=2$, the $n=7$ flat bound $m(S_7)\le2$, the count for $n\ge8$ and the four explicit decompositions for $n=3,\dots,6$ all re-checked by hand. |
| S0183 | Wrong | no | Depth bounds hold, but the sealed exchange list fails: an explicit 4-qubit $V$ has presented depth 4 and exactly five rays, with no Pauli pair, no $\{\tau s,\bar\tau s\}$ pair and no half of any kind. |
| S0184 | Correct | yes | No-private-point argument and flat-union lemma re-derived; case split exhaustive and exclusive; the triangle's cosets share one direction. |
| S0185 | Minor | yes | Four slips repaired: $n=3$ in (i), "units" for "integral" in (iv), range of (iv), "$\ge16$ points" at $n=5$. Lemma B chain and (v) size counts re-derived. |

## 2. Clauses that stand

**S0183.** These all stand, with proof:
- for $\dim V\le3$, every integral $t\in V$ has $e^{\min}(V,t)\le2$;
- $a_{\max}(V)\le2$;
- $e^{\min}(t)\le2$ for integral $t$ with $\chi(t)\le3$;
- presented depth can be $4$ (the route's Example 2.2);
- presented depth is reduced to $\le2$ inside $V$ by a change of basis inside the span of a pair of $B$.

Only the sealed enumeration of the exchanges fails. The correct list is the card's Description: (i) halves, (ii) real phases, (iii) one member replaced by another ray of the pair's span, which is a twisted half (overlap $\frac12$ or $2^{-1/2}$) or a quarter. I re-derived that list and it is complete. A one-phrase successor suffices: replace "a piece and a twisted half" by "a piece and the third ray of the pair's span (a twisted half or a quarter)", and "overlap-1/2" by "overlap $\frac12$ or $2^{-1/2}$".

## 3. `uses` corrections

- S0180, S0181, S0182, S0183, S0184: none. The route's citations of S0205, S0122 and S0110 are context only or are covered by S4181, which S0183 lists.
- S0185: add S0201. Part (iv) uses the factors $u_l$ of route 06 Lemma 1.1, and parts (ii)-(iv) use Cor 1.2. Lemma B lives in S0030's proof, so it is covered by S0030.

## 4. Notes

**S0180.** Route Lemma 1.1(X) says that on $C$ the sum is "a sum of two elements of $\mu_4$ (after absorbing units)". But $|c|=1$ in $\mathbb Q(i)$ allows $c=(3+4i)/5$, so the claim is false as written. Repair: $u=c_2\tau_2/(c_1\tau_1)\in\mathbb Q(i)$ with $|u|=|1+u|=1$ forces $\mathrm{Re}\,u=-\frac12$, so $u=e^{\pm2\pi i/3}\notin\mathbb Q(i)$; hence the sum is $0$ on $C$. A modulus-1 element is a unit since $c\bar c=1$ and $v(\bar c)=v(c)$. Scope: the sealed text never says $\mathbb Q(i)$, and over $\mathbb C$ the example $\mathbf 1_{A_1}+\omega\mathbf 1_{A_2}$ breaks $S=A_1\triangle A_2$. I read it in S0100's setting (`uses`), since "units" and $v_\varpi$ have no other meaning. Conventions: (N) is after relabeling; the empty set counts as a flat. Checked: (N) by the zero of $1+\tau$ at a point of $A_1\setminus S$; the flat of dimension $\max\dim A_j-1$ (complement of a hyperplane through $C$; two points are a flat, so $\max\dim\ge1$); $|S|\le2^{m+2}-2$ in all three sub-cases. Same flat: the $\pm i$ branch gives $S=\{\lambda=1\}$, a flat; the $-1$ branch gives $(-1)^{\mathbf 1_S}$ Clifford, so degree exactly 2; then $c_2=\bar\tau_1t/(-2\rho)$ has $v=-2$.

**S0181.** Depth of a rank-2 decomposition is $0$ (distinct flats) or exactly $2$ (same flat) by S0180, and $e^{\min}(t)$ is the minimum over rank-2 spans and bases, so the first two clauses follow. A rank-2 decomposition over $\mathbb C$ of $t\in\mathbb Q(i)^{2^n}$ has coefficients in $\mathbb Q(i)$, since the pieces are defined there. The criterion is the bound $|S|\le2^{m+2}-2$. Converse: $\tau_0\mathbf 1_S=\frac12\tau_0(1-(-1)^{\mathbf 1_S})\mathbf 1_{\mathrm{aff}S}$, and non-flat support gives $\chi\ge2$.

**S0182.** $\mathbf 1_{S_n}=1+e_2$ on $O_n$, and $S_n$ is non-flat for $n\ge3$, so S0181's converse gives $\chi=2$. Sizes: $|S_7|=7+21=28$, $|S_8|=8+56=64$, $|S_9|=136$, matching the character-sum formula. Isotropy: the polar form on even vectors is $d\cdot d'$, so $\dim D\le\lfloor n/2\rfloor$. $m(S_7)\le2$: through a weight-1 point there are at most $1+1+3=5<7$ nonzero directions (the family of weight-4 vectors avoiding $a$ has at most 3 members, since a fourth would have weight 3); all weight 5, complement to weight 2, at most $3<7$. For $n\ge9$: $2^{n/2-1}\ge9$. Decompositions at $n=3,\dots,6$ verified pointwise, including that $\mathbf 1_C$ has degree 2 on the $2$-flat and the $3$-flat.

**S0183.** Counterexample to the final sealed clause. On $\mathbb F_2^4\ni(x_1,x_2,y_1,y_2)$ let $F=\{x_1=x_2=1\}$, $s_1=\mathbf 1$, $s_2=(-1)^{x_1x_2}$, $s_3=(-1)^{y_1y_2}\mathbf 1_F$, $P=(1,1,1,1)$, and $t=\frac34s_1+\frac14s_2-\frac12s_3=\mathbf 1_{F^c}+\delta_P$ (off $F$: $\frac34+\frac14=1$; on $F$: $\frac12-\frac12(-1)^{y_1y_2}$). So $t$ is integral with presented depth 4. Elements of $V$ are $a\mathbf 1+b\mathbf 1_F+c\delta_P$, taking values $a$ (12 points), $a+b$ (3), $a+b+c$ (1); flat support forces size 16, 4 or 1, and a Clifford phase equal to a constant on the 12 points, or on 3 points of $F$, is real. Hence $\Sigma(V)=\{s_1,s_2,\mathbf 1_F,s_3,\delta_P\}$, of dimensions 4, 4, 2, 2, 0. No ratio of two rays on one support is affine, so there is no Pauli pair. All rays are real, so there is no $\{\tau s,\bar\tau s\}$ pair. No support is a hyperplane of another, so no half, twisted or not, exists in $V$. Every other basis in $\Sigma(V)$ contains a quarter ($\mathbf 1_F$ of $A$, or $\delta_P$ of $F$), for example $t=s_1-\frac12\mathbf 1_F-\frac12s_3$, depth 2. The example is rank-attaining: $|S|=13$ and degree 4 exclude every rank-2 shape of S0180, so $\chi(t)=3$. Attack: "twisted half" is undefined on the card, and if stretched to mean any third ray the clause survives; but the route's Thm 6.1(iii) defines it as $i^{q'}s|_{\ell=1}$, on a hyperplane, and the card's own Description says "a quarter, not a twisted half". Cause: Thm 6.1's "(b')-real are (i)" is false at codimension 2 and at codimension 1 with $q'$ non-constant. Second literal failure: $\{s,i^\ell s\}$ has overlap $2^{-1/2}$, not $\frac12$. Rest of Thm 2.1 checked: $|W|\le2$; (H); ($\Delta$) determinant $-\sigma_{13}-\sigma_{12}\sigma_{23}$; (b') forms of $\tau/\tau_0$ and of $s_2-\tau_0s_1$; (c) classes mod $2$, branches $\gamma=1,i$ and $\alpha$ unit, (T1), (T2) exchanges.

**S0184.** A point of $\bigcup_WA_j$ in only one $W$-support forces that coefficient into $R$, since the non-$W$ coefficients are integral. A flat is a union of two proper subflats only if they are complementary hyperplanes (sizes). Cases: three equal; two equal (b'); distinct with a containment (H) ($A_3\subsetneq A_1\subsetneq A_2$ is impossible); no containment ($\Delta$), with $\mathrm{dir}\,C_{12}=\mathrm{dir}\,C_{13}=\mathrm{dir}\,C_{23}$ and independence of $a+b,a+c$ mod $D$ from distinctness of the cosets. "Exactly one" is clear from the equality and containment pattern.

**S0185.** (i): a $W_4$ block needs $n\ge4$; for $n=3$ use $W_3=\frac12(1+(-1)^{e_2})\mathbf 1_{O_3}$ ($S_3=E_3$, depth 2). (ii),(iii): counting of restricted pieces against S0030, same coefficients. (iv): pass to $g_{n-1}$, kill $s_j$ with $\dim A_j\ge1$; Lemma B forces $M-1$ independent terms; the restrictions land on $\frac12g_{n-3}$, so $v(2b_lu_l)\ge-e_{\max}(W_{n-2})$; since $v(u_l)\le0$, $v(b_l)\ge-e_{\max}(W_{n-2})-2$. Two positive-dimensional pieces cover every $l$. With only one, the route says "all coefficients are units": wrong, but $b_j\in\mu_4$ and the point coefficients are integral (possibly $2$ or $1\pm i$), so depth 0 anyway. (iv) makes sense for $n\ge3$; bases $e_{\max}(W_1)=e_{\max}(W_2)=0$. (v): (b') says "$\ge16$ points", but $A=O_5$, codim 1 has only $8$; still $8>6$, so the argument holds. (T1), (T2): level-set sizes re-derived; all are even for $d\ge3$, which kills $n=5$; for $n=6$ the sets $\{0,4,6,\dots\}$ ($d=4$) and $\{0,8,12,\dots\}$ ($d=5$) kill every split, and $(6,0)$ at $d=4$ fails since a half would contain $O_6$.

## 5. Flags outside the batch

- S0181 Description and route section 6(b) say the support count applies to $D^6_3$. It does not: $|S|=20<2^{3+2}$, $m=3$. Route Prop 5.1 is a separate direct check, not carded and not refereed here.
- Route 05 Thm 2.1 and Thm 6.1 cite an overlap lemma "05 Lemma 2.1"; this file has no Lemma 2.1, and route 02 cites the same label. Dangling pointer.
- Any card quoting route Thm 6.1's three-kind list inherits the S0183 error. "twisted half" appears in no other card.
- S0180's sealed text omits $\mathbb Q(i)$. Users working over a larger field (for example with $\omega$ scalars) cannot use it.
