# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s40800

## Referee report: S40800

Overall verdict: Correct

Scope. I refereed the `## Statement` of `ledger/cards/S40800-coordinate-support-and-dense-junk-local-closure-corrected.md` against `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` Section 1.3 (Theorem 1.6, with notation from Section 1.0) and `attacks/round62-dicke-beyond-32-25/11-referee-08.md` Section 1 (row `S40685`) and Section 2.3 item 1, using the Statements of the cited cards S0001, S0004, S0030, S0314, S2303, S35820, S35821, S36660, S36780, S37300, S37384, S37385, S37571, S37700, S37744, S37880. I read no other file of round 62 and no other referee report on this card.

### Definitions

- $I_w$, $s_w$, $S\ge ag$: $\langle e_i|_A\phi=\Phi$ (up to normalisation), and $\langle e_i|_A w\ne 0$ iff $e_i\in\pi_A(A_w)$, each nonzero $\langle e_i|_A w$ being a stabilizer state on $R$. So for every $i\in A$ at least $g=\chi(\Phi)$ terms have $i\in I_w$, giving $S\ge ag$. This is "slice service"; the proof cites [[S37700]], where it appears in the Description, not the Statement. The fact is elementary (two lines), so this is a citation imprecision, not a gap.
- $\widetilde\Delta_w=\dim\pi_{A\setminus C_w}(\pi_A(V_w))\ge 0$, $S_C$, $p_0$, $\widetilde N_{\mathrm{junk}}$ (threshold $\max(p_0/8,0)$, which equals $p_0/8$ under the hypothesis $p_0\ge 1$ of (a)): well defined for any choice of $C_w\subseteq A$.
- $N_{\mathrm{loc}}$, $\rho_K$, $s_{\mathrm{loc}}$, $H_{\mathrm{loc}}$: explicit, and they match the proof. $K\ge 2$ (since $a\ge 4$) gives $\rho_K\ge 5$, $s_{\mathrm{loc}}\ge 64$ and $H_{\mathrm{loc}}\ge 9$; in fact $H_{\mathrm{loc}}$ is in the hundreds, as referee 11 notes.
- $\rho_K$ is the radical cutoff of R1 ([[S37571]]): $\binom{\rho_K}{2}\ge\log_2(16K)$, so a far piece has restricted radical at least $\rho_K$ with probability at most $3.47/(16K)$.

### Clause (a)

Verdict: Correct.

**Existence of $B'$ and $u$.** Let $d_i=|\{w:i\in C_w\}|$, so $\sum_i d_i=S_C$, and let $A_{\mathrm{light}}$ be the $\lceil a/2\rceil$ coordinates with the smallest $d_i$, with $D=\max_{A_{\mathrm{light}}}d_i$. At least $\lfloor a/2\rfloor+1>a/2$ coordinates have $d_i\ge D$, so $D\le 2S_C/a$. By slice service, $\sum_w|I_w\cap A_{\mathrm{light}}|\ge\lceil a/2\rceil g$, so some $u$ has $|I_u\cap A_{\mathrm{light}}|\ge ag/(2K)=p_0+1\ge 2$. Remove one $i_0$ to get $B'$, with $p=|B'|\ge p_0$. Since $e_i+e_{i_0}\in\pi_A(V_u)$ and $i_0\notin B'$, we get $\pi_{B'}(V_u)=\mathbb F_2^{B'}$. Checked.

**Frame and projection bound.** For $\delta(u,x)\le p/2$, [[S36780]](b) gives $\dim\pi_{B'}(V_x)\ge p/2$, so there is an information set $B'_x$ with $p_x\ge p/2$. [[S37300]](a) supplies $g=I_{B'_x}\otimes g_c$ with $A_{gx}=\mathbb F_2^{N_q}$. [[S37300]](b) keeps $\delta$, keeps $\dim\pi_{B'_x}(V_{gw})=\dim\pi_{B'_x}(V_w)$, makes $g\phi$ vanish on $Y_{B'_x}$, and preserves zero-sum-freeness; all hypotheses hold because $B'_x\subseteq A$. The bound $\dim\pi_{B'_x}(V_w)\le|B'_x\cap C_w|+\widetilde\Delta_w$ follows from the splitting $\pi_A(V_w)=K_w\oplus W_w$ with $K_w\le\mathbb F_2^{C_w}$ and $\dim W_w=\widetilde\Delta_w$. The codimension of $A_{gw}$ is at least $p_x$ minus that dimension. Markov on $\sum_{i\in B'_x}d_i\le 2p_xS_C/a$ gives $|T_{\mathrm{ov}}(x)|\le\lfloor 8S_C/a\rfloor$. For a thin term, $\widetilde\Delta_w\le p_0/8\le p_x/4$, so $\mathrm{codim}\,A_{gw}\ge p_x/2\ge p/4$. Checked.

**Shell step (a.1).** I re-derived the local Lemma Q argument; it re-runs the proof of [[S37744]] with a direct count of the pieces that meet $X$.
- Near pieces ($\delta(x,w)\le\rho$). With $V_{gx}$ full, $e_w(x)=0$, so [[S36780]](c) gives $\sigma_w(x)\le\delta+1$. Hence $g_w$ is invariant under a subspace of codimension $\le\rho+1=\tau$, and $|\mathrm{supp}\,\widehat f|\le n2^{\tau}$.
- Far pieces ($\delta>\rho+H_{\mathrm{loc}}$, because the annulus is empty by assumption). These have $\sigma\ge\delta$, so their invariance and radical dimensions are $\le N_q-\rho-H_{\mathrm{loc}}$.
- R1 ([[S37571]]). Over the $\le K-1$ far pieces, missing every far radical fails with probability $\le 2^{-4}$, and a restricted radical $\ge\rho_K$ occurs with probability $\le 3.47/16$; the total is $<1/2$.
- Count. The thin pieces meeting $X$ have expected number $\le 4K2^{x_{\mathrm{dim}}-p/4}\le 1$. Using $y\notin Z$ and $\rho+H_{\mathrm{loc}}\le p/4-\log_2(4K^2)$, Markov at level $4(N_{\mathrm{loc}}+1)$ fails with probability $\le 1/4$.
- Contradiction on $X$. Each far piece on $X$ has a Walsh transform that is a phase on a flat of codimension $\le\rho_K-1$, so it is a combination of $\le 2^{\rho_K-1}$ full-support phases. From $H_{\mathrm{loc}}>8+2\log_2K+12\sqrt{s\log_2(2s)}$ and $\lceil\log_2K\rceil\le\log_2K+1$, I checked $x_{\mathrm{dim}}>\tau+\log_2 n+12\sqrt{s_{\mathrm{loc}}\log_2(2s_{\mathrm{loc}})}$. [[S2303]](2), applied to $\widehat{f|_X}$, then forces $f(y)=0$.
- Globally. Points with $|y_{B'_x}|\le 1$ have density $(p_x+1)2^{-p_x}\le 2\cdot 2^{-p/4}$. Donoho–Stark needs $2n(K+2)<4K^22^{H_{\mathrm{loc}}}$, which holds. So $f\equiv 0$, contradicting zero-sum-freeness, because $N\ni x$ is nonempty.

The argument also covers the case $F=\emptyset$. Checked.

**Pauli step (a.2).** I checked the following.
- Prim with $k$ steps on distinct Lagrangians, as in the Description of [[S37384]]. The proof reuses this argument, not its Statement; Prim's step bound only needs $|C_t|\ge\lfloor t/H_{\mathrm{loc}}\rfloor+1$ for $t\le kH_{\mathrm{loc}}$.
- (a.1) is applied only at radii $\rho\le kH_{\mathrm{loc}}$ and at points with $\delta(u,x)\le kH_{\mathrm{loc}}(2+h_k)\le p/4<p/2$. The trigger $kH_{\mathrm{loc}}(2+h_k)+H_{\mathrm{loc}}+\log_2(4K^2)+6\le p/4$ covers all of these.
- Hence $\mathrm{MST}_\delta\le p/4$ and $p-\mathrm{MST}\ge 3p/4\ge 6$. The spanning-tree clause of [[S37880]] with $B=B'\subseteq A$ then gives a Hermitian Pauli operator whose $X$-part has two ones in $B'\subseteq A$, which fixes $u$ and at least $\frac{25}{57}k$ further terms.
- Terms that share a Lagrangian are at distance $0$, so the cluster $N$ has at least $k$ elements besides $u$.

The corrected wording, an operator "on $A\cup R$ whose $X$-part has at least two ones in $A$", is exactly what [[S37880]] gives. Checked.

### Clause (b)

Verdict: Correct.

- **$\widetilde\Delta_w=0$.** Every vector of $\pi_A(V_w)$ is supported in $C(\pi_A(V_w))$, so its projection to $A\setminus C_w$ is $0$. Checked.
- **$\rho\in(0,1]$.** $\bar c_i\le a_i\le m$ gives $\rho\le 1$. When $s_w\ge 2$, $|C(\pi_A(V_w))|\ge s_w$, so $S_{C,i}\ge a_ig-|T_i|\ge\lfloor a_i/2\rfloor g$, using $|T_i|\le\lceil a_i/2\rceil g$ ([[S0030]]). With $a_i\ge 5$ this gives $\bar c_i\ge 2/3$ (referee 11's observation), so $\rho>0$. Checked.
- **Stages.** For $0\le i<\lfloor m/4\rfloor$ we have $a_i=m-2i>m/2$, so $a_i\in[\lceil m/2\rceil,m]$. Each $T_i$ is optimal, hence zero-sum-free, and $K_i\le K$ by restriction monotonicity.
- **Bounds on $N_{\mathrm{loc},i}$ and $H_{\mathrm{loc},i}$.** $N_{\mathrm{loc},i}=\lfloor 8K_i\bar c_i/a_i\rfloor\le 16\rho K$. Under the contradiction hypothesis $K<mg/4$, $S_{C,i}\ge mg/4$ gives $\rho K\ge g/4$. Hence $H_{\mathrm{loc},i}\le\sqrt{\rho K}\,2^{C_1\sqrt{\log_2(2mg)}}$, all $2^{O(\sqrt{\log K})}$ factors being absorbed because $K\le mg$.
- **Exponent.** $(m^2g\rho^{-1/2})^{2/5}\le(mg\rho^{-1/2})^{2/3}$: the 15th powers compare as $m^2\rho^2\le g^4$, which holds since $g\ge\sqrt m$ and $\rho\le 1$. So $K^{3/2}\rho^{1/2}\le mg\,2^{-\frac32C_0\sqrt{\cdot}}$, and $p_{0,i}\ge mg/(4K)-1$ beats the trigger of (a.2) with $k\asymp mg/(K\sqrt{\rho K})\,2^{-C\sqrt{\cdot}}\ge 1$.
- **R5 step.** The R5 move removes $G_i\ge 1+\frac{25}{57}k$ terms per stage: $K_i\ge G_i+K_{i+1}$. [[S35821]] is stated only for $W_a\otimes W_b$, but its proof (apply $\frac12(I-Q)$, then $\langle 00|$ on two $X$-coordinates of $Q$ in $A$) works verbatim for $W_a\otimes\Phi$: $\langle 00|Q\phi$ involves $\langle 11|_{i_1i_2}\phi=0$. [[S37700]] (in `uses`) records this extension. This is a citation-scope note, not a gap.
- **Summation.** $K\ge\lfloor m/4\rfloor\min_iG_i$ gives $K^{5/2}\ge m^2g\rho^{-1/2}2^{-C_3\sqrt{\cdot}}$, which contradicts the hypothesis for large $C_0$. Checked.
- **"In particular", layer 2.** Here $g=\lceil m/2\rceil\ge\sqrt m$ for $m\ge 8$. Using $\rho\ge 2/(3m)$ unconditionally, $\frac{(m^2g\rho^{-1/2})^{2/5}}{mg/4}=4m^{-1/5}g^{-3/5}\rho^{-1/5}\le 4(3/2)^{1/5}g^{-3/5}\le 4.4$. So the $\min$ is at least $(m^2g\rho^{-1/2})^{2/5}/4.4$ for every $m\ge 8$, and $(m^2\lceil m/2\rceil)^{2/5}\ge 2^{-2/5}m^{6/5}$; constants and $\log_2(2mg)\le 3\log_2(2m)$ are absorbed into $C$. The original line-08 argument ("$\rho\ge 1/m$ if $K<mg/4$") is circular as written, but the unconditional bound $\rho\ge 2/(3m)$ in the referee file completes it.
- **"In particular", layer 3.** $g=\gamma(m,m)\ge m^{6/5}2^{-O(\sqrt{\log m})}$ by [[S37385]], and the same ratio bound holds, giving $m^{4/5}g^{2/5}\rho^{-1/5}\ge m^{32/25}\rho^{-1/5}2^{-O(\sqrt{\log m})}$. Checked.
- **Contrapositive.** The bound holds for *every* choice of optimal $T_i$. Suppose every stage had some optimal decomposition with average support below $m^{1-5\epsilon}2^{-5C\sqrt{\log_2(2m)}}$. Choosing those as the $T_i$ gives $\rho<m^{-5\epsilon}2^{-5C\sqrt{\cdot}}$, so $\gamma(m,m)>m^{6/5+\epsilon}$. Hence some stage $a=m-2i\in[\lceil m/2\rceil,m]$ has *every* optimal decomposition at or above the bound, with $C'=5C$. Layer 3 is the same. For very negative $\epsilon$ the conclusion is vacuous-by-contradiction, which is logically fine. This is valid for all $\epsilon\in\mathbb R$ and all $m\ge 8$. Checked.

### Clause (c)

Verdict: Correct.

- **Exponent comparisons.** I checked the 91st-power comparison $(m^2g^{2/3}\lambda^{-1/3})^{6/13}\le m^{6/7}g^{4/7}\lambda^{-2/7}$: it is equivalent to $m^6\lambda^{12}\le g^{24}$, i.e. to the hypothesis $\lambda\le g^2/\sqrt m$. I also checked $(m^2g)^{2/(5-\delta)}\le(mg)^{2/(3-\delta)}$: cross-multiplying the logarithms reduces it to $(1-\delta)\log m\le 2\log g$, which holds since $g\ge\sqrt m$.
- **Move 1.** [[S37384]] at a term with $\pi_u\ge S_i/K-1$ (a flat of dimension $\pi$ contains $\le\pi+1$ unit vectors) applies because $W_a\otimes\Phi$ vanishes on $Y_A$. It gives $G^{(1)}\ge S_i K^{-3/2}2^{-C\sqrt{\cdot}}$ once $S_i/K\ge 8\Lambda(K)+8$, with $\Lambda(K)=K^{1/2}2^{O(\sqrt{\log K})}$ ([[S36660]]).
- **Move 2.** This is (a.2) with $N_{\mathrm{loc},i}\le K^{1-\delta}+16\lambda S_i/m$, from $\widetilde N_{\mathrm{junk}}\le|T_i|^{1-\delta}\le K^{1-\delta}$, $S_{C,i}\le\lambda S_i$ and $a_i>m/2$. Its $k=1$ trigger is $4H_{\mathrm{loc},i}+\log_2(4K^2)+6\le p/4$. Line 241 of the line-08 proof writes $3H_{\mathrm{loc},i}$; referee 11's correction to $4H_{\mathrm{loc},i}$ is right, and it only changes constants absorbed in $C_0$.
- **Case 1** ($\lambda S_i/m\le K^{1-\delta}$). $H_{\mathrm{loc},i}\le K^{(1-\delta)/2}2^{C\sqrt{\cdot}}$, and $K\ll(mg)^{2/(3-\delta)}$ activates Move 2 with $G^{(2)}\ge mgK^{-(3-\delta)/2}2^{-C\sqrt{\cdot}}$.
- **Case 2** ($\lambda S_i/m>K^{1-\delta}$). I checked all three subcases (both moves failing is impossible).
  - Move 2 fails. Then $S_i\gtrsim m^3g^2/(\lambda K^2)$, so $S_i/K\gg\Lambda(K)$ because $K\ll m^{6/7}g^{4/7}\lambda^{-2/7}$, and Move 1 gives $\ge m^3g^2\lambda^{-1}K^{-7/2}\ge mg^{2/3}\lambda^{-1/3}K^{-7/6}$. The last step is equivalent to $K\le m^{6/7}g^{4/7}\lambda^{-2/7}$.
  - Move 1 fails and Move 2 succeeds. Then $S_i\le K^{3/2}2^{C\sqrt{\cdot}}$, and Move 2 gives $m^{3/2}g\lambda^{-1/2}K^{-7/4}\ge mg^{2/3}\lambda^{-1/3}K^{-7/6}$, which is the same equivalence.
  - Both succeed. $(G^{(1)})^{1/3}(G^{(2)})^{2/3}=mg^{2/3}\lambda^{-1/3}K^{-7/6}$, because $S_i$ cancels exactly.
- **Summation.** Over $\lfloor m/4\rfloor$ stages, each in Case 1 or Case 2, $K\ge\lfloor m/4\rfloor\min_iG_i$. This gives $K^{(5-\delta)/2}\gtrsim m^2g$ or $K^{13/6}\gtrsim m^2g^{2/3}\lambda^{-1/3}$, i.e. the exponents $2/(5-\delta)$ and $6/13$. Checked.
- **Hypotheses.** $\delta\in(0,1]$ and $1\le\lambda\le g^2/\sqrt m$ are exactly what the two comparisons use; $\lambda\ge 1$ is harmless.
- **Small $m$.** For $1\le m\le 7$: $\chi(W_m\otimes\Phi)\ge g$ by contracting the $W$ block with $e_1$, and $(m^2g)^{2/(5-\delta)}\le 7g^{1/2}\le 7g$. With $C\ge 3$, $2^{-C\sqrt{\log_2(2mg)}}\le 1/8$, so the claim holds. For $m\ge 8$ every absorption is uniform in $C_0$. Checked.

### Summary

All three clauses are proved by Theorem 1.6 of line 08 together with the repairs in referee 11 Section 2.3, using the cited cards within their hypotheses. The minor points below are imprecisions; none affects the Statement:
1. Slice service is cited to [[S37700]], where it is in the Description; it is a two-line fact.
2. The R5 move is cited to [[S35821]], whose Statement is for $W_a\otimes W_b$; its proof works verbatim for $W_a\otimes\Phi$, as [[S37700]] notes.
3. (a.2) reuses the Prim argument of [[S37384]] (Description) with local closure in place of global closure; the trigger covers every radius and centre it needs.
4. Line 237's layer-2 "$\rho\ge 1/m$" step is circular as written; the unconditional $\rho\ge 2/(3m)$ in the referee file fixes it.
5. The $3H\to 4H$ trigger slip in (c) only changes constants.

Overall verdict: Correct.
