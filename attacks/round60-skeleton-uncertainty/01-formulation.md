# Round 60, line 01: formulation, reduction, calibration

Status: done (S39400–S39409). Neither the goal nor TG$'$ is proved, and the window is unchanged.
- SUP is formulated in absolute form (S39405 ⇒ S0023 with QUP, reduction S39406) and relative form (S39407 ⇒ TG$'$ with QUP, reduction S39408). Both reductions are proved; the exponent needed is $\gamma<\frac1{2a}$, so $\gamma<\frac12$ at compression exponent $a=1+o(1)$.
- **Point reduction (S39401, proved):** support uncertainty is exactly the AND case, $A\le U\le A+1$, and restriction keeps effective counts. Flat-relative uncertainty for stabilizer terms is S39402.
- Calibration (S39403, proved): count forms are false at $J=1$; compression is false at $J\le2$; a support argument must control every term.
- Restatement verdict: SUP = QUP (direction 2, equivalent to AND, implied by S0067 via S39409) ∧ a W-specific compression (CMP). CMP$_{\rm stall}$ is TG$'$ modulo QUP. **Direction 1 does not separate from direction 2.**

## 0 Inputs read

- Brief `00-brief.md` (all), round 59 `README.md` (Outcome and line records), `ledger/README.md`, `ledger/TEMPLATE.md`, `ledger/FRONTIER.md` (head), `ledger/INDEX.md` (rows S0060–S0099, S2260–S2343, S32800–S32896, S37974–S39268).
- Cards read in full: S0067, S0302, S2301, S2303, S2306, S36660, S38018, S38190, S38253, S38470, S38721, S39264. Rows only (INDEX titles): S38251, S38252, S38330, S38411, S38440, S38471, S38609, S38850, S39024, S39220, S39222, S37853.
- `attacks/round39-fullsupport/README.md` (S4481, S4484, S4532 readings).
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`, round 51 files (its cards are not in the ledger).

Notation. $O\subseteq\mathbb F_2^m$ is the odd-weight coset, $E$ the set of units, so $\mathrm{supp}\,W_m^{\otimes J}=E^J\subseteq O^J$. A *stabilizer function* is a stabilizer state viewed as a function on $\mathbb F_2^n$; its support $A_t$ is an affine subspace. $\mathrm{ph}_D$, $\mathrm{def}_D$, $A(s)$, $U(s)$ and $K^D_{\rm eff}$ are defined in S39400 (§1.1). $\Lambda$ is the function of S36660, $\Lambda(N)=N^{1/2+o(1)}$.


## 1 Claims

### 1.1 Definitions (S39400)

For an affine subspace $D\subseteq\mathbb F_2^n$, $d=\dim D$, a *phase on $D$* is a function that, in affine coordinates $D\cong\mathbb F_2^d$, is a full-support stabilizer state of $d$ qubits up to a scalar ($i^{a(y)}$, $a$ a $\mathbb Z_4$-quadratic form). For $g:D\to\mathbb C$, $g\ne0$:
- $\mathrm{ph}_D(g)$ is the least number of phases on $D$ whose span contains $g$;
- $\mathrm{def}_D(g)=d-\log_2|\mathrm{supp}\,g|$ (the support deficit);
- $A(s)=\max\{\ell:\mathrm{fs}(|0^\ell\rangle)\le s\}$ (the AND function), $U(s)=\sup\{\mathrm{def}_D(g):\mathrm{ph}_D(g)\le s\}$ (the uncertainty function), over all $n$, $D$, $g$.
- For a finite family $T$ of stabilizer functions, $K^D_{\rm eff}(T)=\sum_{t\in T,\,A_t\cap D\ne\emptyset}2^{\,d-\dim(A_t\cap D)}$ (effective count on $D$).

S2303(2) is $U(s)\le12\sqrt{s\log_2(2s)}$; S2303(3) is $A(s)\le12\sqrt{s\log_2(2s)}$; S4532 gives $A(7^t)\ge6t$; and $A(s)\ge\lfloor\log_2s\rfloor$ always.

### 1.2 Point reduction (S39401), PROVED

**Theorem.** (i) For every $D$ and $g\ne0$ there is an affine $L\subseteq D$ of dimension $\ell=\lfloor\mathrm{def}_D(g)\rfloor$ with $|L\cap\mathrm{supp}\,g|=1$. Hence $\mathrm{fs}(|0^{\ell}\rangle)\le\mathrm{ph}_D(g)$, so $\mathrm{def}_D(g)<A(\mathrm{ph}_D(g))+1$, and $A(s)\le U(s)\le A(s)+1$ for all $s\ge1$. (ii) If $g=\sum_{t\in T}c_tt|_D$ for stabilizer functions $t$, then $\mathrm{ph}_D(g)\le K^D_{\rm eff}(T)$, and the $L$ of (i) has $K^L_{\rm eff}(T)\le K^D_{\rm eff}(T)$.

*Proof.* (i) Let $S=\mathrm{supp}\,g$, $L$ a uniformly random $\ell$-dimensional affine subspace of $D$, $X=|L\cap S|$. Then $\mathbb EX=|S|2^{\ell-d}=2^{\ell-\mathrm{def}}\in(\frac12,1]$, and since $\Pr[x,y\in L]=2^{\ell-d}\frac{2^\ell-1}{2^d-1}<2^{2(\ell-d)}$ for $x\ne y$, $\mathbb E[X(X-1)]<(\mathbb EX)^2$. The pointwise inequality $\mathbf 1[X=1]\ge X-X(X-1)$ (check $X=0,1,\ge2$) gives $\Pr[X=1]>\mathbb EX-(\mathbb EX)^2\ge0$. Restriction of a phase on $D$ to $L$ is a phase on $L$ (restriction of a full-support stabilizer state to an affine subspace is a full-support stabilizer state on it), so $g|_L=c\,\delta_p$, $c\ne0$, is a combination of $\mathrm{ph}_D(g)$ phases on $L\cong\mathbb F_2^\ell$; translating $p$ to $0$ is a Clifford. So $\mathrm{fs}(|0^\ell\rangle)\le\mathrm{ph}_D(g)$, i.e. $\lfloor\mathrm{def}_D(g)\rfloor\le A(\mathrm{ph}_D(g))$, giving $U(s)\le A(s)+1$; $A\le U$ is the case $g=\delta_0$. (ii) $t|_D$ is a stabilizer function on the flat $F=A_t\cap D$; in coordinates with $F=\{y_1..y_c=\text{const}\}$ its phase extends to $D$ by ignoring $y_1..y_c$, and $\mathbf 1_F$ is $2^{-c}$ times a sum of $2^c$ characters, so $t|_D$ is a combination of $2^c$ phases on $D$. For $L\subseteq D$ with $A_t\cap L\ne\emptyset$: $\dim L-\dim(A_t\cap L)\le d-\dim(A_t\cap D)$ because $\dim(A_t\cap L)\ge\dim(A_t\cap D)+\ell-d$. $\square$

*Reading.* The support form of the uncertainty principle **is** the AND case, for all phase sums: any improvement of the exponent of S2303(2) is an improvement for $\delta_0$ and conversely. The same restriction keeps effective counts, so for any class of stabilizer families closed under restriction to flats, support uncertainty in that class reduces to a point $\delta_p$ on a flat of dimension $\lfloor\mathrm{def}\rfloor$. For a W tower the restricted identity reads $\sum_tc_tt|_L=c\,\delta_p$ with $L$ of codimension about $J\log_2m$ in $O^J$: the identity off $L$ is discarded. A skeleton uncertainty principle that beats AND must therefore use the identity on many flats at once (guidance for lines 03, 04). Novelty unchecked (elementary random restriction, as in S36660).

### 1.3 Flat-relative uncertainty (S39402), PROVED

**Theorem.** If $g=\sum_{j=1}^Nc_jg_j\ne0$ on $\mathbb F_2^n$ with stabilizer functions $g_j$ supported on affine subspaces of dimension $\ge d$, then $\log_2|\mathrm{supp}\,g|>d-\Lambda(N)-1$.

*Proof.* Let $\ell=\lfloor\mathrm{def}(g)\rfloor$; it suffices that $G:=d+\ell-n\le\Lambda(N)$. If not, $G>\Lambda(N)\ge8$, so $\ell\ge9$. Take $L$ from S39401(i), $g|_L=c\,\delta_p$. Each nonzero $g_j|_L$ lives on $A_j\cap L$, of dimension $\ge d+\ell-n=G$. Identify $L\cong\mathbb F_2^\ell$ with $p=0$ (a Clifford). Walsh transform: $1=\sum_jc_j'\hat g_j$ on $\mathbb F_2^\ell$, and $\hat g_j$ is a stabilizer function whose invariance space $\{w:\hat g_j(u+w)=\hat g_j(u)\ \forall u\}=\{w\in V_j^\perp:w\cdot a_j=0\}$ ($A_j\cap L=a_j+V_j$) has dimension $\le\ell-G$. This is S36660(a) with $C=\mathbb F_2^\ell$, $I$ all coordinates, $\lambda=-1$ and at most $N$ pieces, so $G\le\Lambda(N)$, a contradiction. $\square$

This is S36660's dual form moved from $\delta_0$ to arbitrary targets. *A-form* (SKETCH): S36660's proof uses S2303(2) once, as "$\lambda2^x\delta_0$ is a combination of $s_N$ phases, so $x\le12\sqrt{s_N\log_2(2s_N)}$" (its Description). Replacing that step by $x\le A(s_N)$ gives the theorem with $\Lambda_A(N)=8+\log_2N+A(s_N)$, $s_N=N2^{1+\sqrt{2\log_2(16N)}}$.

### 1.4 Calibration of absolute forms (S39403), PROVED

**Proposition.** (a) *Count forms are false.* $W_m$ has a decomposition $T$ into $\lceil m/2\rceil$ stabilizer states of dimension $\le1$ (pairs $e_{2i-1}+e_{2i}$, and $e_m$ if $m$ is odd), while $\mathrm{def}_O(W_m|_O)=m-1-\log_2m$. So no inequality $\mathrm{def}_D(\Phi|_D)\le C|T|^\gamma$ with $\gamma<1$ holds for all decompositions $T$ of $\Phi=W_m$ at $D=O$, $m$ large. In particular the brief's "$K\gtrsim(mJ-J\log_2m)^{1/\gamma}$" is false at $J=1$ when $K=|T|$ counts stabilizer terms; it holds (by S39401) only with $K=K^{O^J}_{\rm eff}$.
(b) *Low-dimensional terms make the effective count exponential.* If every term of a decomposition $T$ of $\Phi$ has $\dim A_t\le e$, then $K^D_{\rm eff}(T)\ge2^{\mathrm{def}_D(\Phi|_D)-e}$ for every affine $D$ with $\Phi|_D\ne0$ (some term meets $D$, and $\dim D\ge\mathrm{def}_D$). For the product decompositions of $W_m^{\otimes J}$ ($e=J$, $|T|=\lceil m/2\rceil^J$): any compression "$\mathrm{def}_D\ge m^\theta$ and $K^D_{\rm eff}(T)\le|T|^{a}$" fails for large $m$ at $J\le2$, for all $\theta,a>0$, although $|T|\le m^2/4+m$ is below the cap.
(c) *Mixed codimensions carry deficit one per term.* $\delta_0=\mathbf 1_{\mathbb F_2^n}-\sum_{i=1}^n\mathbf 1_{A_i}$, $A_i=\{x_1=\dots=x_{i-1}=0,\ x_i=1\}$ of codimension $i$. For each $c$, the terms of codimension $\le c$ have $K^{\mathbb F_2^n}_{\rm eff}=2^{c+1}-1$, the other $n-c$ terms are uncontrolled, and $\mathrm{def}(\delta_0)=n$. So any valid bound $\mathrm{def}(g)\le\Phi(K_{\rm eff}\text{ of the controlled terms})+\beta\cdot\#\{\text{uncontrolled terms}\}$ needs $\beta\ge1-\Phi(1)/n$ (take $c=0$).

*Consequence for stalls* (SKETCH reading of (c)). The forced structure controls *most* terms (S38440: all but a $\delta/\eta$ fraction serve $(1-\eta)m$ slices), leaving up to $\delta K/\eta\gg n$ uncontrolled terms. A support argument must control **every** term that meets the domain; this is built into the compression cards below.

(d) *Deficit on the common complete set.* On $D=\prod_b(\text{odd part of }\mathbb F_2^{U_b})$ with $|U_b|=u$, $\mathrm{def}_D(W^{\otimes J}|_D)=J(u-1-\log_2u)$. With the common complete set of S39222 ($u=\Theta(1/\delta)$) and $J=O(\log m)$ this is $O(\delta^{-1}\log(1/\delta)\log m)$, so by S39401 the support route certifies at most $A^{-1}$ of that, polylogarithmic in $m$, on jointly complete coordinates. PROVED (arithmetic).

### 1.5 The exponent: QUP$_\gamma$ (S39404), S0067 ⇒ QUP (S39409), and what QUP alone buys

**QUP$_\gamma$** (OPEN, card S39404): there are $\gamma<\frac12$, $C$ with $\mathrm{def}_D(g)\le C\,\mathrm{ph}_D(g)^\gamma$ for all $D$, $g\ne0$. By S39401 it is equivalent to $A(s)\le C's^\gamma$, i.e. $\mathrm{fs}(|0^\ell\rangle)\ge(\ell/C')^{1/\gamma}$: the AND case of line 05, superquadratic. Restatement check: it is direction 2 itself, not W-specific; it is not implied by any card I found; S2303 is its $\gamma=\frac12+o(1)$ case.

**S0067 ⇒ QUP** (PROVED, S39409). A positive answer to S0067 at $\epsilon<\frac12$ gives $\Gamma_p(\lceil p^\epsilon\rceil)\le\frac18$. If $\mathrm{fs}(|0^\ell\rangle)\le p$ with $\ell\ge\lceil p^\epsilon\rceil$, restricting to a $\lceil p^\epsilon\rceil$-dimensional subspace through $0$ puts $\delta_0$ in the span of $p$ phases on that flat, so $\Gamma_p=1$. Hence $A(p)<\lceil p^\epsilon\rceil\le2p^\epsilon$ and QUP holds with $\gamma=\epsilon$ (S39401).

**QUP alone moves the bottom of the window, not the top** (SKETCH). In S38470 the per-block increment at a stagnating step is $K-g\ge m^2/(32D)$ with $D=\Theta(\Lambda(K)\log m)$. If every use of S2303(2) in the chain S37700 → S37384 → S36660/Lemma Q is through $A$ (true for S36660 by its Description; not checked for Lemma Q), then QUP$_\gamma$ gives $D=K^{\gamma}2^{O(\sqrt{\log mK})}$ and hence TG$'$ wherever $\chi(W_m^{\otimes j})\le m^{2/(1+\gamma)}2^{-C\sqrt{\log m}}$: the window shrinks to $[m^{2/(1+\gamma)-o(1)},m^{2+\epsilon})$. At $\gamma=\frac12$ this is S39260's $m^{4/3}$. As $\gamma\to0$ the bottom only tends to $m^2$, because each block adds at most $\lfloor m/4\rfloor m$ (the per-block cap, S37853). **The top of the window needs a global statement:** S39405 or S39407.

### 1.6 Absolute form: SUP$^{\rm abs}$ = QUP ∧ CMP$_{\rm abs}$ (S39405, S39406)

By §1.4 a skeleton uncertainty principle on $W_m^{\otimes J}$ cannot count stabilizer terms (a), and in effective-count form it is implied by QUP (S39401) and says nothing about $\chi$ unless the effective count is controlled by $|T|$. The W-specific half is therefore a compression statement.

**CMP$_{\rm abs}$** (OPEN, S39405). There is $\epsilon_1\in(0,1]$ such that for every $\epsilon\in(0,\epsilon_1]$ there are $\eta\in[0,\frac\epsilon2)$, $J:\mathbb N\to\mathbb N$ with $1\le J(m)\le m^\eta$, $\zeta:\mathbb N\to[0,\infty)$ with $\zeta(m)\to0$, and $m_0$, such that for $m\ge m_0$ every decomposition $T$ of $W_m^{\otimes J(m)}$ into stabilizer states with $|T|<m^{2+\epsilon}$ has an affine $D\subseteq\mathbb F_2^{mJ(m)}$ with $W_m^{\otimes J(m)}|_D\ne0$, $\mathrm{def}_D(W_m^{\otimes J(m)}|_D)\ge m$ and $K^D_{\rm eff}(T)\le m^{\zeta(m)}|T|$.

**Reduction** (PROVED, S39406): QUP$_\gamma$ ∧ CMP$_{\rm abs}$ ⇒ S0023. Proof: choose $\epsilon\le\epsilon_1$ with $(2+\epsilon)\gamma<1$. If $T$ decomposes $W_m^{\otimes J(m)}$ with $|T|<m^{2+\epsilon}$, then with $D$ from CMP and S39401, $m\le\mathrm{def}_D<A(K^D_{\rm eff})+1\le C'(m^{\zeta}|T|)^\gamma+1<C'm^{(2+\epsilon+\zeta)\gamma}+1<m$ for large $m$. So $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ for large $m$, $J(m)\le m^\eta$, $\eta<\frac\epsilon2$, and the height lemma S38018 gives S0023. $\square$ With compression exponent $a$ ($K_{\rm eff}\le|T|^a$) the same proof needs $\gamma a<\frac12$; **the exponent needed is $\gamma<\frac1{2a}$**, i.e. $\gamma<\frac12$ at $a=1+o(1)$, matching the brief.

Checks. (1) Calibration: by S39403(b) CMP$_{\rm abs}$ forces $J(m)\ge3$ for large $m$ (at $J\le2$ product and pair decompositions lie below the cap). At $J\ge3$, $\lceil m/2\rceil^J\ge m^{2+\epsilon}$ for $\epsilon<1$ and large $m$, so products are excluded by the size hypothesis. (2) The threshold $\mathrm{def}_D\ge m$ cannot be met by one sparse block: for full-support $\Psi$, $\mathrm{def}_D(W_m\otimes\Psi)=\dim F-\log_2|F\cap E|\le m-1$, $F$ the projection of $D$ to the block. So CMP is tower-specific and not base-uniform (S39264 does not apply). (3) It holds vacuously when $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$, e.g. under TG$'$ (S38191's proof reaches $m^{2+\epsilon}$ at $J=O(\log m)$). Under QUP it is equivalent to that tower bound. It is **the tower bound modulo direction 2**, not a restatement of it, because QUP is open.

### 1.7 Relative form: SUP$^{\rm rel}$ = QUP ∧ CMP$_{\rm stall}$ (S39407, S39408)

A stall step is as in S38721: $m\ge m_0$, $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, $\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

**CMP$_{\rm stall}$** (OPEN, S39407). There are $\delta\in(0,1]$ and $\epsilon_1\in(0,1]$ such that for every $\epsilon\in(0,\epsilon_1]$ there are $\zeta(m)\to0$ and $m_0$ such that at every stall step $(m,j)$ with these constants some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ has an affine $D$ with $W_m^{\otimes(j+1)}|_D\ne0$, $\mathrm{def}_D\ge m$ and $K^D_{\rm eff}(T)\le m^{\zeta(m)}|T|$.

**Reduction** (PROVED, S39408): QUP$_\gamma$ ∧ CMP$_{\rm stall}$ ⇒ TG$'$ (S38190) ⇒ S0023 (S38191). Same inequality chain as §1.6 at the stall step, with $|T|<m^{2+\epsilon}$, gives a contradiction for large $m$. So there are no stall steps, which is TG$'$ with $(\delta,\epsilon,m_0)$. The same proof at PG-stalls (factor $1+cm^{-\theta}$, heights $\le m^\theta\log_2^2m$) gives PG$_\theta$ (S38299) from the PG analogue of CMP$_{\rm stall}$ (SKETCH, not carded).

Checks. (1) Calibration: $(m,1)$ is never a stall step for large $m$ (S38721(iv)), so CMP$_{\rm stall}$ is vacuous at heights 1, 2 and passes S39403(a),(b) automatically. (2) **S38721 check.** CMP$_{\rm stall}$ is a stall-form statement with a structural conclusion. TG$'$ at $(\delta,\epsilon_1)$ implies it vacuously (a stall at $\epsilon\le\epsilon_1$ is a stall at $\epsilon_1$), and under QUP$_\gamma$ it is equivalent to TG$'$. So it is TG$'$ modulo direction 2, as every stall-form statement must be. It is not a restatement while QUP is open. (3) The relative form must be global (deficit read over all $j+1$ blocks): per-block forms stop below $m^2$ (§1.5).

### 1.8 Which hypotheses an absolute form may assume (decision)

Allowed, because every decomposition below the cap maps to one that satisfies them with no more terms, or every optimal one satisfies them:
- (H1) terms supported in $O^J$: parity projection $\prod_b\frac12(I-Z^{C_b})$ fixes $W_m^{\otimes J}$ and is admissible. $K^D_{\rm eff}$ for $D\subseteq O^J$ sees only $t|_D$, so (H1) is free.
- (H2) block symmetry: block permutations fix the target, so statements may be symmetrized over blocks.
- (H3) termwise re-encoding by block-local Clifford symmetries of $W_m$ (permutations, CZ networks, $S^{\otimes m}$). These preserve $Z$-supports, so they do not change $K^D_{\rm eff}$ up to permuting $D$.
- (H4) at a stall step only (relative form): for **every** block $b$, every optimal $T$ is a decomposition of $W_m^{(b)}\otimes\Psi_b$ with $\Psi_b\cong W_m^{\otimes j}$ and the same excess $\Delta<\delta\chi(W_m^{\otimes j})$. So S38251, S38252, S38440, S39220, S39222, S38609 hold on every block simultaneously (PROVED: block symmetry, as in S38850).

Not allowed: near-fullness or entanglement at heights 1, 2 (the pair and product decompositions violate them, and $(m,1)$ is a high step); "most terms" substituted for "every term" in a compression (S39403(c)).

### 1.9 Restatement checks of the open cards (S39404, S39405, S39407)

- **S38253.** (ii) is the case $\gamma=\frac12$: the reductions need $(2+\epsilon)\gamma a<1$, which fails at $\gamma=\frac12$, $a\ge1$; consistent with the cap. (i) The twisted family $t_\pi$ is support-entangled: $\mathrm{supp}\,t_\pi$ is the graph of $\pi$, of codimension $m$ in $C\times R'$, so each $t_\pi$ contributes $2^m$ to $K_{\rm eff}$ on any domain containing $O_C\times\mathbb F_2^{R'}$. CMP asserts that such support twisting is absent or cheap at stalls; kill counts and CMP fail on the same family. Not a restatement.
- **S38721.** CMP$_{\rm stall}$ is vacuous under TG$'$ and equivalent to TG$'$ under QUP (§1.7). CMP$_{\rm abs}$ likewise for the tower bound at height $J(m)$. QUP is base-independent and has no stall form.
- **S39264.** QUP is base-uniform and not about towers. With the transfer S0302 it gives nothing for $T$ through these reductions, because CMP is needed, and CMP's threshold $\mathrm{def}_D\ge m$ is unreachable over one $W$ block on a full-support base (§1.6 check (2)). No collision. A base-uniform CMP (one block, $T$-power base) would be UTG-type, goal strength for $T$, and is not proposed.
- **S38471.** The profile barrier constrains arguments that use only numerical relations among the $r_j$. CMP is a property of the terms (codimensions on a domain) and is not a profile relation. Not obstructed.
- **IR$'_m$ (S38411).** IR$'$ concerns Pauli coherence of re-signing families; CMP concerns $Z$-support codimension. Neither implies the other as far as I can see (SKETCH). An incoherent family of phase-entangled terms can satisfy CMP.
- **CG$_\theta$ (S39024).** CG relaxes the identity to weights $\le m^\theta$. CMP and QUP keep the exact identity on $D$, and the deficit reads all weights. $f_4$ has $\mathrm{def}_O(f_4)=1+O(2^{-m/2})$ against $m-1-\log_2m$ for $W_m$, so the support route separates $W$ from $f_4$ at once. It reads the vanishing at every non-unit point (all weights $\ge3$, including $\ge5$), which is the W-specific input round 59 asked for (mod-4 wall), and it is not a span-independent scalar, so S39063 does not apply. No implication either way.
- **S0067.** It implies QUP (S39409). QUP is the support/AND form, weaker than point capture. Not a restatement.

### 1.10 The calibrations of brief §1

- $\chi(W_m)=\lceil m/2\rceil$: kills count forms (S39403(a)). Effective forms pass, since $K^O_{\rm eff}\ge2^{m-2}\lceil m/2\rceil/2$ for the pair decomposition. CMP$_{\rm stall}$ is vacuous at height 1.
- $\chi(f_4)=2$: $f_4=\frac12(s_1+s_2)$ with $s_i$ full on $O$ (S39061), $K^O_{\rm eff}=2$ and $\mathrm{def}_O\approx1$: QUP passes; no compression of a $W$-decomposition can come from $f_4$-type terms.
- $\chi(T^{\otimes2})=\chi(T)$, skeleton span$\{TT,ZT\,ZT\}$ (S38608): full support, $\mathrm{def}=0$; the support route is blind to $T$-type absorption by design (W-specific, allowed).
- Product decompositions of $W_m^{\otimes J}$: $K^{O^J}_{\rm eff}=\lceil m/2\rceil^J2^{J(m-1)-J}$ or more, deficit $J(m-1-\log_2m)$: QUP passes. CMP fails for them, but they are above the cap for $J\ge3$ (S39403(b)).
- $\mathbb Z_q$-gons (S38373): products across $C\vert R$ grow by $\frac32$ (S38724), so they are no stall; CMP$_{\rm stall}$ is vacuous for them.
- $t_\pi$ (S38253(i)): see §1.9. It is the model of what CMP must exclude.

### 1.11 What CMP$_{\rm stall}$ needs against what a stall gives

- *Needed.* At $D=O^{j+1}$ (deficit $(j+1)(m-1-\log_2m)\ge m$), $K^D_{\rm eff}\le m^{\zeta}|T|$ forces **every** term meeting $D$ to have total codimension $<(2+\epsilon+\zeta)\log_2m$ in $O^{j+1}$: summed over $j+1=\Theta(\log m)$ blocks plus the cross-block support correlation. That is $O(1)$ per block on average, and the average of $2^{\rm codim}$ is $m^{o(1)}$. Smaller domains do not help unless missing units concentrate: on random sub-blocks of size $u\approx m/(j+1)$ the codimension scales down by the same factor as the deficit.
- *Known* (H4). Service count, PROVED: each unit slice is a decomposition of $\Psi$, so $\sum_t|S_t|\ge mg$ and $\sum_t(m-|S_t|)\le m\Delta<\delta mg$. So a term misses fewer than $\delta m$ units per block on average. The per-block codimension in $O$ is $|M_t|-\dim B_t$, between $\min(1,|M_t|)$ and $|M_t|$ (S39220). Nothing known bounds $\dim B_t$ from below or the support part of the entanglement. S38252 forces $\mathbb E2^{-r_t}$ small, i.e. entanglement $\ge$ a constant, of either type.
- *Gap.* From "fewer than $\delta m$ missing units per block on average" to "$O(1)$ codimension per block for every term". With an exponential AND bound ($A(s)\le C\log_2s$, open; $\mathrm{fs}(|0^n\rangle)\le7^{\lceil n/6\rceil}$ does not refute it) the needed codimension relaxes to $<m/C'$ per block for every term. That is the same order as near-fullness, but still "every term" (SKETCH).






## 2 Obstruction

**Smallest finishing statement on this route:** QUP$_\gamma$ (S39404) ∧ CMP$_{\rm stall}$ (S39407) ⇒ TG$'$ ⇒ S0023 (S39408, proved), or QUP$_\gamma$ ∧ CMP$_{\rm abs}$ (S39405) ⇒ S0023 (S39406, proved). Neither half finishes alone:
- QUP alone (any $\gamma>0$) moves the bottom of the window to $m^{2/(1+\gamma)}$ and never past $m^2$ (§1.5, SKETCH): per-block increments are capped.
- CMP alone is useless at $\gamma=\frac12$ by the cap S38253(ii): the reductions need $(2+\epsilon)\gamma a<1$.

Restatement status (§1.9):
- QUP is direction 2 itself: it is equivalent to the AND exponent (S39401), and S0067 implies it (S39409).
- CMP$_{\rm stall}$ is TG$'$ modulo QUP, as every stall-form statement must be (S38721). It is vacuous under TG$'$ and equivalent to TG$'$ given QUP.

So **direction 1 does not separate from direction 2.** In support form, skeleton uncertainty is the AND case on a flat of dimension $\lfloor\mathrm{def}\rfloor$ (S39401). The W-specific content is a compression of stall decompositions, which is the growth problem moved into term structure.

Concrete open target for line 02 (the W-specific half), smallest version: at a stall step, **some optimal decomposition has every term of total $Z$-support codimension $O(\log m)$ in $O^{j+1}$**. Equivalently, missing units and cross-block support correlation are logarithmic, uniformly over terms. Codimension $\le c\log_2m$ gives $K_{\rm eff}\le m^c|T|$. The chain of S39408 then reads $m<C'm^{(2+\epsilon+c)\gamma}+1$, so it finishes with QUP$_\gamma$ for $\gamma<\frac1{2+c}$ (SKETCH: the same proof with $\zeta=c$). Codimension $o(\log m)$ gives CMP$_{\rm stall}$ itself with $D=O^{j+1}$. Known: fewer than $\delta m$ missing units per block on average (§1.11). Exclude $t_\pi$-type support twisting.

For lines 03/04: a skeleton principle that beats AND must use the identity on many flats $L$ at once (S39401 discards it off one $L$). With the "every term" requirement (S39403(c)), this is the precise sense in which skeleton sums might be easier than general phase sums.


## Hand-back

Line 01 (formulation), ids S39400–S39409, cards in `attacks/round60-skeleton-uncertainty/cards-01/`. Goal and TG$'$ not proved; window unchanged.

Proved:
- `S39401-point-reduction-support-uncertainty-equals-the-AND-case-A-le-U-lt-A-plus-1.md`: every phase sum restricts to $c\,\delta_p$ on a flat of dimension $\lfloor\mathrm{def}\rfloor$. So $A\le U\le A+1$: support uncertainty is the AND case, and effective counts do not grow under restriction.
- `S39402-flat-relative-support-uncertainty-sum-of-N-stabilizer-functions-on-flats-of-dimension-d-has-support-above-2-to-d-minus-Lambda-N.md`: $\log_2|\mathrm{supp}|>d-\Lambda(N)-1$ for $N$ stabilizer terms of dimension $\ge d$ (via S36660).
- `S39403-calibration-of-absolute-skeleton-uncertainty-count-forms-false-at-J-1-compression-false-at-J-le-2-mixed-codimensions.md`: count forms are false at $J=1$; compression is false at $J\le2$; a support argument must control every term.
- Reductions:
  - `S39406-QUP-and-CMP-abs-imply-the-goal-through-the-height-lemma.md`: QUP ∧ CMP$_{\rm abs}$ ⇒ S0023.
  - `S39408-QUP-and-CMP-stall-imply-TG-prime.md`: QUP ∧ CMP$_{\rm stall}$ ⇒ TG$'$.
  - `S39409-single-flat-point-capture-S0067-implies-QUP-gamma.md`: S0067 ⇒ QUP.
  - The exponent needed is $\gamma<\frac1{2a}$ ($a$ = compression exponent), so $\gamma<\frac12$ at $a=1+o(1)$.

Open:
- `S39404-Conj-QUP-gamma-support-uncertainty-exponent-below-one-half-equivalently-superquadratic-AND.md`: equivalent to superquadratic AND (line 05; the coordinator may merge it with line 05's card).
- `S39405-Conj-CMP-abs-sub-cap-decompositions-of-the-W-tower-compress-to-near-full-phase-sums-on-a-domain-of-deficit-m.md` and `S39407-Conj-CMP-stall-at-every-W-tower-stall-step-some-optimal-decomposition-compresses-on-a-domain-of-deficit-m.md`: the W-specific halves.

Definition: `S39400-def-phase-count-support-deficit-AND-function-uncertainty-function-effective-count.md`.

Verdict:
- SUP = QUP ∧ CMP. CMP$_{\rm stall}$ is TG$'$ modulo QUP (S38721), so direction 1 does not separate from direction 2.
- QUP alone moves the window bottom only to $m^{2/(1+\gamma)}$ (SKETCH).
- Obstruction for line 02: at a stall, some optimal decomposition with every term of $Z$-codimension $o(\log m)$ in $O^{j+1}$ ($\le c\log_2m$ suffices for $\gamma<\frac1{2+c}$). Known: fewer than $\delta m$ missing units per block on average. $t_\pi$-type twisting must be excluded.

Not checked: novelty of S39401 and S39402; whether Lemma Q uses S2303 only through $A$.
