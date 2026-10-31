# Referee N20 (round 36, second pass, new cards)

Date 2026-10-30. Cards: S3921, S3922, S3924, S3925, S3927, S3928, S3929, S3930.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3921 | Correct | yes | Components have constant depth (S2342(2)); (a)-(c) follow from S2342(3); clause 2 follows from S2400(1) parity and 2-cell cancellation. Every step redone. |
| S3922 | Correct | yes | All S3621 hypotheses hold: $a_\#$ bound, per-piece dimension at depth $\le e_{\mathrm{cut}}+2$, equality off $E$. Case $\Lambda_k\subseteq E$ and the closure clause are one line each. |
| S3924 | Correct | yes | Subtraction of the two S3750 locks recomputed with $\overline{\eta(-i)}=i\overline{\eta(i)}$; checked on an explicit example. |
| S3925 | Correct | yes | On $\Omega^H$ the three-term sum equals $\mathbf 1_{\Lambda_k}$ and $\Omega^H\subseteq\Omega_{T,\zeta}$; S3750 gives the formula and the dichotomy is immediate. |
| S3927 | Correct | yes | Reduction mod $\varpi^3$ at scale $\varpi^{e_1}$ fixes $\zeta$; the valuation needs $e_3>e_{\mathrm{sh}}$, supplied by $T\subseteq H_{\mathrm{deep}}$. |
| S3928 | Correct | yes | Same reduction with a fourth term of valuation $>\delta_{13}$; $e_{l_3}>e_{l_4}$ and $e_{l_3}>e_{\mathrm{sh}}$ give the valuation; the "in particular" follows. |
| S3929 | Correct | yes | $d=0$ off $H_{\mathrm{top}}$ reduces $\Delta_d$ to $T$; deep case by S3750 and (b), boundary case by (a) and S3927. |
| S3930 | Correct | yes | The congruence mod $\varpi^2$ holds at $e_3=e_{\mathrm{cut}}+2$, and the parity of $\tau_{l_3}\overline{\tau_{l_1}}$ separates branches and hulls. S3923 is cited but not listed. |

No Wrong verdict and no counterexample. Every clause of all eight sealed Statements was re-derived by hand.

Independence. The Read tool returns a card whole, so History sections appeared with the first read. The batch cards' History records creation only. History lines of the used cards S2400, S2680, S3620, S3621, S3750, S3923 showed round 36 verdicts. I redid what I rely on from S2240(1), S2342(1)-(3), S2400(1), S3750 and S3923 by hand; S3620, S3621 I used as stated, checking their hypotheses. No referee file and no author report was opened.

## Clauses that stand

Not applicable: all eight cards are Correct.

## `uses` corrections

Nothing below changes a verdict. S3930 is the only card with a citation missing from `uses`.

| id | invoked, not listed | listed, never invoked |
|---|---|---|
| S3921 | none | S2240: reached only through S2342, S2400, S3920 |
| S3922 | none | S3921: the proof takes $d$ as given; existence is a remark in the Description |
| S3924 | none | none |
| S3925 | none | S2240: setting only, already carried by S3750 |
| S3927 | none | S2342: normalization is a sealed hypothesis, and $v(1+\zeta)$ is computed directly |
| S3928 | none | S2342: as for S3927 |
| S3929 | none | none |
| S3930 | S3923: "as in S3923". No cycle if added. Or inline $w_+=1+\varpi^2(r_1+ir_2)$, $w_-=-i+\varpi^2(r_1-ir_2)$ | S2342: normalization comes through the setting of S3920 |

## Notes

**S3921.** Clause 1: an edge at a piece of depth $\ge e_{\mathrm{cut}}+3$ has equal depths, since otherwise the unique deepest term gives valuation $<-e_{\mathrm{cut}}$ against S2240(1). So a component meeting $H_{\mathrm{top}}$ lies in it, and every $l\in H_{\mathrm{top}}$ is in exactly one component, so $d$ is defined on all of $H$. Condition (b) is S2342(3), including singletons ($\tilde c_{l_0}=0$). For (c), $J(x)=\{l,l'\}$ off $U$ is an edge of $G_2$. Clause 2: $\Delta_d(x)\ne0$ gives $J\cap H_{\mathrm{top}}\ne\emptyset$, and S2400(1) at $T=J$ gives at least two deepest pieces, all in $H_{\mathrm{top}}$. If $|J|=2$, S2342(2) and (c) give $\Delta_d(x)=0$. Degenerate case $H_{\mathrm{top}}=\emptyset$ is trivial.

**S3922.** Hypotheses of S3621 with $a=a_\#$, $E=U\cup\mathcal E(d)$, $P=\Lambda_k\setminus E$: $a_\#\ge\min(k,\lceil\log_2|P|\rceil)$ as $|P|\le\binom nk$. $e_\alpha=\max(0,-v(\tilde c_l))\le e_{\mathrm{cut}}+2$ on all of $H$, so $\dim A_l\ge T_*+1\ge a_\#+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil\ge a_\#+\lceil\frac k2(e_\alpha+3)\rceil$. A root piece has $\tilde c_l=0$, allowed by S3620 (or drop it). Off $E$, $\widetilde G=\mathbf 1_{\Lambda_k}$ exactly. The closure clause is not spelled out in the note: S3621(1) gives $P\subseteq\mathrm{cl}_k(E)$ and $E\subseteq\mathrm{cl}_k(E)$; if $P=\emptyset$ it is trivial. The count uses $h_{\Lambda_k}(k)=\binom nk$, subadditivity, $h_{A}(k)=D_k(\dim A)$, and monotonicity of $D_k$.

**S3924.** $(c_{l_1}+ic_{l_2})-i(c_{l_1}-ic_{l_2})=(1-i)(c_{l_1}-c_{l_2})$ and $-(1-i)=i\varpi$, so the sealed sign is right. Test: $e_{\mathrm{sh}}=0$, $e=(4,4,3)$, $r_1=0$, $r_2=1$, so $\epsilon=1$, $\eta(i)=1$, $\eta(-i)=-i$. Take $c_{l_3}=-(c_{l_1}+ic_{l_2})=\varpi^{-3}$ and $c_{l_3'}=-\overline{\eta(-i)}(c_{l_1}-ic_{l_2})=-\varpi^{-3}(1+2i)$, both normalized. Then $c_{l_3}-c_{l_3'}=-i$ and $i\overline{\eta(i)}\varpi(c_{l_1}-c_{l_2})=-i$. In the "in particular", $i\overline{\eta(i)}$ is a unit.

**S3925.** $\{l\in H:x\in A_l\}=T\subseteq H_{\mathrm{deep}}$ gives $J(x)=T$, so $\Omega^H\subseteq\Omega_{T,\zeta}$, and $e_{l_3}\ge3$ is the hypothesis of S3750 at $e_{\mathrm{sh}}=0$. Off $U$ the decomposition gives the sum directly. If $\tilde c\ne0$, the value is non-zero, hence $1$, at every point of the non-empty set $\Omega^H$. Test of the in-layer alternative: $c=(\varpi^{-6},\varpi^{-6}(1+\varpi^3-\varpi^6),\varpi^{-3})$, $\zeta=-1$ gives $\eta=1$, $\tilde c=1$.

**S3927.** After scaling, the residual is in $\varpi^{e_1-e_{\mathrm{sh}}}R\subseteq\varpi^3R$, using $e_1\ge e_{\mathrm{sh}}+3$. With $w=\tau_{l_3}\overline{\tau_{l_1}}$, $1+\zeta+\varpi^\delta w\equiv0$ and $v(1+\zeta)=\infty,2,1,1$ for $\zeta=-1,1,i,-i$ fix $\zeta$ at each gap. $v(t)\ge-e_{\mathrm{sh}}>-e_3$ because $T\subseteq H_{\mathrm{deep}}$. Notation: S2240 defines $C_T^{\mathrm{deep}}$ for singletons only; S3750 states the general form, which is the intended one (same for $C_Q^{\mathrm{deep}}$ in S3928).

**S3928.** The extra term is $y=\varpi^{\delta_{13}+e_{l_3}-e_{l_4}}w_4$ with $e_{l_3}-e_{l_4}\ge1$, so Lemma 3.1 of the note applies; I checked that lemma at $g=1,2,\ge3$. $v(t)$, $v(c_{l_4}\tau_{l_4})>-e_{l_3}$ since $e_{l_3}>e_{l_4}\ge e_{\mathrm{sh}}+1$. "In particular": $\delta_{13}\ge3$ gives $\zeta=-1$ and $v(c_{l_1}-c_{l_2})=-e_{l_3}<-e_{\mathrm{sh}}$, against the hypothesis.

**S3929.** Shallow pieces of $H$ may be active on $\Omega_{T,\zeta}$, but $d=0$ there, so $\Delta_d=\sum_jd_{l_j}\tau_{l_j}$. Deep case: all three pieces lie in $H_{\mathrm{top}}$, $\gamma=\tilde c-(\bar\eta(\tilde c_{l_1}+\zeta\tilde c_{l_2})+\tilde c_{l_3})$ with $\tilde c$ of S3750. Boundary case: S3927 applies since $e_{l_1}\ge e_{\mathrm{cut}}+3$ and $l_3\in H_{\mathrm{deep}}$, and gives depth $e_{l_3}\le e_{\mathrm{cut}}+2$.

**S3930.** S3927 forces $\delta=1$. $e_3\ge e_{\mathrm{cut}}+2$ gives the mod $\varpi^2$ reduction; $l_3$ is normalized by the setting. Mod $\varpi^2$, $\pm1\mapsto1$ and $\pm i\mapsto i$, so $\tau_{l_3}\overline{\tau_{l_1}}$ lies in $\{\pm1\}$ on $\Omega_{T,i}$ and in $\{\pm i\}$ on $\Omega_{T,-i}$. Boundary test: $e_{\mathrm{cut}}=0$, $c=(\varpi^{-3},\varpi^{-3},\varpi^{-2})$ reads $\tau_{l_1}+\tau_{l_3}\in\varpi^2R$ for $\zeta=i$ and $-i\tau_{l_1}+\tau_{l_3}\in\varpi^2R$ for $\zeta=-i$. Swapping $l_1,l_2$ swaps $i,-i$ and flips the form, consistently. An affine form constant on a set is constant on its $\mathbb F_2$-affine hull.

## Flags outside the batch

- Route 40 line 35 (summary) has $\varpi^{e_3}(c_{l_1}+\zeta_bc_{l_2})\equiv-\overline{\eta_b}$; its own (2.3) and S3750 have $-\eta_b$. They differ at $\eta=\pm i$. No card uses the summary form.
