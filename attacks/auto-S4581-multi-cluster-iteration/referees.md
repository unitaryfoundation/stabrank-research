# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee

## 02-referee

Fresh-context referee of `README.md`, section "# 01-code-form" (Notation, Conjecture MC, Lemma 1, Theorem 2, Remarks 3-5), and of cards [[S43380]] and [[S43381]]. Inputs read: [[S0040]], [[S41800]] (Statement via its dossier), [[S4552]] with `attacks/round40-conditioning/M02-note.md` Section 3, [[S4554]], [[S4555]], [[S4581]]. Referee date 2026-12-02.

### Verdicts

- [[S43380]] (Conjecture MC): **Correct with minor fixes.** The Statement is well posed, neither trivially true nor trivially false (for small $\epsilon$); two sentences of the Description need rewording.
- [[S43381]] (reduction MC $\Rightarrow$ [[S41800]]): **Correct.** Lemma 1 and Theorem 2 check line by line; the conclusion is stronger than the Statement of [[S41800]]. Only optional nits.

### (a) Lemma 1

Let $s$ have stabilizer group $S$ ($|S|=2^n$, $-I\notin S$). $gs=s$ iff $g\in S$, $gs=-s$ iff $-g\in S$. Otherwise $\pm g\notin S$. A Hermitian Pauli commuting with all of $S$ is $c\,h$ with $h\in S$, $c\in\{\pm1,\pm i\}$, and Hermiticity forces $c=\pm1$; so $g$ anticommutes with some $h\in S$. Then $\langle s,gs\rangle=\langle hs,gs\rangle=\langle s,hgs\rangle=-\langle s,ghs\rangle=-\langle s,gs\rangle$, so $\langle s,gs\rangle=0$ and $\|Q_gs\|^2=\frac12(1-\langle s,gs\rangle)=\frac12$. The vector $Q_gs$ is fixed by $-g$ and by the centraliser $C_S(g)$ (index $2$ in $S$, as $h\mapsto$ commutation sign is a nontrivial character); $\langle C_S(g),-g\rangle$ has rank $n$ and does not contain $-I$ (else $g\in C_S(g)\subseteq S$). So $\sqrt2Q_gs$ is a normalised stabilizer state. Checked.

Span: $Q_gV=\mathrm{span}\{Q_gs:s\in\mathcal L\}$ by linearity; zeros and normalisation do not change the span. Count: exactly the $f_g(\mathcal L)$ fixed terms vanish, every other term gives one nonzero term, so $|\mathcal L'|=|\mathcal L|-f_g(\mathcal L)$ exactly. Then $\pi(\mathcal L')=\|P_{Q_gV}v\|^2$ by definition. **Correct.**

### (b) Theorem 2

- Start: $\chi_\delta$ is finite (a stabilizer basis captures $1$) and, by [[S0040]] (max over finitely many sets), there is a set of $t$ states with $\pi_0\ge1-\delta^2>0$. $b=\log_2\frac1{1-\delta^2}\in[0,\infty)$. Checked.
- Case $t>n^{2+\epsilon}$: then $t>\min(1,\frac\eta{2C})n^{2+\epsilon}$. Checked.
- $j^*=\lfloor(\eta n-b)/C\rfloor\ge0$ once $\eta n\ge2b$ (indeed once $\eta n\ge b$). Checked.
- Induction step at $j\le j^*$: $Cj\le Cj^*\le\eta n-b$, so $\pi(\mathcal L_j)\ge2^{-Cj}\pi_0\ge2^{-Cj-b}\ge2^{-\eta n}$; $|\mathcal L_j|\le t\le n^{2+\epsilon}$; the terms are normalised stabilizer states by Lemma 1. MC applies (its threshold $n_0$ is uniform over lists). Lemma 1 gives $|\mathcal L_{j+1}|=|\mathcal L_j|-f_g\le t-(j+1)n^{1+\epsilon}$ and $\pi(\mathcal L_{j+1})\ge2^{-C}\pi(\mathcal L_j)\ge2^{-C(j+1)}\pi_0$. Checked.
- End: at $j=j^*+1$ the mass is $>0$, so $V_{j^*+1}\ne0$, the list is nonempty and $1\le t-(j^*+1)n^{1+\epsilon}$. With $j^*+1>(\eta n-b)/C\ge\eta n/(2C)$ this gives $t>\frac\eta{2C}n^{2+\epsilon}$. Checked. (If $\frac\eta{2C}>1$ this case is contradictory, which the $\min$ absorbs.)
- Repetitions: projected lists can repeat a state (two terms may project to the same ray). MC is stated for lists, so nothing is needed; and even a set-only MC would suffice: apply it to the deduplicated list (same span and mass, shorter), and $g$ fixes at least as many terms of the full list.
- Quantifiers: "sufficiently large" means $n\ge\max(n_0,2b/\eta)$ for the first claim, and additionally $n^{\epsilon/2}\ge\max(1,2C/\eta)$ for $t\ge n^{2+\epsilon/2}$; the threshold depends on $\delta$ only through $b$. [[S41800]] asks for some $\delta\in(0,1)$ and some $\epsilon'>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon'}$ for all large $n$; Theorem 2 gives this for every $\delta\in[0,1)$ with $\epsilon'=\epsilon/2$ (any $\epsilon'<\epsilon$). **The conclusion matches, with the right quantifiers. Correct.**

### (c) "Why no code appears" and Remark 3

If $V\subseteq\mathrm{range}\,\Pi$ then $\Pi P_V=P_V$, and taking adjoints $P_V\Pi=P_V$. In the chain of [[S4552]] the list at step $j$ lies in $\mathcal A_j$, so $\pi_j=\|P_{V_j}\Pi_jv\|^2=\|P_{V_j}v\|^2$ (M02-note uses the same identity, $P_av_j=P_av$, in the terminal-run step). Likewise $Q_gV\subseteq\mathrm{range}\,Q_g$ gives $\|P_{Q_gV}Q_gv\|^2=\|P_{Q_gV}v\|^2$. So a code form of [[S4581]] is a statement about plain lists, and since every list lies in the trivial code, the code form quantified over all codes at absolute threshold $2^{-\eta n}$ is exactly MC. Checked.

What the paragraph shows is that MC *suffices* and is the natural code-free form. It does not show that exponentially small mass is *needed*: running Theorem 2 with threshold $2^{-n^\theta}$ gives $j^*\approx n^\theta/C$ steps and $t\gtrsim n^{1+\theta+\epsilon}/C$, superquadratic as soon as $\theta>1-\epsilon$. So a weaker variant (mass $2^{-n^\theta}$, $\theta>1-\epsilon$) already implies [[S41800]]. See issue 1.

Remark 3: for $\pi\ge\frac12$ and $\eta n\ge1$, $\pi\ge2^{-\eta n}$; the $g$ of MC has $\|P_{Q_gV}Q_gv\|^2=\|P_{Q_gV}v\|^2\ge2^{-C}\pi$; $g\ne I$ since $Q_I=0$ would give mass $0<2^{-C}\pi$ ($g=-I$ is excluded by (i), as it fixes nothing). **Correct.**

### (d) Remark 4

(a) With $|T\rangle=2^{-1/2}(|0\rangle+e^{i\pi/4}|1\rangle)$, $|\langle+|T\rangle|^2=|1+e^{i\pi/4}|^2/4=(2+2\cos\frac\pi4)/4=\frac{1+\cos(\pi/4)}2=\cos^2\frac\pi8=F$. The one-term list $(\sigma^{\otimes n})$ has span $\mathbb Cs$ and mass $F^n=2^{-\beta n}$; if $\eta\ge\beta$ it meets the hypothesis and (i) needs $n^{1+\epsilon}>1$ fixed terms out of one. **Correct.** (More generally MC forbids any list of fewer than $n^{1+\epsilon}$ terms with mass $\ge2^{-\eta n}$.)

(b) $L=\log_2(2t)\le(2+\epsilon)\log_2n+1$, $\log_2\frac1\pi\le\eta n$, so $J\ge(\beta-\eta)n-2L-2>0$ for large $n$ and [[S4552]] applies; $J^2/(8\beta L)$ decreases in $L$ (also through $J$), so using the upper bound on $L$ is legitimate, giving $t\ge(\frac{(\beta-\eta)^2}{8\beta(2+\epsilon)}-o(1))\frac{n^2}{\log_2n}$. **Correct.** The conclusion "counting alone does not forbid (i)" tacitly takes $\epsilon<1$: for $\epsilon\ge1$, $n^{1+\epsilon}\ge n^2$ may exceed the guaranteed length $n^2/\log n$, and lists of length between $n^2/\log n$ and $n^{1+\epsilon}$ with mass $\ge2^{-\eta n}$ would refute MC. See issue 3. Together with the above this is also why S43380 is not trivially false for small $\epsilon$: its short-list consequence is a theorem ([[S4552]]).

### (e) Remark 5 and the card descriptions

- Remark 5's sufficient condition is right in substance, but as written ("every signed Pauli fixes $O(n^{1+o(1)})$ terms") it is never satisfied: $g=I$ fixes every term, and by [[S4552]] such lists have $\Omega(n^2/\log n)$ terms. It needs "every signed Pauli $g\ne I$"; then any $g$ meeting (i) for large $n$ is $I$, which fails (ii). With that fix the refutation holds for every triple $(\epsilon,\eta,C)$, given lists for infinitely many $n$. Issue 2.
- Remark 5, "the crux of [[S4581]] and of MC is whether a list with no popular Pauli can capture $2^{-o(n)}$": for [[S4581]] the relevant mass is $\ge\frac12$, and a list with no popular Pauli is a sufficient, not a necessary, form of counterexample (one can also have popular Paulis that all fail (ii)). Heuristic overstatement. Issue 4.
- Neither card overclaims a proof; [[S43380]] is `stated`, [[S43381]] claims only the reduction.

### Issues (locations and suggested fixes)

1. **S43380 Description, first sentence**, "which is what iterating it needs"; same idea in README "Why no code appears", last sentence, and the Log line. Exponentially small mass is sufficient, not necessary: threshold $2^{-n^\theta}$ with $\theta>1-\epsilon$ already gives a superquadratic bound by the proof of Theorem 2. Fix: "which suffices for iterating it" and, optionally, a sentence noting the weaker variant.
2. **README Remark 5, first sentence, and S43380 Description, second paragraph, last sentence** ("in which every (signed) Pauli fixes $n^{1+o(1)}$ / $O(n^{1+o(1)})$ terms"). Literally vacuous because $g=I$ fixes all terms. Fix: "every signed Pauli $g\ne I$ fixes at most $n^{1+o(1)}$ terms".
3. **README Remark 4(b), last sentence** (and S43380 Description, "so counting does not rule out (i)"). Holds only for $\epsilon<1$. Fix: add "for $\epsilon<1$" (MC is an existence statement in $\epsilon$, so nothing is lost).
4. **README Remark 5, last sentence**, "the crux of [[S4581]] and of MC is ...". For [[S4581]] the mass is $\ge\frac12$, and no-popular-Pauli is only one way to fail. Fix: "a natural route to refuting MC is ...", and for [[S4581]] say mass $\ge\frac12$.
5. **S43380 Statement** (immutable; no change needed, record only). "list" is not defined in the card (the README allows repetitions) and "signed Pauli" is not said to be Hermitian. Both are harmless: the ledger convention (S4552, S4554) is signed Hermitian Paulis, and the set and list versions of MC are equivalent (deduplicate: same span and mass, and fixed counts only grow back). Could go in the Description.
6. **S43381 Description**, "$t>\frac{\eta n-O(1)}Cn^{1+\epsilon}$": the $O(1)$ is $b=\log_2\frac1{1-\delta^2}$, so write $O_\delta(1)$ or $b$. Optional.
7. **S43381 front matter**, `uses: [S0040, S4552, S4554]`: the proof needs only [[S0040]] and the standard measurement rule (Lemma 1 is self-contained); [[S4552]] and [[S4554]] are cited as context. Both are refereed, so effective status is unaffected; moving [[S4552]] to `related` would be more accurate. Optional.
8. **README Theorem 2**, "$\eta n\ge2b$ (so $j^*\ge0$)": $\eta n\ge b$ already gives $j^*\ge0$; the factor $2$ is what the last inequality $\frac{\eta n-b}C\ge\frac\eta{2C}n$ uses. Say so. Cosmetic.

### Justification

**[[S43381]]: Correct.** Lemma 1 is the standard Pauli-measurement rule with an exact count, and its span claim is linearity. Theorem 2's induction is exact: the thresholds keep the mass above $2^{-\eta n}$ for $j\le j^*$, MC applies with a uniform $n_0$, each step removes at least $n^{1+\epsilon}$ terms at a factor $2^{-C}$, and positivity of the mass at $j^*+1$ forces $t\ge1+(j^*+1)n^{1+\epsilon}>\frac\eta{2C}n^{2+\epsilon}$. The case $t>n^{2+\epsilon}$ is handled, repetitions are harmless, the $n$-threshold depends on $\delta$ only through $b$, and the conclusion (every $\delta\in[0,1)$, exponent $2+\epsilon/2$) implies the Statement of [[S41800]] (some $\delta\in(0,1)$, some exponent above $2$). Issues 6-8 are optional and do not touch the proof.

**[[S43380]]: Correct with minor fixes.** The Statement is well posed (all objects defined or standard in the ledger; $g=\pm I$ is excluded automatically by (i)-(ii) since the mass is positive). It is not trivially false: its forced consequence, that lists of fewer than $n^{1+\epsilon}$ terms have mass below $2^{-\eta n}$, is a theorem for $\epsilon<1$, $\eta<\beta$ by [[S4552]], and Remark 4(a) correctly forces $\eta<\beta$. It is not trivially true: by [[S43381]] it implies the open goal [[S41800]]. The Description's claims are right except issues 1 and 2 (an overstated necessity and a vacuous refutation criterion as worded), and issue 3 (an unstated $\epsilon<1$).

Verdicts: S43380 Correct with minor fixes; S43381 Correct.
