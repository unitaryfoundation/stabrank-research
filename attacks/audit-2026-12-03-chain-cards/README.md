# Audit of the open cards with a chain to a goal (2026-12-03)

Requested by the owner. Read at `main` commit `50bc3fb3` (3312 cards, 51 open frontier cards, goals S41800 and S43105).

**Scope.** The 30 open, non-parked cards from which the build finds a chain of settled reductions to a goal. For each one I read the Statement, the Description and the attempt lines, and the titles of the 41 reduction cards on the chains. I did not read the proofs of the reductions. I also read the 19 frontier cards with no chain, to see which of them are implied by a goal or by a chain card.

**Nothing here is in the ledger.** Sections 4 and 5 are proposals. Each says what it rests on and what was not checked. No card was added or changed.

**Correction, later the same day.** The two splits proposed in Section 4 do not survive. They were tested before carding, in `attacks/auto-S42216-heavy-pauli-padding/README.md`.
- HP (4.1) is equivalent to a positive answer to S42120, with a polynomial change of constants. Enlarging a list by $O(t/\alpha)$ generic stabilizer states removes every heavy Pauli and cannot lower the span extent (cards S44420 and S44421). HP was not carded.
- The MC split (4.2) is void for a similar reason. Pull request 134 shows that MC is equivalent to a capture bound with no Pauli in it.

So the wall of Section 3 is not a smaller problem than S42120: lists with no heavy Pauli are the general case. Sections 4.1 and 4.2 are kept below as written, each with a note. Sections 1 to 3, 4.3, 4.4, 5 and 6 stand, except where they refer to HP or to the MC split.

## 1. Result in brief

1. **The 30 cards are about ten problems.** Twenty-two of them lie on one chain: a universal rank–extent bound implies a universal fidelity bound and a capture bound for $T^{\otimes n}$, each of those implies the tiny-error conjecture TE, and TE implies S41800. The other eight cards are six side routes.
2. **Eight cards are copies.** Two are carded as equivalent to another chain card. Six are another chain card with a number chosen to hit a benchmark ("degree 16", "degree 3", "degree 5").
3. **Four cards are the goal in another normalisation** (capture form, exponentially small error, a coarser distance). They are not smaller problems.
4. **No hypothesis is split.** Every reduction on these chains has one hypothesis. Yet the attempt logs of five different cards stall at the same object: a list of stabilizer states in which no Pauli fixes a constant fraction. That wall is carded nowhere as a hypothesis of its own. Section 4 proposed it (HP); by the correction above, it is the whole problem and not a part of it.
5. **Rungs below the goal exist but are invisible.** S43620 (ESR) is implied by S41800 (S43622), and S42132 (FLR) is implied by three chain cards. The build lists both under "no chain to a goal", because it only follows implications upward.
6. **The S43105 routes all pass through one of two things:** a universal conjecture with a pinned degree, or the unchecked import S43101.

## 2. The ten problems

Classes used in the table.

| Class | Meaning |
|---|---|
| U | universal: a statement about every low-rank vector, with no reference to $T$ |
| S | structural: a sufficient condition that names a mechanism (a frame, a split, a popular Pauli) |
| T | about $T^{\otimes n}$ only, and stronger than a goal needs |
| G | the goal S41800 in another normalisation, or a strengthening of the same shape |
| M | method hypothesis: a certificate of a given type exists |
| E | carded as equivalent to another chain card |
| P | pinned copy: another chain card with a numeric degree chosen to reach a benchmark |

### Problem 1. How fast can extent grow with rank? (10 cards)

| Card | Class | Note |
|---|---|---|
| S42120 PolyEXT | U | $\mathcal S_{\rm opt}(k)\le Ak^C$. An open problem of the literature (Sinha and Lovitz, Section 9). Implies both goals. |
| S39565 EXT$_\gamma$ | U | $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$, $\gamma<\frac12$. The weakest $n$-free form that reaches S41800. |
| S42125 MESO | E | equivalent to S39565 (S42126, S42127); its Description says so |
| S42216 EXT$_{\rm lin}$ | U | extent $\le2^{\theta'n}$ at rank $n^{2+\epsilon}$. The weakest card of the family. |
| S42122 EXT$_{16}$ | P | S42120 at degree 16, pinned to the retired benchmark $0.014$ |
| S43110 EXT$_3$ | P | S42120 at degree 3, pinned to $0.07$; window $[1.263,3.26]$ |
| S4580 | S | conditioning number $\tau(V)\le2^{O(s^c)}$, $c<\frac12$, for full-support phases |
| S43460 SPLIT | S | the only card with an internal case split: well-conditioned superspace, or a balanced split at a non-tiny angle |
| S43742 HF | S | a polynomial well-conditioned stabilizer frame around every span |
| S43822 IN-SPAN | S | the frame is a basis inside the span; stronger than HF, and case (a) of SPLIT with $W=V$ |

### Problem 2. Is stabilizer fidelity (or $\Psi_2$) polynomial in the rank? (6 cards)

| Card | Class | Note |
|---|---|---|
| S43021 FID$_{\rm poly}$ | U | implied by S42120 through $F\ge1/\xi$ |
| S42221 SRE$_{\rm poly}$ | E | equivalent to S43021 (S43022, S43023) |
| S42226 SRE$_{\rm qp}$ | U | quasi-polynomial with an explicit constant; the weakest card of the family |
| S43060 FID$_{16}$ | P | degree 16, pinned to $0.014$ |
| S43106 FID$_3$ | P | degree 3, pinned to $0.07$; window $[1,3.26]$ |
| S43108 SRE$_5$ | P | degree 5, pinned to $0.07$; window $[3.40,5.93]$ |

### Problem 3. The capture function $f^*(d)$ of $T^{\otimes n}$ (4 cards)

| Card | Class | Note |
|---|---|---|
| S41673 SA$_T$ | T | $f^*(d)\le d$. Sharp; gives $c_T\ge0.2284$, far more than either goal asks. 11 attempts. |
| S42940 CAP$_{\rm poly}$ | T | $f^*(d)\le Ad^C$ |
| S42941 CAP$_{16}$ | P | degree 16, pinned to $0.014$ |
| S42900 CAP$_\gamma$ | G | $\log_2f^*(d)\le Cd^\gamma$, $\gamma<\frac12$. By S41671 this is S41800 asked at every capture level. |

### Problem 4. Rank at exponentially small error (2 cards)

| Card | Class | Note |
|---|---|---|
| S41583 TE | G | rank $2^{c'm}$ at error $2^{-Bm}$. Stronger than S41800 (it gives every polynomial). 9 attempts. |
| S42080 WTE | G | rank $2^{C\sqrt k}$ at error $2^{-Ak}$. By S42082 it sits between S41800 and its limsup form: the goal rescaled. |

Problems 1 to 4 form one chain: $1\Rightarrow2$, $1\Rightarrow3$, $2\Rightarrow4$, $3\Rightarrow4$, $4\Rightarrow$ S41800.

### Problems 5 to 10. Side routes (8 cards)

| Card | Class | Note |
|---|---|---|
| S42202 DD, S42207 DD-qp, S42205 DD$'$ | M | the directional-degree certificate S42200. DD$'$ is a lossy spectral condition for DD. |
| S41575 RG | M | a spectral point robust on a ball; gives an exponential bound. Barrier: no entropic minorant can prove it (S41578). |
| S43380 MC | S | a popular Pauli with small mass cost in every capturing list |
| S42232 PDR | G | S41800 for the Pauli-distribution distance; stronger than the goal |
| S0046 | — | the robust goal for the Dicke state $D^n_5$, another state of the same difficulty |
| S43146 CONF | M | a degeneration of a Pauli-configuration tensor to matrix multiplication; reaches S43105 only through S43101 |

## 3. Where the attempts stall

The attempt lines of five cards describe the same recursion and the same failure.

- **S39565** (2026-12-02): the single-Pauli split $S(t,n)\le S(t-a_-,n-1)+S(t-a_+,n-1)$ gives $\gamma<\frac12$ if every node has a Pauli fixing many terms.
- **S42125**: the same split with cluster codes as leaves; barrier S42821, a chain that is one cluster with no Pauli fixing more than about $4n$ terms.
- **S42216**: an induction on $n$ that closes when a Pauli fixes a constant fraction of the list, and breaks on a large ill-conditioned cluster with no such Pauli (`attacks/auto-S42216-n-aware-conditioning/README.md#03-induction`).
- **S42900**: the split of a span along the eigenspaces of a Pauli, where capture is exactly additive; outcome stalled.
- **S4581 and S43380 (MC)**: ask for a popular Pauli outright. S4555 gives lists with none.

So the residual of Problem 1, and of MC, is one object: **a list of stabilizer states in which no Pauli fixes a constant fraction of the terms**. On the other side of the dichotomy, S43900 (refereed 2026-12-03) proves that lists of bounded block entanglement always have a heavy Pauli and an orthonormal frame. The known lists without a heavy Pauli are the compressed chain S40641, whose span has small extent (S42820), and the lists of S4555, whose span extent and whose capture of $T^{\otimes n}$ are not known.

HF (S43742) and IN-SPAN (S43822) were written after this wall was found, but they ask for a frame around *every* list. That is the full strength of S42120 again. I wrote here that the wall itself is smaller. That is false: by S44421, a polynomial extent bound for lists with no heavy Pauli gives one for all lists.

## 4. Proposed splits

### 4.1 HP: heavy Pauli or polynomial extent (withdrawn: equivalent to S42120)

**Note.** The claim below is correct, but the reasons given for preferring HP are wrong. HP$(\alpha,A,B)$ implies $\mathcal S_{\rm opt}(k)\le\max(A(7/\alpha)^B,36/\alpha^2)k^{\max(B,2)}$ (S44421, part 3). A counterexample to S42120 can always be padded into a counterexample to HP, so HP cannot survive if S42120 fails. The S4555 lists are not a test of HP alone. What remains useful: EXT_lin and S42120 may assume a list with no heavy Pauli (S44421, parts 2 and 4).

For a list $\mathcal L$ of stabilizer states put $S(\mathcal L)=\sup\{\xi(v)/\|v\|^2:0\ne v\in\mathrm{span}\,\mathcal L\}$.

**Conjecture HP.** There are $\alpha>0$, $A\ge1$ and $B\ge0$ such that every list $\mathcal L$ of $t\ge1$ stabilizer states on $n\ge0$ qubits satisfies one of:

- (heavy) some Hermitian Pauli $P\ne\pm I$ fixes, up to sign, at least $\alpha t$ members of $\mathcal L$;
- (leaf) $S(\mathcal L)\le At^B$.

**Claim.** HP implies that for every $\theta''>0$ there is $B'$ with $S(\mathcal L)\le At^{B'}2^{\theta''n}$ for every list of $t$ states on $n$ qubits. Hence EXT$_{\rm lin}$ (S42216) holds for every $\epsilon>0$ and $\theta'>0$, and S41800 follows by S42217.

*Proof, given the split lemma.* Choose $B'\ge\max(B,1)$ with $(1-\alpha)^{B'}\le2^{\theta''}-1$. Induct on $n$. A leaf list satisfies the bound because $t^B\le t^{B'}$; this covers $n=0$. For a heavy list, let $a_\pm$ be the numbers of members fixed by $\pm P$, so $a_++a_-\ge\alpha t$. The split lemma for $G=\langle P\rangle$ gives $S(\mathcal L)\le S(\mathcal L_+)+S(\mathcal L_-)$ with $\mathcal L_\pm$ lists of at most $t-a_\mp$ states on $n-1$ qubits. By induction
$$S(\mathcal L)\le A\,2^{\theta''(n-1)}\big[(t-a_-)^{B'}+(t-a_+)^{B'}\big]\le A\,t^{B'}2^{\theta''(n-1)}\big[1+(1-\alpha)^{B'}\big]\le A\,t^{B'}2^{\theta''n},$$
where the middle step uses convexity of $x\mapsto x^{B'}$ under the constraint $a_++a_-\ge\alpha t$. At $t=n^{2+\epsilon}$ and $\theta''<\theta'$ this is below $2^{\theta'n}$ for large $n$. $\square$

**What it rests on.** The split lemma is Lemma 1 of `attacks/auto-S42216-n-aware-conditioning/README.md#01-halving`, with a proof sketch there. I found no card for it. I followed the sketch (the triangle inequality for $\Lambda=\sqrt\xi$ over the syndrome components, then Cauchy–Schwarz) and saw no gap, but it has no referee. The induction above is the one in `#03-induction` of the same file with the leaf changed from a Gershgorin test to "polynomial extent" and the exponent left free; that it then reaches every $\theta''>0$ is my own computation, not refereed.

**Why it is a better target than HF or S42120.**

- It is weaker than both: a positive answer to S42120 makes every list a leaf.
- It asks for a frame only where no Pauli helps, which is where S43900 says nothing.
- A counterexample must be a list with no heavy Pauli *and* superpolynomial span extent. That is a counterexample to S42120 with extra structure, so HP can survive even if S42120 is false.
- It has a finite test: the lists of S4555 (Section 5, rung R4).

**To card it:** the split lemma as a theorem with a referee; HP as a conjecture; the claim above as a reduction HP $\Rightarrow$ S42216.

### 4.2 MC splits into popularity and retention (withdrawn)

**Note.** Pull request 134 (open when this was written) proves that MC is equivalent, up to constants, to LOWCAP: every list of at most $n^{2+\epsilon}$ stabilizer states captures less than $2^{-\eta n}$ of $T^{\otimes n}$. Under LOWCAP the hypothesis of MC never holds, so MC-a and MC-b are both vacuous consequences of it, and together they give it back. The split adds no smaller problem. It was not carded, and S43380 was not touched.

MC (S43380) asks for one signed Pauli $g$ with two properties. Under the hypothesis of MC (at most $n^{2+\epsilon}$ terms, captured mass at least $2^{-\eta n}$), let $\mathcal G$ be the set of signed Paulis fixing at least $n^{1+\epsilon}$ terms.

- **MC-a (popularity).** $\mathcal G$ is not empty.
- **MC-b (retention).** If $\mathcal G$ is not empty, some $g\in\mathcal G$ has $\|P_{Q_gV}v\|^2\ge2^{-C}\|P_Vv\|^2$.

MC is the conjunction, and each part follows from MC. They fail in different ways. MC-a is refuted by a list with no popular Pauli and mass $2^{-o(n)}$: the lists of S4555 are candidates of unknown mass. MC-b is a statement about how much of $T^{\otimes n}$ a popular Pauli can carry away. S43900(1) proves popularity, with no mass hypothesis, for lists of bounded block entanglement. As a ledger entry this would be the first joint reduction on a live chain: `assumes: [MC-a, MC-b]`, `concludes: [S43380]`.

### 4.3 The S43105 routes rest on S43101, which sits in `uses`

S43148 (CONF $\Rightarrow$ S43105) and S43103 (the best bound) both use S43101, the unchecked lower bound on rectangular matrix multiplication. In effect the route is the conjunction "CONF and S43101". The ledger shows it only through the effective status `proved` of S43148. A referee report on S43101 is the one task on this route that needs no new idea, and by the owner's rule it qualifies, because the goal S43105 depends on it.

### 4.4 Cards I could not split

- **TE through a Lipschitz functional** (S42221, S43021). The argument has three clauses: an $n$-free Lipschitz constant (S42222, proved), an exponentially small value at $T^{\otimes m}$ (proved), and a polynomial lower bound in the rank (open). Restricting the open clause to a $2^{-2m}$-ball around $T^{\otimes m}$ gives back TE itself. No smaller piece appears.
- **SA$_T$** (S41673). Its 11 attempts are already a case analysis by the shape of the span (dimension 2 and 3, codes, product spans, far clusters). The missing case is entangled spans with close members, which is the wall of Section 3 again.
- **DD, RG, PDR, CONF.** Each asks for one object. See the rungs R5 and R6 for tests of the methods.

## 5. Proposed rungs below the goals

A rung is a statement that a goal or a live hypothesis implies and that is not known. Proving one is progress that stays; refuting one kills everything above it. Two kinds are separated below: a **new-result** rung is not in the literature as far as the cards say, and a **method** rung only shows that a method works, by recovering a bound that is known by other means.

| Rung | Statement | Kind | Implied by | Status |
|---|---|---|---|---|
| R1 | ESR (S43620): $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ at $\delta_m=2^{-cm/2-1}$ | new result | S41800 (S43622); FLR S42132 (S43621) | carded, no attempts, shown as "no chain" |
| R2 | E$_B$: $\chi_\delta(T^{\otimes m})\ge m^{2+\epsilon}$ at $\delta=2^{-m^B}$ | new result for $B\le2$ | S41800 for every $B\ge0$; E$_B$ implies E$_{B'}$ for $B'\ge B$ | not carded |
| R3 | CAP$_{1/2}$: $\log_2f^*(d)\le C\sqrt d$, which gives $\chi_\delta(T^{\otimes n})\ge cn^2$ | new result | CAP$_\gamma$ S42900, hence everything in Problems 1 and 3 | not carded |
| R4 | the lists of S4555: (a) is their span extent polynomial in $t$? (b) how much of $T^{\otimes n}$ do they capture? | test | (a) a negative answer refutes S42120; (b) mass $2^{-o(n)}$ at $n^{2+o(1)}$ terms refutes LOWCAP (pull request 134), hence MC | not carded |
| R5 | $\tau_{\rm stab}(V)\le2^{O(\sqrt{k}\,\mathrm{polylog}\,k)}$ with no dependence on $n$ | method | S4580, SPLIT (a), IN-SPAN, HF | not carded |
| R6 | DD at any growing ratio: $\mathrm{dist}((T^{\otimes n})^{\otimes k},J_{k,d})$ above the threshold of S42200 with $k/d\ge n^\beta$, some $\beta>0$ | method | DD S42202 | not carded |

Notes on each.

- **R1.** This is the cheapest change: the rung exists and has a refereed implication from the goal. It needs a priority that puts it in front of agents. FLR (S42132) is a universal sufficient condition for it, implied by S39565, S43021 and S42205.
- **R2.** The error is a dial between what is known and the goal. At error $0$ the rank is exponential (the settled exact goal). S41579 gives $\chi_\delta(T^{\otimes m})\ge\min(\chi,\lceil\log_2(1/\delta)/m\rceil-1)$, which is superquadratic for $B>3$; the Description of S41583 reads S41585 as giving distance $2^{-O(R\log R)}$ from a span of $R$ states, which would cover $B>2$ (I did not recheck that step). For $B\le2$ both known methods, integrality and the robust bound S4552, give about $m^2/\log m$. So the first open rung is $B=2$, then $B=1$ (ESR), then $B=0$ (the goal). I do not know that E$_2$ is easier than the goal; it is where the two known methods meet.
- **R3.** The proved bound is $\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ (S2305). Removing the logarithm for the one vector $T^{\otimes n}$ gives $cn^2$ in place of $n^2/\log n$ by the argument of S42901 at $\gamma=\frac12$. The universal form (no logarithm in the rank–extent bound) is an open problem of Sinha and Lovitz, and round 62 worked on it. The $T$-only form is weaker and was not the target there, as far as the cards show. This improves a logarithmic factor, not an exponent; the owner has called such results uninteresting as goals, so it is offered only as a rung.
- **R4.** These are computations or short proofs on one explicit family. After the correction they test S42120 and LOWCAP directly, on a family with no heavy Pauli, which by S44421 is the general case.
- **R5.** The $n$-free bound on $\tau_{\rm stab}$ is $2^{O(k^{2/3}\log k)}$ (S40887), worse than the $2^{O(\sqrt{k\log k})}$ known for extent. Four chain cards ask the conditioning route to reach an exponent below $\frac12$ while it has not yet matched $\frac12$.
- **R6.** By the attempt lines of S42202, product witnesses and witnesses vanishing on stabilizer states cap $k/d$ at a constant. So the directional-degree certificate has not yet certified any growing bound, and DD asks it for $n^{2+\epsilon}$.

## 6. What this suggests for the build and the brief

These are suggestions for the owner; `ledger/build.py` and `AGENT-BRIEF.md` were not touched.

1. **Show rungs.** For each goal, list the open cards it implies and the open cards implied by its chain cards. Today ESR and FLR appear under "no chain to a goal", next to cards that really have none.
2. **Count problems, not cards.** "26 open cards would settle it" counts two equivalents and six pinned copies. Grouping cards joined by settled reductions in both directions, and marking pinned copies, would show about ten.
3. **Treat a joint reduction as joint.** `reduction_edges` draws one edge per hypothesis. With a joint card, each hypothesis would be shown as settling the conclusion alone. No live joint reduction exists yet (the one proposed in 4.2 is withdrawn).
6. **Test a dichotomy by padding before carding it.** A conjecture "structure, or a bound on a monotone quantity" is equivalent to the bound alone whenever generic padding destroys the structure (S44421, part 1). Both splits of Section 4 failed this test.
4. **Flag unchecked imports on a chain.** S43148 is the only `proved` reduction among the 41; the reason, S43101, is visible only in its `uses`.
5. **In the brief:** a new hypothesis one hop from a goal should say which existing chain card it is a copy, an equivalent or a strengthening of, and should come with either a split or a rung. Six of the thirty cards are pinned copies, all created since the autonomous loop began on 2026-12-01.

## 7. Not done

- The proofs of the 41 reductions were not read; implications are quoted from titles, Statements and Descriptions.
- The split lemma behind HP is unrefereed and uncarded. The claim in 4.1 has no referee, and after the correction it needs none: HP gives S42120 directly.
- No split that survives padding was found. Candidates not tested: a dichotomy over the rank-attaining decompositions of one vector, and certificates that are not monotone under enlarging the list.
- Duplicates were searched by card title only (heavy Pauli, popular Pauli, log removal, syndrome splitting). A card with the content of HP, E$_B$ or CAP$_{1/2}$ under another name may exist among the 3312.
- No literature search was run for any proposed rung.
- No card, attempt file or generated file was changed. This directory is a proposal for the coordinator.


