# Referee report on S45342

Referee: fresh-context agent, 2026-12-03. Did not write the proof.

## Inputs read

- Card S45342 (Statement and Description) and its proof `02-consequence.md`.
- Card S45340 (Statement) and its proof `01-depth.md` (not re-refereed; used as given).
- Card S2301 (definition of $\xi=\Lambda_S^2$) and card S2300 (where $\Lambda_S$ appears on unnormalised vectors).
- Card S45100 itself could not be opened: this session had no directory listing, and the generated dossiers and object indexes predate it. BWX is checked against the form given in the referee brief and restated in S45342 and `02-consequence.md`: constants $A,C$; every $n$; every nonzero $b\in L_n$; $\xi(b)\le A\|b\|^{2C}$. That $L_n$ there is the Barnes–Wall lattice of S45101 also comes from those restatements, not from the card. The coordinator should compare it with S45100's `## Statement` (one line).

## Check 1: hypothesis BWX as stated in S45100

- The proof applies BWX to one vector, $b=\varphi^{j}u_p$, $j=j_r(n)$, on the same $n$ as $p$.
- It needs $b\in L_n$ and $b\ne0$. Membership is S45340, used for the same $L_n$ (S45101's recursion $L_0=\mathbb Z[i]$, $L_n=\{(a,a+\varphi c)/\sqrt2\}$) and the same $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$. Nonzero is clear: $\|u_p\|=1$ and $\varphi\ne0$.
- $j_r(n)\ge0$ (take $d=0$), so $\varphi^{j}$ is a Gaussian integer power and $b$ makes sense for every $r\ge1$; for $r=1$, $j_1(n)=0$.
- $\|b\|^2=|\varphi|^{2j}\|u_p\|^2=2^{j}$. S45340's Statement gives only membership, but this norm is immediate. Then BWX reads $\xi(b)\le A(2^{j})^{C}=A2^{jC}$.
- So BWX is used exactly in the stated form, with the same $(A,C)$ for all $n$. No uniformity beyond what BWX gives is needed.

## Check 2: homogeneity of the extent, $|\phi|^2 = 2$

- S2301 writes $\xi(|v\rangle)=\Lambda_S(|v\rangle)^2$ and states bounds $\xi(v)\le(\cdot)\|v\|^2$ for arbitrary, not normalised, $v$. S2300(1) does the same ($\xi(v)\le d_1\|v\|^2$ for every $v$ in a code).
- $\Lambda_S$ is the atomic $\ell^1$ norm: the least $\sum|c_j|$ over $v=\sum c_js_j$ with normalised stabilizer states $s_j$ and complex $c_j$. That is the Bravyi et al. extent, extended to all vectors. A decomposition of $v$ scales to one of $\lambda v$ with $\ell^1$ mass multiplied by $|\lambda|$, and back. So $\Lambda_S(\lambda v)=|\lambda|\Lambda_S(v)$ and $\xi(\lambda v)=|\lambda|^2\xi(v)$ for every $\lambda\in\mathbb C$.
- $|\varphi|^2=|1+i|^2=2$, so $\xi(b)=|\varphi^{j}|^2\xi(u_p)=2^{j}\xi(u_p)$. Correct.
- The definition is invariant under the qubit order, so the convention that $(a,w)$ splits on the first qubit does not matter.

## Check 3: main inequality and corollary

**Main inequality.**
- From Checks 1 and 2: $2^{j}\xi(u_p)=\xi(b)\le A2^{jC}$. Dividing by $2^{j}>0$ gives $\xi(u_p)\le A2^{(C-1)j_r(n)}$.
- No sign condition on $C-1$ is used. The step holds for every real $C$.
- It holds for every $n$, every $r\ge1$ and every $p$ of degree at most $r$, as stated, because S45340 covers exactly that range.

**Value $j_3(n)=\lfloor n/3\rfloor$** (rechecked, although S45340 is given).
- $d-2\lceil d/3\rceil$ equals $m$ at $d=3m$, $m-1$ at $d=3m+1$, and $m$ at $d=3m+2$.
- For $n=3m$, $3m+1$ or $3m+2$, the maximum over $0\le d\le n$ is $m=\lfloor n/3\rfloor$.
- The main inequality uses $j_3(n)$ exactly. So the sign of $C-1$ does not matter in this step either.

**Corollary $C\ge1+3\alpha$.**
- Fix the infinite set $N$ of $n$ with $\log_2\xi(u_{p_n})\ge\alpha n-o(n)$. "Cubic" means degree at most 3, which is the case $r=3$ of the main inequality.
- For $n\in N$: $\alpha n-o(n)\le\log_2A+(C-1)\lfloor n/3\rfloor$.
- Divide by $n$ and let $n\to\infty$ in $N$. $\log_2A/n\to0$, $o(n)/n\to0$, and $\lfloor n/3\rfloor/n\to1/3$. So $(C-1)\lfloor n/3\rfloor/n\to(C-1)/3$ whatever the sign of $C-1$.
- Hence $\alpha\le(C-1)/3$, that is $C\ge1+3\alpha$. No assumption $C\ge1$ is needed.
- For $\alpha\le0$ the conclusion is weak but still true as stated.

**Bookkeeping (not a mathematical issue).**
- The card is `kind: theorem` and its Statement assumes the open conjecture S45100. But S45100 is only in `related`, and the card has no `assumes`/`concludes` fields.
- CLAUDE.md asks that an implication between open statements be a reduction card with `assumes`. The conclusion here is not a card, so the rule does not strictly apply.
- Still, `assumes: [S45100]` would keep the ledger graph from treating S45342 as unconditional. The coordinator may want to add it. The title already begins "reduction -".

## Check 4: Description remarks (not part of the Statement)

**CCZ value.**
- $|{\rm CCZ}\rangle={\rm CCZ}|{+}{+}{+}\rangle=u_p$ with $p=x_1x_2x_3$, so it is a cubic phase state.
- $\xi(|{\rm CCZ}\rangle)=16/9$ and extent is multiplicative on tensor products of states of at most 3 qubits. Both facts are from Bravyi, Browne, Calpin, Campbell, Gosset and Howard, "Simulation of quantum circuits by low-rank stabilizer decompositions" (Quantum 2019). I accept both as known published facts. I did not re-derive them here.
- So with $n=3m$, $\xi(u_{p})=(16/9)^m$ exactly, and $\alpha=\frac13\log_2\frac{16}9=\frac13(4-2\log_23)=0.27669\ldots$ for $n\in3\mathbb N$. "Infinitely many $n$" allows this.
- $1+3\alpha=1+\log_2(16/9)=1.8301$. The directly computed bound is the same: $(16/9)^m\le A2^{(C-1)m}$ for all $m$ gives $C-1\ge\log_2(16/9)$.
- "$C\ge1.83$" is correct, as a rounding of $1.8301$.

**Threshold.**
- $\log_2(12/5)=\log_212-\log_25=3.58496-2.32193=1.26303$, so $1+\log_2(12/5)=2.26303$.
- $1+3\alpha>2.26303$ iff $\alpha>0.42101$. "$\alpha>0.421$" and "$C>2.263$" are correct.
- That S42214 gives $C\ge2.263$ "through S45103" rests on S45103 turning BWX$(A,C)$ into rank-extent of degree $C-1$. This is consistent with S42214's title ($S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$). I did not open S45103.

**Question CUBX remark.**
- $\xi(u_p)\le A2^{\beta n}$, $\beta=(C-1)/3$, follows from $\xi(u_p)\le A2^{(C-1)\lfloor n/3\rfloor}$ only when $C\ge1$.
- For $C<1$ one needs $\lfloor n/3\rfloor\ge(n-2)/3$ and $A$ replaced by $A2^{2(1-C)/3}$.
- The point is moot: the CCZ family already forces $C\ge1.83$ under BWX. It is a minor imprecision, not an error.
- The window "$C\in[4,4.2635]$" uses S45103's threshold $C\le4.2635$ ($=1+3.2635$), which I did not check. The arithmetic is consistent with S43105's dossier (extent degree $\le3.2635$).

**Proof-file remarks.** These are in `02-consequence.md` only, not on the card.
- The average over quadratic phases of $|E_x(-1)^{p+q}|^2$ is at least $2^{-n}$ by Parseval over the linear part alone. The bound $\xi(u_p)\le2^n$ (squared $\ell^1$ of the computational expansion) is also correct.
- The Liu–Winter "collapse" remark ($\xi=1/F$ for Clifford+CCZ lattice states) was not checked. It is not used.

## Summary

- The proof is three lines and each is correct:
  - membership from S45340;
  - homogeneity of degree 2 of $\xi=\Lambda_S^2$, with $|\varphi|^2=2$;
  - one application of BWX at $\|b\|^2=2^{j}$.
- The corollary follows by a limit along the given infinite set. It is valid for either sign of $C-1$, since $\lfloor n/3\rfloor/n\to1/3$.
- The Description's numbers (1.83, 0.277, 0.421, 2.263) are correct. The CCZ inputs are published facts that I accept.
- Residual caveat: S45100's card was not opened directly (see Inputs). The match of BWX's form rests on the brief and the restatements.

## Verdict

Verdict: Correct — the bound follows from S45340's membership, the degree-2 homogeneity of $\xi=\Lambda_S^2$ with $|1+i|^2=2$, and one use of BWX at $\|b\|^2=2^{j_r(n)}$, and the corollary is a valid limit for either sign of $C-1$.
