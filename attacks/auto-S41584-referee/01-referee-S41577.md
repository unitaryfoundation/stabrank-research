# Referee report on S41577

Card: `ledger/cards/S41577-delta-preserving-transfer-from-T-powers-to-any-state-via-T-count.md`
(delta-preserving transfer from $T$ powers to any state through the approximate $T$-count; monotonicity of $\chi_\delta(T^{\otimes m})$ in $m$).

**Verdict: Correct.**

## What I read

- The card S41577 (Statement, Description, Evidence, History, frontmatter).
- `attacks/round64-spectral-point/02-approximate-rank.md`, Section 0 (conventions) and Section 1 (Lemma 1.1 and its proof), which is the proof the card points to.
- The Statements of the two cards in `uses`: S0001 (stabilizer rank, the state $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$) and S0040 (capture and $\chi_\delta$).
- `ledger/README.md`, lines 1 to 135.

## Definitions used

S0040: $\mathrm{cap}_M(\psi)=\max_S\|P_S\psi\|^2$ over sets $S$ of $M$ stabilizer states, and $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$.

Since $\mathrm{dist}(\psi,\mathrm{span}\,S)^2=1-\|P_S\psi\|^2$ for a unit vector $\psi$, this is the same as:

(D) $\chi_\delta(\psi)\le r$ if and only if some span of at most $r$ stabilizer states contains a vector $v$ (not necessarily a unit vector) with $\|v-\psi\|\le\delta$.

"At most $r$" instead of "exactly $r$" is harmless: a span of $r'\le r$ independent stabilizer states gives $\mathrm{cap}_{r'}\ge1-\delta^2$, so the minimum in S0040 is at most $r'\le r$. For $\delta\ge1$ the threshold $1-\delta^2$ is $\le0$ and $\chi_\delta=1$. The proof file states (D) as its convention in Section 0. I checked that (D) is what S0040 says; the proof never needs the approximant to be normalised, which matters because the branch vectors below are not unit vectors.

## The proof, step by step

Let $t=\tau_\epsilon(\psi)<\infty$ and $C$ a Clifford+$T$ circuit on $n+\lambda$ qubits with $t$ $T$ gates and $\|C|0^{n+\lambda}\rangle-\psi\otimes|0^\lambda\rangle\|\le\epsilon$.

**Step 1 (the gadget).** Claim: there are maps $K_b:(\mathbb C^2)^{\otimes t}\to(\mathbb C^2)^{\otimes(n+\lambda)}$, $b\in\{0,1\}^t$, each sending stabilizer states to scalar multiples of stabilizer states or to $0$, with $\sum_bK_b^\dagger K_b=\mathbb 1$ and $K_bT^{\otimes t}=2^{-t/2}e^{i\theta_b}C|0\rangle$.

Check. One $T$ gate on a data qubit $a|0\rangle+b|1\rangle$ is replaced by: CNOT from the data qubit to a magic qubit in state $|T\rangle$, projection of the magic qubit on $\langle b_i|$, then $S^{b_i}$ on the data qubit. With $\omega=e^{i\pi/4}$ I recomputed:
$$\mathrm{CNOT}\,(a|0\rangle+b|1\rangle)\tfrac{1}{\sqrt2}(|0\rangle+\omega|1\rangle)=\tfrac1{\sqrt2}\big[a|0\rangle(|0\rangle+\omega|1\rangle)+b|1\rangle(|1\rangle+\omega|0\rangle)\big].$$
Outcome $0$: $\frac1{\sqrt2}(a|0\rangle+\omega b|1\rangle)=\frac1{\sqrt2}T(a|0\rangle+b|1\rangle)$. Outcome $1$: $\frac1{\sqrt2}(\omega a|0\rangle+b|1\rangle)$, and after $S$: $\frac{\omega}{\sqrt2}(a|0\rangle+\omega b|1\rangle)=\frac{\omega}{\sqrt2}T(a|0\rangle+b|1\rangle)$. So each gadget gives the factor $2^{-1/2}$ and a phase $1$ or $\omega$, on every input, for both outcomes. By linearity the same holds when the data qubit is entangled with the rest. Composing the $t$ gadgets gives $K_bT^{\otimes t}=2^{-t/2}\omega^{|b|}C|0\rangle$. Correct.

For fixed $b$ the corrections are fixed Cliffords and a measured magic qubit is never touched again, so $K_b=(\mathbb 1\otimes\langle b|)\,U_b\,(|0^{n+\lambda}\rangle\otimes\mathbb 1)$ with $U_b$ a Clifford unitary. A Clifford image of a stabilizer state is a stabilizer state, and projecting some qubits of a stabilizer state on computational basis states gives a multiple of a stabilizer state or $0$. So $K_b$ maps a span of $r$ stabilizer states into a span of at most $r$ stabilizer states. Correct.

$\sum_bK_b^\dagger K_b=\mathbb 1$: the $U_b$ depend on $b$, so this is not a one-line identity, but it follows by summing over the last outcome first. The last step is (unitary, then $\langle b_t|$ on one qubit, then a unitary depending on $b_t$), and $\sum_{b_t}G^\dagger|b_t\rangle\langle b_t|G=\mathbb 1$; then induct on $t$, and the first map $|0^{n+\lambda}\rangle\otimes\mathbb 1$ is an isometry. Correct.

**Step 2 (averaging).** Let $r=\chi_{\delta_1}(T^{\otimes t})$ and, by (D), $v$ in a span of $r$ stabilizer states with $\|v-T^{\otimes t}\|\le\delta_1$. Then
$$\sum_b\|K_b(v-T^{\otimes t})\|^2=\|v-T^{\otimes t}\|^2\le\delta_1^2 .$$
There are $2^t$ terms, so some $b$ has $\|K_bv-K_bT^{\otimes t}\|^2\le\delta_1^22^{-t}$, that is $\|K_bv-K_bT^{\otimes t}\|\le\delta_12^{-t/2}$. Correct.

**Step 3 (rescaling).** $w=2^{t/2}e^{-i\theta_b}K_bv$ lies in a span of at most $r$ stabilizer states on $n+\lambda$ qubits and
$$\|w-C|0\rangle\|=2^{t/2}\|K_bv-K_bT^{\otimes t}\|\le\delta_1 .$$
Triangle inequality: $\|w-\psi\otimes|0^\lambda\rangle\|\le\delta_1+\epsilon$. Correct. The rescaling by $2^{t/2}$ is allowed because (D) does not ask for a unit approximant.

**Step 4 (removing the ancillas).** $\mathbb 1\otimes\langle0^\lambda|$ has norm $1$, sends stabilizer states to multiples of stabilizer states or $0$, and sends $\psi\otimes|0^\lambda\rangle$ to $\psi$. So $w'=(\mathbb 1\otimes\langle0^\lambda|)w$ lies in a span of at most $r$ stabilizer states on $n$ qubits and $\|w'-\psi\|\le\delta_1+\epsilon$. By (D), $\chi_{\delta_1+\epsilon}(\psi)\le r=\chi_{\delta_1}(T^{\otimes t})$. Correct. This is the claim at $m=t$.

**Step 5 ($m>t$).** Use $K_c=\mathbb 1_t\otimes\langle c|$, $c\in\{0,1\}^{m-t}$. Then $\sum_cK_c^\dagger K_c=\mathbb 1$, each $K_c$ is a stabilizer map, and $K_cT^{\otimes m}=2^{-(m-t)/2}\omega^{|c|}T^{\otimes t}$. Steps 2 and 3 verbatim, starting from $v$ in a span of $r=\chi_{\delta_1}(T^{\otimes m})$ stabilizer states within $\delta_1$ of $T^{\otimes m}$, give a vector in a span of at most $r$ stabilizer states on $t$ qubits within $\delta_1$ of $T^{\otimes t}$. So $\chi_{\delta_1}(T^{\otimes t})\le\chi_{\delta_1}(T^{\otimes m})$, with the same $\delta_1$. Correct. With Step 4: $\chi_{\delta_1}(T^{\otimes m})\ge\chi_{\delta_1}(T^{\otimes t})\ge\chi_{\delta_1+\epsilon}(\psi)$.

**Step 6 (the "in particular").** For $\delta\le1$ and $m\ge m'$: take $\psi=T^{\otimes m'}$, $\epsilon=0$, $\delta_1=\delta$. Since $TH|0\rangle=|T\rangle$, $\tau_0(T^{\otimes m'})\le m'\le m$, so $\chi_\delta(T^{\otimes m})\ge\chi_\delta(T^{\otimes m'})$. (Step 5 alone also gives it.) For $\delta>1$ both sides are $1$. So $\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$ for every $\delta\ge0$, including $\delta=0$ (exact rank). Correct.

## Is the Statement what the proof proves

Yes. The Statement and Lemma 1.1 of the proof file agree word for word in content: same definition of $\tau_\epsilon$ (ancillas allowed, returned to $|0^\lambda\rangle$ up to the error), same quantifiers (every unit $\psi$, all $\delta_1,\epsilon\ge0$ with $\delta_1+\epsilon\le1$, every $m\ge\tau_\epsilon(\psi)$), same inequality, same direction. The monotonicity sentence is Step 5.

Edge cases, all fine:
- $\tau_\epsilon(\psi)=\infty$: no $m$ qualifies, the claim is empty.
- $t=0$: $T^{\otimes0}$ is the scalar $1$, $C|0\rangle$ is a stabilizer state, and Step 4 gives $\chi_\epsilon(\psi)\le1$.
- $w'=0$ can happen only if $1=\|\psi\|\le\delta_1+\epsilon$, where $\chi_{\delta_1+\epsilon}(\psi)=1$ anyway.
- The hypothesis $\delta_1+\epsilon\le1$ is not used. For $\delta_1+\epsilon>1$ the right side is $1$ and the inequality is trivial. The hypothesis is harmless.
- The number of qubits changes along the proof ($t$, then $n+\lambda$, then $n$). At each stage the stabilizer states are those of the current register, which is what S0040 needs for $\psi$ on $n$ qubits.

## Frontmatter

- `uses: [S0001, S0040]`. These are exactly the ledger cards the proof invokes (the definitions of stabilizer state, $|T\rangle$, and $\chi_\delta$). The gate-teleportation gadget is proved inline (Step 1 above), so no further card is needed. Declared status of both: `stated`, kind `definition` (definitions are sound by the protocol).
- No `assumes`/`concludes`: right, this is not a reduction.
- `related: [S4233, S0302, S41576]`: context only.
- `proofs` points to a file in the repository and `## Evidence` names Section 1, which exists and contains the proof. `status: proved` is justified.
- Nothing in `uses` blocks an effective status of `refereed` once a referee file is attached.

## Remarks

1. The only step that is quoted without computation in the card is the gadget identity $K_bT^{\otimes t}=2^{-t/2}e^{i\theta_b}C|0\rangle$ and $\sum_bK_b^\dagger K_b=\mathbb 1$. Both are standard and both check (Step 1). The second needs the "sum over the last outcome first" argument because the Clifford $U_b$ depends on $b$; a one-sentence justification in the proof file would help a reader.
2. The lemma is sharp in $\delta$ for the reason the Description gives: a single postselected branch would cost $2^{t/2}$ in the error. The averaging uses only $\sum_b\|K_bx\|^2=\|x\|^2$ and the fact that all $2^t$ branches give the same vector up to a unit scalar with the same norm $2^{-t/2}$. If the branch norms were unequal the pigeonhole would have to be weighted; here they are equal, so the plain pigeonhole is right.
3. The approximant produced is in general not a unit vector and not the projection. This is consistent with S0040 through (D).
4. The lemma also covers $\delta_1=0$: $\chi(T^{\otimes m})\ge\chi_\epsilon(\psi)$ for $m\ge\tau_\epsilon(\psi)$, and exact monotonicity $\chi(T^{\otimes m})\ge\chi(T^{\otimes m'})$ for $m\ge m'$.
5. For the use in S41584 only Step 5 is needed (monotonicity at fixed $\delta$), and it holds with no restriction on $\delta$.

## Not done

- I did not read the related cards S4233, S0302, S41576 (they are not in `uses` and the proof does not depend on them). In particular I did not check the Description's remark that S4233 is the Dicke case with $\delta_1=\epsilon=\delta'/2$.
- I did not check the remarks after Lemma 1.1 in the proof file ($\tau_\epsilon(\Psi^{\otimes N})\le N\tau_{\epsilon/N}(\Psi)$, the Ross–Selinger count); they are not part of the card.
- No computation was run; the gadget identity was checked by hand for one $T$ gate and extended by linearity and induction.
- I did not run `ledger/build.py` or check `statement_sha`.
