# Referee Q17, group P09

Round 38, date 2026-10-31. Everything by hand, nothing run. Judged from the cards and `attacks/round38-prove/P09-note.md`.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4400 | Correct | yes | Parity at each point, then S3720 with $d=3$ on 2-cells and on 3-cells of step at least 3; not (b) covers $\lvert T\rvert\ge4$. $M=1$ vacuous; $E=3$ and zero target checked. |
| S4401 | Correct | yes | Supports and coefficients do not depend on $z\in\mathcal S$; S1680(2) gives stabilizer slices with unit entries; S4400 at each $z$; independence kills (c$_0$); (a) has no $z$ in it. |
| S4402 | Correct | yes | Coordinates, depth, the five rerouted pieces and $S_1=S_0$ recomputed level by level for all $L\ge3$; the explicit $\tilde s_l$ sum to $c\otimes\delta_0$. |
| S4403 | Correct | yes | Local forms, equal valuations, rule (R), the $e=2$ dichotomy and both block counts rechecked, with $L=1$, $L=2$, $\gamma=0$. Cases $d=0$, $d+\delta\ge3$, $d=\delta=1$ are exhaustive. |
| S4404 | Correct | yes | Slice 0, slice 1 and $\frac12(c\pm b_1)$ recomputed on every atom; values are $0/1$ and match the sealed $\tilde t$; valuations give depth $8$ by S1541(1). |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3536 | refuted by the $L=5$ chain, S4402 | yes, on the readings in the notes | All sealed hypotheses met, all three conclusions fail, with lift as in S2280 and S1680 and $d_{\mathrm{overlap}}$ a codimension. Route 14's $\chi(\tilde t)=M$ is not sealed; with it the statement stays open. |

## Notes

**Cited cards.** S2342(1), S3720, S1680, S1541, S0921, S1320, S1542, S4291, S4292, S4294 are refereed and say what is used. S0562 is a definition. New cards taken as given: S4400 (in S4401), S4402 (in S4404), both Correct here. No `uses` corrections.

**S4400.** $\varpi^Ec_l$ is a unit on $H$ and lies in $\varpi R$ off $H$, so (P) holds. If $|T|=3$ meets $\mathcal C$ then exactly two pieces lie in $H$, linked, so in $\mathcal C$; not (a) gives $e_{l_3}\le E-3$. Sums $u_1\zeta+u_2$ have valuation $1$, $2$ or are $0$, so valuation at least $3$ means $0$. $E=3$: third term integral, $\varpi^{-(E-3)}R=R$. $M=1$: $E\ge3$ is impossible. Singleton component: $|T|\ge4$ and (b) holds. Test $s_1=s_2$, $c_1=-c_2=\varpi^{-3}$: (c).

**S4401.** The last clause: with no cell of size at least $4$ meeting $\mathcal C$, (b$_0$) is empty and (c$_0$) false, so S4400 at $z=0$ gives (a). $d_0=0$ is always allowed. $k=0$ is trivial. For chains $\mathcal C=\{u^0,u'^0\}$ at $z=0$ has (a) through $B^0_a$, as the Description says.

**Example P** (cited by S4400, S4401). Rechecked entry by entry: independence, $c=(-1)^{uv}\mathbf 1_{A^+}$, slices quadratic on $A_i\times\mathbb F_2$, $b_1=\mathbf 1_{A^+}$, $\tilde t=\mathbf 1_{A^+}\delta_{y=uv}$ through $(1,-1)$, depth $4$, unit $-1$, $d_l=\frac14$. At $z=1$ for $\mathcal C=\{r_1^+,r_1^-\}$: no 3-cells, the 8-cell sum is $0$, (c$_1$) holds. So (c) really occurs.

**S4402.** $Eu'^1$, $EB^1$, $Eu'^2$ land on levels $0$, $0$ and $3$, $3$. Level $0$ of $S_1$: $\xi_1(-(-1)^{x_3}+2\cdot\mathbf 1_{x_3=0})=\xi_1$. Level $3$: $-2\xi_2\mathbf 1_{T^3}=\xi_3\mathbf 1_{T^3}$. Levels $1,2$ of $S_0$ vanish. Direct check of the decomposition: at $y=1$ the sum is $\frac12(S_0-S_1)=0$; at $y=0$ it is $c$. At $L=3$ this is Example K of `attacks/round36-referee/referee-N72.md` ($x_{u^0}=\frac7{16}$). Levels above $3$ are untouched, and $E$ only acts on levels $1,2$, so even $L$ cause no trouble. The slices belong to a decomposition: the same $\tilde t$ also has the trivial one $r_l\otimes\delta_0$, where (S) holds. S3536 quantifies over decompositions, so the use is valid.

**S4403.** $v(\sigma_l)=d$ from $|\sigma_l|^2=2^d$, S1320(1). Off $F(x)$ all terms vanish by S4292 and S4294, which rule (R) needs at $\kappa=0$. Rule (R): $\sigma_lr_l(x)=\kappa^{-1}c(x)$. $e\ge\delta+d$ everywhere, with equality only at $j\ge L-1$. Case $d=\delta=1$: $e=2$ exactly on $H^{L-1}_a\times(L-1)$ ($F^0_a\times0$ at $L=1$) and on $T^L_a\times L$. Non-constant $\theta$: the two normalised values differ by a unit, so one is $0$. Leaf list under $v(h+n)=1$ rechecked. Count $3+2(L-2)+4+2$; $L=1$: $3+2$. Test: `succ-14` Section 8 lift, $\varphi=(1,i)$, $\sigma_l=\varpi$, (S) holds, $d=\delta=1$. Consistent. $k=0$: $d=0$, S1542.

**S4404.** Level $1$ of $c$: $-\frac14+\frac14=0$. Level $2$: $2$ on $H^2_a$, $0$ on $N^2_a$. Level $3$: $1$ on $H^3_a$, $2$ on $N^3_a$. Level $0$: $1$ throughout. $b_1$: $1$ on level $0$, $-1$ on $H^3_a$, else $0$. $b_1\equiv c$ mod $2$. Count $\chi(c)\le1+2+4=7$.

**S3536, the example.** $L=5$, $m=13$, $M=22$, $E_{\max}=12>2\log_222+2=10.92$. ($L=4$ fails: $10<10.34$, so $5$ is minimal in this family.) S2200 checked clause by clause: blocks disjoint, footprints disjoint, $S_b$ flats, basis shape, $M=2\cdot11$. With $A_p=S_b$ the atoms are as the note says; with $A_p$ the block, $N_p=A_p$. $\gamma=1\notin B_1(0)=\{0\}$. $U_{B^0_a}=\{0\}\ne U_0=\mathbb F_2$, $\mathrm{supp}\,s'_{B^0_a}(\cdot,1)=\emptyset$, and $\tilde s_{u'^1_a}$ has support on level $0$, outside its cylinder.

**S3536, readings.** The verdict depends on these; the History should name them.

1. Rank. Route 14 lines 201-202 assume $\chi(c)=M$ and define a lift with $\chi(\tilde t)=M$. Neither is in the sealed text. The card's `uses` define a lift through S2280 and S1680, which give only $\chi(\tilde t)\le M$. Here $\chi(\tilde t)\le4$. S3729 fell to the same kind of example. The rank-restricted statement is not touched.
2. $d_{\mathrm{overlap}}$ has no definition in the card or its `uses`. Its source is $d_{\mathrm{child}}$ in Theorem 2.6(1), next to "codimension-1 child overlaps", and Theorem 2.2 pairs $m\ge4$ with a "codimension-1 overlap". So it is a codimension, and $8\ge3+2$.
3. Not addressed by the prover: read "the protrusion condition of S3531" as sealed S3531 clause 2, $|(A_0+a)\cap S_V|<2^{m-3}$. The chain fails it: the level shift meets $T^1_1\sqcup T^1_2$, $2^{m-1}$ points. I reject this reading. The sealed S3536 writes its condition as the parenthesis, route 14 calls the chain's $Q_0$ a codimension-1 overlap, and the card's History of 2026-10-30 calls S3729 the two-strand case. Under this reading no two-strand chain is in scope and the example says nothing.
4. Distinct level cosets. The chain as given fails it: both strands share each level. The CNOT fixes this for blocks, since $T^j_a\subseteq\{x_0=a-1\}$; it is Clifford, so $e^{\min}$, $V$ and the lift carry over. Bridges straddle two levels in any bridge forest, so the phrase can only mean blocks.

## Flags

- S4404 Description: "which never happens under (S) by S4403" is too strong. At $d=\delta=1$, S4403 leaves the level $L-1$ block free (two states). True for $\delta=2$. Not sealed.
- S4402 and S4404 Statements say "a lift" where the slices belong to one decomposition, given only in the note; see the S4402 note.
- Sealed S3531 clause 2 (cardinality small) is not route 14's Theorem 2.2 ($m\ge3(|T_0|-1)+r$, complement large). S3531 is already refuted.
- `attacks/round38-prove/P09-note.md` lines 136-138 hold a stray second heading "S2283 (pending)".
