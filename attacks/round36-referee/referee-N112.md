# Referee N112: S4210, S4211, S4212, S4213, S4214, S4215

Round 36, new successors. Proof pointers read: `attacks/round25-exchange/03-compression.md`, `04-F2-dependence.md`, `attacks/round24-k5/10-exact.md`, `attacks/round26-towers/02-tall-towers.md` section 1, `attacks/round36-referee/Y5-note.md`, and the notes on the root cards in `referee-N61.md`, `referee-N62.md` (the cards' own pointers). Every clause was re-derived before reading those referee notes. Histories of these six cards not read.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4210 | Correct | yes | (1)-(3) are S0142(c) on $\{\ell=0\}$; (4) is S0142(b) on $W'$; chain and decoration sum to a multiple of a stabilizer state with $2L+1\ge3$ pieces. $\ell\equiv1$ forces $W=\emptyset$. |
| S4211 | Correct | yes | First sentence is S0152. Polynomial clause: S4234(4) at $T=\lfloor n^{3/5-\epsilon'}\rfloor$ against $e\le CM^\theta$; parameters exist. Log clause: S4170(4) with $M\le N$. Transfer at $n=\lfloor m/4\rfloor+1$. |
| S4212 | Correct | yes | Recursion by splitting $W_j$; integrality from $\varpi^et-\sum_{v(g_l)>j}g_ls_l\in\varpi^{j+1}R^{2^n}$; top-carry identity direct; (2) is S0141 plus scaling, telescoping from $\chi(0)=0$, $J_0\ne\emptyset$. |
| S4213 | Correct | yes | $j+r\le e^*-1$ gives divisibility by $\varpi^{j+1+r}$; extraness (S4214) puts a unit at a non-kernel Smith position; Hadamard on a nonsingular minor; (2) checked in range; the old counterexamples leave the range. |
| S4214 | Minor | yes | Lemma holds at every $k$. Sealed text omits $0\le\epsilon<3$ of S4234(4), and "$\mathrm{Deep}_T\ne\emptyset$" fails at $\epsilon\ge3$; but then $T<1$ and the threshold is negative, so the claim is trivial. |
| S4215 | Minor | yes | (3) both ways, $a=0$ by $f\ge0$; (4) is S0381 at $t_0=t_1^{\otimes m}$ with S0105; (1), (2) are S0381 for $t\ne0$, and need S0156, S0157 read off $t=0$. |

## Clauses that stand

No card here is below Minor; every clause stands.

## `uses` corrections

- S4210: none. Decoration is defined only in `attacks/round24-k5/10-exact.md` consequence 3, which Evidence names and `proofs` omits; add it to `proofs`.
- S4211: none. S0151 is reached only through S0152; S4235 is invoked only for "hence" from S0112 to S0045, since the proof also argues directly. Harmless. Monotonicity of $\chi(T^{\otimes m})$ is used with no card (one line: project a qubit).
- S4212: none.
- S4213: S0001 is not invoked (no $\chi$ in the card). Harmless.
- S4214: S0001 is not invoked. Harmless.
- S4215: none. S0156, S0157 sit correctly in `related`: they are named, not used.

## Notes

**S4210.** Restriction of $\tau_l\mathbf 1_{A_l}$ to $F=\{\ell=0\}$ is stabilizer or 0, so S0142(c) applies when $F\ne\emptyset$. If $\ell\equiv1$ then $w_W=0$, so $W=\emptyset$ by S0142 with $V'=0$. (3): invariance gives $V_W=\Pi_+V_W\oplus\Pi_-V_W$, and the span of the restrictions is $\Pi_+V_W$, of dimension $<|W|$; independence of the pieces is not even needed. (4): any subset is a tail, S0142(b) gives $|W'|\le1$; a zero sum is excluded the same way. Consequence: Prop 10.7's identity with the chain's coefficients up to a scalar, $L\ge1$; decoration: the chain times an extension of $\tau$ sums to a multiple of $\tau\mathbf 1_{H_0}$. Attack: tried singletons, $\ell$ constant, $W=\emptyset$; nothing fails.

**S4211.** First sentence: $e^{\min}(t)=0$ is trivial. If $>0$, S0152 gives $W$ with $1\le|W|\le\chi(t)$. $W=\emptyset$ is outside the domain of $f$; the hypothesis is read for $W\ne\emptyset$, which is all that is used. Odd scaling reconciles $R$-integral (S0152) with $\mathbb Z[i]$-integral. Polynomial clause: $\theta<\frac3{10}$ gives $\epsilon>0$ small and $\epsilon'\in(\epsilon/5,\frac35-(2+\epsilon)\theta)$; $\theta\ge0$ forces $\epsilon'<\frac35$; $\frac25(T+1-a_N)-3\ge\frac15T$ iff $T\ge2a_N+13$, true for large $n$. $\nu_T(y)\le e^*_T\le e_H(T)\le e$ by S4234(1). S0112 itself follows at once from the first sentence, as $f\ge0$. Log clause: $C\ge0$ makes $f$ nondecreasing; $\log_2M\le5\log_2n$; every sign of $C'$ is covered by $\max(0,\cdot)$, including $C=0$, $C'<0$. `assumes: [S0156]` is sound: S0156 with $C>0$, $\theta\ge0$ gives (E$^\ast_f$) at once, and other constants reduce to these.

**S4212.** (1) checked at $j=0$ ($\bar c_{-1}=0$, so $J_0$ is an even cover), at $j=e-1$, and for the top carry: $W_{e-1}=\{v(b_l)<0\}$ gives $c_{e-1}=t-\sum_{v(b_l)\ge0}b_ls_l$ with no integrality; the bar needs $t$ integral, which the context supplies. Both counterexamples of the Description recomputed: the $n=2$ one has $c_0=\varpi t$, $c_1=t$, consistent. (2): $w_{W_j}=\varpi^{j+1-e}c_j$, nonzero scaling preserves $\chi$. "Equivalently" is for the whole family of levels, by telescoping.

**S4213.** (1): Smith $E_{W_j}=P\,\mathrm{diag}(\varpi^{a_i},0)Q$, $w=Qg|_{W_j}$. If every unit of $w$ sat at a kernel position, zeroing the rest gives a vector of $\ker E_{W_j}$ extended by 0 reducing to $\mathbf 1_{J_0}$, against S4214. Hadamard: any row basis $Y$ has a column set $C$ with $E[Y,C]$ nonsingular, $\sum a_i\le v(\det)\le\sum_Y\log_2\mu_C\le\sum_Y\log_2\mu_{W_j}$. $|Y|\le|W_j|$ gives the last bound. Tested on the chain: $W_0$ gives $E\sim\mathrm{diag}(1,2)$ with one free level, $2\le2$. (2): $\varpi^{e^*-j}t_X=c_{j-1}+Eg''$ with $g''\in R^H$, so $c_{j-1}\in\Gamma_0$ lowers $e^*$. Extraness: unit first entry of a kernel vector puts $c_{j-1}$ in $\Gamma_0$. $J_j\ne\emptyset$ is not needed. Count: blocks of a nonempty level with its run; $J_0\ne\emptyset$ starts the first. $h(J_0)$ exists since $J_0$ is extra.

**S4214.** Lemma: $Eg=u_{J_0}|_X+\varpi Eg'$; $t_X\in L_X$ as $\varpi^{e^*}t_X\in\Gamma_0$; annihilator $\varpi^{e^*}R$; the socle is generated by $\varpi^{e^*-1}t_X$. The repair: for $0\le\epsilon<3$ use S4234(4) as the card does. If $\epsilon\ge3$ then $\epsilon'>\frac35$, so $T<1$, $\frac25(T+1-a_N)-3<0\le e^*_T$. Here $\mathrm{Deep}_T$ can be empty ($M=N$ point pieces, $T=0$, $U=\Lambda$), so the card's step fails while the sealed bound is trivial. If $\epsilon<0$, S4234(3) with $MD_5(\lfloor T\rfloor)\le32n^{5+\epsilon-5\epsilon'}=o(N)$ gives the same. $a_\rho\ge e^*_T$ is the exponent of $L_X/\Gamma_0$, in the setting $e^*\ge1$.

**S4215.** (1), (2): S0381's equality is for $M\ge1$. S0156 at $t=0$ has $0^\theta$, undefined for $\theta<0$; S0157 at $t=0$ has $\log_20$. Read both for $t\ne0$, as S4211 does; then the iff is immediate, with $C\ge0$ forced by $e^{\min}(\delta_0)=0$. (3) $\Leftarrow$: S0151 and $\dim V_W=|W|$. $\Rightarrow$: $a=0$ by $f\ge0$; $a>0$ by S0381 with $t_0$ attaining $a_{\max}(V)$, then S0152. (4): S0105 gives $e^{\min}(V_1^{\otimes m},t_1^{\otimes m})=m$, $\dim=2^m$. Y5 note N1 checked: $f(1)=-1$ needs the empty web excluded, and $A(1)=0$.

## Flags outside the batch

- S4234, S4235 are `proved`, unrefereed; S4211 and S4214 rest on them. I rechecked only S4234(1), (3), (4) as used, not 2(ii), 2(iii).
- S0157 sealed text is undefined at $t=0$ ($\log_2\chi(0)$), S0156 at $t=0$ for $\theta<0$. Both refuted; only their reductions are affected.
- Route 03 Prop 4.1(2) has a reversed inequality ("$\ldots-3\le e^*_T$" should be $<$ with $\nu_T(y)$) and still cites deprecated S0043. S4211 is right.
- (E$^\ast_f$) has no card; S4211 uses S0156 as a stand-in in `assumes`, which fits only $f=Cm^\theta$, not the log clause (that is S0157).
- S4214's title and S0174's users (Y5 note N2) depend on $\epsilon<5\epsilon'$; any user at $\epsilon\ge3$ gets only the trivial bound.
