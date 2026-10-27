# Round 33 (xenon), route 01: stabilizer word dictionaries for the pi/8 state

Date: 2026-10-27. Coordinator-written transcription of the campaign of 2026-10-15/16 recorded in the sibling repository `../stabrank` (wiki page `wiki/pages/qubit_stabilizer_dictionaries_and_h_type_analysis.md`, copied to `data/wiki-page-2026-10-16.md`, and five local branches whose `experiments/` trees are copied under `data/`). Cards S3600–S3615.

**Naming warning.** The sibling repository and Bevins (arXiv 2610.17500) call the *face-centre* state $|T\rangle$ (Bloch vector $(1,1,1)/\sqrt3$) and the $\pi/8$ state $|H\rangle$. In this ledger $T$ is the $\pi/8$ state $|0\rangle+\omega|1\rangle$, $\omega=e^{i\pi/4}$. Below, $T$ always means the $\pi/8$ state and $F$ the face-centre state (card S3611). Vectors are unnormalized.

## 1. Definitions (S3600, S3606, S3611)

A *word dictionary* is a subspace $V\subseteq(\mathbb C^2)^{\otimes m}$ with a marked vector $v\in V$. Its *letters* $L(V)$ are the stabilizer states lying in $V$ (up to scalar). A *word* of length $k$ is $\ell_1\otimes\cdots\otimes\ell_k$ with $\ell_i\in L(V)$; it is a stabilizer state on $mk$ qubits. $R_k(V,v)$ is the least number of words whose span contains $v^{\otimes k}$. Since $R_{a+b}\le R_aR_b$, Fekete gives $\gamma(V,v)=\lim_k\log_2R_k/(mk)=\inf_k\log_2R_k/(mk)$, and $\chi(v^{\otimes k})\le R_k$ gives $c_v\le\gamma(V,v)$ (card S0300 for $c_v$).

The *six-ray line* is $m=1$, $V=\mathbb C^2$, $L=\{|0\rangle,|1\rangle,|{+}\rangle,|{-}\rangle,|{+i}\rangle,|{-i}\rangle\}$ (slopes $0,\infty,1,-1,i,-i$ in the basis $a=|0\rangle$, $b=|1\rangle$), $v=u=a+\omega b$. Write $W_k=R_k(\mathbb C^2,u)$: the least number of *product* stabilizer states whose span contains $T^{\otimes k}$, and $\rho=\lim W_k^{1/k}=\inf_k W_k^{1/k}$.

A *substitution of order $j$* is a linear $\Phi:\mathbb C^2\to(\mathbb C^2)^{\otimes j}$ with $\Phi(u)=u^{\otimes j}$; its *cost* $c(\Phi)$ is the largest word rank of the six images $\Phi(d)$, $d\in L$ (word rank of a vector = least number of product stabilizer states whose span contains it; finite, since the $6^j$ words span everything).

The face-centre state is $F=(1+\sqrt3)|0\rangle+(1+i)|1\rangle$, Bloch vector $(1,1,1)/\sqrt3$, an eigenvector of the order-3 Clifford $SH$ (which cycles $X\to Z\to Y\to X$ under conjugation).

## 2. Galois parity splitting (S3601)

Let $E_n=\sum_{|x|\ \mathrm{even}}i^{|x|/2}|x\rangle$ and $O_n=\sum_{|x|\ \mathrm{odd}}i^{(|x|-1)/2}|x\rangle$. Since $\omega^{2m}=i^m$ and $\omega^{2m+1}=\omega i^m$, $T^{\otimes n}=E_n+\omega O_n$, with $E_n,O_n\in\mathbb Z[i]^{2^n}$.

**Theorem.** For stabilizer states $\phi_1,\dots,\phi_r$ on $n$ qubits, $T^{\otimes n}\in\mathrm{span}_{\mathbb C}(\phi_1,\dots,\phi_r)$ if and only if $E_n$ and $O_n$ both lie in that span. Hence $\chi(T^{\otimes n})=S(\Pi_n)$, the spanning number (S0300) of the plane $\Pi_n=\mathrm{span}(E_n,O_n)$.

*Proof.* Scale each $\phi_j$ to the form $\sum_{x\in A}i^{q(x)}|x\rangle$, so all entries lie in $\mathbb Z[i]$. ($\Leftarrow$) is trivial. ($\Rightarrow$) The linear system $\sum_jc_j\phi_j=E_n+\omega O_n$ has its coefficient matrix and right-hand side in the field $K=\mathbb Q(i,\sqrt2)=\mathbb Q(i,\omega)$; a linear system solvable over an extension field is solvable over the field of its coefficients (ranks do not change under field extension), so there is a solution with $c_j\in K$. Write $c_j=a_j+\sqrt2\,b_j$ with $a_j,b_j\in\mathbb Q(i)$ and $\omega=\sqrt2\cdot\frac{1+i}{2}$. Since $\{1,\sqrt2\}$ is a $\mathbb Q(i)$-basis of $K$ and every vector involved has $\mathbb Q(i)$ entries, the two components give $\sum_ja_j\phi_j=E_n$ and $\sum_jb_j\phi_j=\frac{1+i}{2}O_n$. $\square$

Remarks. (i) $E_n\propto|\mathrm{cat}_n\rangle$ (S0002), and $O_n=K_0E_n$ for $K_0=XS^\dagger$ on the first qubit (check: an even $x$ with $x_1=0$ goes to $x\oplus e_1$, odd, with coefficient $i^{|x|/2}=i^{(|x|+1-1)/2}$; an even $x$ with $x_1=1$ acquires $-i$ and goes to weight $|x|-1$, coefficient $-i\cdot i^{|x|/2}=i^{(|x|-2)/2}$). So $\chi(E_n)=\chi(O_n)=\chi(\mathrm{cat}_n)$ and $\chi(\mathrm{cat}_n)+1\le\chi(T^{\otimes n})\le2\chi(\mathrm{cat}_n)$ (lower bound: S0016). (ii) The Galois conjugation $\sqrt2\mapsto-\sqrt2$ acts on $T^{\otimes n}$ as $Z^{\otimes n}$. (iii) Searches may replace the irrational target by the two Gaussian-integer targets $E_n$, $O_n$, which makes exact (MILP) formulations possible; every computation below used this form.

## 3. Two floors for word dictionaries (S3602, S3603)

**Direct-sum floor.** Let $V=V_1\oplus\cdots\oplus V_s$ with every letter lying in one summand, and $v=v_1+\cdots+v_s$ with all $v_i\ne0$. Then $R_k(V,v)\ge s^k$.

*Proof.* Choose functionals $f_i$ on $V$ with $f_i|_{V_j}=0$ for $j\ne i$ and $f_i(v_i)=1$, and let $\Psi=(f_1,\dots,f_s):V\to\mathbb C^s$. A letter in $V_i$ maps to a multiple of $e_i$, so under $\Psi^{\otimes k}$ every word maps to a multiple of one standard basis vector of $(\mathbb C^s)^{\otimes k}$, while $v^{\otimes k}$ maps to $(1,\dots,1)^{\otimes k}$, which has all $s^k$ coordinates nonzero. A span of word images containing it must contain all $s^k$ basis vectors. $\square$

**Hyperplane-cover floor.** Let $H_1,\dots,H_t$ be hyperplanes of $V$ with $v\notin H_i$ and $L(V)\subseteq\bigcup_iH_i$. Then for every $k\ge2$, every tensor position $j$ and every $i$, the number of words in a minimal identity for $v^{\otimes k}$ whose $j$-th letter lies in $H_i$ is at most $R_k-R_{k-1}$; consequently $R_{k-1}\le R_k-\lceil R_k/t\rceil$, $R_k\ge\frac{t}{t-1}R_{k-1}$, and $\gamma(V,v)\ge\log_2\frac{t}{t-1}/m$.

*Proof.* Let $f_i$ be a functional with $\ker f_i=H_i$, $f_i(v)=1$. Apply $f_i$ in position $j$ to an identity $v^{\otimes k}=\sum_wc_ww$ with $R_k$ words: words whose $j$-th letter lies in $H_i$ vanish, the others survive as length-$(k-1)$ words with coefficients $c_wf_i(w_j)$ (possibly merging), and the result is an identity for $v^{\otimes(k-1)}$. So $R_{k-1}\le R_k-(\text{number killed})$. The letters in position $j$ are covered by the $t$ hyperplanes, so some $H_i$ kills at least $\lceil R_k/t\rceil$. $\square$

For the six-ray line each letter spans a hyperplane (a line) avoiding $u$, so $t=6$: $W_k-\lceil W_k/6\rceil\ge W_{k-1}$, $W_k\ge W_{k-1}+1$, $\rho\ge6/5$.

## 4. The product-stabilizer rank of $T^{\otimes k}$ for $k\le5$ (S3604) and the data for $6\le k\le10$ (S3605)

**Theorem.** $W_k=k+1$ for $1\le k\le5$; consequently $6/5\le\rho\le6^{1/5}=1.431$.

*Proof.* $W_1=2$: $u$ is not a stabilizer state and any two distinct rays span $\mathbb C^2$. Lower bound: $W_k\ge W_{k-1}+1$ (Section 3). Upper bound: the six $k$-th powers $d^{\otimes k}$ lie in $\mathrm{Sym}^k(\mathbb C^2)$, of dimension $k+1$, and any $k+1$ of them have distinct slopes, so they are linearly independent (Vandermonde) and span $\mathrm{Sym}^k(\mathbb C^2)\ni u^{\otimes k}$ as long as $k+1\le6$. The window: $\rho\ge6/5$ from the floor, $\rho=\inf_kW_k^{1/k}\le W_5^{1/5}$. $\square$

Note $W_k=\chi(T^{\otimes k})+1$ for $k=2,3,4$ ($\chi(T^{\otimes k})=2,3,4$ by S0005 and S0010): the product restriction costs one term at each of $k=2,3,4$, and nothing at $k=5$.

**Computation (external, not re-run here).** $W_6\ge10$: no 8-word and no 9-word product decomposition of $T^{\otimes6}$ exists. The argument is in `data/hword/README.md` (section "W_6"): an 8-word solution has a doubled letter whose removal leaves the unique minimal 5-qubit solution (the Vandermonde set), and the forced remainder never has word rank $\le2$ (`extend_search.py`, 3 x 8100 cases); a 9-word solution falls into three cases (tripled letter; all multiplicities $\le2$ with seven distinct tails; two coincident tails), each decided exactly (`rank3.py`, `results/t7_sets.json`, `pencil.py`). The README marks an independent brute-force re-check of the 8-word case as pending (its JSON is not in the copied tree). The classification of minimal solutions for $k\le5$ (`results/latin_solutions.json`: 10, 9, 3, 1 classes up to symmetry for $k=2,\dots,5$, the Vandermonde set unique at $k=5$) is also external.

With $W_6\ge10$ the floor gives $W_7\ge12$, $W_8\ge15$, $W_9\ge18$, $W_{10}\ge22$ (the least $W$ with $W-\lceil W/6\rceil\ge$ the previous bound).

**Upper bounds (re-verified here).** $W_6\le12$ ($W_1W_5$), $W_7\le16$ (`data/hword_glue/results/ilp_blocks_k7_3_4_16w.json`), $W_8\le22$ (`data/hword_glue/results/ilp_k8_file_p2.json`), $W_9\le30=W_4W_5$, $W_{10}\le36=W_5^2$. `scripts/verify_words.py` rebuilds every word, checks the rank of the word matrix, the least-squares residuals of $u^{\otimes k}$, $E_k$, $O_k$ and the stored coefficients; log `logs/verify_words.log`, all residuals below $10^{-13}$. The 16- and 22-word solutions beat the products (18 and 24), but no bound on $\rho$ below $6^{1/5}$ follows from them.

## 5. Substitutions (S3606–S3609)

**Lemma.** For a substitution of order $j$ and cost $c$: $W_{k+j-1}\le c\,W_k$ for all $k\ge1$, hence $\rho\le c^{1/(j-1)}$; and $c\ge\lceil W_j/2\rceil$.

*Proof.* Apply $\Phi$ to the first factor of a $W_k$-word identity: $u^{\otimes(k+j-1)}=(\Phi\otimes\mathrm{id})u^{\otimes k}=\sum_wc_w\,\Phi(w_1)\otimes w_2\otimes\cdots\otimes w_k$, and each $\Phi(w_1)$ is a combination of at most $c$ words; so $W_{k+j-1}\le cW_k$, $W_{1+l(j-1)}\le c^lW_1$ and $\rho\le c^{1/(j-1)}$. For the lower bound, $u\in\mathrm{span}(d,d')$ for any two distinct rays, so $u^{\otimes j}=\Phi(u)\in\mathrm{span}(\Phi(d),\Phi(d'))$ and $W_j\le2c$. $\square$

**Computation (external, not re-run here).** Order 5 has cost $\ge4$: cost 3 would force $\mathrm{rank}\,\Phi(a)=\mathrm{rank}\,\Phi(b)=3$ with disjoint supports whose union is a 6-word solution, i.e. the Vandermonde set, leaving 20 ordered splits; for each, one of $\Phi(a)\pm\Phi(b)$, $\Phi(a)\pm i\Phi(b)$ has word rank $>3$ (`data/hword/README.md`, "Order 5 is settled"; `results/latin_split_j5.json` is empty). Orders 2 and 3 have minimal cost exactly 2 and 3 (`results/subst_ilp_j2.json`, `results/subst_ilp_j3.json`, `results/decompositions/substitution_j3.json`); order 4 is open in $\{3,4,5\}$.

**Theorem (no substitution of order at most 9 beats QPG).** For $2\le j\le9$ every substitution of order $j$ has $c^{1/(j-1)}\ge3^{1/4}$, with equality possible only at $j=9$, $c=9$.

*Proof.* Beating needs $c<3^{(j-1)/4}$, i.e. $c\le1,1,2,2,3,5,6,8$ for $j=2,\dots,9$ (the thresholds $3^{(j-1)/4}$ are $1.316,1.732,2.280,3,3.948,5.196,6.839,9$). The pair bound $c\ge\lceil W_j/2\rceil$ with $W_2,\dots,W_5=3,4,5,6$ and $W_6,\dots,W_9\ge10,12,15,18$ gives $c\ge2,2,3,3,5,6,8,9$ for $j=2,\dots,9$. The pair bound exceeds this threshold at every $j$, so no order $\le9$ beats QPG; equality $c^{1/(j-1)}=3^{1/4}$ is only possible where $3^{(j-1)/4}$ is an integer, $j=5$ ($c=3$) and $j=9$ ($c=9$), and at $j=5$ the computation gives $c\ge4$. $\square$

So the mechanism behind Bevins's $3/8$ for the face-centre state (an order-5 substitution of cost 8 on a 2-qubit dictionary) has no analogue on the six-ray line below order 10, and order 10 would need $W_{10}=22$ exactly together with a cost-11 substitution.

## 6. Two-qubit plane census (S3610, re-run here)

`scripts/overcomplete_plane_census.py` generates the 60 two-qubit stabilizer rays as the Clifford orbit of $|00\rangle$, takes every pair, computes the set of rays in the plane they span, and solves for all symmetric rank-one vectors $\psi\otimes\psi$ in each plane with at least three rays. Output (`logs/overcomplete_plane_census.log`): the planes contain 2, 3 or 6 rays (360, 320 and 30 planes); the non-stabilizer $\psi$ found are exactly the eight face-centre states $(\pm1,\pm1,\pm1)/\sqrt3$, each in one plane with exactly three rays; the plane $\mathrm{span}(E_2,O_2)$ of $T^{\otimes2}$ contains exactly two stabilizer rays. This is the structural reason the three-letter dictionary of Bevins exists only for the face-centre orbit: a two-qubit dictionary with an overcomplete plane needs an order-3 Clifford stabilizer of $\psi$ (the plane is spanned by Choi states $(\mathbb 1\otimes U^j)(|00\rangle+|11\rangle)$ of a Clifford $U$ fixing $\psi$, three of them for order 3), and the $\pi/8$ state has only an order-2 stabilizer ($SX$), whose two Choi states form a basis, not an overcomplete set.

## 7. Cross-parity sharing at 8 and 10 qubits (S3615, external)

By Section 2 a joint decomposition of $T^{\otimes n}$ can beat $\chi(E_n)+\chi(O_n)$ only through letters shared by the $E$- and $O$-parts. `data/crossletters/README.md`: the 540 stabilizer states on 8 qubits invariant under $S_4\times S_4$ (324 products of the 18 symmetric 4-qubit letters and 216 cross letters) and the 540 on 10 qubits invariant under $S_5\times S_5$ were enumerated (`census.py`, `results/census_8.log`, `results/census_10.log`). Over the 8-qubit set, $E_8$ needs 7 states (124 optimal supports, 14 orbits, enumeration complete) and $O_8$ needs 6 (2 supports); every optimal $E$-support is disjoint from every optimal $O$-support (248 pairs), and the joint MILP restricted to the 108 letters used by optimal supports proves 13 = 7 + 6 optimal there. Over the 10-qubit set, $E_{10}$ and $O_{10}$ each need 9 with unique, disjoint supports, so 18 = 9 + 9. The unrestricted joint MILPs over the full 540 and over larger closures produced no usable incumbent, so those remain open. The board values 12 (n = 8) and 18 (n = 10) were not improved.

## 8. The face-centre state (S3611–S3614)

**Bevins (arXiv 2610.17500, 2026).** Two copies of $F$ lie in a plane spanned by three two-qubit stabilizer states $a,b,c=a+b$, with $F^{\otimes2}\propto v=a+zb$, $z=e^{i\pi/3}$. Words over $\{a,b,c\}$ are stabilizer states. Two tricks: a symmetry gluing turns two 15-word identities for $v^{\otimes5}$ into a 24-word identity for $v^{\otimes6}$; grouping it by the first letter yields a linear $E$ with $E(v)=v^{\otimes5}$ and every letter image an 8-word combination, hence $R_{k+4}\le8R_k$ and $c_F\le\log_2(8)/8=3/8$. (Card S3612.) The public stabrank repository then recorded $\chi(F^{\otimes10})\le15$ (certificate `data/face-centre/qubit_T-m10-upper-15.json`, merged 2026-10-15), rate $\log_2(15)/10=0.3907$ (card S3613; not re-verified here, the certificate uses the repository's own witness schema).

**No single postselected map transfers between the two orbits (S3614).** A postselected map in the sense of S0300 (Clifford unitaries, tensoring with stabilizer states, Pauli projectors, computational-basis restrictions) is a scalar multiple of a matrix with entries in $\mathbb Q(i)$: a Clifford $C$ has columns $C|x\rangle=(CX^xC^\dagger)\,C|0\rangle$, a Pauli times a phase in $\{\pm1,\pm i\}$ applied to one stabilizer state, which is a common scalar times a $\mathbb Z[i]$ vector; the other ingredients are $\mathbb Q(i)$-matrices. The entries of $F^{\otimes k}$ lie in $\mathbb Q(\zeta_{12})$ and those of $T^{\otimes k}$ in $\mathbb Q(\zeta_8)$, and $\mathbb Q(\zeta_8)\cap\mathbb Q(\zeta_{12})=\mathbb Q(\zeta_4)=\mathbb Q(i)$. If $\mathcal M(F^{\otimes k})=\mu\,T^{\otimes m}\otimes\sigma$ with $m\ge1$, $\mu\ne0$, $\sigma$ stabilizer, pick two coordinates differing in one $T$ bit at a nonzero coordinate of $\sigma$: their ratio is $\omega$, but it is also a ratio of two entries of a $\mathbb Q(\zeta_{12})$-vector, contradiction. Conversely a ratio $(1+i)/(1+\sqrt3)$ would put $\sqrt3$ in $\mathbb Q(\zeta_8)$, whose quadratic subfields are $\mathbb Q(i)$, $\mathbb Q(\sqrt2)$, $\mathbb Q(\sqrt{-2})$. $\square$ This does not forbid relations through linear combinations: $F^{\otimes n}$ is symmetric, so $c_F\le c_{\mathrm{sym}}\le4c_T$ by S0304.

## 9. Files

- `scripts/overcomplete_plane_census.py`, `logs/overcomplete_plane_census.log`: Section 6 (run here, 2026-10-27).
- `scripts/verify_words.py`, `logs/verify_words.log`: Section 4 upper bounds (run here).
- `data/hword/` (branch `hword-product-rank`), `data/hword_glue/` (`hword-gluing`), `data/crossletters/` (`cross-letter-census`), `data/triangle/` (`triangle-dictionary`), `data/indecomp/` (`indecomposable-dictionaries`): copies of the sibling repository's experiment trees, with their READMEs; large census JSONs retained, `__pycache__` removed.
- `data/wiki-page-2026-10-16.md`: the source narrative; `data/face-centre/qubit_T-m10-upper-15.json`: the 10-qubit face-centre certificate.
