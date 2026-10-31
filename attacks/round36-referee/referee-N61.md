# Referee N61: S0141, S0142, S0143, S0151, S0152, S0155

Date 2026-10-30. Referee: Claude, round 36, batch N61 (top old cards). Proof pointer for all six: `attacks/round25-exchange/03-compression.md`, re-derived line by line. History sections were not read before the verdicts below. The Evidence sections of these cards quote the round 26 referee and could not be avoided; both Wrong counterexamples below are my own and were checked independently.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0141 | Correct | yes | Replacing a sub-web counts terms; the exchanged family has $M$ terms, so it is rank-attaining and independent; depth is blockwise; heredity is the first clause applied to $w_W$. Re-derived with no extra hypothesis. |
| S0142 | Correct | yes | A spanning set contains a basis, so $\chi(w_W)\le\dim V'$. Restrictions of stabilizer states to flats are stabilizer or 0. Item (d) re-derived from $V_W=\Pi_+V_W\oplus\Pi_-V_W$. |
| S0143 | Wrong | no | Clause (4) moves the route's $\lvert W_{\ge j}\rvert\ge2$ onto $W$, and singleton tails are always stabilizer. $t=\delta_{000}+\delta_{100}+\delta_{010}$ with $\ell=x_3$ violates it. Repair: tail of size $\ge2$. Degenerate; the rest stands. |
| S0151 | Minor | yes | The existence step cites a Cramer bound that needs integral $t$ and unlisted S0103; finiteness of stabilizer rays repairs it. Read $t\in\mathbb Q(i)^{2^n}$. All other clauses follow from the definitions and S0141. |
| S0152 | Correct | yes | Take $W=\{l:v(b_l)<0\}$ in an exchange-stable $B$. Since $e>0$ the maximum depth lies in $W$; the rest is S0151 applied to the sub-web. "Integral" is $R$-integral, as in S0100. |
| S0155 | Wrong | no | The first sentence needs $f\ge0$: $f(1)=-1$, $f(m)=m\log_2m$ for $m\ge2$ satisfies (E$^\ast_f$) by Cramer and Hadamard, yet $e^{\min}(\delta_0)=0>f(1)$. Degenerate; the polynomial and log clauses stand. |

Both Wrong verdicts are one-line degenerate failures of the sealed wording, not failures of the mathematics. Neither affects any real use; the precedent is S0052, refuted for a dropped $k\ge2$.

## Clauses that stand

**S0143.** Clauses (1), (2), (3) stand exactly as sealed. Clause (4) stands in the form: no tail $W'$ of $W$ with $\lvert W'\rvert\ge2$ has sum proportional to a stabilizer state (the hypothesis on $\ell$ is then not needed). The "Consequently" sentence stands for the chain with its coefficients, up to a common scalar, at $L\ge1$: the $2L+1\ge3$ pieces then sum to a multiple of $\mathbf 1_{H_0}$, and S0142(b) applies. The same holds for a decoration, whose chain sums to a multiple of $\tau\mathbf 1_{H_0}$.

**S0155.** The first sentence stands for every nondecreasing $f\ge0$, and for every nondecreasing $f$ at each $t$ with $e^{\min}(t)>0$. The polynomial clause stands in full: (E$^\ast_f$) gives S0112, then S0045, then the $T$ bound. The log clause stands in full.

## `uses` corrections

- S0141: none.
- S0142: none. S0204 is cited for (c), but the route's proof of (c) is self-contained.
- S0143: S0208 is listed and never invoked; the route only remarks that Prop 2.1 restates it. Move to `related`. S0203 and S0204 are avoidable: (3) implies (2), and (2) is S0142(c).
- S0151: S0101 is listed and never needed, since clause (4) is an exchange of $W=[M]$ with no lattice input; remove it. S0103 is invoked by the route and not listed, but the repair removes that need.
- S0152: S0101 is listed and never invoked; remove it.
- S0155: S0357 is listed but cannot be applied as sealed, since its hypothesis quantifies over every rank-attaining decomposition and $e_H\le C\log M$ without $C'$. The log clause goes through S4170 clause 4 directly, which is listed; remove S0357. The sealed text cites deprecated S0043; S0302, in `uses`, gives the same transfer.

## Notes

**S0141.** Checked: both directions of the equivalence, including $b_l=0$ (then $W=\{l\}$ has $\chi(0)=0\ne1$, consistent with non-minimality). Independence: a dependent family lets one term be eliminated, giving $M-1$ terms. A repeated state ($r_j\propto s_l$) is the same case. Depth needs coefficients in $\mathbb Q(i)$, which is the setting of S0041. Convention $\chi(0)=0$ (empty sum) is used for $W=\emptyset$.

**S0142.** Item (d) re-derived without citing S0203: $PV_W=V_W$ gives $V_W=\Pi_+V_W\oplus\Pi_-V_W$; each $\Pi_\pm s_l$ is a stabilizer state or 0, so $\chi(\Pi_\pm w_W)\le\dim\Pi_\pm V_W$; and $\lvert W\rvert=\chi(w_W)\le\chi(\Pi_+w_W)+\chi(\Pi_-w_W)\le\dim V_W=\lvert W\rvert$ forces equality. In (c) the restrictions are $\tau_l\mathbf 1_{A_l\cap F}$, stabilizer or 0, and $w_W=w_W\mathbf 1_F$ lies in their span.

**S0143.** Counterexample to (4). On $\mathbb F_2^3$ with coordinates $x_1x_2x_3$, take $s_1=\mathbf 1_{\{000,100\}}$, $s_2=\delta_{010}$, $b=(1,1)$, $t=s_1+s_2$. Each $s_l$ is a stabilizer state. $\lvert\mathrm{supp}\,t\rvert=3$ is not a power of 2, so $\chi(t)=2$ and the decomposition is rank-attaining. Put $W=\{1,2\}$, $\ell=x_3$: $\mathrm{supp}\,w_W\subseteq\{\ell=0\}$ and $\lvert W\rvert=2$. Under the ordering $(1,2)$ the tail $\{2\}$ has sum $\delta_{010}$, a stabilizer state, so (4) occurs while the card says it does not. Attack: is a singleton a tail? Route Def 2.3 uses $W_{\ge j}$, and Cor 2.4 needs the explicit hypothesis $\lvert W_{\ge j}\rvert\ge2$ exactly because singletons are tails. Literal (4) would forbid every sub-web of size $\ge2$ whose sum lies in a hyperplane. Reading caution for the "Consequently" sentence: the proof excludes the chain with its coefficients, not its piece family; S0383 (status proved, unrefereed) puts the same pieces in a rank-attaining decomposition with other coefficients.

**S0151.** Repair of the existence step: finitely many stabilizer rays, independent families have unique coefficients, so $\vec e$ takes finitely many values and a lex-minimum exists for any $t\in\mathbb Q(i)^{2^n}$. The route's bound $v(\det)\le M\log_2M$ is right but applies only to integral $t$. Lex step checked: with $p$ entries above $e_W$ and $q$ equal to $e_W$ outside $W$, the old vector has $e_W$ at position $p+q+1$ and the new one is strictly smaller there. $e^{\min}(V,t)=e(b)$: every stabilizer basis of $V$ gives a rank-attaining decomposition, because a zero coefficient would give fewer terms. So S0100's and S0150's $e^{\min}$ agree.

**S0152.** $t^\ast$ has odd denominators in general, so "integral" must be $R$-integral, which is S0100's usage. If one reads $\mathbb Z[i]$-integral (as S0156 does), multiply by an odd integer: valuations, rank-attainment and exchange-stability are unchanged. $m\ge2$ in fact, since a single deep piece cannot have integral sum.

**S0155.** Counterexample to the first sentence. Let $f:\mathbb Z_{\ge1}\to\mathbb R$, $f(1)=-1$, $f(m)=m\log_2m$ for $m\ge2$; it is nondecreasing. (E$^\ast_f$) holds. If $\lvert W\rvert=1$ then $t^\ast=b_1s_1$ with $v(b_1)<0$ is not integral, so no such web exists. If $\lvert W\rvert=m\ge2$, pick rows $X$ with $\det E[X,W]\ne0$; Cramer gives $v(b_l)\ge-v(\det E)$; $\det E\in\mathbb Z[i]$, so $2^{v(\det E)}\mid\lvert\det E\rvert^2\le m^m$ by Hadamard, and depth $\le m\log_2m$. Yet $t=\delta_0$ has $\chi(t)=1$, $e^{\min}(t)=0>-1=f(1)$. Attack: the only escape is to extend $f$ to $m=0$ and count the empty decomposition of $0$ as a totally deep web, which forces $f(0)\ge0$, hence $f\ge0$. The card's own $f(m)=C\log_2m+C'$ has no value at $m=0$, so its domain is $m\ge1$.
Polynomial clause, checked directly: choose $\epsilon,\epsilon'$ with $\epsilon'>\epsilon/5$ and $(2+\epsilon)\theta<\frac35-\epsilon'$. If $M\le n^{2+\epsilon}$ and $T=\lfloor n^{3/5-\epsilon'}\rfloor$, Cor 10.2 of `attacks/round24-k5/10-exact.md` gives $y$ with $\nu_T(y)>\frac25(T+1-a_N)-3\ge\frac15T$, while Lemma 10.0(b) gives $\nu_T(y)\le e(b)\le CM^\theta<\frac15T$. The threshold agrees with the corrected S4170 clause 3. The transfer to $T$ uses S0302 and monotonicity of $\chi(T^{\otimes m})$.
Log clause: $M\le N$ gives $e\le\max(0,5C\log_2n+C')=O(\log n)$; S4170 clause 4 at $T=a_N-1+\lceil\frac52(e+3)\rceil=O(\log n)$ gives $M\ge N/D_5(\lfloor T\rfloor)$.

## Flags outside the batch

- S0156 is `refuted` (S0665, not checked here) and is S0155's `assumes` entry. If S0665 holds, $e^{\min}(t)=2L+2$ at $\chi(t)=4L+2$ makes (E$^\ast_f$) false for $f=Cm^\theta$, $\theta<1$, and for log $f$, by S0155's first sentence. Both "in particular" clauses are then true but vacuous implications.
- "Integral" means $R^{2^n}$ in S0100 and S0152 but $\mathbb Z[i]^{2^n}$ in S0156 and S0381; odd scaling reconciles them, and no card says so.
