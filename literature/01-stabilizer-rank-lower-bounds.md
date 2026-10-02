# Lower bounds on the stabilizer rank of magic states — survey (as of Sept 2026)

**Conventions / a naming warning.** $\chi(\psi) = \min r$ with $|\psi\rangle = \sum_{j \le r} c_j |\varphi_j\rangle$, $\varphi_j$ stabilizer states. Two inequivalent single-qubit magic orbits exist: the *edge* orbit $\{|H\rangle = \cos(\pi/8)|0\rangle + \sin(\pi/8)|1\rangle \simeq (|0\rangle + e^{i\pi/4}|1\rangle)/\sqrt{2}\}$ and the *face* orbit (Bloch vector $(1,1,1)/\sqrt{3}$). Papers disagree on names: Bravyi–Gosset, Mehraban–Tahmasbi, Lovitz–Steffan, Labib call the edge state $|T\rangle$ (or $|A\rangle$); Peleg–Shpilka–Volk and BSS call it $|H\rangle$ and call the face state $|R\rangle$ (= Bravyi–Kitaev's $|T\rangle$); Labib–Russo use BK05 names ($|H\rangle$ = edge, $|T\rangle$ = face). Every "$|T\rangle^{\otimes n}$" bound below is for the edge orbit unless stated. Approximate rank: PSV/MT/LS use $\chi_\delta(\psi) = \min\{\chi(\varphi) : \|\psi - \varphi\|_2 \le \delta\}$; Bravyi–Gosset and Kalra–Sinha use fidelity $|\langle\psi|\varphi\rangle|^2 \ge 1-\delta$ (so $\delta_{\mathrm{fid}} \approx \delta_{\ell_2}^2$).

Theorem statements below were extracted from the arXiv PDFs unless flagged.

---

## 1. Bravyi, Smith, Smolin — "Trading classical and quantum computational resources"
arXiv:1506.01396, Phys. Rev. X 6, 021043 (2016). https://arxiv.org/abs/1506.01396

- **Definition** of stabilizer rank $\chi(\psi)$; $1 \le \chi \le 2^n$; $\chi(H) = 2$, $\chi(H^{\otimes 2}) = 2$, and (numerically) $\chi(H^{\otimes 6}) \le 7 \Rightarrow \chi(H^{\otimes n}) \le 7^{n/6} \le 2^{0.468n}$; simulation of Clifford+T with $m$ T-gates in $2^{\alpha m}\,\mathrm{poly}(n)$, $\alpha \approx 0.94$ ($= 2 \cdot 0.468$, quadratic in $\chi$).
- **Lower bound (Appendix C):** $\chi_n = \Omega(n^{1/2})$. Proof: define T-count $\tau(\varphi)$ (Clifford+T+postselected Pauli measurements); then $\chi_{\tau(\varphi)} \ge \chi(\varphi)$ since Clifford ops and postselective measurements don't increase rank. Take $\varphi_n = \bigotimes_k \big(|0\rangle + (2^{k+1}-1)|1\rangle\big)$: $\varphi_n$ has $2^n$ distinct amplitudes; a stabilizer state has $O(1)$ distinct amplitudes, so $C^{\chi(\varphi_n)} \ge 2^n \Rightarrow \chi(\varphi_n) = \Omega(n)$. Each factor has T-count $O(k)$, so $\tau(\varphi_n) = O(n^2)$, giving $\chi_{n^2} \ge \Omega(n)$.
- **Conjectures:** $\chi_n \ge 2^{\Omega(n)}$; $\chi(H^{\otimes n}) = \chi(R^{\otimes n})$ for all $n$ (true numerically $n \le 6$); magic states minimize $\chi(\varphi^{\otimes n})$ among non-stabilizer single-qubit $\varphi$. They also sketch a Gram-matrix/minimum-eigenvalue approach (later used by Kalra–Sinha).

## 2. Bravyi, Gosset — "Improved classical simulation of quantum circuits dominated by Clifford gates"
arXiv:1601.07601, PRL 116, 250501 (2016). https://arxiv.org/abs/1601.07601

- **Definition:** $\chi_t(\delta)$ = smallest $\chi$ such that $A^{\otimes t}$ is approximated by $\chi$ stabilizer states with fidelity $\ge 1-\delta$.
- **Upper bound:** $\chi_t(\delta) = O(2^{\gamma t} \delta^{-1})$, $\gamma \le -2 \log_2 \cos(\pi/8) \approx 0.228$. ($1/\delta$ in fidelity units $\approx 1/\delta_{\ell_2}^2$.) Exact: $\beta = (1/6)\log_2 7 \approx 0.47$ from BSS.
- **Technique:** random-subspace approximate decompositions; sparsification of the $|H\rangle^{\otimes t}$ decomposition and a norm-estimation subroutine.
- **Conjecture (Sec. V):** any constant-error approximate decomposition of $H^{\otimes t}$ needs $\Omega(\nu^{-2t})$ stabilizer states ($\nu = \cos(\pi/8)$, i.e. $2^{0.228t}$); based on stabilizer fidelity $\cos^{2t}(\pi/8)$.

## 3. Peleg, Shpilka, Volk — "Lower Bounds on Stabilizer Rank"
arXiv:2106.03214, Quantum 6, 652 (2022). https://arxiv.org/abs/2106.03214

- **Theorem 1.1.** $\chi(H^{\otimes n}) = \Omega(n)$, and similarly $\chi(R^{\otimes n}) = \Omega(n)$ (explicit: $\chi \ge n/100$). Same bound holds for $\chi_\delta$ with exponentially small $\delta$.
- **Theorem 1.2.** There is an absolute constant $\delta > 0$ such that $\chi_\delta(H^{\otimes n}) = \Omega(\sqrt{n} / \log n)$ ($\ell_2$ distance). First nontrivial approximate bound.
- **Technique (1.1):** stabilizer states as $i^{\ell(x)}(-1)^{q(x)} 1_A(x)$. For $r \le n/100$ find $x, y$ with all $\ell_j, q_j, 1_{A_j}$ agreeing on $x$ and $x+y$: $\Delta_y q_j = 0$ is affine-linear in $x$; averaging yields a large affine subspace $U$; Kleitman's theorem on small-diameter sets forces $|x|$ small, $|y|$ large, contradicting that $H_n$ takes distinct values on Hamming layers.
- **Technique (1.2):** from $\psi$ $\delta$-close to $H^{\otimes n}$ ($\ell_2$ mass binomial $B(n, \sin^2(\pi/8))$), build a Boolean $f$ approximating a threshold; random restriction $\to$ Majority; Razborov–Smolensky turns a rank-$r$ stabilizer combination into an $\mathbb{F}_2$-polynomial of degree $O(r \log r)$; correlation bounds against Majority give $r = \Omega(\sqrt{n}/\log n)$.
- **Complexity connection:** super-linear $\chi(H^{\otimes n})$ $\Rightarrow$ super-linear lower bound for decomposing "$|x| \equiv j \pmod 8$" into linear combinations of quadratic phases $(-1)^{q(x)}$, resolving Williams' open question for a function in P.
- **Barrier (Sec. 1.5, verbatim):** "our techniques seem incapable of proving super-linear lower bounds, as they extend to any representation of $H_n$ as an arbitrary function of $r$ stabilizer functions, and not necessarily a linear combination of them."

## 4. Labib — "Stabilizer rank and higher-order Fourier analysis"
arXiv:2107.10551, Quantum 6, 645 (2022). https://arxiv.org/abs/2107.10551

- **Theorem 1.1.** For any prime $p$ and the $n$-qudit magic state $|\psi_U\rangle^{\otimes n}$ over $\mathbb{F}_p$, $\chi(|\psi_U\rangle^{\otimes n}) \ge \Omega(n)$.
- **Key notions:** stabilizer states = nonclassical quadratic phase functions on affine subspaces ($p=2$: $Q: H \to (1/8)\mathbb{Z}/\mathbb{Z}$). **Def 3.9** $d$-rank: $\operatorname{rank}_d(P) = \min r$ s.t. $P = \Gamma(Q_1, \dots, Q_r)$ with $\deg Q_i \le d-1$. **Def 3.12** degree-$d$ Fourier rank $\operatorname{frank}_d(f)$ (number of degree-$(d-1)$ phase functions needed to write $f$ as a linear combination). **Lemma 3.13:** $\operatorname{frank}_d(e(P)) \ge \operatorname{rank}_d(P)$. **Prop 3.10** (inverse-type): $\operatorname{rank}_d(P) = r \Rightarrow \exists\, Q$ of degree $\le d-1$ with $|\langle e(P), e(Q)\rangle| \ge p^{-(1 + \lceil (d-1)/(p-1) \rceil) r}$. **Prop 4.2:** the cubic phase $P$ of the magic state has $|\langle e(P), e(Q)\rangle| \le 2^{-cn}$ for every nonclassical quadratic $Q$.
- **Technique:** magic-state amplitude is a high-rank cubic nonclassical phase; a decomposition into $r$ stabilizer states on affine subspaces is handled via PSV's Claim 3.3 (restrict to a common large affine subspace; Lemma 3.11 controls rank loss $\le pk$ under codimension $k$), then Prop 3.10 gives a contradiction unless $r = \Omega(n)$.
- **Barrier (Sec. 6, verbatim):** "it is not possible to get super-linear lower bounds on the stabilizer rank of n-qudit magic states using these techniques. This is due to the use of Claim 5.1. However, there is no obvious obstruction to get super-linear lower bounds on the number of stabilizer states … defined on the full space $\mathbb{F}_p^n$." Reason: $d$-rank $\le n$, but $\operatorname{frank}_d \le p^n$; only $\operatorname{frank}_d \ge \operatorname{rank}_d$ is known.
- **Problem 6.1.** Is $\operatorname{frank}_d(e(P)) \ge \omega(\operatorname{rank}_d(P))$ for $d \ge 2$? **Theorem 6.2** (Williams generalized via Chevalley–Warning): $\operatorname{frank}^0_d(e(\mathrm{NOR})) \ge n/(d-1)$; Sanyal shows $\operatorname{frank}^0_2 \ge (\operatorname{rank}^0_2)^2$ for $d=2$ — an analogue for $d>2$ would quadratically improve the NOR/AND bound.

## 5. Lovitz, Steffan — "New techniques for bounding stabilizer rank"
arXiv:2110.07781, Quantum 6, 692 (2022). https://arxiv.org/abs/2110.07781

- **Theorem 3.1** (refined Moulton): if $\alpha \in \mathbb{C}^q$ contains an exponentially increasing subsequence of length $p$, any subset-sum representation of $\alpha$ has length $\ge p/\log_2 p$.
- **Theorem 3.2.** If the coordinates of $\psi$ contain an exponentially increasing subsequence of length $p$, then $\chi(\psi) \ge p/(4 \log_2 p)$.
- **Corollary 3.3.** For any non-stabilizer qubit $\psi$, $\chi(\psi^{\otimes n}) = \Omega(n/\log_2 n)$; in particular $\chi(T^{\otimes n}) \ge (n+1)/(4 \log_2(n+1))$.
- **Theorem 3.4.** For any non-stabilizer qubit $\psi$ there is $\delta > 0$ such that $\chi_\delta(\psi^{\otimes n}) \ge \sqrt{n}/(2 \log_2 n)$.
- **Corollary 3.6 / Prop 3.7:** explicit product states with $\chi \ge 2^n/(4n)$ and $\chi_\delta = O(1)$; first examples with $\chi(\psi \otimes \psi) = \chi(\psi)^2$; generic stabilizer rank $\chi_n = O(2^{n/2})$ (Prop 5.2).
- **Barrier (Sec. 1.4.1):** any state of T-count $n$ has an exponentially increasing sequence of length at most $O(n)$, so subset-sum arguments stop at $\tilde{O}(n)$.

## 6. Mehraban, Tahmasbi — "Quadratic Lower Bounds on the Approximate Stabilizer Rank: A Probabilistic Approach"
arXiv:2305.10277 (v4 Mar 2024), STOC 2024. https://arxiv.org/abs/2305.10277

- **Theorem 3.1 (exact form).** For $0 < \delta < 1$: $\chi_\delta(|T\rangle^{\otimes m}) = \Omega\big( (1-\delta^2)^2 m^2 / \mathrm{polylog}(m) \big)$ ($\ell_2$ error). So every constant $\delta < 1$ works, and $\delta(m)$ with $1-\delta^2 \ge 1/\mathrm{polylog}(m)$. Remark: holds for Clifford-equivalents of $|T\rangle$; "for $\delta = 0$, our result holds for any magic state" (exact rank $\tilde{\Omega}(n^2)$ for any magic state's tensor power — current best *exact* bound too).
- **Haar-random states (Lemma 3.2).** For Haar-random $n$-qubit $|\varphi\rangle$: $\Pr[\chi_\delta(\varphi) \le M] \le 2 e^{0.54 n^2} M^{-(1-\delta^2-M/2^n)^2 2^n/(100\pi)}$. So some state has $\chi_\delta(\varphi) \ge C(1-\delta^2)^2 2^n/n^2$. $\Pr[\chi(\varphi) = 2^n] = 1$.
- **Theorem 1.2:** for any $d$ there is a state of circuit complexity $n^d\,\mathrm{polylog}(n)$ and stabilizer rank $\ge n^d$.
- **[Wil18] question resolved (Theorem 1.4).** $M(x) = 1$ iff $|x| \equiv 0 \pmod 8$; any approximate decomposition into $r$ quadratic phases with mean-square error $\le \delta$ requires $r = \tilde{\Omega}(n^2)$. First super-linear bound for a function in P.
- **Technique (3 steps):** (i) Haar concentration (Lévy + union bound over $M$-subsets of stabilizer states). (ii) Low–Kliuchnikov–Schaeffer [LKS18]: any $n$-qubit state is prepared to error $4^{-n}$ with $\tilde{O}(2^{n/2})$ T gates plus $\tilde{O}(2^{n/2})$ ancillae — "This lemma enables us to cross the linear lower-bound barrier". (iii) Lemma 3.6: $\chi_\delta(V|0\rangle) \le \chi_\delta(|T\rangle^{\otimes k})$ for $V$ Clifford + $k$ T gates, via T-gate teleportation gadgets; works only for $|T\rangle$ due to $|\langle 0|T\rangle|^2 = |\langle 1|T\rangle|^2$. Set $m \approx n 2^{n/2}$: $\tilde{\Omega}(2^n) = \tilde{\Omega}(m^2)$.
- **Barriers stated:** (a) "The main bottleneck for going beyond the quadratic lower bound is that we need at least $\tilde{\Omega}(2^{n/2})$ T states to sample with high precision from the Haar measure." (b) $t$-designs give only $e^{n^2} M^{-\Omega(t)}$ tails. (c) The three linear techniques [Lab22, PSV22, LS22] "all stop at a linear lower bound." (d) High-rank low-complexity states are exponentially rare, so "$|T\rangle^{\otimes n}$ appears as one of the rare states whose circuit complexity may be compressed and the probabilistic method may not work anymore"; "one needs to probe the structure of the stabilizer states more closely". (e) **Lemma A.5:** approximate bounds do not transfer to exact.
- **Conditional results:** $\chi(|T\rangle^{\otimes m})$ super-polynomial unless permanent $\in \mathrm{P/poly}$ (Thm 1.6); same for $\chi_\delta$ with $\delta = 2^{-\Omega(n)}$ (Cor 1.9); under average-case #P-hardness, constant-$\delta$ $\chi_\delta$ is super-polynomial unless PH collapses (Thm 1.11).
- **Open questions / Conjecture 1.13:** if $\chi(\psi) = r$ and stabilizer fidelity $F(\psi) < e^{-\Omega(n)}$, then some stabilizer $s$ has $|\langle s|T^{\otimes n}\rangle|^2 \ge 1/\mathrm{poly}(r)$ (only $1/4^r$ provable) — would give exponential bounds "building on Labib". Alternative: super-multiplicativity $\chi_\delta(\psi \otimes \varphi) > (\chi_\delta(\psi)\chi_\delta(\varphi))^{1/2+c}$ for Haar halves at $\delta = 2^{-\mathrm{poly}(n)}$. Table 1: relations $F \leftrightarrow \xi \leftrightarrow \chi \leftrightarrow \chi_\delta \leftrightarrow$ Gowers $U^3$ norm with several "open question" cells.

## 7. Mehraban, Tahmasbi — "Improved bounds for testing low stabilizer complexity states"
arXiv:2410.24202, STOC 2025. Theorem 1.3: $\chi(\varphi) \le k \Rightarrow F(\varphi) \ge \delta_k$ (existential); conjecture $\delta_k \ge 2^{-k}/C$. Precursor of Kalra–Sinha's quantitative version.

## 8. Kalra, Sinha — "Stabilizer Ranks, Barnes Wall Lattices and Magic Monotones"
arXiv:2503.04101 (v3 Jul 2026), Quantum 10, 2179 (2026). https://arxiv.org/abs/2503.04101
Builds on Kliuchnikov–Schönnenbeck arXiv:2404.17677 (minimal vectors of $\mathrm{BW}_n$ = stabilizer states up to phase; automorphism group = Clifford group).
- **Theorem 1.** $|\varphi\rangle = \sum_{j \le k} c_j |s_j\rangle$ with linearly independent stabilizer states $\Rightarrow$ $\|c\|_1 \le \sqrt{e} \cdot (2k)^{(2k+1)/2}$. (Minkowski's theorem on the $\mathbb{Z}[i]$-lattice spanned by the $s_j$ inside $\mathrm{BW}_n$.)
- **Theorem 2.** If $\varphi$ has stabilizer fidelity $F_S$ and $\chi(\psi) = k$, then $|\langle\varphi|\psi\rangle|/\sqrt{F_S} \le \sqrt{e}\,(2k)^{(2k+1)/2}$. So $|\langle\varphi|\psi\rangle|/\sqrt{F_S} = 2^{\Omega(n)} \Rightarrow k = \Omega(n/\log n)$.
- **Corollary 3.** For any $\psi$ with $F(\psi, |H\rangle^{\otimes n}) \ge c^n$, $c > \cos^2(\pi/8)$: $\chi(\psi) = \Omega(n/\log n)$ — nontrivial even at *exponentially small fidelity*, where MT gives nothing.
- **Barnes Wall norm** $N(\psi)$: Clifford-invariant, multiplicative under $\otimes$, $2^{\Omega(n)}$ for non-stabilizer powers; **Theorem 7:** $N_{\delta+\delta_0}(\varphi) \le 2\chi_\delta(\varphi)/\delta_0^2$.
- **Theorem 8 (fidelity amplification).** A rank-$k$ decomposition of $|H\rangle^{\otimes n}$ with relative error $\varepsilon$ yields rank $O(\alpha k)$ with error $\varepsilon/\alpha$. So "for proving super-polynomial lower bounds for the approximate rank … it suffices to show those for decompositions with polynomially small error"; no $\delta$-threshold phenomenon.
- **Open problems (Sec. 7):** bound $N_\delta(|H\rangle^{\otimes n})$; find $\delta(n) = 2^{-O(n)}$ with $\chi_{\delta(n)} = 2^{\Omega(n)}$ for a product state ($\Rightarrow$ super-polynomial $\chi(|H\rangle^{\otimes n})$); $\mathbb{Z}[e^{i\pi/4}]$ Barnes–Wall lattice containing $|T\rangle^{\otimes n}$.

## 9. Labib, Russo — "Stabilizer rank bounds for magic-state orbits"
arXiv:2605.28586 (27 May 2026). Qutrit upper bounds ($\chi(|S\rangle^{\otimes 2}) = 2$, $\chi(|M\rangle^{\otimes 3}) = 4$ for $S$, $H_3$, $N$); qubits $\chi(|H\rangle^{\otimes 4}) = 4$, $\chi(|T_{\mathrm{face}}\rangle^{\otimes 4}) = 3$. Lower bound Prop. 4: qutrit $\psi$ with $|a_i|/|a_j| \ge 2 \Rightarrow \chi(\psi^{\otimes m}) \ge (m+1)/(3 \log_2(m+1))$ (Lovitz–Steffan transfer); fails for the Strange state. Open: lower bounds for $|S\rangle$; MT-style approximate bounds for qutrits.

## 10. Other 2024–2026 items checked
- **Cottier, Chabaud — "Lower Bounds on Coherent State Rank"** arXiv:2604.00766 (Apr 2026): $\kappa(|1\rangle^{\otimes n}) = n^{\Omega(\log n)}$ for the $n$-mode Fock state via permanent/algebraic complexity. States that for qubits "the best known lower bounds [are] quadratic (up to logarithmic factors) for both the exact and approximate stabilizer rank"; asks whether the technique adapts.
- **Bu, Gu, Jaffe — "Quantum higher-order Fourier analysis and the Clifford hierarchy"** arXiv:2508.15908 (PNAS 2025): quantum uniformity norms; no rank bounds.
- **No paper proving a super-quadratic lower bound on $\chi$ or $\chi_\delta$ of $|T\rangle^{\otimes n}$ was found** (arXiv full text, Semantic Scholar citation lists of PSV/Labib/LS/MT/KS). Nothing connecting stabilizer rank to analytic/partition/slice rank beyond Labib's $d$-rank/frank framework and MT's Table 1. Mehraban's AMS March 2026 talk "Stabilizer complexity of quantum states and connections with frame theory" has no located arXiv paper — unverified.

## 11. Best known upper bounds
- Exact: $\chi(|H\rangle^{\otimes n}) = O(2^{\alpha n})$, $\alpha = (1/4)\log_2 3 \approx 0.3963$ (Qassim, Pashayan, Gosset, arXiv:2106.07740, Quantum 5, 606 (2021)); same for the face orbit. Generic: $O(2^{n/2})$ [LS22].
- Approximate: $\chi_t(\delta) = O(2^{0.228t}/\delta)$, fidelity error $\delta$ [BG16]; BG conjecture tight.

## 12. Open problems / barriers explicitly stated
1. **Super-linear exact bounds.** PSV: method works for arbitrary functions of $r$ stabilizer functions. Labib: affine-subspace restriction (Claim 5.1) caps at linear; full-space decompositions might allow super-linear via Problem 6.1 ($\operatorname{frank}_d \gg \operatorname{rank}_d$?). LS: exponentially increasing sequences of T-count-$n$ states have length $O(n)$. MT crossed linear only via ancilla-assisted T-count compression.
2. **Super-quadratic approximate bounds.** MT: need $\tilde{\Omega}(2^{n/2})$ T-states to synthesize Haar states; $t$-designs insufficient; $|T\rangle^{\otimes n}$ may be compressible. Routes: Conjecture 1.13; super-multiplicativity for Haar halves.
3. **Approximate $\to$ exact does not transfer** (MT Lemma A.5).
4. **Regimes of $\delta$.** KS: polynomially-small-error bounds suffice for super-polynomial approximate bounds; Problem 58.
5. **Quadratic uncertainty principle / Williams' question.** Conjectured $2^{\Omega(n)}$ for AND over quadratic phases (best: $n/2$). MT: $\tilde{\Omega}(n^2)$ for approximate decompositions of "$|x| \equiv 0 \pmod 8$". Labib: a Sanyal-type $\operatorname{frank} \ge \operatorname{rank}^2$ analogue for $d \ge 3$ would quadratically improve the NOR/AND bound.
6. **Tightness conjectures.** BSS: $\chi_n \ge 2^{\Omega(n)}$; BG: constant-error $\chi_\delta(H^{\otimes t}) = \Omega(2^{0.228t})$.
7. **Conditional hardness** (MT).
8. **Relations among measures** (MT Table 1, KS Thm 2): rank $\leftrightarrow$ Gowers $U^3$ norm, extent $\leftrightarrow$ approximate rank marked open.

**Flags.** (i) MT's "for $\delta = 0$, our result holds for any magic state" is quoted; proof not located. (ii) KS attribute $\Omega(n^2/\mathrm{polylog}\, n)$ to exact $\chi(|H\rangle^{\otimes n})$ via MT — consistent with $\chi \ge \chi_\delta$. (iii) BG's $1/\delta$ is in fidelity units. (iv) BSS's $2^{0.94n}$ is simulation runtime, not rank.
