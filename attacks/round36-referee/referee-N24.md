# Referee N24 (round 36, new cards)

Batch: S3900, S3901, S3902, S3904. All clauses checked by hand. No computation.

Independence. Verdicts were reached from each Statement, its proof pointer and the cards invoked. No referee file was opened, and `attacks/round35-repair/referee-R14.md` was not opened. The batch cards' History sections were visible on reading; each holds only its creation line.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3900 | Correct | yes | $r_1\equiv r_2$ mod $\varpi^\delta$ fixes $(\zeta,\eta)$ by S3923; the three phase identities and three coefficient rewrites were redone and hold. |
| S3901 | Correct | yes | $\theta=\bar\eta(1+\zeta)+\varpi^\delta$ recomputed; each nonzero case bounds $e$ through $v(c_{l_1}-c_{l_2})$. Second clause is S3900 plus S2342(3). |
| S3902 | Correct | yes | Descent telescopes by S3901 clause 2 and S2342(3); $\varpi^\delta$ only helps. Clause 2 is the closed formula for $d$ plus S3900. |
| S3904 | Correct | yes | Induction step redone: $K^{(j+1)}=\ker\theta$, $\mathrm{rank}\,\theta\le\tilde r_\ell+\sigma$, $\sigma$ cancels. Equality with S2340(2) at $m=2$. Sign kernel has index $\le2^{m-1}$. |

## Clauses that stand

Not needed: every card is Correct.

## `uses` corrections

- S3900: nothing missing. S2342 is never invoked in the proof; it backs only the remark that the hypothesis holds on components, and could move to `related`. S2240 enters only through the setting of S3750.
- S3901: nothing missing, nothing idle. S2240 is setting only.
- S3902: nothing missing. S3693 is listed but never invoked: it serves only the corollary in the Description, so it should move to `related`. That removes an unrefereed link from a proof that does not need it. S2240 is setting only.
- S3904: none.

## Notes

**S3900.** Take $\zeta:=\overline{\tau_{l_1}(x)}\tau_{l_2}(x)$, so $x\in\Omega_{T,\zeta}$ and S3750 applies. The exponent is $e_1-3-e_{\mathrm{sh}}\ge\delta$, so $r_1-r_2\in\varpi^\delta R$, and $r_1+r_2\in\varpi^\delta R$ since $2\in\varpi^2R$. I re-derived S3923 directly: at $\delta=1$, $\varpi^{e_3}(c_{l_1}+ic_{l_2})=1+\varpi^2(r_1+ir_2)$ and $\varpi^{e_3}(c_{l_1}-ic_{l_2})=-i+\varpi^2(r_1-ir_2)$; at $\delta=2$, $\varpi^{e_3}(c_{l_1}+c_{l_2})=-i+\varpi(r_1+r_2)$. So $(\zeta,\eta)=(i,-1),(-i,i),(1,i)$. Phases: $1+i-\varpi=0$, $1-i+i\varpi=0$, $2+i\varpi^2=0$. Coefficients: $\bar\eta(c_{l_1}+\zeta c_{l_2})=-\varpi c_{l_1}+$ a unit times $(c_{l_1}-c_{l_2})$, and likewise with $\varpi^2$ at $\delta=2$. The route's mod $\varpi^2$ slip at $e_1=e_{\mathrm{sh}}+4$ is real and harmless, as the Description says.

**S3901.** Components of $\widehat\Gamma_2^{\mathrm{deep}}$ have constant depth $\ge e_{\mathrm{sh}}+3$, so $e_3\ge e_{\mathrm{sh}}+3$ and S3750 applies. With $a=c_{r_{\mathcal K}}$, S2880(1) reduces the claim to $\theta a\in\varpi^{-(e_{\mathrm{sh}}+2)}R$. At $\delta=1$, both $\zeta=\pm i$ give $\theta=\varpi(1-(-1)^\epsilon)$. If $\epsilon=1$ then $r_1-r_2$ is a unit, $v(c_{l_1}-c_{l_2})=3-e$, so $e\le e_{\mathrm{sh}}+5$ and $v(\theta a)=3-e$. At $\delta=2$, $\theta=2(\bar\eta+i)$. Then $\eta=i$ gives $0$. $\eta=-i$ gives $v(\theta)=4$, $v(r_1+r_2)=1=v(r_1-r_2)$, $e\le e_{\mathrm{sh}}+6$. $\eta=\pm1$ gives $v(\theta)=3$, $r_1+r_2$ a unit, $e\le e_{\mathrm{sh}}+5$. All satisfy the bound. Clause 2: S2342(2) gives constant depth on components, (3) gives the hypothesis of S3900, and $\varpi^\delta$ preserves $\varpi^{-e_{\mathrm{sh}}}R$.

**S3902.** Depth strictly rises along $p$, so chains end. At a chain end, clause 1 is S2342(3). For a child, $d_{\mathcal K}=\varpi^\delta d_{p(\mathcal K)}$ and $c_{r_{\mathcal K}}-d_{\mathcal K}=(c_{r_{\mathcal K}}-\varpi^\delta c_{r_{p(\mathcal K)}})+\varpi^\delta(c_{r_{p(\mathcal K)}}-d_{p(\mathcal K)})$; S3901 clause 2 handles the first term. The note stops at roots; S2342(3) passes to every $l\in\mathcal K$, a one-line step. Clause 2: $T_{\mathrm{deep}}(x)=\{l_1,l_2,l_3\}$, $d_{\mathcal K_3}=\varpi^\delta d_{\mathcal K}$ needs only the common end, and S3900 applies as $\mathcal K_3\subseteq H_{\ge e_{\mathrm{sh}}+3}$. Both $G_2$-components are constant depth by S2342(2). E1 of the note was recomputed ($x_3$ sum $0$, $x_4$ sum $1$, $\tilde c_{u_1'}=\varpi^{-3}$); it agrees with S3901 and does not touch this card, since the parent map leaves $w$ a single chain.

**S3904.** $\rho_j=\dim V_j-\dim K^{(j)}$ holds since the kernel of the projection of $G^{(j)}$ is $V_j^\perp$. $K=K^{(j)}\cap W^{(j+1)}$ gives the $\dim W^{(j)}-\dim W^{(j+1)}$ loss. $\theta$ is well defined as $b$ is fixed on $V_j$. $\ker\theta=K^{(j+1)}$ by the extension criterion on $V_j$ and $W_\ell$. $K\subseteq P$ and $(a,b)\in G_p$ give $\theta(a)|_P$ of rank $\le\tilde r_\ell$, with $\sigma$ more on the quotient. $\dim V_{j+1}=\dim V_j+c(\ell)-\sigma$. The sum telescopes, independent of the order. Second inequality: $\bigcap_lH_l$ corresponds to the kernel of $g\mapsto(\varepsilon_v(g)\varepsilon_{p(v)}(g))_v$ on $G_C$, and tree connectivity makes this all-equal signs. Tests: $m=2$ gives equality with S2340(2); E3 and three lines in $\mathbb F_2^2$ satisfy the bound. Nothing needs a common point of the flats.

## Flags outside the batch

- S2340 clause 2, last display, is false at its middle term: $\frac{2^n}{|G_1\cap G_2|}2^{-n}$ should be $|G_1\cap G_2|2^{-n}$. Test $s_1=s_2$: it gives $2^{-n}$, the overlap is $1$. S3904 does not use that display.
- S2340 Part 2 cites S2240 for the difference identity of $\tau_l$; S2240 says nothing about it. The identity is elementary, so this is a citation error only.
