# Referee R15 (round 37)

Cards: S1424, S1426, S1428. Verdicts written from each card's Statement, `uses`, the proof pointer `attacks/round29-depth/41-mod3-target.md` (Prop 3.1, Question 3.2, Theorem 1.2) and the `uses` cards, before any History or earlier referee file was opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1424 | Correct | yes | Hypothesis at $t^{(n)}_{3,0}$, Smolensky (reproved in Notes), $\chi(t^{(n)}_{3,0})\le\chi(T^{\otimes8n})$, monotonicity. Only bookkeeping: monotonicity's source is not in `uses`. |
| S1426 | Minor | yes | Proof divides by $\beta$, but the sealed text allows $\beta\le0$. Repair: then the hypothesis contradicts Smolensky, so the implication is vacuous. |
| S1428 | Minor | yes | Chain checks. Description skips $M\ge2$ (S0925 requires it) and the descent of the span to $\mathbb Q(i)$; both repaired in one line each. |

## 2. Clauses that stand

Not needed: every card is Correct or Minor, and every sealed clause stands.

## 3. `uses` corrections

- S1424: add S0302 (monotonicity of $\chi(T^{\otimes m})$ in $m$: its Note 0, Lean `stabRankP_powVecP_mono`). The Statement of S1420 does not contain it, and the exponential bound needs it between multiples of 8. All listed cards are invoked.
- S1426: none needed. The polynomial conclusion follows from the final clause of S1420 at $\alpha=1/(2\beta)$, a sealed clause. All listed cards are invoked.
- S1428: add S0302, as for S1424. All listed cards are invoked; S0100 supplies $e(B,t)$ and $e^{\min}$.

## 4. Notes

**S1424.** Hypothesis at $f=t^{(n)}_{3,0}$: $\log_2(4\chi)\ge cc_0\sqrt n$ for large $n$. S1420 at $q=3$: $\chi(t^{(n)}_{3,0})\le\chi(T^{\otimes8n})$; rechecked: two Fredkins per data qubit, four $T$ per Toffoli, every register value a function of $x$, so erasure by $\langle+|$ has no phase. With $n=\lfloor m/8\rfloor$, monotonicity and $c'=cc_0/4$, the bound holds for large $m$. The "in particular" holds for every $\epsilon>0$.
Smolensky's form, proved here so the card need not rest on a quote. Let $\deg p=d$ with error $\epsilon$ against $t^{(n)}_{3,0}$, and $N=n-2$. The slices $00,11,10$ of the last two coordinates give $p_0,p_1,p_2$ of degree $\le d$ on $\mathbb F_2^N$ for $t^{(N)}_{3,0},t^{(N)}_{3,1},t^{(N)}_{3,2}$, all correct on $G$ of density $\ge1-4\epsilon$. Over $\mathbb F_4$ put $y_i=1+(\omega+1)x_i\in\{1,\omega\}$; on $G$, $\prod_iy_i=\omega^{|x|}=p_0+\omega p_1+\omega^2p_2$, of degree $\le d$. Since $y_i^{-1}$ is affine in $y_i$, a monomial $y_S$ with $|S|>N/2$ agrees on $G$ with a polynomial of degree $\le d+N/2$. So $|G|\le\sum_{k\le d+N/2}\binom Nk\le2^N(\frac12+(d+1)/\sqrt N)$. At $\epsilon=1/16$ this gives $d\ge\sqrt N/4-1$. So $(\epsilon_0,c_0)=(1/16,1/5)$ is a valid pair for large $n$, and the existence clause of S1423 holds.

**S1426.** For $\beta>0$: $c_0\sqrt n\le C\chi(t^{(n)}_{3,0})^\beta$ gives $\chi(t^{(n)}_{3,0})\ge(c_0\sqrt n/C)^{1/\beta}$. With $n=\lfloor m/8\rfloor\ge m/16$ ($m\ge16$) and monotonicity, or the last clause of S1420, $c=(c_0/C)^{1/\beta}16^{-1/(2\beta)}$ works. Since $\beta<1/4$, $\frac1{2\beta}>2$, and each $\epsilon<\frac1{2\beta}-2$ follows for large $m$.
The slip: the sealed text says only $\beta<1/4$, and the division needs $\beta>0$; $1/(2\beta)$ is undefined at $\beta=0$. Repair: if $\beta\le0$ then $\chi(t_{3,0})\ge1$ gives $\deg_{\epsilon_0}(t^{(n)}_{3,0})\le C$ for all $n$, against Smolensky, so the hypothesis fails and the implication is vacuous.
Route 41 Question 3.2 writes $\chi(t_{3,0})\ge n^{1/(2\beta)}$ without the constant; the sealed $c$ is the correct form, and the Description has it. The sealed bound is stronger than the title's $m^{1/(2\beta)-o(1)}$, and it is proved.

**S1428.** Take $t=t^{(n)}_{3,0}$, $M=\chi(t)$, $n$ large.
(1) Span: scale an optimal decomposition $t=\sum_{i\le M}c_is_i$ so that the $s_i$ have entries in $\mu_4\cup\{0\}$. They are independent by minimality, so Cramer puts $c_i\in\mathbb Q(i)$, and $V=\mathrm{span}_{\mathbb Q(i)}(s_i)$ meets the hypotheses of S0925 once $M\ge2$.
(2) $M\ge2$: if $M=1$ then $t=\mathbf 1_A$, and $(\mathrm L_a)$ at $r=1$, $D=0$ gives $c_0\sqrt n\le2C$, false for large $n$.
(3) S0925 gives a stabilizer basis $B$ of $V$ with $e(B,t)\le C_1\log_2M$. All $M$ coefficients are nonzero since $\chi(t)=M$, and they lie in $\mathbb Q(i)$, so $(\mathrm L_a)$ applies; S0100's $e(B,t)$ is S1427's $D$, the normal forms differing by $\mu_4$ at most.
(4) With $\log_2M\ge1$: $c_0\sqrt n\le C(C_1\log_2M+1)^a\log_2(4M)\le3C(C_1+1)^a(\log_2M)^{a+1}$, so $M\ge2^{c_1n^{1/(2a+2)}}$.
(5) $n=\lfloor m/8\rfloor$, S1420 and monotonicity give the sealed bound for large $m$, and S0023 since $1/(2a+2)>0$. The closing remark of the Description (S1000, S0628) is not sealed.

## 5. Flags outside the batch

- S1423, S1427: $f=0$ is a $0/1$ vector with $\chi(0)=0$, so $\log_2(4\chi(f))$ is undefined there; both must be read for $f\ne0$ ($r\ge1$).
- S1427: "primitive" is not defined by a card in its `uses`; route 41 Section 0 points at S0346, now refuted and superseded by S4200. The form agrees with S0100's $\tau\mathbf 1_A$.
- S1420: its Statement omits monotonicity of $\chi(T^{\otimes m})$, which no card states as a Statement although many cards use it.
- S1420: cites the four-$T$ Toffoli gadget of S0302, which is in that card's Description and Lean module, not its sealed Statement.
- Added after the verdicts, on reading History: S1424, S1426, S1428 stayed `proved` only because they quote Smolensky. The proof in the S1424 note removes that quote. S1421 and S1346 quote the same theorem and could cite that note.
