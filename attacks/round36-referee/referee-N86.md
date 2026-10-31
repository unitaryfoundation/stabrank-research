# Referee N86 (round 36): S1660, S1664, S1667, S1668

Proof pointer for all four: `attacks/round30-structure/03-symmetry-classes.md`. Verdicts written before any History or earlier referee file was opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1660 | Correct | yes | $P_\pi$ is an $R$-isometry permuting $\Sigma$; orbit-stabilizer on summands gives (b); the core of an index $<n$ subgroup contains $A_n$ for $n\ge5$, and $A_n$ is transitive on weight classes, giving (c). All four named cells checked. |
| S1664 | Minor | yes | Route Lemma 2.2 assumes $m\ge5$, the card seals $m\ge3$; the same proof works, since Lemma 2.1 holds at $m\ge3$ and $2^{m-1}>2$. Also the coset case of $\langle\mathbf 1\rangle$ is skipped; repaired in Notes. |
| S1667 | Correct | yes | $h\in L_S(V)$, $c=t-h\in L_{V_W}$, $\varpi^{a}c\in L_S(V_W)\subseteq L_S(V)$, then S0101, S4180, and S0620 with $D_k$ nondecreasing. No rank-attainment or independence of pieces is used. |
| S1668 | Correct | yes | $V_W\subseteq\mathcal S_Y+\mathrm{span}(W'_Y)$ by S1664(b), then S1667; S0620's second display gives $d\log_2d\ge e_*$; the asymptotics and the $\mathrm{Sym}(\Omega)$ clause re-derived with one constant $C_k$. |

## 2. Clauses that stand

No card here is below Minor, so every clause of all four stands.

## 3. `uses` corrections

- S1660: none. All five listed cards are invoked (S0371 only for the last sentence, S0004 for its states).
- S1664: none. S0373(1) is the only proved card invoked.
- S1667: `uses` is right; S4180 carries the second inequality. S0164 is vocabulary only (the remark naming $c$ the top carry) and could move to `related`. The Description still cites refuted [[S0103]]; the clause used is in S4180.
- S1668: none needed. S4180 is reached only through S1667, so its listing is redundant but harmless.

## 4. Notes

**S1660.** (a) $P_{\pi\sigma}=P_\pi P_\sigma$; $P_\pi$ preserves $R^{2^n}$, sends $\tau\mathbf 1_A$ to $(\tau\circ\pi^{-1})\mathbf 1_{\pi A}$, so it is a bijection $\Sigma(V)\to\Sigma(P_\pi V)$ and $L_{P_\pi V}=P_\pi L_V$, $L_S(P_\pi V)=P_\pi L_S(V)$. $P_\pi t=t$ carries basis expansions of $t$ to expansions with equal coefficients, so $e^{\min}$ agrees.
(b) A summand fixes $v(b_l)$ because $s_l$ has unit entries, so $G_D$ acts on $J_j$. The index of $\mathrm{Stab}_{G_D}(l)$ in $G_D$ is $\le|J_j|$ and it fixes the summand, so the bound follows by multiplying indices. Multisets change nothing.
(c) Read "every piece" as a piece of the unique rank-attaining decomposition. $\pi D$ is rank-attaining, so $G_D=S_n$ and $S_n\to\mathrm{Sym}(D)$ has image of order $\le(n-1)!$. Its kernel is nontrivial and normal, so contains $A_n$; thus $A_n$ fixes each summand, hence $s_l$. $A_n$ is transitive on $\Lambda_w$ for $n\ge3$ (the stabilizer contains a transposition). This argument needs no literature; the route cites Dixon-Mortimer 5.2A for it.
Cells: $n\ge5$ and $\chi=2,3,3,3<n$. By hand the Section 6.1 forms at $(5,2),(6,2),(7,3),(8,4)$ sum to the layer. The last sentence rests on S0371's uniqueness, which is a `uses` card.

**S1664.** (a) Supports: if the direction space contains $v\ne0,\mathbf 1$ then $v+(ij)v=e_i+e_j$ for some $i,j$, so it contains $E$. Skipped in the route: an invariant coset $\{a,a+\mathbf 1\}$ has $a\in\{0,\mathbf 1\}$, since a transposition moving $a$ gives $a+e_i+e_j\ne a+\mathbf 1$ when $m\ge3$. Full support: $\binom{w+4}2-\binom w2=4w+6$ is even. Support $E$: $G(2)=G(1)$ gives $(-1)^{c+d}=i^c$, so $c$ is even and $i^c=(-1)^d$, as the route says; $m\ge3$ is what makes $j=1$ available. Then $G(2j-1)=G(2j)=\lambda(-1)^{j(c+d)}$, which also settles $F(m)$. Support $O$: $G(1)=G(0)$ gives $c=0$. Count: $8+2+2+2+4=18$ rays, matching round 15. Ray-invariance reduces to function-invariance for $m\ge3$ (Def 2.0).
(b) The block-weight form follows from invariance as functions, the sense of the sealed text (at $|B_j|=2$ a ray-invariant singlet is not in $\mathcal S_Y$, and it is not $Y$-invariant as a function). Lines in $V_{|B_j|}$ by S0373(1) and (a). $\bigcap_j(\dots\otimes V_j\otimes\dots)=\bigotimes_jV_j$ is linear algebra. $\dim V_m=\min(m+1,6)$ checked at $m=4,5,6$.
(c) Fibres of a flat over a projection are cosets of one subspace; sizes $1,1,2,2^{m-1},2^{m-1},2^m$ separate at $m\ge3$ ($2^{m-1}\ge4$). Local: $x_\Omega=\mathbf 1$ has weight $\ge m>k$, leaving $|x_\Delta|=k$. Global: constancy on cells holds for any $\Omega$-symmetric function. $E,O$ are not defined in S1664 or S1663; the route's meaning is even and odd weight.

**S1667.** Step checked in full: $b_l\in R$ off $W$ gives $h\in L_S(V)$ (normalisation differs from $\Sigma(V)$'s representative by a unit). $c=t-h$ is integral and in $V_W$. $L_{V_W}/L_S(V_W)$ is killed by $\varpi^{a_{\max}}$ because $V_W$ is stabilizer-spanned. $\Sigma(V_W)\subseteq\Sigma(V)$. S0101 applies since $t\in L_V$. $W=\emptyset$: $t\in L_S(V)$. $\dim V_W=1$: $a_{\max}=0=1\cdot\log_21$. Test at $(5,2)$: $V=V_W=\mathrm{span}(E_+,E_-)$, $\Sigma(V)$ has two rays, $e^{\min}=a_{\max}=2=2\log_22$; sharp. Implicit: $n\ge k$, as S0620 needs.

**S1668.** First display: $\dim V_W\le d$, $x\log_2x$ increasing on $x\ge1$, $\dim V\le M$, $D_k$ nondecreasing. Second: $e_*(n,\dim V)\ge e_*(n,M)$ since $e_*$ decreases in $M$; S0620 and S1667 give $d\log_2d\ge e_*(n,M)$, so $d\ge d_*$. If $W=\emptyset$ then $e_*\le0$ and this still holds. Asymptotics: with $\beta=1-(2+\epsilon)/k\in(0,1)$, for $n\ge n_0(k,\epsilon)$ one has $e_*\ge n^\beta/k^2$; any $d<n^\beta/(C\log n)$ has $d\log_2d<e_*$ once $C\ge k^2/\ln2$. Final clause: $\sigma(Y)\le6\cdot2^c\le6n^\beta2^{-C_k}/\log_2n<d_*$ for $C_k$ large, so $W'_Y\ne\emptyset$; one constant serves both clauses, with $n_0$ depending on $\epsilon$. $N,a_N,\sigma$ are defined in S0041, S1667, S1663.

## 5. Flags outside the batch

- S0371: declared `proved`; its uniqueness clause is not formalized and its pointers are largely private. S1660's last sentence inherits exactly this. Only `writeup/series/05_exact_values.tex` is public.
- S1663: add the definitions of $E$ (even weight) and $O$ (odd weight), used by S1664(a) without definition. Non-sealed text cannot fix this in S1664, but the Description of either card can.
