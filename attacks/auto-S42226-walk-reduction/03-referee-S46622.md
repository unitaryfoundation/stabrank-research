# 03-referee-S46622

Referee of card S46622 (reduction WALK_qp $\Rightarrow$ SRE_qp), proof "Proof of Theorem A" in `01-agent-walks.md`.

## (a) The qubit reduction from S41400(5)

S41400(5) (refereed) defines $\Psi_q^{\min}(s,m)=\inf\{\Psi_q(f):f\in(\mathbb C^2)^{\otimes m},\|f\|=1,\chi(f)\le s\}$, $\Psi_q^{\min}(s)=\inf_{n\ge1}\Psi_q^{\min}(s,n)$, $m(s)=\lfloor2(s-1)\log_2(2s)\rfloor$, and states, for every $q\ge1$ and $s\ge2$, $\Psi_q^{\min}(s)\ge(2s)^{-2q}\Psi_q^{\min}(s,m(s))$. At $q=2$ this is exactly $\Psi_2^{\min}(s)\ge(2s)^{-4}\Psi_2^{\min}(s,m)$, with the same $m$. Confirmed.
- The use is sound: $\Psi_2(f)\ge\Psi_2^{\min}(s)$ for every unit $f$ with $\chi(f)\le s$ (any $n$), by definition of the infimum.
- It then suffices to bound $\Psi_2(f')$ from below uniformly over unit $f'$ on exactly $m(s)$ qubits with $\chi(f')\le s$, which is what the proof does.
- $m(s)\ge\lfloor2\cdot1\cdot2\rfloor=4\ge1$ for $s\ge2$, so WALK (which quantifies over $m\ge1$) applies.
- The factor is $(2s)^{-4}=\frac1{16s^4}$, matching the prefactor of the display.

## (b) Length bound and constants

- Theorem 1(3) (S46620, assumed) with $k\le s$ terms gives $L\le1+(k-1)(m+1)\le1+(s-1)(m+1)=s+(s-1)m$.
- With $m\le2(s-1)\log_2(2s)$: $L\le s+2(s-1)^2\log_2(2s)$.
- $\le2s^2\log_2(2s)$ iff $s\le2(s^2-(s-1)^2)\log_2(2s)=2(2s-1)\log_2(2s)$. For $s\ge1$, the right side is at least $2(2s-1)\ge s$. Correct.
- So $\log_2L\le1+2\log_2s+\log_2\log_2(2s)$; since $L\ge2$ gives $\log_2L\ge0$ and $x\mapsto2^{-c_1x^2}$ decreases on $x\ge0$, WALK gives the display. The case $L=1$ gives $\Psi_2(f')=1$, above the display since $A_1\ge1$.
- The phases: $f'=\sum c_i\phi_i=\sum c_ie^{i\theta_i}\psi_{t_i}$, so $f'$ is in the walk span. Correct.
- Constant. With $x=\log_2s\ge1$, the total exponent is $E(x)=4+4x+\log_2A_1+c_1(1+2x+\log_2(1+x))^2=4c_1x^2+O(x\log x)$. For $c>4c_1$, $E(x)-cx^2\to-\infty$, so $\sup_{x\ge1}(E(x)-cx^2)=:\log_2A<\infty$, and $A$ depends only on $(A_1,c_1,c)$. For $\chi(f)\ge2$ take $s=\chi(f)$; for $\chi(f)=1$, $\Psi_2(f)=1\ge A^{-1}$ (indeed $A\ge2^{E(1)-c}$ and one can take $A\ge1$). Every $c>4c_1$ works. Correct.
- Threshold. $4c_1<\frac1{8\log_215}$ iff $c_1<\frac1{32\log_215}\approx1/125.0\approx0.0080$; then any $c\in(4c_1,\frac1{8\log_215})$ gives S42226. Correct.

## (c) Part 2 via S42227(1)

S42227's Statement assumes only $A_0\ge1$ and $c>0$ with the SRE bound for all $n$ and all unit $f$; clause (1) uses nothing else; the threshold enters only clauses (2) and (3). Part 1 supplies exactly that hypothesis with $(A_0,c)=(A,c)$ for every $c>4c_1$ (and $A\ge1$ may be assumed). So part 2 holds. Domain: S42227(1) is stated for $\lambda k>\log_2(13A)$; at equality the right side is $0$ and the bound $\log_2\chi\ge0$ is trivial. So "for all $k$ where the right side is defined" is correct.

I also read the proof of S41400(5) (`attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Theorem 1 (5)): cluster codes of S41160(1) with $m_a\le m(s)$, a code $\mathcal C_{a^*}$ with $\|P_{\mathcal C_{a^*}}f\|^2>\frac1{2s}$, then coset splitting (3) and monotonicity of $\Psi_q^{\min}(s,\cdot)$ in the qubit number. The projection keeps $\chi\le s$ (a code projection sends a stabilizer state to a multiple of one, or to $0$). This is the form used.

## (d) Converse and frame-route constants

**Converse.** Each walk state is a stabilizer state (lemma (R)), so a unit $f$ in the span of a walk of length $L$ has $\chi(f)\le L$. The bound $A^{-1}2^{-c\log_2^2\chi}$ decreases in $\chi\ge1$, so SRE$(A,c)$ gives $\Psi_2(f)\ge A^{-1}2^{-c\log_2^2L}$: WALK$(A,c)$. Correct. As the Description says, this loses nothing but does not turn a positive S42226 into a positive S46621 (threshold four times smaller); "up to the factor $4$" is the right phrasing.

**Frame route.** S44140(1) (refereed): $\Psi_2(f)\ge(\sum_ip_i)^4/(kS^2)$. For a frame $U$ of unit stabilizer states with Gram eigenvalues in $[\lambda,\Lambda]$ and $f\in\mathrm{span}\,U$: $\sum_up_u=\langle f|VV^*|f\rangle\ge\lambda$ (nonzero spectrum of $VV^*$ = that of $G$), and $S=\|G\|_F^2\le|U|\Lambda^2$. So $\Psi_2\ge\lambda^4/(|U|^3\Lambda^4)$. Correct. Window $(\frac12,\frac32)$ gives $\frac1{81}|U|^{-3}$; with $|U|\le2^{A\log_2^2(2s)}=2^{A(\log_2s+1)^2}$ this is SRE at every $c>3A$ (and no better from this bound). $3A<\frac1{8\log_215}$ iff $A<\frac1{24\log_215}\approx0.0107$. Correct, read as a statement about what S44140(1) delivers.

## (e) Well-formedness of the Statement

- WALK$(A_1,c_1)$ is well defined: the inequality of S46621 with its quantifiers ($m\ge1$, walks of length $L\ge2$, unit $f$ in the span), constants $A_1\ge1$, $c_1>0$, threshold dropped. Parts 1 and 2 are stated for WALK, so they hold for any $c_1>0$, as proved.
- "In particular" is correct: a positive answer to S46621 gives WALK$(A_1,c_1)$ with $c_1<\frac1{32\log_215}$, so $4c_1<\frac1{8\log_215}$; pick $c$ strictly between and part 1 gives the inequality of S42226 with constants $(A,c)$, $0<c<\frac1{8\log_215}$. So `assumes: [S46621]`, `concludes: [S42226]` are right.
- The Statement is not yet sealed (no `statement_sha`), so the optional wording changes below can still be made.
- Header: `kind: theorem` with `assumes`/`concludes` matches the reduction convention (as S42227). `uses` covers S0001, S41400, S46620, S42227; S46060 enters only through the definition in S46621.

## Required fixes

No mathematical fix is required. One bookkeeping fix:
1. The `proofs` pointer `attacks/auto-S42226-walk-reduction/README.md#01-agent-walks` does not resolve: README.md has no anchor `01-agent-walks` and does not contain the proof (it is in `01-agent-walks.md`, section "Proof of Theorem A"). Either point to `attacks/auto-S42226-walk-reduction/01-agent-walks.md` or add the anchor and the proof to README.md (as in `attacks/auto-S42226-sre-quasipoly-wte/README.md`) before the card is built.

## Optional remarks

1. Statement: spell out the quantifiers of WALK ("for every $m\ge1$, every rotation walk of length $L\ge2$ on $m$ qubits, and every unit $f$ in its span") rather than "the inequality of S46621", so the card reads on its own.
2. Statement, "In particular": add the reason, $4c_1<\frac1{8\log_215}$ iff $c_1<\frac1{32\log_215}$.
3. Part 2: "where the right side is defined" means $\lambda k\ge\log_2(13A)$; S42227(1) states it for $>$, and equality is trivial. Writing $\lambda k>\log_2(13A)$ would match S42227 exactly.
4. Part 1 "Hence": $A\ge1$ can be assumed (needed for $\chi(f)=1$ and for S42227's hypothesis $A_0\ge1$); a word in the proof would close this.
5. Description, frame route: say "through S44140(1)" before "only if", since other arguments on frames are not excluded.

Verdict: Correct