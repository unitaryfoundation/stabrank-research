**RETRACTED AS STATED (2026-08-08): the dictionary used omitted
linear terms in q and was 2^n times too small. See
ERRATUM-dictionary.md. The statement holds for the small
dictionary only; the lower bound must be redone.**

# Theorem: frank_3(F_4) >= 5  [(H4) resolved, 2026-08-07]

**Statement.** F_4(z) = omega_8^{|z|} admits no exact decomposition
into 4 full-support quadratic-phase terms c_i i^{d_i.z}(-1)^{q_i(z)}.
Hence frank_3(F_4) >= 5, and with the known upper bound,
frank_3(F_4) in {5, 6}.

**Proof.**
1. frank_3(F_3) = 4, proved twice independently (registry ledger:
   KILL-dev route and VERIFY-F3's distinct route).
2. UNIQUENESS (machine, exact): among all C(64,4) = 635,376 supports
   in the n = 3 dictionary, exactly one admits an exact decomposition
   of F_3: the fully symmetric support
   {(d,q) : d in {0, 111}, q in {0, K_3}} (machine/n3class.py;
   numeric prefilter at 1e-9 confirmed exactly in sympy; robustness
   rerun at tolerance 1e-5 CONFIRMED the same unique support,
   2026-08-07).
3. RESTRICTION: suppose F_4 = sum_{i=1}^4 c_i t_i. Fix a coordinate j
   and set z_j = 0. Each t_i restricts to an n = 3 dictionary term
   (d and q restrict to the complementary 3-subset), giving a
   decomposition of F_3 with at most 4 terms. If two restricted terms
   coincided, combining them would yield a decomposition of F_3 with
   at most 3 terms (if their coefficients cancel, even fewer),
   contradicting (1). So the four restrictions are distinct and form
   a 4-term decomposition of F_3, which by (2) is the symmetric one.
4. Applying (3) for every coordinate j: each d_i restricted to every
   3-subset lies in {000, 111}, so d_i in {0000, 1111}; each q_i
   induces on every 3 vertices the empty or complete graph, so q_i is
   empty or K_4 (a graph whose every induced triangle-count is 0 or 3
   is empty or complete). Hence all four terms lie in the
   4-element symmetric sub-dictionary at n = 4.
5. SPAN CHECK (machine, exact): F_4 is not in the span of those four
   terms (machine/h4final.py; the 16 x 4 exact system is
   inconsistent). Contradiction. QED.

**Dependency profile.** Steps 3-4 are hand mathematics (one paragraph
plus a trivial graph lemma). Step 1 is inherited from the registry's
doubly-proved ledger. Steps 2 and 5 are exact machine computations
with released code; step 2's numeric prefilter is being re-run at a
1000x looser tolerance to rule out prefilter misses (any candidate it
surfaces gets the same exact confirmation; the exact step is the
arbiter either way).

**Consequences.** (H4) was the designated frontier of the RELFAC
program and the gate of the growth engine G2
(frank_3(F_{n+3}) >= (4/3) frank_3(F_n)-shape). The exact ledger
becomes frank_3(F_1..F_4) = 2, 3, 4, {5,6}: the dimension heuristic
frank_3(F_n) >= n+1 survives at the first size where the symmetric
mechanism cannot enforce it. The proof template (restriction to
uniquely-decomposable smaller cases + span exhaustion of the forced
sub-dictionary) is a candidate induction step for growth at larger n:
its generalization is now the program's central question.
