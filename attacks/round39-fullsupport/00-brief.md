# Round 39: full-support rank of Dicke states beyond quadratic

Date 2026-10-31, branch `oganesson`. Farrokh asked: can we prove a cubic lower bound for the full-support stabilizer rank of $D^n_3$, or $n^{2+\epsilon}$ or better for some fixed $k\ge3$?

Notation: $\mathrm{fs}(f)$ is the least $s$ with $f=\sum_{j\le s}c_j\phi_j$, each $\phi_j=i^{a_j}$ a full-support Clifford phase on $\mathbb F_2^n$. Put $Q(n)=\mathrm{fs}(|0^n\rangle)$. $\Lambda_k$ is the weight-$k$ layer.

## What is known

Read the Statements of S2303, S2385, S3421, S3444, S4283, S4260, S4391, S4394, S2107, S1485, S1481, S1482.

$\frac{n^2}{32\log_2(2n)}\le Q(n)\le2^{\lceil n/2\rceil}$, and $\mathrm{fs}(D^n_k)\ge\Omega_k(n^2/\log n)$ for every $k$.

## Facts already established. Do not re-derive them

1. **The quadratic bound does not depend on $k$.** Pinning $k$ coordinates to 1 gives $Q(n-k)\le\mathrm{fs}(D^n_k)$. Translating a decomposition of $\delta_0$ to each layer point gives $\mathrm{fs}(D^n_k)\le\binom nkQ(n)$. So a bound $\mathrm{fs}(D^n_k)\ge n^{2+\epsilon}$ needs either a better bound on $Q$, or a real direct-sum gain from having $\binom nk$ peaks.
2. **Uncertainty cap.** Any argument that only uses peak-to-average, density, stable rank, fidelity or a Gowers-norm correlation extracts at most $n$ bits, and with $\log_2\mathcal B(s)\approx\sqrt s$ it stops at $n^2/\log n$. Improving this needs $\log_2\mathcal B(s)\le s^{1/2-\epsilon}$, or a mechanism that is not uncertainty.
3. **Extension form.** Let $W$ be the group of quadratic phases mod scalars and $\nu:\mathbb F_2^n\to\widehat W$ the Veronese map. Then $\mathrm{fs}(f)$ is the least Fourier sparsity of a function on $\widehat W$ restricting to $f$ on $\nu(\mathbb F_2^n)$. Equivalently, $f=F'(Q_1(x),\dots,Q_r(x))$ with $F'$ being $s$-Fourier-sparse on $\mathbb F_2^r$, $r\le s$.
4. **Gram form.** For phases normalised at $0$ with Gram matrix $G$, $\delta_0\in\mathrm{span}$ iff $\mathbf 1^TG^{-1}\mathbf 1=2^n$. So $\lambda_{\min}(G)\le s2^{-n}$. $\lambda_{\min}$ is a restriction constant for $s$-sparse spectra on the Veronese set.
5. **Harmless clusters.** Sunflowers (pairwise overlap $\eta$, many petals) have $\lambda_{\min}\ge1-\eta$, although their merged code is huge. Only additive structure (cubes in the spectrum, as in the tower) seems to make $G$ ill-conditioned, and the tower has $\lambda_{\min}=1/s$. The Sinha-Lovitz recursion overpays for sunflowers.
6. **Depth.** $\deg_{\mathbb F_2}t\le$ depth for full-support decompositions (S1481). If S2107 held, $\mathrm{fs}(f)\ge2^{\deg(f)/2}$, so $Q(n)=2^{n/2}$ up to rounding.
7. **Warning on the goal.** $\mathrm{fs}(D^n_k)$ in the computational basis does not bound $\chi(D^n_k)$. By S4260 the quantity tied to $\chi$ is $\min_B\mathrm{fs}(H^{\otimes n}D_BD^n_k)$, a degree-$k$ polynomial in $\pm1$ variables, and there the uncertainty method extracts only $k\log_2n$ bits.

## Rules

**Bash is forbidden and is blocked outright.** Use Read, several calls in one message, and Glob and Grep. Use Write and Edit for your own files only. Never touch `ledger/`. Do not open `attacks/dicke-program/` or `writeup/dicke-proxy/`. Skeleton file first, every write at most 80 lines, append in small pieces.

Search `ledger/INDEX.md` and `ledger/cards/` first, and cite only cards with status `proved` or `refereed`, with the exact clause. Never cite a refuted or deprecated card.

Pure mathematics by hand. Test each new statement on a small example, and check $k=1$, $k=2$, $s=1,2$, zero targets and any constant.

An honest failure is a good result. Say exactly where a method breaks, and give the explicit configuration on which each step is tight. A proof with a gap is worse than none: an independent referee reads every claim. Do not write "clearly" or "similarly" over a step you have not checked.

Also state partial results if they are real: a bound for a natural subclass, a two-parameter trade-off, a conditional theorem with a precise hypothesis, or a barrier theorem. Do not inflate them.

## Output

All in `attacks/round39-fullsupport/`, where Lnn is your line:

- `Lnn-report.md`, at most 120 lines: what you tried, what you proved, what failed and why, and the single most promising next step.
- `Lnn-note.md`: every proof in full, under headings. A reader must be able to check it without your report.
- `cards-Lnn/`: new cards, one file each, `S0000-slug.md` with the real id from your block, following `ledger/TEMPLATE.md`, `status: proved`, `date: 2026-10-31`, `round: attacks/round39-fullsupport`, `proofs` pointing at your note, exact `uses`.

Your final message: what you proved, what failed, and the next step.

## Corrections after the round

Fact 5 is false: S4461 gives $\lambda_{\min}\le2^{-(s-1)}$ on a Sidon spectrum with peak exactly $s$. Fact 6 is false as stated: S2107 bounds $L_V/L_S(V)$ and says nothing about $\delta_0$, and S4473 gives the correct hypothesis. In Fact 1 the upper bound is much better: $\mathrm{fs}(D^n_k)\le2^{\lceil n/2\rceil}$ up to a factor $\frac32$, by S4481.
