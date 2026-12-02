# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s35212-a

## Referee A of S35212 (PG below 3/2 implies the goal)

Referee: independent agent A, 2026-12-02. Judged: the `## Statement` of ledger card S35212.

### 1. Statement under review

Hypothesis (PG below $3/2$, the question [[S35211]]): $N(K)\le C_0K^\beta$ for all $K\ge1$, some $\beta<\frac32$, where $N(K)$ is the supremum, over all $n$, all sets $G$ of at most $K$ stabilizer states on $n$ qubits and all coefficients with $\sum_{s\in G}c_ss=0$ on $E_n=\{x:|x|\equiv3\ (4),\ |x|\ge7\}$, of the number of weight-3 points where $\sum_sc_ss\ne0$.

Claims: (a) for every $0<\epsilon<\frac3\beta-2$, $\chi(D^n_3)\ge n^{2+\epsilon}$ for all large $n$; (b) hence [[S0622]] at $k=3$; (c) by [[S0623]], $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\frac3\beta-2$ and all large $m$, which is the exact clause of [[S0023]].

Proof file read: `attacks/round52-first-rungs/74-pg-goal-chain.md`, Section 1 (Steps 1-3). Section 2 of that file is not part of this card and is not judged.

### 2. Cited cards and their status

- [[S34740]] (refereed, archived). Statement: if $N(K)\le C_0K^\beta$ for all $K$ ($N$ of [[S34739]]), then $\chi(D^n_3)\ge(\binom n3/C_0)^{1/\beta}$ for all $n\ge3$. Archived only because [[S34739]] was deprecated (its $\beta<3$ question was answered by [[S40443]]); the deprecation does not touch the reduction.
- [[S34739]] (deprecated, superseded by S40443): its Statement defines $N(K)$ with exactly the same words as [[S35211]] (same $E_n$, same supremum over $n$, sets $G$ of at most $K$ states, same count of weight-3 points). So "$N$ as in S35211" and "$N$ of S34739" are the same function; I compared the two Statements line by line.
- [[S0622]] (open conjecture, stated): there are an integer $k\ge3$ and $\epsilon>0$ with $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$.
- [[S0623]] (refereed): if $k\ge3$, $\epsilon>0$ and $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$, then $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$ and $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon$ and all large $m$.
- [[S0302]] (refereed, machine-checked in Lean): $\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})$ for $n\ge1$, $0\le k\le n$. Used inside S0623 and S34740.
- [[S0023]] (proved, via Liu-Zhou): exact clause "there is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$". The card under review only claims to imply this clause, not the approximate one.

### 3. Step 1: PG to $\chi(D^n_3)\ge n^{2+\epsilon}$

**Re-derivation of S34740 (independent).** Fix $n\ge3$ and let $r=\chi(D^n_3)$. Since $D^n_3=\binom n3^{-1/2}\delta_{n,3}$ and rank is scale invariant, write $\delta_{n,3}=\sum_{s\in T}c_ss$ with $|T|=r$. In an optimal decomposition no two terms are proportional (else merge them and lower $r$), so $T$ is a set of $r$ distinct stabilizer states. The combination equals $\delta_{n,3}$, which vanishes on $E_n$ (every point of $E_n$ has weight $\ge7\ne3$) and equals $1$ at each of the $\binom n3$ weight-3 points. So $(n,T,c)$ is admissible in the supremum defining $N(r)$, and $\binom n3\le N(r)\le C_0r^\beta$.

**Sign and size of $\beta$, $C_0$.** To invert I need $\beta>0$ and $C_0>0$. One computational basis state $|x\rangle$ with $|x|=3$ is a stabilizer state, vanishes on $E_n$, and is nonzero at one weight-3 point; $K$ distinct such states (take $n$ with $\binom n3\ge K$) give $N(K)\ge K$. So the hypothesis forces $C_0K^\beta\ge K$ for all $K\ge1$, hence $C_0\ge1$ and $\beta\ge1$. Thus $\beta\in[1,\frac32)$ and $\frac3\beta\in(2,3]$; the interval $(0,\frac3\beta-2)$ is nonempty. (Without this remark the Statement would still be fine: for $\beta\le0$ the hypothesis is false and the claim vacuous.) With $\beta>0$: $r\ge(\binom n3/C_0)^{1/\beta}$, which is S34740.

**"For all $K\ge1$" versus "for all $K$".** Only the value $K=r\ge1$ is used, so the restriction to $K\ge1$ in S35211 loses nothing; also $N(0)=0$, so the two hypotheses coincide anyway.

**Exponent arithmetic.** $\binom n3=\frac{n(n-1)(n-2)}6\ge\frac{n^3}{12}$ iff $2(n-1)(n-2)\ge n^2$ iff $n^2-6n+4\ge0$ iff $n\ge3+\sqrt5\approx5.24$; so it holds for all $n\ge6$, as the proof says. Then for $n\ge6$
$$\chi(D^n_3)\ge\Big(\frac{n^3}{12C_0}\Big)^{1/\beta}=(12C_0)^{-1/\beta}\,n^{3/\beta}.$$
This is where $\frac3\beta$ comes from: three is the degree of $\binom n3$ in $n$, and $\frac1\beta$ the inversion of $N$. Fix $0<\epsilon<\frac3\beta-2$ and put $\eta=\frac3\beta-2-\epsilon>0$. The right side is $\ge n^{2+\epsilon}$ iff $n^\eta\ge(12C_0)^{1/\beta}$, i.e. for all $n\ge n_0:=\max\{6,\lceil(12C_0)^{1/(\beta\eta)}\rceil\}$. The constant $(12C_0)^{-1/\beta}$ is absorbed into the threshold $n_0$ only because $\eta>0$ strictly; this is why the endpoint $\epsilon=\frac3\beta-2$ is excluded, and the Statement correctly excludes it. Claim (a) holds.

### 4. Step 2: S0622 at $k=3$

S0622 asks for one integer $k\ge3$ and one $\epsilon>0$ with $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$. Step 1 supplies $k=3$ and any $\epsilon\in(0,\frac3\beta-2)$, a nonempty interval. Claim (b) holds; it is the hypothesis of S0623 verbatim, with $k=3\ge3$.

### 5. Step 3: transfer to $T^{\otimes m}$ via S0623

**Quantifier bookkeeping.** S0623 with $(k,\epsilon)$ gives $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon$ and all large $m$. The card claims this for every $\epsilon'<\frac3\beta-2$. Given such $\epsilon'$, choose $\epsilon$ with $\max(\epsilon',0)<\epsilon<\frac3\beta-2$ (possible since the interval is open and nonempty), apply Step 1 and S0623 with this $\epsilon$. So every $\epsilon'<\frac3\beta-2$ is reached; for $\epsilon'\le0$ the claim is weaker still. The union over $\epsilon$ of the ranges $\epsilon'<\epsilon$ is exactly $\epsilon'<\frac3\beta-2$, matching the Statement.

**Independent check of S0623 at $k=3$.** For $m\ge4$ put $n=\lfloor m/4\rfloor+1$; then $4n-4\le m$ and $n>m/4$. Monotonicity: $\langle0|T\rangle\ne0$, so $T^{\otimes j}$ is a nonzero multiple of $(\mathbb 1\otimes\langle0|)T^{\otimes(j+1)}$, and $\langle0|$ on one qubit maps a stabilizer state to a stabilizer state or to $0$; hence $\chi(T^{\otimes j})\le\chi(T^{\otimes(j+1)})$. With S0302 ($3\le n$ once $m\ge8$):
$$\chi(T^{\otimes m})\ge\chi(T^{\otimes(4n-4)})\ge\chi(D^n_3)\ge n^{2+\epsilon}>4^{-(2+\epsilon)}m^{2+\epsilon}$$
for $n\ge n_0$, i.e. $m\ge4n_0$. The transfer loses only the constant factor $4^{-(2+\epsilon)}$ and no power of $m$ or of $\log m$. Then $4^{-(2+\epsilon)}m^{2+\epsilon}\ge m^{2+\epsilon'}$ iff $m^{\epsilon-\epsilon'}\ge4^{2+\epsilon}$, true for large $m$ because $\epsilon-\epsilon'>0$. This is again where a strict inequality is needed, and the loss of the endpoint $\epsilon'=\epsilon$ is harmless because $\epsilon$ ranges over an open interval. Claim (c) holds.

**Match with S0023.** Picking any $\epsilon'\in(0,\frac3\beta-2)$ gives "there is $\epsilon>0$ with $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$", the exact clause of S0023 word for word. The Statement says "the exact form of S0023", so it does not overclaim the approximate clause.

**Hypotheses of cited steps.** S34740 is applied with its own hypothesis ($N$ identical, bound for every $K\ge1$, which is all its proof uses) and only its first clause. S0302 needs $n\ge1$, $0\le k\le n$: satisfied for $k=3$, $n\ge3$. S0623 needs $k\ge3$, $\epsilon>0$ and the bound for all large $n$: satisfied. No step is used beyond its stated hypotheses.

### Notes

- The card is a two-line corollary of two refereed cards (S34740, S0623, the latter resting on the Lean-checked S0302); I re-derived both ingredients and the arithmetic independently and found no gap. The `proofs` pointer is a file in the repository, so `proved` is justified.
- The proof file writes the threshold as "$n^{3/\beta-2-\epsilon}\ge(12C_0)^{1/\beta}$"; this is correct. It does not mention why $\beta>0$ and $C_0>0$ (needed to invert $C_0r^\beta$); the hypothesis itself forces $\beta\ge1$ and $C_0\ge1$ (Section 3), so this is a cosmetic omission, not a gap.
- The Description's "$\binom n3\ge n^3/12$" needs $n\ge6$; the proof file states that range and the Statement only claims large $n$.
- Since S34739 is deprecated, a future reader may worry that S34740's $N$ is undefined; the Statements of S34739 and S35211 define the same $N$, so the dependency is sound. The coordinator might note this in S35212's History.
- Not judged: whether PG below $3/2$ holds (S35211 is open; S40443 gives only $N(K)\le K^{75/32+o(1)}$), and Section 2 of the proof file.

Verdict: Correct

# 02-referee-s35212-b

## Referee B: S35212 (PG below 3/2 implies the goal)

Referee: independent referee B. Judged: the `## Statement` of `ledger/cards/S35212-PG-below-three-halves-implies-goal.md`.
Proof under review: `attacks/round52-first-rungs/74-pg-goal-chain.md`.

### 1. The statement

Hypothesis: $N(K)\le C_0K^\beta$ for all $K\ge1$, with $N$ as in S35211 and some $\beta<\frac32$.
Claims: (a) for every $0<\epsilon<\frac3\beta-2$, $\chi(D^n_3)\ge n^{2+\epsilon}$ for all large $n$; (b) hence S0622 with $k=3$; (c) by S0623, $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\frac3\beta-2$ and all large $m$, "the exact form of S0023".

Files read: the card S35212; `attacks/round52-first-rungs/74-pg-goal-chain.md` Section 1 (and Section 2, which is not part of this statement); cards S34740, S0623, S35211, S34739, S0622, S0023; the INDEX row of S0302; `attacks/round52-first-rungs/68-bounded-E-multiplicity.md` Sections 1.2 and 1.6 (definition of $N$, Proposition 1.8).

### 2. Cards used and their status

- S35211 (question, open, parked). Statement fixes $E_n=\{x:|x|\equiv3\ (4),\ |x|\ge7\}$ and $N(K)=\sup$ over all $n$, all sets $G$ of at most $K$ stabilizer states on $n$ qubits and all coefficients with $\sum_{s\in G}c_ss=0$ on $E_n$, of the number of weight-3 points where $\sum_sc_ss\ne0$. Only the definition is used here.
- S34739 (deprecated, superseded by S40443 because its $\beta<3$ question was answered). Its definition of $N$ is word for word the one of S35211, so the proof file's "$N(K)$ as in S34739" and the card's "as in S35211" denote the same function. The deprecation concerns the question, not the definition.
- S34740 (refereed). Statement: if $N(K)\le C_0K^\beta$ for all $K$, then $\chi(D^n_3)\ge(\binom n3/C_0)^{1/\beta}$ for all $n\ge3$. Its hypothesis is literally the hypothesis of S35212.
- S0623 (refereed). Statement: if there are $k\ge3$, $\epsilon>0$ with $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$ (S0622), then $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$, hence $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon$ and all large $m$. It rests on S0302 (refereed, with a Lean proof listed in INDEX): $\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})$ for $0\le k\le n$.
- S0622 (conjecture, open): there are an integer $k\ge3$ and $\epsilon>0$ with $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$.
- S0023 (proved by other means): there is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$ (exact rank); a second clause concerns $\chi_\delta$.

No other card is used by the proof.

### 3. Reconstruction: $N(K)\le C_0K^\beta$ forces $\chi(D^n_3)\ge n^{2+\epsilon}$

**Counting step (re-derived, independent of S34740).** Let $n\ge3$ and $r=\chi(D^n_3)$. Since $\chi$ is invariant under nonzero scaling, $r$ is the least size of a set $T$ of stabilizer states with $\delta_{n,3}=\sum_{s\in T}c_ss$, $\delta_{n,3}=\mathbf 1_{\Lambda_3}$. In an optimal decomposition the states are pairwise non-proportional (else merge and lower $r$), so $T$ is a set of $r$ states; $r\ge1$ since $\delta_{n,3}\ne0$. The combination $\sum_sc_ss=\delta_{n,3}$ vanishes on every point of weight $\ne3$, in particular on $E_n$, and equals $1$ on all $\binom n3$ weight-3 points. So $(n,T,(c_s))$ is admissible in the supremum defining $N(r)$, and
$$\tbinom n3\le N(r)\le C_0r^\beta .$$
This is exactly S34740; nothing beyond the definition of $N$ is used. The inequality is used at the single value $K=r$, so the hypothesis "for all $K\ge1$" (with a uniform $C_0$) is what is needed and suffices.

**Range of $\beta$ (edge cases).** Trivially $N(K)\ge K$: take $K$ distinct weight-3 basis vectors $|x_i\rangle$ (stabilizer states) with coefficient $1$; the sum vanishes on $E_n$ and is nonzero at $K$ triples. Hence the hypothesis forces $C_0\ge1$ and $C_0K^\beta\ge K$ for all $K$, so $\beta\ge1$. (The card S35211 quotes $N(K)\ge20K$; the trivial bound suffices here.) So under the hypothesis $1\le\beta<\frac32$ and $\frac3\beta-2\in(0,1]$: the interval of admissible $\epsilon$ is nonempty, and $\beta=0$ (where $\frac3\beta$ is undefined) or $\beta<0$ (empty range) never occur except as unsatisfiable hypotheses, for which the implication is vacuous. Inverting $\binom n3\le C_0r^\beta$ to $r\ge(\binom n3/C_0)^{1/\beta}$ uses $\beta>0$, which holds.

**Exponent.** $\binom n3=\frac{n(n-1)(n-2)}6\ge\frac{n^3}{12}$ iff $2(n-1)(n-2)\ge n^2$ iff $n^2-6n+4\ge0$ iff $n\ge3+\sqrt5$, i.e. $n\ge6$: the proof's threshold is right. Then for $n\ge6$
$$r\ge\Big(\frac{n^3}{12C_0}\Big)^{1/\beta}=(12C_0)^{-1/\beta}\,n^{3/\beta}.$$
Fix $0<\epsilon<\frac3\beta-2$. Then $(12C_0)^{-1/\beta}n^{3/\beta}\ge n^{2+\epsilon}$ iff $n^{3/\beta-2-\epsilon}\ge(12C_0)^{1/\beta}$, true for all $n\ge n_0(\epsilon,\beta,C_0)$ because $\frac3\beta-2-\epsilon>0$. This is claim (a), with the exact exponent range $\frac3\beta-2$.

Sharpness of the range within this argument: the bound obtained is $r\ge cn^{3/\beta}$, so no $\epsilon\ge\frac3\beta-2$ can be reached by it, and $\epsilon=\frac3\beta-2$ itself would need $c\ge1$, which is not available; the strict inequality in the statement is the correct one. As $\beta\uparrow\frac32$ the range shrinks to $0$ and $n_0$ grows, but for each fixed $\beta<\frac32$ the claim holds; at $\beta=\frac32$ only $\chi(D^n_3)\ge cn^2$ follows (the second clause of S34740), not superquadratic growth. The statement correctly excludes $\beta=\frac32$.

**Claim (b).** Since the range is nonempty, pick any $\epsilon$ in it: with $k=3$ this is literally the Statement of S0622 ("there are $k\ge3$ and $\epsilon>0$ with $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$", exact rank).

### 4. Matching S0623's hypothesis

S0623's hypothesis: "there are $k\ge3$ and $\epsilon>0$ with $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$". Delivered by Section 3: $k=3$ (an integer $\ge3$), a fixed $\epsilon>0$, the bound $\chi(D^n_3)\ge n^{2+\epsilon}$ with constant $1$ (not merely $\Omega(n^{2+\epsilon})$), for all $n\ge n_0$, exact stabilizer rank. Same quantifier order (exists $\epsilon$, then for all large $n$), same normalisation of the bound, same notion of rank. Nothing is lost: if S0623 asked for constant $1$ and we had only $cn^{2+\epsilon}$, one would lower $\epsilon$; here even that is unnecessary because Section 3 already absorbs $(12C_0)^{-1/\beta}$.

### 5. Transfer to $T^{\otimes m}$

Let $\epsilon'<\frac3\beta-2$ (any real). Choose $\epsilon$ with $\max(\epsilon',0)<\epsilon<\frac3\beta-2$; Section 3 gives $\chi(D^n_3)\ge n^{2+\epsilon}$ for $n\ge n_0$. S0623's last clause ("for every $\epsilon'<\epsilon$") then gives $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for all large $m$. This covers every $\epsilon'<\frac3\beta-2$, as stated (for $\epsilon'\le0$ the claim is weaker than the positive case but still follows).

Re-derivation of S0623 at $k=3$, to check it does not hide a layer condition. For $m\ge4$ put $n=\lfloor m/4\rfloor+1$; then $4n-4\le m$ and $n>m/4$, and $n\ge3$ once $m\ge8$, so $0\le3\le n$ as S0302 requires. One-qubit monotonicity: applying $\langle0|$ to the last qubit sends $T^{\otimes(j+1)}$ to a nonzero multiple of $T^{\otimes j}$ and each stabilizer state to a stabilizer state or $0$, so $\chi(T^{\otimes j})\le\chi(T^{\otimes(j+1)})$. Hence for $n\ge n_0$
$$\chi(T^{\otimes m})\ge\chi(T^{\otimes(4n-4)})\ge\chi(D^n_3)\ge n^{2+\epsilon}>(m/4)^{2+\epsilon}\ge m^{2+\epsilon'}$$
as soon as $m^{\epsilon-\epsilon'}\ge4^{2+\epsilon}$. The S0302 transfer is stated for every $0\le k\le n$, so $k=3$ is covered.

"The exact form of S0023": the exact clause of S0023 asks for some $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$; taking any $\epsilon'\in(0,\frac3\beta-2)$ gives it. The card claims nothing about the $\chi_\delta$ clause and says "exact form", so it does not overclaim.

### Notes

- The chain is two lines and both links are exactly as cited: S34740 at $K=\chi(D^n_3)$ (re-derived above from the definition of $N$ alone), then elementary inversion, then S0623 at $k=3$ (re-derived from S0302 and one-qubit monotonicity).
- The hypothesis cannot hold with $\beta<1$ (trivially $N(K)\ge K$), so $\frac3\beta-2\in(0,1]$ under the hypothesis; the expression $\frac3\beta$ is never at $\beta=0$ in a satisfiable case. A pedantic reader could ask the card to say $\beta\in[1,\frac32)$ or $0<\beta<\frac32$; this is cosmetic, not a gap.
- The threshold $n\ge6$ for $\binom n3\ge n^3/12$ is correct ($n\ge3+\sqrt5$).
- Cosmetic: the proof file says "$N(K)$ as in S34739" while the card says "as in S35211". The two definitions are identical word for word; S34739 is deprecated only as a question.
- Context, not part of the verdict: S0023 is already proved by other means, and S35211 is parked; the card remains a correct reduction.
- I judged the implication only, not whether PG below $\frac32$ holds.

Verdict: Correct
