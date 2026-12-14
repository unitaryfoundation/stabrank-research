# The planar-stability chain to S41800: referees and the projector paper

13 December 2026. Owner's request: referee the chain S47823 to S47827, read the manuscript *Exponential lower bounds on approximate stabilizer rank from planar tensor stability* (Labib and Russo, projector version of 13 December 2026), add the cards it needs, and open a pull request. No brief, so the ids are the next free block above the highest in `ledger/cards/` and above the block S47861 to S47899 reserved in pull request 229: **S47900 to S47939**, of which S47900 to S47911 are used.

Goal dependence (rule for refereeing): S47825 and S47827 are reduction cards that conclude the goal S41800, and S47824 and S47826 are in their `uses`.

## Files

- `projector-paper.tex`: the manuscript, copied unchanged from the owner's `arxiv-projector/main.tex`. It is the proof file of S47903 to S47908, S47910 and S47911. Section and label names below refer to it.
- `verify_projector.py`, `verify_projector.log`: exact checks of the constants, the phase identities, the twirl, and the two facts about $\mathbb F_{256}$ used in Section 4 of the manuscript.
- `NN-referee-<card>.md` (folded into `referees.md`): referee reports, each written by a fresh-context referee who saw neither these notes nor the other reports. Reports 01 and 02 are on the existing chain (S47824, S47825, S47827), 03 and 04 on S47902 to S47906, 05 and 06 on S47907, S47908, S47910, S47911 and the second proof of S47826. All 26 verdicts are Correct.
- `scratch-A1`, `scratch-A2`, `scratch-C1`, `scratch-C2`, `scratch-D1`, `scratch-D2`: the pure-Python scripts the six referees wrote and cite in their reports (A1 and A2 wrote reports 01 and 02, C1 and C2 reports 03 and 04, D1 and D2 reports 05 and 06).
- This file: the map from cards to the manuscript, the statement-level audit of the external input, and three short proofs that are not in the manuscript (Sections 3 to 5 below).

## 1. Card map

| card | what | where proved |
|---|---|---|
| S47900 | definition: compatible planar system | manuscript, Section 2, "Compatible systems" |
| S47901 | question: quantitative stability of two crossing wires (the manuscript's Hypothesis) | open; audit in Section 2 below |
| S47902 | reduction: S47901 implies S47823 | Section 3 below |
| S47903 | transport between rectangles | manuscript, Lemma "Transport"; explicit form in Section 4 below |
| S47904 | triangle cap for stabilizer states | manuscript, Lemma "Three registers" |
| S47905 | reconstruction of a near-identity matrix from a CCZ approximant | manuscript, Sections 3.1 and 3.2 (Lemmas "Sector identity", "Label compression", "Preparation", the covariance lemma, "Restoring the identity") |
| S47906 | CCZ rate $0.0582$ at error $o(2^{-0.10175k}/k)$, given S47901 | manuscript, Section 3.3 |
| S47907 | four $T$ states per CCZ state at equal error | manuscript, Section 4, "Four $T$ states per CCZ" |
| S47908 | $T$ rate $0.01455$ at error $o(2^{-0.0254375m}/m)$, given S47901 | manuscript, Section 4, first part; finite prefix as in Section 5 of `attacks/S44741-arithmetic-tensor-geometry/README.md` |
| S47909 | the Garcia-Stichtenoth tower over $\mathbb F_{256}$: genus and rational places | literature; notes in Section 6 below |
| S47910 | rank-preserving error reduction from $T$ states to CCZ states | manuscript, Theorem "transfer" and its proof |
| S47911 | $\chi(v)\ge2^{m/3000}$ at fidelity $2^{-m/3000}$, given S47901 | manuscript, "Fixed error without a rounding loss" |
| S47826 | (existing card) second proof without Liu's code construction | Section 5 below |

The manuscript states its Hypothesis and its lemmas for "compatible systems on the plane" with a common label of every dimension $d$ costing $W(I)\log_2d$. The cards ask this only for binary labels (S47900), as S47823 does. This is the larger class of systems. Every upper bound in the manuscript uses only labels of dimension $2^q$, which are products of binary labels, so the bounds hold on the larger class, and the supremum in S47901 over the larger class is at least the supremum over the smaller one. So S47901 is implied by the manuscript's Hypothesis and suffices for its proofs.

## 2. The external input: what was checked and what was not

Source: OpenAI, *Arithmetic tensor geometry* (ATG), LaTeX at commit `0a7d702ba75db81ba09de7600adeefcd637588c1` of `github.com/openai/math`, file `preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex` (header date 9 December 2026). I read the statements through a fetch agent's restatement of that file, not the file itself, so the formulas below should be compared with the source before they are quoted elsewhere. **No proof in ATG was checked.**

Statements as restated (labels are the source's `\label`s):

- Theorem 1.1 (`thm:geometric-cost`), parts (i) to (iv): there are compatible ordinary spectral functionals $H$ on complex tensors at finite subsets of the plane with $H(D_I(d))=\Delta(I)\log_2d$ for the common label $D_I(d)$, where $\Delta(I)$ is half the perimeter of the convex hull. On a finite $S$ of positive diameter, $H=\Delta(S)\log_2\varphi_S$ with $\varphi_S$ a spectral point, and adjoining or deleting trivial factors does not change $H$. $\mathcal P_2$ is the pointwise supremum over all such systems on the whole plane.
- Theorem 5.8 (`modular:thm:flat`): for every $d\ge1$ there is a modular spectral $d$-flat. Its proof (Part III of ATG) is an induction on the dimension that adapts Sections 8 to 16 of the earlier preprint *Euclidean geometry in the asymptotic spectrum of tensors*; several lemmas are proved by citation to it. The file is not self-contained.
- Theorem 8.1 (`modular:thm:modular-hyper`): **assume a modular spectral $k$-flat exists.** Let $Y$ be a product of shared labels on subsets $P_\nu$ of a finite $S\subset\mathbb R^k$ with alphabets $q_\nu$, $w=w(Y)=\sum_\nu\Delta(P_\nu)\log_2q_\nu$. Final clause: for arbitrary $Z,L$ over $F\in\{\mathbb R,\mathbb C\}$ with $Y=Z+L$, $\alpha=\log_2(1+3\|L\|_F/\|Y\|_F)<1$,
  $$(1-\alpha)\bigl(w-\mathcal P_k(Z)\bigr)\le\alpha K_L+\Delta(S)\,\mathsf h(1-\alpha,\alpha,0),\qquad K_L=\max\{0,\mathcal P_k(L)-w\}\le\chi,$$
  where $\mathsf h$ is Shannon entropy in bits and $\chi=\min_{o}\bigl[\sum_\nu\log_2q_\nu\sum_{x\in P_\nu}\|x-o\|\bigr]-w$.
- Theorem 8.3 (`modular:thm:hyperedge`): under the same assumption, for $X$ of the format of $Y$ with absolute Frobenius cosine $\gamma>0$, $\mathcal P_k(X)+\Delta(S)\log_2\gamma^{-2}\ge w(Y)$.

**S47901 from these statements.** Take $k=2$, $S=S_x$, $Y=I_{n_A,n_B}$: two shared labels, on $\{A,A'\}$ with alphabet $2^{n_A}$ and on $\{B,B'\}$ with alphabet $2^{n_B}$, both of length $2$, so $w=2n_A+2n_B$. At $o=O$ every corner is at distance $1$, so $\chi\le(n_A\cdot2+n_B\cdot2)-w=0$ and $K_L=0$. With $Z=X$, $L=Y-X$ the final clause of Theorem 8.1 reads $(1-\alpha)(w-\mathcal P_2(X))\le W_xh_2(\alpha)$, since $\Delta(S_x)=W_x$ and $\mathsf h(1-\alpha,\alpha,0)=h_2(\alpha)$. The systems under $\mathcal P_2$ are compatible planar systems in the sense of S47900 by Theorem 1.1(i),(ii), so $\sup_HH(X)\ge\mathcal P_2(X)$ and S47901 follows. This derivation uses Theorem 5.8 at $d=2$ (the standing assumption of Theorem 8.1) and Theorem 8.1; it does not use Theorem 8.3.

**S47823 from these statements.** Either from S47901 (Section 3 below), or as its card says from Theorem 8.3: $\gamma^2\to1$ gives $\mathcal P_2(X_k)\ge4k-\tfrac{14}5\log_2\gamma^{-2}=4k-o(1)$, and plane systems restrict to five-site systems.

So both open inputs are instances of stated theorems of ATG, as restated. What stands between the ledger and the goal S41800 is the correctness of ATG Theorem 5.8 at $d=2$ and of Theorem 8.1 (or 8.3). For the earlier preprint this project refereed the analogous input in thirteen units (S42165). The same has not been done for ATG.

## 3. S47901 implies S47823 (proof of S47902)

Let $X_k$ be complex tensors of the format of $Y_k=I_{2^{2k}}$ with $\|X_k-Y_k\|_F=o(2^k)$. Here $x=3/5$, $n_A=n_B=k$, $w=4k$, $\|Y_k\|_F=2^k$, $W_x=14/5$. Then $\alpha_k=\log_2(1+3\|X_k-Y_k\|_F/2^k)\to0$, so $\alpha_k<1$ for large $k$ and S47901 gives
$$\sup_HH(X_k)\ \ge\ 4k-\frac{(14/5)\,h_2(\alpha_k)}{1-\alpha_k}=4k-o(1),$$
the supremum over compatible planar systems. The restriction of a compatible planar system to the subsets of $\{A,B,A',B',O\}$ is a system in the sense of S47823: each $F_I$ is a spectral point of S41561, $H=W(I)\log_2F_I$, adjoining trivial sites preserves $H$ (S47900 (i)), and a common binary label on $J$ has value $W(J)$ (S47900 (ii)). The value $H(X_k)$ is the same in both readings by S47900 (i). So the supremum in S47823 is over a class that contains these restrictions and is at least $4k-o(1)\ge4k-o(k)$. $\square$

## 4. Transport in explicit form (proof of S47903)

The manuscript's Lemma "Transport" is asymptotic. The card states the inequality behind it. Let $Z$ have legs of $n_A,n_B,n_A,n_B$ qubits at the four points of $\eta S_b$. Each point $\eta p_b$ of $\eta S_b$ and the corresponding point $p_x$ of $S_x$ are at distance
$$\|p_x-\eta p_b\|=\sqrt{1-2\eta(xb+y_xy_b)+\eta^2}=:D_\eta ,$$
because both $p_x$ and $p_b$ are unit vectors with inner product $c=xb+y_xy_b$ (the same for all four corners, by the symmetries $(\pm,\pm)$). The eight points are distinct: each rectangle has four distinct points, and the two rectangles lie on the circles of radii $1$ and $\eta<1$. In particular $D_\eta^2=(\eta-c)^2+1-c^2>0$. Let $V$ be the product of four wires, the wire from $\eta p_b$ to $p_x$ having the dimension of the leg of $Z$ at $\eta p_b$. By S47900 (ii) and multiplicativity $H(V)=(2n_A+2n_B)D_\eta=wD_\eta$. On the eight sites $H(Z\otimes V)=H(Z)+H(V)$, using S47900 (i) to adjoin trivial factors to $Z$ and to $V$. At each point of $\eta S_b$ contract the leg of $Z$ with the end of its wire by the functional $\sum_a\langle a|\otimes\langle a|$; this is a local linear map, so $H$ does not increase, and the result is $Z$ with its legs at $S_x$ and one-dimensional factors at $\eta S_b$, which S47900 (i) removes. Hence $H_x(Z)\le H_{b,\eta}(Z)+wD_\eta$. Finally $\sqrt{1+t}\le1+t/2$ for $t\ge-1$ gives $D_\eta\le1-\eta c+\eta^2/2$.

How it is used (manuscript, Section 3.3): if $H_{b,\eta}(Z)\le\eta[wc-\gamma n]$ for every $0<\eta<1$, then $H_x(Z)\le w-\eta\gamma n+\eta^2w/2$, and $\eta=\min(\tfrac12,\gamma n/w)$ gives a deficit linear in $n$ when $w=O(n)$. With $L_x(b)=1-c$ this is the manuscript's hypothesis $H_{b,\eta}(Z)\le\eta[w-wL_x(b)-\gamma n]$.

## 5. A second proof of S47826, without Liu's code construction

Claim (the Statement of S47826): for every fixed $0\le\epsilon<1$ there is $A>0$ with $\chi_{2^{-3k}}(c_k)\le\chi_\epsilon(T^{\otimes3\lceil Ak\rceil})$ for every $k\ge1$.

Proof from S47909, S47910 and S41577. Put $a=\epsilon/\sqrt{1-\epsilon^2}$ and $\lambda_\epsilon=\max(0,\log_2a)$ ($\lambda_\epsilon=0$ if $\epsilon=0$). Fix $k\ge1$ and set $r=k$, $s=\lceil k/4\rceil$, and let $t\ge1$ be the least integer with $a\,255^{-t/2}\le2^{-3k}$. Then $t\le1+(6k+2\lambda_\epsilon)/\log_2255\le1+0.76k+0.26\lambda_\epsilon$ and $s\le(k+3)/4$, so
$$4s+3t-2\le3.28k+4+0.78\lambda_\epsilon\le(7.28+0.78\lambda_\epsilon)k .$$
Let $u$ be the least power of $16$ (including $u=1$) with $144u\ge4s+3t-2$. By S47909 there is a function field over $\mathbb F_{256}$ of genus at most $16(u-1)\le16u$ with at least $240u+1$ rational places. With $d=32u+s+t-1$ and $P=3d+1=96u+3s+3t-2$ we get $s+P=96u+4s+3t-2\le240u$, so S47910 applies and gives $\chi_{a255^{-t/2}}(c_k)\le\chi_\epsilon(T^{\otimes108P})$. The left side is at least $\chi_{2^{-3k}}(c_k)$ because $a255^{-t/2}\le2^{-3k}$. By minimality $u=1$ or $9u<4s+3t-2$, so $u\le\max(1,(4s+3t-2)/9)\le(1+0.09\lambda_\epsilon)k$, and $P\le96u+144u=240u$. Hence
$$108P\le25920\,u\le25920\,(1+0.09\lambda_\epsilon)\,k=3Ak\le3\lceil Ak\rceil,\qquad A=8640\,(1+0.09\lambda_\epsilon).$$
Monotonicity in the number of copies (S41577) gives $\chi_\epsilon(T^{\otimes108P})\le\chi_\epsilon(T^{\otimes3\lceil Ak\rceil})$. $\square$

This replaces the dependence of S47826, hence of S47827, on the unrefereed construction in Liu's preprint by a dependence on S47910 (proved in the manuscript) and on the tower S47909. The constant $A$ is smaller than Liu's $9\,732\,096\,L_0$. I also read Liu's Theorem 1(b) in the Zenodo PDF (pp. 7 to 8): its first inequality is $h^{\mathrm{CCZ}}_{\exp(-\kappa r)}(r)\le h^T_\epsilon(3\lceil A_{\epsilon,\kappa}r\rceil)$ for every integer $r\ge1$, fixed $0\le\epsilon<1$ and $\kappa>0$, which at $\kappa=3\ln2$ is the Statement of S47826.

## 6. The tower (S47909)

Garcia and Stichtenoth, *On the asymptotic behaviour of some towers of function fields over finite fields*, J. Number Theory 61 (1996) 248-273, with $q=16$ over $\mathbb F_{q^2}=\mathbb F_{256}$: $F_1=K(x_1)$ and $x_{j+1}^q+x_{j+1}=x_j^q/(x_j^{q-1}+1)$. I did not open the paper. As I recall it, the genus of $F_n$ is $(q^{n/2}-1)^2$ for even $n$ and $(q^{(n+1)/2}-1)(q^{(n-1)/2}-1)$ for odd $n$, and the places of $F_1$ at $x_1=\alpha$ with $\alpha^q+\alpha\ne0$ split completely, giving at least $(q^2-q)q^{n-1}$ rational places, plus the totally ramified pole of $x_1$. With $u=16^{n-1}$ these give at least $240u+1$ rational places, and genus at most $16(u-1)$: for even $n$ this is $2q^{n/2}-1\ge16$, for odd $n$ it is $q^{(n+1)/2}+q^{(n-1)/2}-1\ge16$, with equality at $n=1$ (genus $0$). Liu's preprint (Section III.D, pp. 9 to 10 of the Zenodo PDF, read) derives the same two bounds, $g_i\le16(u-1)$ and at least $240u+1$ rational places at $u=16^{i-1}$, by a direct ramification count; the manuscript cites that section. Neither derivation was refereed here. The card is a literature card.

## 7. Related preprints of the same days (not carded)

- Lu and Ding, *An exponential lower bound on the approximate stabilizer rank of $T$-state powers*, Hexagon 2612.01599v1, 13 December 2026 (pp. 1 to 3 read): assuming the planar spectral properties and the correlation inequality of ATG (its Theorems 1.1, 4.2, 5.8, 8.3), every nonzero $n$-qubit $v$ has squared fidelity with $T^{\otimes n}$ at most $\chi(v)\,2^{-c_\star n}$, $c_\star=561/162500\approx0.00345$, for every $n\ge1$. This is the same kind of statement as S47911 with a rate about ten times larger, and it is conditional on the same preprint. Its proof was not read.
- Ryan, *Exponential exact stabilizer rank and lower bounds for approximate stabilizer rank*, Hexagon 2612.01669v1, 13 December 2026 (pp. 1 to 2 read): conditional on the OpenAI adelic-comparison preprint, $\chi_\delta\ge\gamma\min\{2^{cn},\delta^{-c/a}\}$ for $T$ and CCZ powers; its abstract says exponential rank at fixed positive error remains open there.
- The first version of the manuscript is Hexagon 2612.01650v1 (rates $1/64$ and $1/448$, Liu's theorem for fixed error); `attacks/S44741-arithmetic-tensor-geometry/README.md` is its ledger form.

So S47911 is not new against the literature of 13 December 2026: Lu and Ding claim a stronger rate under the same external input. The error-regime conversion S47910 and the robustness of the partial-swap projector are the manuscript's own contributions, as its introduction says.

## 8. 14 December 2026: the import is carded and the goal is closed

Owner's decision, 14 December 2026: the approximate-rank goal is settled and what is left is to improve constants; close S41800 in the ledger. This is done the way S41810 was closed on 2 December 2026, when Liu and Zhou's exponent was carded on the unchecked import S43101.

**The import.** S47912 states the positive answer to S47901 as a theorem, declared `proved` on the source (ATG Theorems 5.8 and 8.1), tagged `unchecked-import`. Its proof pointer is Section 2 above, which derives the statement from Theorem 8.1 as stated.

**Second statement check.** A fetch agent read the first 159,340 characters of the source file of Section 2 verbatim (the file has 428,909) and reported on Theorems 5.8, 8.1 and 8.3. What it confirms of Section 2:

- Theorem 5.8 says that a modular spectral $d$-flat exists for every positive integer $d$.
- Theorem 8.1 assumes a modular spectral $k$-flat and is stated for $Y=Z+L+G$ with $\epsilon=\|L\|_F/\|Y\|_F$, $\alpha=\log_2(1+3\epsilon)$, $\beta=B/(B+Q)$, $\theta=1-\alpha-\beta$, $F\in\{\mathbb R,\mathbb C\}$, with conclusion $\theta(w-\mathcal P_k(Z))\le\alpha K_L+\beta K_G+\Delta(S)\,\mathsf h(\theta,\alpha,\beta)$, $K_A=\max\{0,\mathcal P_k(A)-w\}$.
- Its last sentence is the clause used here: "With $G=0$, the same bound holds for arbitrary $Z,L$ over $F$", with $\beta=0$ and $\theta=1-\alpha>0$.
- $\mathsf h$ is Shannon entropy in bits of a probability vector, $\chi$ is the geometric upper bound for $K_L$ and $K_G$ given in Section 2, and $\mathcal P_k$ is the pointwise supremum of the ordinary values over $F$ on the whole flat.
- Theorem 8.3 is the correlation inequality as restated in Section 2.

So Section 2 restates Theorem 8.1 correctly. The remaining 269,569 characters of the file, which hold the proofs of Part III, were not read, and **no proof in ATG has been checked**. The agent's own remark, that $\beta=0$ forces $B=0$ in the main statement, does not bear on the clause: the clause is a separate assertion for arbitrary $Z,L$.

**Cards.**

| card | change |
|---|---|
| S47912 | new: theorem from the literature, `proved`, unchecked import |
| S47913 | new: S47911 without its hypothesis, $\chi(v)\ge2^{m/3000}$; carries S41800 and S43620 |
| S47914 | new: S47908 without its hypothesis, rate $0.01455$ at exponentially small error; carries S41583, S44741 and, through S42083, S42080 |
| S47901, S47823 | questions answered by S47912 (S47823 through S47902): `deprecated`, `superseded_by: S47912` |
| S41800, S43620 | settled by S47913: `deprecated`, `superseded_by: S47913`; S41800 priority goal to normal |
| S41583, S44741, S42080 | settled by S47914: `deprecated`, `superseded_by: S47914` |

`deprecated` here means answered, not withdrawn: reduction cards assume these cards, and the builder accepts only a conjecture or question card as a hypothesis, so they cannot become theorem cards (the reason given on S41810). S47913 and S47914 are modus ponens of twice-refereed cards with S47912 and were not sent to referees of their own. Their effective status is `proved`, because S47912 and S47909 are unrefereed.

**What this leaves.** The one open goal card is S43105. No successor goal was opened for the fixed-error rate: the present proof already gives $1/2955$, so a card asking only for more than $1/3000$ would be met at once, and a real target is the owner's to choose. Reference points: $1/3000$ at fixed error (S47913), $0.01455$ at exponentially small error (S47914), $0.0582$ for CCZ (S47906), and the uncarded claim $561/162500$ of Lu and Ding (Section 7). The open cards whose reduction chains ended at S41800 no longer reach a goal.
