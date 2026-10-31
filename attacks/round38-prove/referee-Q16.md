# Referee Q16 (group P08): S4394; roots S3425, S3443

Independent referee of `attacks/round38-prove/P08-note.md`, sections S4391, S3425, S3443. No script was run; all arithmetic is by hand.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4394 | Correct | yes | (F1)-(F4), block step (3), terminal step (4), Theorem A induction on every option of $\mathcal B_{\mathrm{DP}}$, and Theorem B all rederived. Ranges $s=1,2$, $q=t$, $g=I$, duplicates, $t\le8$ checked. Rests on new S4391, which I also rechecked. |

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3425 | Part 1 true; rates $\beta(\frac15),\beta(\frac13),\beta(\frac17)$ false; range end off in the last digit; four rank bounds true; crossings script-only | yes | Recomputed: $0.341934$, $0.286500$, $0.320249$ against sealed $0.341963$, $0.291009$, $0.320832$; $\beta(\frac12)=0.2284467<0.228447$. So Part 2 and, in the last digit, Part 1's range fail. Rank bounds rechecked. |
| S3443 | (3) rests on an undefined hypothesis, S2523 misused; (1) is S3420 with "constant 6" misquoted; (2) and all constants hold without the tree hypothesis | yes | "Anti-commutation graph", $D_{\mathrm{tree}}$, $D_{\mathrm{pair}}$ occur only on this card, not in `uses` or the route. S2523 gives a support union, no code. Constant $2\sqrt2$ needs Theorem B's regime class. |

## Clauses that stand

- S3425: Part 1's chain and constant $32$; the range upper end; the four values $\chi\ge28,28,41,25$. Unverified by hand: first-crossing minimality and the crossings of $n$.
- S3443: (1) as an inequality; (2) as an inequality, reading $\|g\|_2^2=\sum_x|g(x)|^2$. (3): only the numeric constants, as S4394(A), (B).

## `uses` corrections

S4394: none. Each of S0001, S2300(2), S3421 (definition of $\mathcal B_{\mathrm{DP}}$), S4270(2), S4271(2), S4391 is invoked; each cited clause says what is claimed. All are `refereed` except S0001 (definition) and S4391 (new).

## Notes

**S4394(A).** (F1): $\psi=\mathbf 1_A\cdot$ phase, expanded over $2^t$ characters, gives $\Lambda_{\mathrm{fs}}\le2^{t/2}$. (F2): the second coset meets $\mathcal Z_n$ in at most $|G^0\cap\mathcal Z_n|$ points. (F3): $[H_\psi:H_{\mathcal C}]=d$ and Pauli translates keep $G_\psi$. (F4): sizes $q\le2r-2$, dimension $(2t)^{2(q-1)}$ from S2300(2). (3): $I-P=2\mathbb E_gQ_g$, Jensen, Cauchy-Schwarz; $g=I$ is trivial. (4): $(1-(h-1)\eta)\ge\frac12$, $d_a\le(2t)^{2(r-2)}$. Induction: $2^{t_0}D+2\cdot2^{t_0+1}\mathcal B_{\mathrm{DP}}(s-q)=2^{t_0}(D+4\mathcal B_{\mathrm{DP}}(s-q))$, covering option $1+4\mathcal B_{\mathrm{DP}}(s-1)$ and, for each $r$, every stop and the terminal case. $q=s$ uses $\mathcal B_{\mathrm{DP}}(0)=0$. Check: $\mathcal B_{\mathrm{DP}}(2)=5=(4^2-1)/3$; $s=1$ gives $2^{t_0}$, tight at $|0\rangle$. The $\|g\|_\infty$ link in fact gains $2^{-n/2}$.

**S4394(B).** $x_t=\sqrt{t/(2L_t)}$ is S4391's at $\alpha=2\sqrt2$. $x_8=1$, $x_9=1.04$. $t\le8$: $2t\le\Phi(t)$ iff $t\le2L_t$, equality at $t=8$. $H_{\mathcal C}\le H_{\phi_i}$ gives $g=g_i(u)$; $v=(B_\ell-B_i)u$ is the $Z$-part of $g\,g_\ell(u)$, so the regime does not depend on $i\in I$. $\mathcal E_t$ is well founded since $q\ge r_t\ge2$. Padding is not specified, but any list with sum $Q_g|v\rangle$ works, so nothing depends on it. If $q=t$, $Q_g|v\rangle=0$. (B) is a sufficient condition; I make no claim on how large $\mathcal E_t$ is.

**S4391, rechecked though it may be taken as given.** Lemma: $4r-6<4x_t-2$; $\sqrt t-\sqrt{t-r}\ge\frac r{2\sqrt t}(1+\frac r{4t})$; $\alpha^2/8=\log_2\gamma$; $2^{-y}\le1-y/2$ on $[0,1]$; $\frac1{4t^2}\le\frac r{8t}$ as $rt\ge2$. Case $x_t\le1$: $\mathcal T(t)<\gamma^t$ and $t\log_2\gamma\le2L_t\le8L_t$. No error found.

**S3425.** $\log_2(2+\sqrt3)=1.89996863$. $\beta(\frac15)=0.72192809-0.37999373=0.34193437$. $\beta(\frac17)=0.59167277-0.27142409=0.32024868$. For $c=\frac13$: $z=1/(6-\sqrt{17})=0.532795$, $p^*=0.233602$, $q=0.799193$, $\beta=0.9182958-0.6992908-0.2558902+0.3233850=0.2864998$. $\beta(\frac12)=\frac32-\log_2(1+\sqrt2)=0.2284467$. Chains: every entry of the odd and even chains used for $t\le27$ recomputed from $(2t)^2+2\mathcal S(t-2)$. $\binom{66}{13}$, $\binom{91}{13}$ and $a_{13}$ recomputed exactly; $\binom{79}{26}$ checked to Stirling accuracy, margin $12$ percent; $(94,47)$: $2^{17.86}>2^{17.733}=217760$. $\chi\le t$ gives $\xi\le\mathcal S_{\mathrm{DP}}(t)$ directly, so no monotonicity is needed. The note's "Part 1 is true" is loose: Part 1's lower range end is the digit failure the note itself records.

**S3443.** Grep over `ledger/cards/`: "anti-commutation", "tree-attachment", $D_{\mathrm{tree}}$, $D_{\mathrm{pair}}$ and "elimination trajectory" hit S3443 only. The route and `writeup/diagonal_clifford_intrinsic_qup.tex` Thm (iv) state a different hypothesis ("selected $r$-element cluster has code dimension at most $(2s)^{2\Delta}$"), with no anti-commutation graph. S2523(2) bounds $\xi$ by $|T|M^\Delta$ and its Description says no containing code is formed; block elimination needs one, since $Q_g$ must annihilate the cluster. S2301's $\xi$ constant is $12$; the $6$ in its Description concerns a square root. (2)'s bound holds by S4394(A); the mixed norm reading fails at $g=1$, $n\ge5$. $2\sqrt{2\log_2\gamma}$ at $\gamma=4,2,3+2\sqrt2$ gives $4$, $2\sqrt2$, $4.5105$. Bullets 1, 2 of (3) follow from (A); bullet 3 only on $\mathcal E_t$, so "all three hold without the hypothesis" swaps the tree hypothesis for a tree-wide regime one.

## Flags

- New card taken as given and also rechecked: S4391. Listed in `uses` of S4394.
- Note, S3425 clause 3: $z=0.5327829$, $p^*=0.2336086$ are wrong in the fifth digit; true $z=0.532795$, $p^*=0.233602$. Note, S3424 small check: $z=0.53278$, $p^*=0.23361$, same slip. The value $\beta(\frac13)=0.28650$ and the slope $1.36$ stand, as $p^*$ is stationary. S4392 and S4390 sealed values are unaffected.
- S3443's sealed text cites S2380, now refuted, for the regimes; S4270 holds them.
- S4392 clause 4's $\binom{79}{26}$ was checked only by Stirling here; the batch holding S4392 should recompute it.
