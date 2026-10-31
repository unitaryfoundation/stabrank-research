# Referee Q21 (group P12), round 38

Date 2026-10-31. Independent referee of `attacks/round38-prove/P12-note.md`. I did not write these proofs. Every step below was rederived by hand; no computation.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S0361 | Correct | yes | S4431 at $\tau=n^{-3+2\epsilon}$ forces capture $o(1)$ for $0<\epsilon<3$, all three $T$ cases recomputed; one line in the layer makes WHC false for $\epsilon\ge3$, where the conclusion is false; S4233 display transfers. |
| S1342 | Correct | yes | $C=16$ rechecked: Lemma 2 costs $a+(a+1)+a$ ANDs, $4L(3a+1)\le16La^2$; majority is S1420's third inequality; F1 to F4 read in `01_transfer.tex`; Consequently holds with $n=\lfloor m/8\rfloor$. |
| S4430 | Correct | yes | (1) S4234(1),(4), Lemma A, S4213(1). (2) Blocks and log law, constants recomputed. (3) Mod $\varpi$ recursion on $X$, S0141 for actual sub-sums. (4) Uniqueness. Sieve-pair check reproduced. |
| S4431 | Correct | yes | Split $L^2(U)\oplus R$, Cauchy-Schwarz on $\kappa\ge\tau$, Form II $\psi\perp R_0$, monomial count all rederived; agrees with route 05 Thm 3.1, Lemma 3.4 at $k=5$; equality at $M=1$ verified. |

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S0174 | Outcome B, no counterexample: undefined at $n=6$, $T=0$; no $\epsilon,\epsilon'$ relation; vacuous dichotomy; mis-stated last clause; successor S4430 | yes | $K=1$, $e^*=0$, $\beta=-3.8$ checked; $\beta/\log_2K$, $W_{-1}$ have no definition in card or `uses`. Prover's $\kappa=0$ is only a reading. Deprecate, not refute. |

## `uses` corrections

- S0361: add S0041, S4431 (the plan has both). All present entries are invoked.
- S1342: add S1420 (the plan has it). No cycle: S1420 lists S1342 only under `related`.
- S4430, S4431: none. S0030 and S0182 appear only in the note's fault list and sanity check, not in a proof step.

## Notes

**S4431.** Step 1: $r_h$ has modulus $2^{-d_h/2}$ on $A_h\setminus U$, so $|\langle\psi_\sigma,r_h\rangle|\le(\nu_h/N)^{1/2}$. Form II: $a'_h=0$ gives $A_h\cap\Lambda\subseteq U$, so $r_h$ vanishes on $\Lambda$ and $P_0\psi_\sigma=\psi_\sigma$. Step 2: range $B\subseteq R$ because $(1-P_0)r_h\in R_0\subseteq R$, so $R=R_0\oplus$ range $B$. Step 3: the chain ends at $\mathrm{cap}(R_{\ge\tau})\le|\mathcal H|/(N\tau)$. Step 4 holds at $k=1$ and $k=n$. Ranges: $\mathcal H=\emptyset$ and $I=\emptyset$ are fine. Check at $M=1$: $\nu=2$, $K=1/2$, both sides equal $2/N$.

**S0361.** Readings checked against the source, `attacks/round24-k5/05-straighten.md`. Conj 3.7 has $n\ge n_0$, "some stabilizer basis $S$ of $V$", and Lemma 3.4 form with $\nu_h=a_h'^22^{-d_h}$; the sealed S0066 cites Thm 3.1, whose weights are "admissible". Both forms and all admissible weights are inside S4431, so the implication holds under every reading.

- $0<\epsilon<3$: $M/(N\tau)\le240n^{-\epsilon}$; first term $0$ at $T<0$, $\le240n^{\epsilon-3}$ at $0\le T<1$, $\le32\cdot240\,n^{-9\epsilon}$ at $T\ge1$. The middle case is where $\epsilon<3$ is needed. Uniform in $T$.
- $\epsilon\ge3$: the conclusion is false ($\chi_\delta\le N\le n^5\le n^{2+\epsilon}$), so the vacuity is essential. Attacked: one-element family, the only stabilizer basis is $s$ up to phase, $T<1$ forces $h$ high, $U=\emptyset$, $R_0=0$ and $P_0=1$ in Form II, $\nu\ge2$, $1/\nu\le1/2<n^3\le\tau$. WHC fails at every $n\ge6$. The remark for $\epsilon\ge3/2$ also holds.
- Transfer: S4233's display at $\delta'=1/2$, $\epsilon=1/4$ ($n\ge5$ needed for $k\le n$, harmless). $c_0n\log_2n\le m$ needs $n\le m$, which holds for large $m$. Gives $m^{2+\epsilon/2}$ at every large $m$.
- $\delta$ is read in $[0,1)$. S0040 does not seal $\delta\ge0$; at $\delta\le-1$ the literal $\chi_\delta$ is $1$, which no one means. A reading, not a fault.

**S1342.** F1 is `lem:mono`, F2 `lem:erase`, F3 `lem:toffoli`, F4 `lem:weight`. I read the four proofs and redid the Toffoli phases: $\omega^{-2ab+4abt}$, then $H$ and $S$ on $g$. Two remarks. F3's "fixed" multiple is not in the lemma's text but follows by linearity, as Tof is invertible. "Fresh target" in F4 is in the lemma's proof (full and half adder both target fresh $d$), not its statement, and it is what makes the circuit an AND program.

Lemma 1: restriction and dropping wires are covered by the opening paragraph of the tex Proof section. Lemma 2: $q\le2^a$ gives $v\le2q-2<2^{a+1}$, $v+d\le2^{a+1}+q-2<2^{a+2}$; $\sigma=1$ iff $v\ge q$. Checked at $q=2$ and $q=2^a$. $3a+1\le4a$ for $a\ge1$. $j>n$ gives the zero vector, trivial. Consequently: $\lfloor m/8\rfloor\ge m/16$ for $m\ge16$; the case $\alpha\le0$ uses $\chi\ge1$; any $j=j(n)$ is covered.

**S4430.** $b\in\mathbb Q(i)^M$ from independence at $M=\chi$; $\mu_4$-valued $\tau_l$ is carried by S0160 ($E$ over $R$) and S4234, and a global scalar moves into $b$. Lemma A: for $T'\le T$, $H_T\subseteq H_{T'}$, $U_{T'}\subseteq U_T$, restriction does not raise depth; rechecked, direction right. Clause (1): the two choices of $\epsilon''$ both give $T\le T_2$ and $\mathrm{thr}_{T_2}\ge0$ for large $n$. $K\ge1$ from $t_X\ne0$, then $1\le|W_{e^*-1}|\log_2K$ gives $K\ge2$.

Clause (2): S4213(1) applies with $r=r_j$, since $j+r_j\le e^*-1$ by the definition of levels. Log law: $C\log_2|W_j|\ge1$ with $\log_2|W_j|\ge0$ forces $C>0$ and $|W_j|\ge2$. Constant: $c=\min(1/(5C(2+\epsilon)),1/27)$ works, using $a_N\le5\log_2n+1$.

Clause (3): $e_H\ge1$ gives $e_H=-\min_{h\in H}v(b_h)$; low pieces vanish off $U$; integrality for $j+1\le e_H$; $\varpi c_j=c_{j-1}+\sum_{J_j}g'_hs_h$; $\mu_4$ and units reduce to $1$ mod $\varpi$; $j=0$ is the dependence of $J^{\rm a}_0$; S0141's last clause gives the rank, $c^{\rm a}_j$ being a nonzero multiple of $w_{W^{\rm a}_j}$. Nothing is claimed on $U$, correctly. Clause (4) is immediate. The sieve pair reproduces: $g=(i,i)$, $c_0=\varpi t$, $c_1=t$, Smith $(0,2)$, $|W_1|\log_2K=2$.

**S0174.** Entries at $n=6$: three disjoint pairs cover the six points of $\Lambda_5$; $X^{\otimes6}$ maps to $W_6$, $\chi=3$ by S0030; $T=0$, $L=\emptyset$, $U=\emptyset$, all hypotheses hold for every $\epsilon\ge0$ and $\epsilon'$; $N=6$, $a_N=3$, $\beta=-3.8$, $K=1$, $\ker E=0$, $g=(1,1,1)$, $e^*=0$. S0164 defines classes only at depth $e\ge1$, S4213 and S4214 assume $e^*\ge1$, so $W_{-1}$ has no definition, and $\log_2K=0$ is a division by zero. The prover's $\kappa=0$ assumes levels below $e^*$; extending $J_0$ gives $\kappa=1$. The fault stands either way.

Fault 2: at $\epsilon=3$ the size hypothesis is empty ($M\le N\le n^5$). I found no card bounding $\chi(D^n_5)$ below $n^{5/2}$ (S0310 gives order $n^5$), so a piece of dimension above $n^{1/2}$ is not forced by counting. Fault 3: $a_{\max}(E_{W_{j^*}})\ge e^*>\max(0,\beta)\ge\beta/\kappa$ at the last nonempty level, so the first alternative always holds in range; the inclusive dichotomy is true and empty there, not false. Fault 4: at $0<T\le a_N$, $\beta<0$, so $\beta/(C\log_2M)$ is not $\Omega(T/\log n)$; hypothesis and conclusion concern different classes when $e_H>e^*$.

S4430 contains the true content of all clauses. No card lists S0174 in `uses`, `assumes` or `concludes` (grep), so deprecating it taints nothing. Ids S4430 and S4431 are free in `ledger/cards/`.

## Flags

- New cards cited in this batch: S4431, by S0361. Taken from this batch, where it passes independently.
- S0361 and S0066 are `parked`; S0361 now gives S0066 a chain to the goal, coordinator's call. S0066's sealed text fixes neither $n_0$ nor weights, and WHC fails for $\epsilon\ge3/2$.
- S0302's sealed Statement does not contain F1 to F4. S1342 and S1420 rest on lemmas of its pointer `writeup/series/01_transfer.tex`, which I read in full for those four.
- S0361's Description still says the proof is missing; append when the status moves.
- S0174's Evidence records "first and last clauses are correct"; the last clause's $\Omega$ fails at small $T$. History only.
- Lemma A has no card of its own; S4430's proof contains it.
