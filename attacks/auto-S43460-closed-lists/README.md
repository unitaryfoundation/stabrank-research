# auto-S43460-closed-lists

Agent E, run 94, claim S43460 (Q SPLIT). Reserved ids S46900-S46939.

## 01 Claim

**Card.** [[S43460]] (Q SPLIT, priority high): does every span $V$ of $k$ stabilizer states have either (a) $\tau_{\rm stab}(V)\le2^{Ck^\gamma}$ or (b) a balanced split $V\subseteq A+B$ into spans of at most $\lceil k/2\rceil$ stabilizer states with $1/(1-c(A,B))\le2^{Ck^\gamma}$, for some $\gamma<\frac12$?

**Why this card.** Its chains to S41800 pass only through refereed reductions: [[S43461]] to [[S39565]], then [[S41811]], or [[S42218]] and [[S42217]], or [[S42902]] and [[S42901]].

**What is known** (dossier).
- On independent *closed* lists (the span holds no stabilizer ray besides the list's own), case (b) is exactly a balanced partition of the list, and a spread near-null Gram vector rules every partition out ([[S43820]]). So on closed lists SPLIT is case (a).
- With $W=V$, case (a) on a closed list is the bound $\lambda_{\min}(G)\ge2^{-Ck^\gamma}$, because the list is then the only in-span stabilizer basis ([[S43822]]).
- The known exponentially ill-conditioned lists are not closed. Closed lists have all overlaps $0$ or at most $2^{-3/2}$ ([[S43821]]).

**Method.**
1. Search for ill-conditioned closed independent lists at $n\le4$. The search minimises $\lambda_{\min}(G)$ over lists, with closure checked against all stabilizer states.
2. If closed lists stay well conditioned, state CLOSED: every closed independent list of $k$ stabilizer states has $\lambda_{\min}(G)\ge A^{-1}k^{-C}$ (or $\ge2^{-Ck^\gamma}$). Attack it through the structure of near-null vectors: a near-dependency among stabilizer states should force a stabilizer ray into the span.
3. If an ill-conditioned closed family appears, it is an adversary for SPLIT on closed lists, and case (a) then needs a proper superspace.

## 02 First numerics and a polynomial family (run 94, notes)

**Search** (`closed.py`, scratchpad only). It enumerates all stabilizer states (60, 1080 and 36720 for $n=2,3,4$, as expected) and checks closure by projecting every stabilizer state onto the span. It builds closed independent lists greedily, then runs a local search on $\lambda_{\min}(G)$ (four restarts, 400 single-state swaps each).

| $k$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| closed, $n=4$ | 0.317 | 0.194 | 0.132 | 0.101 | 0.070 | 0.044 | 0.027 |
| any proposal, $n=4$ | 0.191 | 0.201 | 0.107 | 0.083 | 0.055 | 0.032 | 0.027 |

At $n=3$, $k=4$: closed $0.245$ against $0.079$. At $n=4$, closure barely raises the floor, and the closed floor falls roughly geometrically (ratio about $0.63$) from $k=6$ to $9$. With $k$ close to $2^n=16$ the span fills a large part of the space, so this may be a small-$n$ effect. It is the first sign that closed lists can be ill-conditioned. The search is short.

**Small $k$ by hand.** Closed overlaps are $0$ or at most $2^{-3/2}$ ([[S43821]]). Gershgorin then gives $\lambda_{\min}\ge1-(k-1)2^{-3/2}$, which is positive only for $k\le3$ ($0.646$ for pairs, $0.293$ for triples).

**A family with $\lambda_{\min}$ about $k^{-1/2}$** (not checked for closure). Take $|0^n\rangle$ and $\phi_T=|{+}\rangle^{\otimes T}|0\rangle^{\otimes T^c}$ for the $m\approx n^2/6$ triples $T$ of a Steiner triple system.
- Overlaps: $2^{-3/2}$ with $|0^n\rangle$; $2^{-2}$ for triples sharing a point; $2^{-3}$ for disjoint triples.
- In $v=|0^n\rangle-\frac{2^{3/2}}m\sum_T\phi_T$ the $|0^n\rangle$ component cancels. What is left is $-\frac1m\sum_T\sum_{\emptyset\ne S\subseteq T}|e_S\rangle$, of squared norm $\frac1{m^2}\bigl(n r^2+4m\bigr)$ with replication $r=(n-1)/2$. That is about $\frac9n$.
- The coefficient vector has norm about $1$, so $\lambda_{\min}\lesssim9/n\approx9/\sqrt{6k}$.

Blocks of size $t$ with pairwise intersections at most one give about $t^2/n+2^t/m$. This is still polynomial in $k$. Closure of these lists needs a check that the span holds no other stabilizer ray. I have no enumeration for that at $n\ge7$.

**Next.**
1. Longer searches at $n=4$ up to $k=12$, to see whether the geometric decay continues.
2. A closure test for structured lists at $n=7,9$: stabilizer states in a small span, through the support and phase structure.
3. If the decay is geometric in $k$ at fixed $n$, look for a family that keeps it as $n$ grows. That would make closed lists an adversary for case (a) with $W=V$.

## 03 Longer search at n=4, and what closure excludes (run 95, notes)

**Search** (`closed.py`, seed 5, 1500 swaps per restart, four restarts):

| $k$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| closed | 0.317 | 0.194 | 0.131 | 0.082 | 0.050 | 0.033 | 0.021 | 0.011 | 0.0055 | 0.0072 |
| any proposal | 0.209 | 0.159 | 0.074 | 0.069 | 0.046 | 0.033 | 0.020 | 0.0067 | 0.0039 | 0.0029 |

At $n=4$ the closed floor falls by a factor of about $0.6$ per added state up to $k=11$. The value at $k=12$ only means the search found worse lists there. Closure costs at most a factor of $2$ over unrestricted proposals. The best lists are kept as indices into the enumeration of `closed.py` (deterministic order), in the scratchpad output. Whether the decay survives at large $n$ with $k\ll2^n$ is the question. At $n=4$, $k=11$ fills most of $\mathbb C^{16}$.

**What closure excludes.**
- *Pauli-related orthogonal pairs.* If $\psi\propto P\phi$ for a Hermitian Pauli $P$ that does not fix $\phi$, then $(I\pm P)\phi$ is a stabilizer state in $\mathrm{span}\{\phi,\psi\}$. So closed lists contain no such pair. In particular a list of characters $\chi_a$, or of any Pauli orbit, is never closed. Fourier-support families (bent functions against characters) are excluded.
- *The compressed chain* [[S40641]]: $1$ and $B_1$ have overlap $|\mathbb E(-i)^{\ell_1}|=2^{-1/2}$. Closure forbids this ([[S43821]]). Its near-null vector telescopes through single-qubit steps $(-i)^\ell=\alpha+\beta(-1)^\ell$, each costing overlap $2^{-1/2}$. A closed analogue needs a telescoping step whose pairs all sit at overlap $0$ (not Pauli-related) or at most $2^{-3/2}$.

**Consequence for SPLIT.** If the $n=4$ decay is real for growing $n$, closed lists are exponentially ill-conditioned. Case (a) of S43460 would then need a proper superspace $W\supsetneq V$, and case (b) is ruled out by [[S43820]] whenever the near-null vector is spread. A closed family with $\lambda_{\min}\le2^{-ck}$ and spread near-null vectors would answer S43460 in the negative, unless superspaces heal it. This would be a refutation route rather than a proof.

**Next.** Read the near-null vectors of the best $k=10,11$ lists (their overlap pattern and Clifford type), and look for a telescoping step at overlap at most $2^{-3/2}$ that can be repeated on fresh qubits.

## 04 Near-null vectors of the best lists, and a telescoping plan (run 96, notes)

**Structure** (`nearnull.py`, scratchpad only, on the best $k=10,11$ lists of section 03):
- Every nonzero overlap is $2^{-3/2}$ or $2^{-2}$ ($j\in\{3,4\}$); the rest are orthogonal. Supports have sizes $2$ to $16$.
- The spectrum has a clear gap. At $k=10$: $\lambda_1=0.011$, $\lambda_2=0.216$. At $k=11$: $\lambda_1=0.0055$, $\lambda_2=0.210$.
- The near-null vector is spread, with participation ratio $6.8$ of $10$ and $7.5$ of $11$. Dropping any single state leaves $\lambda_{\min}$ between $0.011$ and $0.16$. The near-dependency is collective, not carried by a small sublist.
- By [[S43820]](3), every balanced partition then has $1/(1-c)\gtrsim0.42\,\|z_I\|^2\|z_{I^c}\|^2/\lambda_1$, about $20$ here. So case (b) fails on these lists, as the barrier predicted.

**Caveat: small $n$ cannot test SPLIT.** $W=(\mathbb C^2)^{\otimes n}$ with the computational basis gives $\tau_{\rm stab}(V)\le2^n$ for every $V$. At $n=4$ case (a) holds with $\tau\le16$. The numerics only say that $W=V$ is a bad choice. A counterexample to S43460 needs closed lists with $\lambda_{\min}\le2^{-ck^{\gamma'}}$ on $n\gg k^{1/2}$ qubits, *and* no well-conditioned superspace. Neither is in sight.

**A telescoping construction to test next.** The compressed chain [[S40641]] rests on the exact identity $1=\alpha\,i^{\ell}+\beta\,(-i)^{\ell}$ with $|\alpha|=|\beta|=2^{-1/2}$. It gives $\psi_{k-1}=\alpha\psi_k+\beta B_k$, and telescoping leaves the residual $\alpha^L\psi_L$. A closed analogue needs a *block identity* $1=a_0f_0+\sum_{t=1}^ra_tf_t$ on a block of $m$ fresh qubits with:
- $f_0,\dots,f_r$ unimodular stabilizer phases and $|a_0|<1$;
- pairwise ratios $\bar f_tf_s$ of rank at least $3$, or orthogonal but not related by a Pauli;
- $|\mathbb E f_t|\le2^{-3/2}$.

With $\psi_k=\psi_{k-1}f_0^{(k)}$ and $B_{k,t}=\psi_{k-1}f_t^{(k)}$ on block $k$, the list $\{1\}\cup\{B_{k,t}\}$ has $k=rL+1$ states and a near-null vector of norm $|a_0|^L$. Cross-block overlaps factor as products of block expectations, so they are at most $2^{-3/2}$. What must be checked:
1. A block identity exists at $m=3$ or $4$ (a finite search over stabilizer phases).
2. The span of $\{1,f_1,\dots,f_r\}$ on one block holds no other stabilizer ray.
3. Closure survives the chaining. That is a statement about stabilizer states in $\sum_k\psi_{k-1}\mathrm{span}\{f^{(k)}_t\}$.

If all three hold, closed lists are exponentially ill-conditioned, and S43460 then has to be decided by superspaces.

## 05 Telescoping is never closed; the floor is monotone in n (run 97, notes)

**The block-identity plan of section 04 fails by construction.** From $1=a_0f_0+\sum_{t\ge1}a_tf_t$ we get $f_0=a_0^{-1}\bigl(1-\sum_ta_tf_t\bigr)\in\mathrm{span}\{1,f_1,\dots,f_r\}$. In the chained list, $\psi_1=f_0^{(1)}=a_0^{-1}\bigl(1-\sum_ta_tB_{1,t}\bigr)$ is a stabilizer state in the span that is not in the list. Adding the $\psi_k$ to the list makes it exactly dependent. The same holds for the compressed chain [[S40641]]: $\psi_1=(1-\beta B_1)/\alpha$.

In general, a list is closed iff no linear combination of two or more of its states is proportional to a stabilizer state. Any construction whose near-null vector is a telescoping sum has stabilizer partial residuals, so it is never closed. A near-null vector of a closed list must be *collective*: none of its partial sums is a stabilizer ray. This matches the spread vectors of section 04.

**Monotonicity in $n$.** Write $\lambda^{\rm cl}(k,n)$ for the least $\lambda_{\min}(G)$ over closed independent lists of $k$ stabilizer states on $n$ qubits. Then $\lambda^{\rm cl}(k,n+1)\le\lambda^{\rm cl}(k,n)$. The map $L\mapsto L\otimes|0\rangle$ keeps the Gram matrix. It keeps closure because a stabilizer state $s$ in $\mathrm{span}(L)\otimes|0\rangle$ satisfies $s=(I\otimes|0\rangle\langle0|)s$, so $s=s'\otimes|0\rangle$ with $s'$ a stabilizer state in $\mathrm{span}(L)$. So more qubits can only lower the closed floor. The $n=4$ values of section 03 are upper bounds for every $n\ge4$, and the question is the limit $\lambda^{\rm cl}(k)=\inf_n\lambda^{\rm cl}(k,n)$.

**Search at $n=5$** (`closed5.py`, scratchpad only). It enumerates the orbit of $|0^n\rangle$ under $H$, $S$ and $CZ$ as phase codes, finding $2423520$ states at $n=5$ and $36720$ at $n=4$. A move replaces a list state by a random 1-to-3-gate neighbour of a list state. Closure is checked against all states, only when $\lambda_{\min}$ does not rise. Three restarts of 1500 moves gave:

| $k$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| closed, $n=5$ search | 0.207 | 0.150 | 0.087 | 0.058 | 0.037 | 0.069 | 0.023 | 0.011 | 0.032 |
| closed, $n=4$ (section 03) | 0.194 | 0.131 | 0.082 | 0.050 | 0.033 | 0.021 | 0.011 | 0.0055 | 0.0072 |

By monotonicity, the $n=4$ row is already an upper bound at $n=5$. The $n=5$ search never beats it, and its spread across restarts is large (at $k=9$, $0.069$ to $0.089$). So the search is too weak in the larger space to measure $\lambda^{\rm cl}(k,5)$. These numerics cannot tell a polynomial floor from an exponential one. A sharper test needs structured candidates, not local search.

**Next.** Compare the closed-list question with the walk embeddings on main ([[S46582]], [[S46620]]) and with frames for rotation walks ([[S47024]]): if every stabilizer list embeds in a walk whose frame is well conditioned, case (a) of SPLIT may hold through frames without any closed-list bound.

## 06 Walks, stars and subcube lists (run 98, notes)

**The walk cards on main.**
- [[S46620]](3) and [[S47024]] put every stabilizer list inside a rotation walk. So frames for walks are as strong as frames for lists, and those give HF_qp.
- The ill-conditioned walk of [[S47023]] is a *star*: an orthonormal list $\psi_0,\dots,\psi_{m-1}$ plus $\psi_m=\sum_s2^{-(m-s)/2}\psi_s+2^{-m/2}|0^n\rangle$, with floor about $2^{-m}$ and an orthonormal frame.
- It is not closed. Consecutive states sit at overlap $2^{-1/2}$, and $|0^n\rangle$ lies in the span. This is the telescoping pattern of section 05 again. So none of these cards bears on closed lists directly.
- Frames escape the span, so a closed-list floor matters for SPLIT only on closed spans. Non-closed spans cannot be made closed by changing the basis.

**Closed stars from subcubes.** Take $\psi=|{+}\rangle^{\otimes n}$ and subcube states $\psi_{Q_s}$ on disjoint pieces covering all but a set $M$, as in [[S46340]]. Then $\lambda_{\min}\approx|M|2^{-n-1}$. Closure forces three things:
- Distinct pieces have distinct fixed-coordinate sets. Two pieces with the same fixed set are translates, hence an orthogonal Pauli-related pair.
- Every piece fixes at least $3$ coordinates ([[S43821]]: the overlap with $\psi$ is $2^{-|F|/2}$).
- $M$ supports no stabilizer state. Since $\mathbf 1_M\in V$, we need $|M|\ge3$ and $M$ not affine.

Recursing on $M$ (refine each point of $M$ on fresh qubits) needs a *different* partition for each point of $M$, to keep fixed sets distinct. The leftover then multiplies by $|M|\ge3$ per level. With $L$ levels of $n_0$ qubits, $k\approx|M|^L$ while $\lambda\approx(|M|2^{-n_0})^L$, a *polynomial* floor $k^{-\log_2(2^{n_0}/|M|)/\log_2|M|}$. A single-point leftover would give an exponential floor, but closure forbids it. This is a heuristic for the subcube class, not a proof.

**Closed $0/1/{+}$ lists.** For product states with letters $0,1,+$:
- The overlap is $0$ if the two words conflict on a fixed coordinate, and $2^{-|S\triangle S'|/2}$ otherwise, where $S,S'$ are the $+$-positions.
- Closure means each $+$-pattern $S$ occurs at most once, and two compatible words have $|S\triangle S'|\ge3$.

Search (`letters.py`, scratchpad, closure checked against all states):

| $k$ | 3 | 4 | 5 | 6 | 7 | 8 | $\ge9$ |
|---|---|---|---|---|---|---|---|
| closed $0/1/{+}$, $n=4$ | 0.500 | 0.293 | 0.245 | 0.146 | 0.108 | 0.086 | none found |

At $k=8$ the $0/1/{+}$ floor is $0.086$, against $0.033$ for general closed lists. Greedy construction found no closed $0/1/{+}$ list beyond $k=8$ at $n=4$. At $n=5$ (two restarts of 600 moves):

| $k$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| closed $0/1/{+}$, $n=5$ | 0.179 | 0.108 | 0.128 | 0.106 | 0.074 | 0.099 | 0.064 | 0.059 | 0.065 |

From $k=7$ to $14$ the $0/1/{+}$ floor falls by less than a factor of $2$. General closed lists fall by a factor of about $0.6$ per state at $n=4$. Within this class the numerics fit the polynomial heuristic above. The search is short. The run then finished: $0.061$ at $k=15$ and $0.098$ at $k=16$, where one of two greedy starts failed.

**Where this leaves the claim.**
- Closed lists bear on SPLIT only for closed spans. Neither the walk cards nor S46340 touch them.
- The candidate statement CLOSED-SUB is that closed lists of subcube states have $\lambda_{\min}\ge k^{-C}$. It is plausible but would cover only a narrow class.
- General closed lists at $n\le5$ are not decided by local search.

The six-run limit falls at run 99.

## Log

- Run 94: claim opened. Closed-list search at $n\le4$: the floor falls from $0.317$ ($k=3$) to $0.027$ ($k=9$), roughly geometrically, and closure barely helps at $n=4$. A Steiner-triple family has $\lambda_{\min}\lesssim k^{-1/2}$, closure not checked. Held for run 95.
- Run 95: longer search; at $n=4$ the closed floor falls about $0.6\times$ per state up to $k=11$ ($0.0055$). Closure excludes Pauli-related pairs and the compressed chain's steps. The route may be a refutation. Held for run 96.
- Run 96: near-null vectors of the best lists are spread (participation about $7$), with all overlaps at $j\in\{3,4\}$. Small $n$ cannot test SPLIT, since $\tau_{\rm stab}\le2^n$. Planned a block-identity telescoping construction (section 04). Held for run 97.
- Run 97: telescoping lists are never closed, since partial residuals are stabilizer states in the span. The closed floor is nonincreasing in $n$. The $n=5$ search (all $2423520$ states) did not beat the $n=4$ floors, so it is inconclusive (section 05). Held for run 98.
- Run 98: the walk cards (S46620, S47023, S47024) do not touch closed lists, since their ill-conditioned walks are telescoping stars. Closed subcube stars force distinct fixed sets and a leftover of at least $3$ points, which heuristically gives a polynomial floor. Closed $0/1/{+}$ lists decay slowly at $n=5$ (section 06). Held for run 99.
- Run 99: sixth run with no proved card and no carded reduction, so the claim is closed. Attempt lines are in `ledger/attempts/S43460-2026-12-08-auto-s43460-closed-lists.md`. Open directions are the closed-list floor at large $n$ through structured candidates, and CLOSED-SUB for subcube lists.
