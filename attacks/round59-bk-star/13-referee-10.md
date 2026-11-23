# Referee 13 on line 10 (shared moves), round 59 wave 2

Status: DONE. Referee of `10-shared-moves.md` and cards S38980–S38986. Every proof re-derived by hand.
- **Correct:** S38980 (PBIL$_\eta$), S38981 (PBIL ⇒ PBIL$_\eta$ ⇒ TG$'$, $\delta=\min\{\eta,c_0/4\}$), S38983 (as an implication), S38984, S38985, S38986. Fixes go in Descriptions, citations and scope wording (F1–F10), not in Statements.
- **Wrong as stated (technical):** S38982. "$r_0:\mathbb N\to\mathbb N$ with $2\le r_0(m)\le\frac m4$" cannot exist for $m\le7$, so the conjecture is false as written. It is superseded by **S39100** (quantifier fixed), and **S39101** (S39100 ⇒ PBIL$_\eta$) replaces the vacuous S38983 link.
- **Headline checks.**
  - PBIL$_\eta$ is a genuine per-stage rank law, strictly weaker than PBIL. It is not the S38721 tautology: the single-stage demand is consistent with the stall.
  - Unremarked gain: at a partial-block stall every witness has $r<\eta m/c_0$.
  - The flat-stretch risk of SML$^{\rm loc}$ is real. An explicit staircase $f$ satisfies PBIL$_\eta$ and violates SML$^{\rm loc}$.
  - The parity WLOG holds in the existence direction, via S38680(3), not (4).
  - "Every width-two move" overclaims; the proved scope is the R5/bra class.
  - The unit-slice budget covers unit parts only.
  - The certificate widths $\log_2(g/m^2)$ and $\log_2(g/m)$ (NORM-BASED, $\pi_u>96\sqrt K$) and the exclusion of the pair-cluster heuristic are correct, within a proof format that the line should name.
- PBIL$_\eta$, SML$^{\rm loc}$ and TG$'$ remain OPEN. Ids used: S39100, S39101; S39102–S39129 unused. No Bash, no ledger edits.

## 0 Inputs read

- Round 59: `00-brief-wave2.md`, `00-brief.md`, `README.md` (full); `10-shared-moves.md` (full, the line refereed); first lines of `05-referee-04.md` (its §1.6 used through the cards S38761–S38763, which reproduce it).
- Cards of the line, in full: S38980–S38986 (`cards-10/`).
- Cited cards, in full: `cards-05/` S38760, S38761, S38762, S38763; `cards-03/` S38680, S38683; `cards-01/` S38609; round 57 `cards-16/S38190` (TG$'$).
- Round 57: `02-increment-law.md` (full: Lemma D0, Theorem D, move lemma, SM, S37704); `06-referee-02b.md` (full: S37852 kill bound and $\lceil r/2\rceil g$ increment cap, S37853 per-stage caps (a), (b) and $\Lambda(N)\ge24\sqrt N$).
- Ledger: `INDEX.md` rows 2480–2546 (S36820, S36900, S37381–S37385); cards `ledger/cards/S37384-cheap-clusters-at-every-term.md` and `ledger/cards/S35821-R5-move-on-W-products.md` in full.
- Method: pure reasoning and hand computation; small cases by hand ($\Psi=1$, $c=3$; $c=4$ products; $T\otimes T$). No Bash, no code, no numerics, nothing 2-adic. Private folders not touched. No ledger edits.

## 1 Checks

### 1.1 S38980 / S38981 (PBIL$_\eta$ and the chain)

**S38981(a) (PROVED, re-derived).** $\eta\le1$ gives $(1+\eta)g\le2g$, so every $c$ admitted by S38980 is admitted by S38761, with the same conclusion and the same $(c_0,\epsilon,m_0)$. Correct.

**S38981(b) (PROVED, re-derived).** Fix a TG$'$ window step that fails: $K=f(m)=\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)g,m^{2+\epsilon}\}$, $\delta=\min\{\eta,\frac{c_0}4\}$. Then $j$ is below the cap, so S38980 applies (its $j$-range is all $j\ge1$ below the cap, which contains TG$'$'s range $j\le3\log_2m/\log_2(1+\delta)$).
- Monotonicity: $\langle0|$ on one block qubit sends $\Phi_c$ to $\Phi_{c-1}$ (Lemma D0(i)), so $f(c)\le K<(1+\delta)g\le(1+\eta)g$ for all $1\le c\le m$.
- Chain: $b_0=m\ge\frac m2+1$ (needs $m\ge2$). While $b_i\ge\frac m2+1$, S38980 at $c=b_i$ ($\le m$) gives $r_i\in[1,b_i-1]$ with $f(b_i-r_i)\le f(b_i)-c_0r_ig/m$; $b_{i+1}=b_i-r_i\in[1,b_i-1]$. Strict decrease ends the chain at some $s\ge1$ with $1\le b_s<\frac m2+1$.
- Telescoping: $f(b_s)\le K-\frac{c_0g}m\sum_ir_i=K-\frac{c_0g}m(m-b_s)$, and $m-b_s>\frac m2-1$, so $f(b_s)<K-c_0g(\frac12-\frac1m)\le K-\frac{c_0}4g$ for $m\ge4$.
- Floor: $b_s\ge1$ and $\langle e_1|$ on the partial block sends $\Phi_{b_s}$ to $\Psi$, so $f(b_s)\ge g$. Hence $K>(1+\frac{c_0}4)g\ge(1+\delta)g$, contradicting the failure.
- $f(0)$ is never used ($r\le c-1$). The cap case: $K\ge m^{2+\epsilon}$ gives TG$'$ outright. Constants $\delta=\min\{\eta,c_0/4\}>0$, same $\epsilon$, $m_0'=\max(m_0,4)$: all correct.

Verdict: **S38981 Correct.** It is S38763(a) verbatim with one observation (the chain only visits $c$ with $f(c)\le f(m)$), and that observation is right.

**Is PBIL$_\eta$ weaker than PBIL?** Yes as statements (part (a)); strictly so as conditions on a nondecreasing $f$: a flat $f\equiv\frac32g$ on $[\frac m2+1,m]$ violates PBIL and satisfies PBIL$_\eta$ for $\eta\le\frac12$. Whether the true $f$ separates them is unknown, and the card does not claim it does.

**Is PBIL$_\eta$ a per-stage rank law, or the stall growth statement in disguise (S38721, wave-2 item 1)?** I checked this independently.
- S38721's tautology: at a stall a spanning set of size $<(1+\delta)\chi(\Psi)$ cannot collapse below $\chi(\Psi)$, so the per-step witness demand *contradicts* the stall hypothesis, and the witness form at stalls is literally "there are no stalls".
- PBIL$_\eta$ at a single stalled $c$ demands $f(c-r)\le f(c)-c_0rg/m$. Since $f(c-r)\ge g$, a witness $r$ exists only if $r\le\Delta_cm/(c_0g)$, and then the stall hypothesis forces $r<\eta m/c_0$. The single-stage content is $\Delta_c\ge c_0g/m$ plus local slope, i.e. growth by a factor $1+c_0/m$, which is *consistent* with the stall $\Delta_c<\eta g$. So the per-stage demand does not contradict its hypothesis: it is not the S38721 tautology. Correct.
- But one stage is not where TG$'$ comes from: by the telescoping it comes from chaining $\approx m/(2r)$ stages. Of S38763's caveat (the large-$r$ end of PBIL is partial-block TG$'$ for a block of $c\ge\frac m2+1$ qubits), PBIL$_\eta$ removes part automatically: **with $\eta<\frac{c_0}2$ no admissible witness has $r\ge\eta m/c_0$**, so the TG$'$-like end $r\approx c-1$ is excluded by the hypothesis itself. This is a genuine (unremarked) advantage of PBIL$_\eta$ and I record it as a fix to the Description (§3, F2).
- Consequences in both directions (PROVED here, elementary). (i) PBIL$_\eta$ implies, by telescoping from $b_0=c$, $f(c)\ge\min\{1+\eta,\,1+c_0(c-\frac m2-1)/m\}\,g$ for every $c\in[\frac m2+1,m]$; at $c=m$ this is TG$'$, at $c\le\frac m2+O(1)$ it is empty. (ii) Half-block growth $f(\lceil\frac m2\rceil+1)\ge(1+\eta)g$ implies PBIL$_\eta$ vacuously. So the card's position claim ("between TG$'$ and half-block growth") is right.
- Restatement check 1 of the card ("TG$'$ says nothing about $f(c)$, $c<m$") is right but thin. The sharper true statement: TG$'$ does not imply PBIL$_\eta$ even as a function condition ($f=g$ on $[1,\frac34m]$, then a jump to $2g$ satisfies TG$'$ and violates PBIL$_\eta$ at $c=\frac34m$).

Verdict: **S38980 Correct** (well posed, genuinely per-stage, weaker than PBIL, not a witness form). Description fixes F1, F2 only.

### 1.2 S38982 / S38983 (SML$^{\rm loc}$)

**S38983 (PROVED, re-derived).** Given $B,r,M$ from S38982: $\Phi_c=\sum_b\alpha_bb$, so $\kappa\Phi_{c-r}=M\Phi_c\in\mathrm{span}\{Mb\}$. The nonzero $Mb$ are stabilizer states, so a basis of their span can be taken among them, and $f(c-r)\le\dim\mathrm{span}\{Mb\}\le|B|-c_0rg/m=f(c)-c_0rg/m$. Range: $r\le r_0(m)\le\frac m4<\frac m2\le c-1$. Same constants. Correct as an implication.

**S38982: a defect in the Statement (technical, but the Statement is immutable).** It asks for "a function $r_0:\mathbb N\to\mathbb N$ with $2\le r_0(m)\le\frac m4$". For $m\le7$ there is no integer in $[2,\frac m4]$, so no such function exists and the conjecture, read literally, is **false for a trivial reason** (and S38983 is then vacuous). The intended reading, "$2\le r_0(m)\le\frac m4$ for $m\ge m_0$" (forcing $m_0\ge8$), is clearly meant. Following the protocol (as referee 08 did for S38641's "same constants"), I supersede it by **S39100** with the quantifier fixed, and record the implication as **S39101** (same proof as S38983). Nothing else in the Statement changes.

**Content of SML$^{\rm loc}$ (re-derived).**
- *Relation to S38762.* Neither implies the other: S38762 has the larger hypothesis set ($f(c)\le2g$) but no width bound. The card's "SML$_\exists$ at partial-block stalls with bounded width" is the right description; "bounded-width form of SML$_\exists$" in the title is fine.
- *Restatement check 2 is imprecise.* "The demand $c_0rg/m$ is below the stall cap $\Delta_c$ once $c_0r_0<\eta m$": the stall gives $\Delta_c<\eta g$, an *upper* bound on the cap. The demand is below $\eta g$ once $c_0r_0<\eta m$, but it is below $\Delta_c$ only if $\Delta_c\ge c_0rg/m$, which is a condition on $f(c)$ (and is exactly what S39101 extracts). Fix F4.
- *Restatement check 3 is vacuous.* Under product optimality $f(c)=\lceil c/2\rceil g\ge2g$ for $c\ge3$, so no $c\ge3$ is a partial-block stall and SML$^{\rm loc}$ holds vacuously there. The pair-term R5 move does give the demanded drop, but the conjecture never asks for it. Fix F4.
- *Not a witness at stalls (wave-2 item 1).* Checked as for PBIL$_\eta$: the single-stage demand is consistent with the stall hypothesis whenever $\Delta_c\ge c_0r_0g/m$. Correct.

**The flat-stretch risk (assessed).** Every width-$r$ move on an optimal span has drop $\le f(c)-f(c-r)$ (LC, S38680(1)). So SML$^{\rm loc}$ fails at $c$ as soon as $f(c)-f(c-r)<c_0rg/m$ for all $r\le r_0$, whatever the spans. It is *not* enough that $f$ be literally constant; local slope below $c_0g/m$ over $[c-r_0,c]$ suffices. Meanwhile PBIL$_\eta$ can hold at every $c$. Explicit function-level example (PROVED, elementary): let $L=2r_0$, $J=\lceil c_0Lg/m\rceil$ and let $f$ rise by $J$ at every $L$-th integer of $[\frac m2,m]$ and stay constant otherwise, starting from $g$, with $\frac{m}{2L}J<\eta g$ (true for $c_0<\eta$). At every $c$, the witness $r\le L$ that reaches below the previous jump gives a drop $J\ge c_0rg/m$, so PBIL$_\eta$ holds; at every $c$ whose previous jump is $\ge r_0$ steps back, every $r\le r_0$ gives drop $0$, so SML$^{\rm loc}$ fails. The example satisfies $f(c)\le f(c-1)+g$, $f(c)\le f(c-2)+g$ and subadditivity, the only known constraints. Whether $\chi$ realizes such a staircase is unknown. **The risk is real and correctly stated** (the card's "flat stretches" should read "stretches of slope $<c_0g/m$", as the line's §2.2(4) already says).
- One known constraint limits literal flatness: by S38760's $k_N=0$ argument (block reach gives $u$ with $\sigma_u\ge cg/f(c)>1$, hence $\sigma_u\ge2$, and an R5 move kills $u$), $f(c)-f(c-2)\ge1$ at every $c\ge3$ with $f(c)<cg$, which is every $c\ge3$. This is far below $c_0g/m$ and does not touch the risk. (For $\Psi=1$ it is sharp: $\chi(W_c)=\lceil c/2\rceil$.)
- At a partial-block stall the risk is aggravated, not reduced: PBIL$_\eta$ itself forces $r<\eta m/c_0$ (§1.1), so SML$^{\rm loc}$ with $r_0\ge\eta m/c_0$ is *equivalent* to SML$_\exists$-at-stalls; only $r_0<\eta m/c_0$ is a genuine width restriction, and that is where flat stretches bite.

Verdicts: **S38982 Wrong as stated (quantifier defect only), superseded by S39100**; **S38983 Correct** (as an implication; vacuous as written; S39101 carries it to S39100).

### 1.3 S38984 (width-two normal form)

**Parity-projection WLOG.** $\Pi^{\rm odd}=\prod_B\frac12(I-Z^{\otimes B})$ (over $C$ and the $j$ blocks of $\Psi$) is a product of commuting Pauli projections, hence admissible, and fixes $\Phi_c$ (each block factor has odd weight). The fact used is **S38680(3)** (admissible $A$ with $A\Phi=\lambda\Phi$ is injective on optimal spans, $AV$ is optimal, $\dim(AV\cap\ker F)=\dim(V\cap\ker FA)$); the line, the card and S38985(4) cite "S38680(4)", which is the two-span intersection statement. Citation fix F5. Direction of the WLOG: a good pair ($\Pi^{\rm odd}V$, $M$) gives the good pair ($V$, $M\Pi^{\rm odd}$), so restricting to parity-projected spans loses nothing **for existence proofs** (SML$^{\rm loc}$). It does *not* show that every kernel $\ker_VM$ on a general optimal $V$ is realized on $\Pi^{\rm odd}V$; for barrier or classification use the normal form covers parity-projected spans only. The line uses it in the existence direction; one sentence of §1.0 should say so (F5).

**Item 1 (R5), re-derived.** $Z^z|x\rangle=(-1)^{z\cdot x}|x\rangle$, then $X_aX_b$ shifts by $11$, so $(Qv)_{00}=\omega(-1)^{z_a+z_b}Pv_{11}=\lambda Pv_{11}$, $M_Qv=\frac12(v_{00}-\lambda Pv_{11})$ for every $v$ (no parity needed), and $\lambda\in\{\pm1,\pm i\}$ for Hermitian $Q$. $(\Phi_c)_{00}=\Psi\otimes W_{C'}$, $(\Phi_c)_{11}=0$ (Lemma D0(ii)), so $M_Q\Phi_c=\frac12\Phi_{c-2}$. Kernel as stated. Correct. The line's extra claim (parity flip by $P$ on $C'$ or an $R$-block forces $v_{00}=0=v_{11}$, since $v_{00}$ and $Pv_{11}$ then lie in orthogonal parity sectors; the projected move has kernel $\{v_{00}=0\}$ and still maps $\Phi_c$ to $\frac12\Phi_{c-2}$ because $W_{C'}$ and $W_m$ are odd) is correct on parity-projected spans.

**Item 2 (two-qubit bras), re-derived.** On $V$ odd on $C$: $v_{00},v_{11}$ are odd on $C'$ and $v_{01},v_{10}$ even, so $\Pi^{\rm odd}_{C'}\langle\beta|_{ab}v=\bar\beta(00)v_{00}+\bar\beta(11)v_{11}$; on $\Phi_c$ the even slices $\Psi\otimes|0^{C'}\rangle$ are discarded. Two-qubit stabilizer amplitudes have ratios in $\{0,\pm1,\pm i\}$. $\beta(00)\ne0$ is necessary: $\beta(00)=0$ sends $\Phi_c$ to a multiple of $\Psi\otimes|0^{C'}\rangle$ or $0$. Without the parity correction, $\langle\beta|_{ab}$ is a move iff $\beta(01)+\beta(10)=0$, and its kernel is contained in the corrected one. Correct.

**Items 3–5, re-derived.** (3) $v\mapsto(v_{00},v_{11})$ maps $K(\lambda,P)$ onto $U\cap\Gamma_{\lambda P}$ with kernel $V^{\ne}$; for $\lambda\ne0$, $(\lambda Pw,w)\mapsto\lambda Pw$ is injective into $s_{00}V\cap Ps_{11}V$. (4) Injective $s_{00}$ makes $U$ the graph of $\Theta$ and $V^{\ne}=0$; $\Theta\Phi_{c-2}=s_{11}\Phi_c=0$. (5) $Q$ commutes with $Z_aZ_b$, so $\frac12(I-Q)$ preserves $\{x_a=x_b\}$ and $\{x_a\ne x_b\}$; the second part has zero $00$-slice; on the first, $w=\frac12(I-Q)t^=$ satisfies $w_{00}=-\lambda Pw_{11}$, so $w_{00}=0$ forces $w=0$. All correct.

**Clifford/symmetry claims (line §1.2(3), card "Further facts"), re-derived.** For $U$ on $C'\cup R$, $\langle00|_{ab}U=U\langle00|_{ab}$, so $M_QU=UM_{U^\dagger QU}$, with $U^\dagger QU=X_aX_bZ^z\otimes U^\dagger PU$; $UM_Q$ has the kernel of $M_Q$. For a CZ network $g$ on $C$: $\langle00|_{ab}g=g'\langle00|_{ab}$ with $g'$ the induced CZ network on $C'$, so $\ker_V(M_Qg)=\ker_V(M_{g^\dagger Qg})$; CZ$_{ab}$ sends $X_aX_b$ to $(X_aZ_a)(Z_bX_b)=Y_aY_b$. Correct.

**Small cases by hand.**
- $\Psi=1$, $c=3$: $W_3=\frac12(s_++s_-)$ with $s_\pm=|001\rangle+|010\rangle+|100\rangle\pm|111\rangle$ (stabilizer: phase $(-1)^{x_1x_2}$ on the odd coset), so $V=\mathrm{span}\{W_3,|111\rangle\}$ is a parity-projected optimal span. At $(a,b)=(1,2)$: $v=\alpha W_3+\beta|111\rangle$ has $v_{00}=\alpha|1\rangle$, $v_{11}=\beta|1\rangle$, $V^{\ne}=0$, $K(\lambda,I)=\{\alpha=\lambda\beta\}$ of dimension $1=f(3)-f(1)$. For $Q=X_1X_2$ the kernel is $s_+$, and item 5 agrees: $t^==|001\rangle+|111\rangle$ is fixed by $X_1X_2$. $M_Qs_-=|1\rangle$, $M_QW_3=\frac12|1\rangle$. $P=X_3$ flips $C'$: $K=V^{\ne}=0$, projected move kernel $\{\alpha=0\}=\mathrm{span}|111\rangle$, dimension 1. All as the lemma says.
- $\Psi=1$, $c=4$: the span $\mathrm{span}\{W_4,D^4_3\}$ (from $\Pi^{\rm odd}|{+}^4\rangle$ and $\Pi^{\rm odd}(|0\rangle+i|1\rangle)^{\otimes4}$) has $V^{\ne}_{12}=0$ and $\dim K(1,I)=1=f(4)-f(2)$; the pair span $\mathrm{span}\{e_1+e_2,e_3+e_4\}$ has $V^{\ne}_{12}$ of dimension $1$ and $V^{\ne}_{13}=0=K_{13}(\lambda,P)$ (crossing pairs see nothing). Consistent.
- $T\otimes T$: not of the form $\Psi\otimes W_c$ ($s_{11}(T\otimes T)=i\ne0$), so the lemma does not apply; the line's statements there (the R5-type bra $\langle00|+i\langle11|$ kills $T^{\otimes2}$; rank-preserving maps are injective on its unique optimal span by S38680(1)) are correct.

**Scope overclaim.** The card's Statement is precise (two families). But the line's Status ("every width-two move is a twisted pair relation"), the README and the card's Description ("the normal form of moves of width two") claim more than is proved. Admissible maps of width two also include compositions with several Pauli projections, Cliffords entangling $\{a,b\}$ with $C'\cup R$ that are not $\Phi_c$-symmetries, ancilla insertions, and admissible non-invertible maps on $R$ fixing $\Psi$. I checked a few by hand (abelian groups through $\langle00|_{ab}$; one Pauli with $X$-part on $a$ only plus parity corrections; bras with $\beta(00)=0$): each reduces to the family or is not a move. No classification of all admissible maps with $M\Phi_c=\kappa\Phi_{c-2}$ is given. It is SKETCH at best. Fix F6: write "every width-two move of the R5/bra class (one Pauli projection or a two-qubit stabilizer bra, with parity corrections and conjugation by Cliffords on $C'\cup R$ and by symmetries of $\Phi_c$)".

Verdict: **S38984 Correct** (Statement); Description fixes F5, F6.

### 1.4 S38985 (unit-slice conservation)

**Items 1–5, re-derived.**
- (1) $\{x_C=0\}\subseteq\{x_S=0\}$, and for $a\notin S$ the unit point $e_a$ has $x_S=0$; so $\mathrm{Loc}_S\subseteq\mathrm{Loc}_C$ and $u(\mathrm{Loc}_S)\subseteq\bigoplus_{a\in S}\mathcal H_R$. Correct.
- (2) The $u(\mathrm{Loc}_{S_i})$ sit in disjoint coordinate blocks, so their sum is direct, and it lies in $u(\mathrm{Loc}_C)$, of dimension $B-\dim(\mathrm{Loc}_C\cap Z)\le B$. Rank–nullity of $u$ on $\mathrm{Loc}_{S_i}$ gives the second inequality. Correct. (Slightly sharper and true: $\sum_i\dim\mathrm{Loc}_{S_i}\le B-\dim(\mathrm{Loc}_C\cap Z)+\sum_i\dim(\mathrm{Loc}_{S_i}\cap Z)$.)
- (3) $Z(V)\subseteq V\cap\ker\langle e_1|_C$ and $\langle e_1|_C\Phi_c=\Psi$; LC (S38600) gives $\dim\le\dim V-\chi(\Psi)$ for *every* stabilizer span, as stated. Correct.
- (4) $\Pi^{\rm odd}_C\Phi_c=\Phi_c$; $\Pi^{\rm odd}_CV$ is spanned by stabilizer states, contains $\Phi_c$, has dimension $\le\dim V=\chi(\Phi_c)$, hence equal; its vectors vanish at $x_C=0$, so $B=\dim$. Self-contained; the cited "S38680(4)" should be (3) or dropped (F5). Correct.
- (5) LC with $F=\langle0^C|$: $\dim(V\cap\ker F)\le\chi(\phi\otimes\Psi')-\chi(\langle0^C|\phi\rangle\Psi')=0$. For $T\otimes T$: $\chi(T^{\otimes2})=\chi(T)=2$, $\langle0|T\rangle=1$. Correct.

**The averaging claim, re-derived.** For a partition of $C$ into $p=c/r$ parts of size $r$, (2) gives $\sum_i\dim u(\mathrm{Loc}_{S_i})\le B\le\dim V=f(c)$, so the average unit part is $\le rf(c)/c$. At a partial-block stall with $c>\frac m2$: $rf(c)/c<2(1+\eta)rg/m$. So the per-part *upper bound* on unit parts is of the PBIL order $c_0rg/m$ (with $c_0\le2(1+\eta)$). The reading "budget-feasible; needs concentration" is right. Two precisions:
- The budget covers the **unit parts** only. The full kernel $\dim\mathrm{Loc}_{S_i}$ adds $\dim(\mathrm{Loc}_{S_i}\cap Z)$, which is bounded only by $\dim Z\le\Delta_c<\eta g$ *per part*, with no shared budget across parts. So "all restriction-type kernels share one budget" (line Status, README) should read "their unit parts share one budget" (F7). The card's title says it correctly.
- "Averages exactly the PBIL scale" means "the average share is at most $2(1+\eta)rg/m$", an upper bound; nothing forces any part to reach it.

**Products, re-derived.** $V=V_\Psi\otimes\mathrm{span}\{|e_{a_i}\rangle+|e_{b_i}\rangle\}$ ($c$ even): every vector is supported on block weight one, so $B=\dim V=\frac c2g$. At the pair $(a_i,b_i)$, $V^{\ne}=V_\Psi\otimes(|e_{a_i}\rangle+|e_{b_i}\rangle)$ with $u$-image of dimension $g$; the sum over the pairing is $\frac c2g=B$: equality in (2). The line writes "$B=f(c)=\frac c2g$"; the middle equality holds only if the product span is optimal. Harmless, but should read $B=\dim V$ (F7).

**W against T.** For W, after $\Pi^{\rm odd}_C$ every optimal span has $B=f(c)$: correct. For $T\otimes T$, $B=0$: correct. The interpretation (the hyperplane $\langle0^C|$ through $W$ used as a move; magic blocks have none) is consistent with S38609's description. Note that "full budget" means only that the budget does not obstruct; it produces no kernel by itself.

**Spread spans.** If $u(V)$ has no nonzero vector supported on $\le r_0$ coordinates, then (1) gives $u(\mathrm{Loc}_S)=0$, i.e. $\mathrm{Loc}_S\subseteq Z(V)$, for $|S|\le r_0$. Correct. I add: such spans are not excluded by dimension. $u(V)$ has dimension $\ge\dim V-\Delta_c\ge g$, and each coordinate projection $\langle e_a|_CV$ has dimension $\ge g$, so the subspace of $u(V)$ vanishing outside $S$ has dimension $\ge\dim u(V)-\sum_{a\notin S}\dim\langle e_a|_CV$, which is negative. No forcing.

Verdict: **S38985 Correct** (Statement); Description and Status fixes F5, F7.

### 1.5 S38986 (forest group moves, certified width)

**Item 1 (validity), re-derived.** The edge vectors $e_a+e_b$ of a forest are independent in $\mathbb F_2^S$ (a nonempty edge set summing to $0$ has all degrees even, so it contains a cycle). So every nonempty product of generators has nonzero $X$-part on $S$, of even weight, hence $\ge2$; no product is a scalar, the generators are independent, $|G|=2^k$, and $\chi$ extends to a character. $\Pi_G=2^{-k}\sum_h\chi(h)h$; for $h\ne I$, $(h\Phi_c)(x)=\omega(x)\Phi_c(x+v)$ with $|(x+v)_S|=|v_S|\ge2$ at $x_S=0$, which vanishes by Lemma D0(ii). So $M_G\Phi_c=2^{-k}\Phi_{c-r}$. Correct. For $M_G$ to be a move one needs $r\le c-1$ ($W_\emptyset=0$); the line's "so $M_G$ is a move" should carry that (F8).

**Item 2, re-derived.** $\Pi_Gh=\chi(h)\Pi_G$, so $\Pi_G$ kills $\ker(h+\chi(h)I)$; the sum of these spaces lies in $\ker M_G$. For a stabilizer state $t$: $\|\Pi_Gt\|^2=2^{-k}\sum_{h\in H_t}\chi(h)\langle t|h|t\rangle$, where $H_t=\{h\in G:\pm h\in\mathrm{Stab}(t)\}$ is a subgroup on which $\langle t|h|t\rangle=\pm1$ is a character. The sum is $|H_t|$ or $0$, and it is $0$ iff some $h$ has $ht=-\chi(h)t$. Then $M_Gt=0$ iff $\Pi_Gt=0$ or $0\ne\Pi_Gt\in\mathrm{Loc}_S$. Correct.

**Item 3, re-derived.** $h\ne I$ is Hermitian and its $X$-part has ones at some $a,b\in S$. With $Q=-\chi(h)h$, $\langle00|_{ab}\frac12(I-Q)$ is an R5 move to $\frac12\Phi_{c-2}$ (S38984(1), Lemma D0(iv)) killing $\{t:ht=-\chi(h)t\}$, so the move lemma (S37852(a)) bounds this set by $f(c)-f(c-2)$. Correct.

**Item 4 (arithmetic), re-derived.** With $k\le r-1$: $c_0rg/m\le(2^k-1)\kappa\le(2^{r-1}-1)m$ gives $2^{r-1}>c_0rg/m^2$; $\kappa=1$ gives $2^{r-1}>c_0rg/m$; $c_0rg/m\le k\kappa\le(r-1)(c-1)<r(c-1)$ gives $g<m(c-1)/c_0$. Correct.

**Item 5 (NORM-BASED), re-derived.** S37384 with $k\ge1$ needs $\pi_u\ge kH_k(2+2h_k)+k+1\ge4H_1+2$, and $H_1=\lfloor\Lambda(K)\rfloor+1>\Lambda(K)\ge24\sqrt K$. The last step uses the explicit $\Lambda$ of S36820: $12\sqrt{s_K\log_2(2s_K)}$ with $s_K\ge2K$ and $\log_2(4K)\ge2$. The smaller threshold $\Lambda^\#$ of S36900 satisfies the same bound, since $12\sqrt{28K\log_2(56K)}\ge24\sqrt K$. So $\pi_u>96\sqrt K$, and $\pi_u\le c$ makes $k\ge1$ impossible once $K\ge(c/96)^2$. Correct. Note this already holds at $g\ge(m/96)^2$, far below the top of the window; "e.g. at the top of the window" understates it (F8).

**Widths, re-derived.** (b) $2^{r-1}/r>c_0g/m^2$, i.e. $r\ge\log_2\frac g{m^2}+\log_2\log_2\frac g{m^2}+O_{c_0}(1)$. This is vacuous for $g\le m^2$ and at most $\epsilon\log_2m+O(\log\log m)$ below the cap. (c) $2^{r-1}/r>c_0g/m$, i.e. $r\ge\log_2\frac gm+O(\log\log m)$. In the window's top range $m^2\le g<m^{2+\epsilon}$ this lies between $\log_2m$ and $(1+\epsilon)\log_2m$; "about $(1+\epsilon)\log_2m$" is its upper end (F8). Generator-wise: fails at every width once $g\ge m(c-1)/c_0$, in particular for $g\ge m^2/c_0$. Correct.

**Scope of the barrier (precision, F8).** What is proved is a count for a specific *proof format*:
- moves of the form $\langle0^S|\Pi_G$ with $G$ a forest group; general abelian $G$ is the line's SKETCH remark, and moves with non-symmetric Cliffords entangling $S$ with the rest are not covered;
- gains counted as **certified Pauli-kills**. The restriction kills ($0\ne\Pi_Gt\in\mathrm{Loc}_S$, budgeted by S38985) and non-kill dimension drops (dependences among the $M_Gb$, which SML$^{\rm loc}$ counts) are outside the count;
- (c) concerns Theorem CC certificates. Lemma P certificates whose spanning-tree bound comes from elsewhere are capped only by (b).

Within this format the statements are right. The line's §2.3 wording "no combination of single-Pauli cluster certificates proves SML$^{\rm loc}$" should name the format.

**The pair-cluster heuristic, re-derived.** Elements $h\in G_0$ (zero $X$-part on $S$) contribute $\langle0^S|h\Phi_c=\phi_h h''\Phi_{c-r}$, with $h''$ the part of $h$ off $S$; $h\mapsto\chi(h)\phi_hh''$ is a homomorphism. So validity requires the projector $|G_0|^{-1}\sum_{G_0}\chi(h)\phi_hh''$ to fix $\Phi_{c-r}$, i.e. every $\chi(h)\phi_hh''$ fixes it. For $c-r\ge3$ the Pauli symmetries of $\Psi\otimes W_{c-r}$ are generated, up to phases, by the block parities. A Pauli fixing a product fixes each factor up to scalars; $X^vW_l\propto W_l$ forces $v=0$ for $l\ge3$; $Z^uW_l\propto W_l$ forces $u\in\{0,1^l\}$. Independently chosen pair Paulis (one certificate per pair) violate this in general, because their cycle products have arbitrary off-$S$ parts. A valid spanning-tree group contains one class for every nonzero even pattern on $S$, so all $\binom r2$ pair patterns occur among its $2^{r-1}-1$ classes; $2^{r-1}-1\ge\binom r2$, with equality iff $r\le3$. So the heuristic is not a move and undercounts the coherent one. The resulting threshold is logarithmic. **Correct.** "Logarithmic" is a *necessary* width for certificate proofs, not evidence that such a move exists.

Verdict: **S38986 Correct** (Statement); title/Description/§2.3 scope fixes F8.

### 1.6 Sections 1.5 and 2 of the line (fine scale, obstruction)

- *Lower bound $1$ per stage (re-derived).* At a partial block with $f(c)<cg$ (always, for $c\ge3$), block reach gives $u$ with $\sigma_u\ge2$, and an R5 move with a Pauli of $u$'s stabilizer group whose $X$-part restricts to $e_a+e_b$ kills $u$ (S38760, $k_N=0$). Correct. The line's "valid since $f(c)\le\frac{mg}2$" should read "$f(c)<cg$" (F8; harmless).
- *Upper bounds.* $f(c)-f(c-r)\le\lceil r/2\rceil g$ (re-derived from $W_c=W_{c-2}|00\rangle+|0^{c-2}\rangle(|01\rangle+|10\rangle)$ and $W_c=W_{c-1}|0\rangle+|0^{c-1}\rangle|1\rangle$) and $\le\Delta_c$ at a stall (LC with $f(c-r)\ge g$). Correct.
- *Fine-scale tautology (re-derived).* At a TG$'$ stall, greedily chosen good $c_1>c_2>\dots$ have disjoint drop intervals, each drop $\ge c_0g/m$, total $<\delta g$. So fewer than $\delta m/c_0$ are chosen, and every good $c$ lies within $r_0$ of a chosen one: at most $\delta r_0m/c_0$ good $c$. Correct. The conclusion (a span-level barrier at stalls is the contrapositive of the target, not evidence) is right and is the fine-scale analogue of S38721.
- *Tests.* Products: correct (pair terms in $V^{\ne}$, equality in S38985(2)). $T\otimes T$: correct (§1.3). Mod-4 imitator: $\langle0^S|f_4=f_4$ on $c-r$ qubits (restriction keeps weight classes), so zero restrictions are $f_4$-blind. $s_{11}f_4=\sum_{|y|\equiv3(4)}|y\rangle\ne0$ once $c-2\ge3$, so R5 validity reads block weight $5$ (the first weight where $f_4$ and $W$ differ on the slice $x_{ab}=11$). Correct.
- *§2.2(i).* The localization kernel $K_{ab}(0,\cdot)=\mathrm{Loc}_{\{a,b\}}$ has a unit part supported on $\{a,b\}$ *plus* a part in $Z(V)$. The line describes only the first (F7).
- *§2.1 restatement checks*: correct, sharpened in §1.1 above.
- *Overall.* The line proves no growth, and claims none. Its one new finishing statement (PBIL$_\eta$) is a genuine, modest weakening of PBIL. Its structural results (S38984–S38986) are correct bookkeeping about which moves exist and what certificate proofs could reach. The headline phrases need the scope fixes F6–F8.

### 1.7 What PBIL$_\eta$ adds over PBIL, and the smallest open statement

PBIL$_\eta$ is the smallest finishing statement of the line, and I found nothing smaller in the same per-stage format. Weakening "every stalled $c$" to "some chain" gives TG$'$ itself, since the drop along a chain from $m$ to below $\frac m2+1$ is exactly $f(m)-f(b_s)$. Its two real gains:
- (a) a fresh *stalled* optimal span at every stage;
- (b) witnesses are automatically short: $r<\eta m/c_0$. So for $\eta\ll c_0$ the conjecture is a moderate-width law without being stated as one, and SML$^{\rm loc}$ adds nothing beyond PBIL$_\eta$'s move form unless $r_0<\eta m/c_0$.

## 2 Verdicts table

| card | verdict | note |
|---|---|---|
| S38980 (PBIL$_\eta$, conj.) | **Correct** | per-stage rank law, not a witness form; weaker than PBIL; witnesses forced to $r<\eta m/c_0$ (unremarked gain); Description F1, F2 |
| S38981 (PBIL ⇒ PBIL$_\eta$ ⇒ TG$'$) | **Correct** | telescoping, ranges $1\le r\le c-1$, $b_s\ge1$, $\delta=\min\{\eta,c_0/4\}$, $m_0'=\max(m_0,4)$ re-derived |
| S38982 (SML$^{\rm loc}$, conj.) | **Wrong as stated** (technical) | "$r_0:\mathbb N\to\mathbb N$ with $2\le r_0(m)\le\frac m4$" is unsatisfiable for $m\le7$; superseded by **S39100**; restatement checks 2, 3 imprecise/vacuous; flat-stretch (low-slope) risk real |
| S38983 (SML$^{\rm loc}$ ⇒ PBIL$_\eta$) | **Correct** | as an implication (vacuous as written); live link is **S39101** |
| S38984 (width-two normal form) | **Correct** | Statement exact; parity WLOG valid in the existence direction via S38680(3), not (4); "every width-two move" overclaims (F5, F6) |
| S38985 (unit-slice conservation) | **Correct** | averaging $\le rf(c)/c<2(1+\eta)rg/m$ re-derived; budget is for unit parts only (F7) |
| S38986 (forest group moves) | **Correct** | validity, kernel containment, kill criterion, R5 kill bound, CC threshold $\pi_u>96\sqrt K$, widths re-derived; pair-cluster heuristic correctly ruled out; scope of the certificate barrier to be named (F8) |

No result of the line is refuted. PBIL$_\eta$, SML$^{\rm loc}$ (as S39100) and TG$'$ remain open.

## 3 Fixes

- **F1** (S38980 Description). "Their proofs use only $\langle e_i|_C(\Psi\otimes W_c)=\Psi$" is true for S38609(a),(b),(d) and S38683 items 1, 2, 4. S38609(c) and S38683 items 3, 5, 6 also use $\Pr[\sigma\perp W_c]\le\frac{40}c$. Write: "S38609 and S38683 hold with $m$ replaced by $c$ (so $\frac{40}m$ becomes $\frac{40}c\le\frac{80}m$)". The phrase "a factor about $m$ lower" holds for $r=O(1)$; in general the ratio is $\eta m/(c_0r)$ against the bound $\eta g$.
- **F2** (S38980 Description, appendable). Add four points.
  - At a partial-block stall every witness has $r<\eta m/c_0$.
  - Two-sided position: PBIL$_\eta$ ⇒ $f(c)\ge\min\{1+\eta,1+c_0(c-\frac m2-1)/m\}g$ for all $c\in[\frac m2+1,m]$; half-block growth ⇒ PBIL$_\eta$, vacuously.
  - TG$'$ does not imply PBIL$_\eta$ even as a condition on functions ($f=g$ up to $\frac34m$, then a jump to $2g$).
  - History: "refereed by `13-referee-10.md`: Correct".
- **F3** (S38981). History only: "refereed by `13-referee-10.md`: Correct". Add `related: S39101`.
- **F4** (S38982). Set `superseded_by: S39100`. History: "refereed by `13-referee-10.md`: the Statement asks for $r_0:\mathbb N\to\mathbb N$ with $2\le r_0(m)\le\frac m4$, impossible for $m\le7$; corrected quantifier in S39100; restatement check 2 compares the demand with the upper bound $\eta g$, not with $\Delta_c$; check 3 is vacuous (no stalls under product optimality); 'flat stretches' means stretches of slope $<c_0g/m$."
- **F5** (citations). Replace "S38680(4)" by "S38680(3)":
  - in `10-shared-moves.md` §1.0 (parity choice) and §1.2 proof (3);
  - in S38984's Description;
  - in S38985's proof of (4), where the proof is self-contained anyway.

  Add to §1.0: "WLOG in the existence direction: a good pair $(\Pi^{\rm odd}V,M)$ yields $(V,M\Pi^{\rm odd})$; the normal form describes parity-projected spans only."
- **F6** (scope of S38984). In the line's Status and §2, the README row and S38984's Description, replace "every width-two move is a twisted pair relation" with "every width-two move of the R5/bra class (one Pauli projection or one two-qubit stabilizer bra, with parity corrections, Cliffords on $C'\cup R$ and symmetries of $\Phi_c$) is a twisted pair relation". Classifying all admissible width-two moves is open.
- **F7** (scope of S38985). In the line's Status, the README and §1.3 Reading, replace "all restriction-type kernels share one budget" with "the unit parts of restriction-type kernels share one budget; their $Z(V)$-parts (each $\le\Delta_c$) do not". For products write $B=\dim V=\frac c2g$, and $=f(c)$ only under product optimality. In §2.2(i) the localization kernel is unit part plus $Z$-part.
- **F8** (scope of S38986 and of §1.4, §1.5, §2.3).
  - The certificate barrier covers forest-group moves $\langle0^S|\Pi_G$ (general abelian $G$: SKETCH) with gains counted as certified Pauli-kills. Restriction kills and non-kill dimension drops are outside it. Case (c) concerns Theorem CC certificates.
  - A move needs $r\le c-1$.
  - CC certifies only its centre already at $g\ge(m/96)^2$, not only at the top.
  - Case (c) needs a width between $\log_2m$ and $(1+\epsilon)\log_2m$ on $m^2\le g<m^{2+\epsilon}$.
  - §1.5's "valid since $f(c)\le\frac{mg}2$" should read "$f(c)<cg$".
- **F9** (S38983). `related`: add S39100, S39101. History: "refereed by `13-referee-10.md`: Correct as an implication; vacuous because S38982 is unsatisfiable as written; the live link is S39101."
- **F10** (README, line 10 row). Append: "Referee 13: S38980, S38981, S38983–S38986 correct (scope fixes F5–F8); S38982 wrong as stated (quantifier on $r_0$), superseded by S39100, with S39100 ⇒ S38980 in S39101; PBIL$_\eta$ witnesses satisfy $r<\eta m/c_0$."

## 3 Fixes

## Hand-back

Referee 13 of line 10 (shared moves): `attacks/round59-bk-star/13-referee-10.md`. All proofs re-derived by hand; no Bash, no numerics, nothing 2-adic, no ledger edits.
- **Correct:** S38980, S38981, S38983 (implication), S38984, S38985, S38986. No Statement among these is wrong.
- **S38981 re-derived.** PBIL ⇒ PBIL$_\eta$ ⇒ TG$'$ with $\delta=\min\{\eta,c_0/4\}$, $m_0'=\max(m_0,4)$. Chain $b_{i+1}=b_i-r_i\ge1$; at the first $b_s<\frac m2+1$, $g\le f(b_s)<K-\frac{c_0}4g$.
- **PBIL$_\eta$ is a per-stage law, not a witness form** (unlike S38721): the single-stage demand is compatible with the stall. It is strictly weaker than PBIL, and TG$'$ does not imply it. New observation: at a partial-block stall every witness has $r<\eta m/c_0$, so the TG$'$-like large-$r$ end of PBIL is excluded automatically.
- **S38982 Wrong as stated (technical).** No $r_0:\mathbb N\to\mathbb N$ with $2\le r_0(m)\le m/4$ exists ($m\le7$). Superseded by S39100. S39101 gives S39100 ⇒ PBIL$_\eta$. Its restatement check 2 compares the demand with $\eta g$, not $\Delta_c$; check 3 is vacuous (no stalls under product optimality).
- **Flat-stretch risk confirmed.** A staircase $f$ (steps $2r_0$, jumps $\lceil 2c_0r_0g/m\rceil$) satisfies PBIL$_\eta$ and all known constraints on $f$, and fails SML$^{\rm loc}$. The risk is low slope ($<c_0g/m$), not literal flatness; $f(c)-f(c-2)\ge1$ always (S38760, $k_N=0$).
- **S38984.** Statement exact. Checked by hand at $c=3$ ($V=\mathrm{span}\{W_3,|111\rangle\}$, kernel $s_+$ under $X_1X_2$) and at $c=4$ (two optimal spans). The parity WLOG is valid in the existence direction only, via S38680(3) (the line cites (4)). "Every width-two move" should read "every move of the R5/bra class".
- **S38985.** Conservation and the averaging bound $rf(c)/c<2(1+\eta)rg/m$ re-derived. The budget covers unit parts only: the $Z(V)$-parts ($\le\Delta_c$ each) are not shared. Full for W, empty for $T\otimes T$: correct.
- **S38986.** Validity (forest independence, even $X$-weight $\ge2$), kernel containment, the kill criterion via $\|\Pi_Gt\|^2$, the R5 kill bound and the arithmetic were re-derived. The CC threshold $\pi_u>96\sqrt K$ holds also with S36900's $\Lambda^\#$ (NORM-BASED), and already at $g\ge(m/96)^2$. Widths: $\log_2(g/m^2)+O(\log\log)$ element-wise; $\log_2(g/m)$, i.e. between $\log_2m$ and $(1+\epsilon)\log_2m$, with CC certificates. The pair-cluster heuristic is correctly excluded: cycle products must act as signed block parities off $S$. The barrier covers certified Pauli-kills of forest-group moves only.
- Fixes F1–F10 (§3): Descriptions, citation S38680(4)→(3), scope wording in Status/README, History lines, `superseded_by: S39100` on S38982.
- New cards in `attacks/round59-bk-star/cards-13/`:
  - `S39100-Conj-SML-loc-corrected-bounded-width-move-law-at-partial-block-stalls.md`
  - `S39101-SML-loc-corrected-implies-PBIL-eta.md`
- Ids S39102–S39129 unused. PBIL$_\eta$, SML$^{\rm loc}$ (S39100) and TG$'$ remain OPEN.
