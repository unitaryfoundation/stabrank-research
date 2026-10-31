# Y7 report: successors and re-pointing

Round 36, second step. Agent Y7. Date 2026-10-31. Id block S4230-S4239; used S4230 to S4235. Plan: `attacks/round36-referee/plan-Y7.jsonl`, 34 lines (6 new cards, 6 roots, 22 users). Cards: `attacks/round36-referee/cards-Y7/`. No note: every proof is in a route, a referee file or the card's Description.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S0342 | - | - | refuted | S4230 | Ten point masses of $\delta_{5,2}$ are minimal of depth 0. "Minimal" becomes optimal; every value unchanged; depth step proved inline. |
| S0342 | $\rho_2$, $\ge6$ at $(7,2)$ | S0347 | re-point | S4230 | Note 8f Theorem 6 takes $\rho_2$ and the value; no depth clause of S0342. |
| S0342 | $\rho_2(\delta_{5,2})=3$ | S0721 | re-point | S4230 | Value only; depth step is S4200(1). |
| S0342 | $\rho_2(\delta_{6,2})=4$ | S0722 | re-point | S4230 | Value only. |
| S0342 | $\rho_2(\delta_{6,3})=3$ | S0723 | re-point | S4230 | Value only. |
| S0342 | $\rho_2(\delta_{7,3})=5$ | S0724 | re-point | S4230 | Value only. |
| S0342 | definition of $\rho_2$ | S0761 | re-point | S4230 | Lift lemma; values are consistency remarks. Sealed text names S0342. |
| S0342 | $\rho_2(\delta_{7,3})=5$ | S0762 | re-point | S4230 | Value through S0761; S0346(1) is now S4200. |
| S0342 | $\rho_2$, range $\{6,7\}$ | S0766 | re-point | S4230 | Settles the open value; own computation. |
| S0342 | definition of $\rho_2$ | S1623 | re-point | S4230 | $\rho_2=7$ comes from S0766. |
| S0342 | values, $(\rho_2,\chi)$ | S4200 | re-point | S4230 | Pass 4: Correct. N49: takes values only. No cycle: S4230 proves its step inline. |
| S2143 | - | - | refuted | S4231 | Fails at $k=1$. All clauses stand at $k\ge2$; polynomial cap at $k=1$. No live users. |
| S2365 | - | - | refuted | S4232 | Three false clauses; sealed text is not route Proposition 6.1. Route's form stands. No live users. |
| S0042 | - | - | deprecated | S4233 | Proof fixes $k$; conclusion carries $k^{-\beta}$; T-count approximate. Pointer's `cor:beta2`. Reduction fields move. |
| S0042 | $k=5$ transfer | S0361 | re-point | S4233 | Fixed $k$, so it stands. Card stays `stated`: route 05 Theorem 3.1 unrefereed. |
| S0054 | - | - | deprecated | S4234 | Per-piece clause unproved, would imply S0045. Replaced by $\nu_T(y)>\mathrm{thr}_T$; depth global over $H$. |
| S0054 | Thm 10.1(1) | S0053 | re-point | S4234 | Clause 2(i), for any $U$ containing the low supports, shell included. |
| S0054 | none | S0056 | drop | - | Sealed conjecture needs only depth of S0041; implication is S0357. S4234 in `related`. |
| S0054 | none | S0057 | drop | - | Sealed question invokes S0055 only; S0054 is motivation. S4234 in `related`. |
| S0054 | Thm 10.1(1), Lemma 10.0(b) | S0111 | re-point | S4234 | Deprecated by this plan; edge kept honest. Its successor S4235 uses S4234. |
| S0054 | $\mathrm{Deep}_T$, Thm 10.1(3) | S0158 | re-point | S4234 | Clause 2(iii) and the definition. No per-piece reading. Its old Gap is unaffected. |
| S0054 | $e^*_T>$ threshold | S0162 | re-point | S4234 | Clause 4 has $\epsilon'>\epsilon/5$, as N62 requires. Overclaim of S0162 itself is Y5's. |
| S0054 | $e^*_T>$ threshold | S0174 | re-point | S4234 | Clause 4. `doubt`: sealed $\epsilon,\epsilon'$ unrelated. |
| S0054 | none (S4170(4) is used) | S0357 | re-point | S4170 | Pass 4: Correct. N63: proof invokes S4170 clause 4, and S0054 misses the log form. S4234 in `related`. |
| S0054 | $e^*_T>$ threshold | S0480 | re-point | S4234 | Clause (i) is S4234 clause 4. `doubt`: sealed $\epsilon,\epsilon'$ unrelated. |
| S0054 | Cor 10.2, general $k$ | S0621 | re-point | S4234 | Clause 3, now sealed at $k\ge2$; was proof text. |
| S0054 | Lemma 10.0(b), Cor 10.2 | S0625 | re-point | S4234 | Clauses 1 and 3 at general $k$. |
| S0111 | - | - | deprecated | S4235 | $CM^\theta$ forms give the goal, not (W), for $\theta\ge3/25$. (W) now per $n$. Reduction fields move. |
| S0111 | third form, for the goal | S0360 | re-point | S4235 | Clause 4(b). $a_{\max}\le C\log_2M$ gives the goal for every $\theta<3/10$. |

Checks, by hand since Bash is blocked: each `uses_remove` read from the card's current `uses`; each id exists or is in S4230-S4235; no cycle. S4230 reaches S0371 and S4171, whose chains (S0040, S0041, S0044) do not reach S0342 or S4200. S4234 reaches only S0041, S0047, S4170. S4235 adds S0100, S0101, S0302, S4180. S4232 reaches S1640, S2360, S4171. S4231 reaches S0047, S2142, S3783, S4171. Step 4 (`uses` corrections) skipped, as the list says, except where a root's successor carries N49's or N85's correction.

## Real losses

None among live cards. No user needs a false clause.

What is lost is text with no live user:

- **S0342:** "every minimal decomposition" at the five cells. All ten users take values or the definition.
- **S2143:** the 2-adic cap at $k=1$. It was false. Its three users are deprecated.
- **S2365:** the sealed constants $\max_r2^{-r}\binom kr$, the bound independent of $d_{\mathcal C}$, and the $\alpha_{\max}$ middle terms. All false. "Nearly all the extent lies in the complement" is dropped as not proved, and the closing sentence is for fixed $k$ only.
- **S0042:** $\tilde\Omega(m^\beta)$ for growing $k$. The unconditional inequality stands, so the true exponent can be read off.
- **S0054:** the per-piece reading of "deep". Never proved. Its History already warned against it.
- **S0111:** $e^{\min}\le CM^\theta$ and $a_{\max}\le CM^\theta$ as sufficient for (W) at $3/25\le\theta<3/10$. They still give the goal, which is what S0360 and S0155 use.

## For the coordinator to decide

- **S4234 goes beyond N63's one-line fix, on purpose.** Clauses 1 to 3 are at every $k\ge2$, $T$ may be real, $\epsilon$ and $\epsilon'$ are separate, and $U$ is any set containing the low supports. Reasons: S0621 and S0625 cite the general-$k$ proof text (route 09 section 2 re-derived it and asked for this citation); S0111, S0162, S0174, S0480 need $\epsilon'>\epsilon/5$ (N85, N62); S0111 has real $T$ (N85: "$-3$ survives real $T$"); S0053 uses the shell. Each widening is one line of the route's own proof, and the Description says which. Clause 2(ii) and (iii) stay at integer $T$. The `doubt` on S4234 says this.
- **S4235 restructures S0111 more than "one line".** N85's fix is "each of these implies the conclusion, with the per-$n$ dichotomy", and the per-$n$ form of clause 1 is what that needs. Clause 4 is N85's (e) and (f).
- **S4231** states $e_T$ as $-\min_{l\in T}v(c_l)$, not the sealed literal with $v_2$ and gcd. They agree when $C_T$ meets the layer, the only case that matters. No user, so this is cleanliness only.
- **S4232** renames the route's $C_k$ to $\gamma_k$, because S2360 owns $C_m$.
- **S0357:** N63's replacement of S0054 by S4170 may also be emitted by the `uses` agent. Duplicates are harmless.

## Flags not chased

- **S0155 is not in my list because it is Y5's root, but it uses S0054 and S0111.** Any successor from Y5 that keeps those edges would be tainted by this plan: read S0054 as S4234 (or S4170 alone) and S0111 as S4235. Y5's report was still a skeleton when I checked. N61 says S0357 should go too.
- **S0162:** same for any corrected card Y5 writes: cite S4234 clause 4.
- **S0174, S0480:** sealed text leaves $\epsilon,\epsilon'$ unrelated. S0174's clause and S0480(i) need $\epsilon'>\epsilon/5$ (N62's finding on S0162). `doubt` on both lines; not a verdict.
- **S0174 Description:** "the deep classes must cover $(1-o(1))N$ layer points" reads the failed clause per piece. Not sealed.
- **S0112 Description:** repeats "weaker sufficient forms" with $a_{\max}\le CM^\theta$: sound for the goal, not for (W) (N85).
- **S0045 Description:** "at every $T\le n^{3/5-\epsilon}$" repeats S0054's tied range; the citation should read S4234.
- `attacks/round25-exchange/01-basis-exchange.md` Cor 6.3 (S2), (S3) still claim (W). S4235's Evidence says to read them with the card.
- Sealed texts of S0761 and S0158 name S0342, S0054 (immutable). My History notes point to the successors.
- Note 8c Theorem `thm:integral`(2), its abstract and closing section keep "minimal", as does Note 8f Corollary 5 (N49).
- S0371 rests on private scripts and on S0328, `proved`, unrefereed (N49, Y4). S4230's $\chi$ column rests on it.
- S0347's second-kind bound is its own SAT run ("3 and 4 flats do not suffice"), not a value in S0342 or S4230. Script is in the private directory; unchecked.
- `attacks/round24-k5/10-exact.md` cites "41 Lemma 4.4", pruned; S4234 reads it as S4170(1) (N63).
- `writeup/dicke/main.tex`, proof of `prop:transfer`: "non-increasing" should be "non-decreasing". Harmless (N75).
- S0023's History and `related` still name S0042; S0302's `related` too. Prose only.
