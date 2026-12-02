# Referee report on S4271 (fresh, base-constant check)

Card: `ledger/cards/S4271-intrinsic-full-support-rank-extent-qup-bound.md`.

## 0. Sources read

- Card S4271 (Statement, Description, History; the 2026-12-02 base-8 flag is what this report checks).
- `attacks/round31-argon/05-qup2-warning-sigma-clustering.md`, Section 2.1: Properties 1 to 4 and Theorem 2.1 (whose proof is one line of citation).
- `attacks/round36-referee/referee-N79.md`, S2382 part (Section 4).
- Statements of S0001 and S2300.
- arXiv:2610.06819v1 (HTML, read through the fetch tool): statements and proof outlines of Lemmas 4.4 to 4.6 and Theorem 4.7. The fetch was cut before Appendices A and C, so I re-derived A.1/A.2 (Property 2) and the C.1 arithmetic myself.
- Not read: referee-N118, anything under `attacks/auto-S41480-*` or `attacks/auto-S4271-referee-base8/` other than this file.

## 1. The elimination step, reconstructed

Notation: $t(\psi)=\log_2|G_\psi\cap\mathcal Z_n|$ is the support codimension (I write $a$ for a codimension bound, as S-L write the deficit). $\Lambda=\Lambda_{\mathrm{fs}}$ is a norm on $(\mathbb C^2)^{\otimes n}$: the states $Z^w|+^n\rangle$ form a basis, so it is finite.

**Ingredients (all checked).**
- (P2) $t(\psi)=a$ means $\psi$ is supported on an affine subspace $A=\{Mx=b\}$ of codimension $a$ with a $\mathbb Z_4$-quadratic phase that extends to $\mathbb F_2^n$. Then $1_A=2^{-a}\sum_z(-1)^{z\cdot(Mx+b)}$ gives $\psi=2^{-a/2}\sum_{z\in\mathbb F_2^a}\pm Z^{M^Tz}\phi$ with $\phi$ full-support, so $\Lambda(\psi)\le2^{a/2}$. Tight for $|0\rangle$ ($n=1$): $\|g\|_\infty=\sqrt2$.
- (P3) If $\bar g\in G_\psi$ then $Q_g\psi\in\{0,\psi\}$. Otherwise $G_{Q_g\psi}=G^0\sqcup\bar gG^0$ with $G^0$ the index-2 centraliser of $\bar g$ in $G_\psi$, so $|G_{Q_g\psi}\cap\mathcal Z_n|\le2|G^0\cap\mathcal Z_n|\le2|G_\psi\cap\mathcal Z_n|$: the normalised state $\sqrt2\,Q_g\psi$ has codimension $\le t(\psi)+1$.
- (P4) If a code $\mathcal C$ of dimension $d$ contains a stabilizer state $s$ with $t(s)\le a$, then $H_{\mathcal C}\le H_s$, the basis $P_ys$ of $\mathcal C$ has $G_{P_ys}=G_s$, and $\Lambda(w)^2\le2^ad\|w\|^2$ for $w\in\mathcal C$ (Cauchy-Schwarz).

**One step.** Let $v=\sum_{j=1}^tc_j\phi_j$, $t(\phi_j)\le a$, and let $\mathcal C$ be a stabilizer code of dimension $d$ containing $\phi_j$ for $j\in J$, $|J|\ge r$. Put $P=P_{\mathcal C}=|H_{\mathcal C}|^{-1}\sum_{g\in H_{\mathcal C}}g$ and $Q_g=(I-g)/2$. Then
$$\mathbb E_{g\in H_{\mathcal C}}Q_g=\tfrac12(I-P),\qquad (I-P)v=2\,\mathbb E_gQ_gv,\qquad \mathbb E_g\|Q_gv\|^2=\mathbb E_g\langle v|Q_g|v\rangle=\tfrac12\|(I-P)v\|^2 .$$
For $g\in H_{\mathcal C}$ and $j\in J$, $g\phi_j=\phi_j$, so $Q_g\phi_j=0$. For $j\notin J$, by (P3) $Q_g\phi_j$ is $0$, $\phi_j$ (codim $\le a$), or $2^{-1/2}$ times a state of codim $\le a+1$. So $Q_gv$ is a combination of at most $t-r$ stabilizer states of codimension $\le a+1$.

Inductive hypothesis $H(t-r)$: every combination of $\le t-r$ states of codim $\le a'$ has $\Lambda^2\le2^{a'}b\,\|\cdot\|^2$, for every $a'$ (use $a'=a+1$; if $a=n$ the codimension stays $\le n$ and $2^n\le2^{n+1}$). Then, using the triangle inequality for $\Lambda$ and Jensen,
$$\Lambda((I-P)v)\le2\,\mathbb E_g\Lambda(Q_gv)\le2\cdot2^{(a+1)/2}\sqrt b\;\mathbb E_g\|Q_gv\|\le2\cdot2^{(a+1)/2}\sqrt b\cdot2^{-1/2}\|(I-P)v\|=2^{a/2}\sqrt{4b}\,\|(I-P)v\|.$$
By (P4), $\Lambda(Pv)\le2^{a/2}\sqrt d\,\|Pv\|$. Since $Pv\perp(I-P)v$,
$$\Lambda(v)\le2^{a/2}\big(\sqrt d\|Pv\|+\sqrt{4b}\|(I-P)v\|\big)\le2^{a/2}\sqrt{d+4b}\;\|v\| .$$
**Constant bookkeeping.** The codimension rises by one ($2^{(a+1)/2}=\sqrt2\cdot2^{a/2}$), and the averaging contributes exactly $2^{-1/2}$ ($\mathbb E\|Q_gv\|\le\|(I-P)v\|/\sqrt2$). These cancel, leaving the factor 2 from $(I-P)=2\mathbb E_gQ_g$, which squares to 4. So the recursion is $d+4b$, base 4, as in S-L Lemma 4.6 (whose state-case analogue, without the codimension rise, is $D+2b$).

**On the base-8 flag.** The flag computes $2\cdot2^{(a+1)/2}\sqrt b=2^{a/2}\sqrt{8b}$, which is correct arithmetic but bounds $\Lambda((I-P)v)$ by $2\cdot2^{(a+1)/2}\sqrt b\,\max_g\|Q_gv\|$ with $\|Q_gv\|\le\|(I-P)v\|$. It drops the averaging identity $\mathbb E_g\|Q_gv\|^2=\frac12\|(I-P)v\|^2$. With it, base 4 is proved. The pointwise bound $\|Q_gv\|\le\|(I-P)v\|$ is the only route to base 8, and it is wasteful by exactly $\sqrt2$. So the flag does not identify a gap.

## 2. Clause 2

Claim $C(t)$: for every $a$, every combination of $\le t$ states of codimension $\le a$ has $\Lambda^2\le2^ac_t\|\cdot\|^2$, where $c_0=0$, $c_t=1+4c_{t-1}$.

- $t=0$: the vector is $0$.
- $t\ge1$: take $\mathcal C=\mathbb C\phi_1$ ($d=1$, $r=1$, $H_{\mathcal C}=H_{\phi_1}$). Section 1 with $b=c_{t-1}$ gives $\Lambda^2\le2^a(1+4c_{t-1})\|v\|^2$. (P4) with $d=1$ is just (P2).

So $c_t=(4^t-1)/3$, and at $t=s$, $a=t_0$: $\Lambda_{\mathrm{fs}}^2\le2^{t_0}\frac{4^s-1}3\|v\|^2$. Clause 2 is proved with the constant as written, for all $s\ge1$. The case $s=1$ ($c_1=1$) is (P2) and is tight at every $t_0$ (single state supported on a codim-$t_0$ subspace).

The induction is on $t$ for all $a$ at once, so the codimension can grow along the tree up to $a+t$; the prefactor never leaves $2^{a}$ at the root because each level's $\sqrt2$ is absorbed by the averaging, as computed in Section 1.

## 3. Clause 1

Fix $K=s$, $2\le r\le s$, $D=(2s)^{4r}$. Claim $B(t)$, $0\le t\le s$: for every $a$, combinations of $\le t$ states of codim $\le a$ have $\Lambda^2\le2^ab_t\|\cdot\|^2$, with $b_t=D$ for $t<r$ and $b_t=D+4b_{t-r}$ for $t\ge r$. Hence $b_t=D\sum_{j=0}^{\lfloor t/r\rfloor}4^j=D\frac{4^{\lfloor t/r\rfloor+1}-1}3$.

Step at $t$: run the merging procedure of S2300(3) on the $t\le K$ states.
- Alternative (i): a code $\mathcal C$ of dimension $\le(2s)^{4r-6}\le D$ contains $\ge r$ of the states. This alternative is used through S2300's Statement as written. Section 1 with $d\le D$, $b=b_{t-r}$ gives $2^a(D+4b_{t-r})$.
- Alternative (ii): the terminal clusters $I_1,\dots,I_h$ ($h\le s$) have codes $\mathcal C_j$ of dimension $\le(2s)^{2(r-2)}$ and pairwise $\|P_jP_{j'}\|<(2s)^{-1}$. S2300(3) states the conclusion for $\Lambda_S$, not $\Lambda_{\mathrm{fs}}$, so here one uses its proof, not its statement: $v=\sum_jv_j$ with $v_j\in\mathcal C_j$; $\|v\|^2\ge(1-(h-1)/(2s))\sum\|v_j\|^2\ge\frac12\sum\|v_j\|^2$; each $\mathcal C_j$ contains a state of codim $\le a$, so (P4) gives $\Lambda(v_j)\le2^{a/2}\sqrt{d_j}\|v_j\|$; Cauchy-Schwarz gives $\Lambda(v)^2\le2^a(\sum d_j)(\sum\|v_j\|^2)\le2^a\cdot2s(2s)^{2(r-2)}\|v\|^2\le2^aD\|v\|^2$. This is exactly S-L Lemma 4.5 with Lemma 4.4 replaced by (P4), which is what route 05 says to do. I re-did it, and it holds.
- For $t<r$ only (ii) can occur, which gives the base case $b_t=D$.

At $t=s$, $a=t_0$: $\Lambda_{\mathrm{fs}}^2\le2^{t_0}(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}3\|v\|^2$. Clause 1 is proved with the constants as written.

Minor (not a gap): `uses: [S2300]` covers alternative (i) by statement. Alternative (ii) needs S2300's proof with (P4) (or S-L Lemma 4.5's proof), and the proof files provide it.

## 4. Clause 3

$L=\log_2(2s)\ge2$ for $s\ge2$.
- $s\le8L$: clause 2 gives the exponent $\log_2\frac{4^s-1}3<2s$, and $2s\le12\sqrt{sL}\iff s\le36L$. This holds.
- $s>8L$: $r=\lceil\sqrt{s/(2L)}\rceil$. We have $s/(2L)>4$, so $r\ge3$, and $r\le s$ since $s/(2L)\le s^2$. Clause 1's exponent is $\le4rL+2\lfloor s/r\rfloor+2-\log_23<4rL+2s/r+1$. With $\sqrt{s/(2L)}\le r<\sqrt{s/(2L)}+1$: $4rL<2\sqrt2\sqrt{sL}+4L$ and $2s/r\le2\sqrt2\sqrt{sL}$. The total is $<4\sqrt2\sqrt{sL}+4L+1$. Also $4L<\sqrt2\sqrt{sL}\iff s>8L$, so the total is $<5\sqrt2\sqrt{sL}+1<12\sqrt{sL}$ (as $\sqrt{sL}\ge2$). The card's text drops the "+1" in its last comparison, which is harmless.
- Spot checks: $s=2$: $\log_25=2.32\le24$. $s=54$ (case 1, $8L=54.04$): $108\le229$. $s=56$ (case 2, $r=3$): $81.7+36.4=118.1\le234$. $s=64$ ($r=3$): $126.4\le254$.

Clause 3 is proved with the constant 12, for all $s\ge2$. It would survive even base 8, though base 8 is not needed. Case 1 needs $3s\le12\sqrt{sL}$, i.e. $s\le16L$. Case 2 has exponent $<4rL+3s/r+3<5\sqrt2\sqrt{sL}+4L+3<6\sqrt2\sqrt{sL}+3<12\sqrt{sL}$.

## 5. Small cases and counterexample search

- $s=1$, $t_0=0$: $v=c\phi$, $\Lambda=|c|=\|v\|$; the bound is 1, tight.
- $s=1$, $t_0=1$: $|0\rangle=(|+\rangle+|-\rangle)/\sqrt2$, $\Lambda=\sqrt2$ (lower bound $\|g\|_\infty=\sqrt2$); the bound is $2$, tight. Generally $s=1$ is tight at $2^{t_0}$, so the factor $2^{t_0}$ cannot be dropped.
- $s=2$, $t_0=0$, $n=1$: every $v=\alpha|0\rangle+\beta|1\rangle$ has $\Lambda\le\sqrt2(|\alpha|+|\beta|)$, so $\Lambda^2\le4\|v\|^2\le5\|v\|^2$. Near-cancelling pair $|+\rangle-e^{-i\pi/4}|{+i}\rangle=0.293|+\rangle+0.707i|-\rangle$: $\|v\|^2=2-\sqrt2$, $\Lambda\le1$, ratio $\le1.71$. $\phi-Z^w\phi$: ratio $2$.
- $s=2$, $t_0=1$, $n=1$: the states are $|0\rangle,|1\rangle$ up to phase; ratio $\le4\le10$. $|0\rangle-|+\rangle$: ratio $\le1/(2-\sqrt2)=1.71$.
- Recursion at $s=2$, $t_0=0$, done by hand: $P=|\phi_1\rangle\langle\phi_1|$; $(I-P)v=c_2(I-P)\phi_2=2c_2\mathbb E_gQ_g\phi_2$ with each $Q_g\phi_2\in\{0,\phi_2,2^{-1/2}\psi\}$, $t(\psi)\le1$. This gives $1+4\cdot1=5$, as claimed.
- Growth check: $2^k$ full-support terms can sum to $2^{k/2}|0^k\rangle|+^{n-k}\rangle$ (ratio $2^k=s$). That is far below $(4^s-1)/3$ and below the clause 1 and clause 3 bounds. I found no example near any of the stated constants. Since the proof is complete, none exists.

## 6. Summary

- Clause 1: proved as written (base 4, $D=(2s)^{4r}$, prefactor $2^{t_0}$).
- Clause 2: proved as written ($(4^s-1)/3$, prefactor $2^{t_0}$).
- Clause 3: proved as written (constant 12, through the good $r$ of S-L C.1).
- The "In particular" display follows from clauses 1 and 2 with (P1): $\|g\|_\infty\le\Lambda_{\mathrm{fs}}$ since full-support states have $|2^{n/2}\langle x|\psi\rangle|=1$, and $\|v\|^2=\mathbb E_x|g|^2$.
- The 2026-12-02 base-8 flag is mistaken. It omits $\mathbb E_g\|Q_gv\|^2=\frac12\|(I-P)v\|^2$, whose $2^{-1/2}$ cancels the $\sqrt2$ from the codimension rise. The recursion is $D+4b$, exactly as in S-L Lemma 4.6.
- Minor, for the coordinator (not affecting the verdict): S2300(3)'s Statement is about $\Lambda_S$. The terminal-cluster alternative for $\Lambda_{\mathrm{fs}}$ uses S2300's proof together with (P4), which route 05 and S-L Lemma 4.5 supply. Route 05's proof of Theorem 2.1 is a one-line citation; the full transcription is Section 1 above.

Verdict: Correct
