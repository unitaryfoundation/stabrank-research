# Prior-art check: rank_3 (quadratic-query dimension) of an address function of quadratic forms

Date: 2026-07-31. Scope: F(x,y) = (−1)^{q_x(y)} (address/multiplexer of r = 2^t quadratic forms on disjoint blocks), rank_3(F) = min s such that F = Γ(Q_1,…,Q_s) with Q_i quadratic (possibly nonclassical), claim rank_3(F) = Θ(r) while F is a ±1-combination of r² quadratic phases.

---

## Thread 1: Decision trees with low-degree polynomial queries over F_2

**Verdict: NOT FOUND** (in the F_2 / exact-value setting).

- Over the reals there is the classical **algebraic decision tree** model — nodes query the *sign* of a degree-d real polynomial (Ben-Or, STOC 1983; Steele–Yao; see e.g. [Jeff Erickson's notes on algebraic decision trees](https://jeffe.cs.illinois.edu/teaching/497/06-algebraic-tree.pdf)). Lower bounds there are topological (Milnor–Thom, Björner–Lovász–Yao) and do not transfer to F_2-valued quadratic queries.
- Generalized-query decision trees over the Boolean cube exist for **monotone queries, AND/OR/threshold queries** ([Power of Decision Trees with Monotone Queries, arXiv:2301.00136](https://arxiv.org/pdf/2301.00136), [Decision trees with Boolean threshold queries](https://www.researchgate.net/publication/2617604_Decision_trees_with_Boolean_threshold_queries)) and of course parity queries (Thread 2). I found **no paper defining or lower-bounding decision trees whose queries are degree-2 F_2-polynomials**, adaptive or non-adaptive, and no address-function-style separation for such a model.

Relevance: the model "non-adaptive quadratic-query decision tree / quadratic certificate dimension" appears to be unnamed and unstudied as such in the query-complexity literature.

## Thread 2: Parity decision tree generalizations to quadratic queries

**Verdict: NOT FOUND.**

- The PDT line (Kushilevitz–Mansour; [O'Donnell–Saks–Schramm–Servedio-style Fourier inequalities, arXiv:1506.01055](https://arxiv.org/pdf/1506.01055); [Fourier Growth of Parity Decision Trees, arXiv:2103.11604](https://arxiv.org/pdf/2103.11604); [PDT complexity vs granularity, ECCC TR18-174](https://eccc.weizmann.ac.il/report/2018/174/revision/2/download/); [On parity decision trees for Fourier-sparse functions, ToCT 2024 / arXiv:2008.00266](https://arxiv.org/pdf/2008.00266); Chattopadhyay–Mande–Sherif's log-rank counterexample) uniformly restricts to **linear** queries. No "quadratic decision tree" model appears in any of these authors' works that I could find.
- Closest-sounding hit: [Bhrushundi–Chakraborty–Kulkarni, "Property Testing Bounds for Linear and Quadratic Functions via Parity Decision Trees"](https://link.springer.com/chapter/10.1007/978-3-319-06686-8_8) — but there the *tested* functions are quadratic while the *queries* are still parities. Not the same model.

Relevance: the natural d=2 special case of the proposed model — **non-adaptive PDT depth = Fourier dimension** — is exactly the well-studied "Fourier sparsity vs Fourier dimension" problem (Thread 4). Nobody has moved this calibration to d=3. That is a strong sign the question is open and also a useful framing to cite.

## Thread 3: The specific family (−1)^{q_x(y)} (address function of quadratic phases)

**Verdict: NOT FOUND.**

- **Stabilizer-rank literature**: [Peleg–Shpilka–Volk, arXiv:2106.03214](https://arxiv.org/abs/2106.03214) ([ITCS 2022](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2022.110)), [Lovitz–Steffan, "New techniques for bounding stabilizer rank", Quantum 2022](https://quantum-journal.org/papers/q-2022-04-20-692/), [Mehraban–Tahmasbi, "Quadratic Lower Bounds on the Approximate Stabilizer Rank", STOC 2024 / arXiv:2305.10277](https://arxiv.org/abs/2305.10277), and [Stabilizer Ranks, Barnes Wall Lattices and Magic Monotones, arXiv:2503.04101](https://arxiv.org/html/2503.04101) all target tensor powers of single-qubit magic states. None constructs or analyzes an address/multiplexer of quadratic forms. PSV explicitly state (per their §1.5) they consider no such function.
- **Gowers-norm / quadratic Fourier analysis literature**: the standard char-2 examples are single quadratic phases, or the symmetric quartic S_4 as the U^4 inverse-conjecture counterexample ([Green–Tao, arXiv:0711.3191](https://arxiv.org/pdf/0711.3191); Lovett–Meshulam–Samorodnitsky) — a different phenomenon (large norm, no correlating classical phase). The [Gowers–Wolf / Tulsiani–Wolf quadratic Goldreich–Levin line (arXiv:1105.4372)](https://arxiv.org/pdf/1105.4372) and the recent [near-optimal Quadratic Goldreich–Levin, arXiv:2505.13134](https://arxiv.org/html/2505.13134) prove decompositions *into* few quadratic phases but do not study this function or any lower bound on "functions of few quadratics". Green–Tao's Freiman/BSG finite-field note is about set structure, not this function.
- **MOD2∘AND2-type circuits**: lower-bound literature for depth-2 modular/threshold circuits centers on inner product ([AC0∘MOD2 lower bounds for Boolean Inner Product](https://www.sciencedirect.com/science/article/pii/S002200001830518X) etc.); no address-of-quadratic-forms function appears.

Relevance: the function family itself appears to be an unused example. Note it is morally a "direct sum of r independent quadratic-phase problems glued by an addressing register," which is a standard *shape* (cf. the classical address function for Fourier sparsity), so the novelty claim should rest on the model (rank_3) + the lower bound, not on the shape alone.

## Thread 4: Khalyavin–Lobanov–Tarannikov (Sanyal's footnote)

**Verdict: FOUND.**

- Source of the footnote: [Sanyal, "Fourier Sparsity and Dimension", Theory of Computing 15(11), 2019](https://theoryofcomputing.org/articles/v015a011/v015a011.pdf), footnote 1 (p. 2), verbatim: *"Recently Khalyavin, Lobanov and Tarannikov have constructed a function for which the gap between Fourier dimension and Fourier sparsity is closer by a constant factor than in the address function [9]."*
- Reference [9]: A. V. Khalyavin, M. S. Lobanov, Yu. V. Tarannikov, **"On plateaued Boolean functions with the same spectrum support"**, Sibirskie Èlektronnye Matematicheskie Izvestiya (Sib. Èlektron. Mat. Izv.) 13:1346–1368, 2016, [doi:10.17377/semi.2016.13.105](https://doi.org/10.17377/semi.2016.13.105). The SEMR server (semr.math.nsc.ru) was unreachable during this check and the paper is in Russian; based on the title, footnote, and citing literature, they construct families of **plateaued Boolean functions sharing a common (full-dimensional) Walsh spectrum support**, giving a sparsity-vs-dimension gap better than the address function's by **only a constant factor** — so it improves the constant, not the exponent, of the d=2 calibration.
- Fresh lead in the same line: [Tarannikov, "On a Boolean function without bold folding in the spectrum support and implications for greedy approaches to PDT depth", arXiv:2607.04806 (July 2026)](https://arxiv.org/pdf/2607.04806): explicit functions whose spectrum support S satisfies |(S+γ₁)∩(S+γ₂)| = O(|S|^{1/2}) for all distinct γ₁, γ₂ (improving an O(|S|^{5/6}) bound of Hatami et al.), built from spread-based affine subspace partitions ("APLPS-partitions"); consequences are for greedy parity-decision-tree strategies.

Relevance: since KLT gain only a constant factor at d=2, their construction does not by itself suggest an asymptotically better d=3 calibration; but the KLT/Tarannikov mechanism (spectral supports with controlled "folding"/affine-partition structure) is the right place to look if one wants to beat the r-vs-r² relation by more than constants. Nothing in this line touches quadratic queries.

## Thread 5: "Few quadratic phases ⇒ constant on a large quadratic variety"

**Verdict: NOT FOUND** at degree 2. Adjacent results:

- The **degree-1 analog is known**: Fourier sparsity s implies f is constant on an affine subspace of codimension O(√s) — [Tsang–Wong–Xie–Zhang, "Fourier sparsity, spectral norm, and the Log-rank conjecture", arXiv:1304.1245](https://arxiv.org/pdf/1304.1245), plus Sanyal's dimension bound above. No published quadratic analog ("constant on a common level set of few quadratics") surfaced under any search phrasing.
- [Milićević, "Approximate quadratic varieties", arXiv:2308.12881](https://arxiv.org/pdf/2308.12881): a BSG/Freiman-type structure theorem — a set with the right size/Fourier/additive-cube statistics has large intersection with an exact quadratic variety. This is the additive-combinatorial cousin of the statement sought (and a possible tool), but it is not a sparsity-of-quadratic-phases hypothesis.
- The **"quadratic uncertainty principle"** (how many terms Σ c_j(−1)^{q_j} are needed for AND): discussed in PSV §1.5 as an open problem with best known lower bound r ≥ n/2. This is the *linear-combination* (rather than arbitrary-Γ) analog of rank_3 and the state of the art there is only linear. See also [Williams, "Limits on representing Boolean functions by linear combinations of simple functions", arXiv:1802.09121](https://arxiv.org/pdf/1802.09121) for the linear-combination-of-low-degree-polynomial-phases regime.

Relevance: a "rank_3 certificate ⇒ structured on quadratic variety" lemma would apparently be new; conversely, no existing structure theorem scoops the planned lower bound.

## Thread 6: rank w.r.t. a class — PSV §1.5 and the HHL survey's d-rank

**Verdict: FOUND / CONFIRMED MATCH.**

- **HHL survey**: Hatami–Hatami–Lovett, *Higher-order Fourier Analysis and Applications*, FnT TCS 13(4), 2019, [doi:10.1561/0400000064](https://dx.doi.org/10.1561/0400000064), [PDF](https://cseweb.ucsd.edu/~slovett/files/survey-higher_order_fourier.pdf). **Definition 7.1 (Rank of a polynomial)**: for P: F^n → T and d ≥ 1, rank_d(P) is the smallest r such that there exist Q_1,…,Q_r: F^n → T of degree ≤ d−1 (nonclassical allowed, T = R/Z-valued) and Γ: T^r → T with P = Γ(Q_1,…,Q_r). **This is verbatim our rank_3 with d = 3** (quadratic, possibly nonclassical, building blocks; arbitrary Γ) — any Boolean/T-valued F on F_2^n is a polynomial, so the definition applies to arbitrary functions. Recommend citing rather than redefining, and citing instead of reproving:
  - **Lemma 7.2**: restriction of a degree-d, rank ≥ r polynomial (r > p+1) to a hyperplane has degree d and rank ≥ r − p (over F_2: rank drops by ≤ 2 per restriction; iterate for codim-k subspaces). This is the subspace-restriction behavior of rank_3.
  - **Theorem 7.10** (Green–Tao; Kaufman–Lovett): rank > r(F,d,ε) ⇒ |bias| < ε; the survey notes the proof extends to nonclassical polynomials without modification.
  - **Theorem 7.14** (Tao–Ziegler, their Thm 1.20): ‖e(P)‖_{U^d} ≥ ε ⇒ rank_d(P) ≤ r(F,d,ε) — large U^d norm implies low d-rank.
  - **Claim 7.16**: rank_d(P) ≤ r ⇒ ‖e(P)‖_{U^d} ≥ ε(F,d,r) — the converse direction (low rank ⇒ non-negligible uniformity norm), directly useful as a lower-bound tool: exhibiting ‖F‖_{U^3} = o(1) certifies rank_3(F) → ∞.
  - Also Definition 7.8 (rank of a polynomial factor) and the §7.3 regularization machinery if factors of quadratics get regularized.
- **PSV §1.5** ([arXiv:2106.03214](https://arxiv.org/abs/2106.03214)): they observe their Ω(n) lower-bound technique "extends to any representation of H_n as an **arbitrary function of r stabilizer functions**, and not necessarily a linear combination of them" — i.e., they already lower-bound (by Ω(n), for a specific H_n arising from magic states) exactly the rank-w.r.t.-stabilizer-functions notion; and they connect super-linear bounds to the quadratic uncertainty principle. They do not name the notion, define it only in passing, and consider no tunable function family like the quadratic address function.

## Overall verdict

**The construction and the rank_3(F) = Θ(r) lower bound are plausibly NEW.** Specifically:

1. No decision-tree/query model with F_2-quadratic queries exists in the literature (Threads 1–2); the d=2 shadow of the problem (Fourier dimension vs sparsity, non-adaptive parity queries) is well studied (Sanyal ToC 2019, KLT 2016, Tarannikov 2026) and its d=3 lift is untouched — a good framing to cite.
2. The function family (−1)^{q_x(y)} does not appear in the stabilizer-rank, Gowers-norm, or circuit-complexity literature searched (Thread 3).
3. No "few quadratic phases ⇒ quadratic-variety structure" theorem exists to derive the bound from (Thread 5).

**Flags (near-misses to cite and position against, none scooping):**

- **PSV §1.5 is the closest prior statement**: an Ω(n) lower bound on "arbitrary function of r stabilizer functions" for a specific hard function. Since stabilizer functions strictly contain quadratic phases on subspaces, the paper must clearly delineate what is new relative to PSV: (a) a *tunable* family with matching upper bound Θ(r) vs r² phases (a sparsity-vs-rank separation, not just a lower bound), and/or (b) quadratics vs stabilizer functions, adaptivity, nonclassicality handling.
- **rank_3 must be presented as HHL Definition 7.1 with d = 3** (it coincides exactly); Lemma 7.2, Theorems 7.10/7.14, Claim 7.16 should be cited, not reproven.
- **KLT 2016 improves the d=2 address-function calibration only by a constant factor**, so it neither scoops nor immediately improves a d=3 construction; but Tarannikov's active 2026 follow-up ([arXiv:2607.04806](https://arxiv.org/pdf/2607.04806)) shows this group is working adjacent territory (spectral support structure vs PDT depth) — worth monitoring, though it contains no quadratic-query content.
- The KLT paper itself could not be read (SEMR server down, paper in Russian); the description above relies on Sanyal's footnote and citing works. If the constant-factor mechanism matters for the write-up, obtain the paper (Math-Net.ru mirror or via Tarannikov's page) before final claims about their construction.
