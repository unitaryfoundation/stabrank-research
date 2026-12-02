# Referee report: S41576

Card: `ledger/cards/S41576-reduction-RG-implies-exponential-approximate-stabilizer-rank-of-T-powers.md`

Reduction: the robust gap RG (S41575) implies $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$, $\chi_{\delta/2}(T^{\otimes m})\ge\rho^N$ for $m\ge\tau_{\delta/2}(\Psi^{\otimes N})$, and $\chi_\delta(T^{\otimes m})\ge\rho^{\lfloor m/t\rfloor}$ for an exact Clifford+$T$ witness.

**Verdict: Correct.** (The three clauses of the Statement are proved from S41568 and S41577. The link to `concludes` for a general witness also needs a literature synthesis bound that is not carded; see Remark 1.)

## What I read

- The card S41576 (Statement, Description, Evidence, History).
- `attacks/round64-spectral-point/02-approximate-rank.md`, whole file; Sections 1 and 2 are the proof (Lemma 1.1, Theorem 2.1).
- Statements of S0001, S0040, S41561, S41568, S41577 (`uses`), S41575 (`assumes`), S0023 and S41800 (`concludes`).
- S41568 was refereed first: `02-referee-S41568.md`, Correct given the literature card S41567.
- S41577 was taken as given (declared `refereed`).

## The proof, step by step

Hypothesis RG (S41575), as stated: a finite party set $S\supseteq\{A,B,C\}$, a spectral point $\phi$ on $S$ with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, $j\ge1$, a unit vector $\Psi\in V_j$, $\rho>1$, $0<\delta<1$, and $\phi(U)\ge(2^j\rho)^N$ for every $N\ge1$ and every $U\in V_{jN}$ with $\|U-\Psi^{\otimes N}\|\le\delta$.

**Clause 1: $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$.**

- By S0040, $\chi_\delta(\psi)\le r$ if and only if some set $S'$ of $r$ stabilizer states has $\|P_{S'}\psi\|^2\ge1-\delta^2$, that is, some $U\in\mathrm{span}\,S'$ has $\|U-\psi\|\le\delta$ (take $U=P_{S'}\psi$). So let $r=\chi_\delta(\Psi^{\otimes N})$ and $U$ such a vector for $\psi=\Psi^{\otimes N}$.
- $U\ne0$ because $\|U\|\ge1-\delta>0$. $U$ is a vector on the same $3jN$ qubits as $\Psi^{\otimes N}$; with the copies of each register grouped (a permutation of qubits, which preserves norms and stabilizer states) it lies in $V_{jN}$. So RG applies to $U$ exactly as stated: $\phi(U)\ge(2^j\rho)^N$.
- S41568 with $n=3jN$, registers of $jN$ qubits, and the same $\phi$ (its hypothesis on the three EPR values is part of RG): $\chi(U)\ge2^{-3jN/3}\phi(U)=2^{-jN}\phi(U)\ge\rho^N$.
- $U$ is in a span of $r$ stabilizer states, so $r\ge\chi(U)\ge\rho^N$. Correct.

**Clause 2: $\chi_{\delta/2}(T^{\otimes m})\ge\rho^N$ for $m\ge\tau_{\delta/2}(\Psi^{\otimes N})$.** S41577 with $\psi=\Psi^{\otimes N}$ (a unit vector), $\delta_1=\epsilon=\delta/2$. Its hypothesis $\delta_1+\epsilon\le1$ holds since $\delta<1$. It gives $\chi_{\delta/2}(T^{\otimes m})\ge\chi_\delta(\Psi^{\otimes N})\ge\rho^N$ for every $m\ge\tau_{\delta/2}(\Psi^{\otimes N})$. The $\tau$ of the Statement is the $\tau$ of S41577. Correct. If $\tau$ were infinite the clause would be empty; it is finite (Remark 1).

**Clause 3: exact witness.** Let $C$ be a Clifford+$T$ circuit with $t$ $T$ gates and $C|0^{3j}\rangle=\Psi$. Then $C^{\otimes N}|0\rangle=\Psi^{\otimes N}$ with $tN$ $T$ gates, so $\tau_0(\Psi^{\otimes N})\le tN$. S41577 with $\delta_1=\delta$, $\epsilon=0$ gives $\chi_\delta(T^{\otimes m})\ge\chi_\delta(\Psi^{\otimes N})\ge\rho^N$ for every $m\ge tN$. For $m\ge t$ take $N=\lfloor m/t\rfloor\ge1$; then $m\ge tN$. For $m<t$ the right side is $\rho^0=1$ and $\chi_\delta\ge1$ by definition. Correct. Two small points:

- $t\ge1$ is automatic, so $\lfloor m/t\rfloor$ is defined: if $t=0$ then $\Psi$ is a stabilizer state and S41568 gives $\phi(\Psi)\le2^j$, against RG at $N=1$, $U=\Psi$.
- If the circuit prepares $\Psi$ only up to a global phase nothing changes: $\chi_\delta$ and the RG condition are invariant under phases.

The Statement is what the proof proves. The constant error is $\delta$ in clauses 1 and 3 and $\delta/2$ in clause 2, as written. No monotonicity in $\delta$ is used in the wrong direction; none is used at all.

## Hypothesis card S41575 and conclusion cards S0023, S41800

**S41575.** Used exactly as stated: same $\phi$, $j$, $\Psi$, $\rho$, $\delta$, the ball of radius $\delta$ in the Euclidean norm around $\Psi^{\otimes N}$, all $N\ge1$. The Statement of S41576 is conditional on a given instance of RG, which matches `assumes: [S41575]`.

**S41800** ("constants $0<\delta'<1$, $\epsilon>0$ with $\chi_{\delta'}(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$"). The sealed Statement of S41576 does not by itself give this: clause 2 is a bound at $m\ge\tau_{\delta/2}(\Psi^{\otimes N})$, and one needs to know how fast that threshold grows with $N$. The Description supplies it ("Rate for a general witness"). I checked that paragraph:

- $\tau_\epsilon(\Psi^{\otimes N})\le N\tau_{\epsilon/N}(\Psi)$. Correct: for unit vectors $\|a_1\otimes\dots\otimes a_N-b_1\otimes\dots\otimes b_N\|\le\sum_i\|a_i-b_i\|$ by telescoping, applied to $a_i=C|0\rangle$, $b_i=\Psi\otimes|0^\lambda\rangle$.
- $\tau_\epsilon(\Psi)=O_j(\log(1/\epsilon))$. This is literature (a state-preparation circuit of CNOTs and $O_j(1)$ single-qubit rotations, each synthesised by Ross-Selinger). Standard and, to my knowledge, true; not carded and not checked here. The Solovay-Kitaev bound $\log^{O(1)}(1/\epsilon)$ would do as well.
- Then $m_N:=\tau_{\delta/2}(\Psi^{\otimes N})\le c_1N\log N$ for $N\ge2$, with $c_1$ depending on $j$ and $\delta$. For large $m$ take $N=\lfloor m/(c_1\log m)\rfloor$; then $c_1N\log N\le m$ and clause 2 gives $\chi_{\delta/2}(T^{\otimes m})\ge\rho^{\lfloor m/(c_1\log m)\rfloor}=2^{\Omega(m/\log m)}$. This exceeds $m^{2+\epsilon}$ for large $m$. So S41800 follows with $\delta'=\delta/2$. Correct.

For an exact witness, clause 3 gives S41800 directly with $\delta'=\delta$ and no literature input.

**S0023.** Its exact clause follows from $\chi\ge\chi_{\delta/2}$. So the entry is logically right. S0023 is now declared `proved` by another route, so it is no longer an open conclusion; the entry is stale but harmless.

## Frontmatter

- `uses: [S0001, S0040, S41561, S41568, S41577]`: exactly the cards invoked by the proof of the Statement.
- Declared status: S0001 `stated` (definition), S0040 `stated` (definition), S41561 `stated` (definition), S41568 `proved` with `referees: []` (refereed in `02-referee-S41568.md`: Correct given S41567), S41577 `refereed` (referee `attacks/auto-S41584-referee/01-referee-S41577.md`).
- S41568 uses S41567 (`proved`, `referees: []`, literature: Bravyi-Fattal-Gottesman). Not refereed by me. The effective status of S41576 stays at `proved` until S41568 and S41567 are refereed.
- `assumes: [S41575]`: right. `concludes: [S0023, S41800]`: right, with the two notes above (literature step for a general witness; S0023 stale).
- `proofs`/`## Evidence`: Sections 1 and 2 of the file hold Lemma 1.1 and Theorem 2.1, which cover clauses 1 and 2. Clause 3 is proved only in the card's Description (one line, correct).

## Remarks

1. The path from the Statement to S41800 for a general witness rests on a quantitative synthesis bound for Clifford+$T$ circuits that the ledger does not hold as a card. Any bound $\tau_{\delta/2}(\Psi^{\otimes N})\le\rho^{N/(2+\epsilon)}$ for large $N$ suffices. Mere density of Clifford+$T$ states does not: the error per copy must be $\delta/(2N)$. If the coordinator wants `concludes` to rest only on carded statements, a short literature card for $\tau_\epsilon(\Psi)=O_j(\log(1/\epsilon))$ would close this. This is a bookkeeping point; the Statement itself is unaffected.
2. The title says "hence both forms of S0023"; the sealed Statement does not contain that sentence, only the three clauses.
3. The proof is short because all the weight is in the hypothesis. I did not assess whether RG is plausible.

## Not done

- S41567 (tripartite normal form, literature) was not refereed.
- S41577 was not re-refereed.
- The synthesis bound $\tau_\epsilon(\Psi)=O_j(\log(1/\epsilon))$ (Ross-Selinger plus a state-preparation circuit) was not checked against the literature.
- The Description's comparison with S41569 and S0307 ("would cost a polynomial factor in $\delta$") was not checked.
- Sections 3 to 5 of the proof file (cards S41578, S41579) were read but not refereed.
- I did not run `ledger/build.py` or any computation.
