# Referee report: S42041 (SA_T for spans that fill $\xi^D$ of their code)

Referee: independent agent, 2026-12-02. Proof checked: `attacks/auto-S41673-three-dim-spans/01-three-dim.md`, Corollary C1, resting on Lemma C (= [[S42040]], whose Statement is taken as given; it is refereed separately). Definitions: [[S0040]] ($\mathrm{cap}_W(\psi)=\|P_W\psi\|^2$), [[S0001]] (stabilizer states and groups).

## What was checked

1. **$C(G_0)$ is a stabilizer code containing $W$.** $G_0=\bigcap_iG(s_i)$ is a subgroup of the signed abelian group $G(s_1)$, so it is signed abelian and does not contain $-I$; its code $C(G_0)$ has dimension $2^{n-\mathrm{rank}\,G_0}=2^D$, $0\le D\le n$. Every $g\in G_0$ lies in $G(s_i)$, so $gs_i=s_i$; hence each $s_i\in C(G_0)$ and $W\subseteq C(G_0)$.

2. **Smallest code (claimed in the Description and in C1, not needed for the Statement).** Let $C(H)$ be any stabilizer code with $W\subseteq C(H)$. Each $h\in H$ fixes each $s_i$. A signed Pauli $h$ with $hs=s$ lies in $G(s)$: if some $k\in G(s)$ anticommuted with $h$, then $s=hks=-khs=-s$; so $h$ commutes with $G(s)$, hence $\pm h\in G(s)$ by maximality, and the sign is $+$ because $-hs=-s\ne s$. So $H\subseteq G_0$ and $C(H)\supseteq C(G_0)$. Thus $C(G_0)$ is contained in every stabilizer code containing $W$; in particular it depends only on $W$, not on the spanning set. Correct.

3. **Monotonicity and the bound.** $W\subseteq C$ gives $P_W\preceq P_C$, so $\mathrm{cap}_W(T^{\otimes n})=\|P_WT^{\otimes n}\|^2\le\|P_CT^{\otimes n}\|^2\le F^{n-D}$ by [[S42040]], and $F^{n-D}=\xi^DF^n$ with $\xi=1/F$. Correct.

4. **"In particular" clause.** If $\dim W\ge\xi^D$ then $\xi^DF^n\le F^n\dim W$. Correct, immediate.

5. **Arithmetic quoted in C1 and the card's Description.** Exactly, $\xi=4-2\sqrt2$, $\xi^3=160-112\sqrt2$, $\xi^6=50688-35840\sqrt2$. Then $\xi^6<3\iff50685<35840\sqrt2\iff50685^2=2568969225<2569011200=2\cdot35840^2$, true. Numerically $\xi^6\approx2.5859$ (so $\xi^6<2.59$ holds) and $\xi^7\approx3.0296>3$. $\log_2\xi\approx0.22845$, matching $2^{0.2284D}$.

## Gaps or errors

None in the Statement or its proof. Minor numerical slips outside the Statement (they do not affect any inequality used):

- C1 and the card's Description write $D\le\log_\xi\dim W\approx4.42\log_2\dim W$. The constant is $1/\log_2\xi\approx4.377$, so it should read $\approx4.38\log_2\dim W$ (and the "Does not move" paragraph's $D\le4.42\log_2\dim W$ likewise).
- C1 gives $\xi^6=2.584$ and $\xi^7=3.027$; the values are $2.5859$ and $3.0296$. The conclusions $\xi^6<3<\xi^7$ stand.

The coordinator may fix these in the Description (not the Statement).

Verdict: Correct
