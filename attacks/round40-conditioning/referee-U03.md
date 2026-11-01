# Referee U03: batch of line M02 (S4550 to S4553)

Round 40, 2026-10-31. Proof note: `attacks/round40-conditioning/M02-note.md`, Sections 0 to 4. Every step below was redone by hand from the Statement and the note. I did not write these proofs.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4550 | Correct | yes | Induction on $n$ checked in all three letter cases; $\tau$ identities, convex split and $F_\phi^2\ge0.62\ge\frac12$ recomputed; equality for one-qubit generators; $T$ gives $\cos^2(\pi/8)$. |
| S4551 | Correct | yes | $A$, its conjugation table and $\alpha_1,\alpha_2$ recomputed. $E(P_H)\preceq2^{-a}R$ valid. Fidelity and both extent bounds hold, with equality at $Z_1Z_2$. Edge cases $a=0$, $n=1$, $2|J|>n$ pass. |
| S4552 | Correct | yes | (3.1) to (3.6), the update, block disjointness and $\sum_{j\le\lfloor J\rfloor}(J-j)\ge J^2/2$ all check. S2300(2) is cited exactly. Only S4550 enters beyond clustering. The robust consequence follows. |
| S4553 | Correct | yes | Contraction with a stabilizer $b$ in the $-1$ eigenspace of $g$ on its support kills the $q$ terms and leaves $T^{\otimes(n-w)}$ with nonzero scalar. Tight at $g=Z_n$ on $|0\rangle,|1\rangle$ splitting. |

## `uses` corrections

None. S4550 uses S0001 for $T$. S4551 uses S2300 only for $\xi=\Lambda_S^2$ and S0040 for $F_S$. S4552 uses S0040 for $\chi_\delta$, S2300(2) for merging, S4550 for (3.4). S4553 uses S2300 for the orthonormal stabilizer basis of a code. S4391 is correctly only `related` on S4552, since it enters the comparison and not the proof.

## Notes

**S4550.** Case 2: $\tau=\frac12P_0(I+r_\sigma k')$ and $\frac{1+r}{2}P_0\frac{I+k'}2+\frac{1-r}2P_0\frac{I-k'}2$ agree. $-I\in H_\pm$ iff $\pm k'\in-H_0'$, the excluded subcase. Case 3: the $k'_\sigma$ anticommute, $B^2=\sum r_\sigma^2=1$ uses purity, and $\frac{I+B}2$ commutes with $P_0$. $F_\phi\ge\frac12(1+3^{-1/2})=0.7887$, so $F_\phi^2\ge0.622$. For $T$: $r=(2^{-1/2},2^{-1/2},0)$, $F_\phi=\frac{2+\sqrt2}4=\cos^2(\pi/8)$. Attacks that failed, all at $T$: $\langle XX\rangle$ mass $0.75\le F$; $\langle XX,YY\rangle$ mass $\frac12\le F^2=0.7286$; $\langle XXI,IXX\rangle$ mass $0.625\le F^2$.

**S4551.** $AXA=Y$, $AYA=X$, $AZA=-Z$ recomputed from $A=(X+Y)/\sqrt2$, and $A(1,\omega)^T=(1,\omega)^T$. Lemma 2.2: injectivity needs $-I\notin A$, which holds; the dimension count is right. In (2), $H_{\bar J}$ has rank at least $\mathrm{rk}H-2|J|$ and $E(P_H)=RE(P_H)R\preceq2^{-a}R$ is valid because $R$ acts on $\bar J$ only. (3): $s'$ in the code has full group $L\supseteq A$. (4): $|\alpha_1|=|\alpha_2|=\sqrt2\sin(\pi/8)$ and $2\sqrt2\sin(\pi/8)\cos(\pi/8)=1$. Equality at $Z_1Z_2$: $w/\|w\|=2^{-1/2}(|00\rangle+i|11\rangle)\otimes T^{\otimes(n-2)}$ up to phase, so $\Xi\le F^{-(n-2)}$. Attacks that failed: $H=\langle Z_1Z_2,X_1Y_2,X_3\rangle$, mass $\frac12F$, bound tight; $H=\langle ZXY,XYI,IIY\rangle$, $J=\{1\}$, mass $0.320\le\frac12F=0.427$; $n=1$, $A=\langle Z\rangle$: $F\le1\le F^{-1}$; $a=0$, $J=\emptyset$ returns $\Xi(v)=F^{-n}$.

**S4552.** Redone in order. (3.1): $F^{n-\kappa_j}=2^{-\beta n+J-j}=\pi2^{-j-2}(2t)^{-2}$. (3.3) survives a merge: $\log_2d_{ab}\le2L(|I_a|+|I_b|-1)$. $A_j$ lies in every canonical group of a code inside $\mathcal A_j$, so merged codes stay in $\mathcal A_j$ and $P_av_j=P_av$. Terminal run: $\pi_j\ge\frac12\sum x_a^2$ needs at most $t$ clusters, true; a single cluster is covered. Choice of $g$: Cauchy-Schwarz with $B_g=0$ terms set to $0$ is valid, and $g\in H\setminus A_j$ follows. Update: $\mathrm{rk}A_{j+1}=j+1$, $V_{j+1}=QV_j$, $\langle v_{j+1},Qw_j\rangle=C_g$. Index logic: if $t\le\lfloor J\rfloor$ the steps $j<t$ all run and $j=t$ gives $\pi_t>0$ with an empty list. With $m=\lfloor J\rfloor$, $\theta=J-m$: $\sum_{j\le m}(J-j)-\frac{J^2}2=\frac m2+\theta-\frac{\theta^2}2\ge0$. Consequence: $tL\le n^2$ forces $L=O(\log n)$ and $J=\beta n-O_\delta(\log n)$. Numbers: $\beta=0.228447$, $1/\beta=4.378$. At $n=1000$, $\pi=1$: $t=1890$ gives $L=11.884$, $J=202.68$, $J^2/(8\beta L)=1891.3$, so $t\ge1891$; the card's $t\ge1890$ is true. S4391 comparison: $tL\ge6524$, $t\approx633$. Independent check: $J\ge0$ means $\pi\ge16t^2F^n$, while S2301(2) gives $\pi\le(2^t-1)F^n$, so the hypothesis forces $t\ge11$; tests at $t=1,2$ and product codes are silent as the note says. I recomputed list capture for $\{u_\sigma\}_{\sigma\in C}$ with $C$ linear: $\pi=|C|F^n/\sum_{\sigma\in C}2^{-|\sigma|/2}\le|C|F^n$, far from the region $J\ge0$. No known list reaches it, so no example tests the theorem; the proof is what stands.

**S4553.** $g=g_W\otimes I$ with $W$ the support. $|\langle g_W\rangle|\le2^{-w/2}<1$ gives $Q_gT^{\otimes W}\ne0$, also for sign $-$. The $-1$ eigenspace is a stabilizer code as $g_W\ne\pm I$. $\langle b|_Wg_W=-\langle b|_W$ kills the fixed terms. Partial contraction with a stabilizer state gives $0$ or a multiple of a stabilizer state. $q=t$ cannot occur: then $gv=v$, against $\langle g\rangle<1$. No minimality is used. Tight: $T^{\otimes n}=|0\rangle T^{\otimes(n-1)}+\omega|1\rangle T^{\otimes(n-1)}$ with $g=Z_n$ gives equality. Corollaries recomputed: $S0011$: $6\le6-q$, $q=0$; $S0010$: $4\le6-q$, $q\le2$; $S0005$: $2\le3-q$, $q\le1$.

## Flags outside the batch

- New card taken into account: S4550, cited by S4551 and S4552. It is Correct in this batch, so nothing is assumed unchecked.
- S4552, clause $t\ge\lfloor J\rfloor+1$: true, but weaker than S2301(2) with fidelity, which gives $t>\beta n-\log_2(1/\pi)$. The new content is the second clause.
- S4551 Description: "cost in $[1,F^{-2}]$ in geometric mean" needs $|J|=a$. The note says so, the card does not. Not sealed.
- S4553 Description points to S4554 for $tL\gtrsim n^2/(8w)$. That count is in note Section 4, while S4554 has the cap $n+\frac{n(n+1)}{4L}$. Not sealed.
- S4552 Description "$t\ge1890$" could read $1891$. Harmless.
