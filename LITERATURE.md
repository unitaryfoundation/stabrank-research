# Super-quadratic lower bounds on the stabilizer rank of $|T\rangle^{\otimes n}$: where things stand (5 Sept 2026)

Detailed per-paper notes live in `literature/`:
- `01-stabilizer-rank-lower-bounds.md` — every lower-bound paper with exact theorem statements and stated barriers.
- `02-analytic-rank-and-hofa.md` — analytic/partition rank, inverse theorems over $\mathbb{F}_2$, and the explicit bridges to stabilizer rank.
- `03-upper-bounds-barriers-analogs.md` — upper bounds, small-n data, complexity consequences, monotones, analogous rank problems.
- `sources/txt/` — text extractions of ~27 primary papers (by arXiv id); `sources/pdf/` — the PDFs.
- `scripts/check_tstate_cubic.py` — numerical sanity checks for the derivative/bias facts in §3 below (`uv run python scripts/check_tstate_cubic.py`).

Naming: $|T\rangle$ below is the edge/H-type state $(|0\rangle + e^{i\pi/4}|1\rangle)/\sqrt{2}$, called $|H\rangle$ by PSV and BSS. $\chi$ = exact rank, $\chi_\delta$ = $\ell_2$-approximate rank.

## 1. Scoreboard

| Quantity | Best lower bound | Who | Best upper bound |
|---|---|---|---|
| $\chi(T^{\otimes n})$ exact | $\tilde{\Omega}(n^2)$ (via $\chi \ge \chi_\delta$) | Mehraban–Tahmasbi, STOC'24, arXiv:2305.10277 | $2^{0.3963 n}$ (Qassim–Pashayan–Gosset 2021) |
| $\chi_\delta(T^{\otimes n})$, constant $\delta < 1$ | $\Omega((1-\delta^2)^2 n^2/\mathrm{polylog}\, n)$ | Mehraban–Tahmasbi | $O(2^{0.228n}/\delta^2)$ (Bravyi–Gosset 2016) |
| $\chi(\psi)$ for $\psi$ with fidelity $\ge c^n$ to $T^{\otimes n}$, $c > \cos^2(\pi/8)$ | $\Omega(n/\log n)$ | Kalra–Sinha, Quantum 2026, arXiv:2503.04101 | — |
| Full-space quadratic-phase sparsity of "$\lvert x\rvert \equiv 0 \pmod 8$" | $\tilde{\Omega}(n^2)$ approximate; $n/2$-type exact | MT Thm 1.4; Williams CCC'18 | — |
| Small $n$ (exact) | $\chi(T^{\otimes m}) = 2,2,3,4$ for $m=1..4$; $\le 6, \le 6, \le 12, \le 12$ for $m=5..8$ | QPG; Labib–Russo 2026 ($m=4$ computer-certified) | — |

Three independent linear proofs exist (Peleg–Shpilka–Volk; Labib; Lovitz–Steffan), one quadratic proof (Mehraban–Tahmasbi). **No paper proves anything super-quadratic, and no paper explicitly connects stabilizer rank to analytic or partition rank** (searched arXiv full text, Semantic Scholar forward citations of PSV/Labib/LS/MT/KS). Your 2022 $d$-rank / frank framework is still the only place the two languages meet.

## 2. Why each technique stalls (in the authors' words)

- **PSV (linear):** "our techniques … extend to any representation of $H_n$ as an arbitrary function of $r$ stabilizer functions." $n$ linear functions already determine the state, so any linearity-blind argument caps at $n$.
- **Labib (linear):** capped by the affine-subspace pigeonhole (PSV Claim 5.1); $\operatorname{rank}_3(P) \le n$ so Lemma 3.13 ($\operatorname{frank} \ge \operatorname{rank}$) can never exceed $n$. **Problem 6.1** — is $\operatorname{frank}_d(e(P)) \ge \omega(\operatorname{rank}_d(P))$? — is still open and is the sharpest technical question in this direction.
- **Lovitz–Steffan (linear):** T-count-$n$ states have exponentially increasing amplitude sequences of length only $O(n)$.
- **Mehraban–Tahmasbi (quadratic):** rank of a Haar state ($2^n/n^2$) divided by T-count of synthesis ($2^{n/2}$). Both ends are tight; the T-count side is now unconditionally optimal (Gosset–Kothari–Wu arXiv:2411.04790). $t$-designs provably can't substitute. Lemma A.5: approximate $\tilde{\Omega}(n^2)$ cannot lift to super-quadratic exact. Their own exits: Conjecture 1.13 (rank-$r$ states have some stabilizer overlap $\ge 1/\mathrm{poly}(r)$; provable only $1/4^r$), or super-multiplicativity of $\chi_\delta$ on Haar $\otimes$ Haar at $\delta = 2^{-\mathrm{poly}(n)}$.
- **Monotone / fidelity route (linear):** every $\otimes$-additive monotone is $\Theta(n)$ on $T^{\otimes n}$, and every known relation "monotone $\le f(\chi)$" has $f$ at least linear (coefficients can be $2^{\Theta(\chi)}$). MT's follow-up arXiv:2410.24202 proves $\chi \le k \Rightarrow F \ge \delta_k$ only existentially and conjectures the *lower bound* $\delta_k \ge 2^{-k}/C$ (an improvement over the provable $4^{-k}$; it is not a claim that $2^{-k}$ is tight). Whether $\delta_k$ is $1/\mathrm{poly}(k)$ (MT Conj 1.13, giving exponential rank bounds) or $2^{-\Theta(k)}$ (capping this route at $\Omega(n)$) is open; all known examples ($|T\rangle^{\otimes m}$, Haar states) have $F \ge 1/\mathrm{poly}(\chi)$. Exception: Kalra–Sinha's approximate Barnes–Wall norm satisfies $N_{\delta+\delta_0} \le 2\chi_\delta/\delta_0^2$, the right direction for exponential bounds; a lower bound on $N_\delta(T^{\otimes n})$ is open (their Problem 56).
- **Bounded coefficients are trivial** (PSV §1.4): $|\langle\varphi|T^{\otimes n}\rangle| \le 0.854^{n}$ for every stabilizer $\varphi$, so poly-bounded coefficients force $2^{\Omega(n)}$ terms. The whole problem is cancellation among exponentially large coefficients, i.e. ill-conditioned Gram matrices of stabilizer states. Kalra–Sinha's Minkowski argument ($\|c\|_1 \le \sqrt{e}\,(2k)^{(2k+1)/2}$) is the only quantitative handle and gives $\Omega(n/\log n)$.

## 3. The analytic-rank picture for the T-state cubic (derived here; numerically checked)

- $P(x) = |x|/8 \bmod 1$ is a nonclassical cubic of depth 2. Its third derivative is **$d^3P(h_1,h_2,h_3) = \sum_i h_{1i}h_{2i}h_{3i} \bmod 2$, the diagonal trilinear form**. So $\mathrm{AR}(d^3P) = n\cdot\log_2(4/3) \approx 0.415n$, $\mathrm{PR} = \mathrm{SR} = \text{tensor rank} = n$, $\|e(P)\|_{U^3}^8 = (3/4)^n$. TZ-rank: $\Omega(n) \le \operatorname{rank}_3(P) \le \lceil n/3 \rceil$.
- Lucas: $e(|x|/8) = \omega^{e_1} i^{e_2} (-1)^{e_4}$. The classical $\pm 1$ factor is $(-1)^{S_4}$, degree 4 — exactly the Green–Tao / Lovett–Meshulam–Samorodnitsky $U^4$ counterexample, whose nonclassical rank is 1 *because* of $P$. $e_3 = e_1 e_2 \bmod 2$ has classical rank $\le 2$. **The symmetric cubic is the wrong high-rank object; the diagonal tensor is the right one.**
- Every rank-type invariant of $P$ is $\Theta(n)$. The 2024–26 PR-vs-AR theorems (Moshkovitz–Zhu quasi-linear arXiv:2211.05780; Lampert $\mathrm{SR} \le 5\cdot\mathrm{AR}$ for trilinear over all fields arXiv:2404.19704; **Moshkovitz–Zhu Mar 2026 arXiv:2603.11038, $\mathrm{SR} \le (3+2/(q-1))\cdot\mathrm{AR}$, i.e. $\mathrm{SR} \le 5\cdot\mathrm{AR}$ over $\mathbb{F}_2$**; Chen–Ye field-extension stability arXiv:2409.04034) convert bias into structure with *linear* loss. For the diagonal tensor they certify what is already exact. They cannot by themselves beat $n$; the value they might add is as a *tool inside* a sparsity argument (see §4).
- Inverse theorems: over $\mathbb{F}_2$ classical polynomials suffice for $U^k$ iff $k \le 3$ (Berger–Sah–Sawhney–Tidor arXiv:2107.07495); $U^4$–$U^6$ over $\mathbb{F}_2$ with nonclassical polynomials have quantitative versions (Milićević arXiv:2109.13108, arXiv:2207.01591). Polynomial-bound inverse theorems for polynomial phases exist only in high characteristic (Milo–Moshkovitz arXiv:2603.16836; Milićević–Ranđelović arXiv:2512.17633). **Nothing polynomial is known for nonclassical cubics over $\mathbb{F}_2$.**

## 4. Candidate routes to super-quadratic (synthesis)

1. **Sparsity $\gg$ rank (Problem 6.1).** The only known super-linear "sparsity $\ge \operatorname{rank}^{1+\varepsilon}$" phenomenon is Sanyal's $\operatorname{frank}_2 \ge \tilde{\Omega}(\operatorname{rank}_2^2)$ for degree 2 (Chang's lemma + granularity of Fourier coefficients). A degree-3 analogue $\operatorname{frank}_3(e(P)) \ge \tilde{\Omega}(\operatorname{rank}_3(P)^2)$ would give $\tilde{\Omega}(n^2)$ for full-space stabilizer decompositions, and anything with exponent $> 2$ would be the first super-quadratic bound in any model. The missing ingredient is granularity/coefficient control; Kalra–Sinha's Barnes–Wall lattice (stabilizer decompositions live in a $\mathbb{Z}[i]$-lattice) is a natural source. The new linear PR–AR theorems over $\mathbb{F}_2$ are exactly the kind of "bias $\Rightarrow$ structure with no loss" step such an argument would need.
2. **Handle affine subspaces without pigeonhole.** Any Labib/PSV-style bound above $n/2$ must replace Claim 5.1. Affine-invariant rank notions or Moshkovitz–Zhu's local rank are candidates.
3. **Super-multiplicativity for generic states** (MT's route (ii)): $\chi_\delta(\psi\otimes\varphi) > (\chi_\delta(\psi)\chi_\delta(\varphi))^{1/2+c}$ for Haar halves at $\delta = 2^{-\mathrm{poly}(n)}$. No known obstruction; dodges the "$T^{\otimes n}$ is a rare compressible state" issue.
4. **Robust rank of product states** (Kalra–Sinha Problem 58 / LS): a product state with $\chi_{2^{-O(n)}} = 2^{\Omega(n)}$ already makes $\chi(T^{\otimes n})$ super-polynomial, since product states cost $O(n\,\mathrm{polylog}\, n)$ T gates. Fidelity amplification (KS Thm 8) shows polynomially small $\delta$ suffices for super-polynomial approximate bounds.
5. **Barnes–Wall norm:** $N_\delta(T^{\otimes n}) = 2^{\Omega(n)}$ would be an exponential rank bound outright.
6. **Coherent-rank template** (Cottier–Chabaud arXiv:2604.00766, Apr 2026: $\kappa(|1\rangle^{\otimes n}) = n^{\Omega(\log n)}$ via multilinear formulas + Raz): a linear map from decompositions into a model with a known super-polynomial lower bound. For stabilizers the natural model is "sums of $r$ quadratic exponential sums over $\mathbb{F}_2$", where the stabilizer problem *is* the missing lower bound. Non-linear flattenings (EGOW open direction) are what one would need.

## 5. Recent items to read first
- Mehraban–Tahmasbi arXiv:2305.10277 (esp. §1.5 open problems, Table 1, Lemma A.5, Conj 1.13).
- Kalra–Sinha arXiv:2503.04101 (Thms 1, 2, 7, 8; Problems 55–59).
- Moshkovitz–Zhu arXiv:2603.11038 (Mar 2026; $\mathrm{SR} \le 5\cdot\mathrm{AR}$ over $\mathbb{F}_2$, §7 conjectures).
- Gosset–Kothari–Wu arXiv:2411.04790 (makes the MT quadratic barrier unconditional).
- Arunachalam–Dutt arXiv:2408.06289, arXiv:2510.05890; Bao–Briët–Castro-Silva–van Dordrecht–Helsen arXiv:2605.26983 (quantum Gowers norms / inverse theorems).
- Cottier–Chabaud arXiv:2604.00766 (analogous problem where super-polynomial *was* achieved).

## 6. Flags
- MT's "for $\delta = 0$ our result holds for any magic state" is quoted, proof not located. Bravyi–Gosset's $\delta$ is fidelity-based. $\chi(T^{\otimes 3}) = 3$ lower-bound source not located. All §3 computations are ours (small-n numerics only). The "[Wil18]" cited by PSV/MT is Williams CCC 2018 arXiv:1802.09121, not the SOSA counting paper.

## 7. Follow-up (5 Sept 2026): "rank $\ge (\text{analytic rank})^2$" — does such a statement exist?

Prompted by a conversation with Jop Briët. Checked: Briët's arXiv author page and homepage (2024–26: Clifford testing arXiv:2510.07164, noncommutative uniformity norms arXiv:2605.26983, algorithmic PFR arXiv:2604.04547, quadratic Goldreich–Levin arXiv:2505.13134, discreteness of asymptotic ranks arXiv:2306.01718 — none contain a rank-vs-analytic-rank-squared statement); full texts of Lovett arXiv:1806.09179, Cohen–Moshkovitz arXiv:2102.04657, Lampert arXiv:2404.19704, Moshkovitz–Zhu arXiv:2211.05780 and arXiv:2603.11038, Kopparty–Moshkovitz–Zuiddam arXiv:2002.09472, Bhrushundi–Harsha–Hatami–Kopparty–Kumar arXiv:1804.09124, Mehraban–Tahmasbi Table 1. **No theorem of the form "X-rank of a $k$-tensor $\ge (\text{analytic rank})^2$" was found.**

Statements that are in the literature and involve a square or are otherwise nearby:
- **Sanyal, ToC 2019** (degree 1, Boolean $f$): Fourier dimension $r(f) \le O(\sqrt{k(f)}\,\log k(f))$, i.e. sparsity $k \ge \tilde{\Omega}(r^2)$. Refined by **Chakraborty–Mande–Mittal–Molli–Paraashar–Sanyal, FSTTCS 2021, arXiv:2012.02335, Thm 1.3:** $\delta(f) = \Omega(r(f)^2/(k(f)\log^2 k(f)))$, equivalently $r = O(\sqrt{k\delta}\,\log k)$; tight. The address function shows quadratic is the truth. This is the only known "sparsity $\ge \operatorname{rank}^2$" phenomenon; Labib Problem 6.1 asks for the degree-$\ge 3$ analogue.
- **Lovett Thm 1.5/1.7; KMZ eq.; BHHKK Thm 2:** AR subadditive; $Q(T) \le \mathrm{AR}(T)/\mathrm{AR}(I_1) \le R(T)$; a rank-$t$ $d$-tensor over $\mathbb{F}_2$ has bias $\ge (1-2^{1-d})^t$. All *linear* in AR (for 3-tensors over $\mathbb{F}_2$: $R(T) \ge \mathrm{AR}(T)/\log_2(4/3) \approx 2.41\cdot\mathrm{AR}$).
- **Cohen–Moshkovitz 2021 §6:** over $\mathbb{F}_2$ the best bound was $\mathrm{SR} \le O(\mathrm{AR}^4)$ (4th power, wrong direction for us); now $\mathrm{SR} \le 5\cdot\mathrm{AR}$ (Lampert; MZ 2026).
- **Labib Lemma 3.13 / Prop 3.10:** $\operatorname{frank}_d \ge \operatorname{rank}_d \ge \Omega(\operatorname{arank}_d)$ — linear.
- **MT Table 1:** $\chi$ vs $\|\cdot\|_{U^3}$ is marked "open question".
- **For the magic state specifically:** $\mathrm{AR}(d^3(|x|/8)) \approx 0.415n$, so Mehraban–Tahmasbi's $\tilde{\Omega}(n^2)$ can be *read* as "$\chi_\delta(T^{\otimes n}) \ge \tilde{\Omega}(\mathrm{AR}^2)$" for this one state, but no general theorem of that shape is known.

What a general statement would say, and where it would be new: for a $k$-tensor $T$ over $\mathbb{F}_2$ let $|T\rangle = 2^{-kn/2}\sum_x (-1)^{T(x)}|x\rangle$ (for the diagonal 3-tensor this is $|\mathrm{CCZ}\rangle^{\otimes n}$). The full-space version "$\operatorname{frank}_3(e(P)) \ge \tilde{\Omega}(\operatorname{arank}_3(P)^2)$" is the quantitative form of Problem 6.1.

**Correction (5 Sept 2026).** An earlier draft claimed that "$\chi(|T\rangle) \ge c\cdot\mathrm{AR}(T)^2$" would give a *new* exact $\Omega(n^2)$ bound for $|\mathrm{CCZ}\rangle^{\otimes n}$. That is wrong: exact $\tilde{\Omega}(n^2)$ for $\chi(|\mathrm{CCZ}\rangle^{\otimes n})$ already follows from Mehraban–Tahmasbi plus catalysis. Gidney–Fowler (Quantum 3, 135 (2019), arXiv:1812.01238) give an exact Clifford + measurement conversion $|\mathrm{CCZ}\rangle\otimes|T\rangle \to |T\rangle^{\otimes 2}\otimes|T\rangle$ with the $|T\rangle$ catalyst returned. Clifford gates and postselected Pauli measurements do not increase stabilizer rank (adaptive corrections are handled by fixing the outcome branch), so
$$\chi(|T\rangle^{\otimes(2n+1)}) \le \chi(|\mathrm{CCZ}\rangle^{\otimes n}\otimes|T\rangle) \le 2\,\chi(|\mathrm{CCZ}\rangle^{\otimes n}),$$
and $\chi_\delta(|T\rangle^{\otimes m}) = \tilde{\Omega}(m^2)$ for every $\delta<1$ (hence for exact rank) gives $\chi(|\mathrm{CCZ}\rangle^{\otimes n}) = \tilde{\Omega}(n^2)$. The same holds for diagonal $k$-tensors, since $|C^{k-1}Z\rangle$ has constant T-count. So on diagonal tensors an "$\mathrm{AR}^2$" statement would only remove polylog factors.

Where it *would* be new: off the diagonal. A generic 3-tensor on $(\mathbb{F}_2^n)^3$ has $\mathrm{AR}(T)\approx n$ but tensor rank $\approx n^2$, so its phase state has T-count $\Theta(n^2)$ and the T-count/MT route gives nothing useful; the best known exact bound for such phase states is linear (Labib-type), and $\mathrm{AR}^2$ would give $\Omega(n^2)$.

Action: ask Jop for the exact reference/statement.

## 8. Round-6 novelty audit (12 Sept 2026) — explicit constants, the generic stabilizer rank, and extent vs rank

Added by route R13 (`attacks/round6/13-literature-check.md`), which contains the full audit.

**Explicit constants in the three linear lower bounds for $\chi(|T\rangle^{\otimes n})$.**
- PSV arXiv:2106.03214, Lemma 3.1: the hypothesis is "$r \le n/100$", so the theorem proved is $\chi(|H\rangle^{\otimes n}) > n/100$.
- Labib arXiv:2107.10551, proof of Thm 1.1: needs $n - 2r \ge 0.99n$, i.e. $r \le n/200$; constant not stated explicitly.
- Lovitz–Steffan arXiv:2110.07781, Cor. 3.3: $\chi(T^{\otimes n}) \ge (n+1)/(4\log_2(n+1))$ — **sub-linear**.
- Mehraban–Tahmasbi arXiv:2305.10277, **Thm 3.1**: $\chi_\delta(|T\rangle^{\otimes m}) = \Omega((1-\delta^2)^2m^2/\mathrm{poly}\log m)$ for every $0<\delta<1$; with $\chi \ge \chi_\delta$ this is the **best known exact** bound, $\tilde\Omega(n^2)$. No explicit constant.
- **Small $n$:** QPG arXiv:2106.07740 **Table 1**, $m=2,\dots,8$: $\chi(T^{\otimes m}) = 2, 3, \le 4, \le 6, \le 6, \le 12, \le 12$. So $\chi(T^{\otimes 5}) \le 4$ is **not** in the literature.

**Generic stabilizer rank $\chi_n$ = our $S(m)$ (Lovitz–Steffan arXiv:2110.07781, §1.3 and §5).** $\chi_n := \max_{\psi \in S(\mathbb{C}^2)} \chi(\psi^{\otimes n})$.
- **Fact 5.1:** all but finitely many $[\psi] \in \mathbb{P}^1$ maximize $\chi(\psi^{\otimes n})$ (proof: $\nu_n(\mathbb{P}^1)$ is irreducible, $\Sigma_r(\widehat{\mathrm{Stab}}_n)$ is a finite union of linear spaces).
- **Prop. 5.2:** $\chi_n = O(2^{n/2})$, improving QPG's $O((n+1)2^{n/2})$; proved from QPG **Theorem 2** ("For every angle $\theta$ we have $\chi(R_\theta^{\otimes m}) = O(2^{m/2})$", explicit $\chi(R_\theta^{\otimes(24t+6)}) \le 2^{12t+4}$).
- **Prop. 5.3:** a *single* set of $\chi_n$ stabilizer states spans $S^n(\mathbb{C}^2)$ — hence $\chi(D^n_k) \le \chi_n = O(2^{n/2})$ for **every** Dicke state. Consequences stated there: $\chi_n \ge n+1$; $\chi_n \ge \chi(T^{\otimes n})$; a generic product state $\psi_1\otimes\cdots\otimes\psi_n$ has $\chi = 2^n$.
- **Props. 5.4–5.6:** $\chi^{\mathbb{R}}_n \le 2\chi_n$; $\chi_n \le r(n+1)$ if $n+1$ pairwise non-collinear $\psi_i$ have $\chi(\psi_i^{\otimes n}) \le r$; a quantitative bound on the (finite) number of sub-generic states.
- No paper computes any value of $\chi_n$.

**Sub-multiplicativity.** Bravyi–Smith–Smolin arXiv:1506.01396 (PRX 6, 021043), p. 3: "one can easily check that $\chi(H^{\otimes 2}) = 2$. More generally ... $\chi_{n+m} \le \chi_n\chi_m$ ... In particular, $\chi_n \le (\chi_2)^{n/2} = 2^{n/2}$" — the earliest statement, and already *strict* ($2 < 4$). Lovitz–Steffan §4: "for any single-qubit state $\psi \propto e_0+\alpha e_1$ ... $\psi^{\otimes 2}$ ... has stabilizer rank at most 3". The multiplicativity question is raised in Qassim's thesis (*Classical simulations of quantum systems using stabilizer decompositions*, U. Waterloo 2021) §2.1.3 and §4.4, and settled by **LS Theorem 4.1**: $\psi_\alpha = (e_{00}+\alpha(e_{01}+e_{10}))/\sqrt{1+2|\alpha|^2}$ has $\chi(\psi_\alpha)=2$, $\chi(\psi_\alpha^{\otimes2})=4$ for all $\alpha$ transcendental over $\mathbb{Q}$ — the first multiplicative examples. Its proof is the $\mathbb{Q}(i)$-rationality argument (ancestor: BSS App. C, "any stabilizer state has $C=O(1)$ distinct amplitudes").

**Extent vs rank.** BBCCGH arXiv:1808.00128: Def. 3 ($\xi = \min\|c\|_1^2$); Eq. (3) $\chi_\delta \le 1+\xi/\delta^2$; **Prop. 1** ($\xi$ multiplicative for factors of $\le 3$ qubits); **Prop. 2** ($\xi(\psi)=F(\psi)^{-1}$ for Clifford magic states) with Eq. (32) $F(T)=\cos^2(\pi/8)$, so $\xi(|T\rangle)=\sec^2(\pi/8)$ and $\xi(|T\rangle^{\otimes n}) = 2^{0.2284n}$; **Theorem 4** $\xi(\psi)=\max_\omega |\langle\psi|\omega\rangle|^2/F(\omega)$ and **Eq. (127)** $\xi(\psi) \ge 1/F(\psi)$. Mehraban–Tahmasbi **Table 1** lists the $\xi \leftrightarrow \chi$ relation as "**Open question**" in *both* directions. Hence $\xi \le \chi$ is nowhere asserted, and any state with $\chi = r$, $F < 1/r$ refutes it (ours: $\chi=2$, $F=5/12$, $\xi=12/5$, LP-verified). Heimendahl–Montealegre-Mora–Vallentin–Gross arXiv:2007.04363 (Quantum 5, 400): **stabilizer extent is not multiplicative** in general.

**Folklore facts that need citing.**
- "Clifford gates and postselected Pauli measurements do not increase $\chi$": BSS arXiv:1506.01396, **Appendix C** (verbatim: "Since the latter do not increase stabilizer rank"). This subsumes "$\chi((\langle\lambda|\otimes I)\psi) \le \chi(\psi)$ for stabilizer $|\lambda\rangle$".
- Qubit stabilizer states form a complex projective **3-design** (hence a 2-design): Kueng–Gross arXiv:1510.02767; Clifford group is a unitary 3-design: Webb arXiv:1510.02769, Zhu arXiv:1510.02619.

**2025–26 sweep (arXiv API, all fields `"stabilizer rank"`, 48 hits; and `Dicke` ∩ stabilizer decomposition).** Nothing new bears on $\chi(W_n)$ or $\chi(D^n_k)$. Checked: arXiv:2605.29944 (*Quadratic Sums-of-Powers for FPT Quantum-Circuit Simulation*), arXiv:2603.06377 (*Unifying Graph Measures and Stabilizer Decompositions*), arXiv:2604.27058 (*Clifft*), arXiv:2512.23799 (logical magic-state preparation), arXiv:2609.06177 (*Quantifying Nonstabilizerness of Quantum Codes* — has "a formula for all Dicke states", but for stabilizer Rényi entropy, **not** stabilizer rank), arXiv:2608.00414 (*Sparse Quantum State Preparation with Sublinear T-Count*, $\tilde{O}(\min\{s, n^{3/4}\sqrt{s}\}+\cdots)$ — nothing competitive for $W_n$, $D^n_k$). Still to cross-check before claiming $\mathrm{sfc}(D^n_k)=O(k^2\log n)$: Bärtschi–Eidenbenz arXiv:1904.07358 and arXiv:2207.09998, arXiv:2601.10693, Gosset–Kothari–Wu arXiv:2411.04790.
