# Referee batch N85

Cards: S0104, S0108, S0111, S0241. Proof pointer: `attacks/round25-exchange/01-basis-exchange.md` (S0241 also `08-referee-01.md`). Verdicts were fixed before reading any History or referee file; for S0241, 08 is its own pointer and was opened after S0104, S0108 and S0111 were written.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0104 | Correct | yes | Prop 2.2 checks clause by clause: $L_{V_1}\otimes L_{V_2}$ is a direct summand spanning $V_1\otimes V_2$, Smith bases multiply, Thm 1.2 gives $e^{\min}$; the $\chi$ clause tensors optimal spans. |
| S0108 | Minor | yes | Every family recomputed. Only slip: route Prop 4.1 writes $P_t=Q_t\sqcup X_{t+1}$ at $t=L$, where $P_L=Q_L$; dimension count ($2L+1$ independent pieces, $2L+1$ blocks) repairs it. |
| S0111 | Overclaimed | unknown | (W) implies the goal, proved. But $e^{\min}\le CM^\theta$ and $a_{\max}\le CM^\theta$ are not shown sufficient for (W): Cor 6.3 proves "(W) at $n$, or $M\ge n^{2+\epsilon}$", which gives the goal, not (W). |
| S0241 | Correct | yes | All five items re-derived: Cor 1.3 for (1), propagation with integral right side for (2), reduction mod $\varpi$ for (3), Cramer and Hadamard for (4), a Smith basis of $L_{V_W}$ over $L_W$ for (5), including the iff. |

## 2. Clauses that stand

**S0111.** (a) (W) at $\epsilon'$ implies $\chi(D^n_5)\ge n^{2+\epsilon}$ for all $\epsilon<5\epsilon'$ and large $n$. (b) The transfer to $\chi(T^{\otimes m})$, through S0302 (S0043 is deprecated but its statement is true). (c) The chain $e^*_T(B)\le e_H(B,T)\le e(B,t)=e^{\min}(V,t)$ for lattice-maximal $B$. (d) $e^{\min}(\mathbf 1_{\Lambda_5})\le\frac15n^{3/5-\epsilon'}$ for all large $n$ is sufficient for (W) when $\epsilon'<3/5$. (e) Not sealed, but what the proof gives: each of $e^{\min}\le CM^\theta$, $a_{\max}(V)\le CM^\theta$ ($\theta<3/10$) implies $\chi(D^n_5)\ge n^{2+\epsilon}$ for small $\epsilon>0$. So the reduction fields `assumes: [S0112]`, `concludes: [S0045]` are sound. (f) Those two forms are sufficient for (W) itself when $\theta<3/25$ and $\epsilon'<3/5-5\theta$, since $M\le N$ gives $CM^\theta\le C'n^{5\theta}$.

## 3. `uses` corrections

- **S0104:** none. S0100, S0101 both invoked.
- **S0108:** none missing among cards. The doubling-chain clause rests on `attacks/round24-k5/03-multiplicity.md` Prop 3.1, which has no card of its own; S0053 mentions it.
- **S0111:** add S4180, invoked for $e^{\min}(V,t)\le a_{\max}(V)$ in the third sufficient form. S0112 stays in `assumes` only.
- **S0241:** none. S0100, S0101, S0240, S0053, S4180 are all invoked. S0053's sealed text is a count; what is used is the depth step of Prop 10.3 in its proof, which I re-proved.

## 4. Notes

**S0104.** $L_{V_j}$ saturated over the DVR, so $R^{2^{n_j}}=L_{V_j}\oplus C_j$, and $L_{V_1}\otimes L_{V_2}$ is a summand of $R^{2^{n_1+n_2}}$ spanning $V_1\otimes V_2$, hence equals $L_{V_1\otimes V_2}$. In Smith bases $L_S(V_1)\otimes L_S(V_2)=\bigoplus\varpi^{a_i+a'_j}Ru_i\otimes u'_j\subseteq L_S(V_1\otimes V_2)$, so the exponent of the quotient is $\le a_{\max}+a'_{\max}$. With $e_j=e^{\min}(V_j,t_j)$, $\varpi^{e_1+e_2}t_1\otimes t_2\in L_S(V_1)\otimes L_S(V_2)$, and Thm 1.2 applies. Last clause: take $V_j$ optimal for $t_j$; $\dim V_1\otimes V_2=\chi(t_1)\chi(t_2)=\chi(t_1\otimes t_2)$.

**S0108.** Recomputed: deep chain (10-exact Prop 10.7): blocks are disjoint flats, all $2L+1$ pieces are block-constant and independent, so $V$ is exactly the block-constant space and the block indicators give $L_S=L_V$. Doubling chain (03 Prop 3.1): private rows fix $a_L,a'_L$, triple rows then force $a_{t-1},a'_{t-1}$ integral, so $L_B=L_V$. Double Haar: $L_Y/L_B\cong R$ via $e_j\mapsto2^{j-T}$. Ladder: $\psi_j=\gamma_{j-1}-i\varpi\beta_j$, $\tilde\psi(\psi_j)=0$ by direct sum, $\psi_{j+1}-\psi_j=\varpi w_j$, $\psi'_1-\psi_1=i\varpi w_1$, quotient $(R/\varpi)^{2m-1}$. The route uses $w_1$ for two vectors (the cross vector and the $j=1$ step); the count $2m-1$ needs both. Targets in a span: Thm 1.2 gives depth $0$ directly, with no basis extension. Rank $2$: S4181.
Files 37 and 47 of round 23 are no longer in the repository, so the sealed citations cannot be followed. The route restates both families, and they match the fingerprints in `attacks/round23-capture/REPORT.md`: my Gram computation gives rank-one cross blocks with $\lambda_{\min}=2^{-m}$ and $2^{-(L-T)}$. Double Haar needs the chains to meet only in the root, which the route's peeling uses silently.

**S0111.** Thm 6.2 checks: Cor 10.2's proof gives $MD_5(T)=o(N)$ exactly for $\epsilon<5\epsilon'$; note S0054's sealed text has the same $\epsilon$ in both places, so this range comes from the route, not the card. Lemma 10.0(b) gives $\nu_T(y)\le e^*_T$ (clear odd denominators), so $\mathrm{Deep}_T=\emptyset$, a contradiction. The constant $-3$ survives real $T$ by slack in S4170(1).
The missing step: for $\theta<3/10$, Cor 6.3 (S2) writes "if $M\ge n^{2+\epsilon}$ there is nothing to prove". That is true of the goal, not of (W). If $M=n^{3}$ then $CM^\theta$ can exceed $n^{3/5}$, and (W) needs depth below $\frac25n^{3/5-\epsilon'}$. The route says so itself (Reading (b): unconditional (W) is formally stronger than the goal). Also, $\epsilon'$ is fixed in the sealed text but (S2) needs it small against $3/10-\theta$, and form 1 needs $\epsilon'<3/5$ (for $\epsilon'\ge3/5$, (W) is unsatisfiable at large $n$ since $T\le1$ makes the bound negative).
So the unproved range is $3/25\le\theta<3/10$; at $\theta$ near $3/10$, (W) would need $M\le n^{2+o(1)}$, the negation of the goal. No counterexample: all of this concerns the unknown $M$ and $e^{\min}$. Suggested fix: "each of these implies the conclusion", with the per-$n$ dichotomy. `$a_N$`, `$M$`, `$e_H$` are undefined in the sealed text but pinned by the route.

**S0241.** Item (1): $b_s\in R$ off $W$, so $t_W$ is integral; $e(W,t_W)=e$ as $e>0$; Cor 1.3 and Thm 1.2; $e\le a_{\max}$ by S4180. Item (2), multiplicity $3$: if $\mu_W\le2$ take the graph on $W$ with one edge per covered point. Each edge gives $b_{s'}=ub_s+r$ with $u\in\mu_4$, $r\in R$. Trivial holonomy on a component gives a nonzero relation among $W$, so some cycle has $u\ne1$, hence $(1-u)b\in R$, $v(b)\ge-2$, and $e\le2$. Item (4), direct: $b_W=\mathrm{adj}(E)t_W|_X/\det E$, so $v(\det E)\ge e$. Item (5): $L_S(V_W)=L_W$; in a Smith basis, a unit value needs $a_i\ge e$ with $t_i$ a unit, which is the sealed exclusion. In that sum, $x\in V_W$ versus $x\in L_{V_W}$ (the form in `08-referee-01.md`) makes no difference, because $x=t_W-\varpi y$ is integral. The first clause of (5) needs the factor $\varpi^{a_{\max}}$ and the direct-summand extension. Judged before opening 08; 08 §§2, 6 agree.

## 5. Flags outside the batch

- S0054: sealed text ties $M\le n^{2+\epsilon}$ to $T\le n^{3/5-\epsilon}$ with one $\epsilon$; S0111 needs the independent range $\epsilon'>\epsilon/5$ of `10-exact.md` Cor 10.2.
- S0240: `proved`, no referee. I re-derived clauses (2) and (3), which S0241(5) uses.
- S0108: `attacks/round23-capture/` no longer holds files 37 and 47, which the sealed text cites; rule 8 pruned them while a card named them by number, not by path.
- S0112 Description repeats "weaker sufficient forms" with $a_{\max}\le CM^\theta$: sound for the goal, not for (W).
- S0360 cites the third sufficient form of S0111. It is unaffected: $a_{\max}\le C\log_2M$ with $M\le N$ is $O(\log n)$, inside the proved range.
