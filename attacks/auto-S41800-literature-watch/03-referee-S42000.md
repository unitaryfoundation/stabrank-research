# Referee report on S42000 (robust flattening bound for approximate stabilizer rank)

Card: `ledger/cards/S42000-robust-flattening-bound-for-approximate-stabilizer-rank.md`
Proof: `attacks/auto-S41800-literature-watch/02-flattening-note.md`, Proposition 1.
Referee: independent agent, 2026-12-02. Not the author of the card or of the proof.

**Verdict: Correct.**

The Statement is true as written and the proof on the card proves exactly it. I found no gap. The points below that are not plain confirmations are remarks on scope (Remarks 1 to 4), not errors.

## What I read

- The card S42000 in full (frontmatter, Statement, Description, Evidence, History).
- `attacks/auto-S41800-literature-watch/02-flattening-note.md` in full (Proposition 1 is the proof of this card).
- The Statements of `S0001` (stabilizer rank, stabilizer state) and `S0040` ($\mathrm{cap}_M$, $\chi_\delta$).
- The Statement of the goal `S41800` (from its dossier), to check the sentence "it would be enough to find $D/C\ge n^{2+\epsilon}$".
- `ledger/README.md`, sections "A card" and "Statuses".

I did not read arXiv:2610.02172, `01-findings.md`, S4512 or S2305.

## The proof, step by step

Notation: $N=2^n$; $M(\varphi)$ is the $N\times D$ matrix with columns $A_i\varphi$; $r=\chi_\delta(\psi)$.

**Step 0 ($r$ is well defined).** $\mathrm{cap}_M(\psi)$ is non-decreasing in $M$ and $\mathrm{cap}_N(\psi)=1$ (computational basis), so the minimum in S0040 exists and $1\le r\le N$. Checked.

**Step 1 (the approximant).** By S0040 there is a set $S=\{s_1,\dots,s_r\}$ of stabilizer states with $\|P_S\psi\|^2\ge1-\delta^2$. Put $\eta=P_S\psi$. Since $P_S$ is an orthogonal projector and $\|\psi\|=1$, $\|\psi-\eta\|^2=1-\|P_S\psi\|^2\le\delta^2$. Since $\eta\in\mathrm{span}\,S$, $\eta=\sum_jc_js_j$ for some $c_j\in\mathbb C$ (the $s_j$ need not be independent; that is harmless). Checked.

**Step 2 (linearity and subadditivity).** Each column $A_i\varphi$ is linear in $\varphi$, so $M(\eta)=\sum_jc_jM(s_j)$, and $\mathrm{rank}\,M(\eta)\le\sum_j\mathrm{rank}\,M(s_j)\le rC$. The hypothesis is used for every stabilizer state, and $\mathrm{rank}\,M(cs)=\mathrm{rank}\,M(s)$ for $c\ne0$, so the normalisation and phase of the $s_j$ do not matter. Checked. The proof uses only that $C$ is an upper bound for $\mathrm{rank}\,M(s)$; the Statement says exactly this ("an integer with $\mathrm{rank}\,M(s)\le C$"), and the bound is best for $C=\max_s\mathrm{rank}\,M(s)$, which is the $C$ of the proof file. No mismatch.

**Step 3 (Frobenius bound).** $M(\psi)-M(\eta)=M(\psi-\eta)$, so
$$\|M(\psi)-M(\eta)\|_F^2=\sum_{i=1}^D\|A_i(\psi-\eta)\|^2\le\sum_{i=1}^D\|A_i\|_{\mathrm{op}}^2\,\|\psi-\eta\|^2\le D\delta^2 .$$
This is the only place where the operator-norm hypothesis is used. Checked.

**Step 4 (spectrum of $M(\psi)$).** The columns of $M(\psi)$ are orthonormal, so $M(\psi)^\dagger M(\psi)=I_D$. Hence $D\le N$ and the $D$ singular values of $M(\psi)$ (it has $\min(N,D)=D$ of them) all equal $1$. "Orthonormal columns" does give this; no extra hypothesis is hidden. Checked.

**Step 5 (Eckart–Young).** The form used is the Eckart–Young–Mirsky theorem in Frobenius norm: for a complex $N\times D$ matrix $X$ with singular values $\sigma_1\ge\dots\ge\sigma_{\min(N,D)}$ and an integer $0\le R\le\min(N,D)$,
$$\min_{\mathrm{rank}\,Y\le R}\|X-Y\|_F^2=\sum_{i>R}\sigma_i^2 .$$
It holds over $\mathbb C$ and for rectangular matrices. Here $R=rC$ is an integer because $r$ and $C$ are, and the theorem is applied only when $rC<D$ (the card) or $rC\le D$ (the proof file); both are inside the range $R\le D=\min(N,D)$. The minimum is then $D-rC$. Since $M(\eta)$ is one matrix of rank at most $rC$, $D-rC\le\|M(\psi)-M(\eta)\|_F^2\le D\delta^2$. Checked.

I also checked the special case without citing the theorem: if $X^\dagger X=I_D$ and $\mathrm{rank}\,Y\le R$, then $\|X-Y\|_F\ge\|X^\dagger(X-Y)\|_F=\|I_D-X^\dagger Y\|_F$, and $I_D-X^\dagger Y$ is the identity on $\ker(X^\dagger Y)$, a space of dimension at least $D-R$, so its squared Frobenius norm is at least $D-R$.

**Step 6 (case analysis).** If $rC\ge D$ then $r\ge D/C\ge(1-\delta^2)D/C$. If $rC<D$ then Step 5 gives $rC\ge(1-\delta^2)D$. In both cases $r\ge(1-\delta^2)D/C$. The card and the proof file split the cases at slightly different places ($rC\ge D$ versus $rC>D$); both splits are complete. Checked.

## Small cases

**Case A: $n=1$, $\psi=|T\rangle$, family $\{I,Z\}$.** $Z|T\rangle=(|0\rangle-e^{i\pi/4}|1\rangle)/\sqrt2$ and $\langle T|Z|T\rangle=(1-1)/2=0$, so the images $T,ZT$ are orthonormal and $D=2$. On the six stabilizer states: $M(|0\rangle)$ and $M(|1\rangle)$ have rank $1$ (eigenvectors of $Z$); $Z|\pm\rangle=|\mp\rangle$ and $Z|{\pm i}\rangle=|{\mp i}\rangle$, so the other four have rank $2$. Hence $C=2$, $D/C=1$, and the card says $\chi_\delta(T)\ge1-\delta^2$, which is true and trivial. The truth: the overlaps of $T$ with $|0\rangle,|1\rangle$ are $1/2$, with $|+\rangle$ it is $|1+e^{i\pi/4}|^2/4=(2+\sqrt2)/4=\cos^2(\pi/8)$, with $|{+i}\rangle$ the same, so $F(T)=\cos^2(\pi/8)\approx0.8536$ and
$$\chi_\delta(T)=2\ \text{ for }\delta<\sin(\pi/8)\approx0.3827,\qquad\chi_\delta(T)=1\ \text{ for }\delta\ge\sin(\pi/8).$$
No contradiction.

**Case B: no family does better at $n=1$.** Let $A_1,\dots,A_D$ be any operators on $\mathbb C^2$ with $\mathrm{rank}\,M(s)\le1$ on the six stabilizer states. Each $2\times2$ minor $\det[A_i\varphi,A_j\varphi]$ is a binary quadratic form in $\varphi$ that vanishes at six distinct projective points, so it vanishes identically and $\mathrm{rank}\,M(\psi)\le1$ for every $\psi$. So at $n=1$, $\max_\psi\mathrm{rank}\,M(\psi)=\max_s\mathrm{rank}\,M(s)$ for every family: the card can never be violated at $n=1$, and it never certifies $\chi(T)=2$ there either. This is not a defect of the card.

**Case C: the constant $1-\delta^2$ in a toy model.** The proof uses nothing about stabilizer states except that the approximant is a combination of $r$ states on which the rank is at most $C$. Replace the stabilizer states of $\mathbb C^2$ by the two basis states $e_0,e_1$, take $\{I,Z\}$ and $\psi=|+\rangle$. Then $C=1$, $D=2$, the images $|+\rangle,|-\rangle$ are orthonormal, and the bound reads $r\ge2(1-\delta^2)$: one basis state suffices only if $\delta^2\ge1/2$. The truth is the same: one basis state captures $1/2$ of $|+\rangle$. So the mechanism is tight, constant included, and the inequality goes the right way. This checks Steps 3 to 6 on an instance where $rC<D$ occurs.

I did not find, and did not look hard for, a family with $D/C>1$ on genuine stabilizer states and orthonormal images of a non-stabilizer $\psi$. For Pauli families on $\psi=T^{\otimes n}$ there is none: orthonormal images force every nonzero difference of the family to contain a factor $Z$ (since $\langle T|X|T\rangle=\langle T|Y|T\rangle=1/\sqrt2$, $\langle T|Z|T\rangle=0$), and then the stabilizer state $|+\rangle^{\otimes n}$, whose stabilizer group has no factor $Z$, already has $\mathrm{rank}\,M=D$. So $C=D$.

## Statement versus proof

- Quantifiers: "for every stabilizer state" on $C$, "for every $0\le\delta<1$" on the conclusion. Both are what the proof gives. At $\delta=0$ the conclusion is $\chi(\psi)\ge D/C$, since $\chi_0=\chi$.
- $C$: any integer upper bound. Matches the proof. $C\ge1$ is automatic (if $M(s)=0$ for all $s$ then all $A_i=0$, as stabilizer states span).
- $\psi$ is a unit vector in the Statement, as S0040 requires. Stabilizer states: any normalisation.
- Operator norm at most $1$: used in Step 3 only, and needed in some form (see Remark 1).
- The Description's proof is the same argument as Proposition 1 of the proof file, with $\eta=P_V\psi$ made explicit. I found no difference in content.
- Description, "for S41800 it would be enough to find operators with $D/C\ge n^{2+\epsilon}$ on $T^{\otimes n}$": S41800 asks for constants $\delta,\epsilon$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for large $n$. With $D/C\ge n^{2+\epsilon'}$ the card gives $(1-\delta^2)n^{2+\epsilon'}\ge n^{2+\epsilon}$ for any $\epsilon<\epsilon'$ and large $n$. Correct, provided the images of $T^{\otimes n}$ are orthonormal and the norms are at most $1$.
- Description, "S42001 shows that families of orthogonal unitaries never give $D/C\ge2$": correct, and this is the right way to say it (compare the remark in my report on S42001 about "never certify rank $2$").

## Frontmatter

- `uses: [S0001, S0040]`. The proof invokes the definition of $\chi_\delta$ (S0040) and the notion of stabilizer state (S0001). Nothing else is invoked: Eckart–Young is textbook. S0040 already uses S0001, so S0001 is redundant but not wrong. Correct.
- `status: proved` with a `proofs` pointer to a file that exists and contains the proof. Correct. `referees: []` until this report is attached by the coordinator.
- `kind: proposition`, `assumes`/`concludes` empty: right, this is not a reduction card.
- `related: [S41800, S42001, S4512, S2305]`: context only. I did not open S4512 and S2305.
- The title says "operators with orthonormal images of psi and rank at most C on stabilizer states"; it omits the norm hypothesis, which is fine for a title.
- History says "run 7", the proof file says "run 6". Immaterial.

## Remarks

1. **Weaker norm hypothesis.** Step 3 needs only $\sum_iA_i^\dagger A_i\preceq D\cdot I$, that is $\|\sum_iA_i^\dagger A_i\|_{\mathrm{op}}\le D$. The mechanism does need a norm bound. In the toy model of Case C take $\psi=(\cos\theta,\sin\theta)$, $A_1=I$, $A_2=\mathrm{diag}(-\tan\theta,\cot\theta)$: then $A_2\psi=(-\sin\theta,\cos\theta)$, the images are orthonormal, $C=1$, $D=2$, and the conclusion would be "one basis state suffices only if $\delta^2\ge1/2$", which is false for $\theta$ near $0$ ($e_0$ captures $\cos^2\theta$). Here $\|A_2\|_{\mathrm{op}}=\cot\theta>1$. I have no such example with genuine stabilizer states.
2. **Non-flat spectrum.** The same proof gives, for any operators and any unit $\psi$, with $\sigma_1\ge\sigma_2\ge\dots$ the singular values of $M(\psi)$ and $r=\chi_\delta(\psi)$,
$$\sum_{i>rC}\sigma_i^2\ \le\ \delta^2\,\Big\|\sum_iA_i^\dagger A_i\Big\|_{\mathrm{op}} .$$
The card is the flat case. This form may be the useful one, because orthonormal images are a strong requirement (Remark 3).
3. **How restrictive the hypotheses are.** For unitary $A_i$ the orthonormality of the images means $\langle\psi|A_i^\dagger A_j|\psi\rangle=0$ for $i\ne j$. For tensor products of one-qubit unitaries and a product target this forces Hilbert–Schmidt orthogonality (proof file, "General unitaries": I checked it, see the report on S42001), so S42001 applies and $D/C<2$. The card is correct but has, so far, no instance with $D/C>1$ on stabilizer states.
4. **The bound is real-valued.** $\chi_\delta$ is an integer, so the conclusion is $\chi_\delta(\psi)\ge\lceil(1-\delta^2)D/C\rceil$. This matters when reading S42001: a ratio $D/C$ strictly between $1$ and $2$ does certify $\chi\ge2$.
5. **Nothing stabilizer-specific.** The proof works verbatim for any set of free states in place of stabilizer states (Case C). The Description says this ("nothing about Gaussian states is used"); it is equally true that nothing about stabilizer states is used.

## Not done

- I did not read arXiv:2610.02172 or `01-findings.md`. The sentence that this is "the robust half of the method" of that paper is not checked.
- I did not read S4512 and S2305, so the two sentences under "Connections" are not checked.
- I did not search the ledger for an existing card with the same statement (no text search available to me).
- No computation was run. All checks are by hand.
- No instance with $D/C>1$ on stabilizer states was found, so the Statement was tested nontrivially only in the toy model of Case C.
