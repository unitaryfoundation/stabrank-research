# Referee report on S46823

Referee: independent agent, 2026-12-07. Proof checked: `attacks/auto-S43021-rank-three-fidelity/01-agent-triples.md`, Section 2.2 (Theorem R3D, Corollary R3D'), with Corollary N1, Proposition U, Theorem PS.

## Summary

The card (rank three is a bounded problem) rests on Corollary R3D': (1) every unit $f$ with $\chi(f)\le3$ and $F(f)\le0.27$ is Clifford equivalent to $g\otimes|0\rangle^{\otimes(n-64)}$; (2) either $\mu_3=3/11$ or $\mu_3$ is attained on a bounded number of qubits. Taking S46820 (Corollary N1), S46822 (Theorem PS) and S43190 as given, I find both parts proved. Theorem R3D as literally stated has a defect in its "otherwise" clause (it also catches the cases where the smallness hypotheses $3\epsilon_1<1$ or $\frac{11}3\epsilon_2<1$ fail, which case 3 does not cover); this does not affect the corollary, where both hypotheses hold, but the proof file should be fixed. All constants recompute.

Caveat on the card text: this session had no file-listing tool and the card file name could not be guessed, so I checked the statement against the candidate text in Section 4 of `01-agent-triples.md` and the phrase "on $n\ge64$ qubits" quoted in my brief. The coordinator should confirm the card's Statement says the same (see Required fixes).

## Checks

**C1. Exhaustiveness of the three cases.** Label so that $d_{12}=\min_{i<j}d_{ij}$. If $d_{12}\ge D$: case 1. If $d_{12}\le D-1$ and $d_{13},d_{23}\ge D'$: case 2. Otherwise, *provided the smallness hypotheses hold*, $d_{12}\le D-1$ and $\min(d_{13},d_{23})\le D'-1$, which is exactly what the proof of case 3 uses. So the cases are exhaustive in the geometric sense. But "otherwise" in the statement also contains (a) $d_{12}\ge D$ with $3\epsilon_1\ge1$ and (b) case 2 geometry with $\frac{11}3\epsilon_2\ge1$. In (a) the conclusion $N\le D+D'$ is not covered by the proof, and is not expected to hold (e.g. $D=D'=1$ and three pairwise far states such as $|0^m\rangle,|{+}^m\rangle,|{+i}^m\rangle$, where Corollary N1 gives only $N\le 2m+2$ and nothing forces $N\le2$). Fix: make $3\epsilon_1<1$ and $\frac{11}3\epsilon_2<1$ standing hypotheses of the theorem. Harmless for Corollary R3D' (both hold at $D=14$, $D'=50$, and part 2 uses $D=14$ with $D'$ large).

**C2. Case 1 via PS.** Clusters are singletons $\{i\}$ with centre $\Lambda_i=L_i$, so $R=0$. Mutual centre distance $d_{ij}\ge d_{12}\ge D$ by minimality of $d_{12}$. Minimality of the decomposition gives $c_i\ne0$, so each $f_a=c_is_i\ne0$ and $F_a=1$. Then $k=3$, $K=k2^R=3$, $\epsilon=3\cdot2^{-D/2}=\epsilon_1$, $h=(1+1+1)^{-1}=\frac13$. PS needs $\epsilon<h$, i.e. $3\epsilon_1<1$, assumed. Bound $h(1-\epsilon/h)^2/(1+\epsilon)=\frac{(1-3\epsilon_1)^2}{3(1+\epsilon_1)}$. Matches.

**C3. Case 2 via PS.** Clusters $C_1=\{1,2\}$ with centre $\Lambda_1=L_1$ and $C_2=\{3\}$ with centre $L_3$. Radius: $d(L_1,L_1)=0$, $d(L_1,L_2)=d_{12}\le D-1$, so $R=D-1$ is an admissible radius (PS only needs an upper bound). Separation: $d(\Lambda_1,\Lambda_2)=d_{13}\ge D'$ (only $d_{13}$ is used; $d_{23}\ge D'$ is needed only so that case 3 is the complement). $K=3\cdot2^{D-1}$, $\epsilon=3\cdot2^{D-1}2^{-D'/2}=\epsilon_2$. Cluster vectors: $c_1s_1+c_2s_2\ne0$, since otherwise $f=c_3s_3$ has rank $1<3$; it has rank $\le2$, so $F_{12}\ge\frac38$ by S43190 (which holds for every nonzero rank-$\le2$ vector on any $n$). $c_3s_3\ne0$ and $F=1$. So $h=(F_{12}^{-1}+1)^{-1}\ge(\frac83+1)^{-1}=\frac3{11}$. Monotonicity: $h(1-\epsilon/h)^2/(1+\epsilon)=\frac{(h-\epsilon)^2}{h(1+\epsilon)}$ and $\frac{d}{dh}\frac{(h-\epsilon)^2}h=\frac{(h-\epsilon)(h+\epsilon)}{h^2}>0$ for $h>\epsilon$. The PS hypothesis $\epsilon<h$ follows from $\epsilon_2<\frac3{11}\le h$. Hence $F\ge\frac3{11}\frac{(1-\frac{11}3\epsilon_2)^2}{1+\epsilon_2}$. Matches.

**C4. Constants at $D=14$, $D'=50$ (exact arithmetic).** $\epsilon_1=3\cdot2^{-7}=\frac3{128}$, $3\epsilon_1=\frac9{128}<1$. Case 1 bound $=\frac{(119/128)^2}{3\cdot131/128}=\frac{14161}{128\cdot393}=\frac{14161}{50304}=0.281509\ldots$ Matches $0.28151$. $\epsilon_2=3\cdot2^{13}\cdot2^{-25}=\frac3{4096}=0.000732$, $\frac{11}3\epsilon_2=\frac{11}{4096}<1$. Case 2 bound $=\frac3{11}\cdot\frac{(4085/4096)^2}{4099/4096}=\frac3{11}\cdot\frac{4085^2}{4096\cdot4099}=\frac3{11}\cdot0.993908\ldots=0.271066\ldots$ Matches $0.27107$ (the file's intermediate $0.99731=4085/4096$ and $0.99391$ also match). Both strictly exceed $0.27$, so a vector with $F\le0.27$ is in neither case 1 nor case 2.

**C5. Case 3 and the qubit count.** In case 3, $d_{12}\le D-1$ and $d_{13}\le D'-1$ or $d_{23}\le D'-1$. Corollary N1 (S46820) applied to the triple with base $s_1$ gives $N\le d_{12}+d_{13}+2$; applied with base $s_2$ (i.e. to the relabelled triple $(s_2,s_1,s_3)$, which S46820 allows since it holds for any ordered triple) gives $N\le d_{21}+d_{23}+2$. In both, $N\le(D-1)+(D'-1)+2=D+D'$, so $N\le64$. Consistency with N1's formula: $N=|X|+|Y|+|W|+\min(|R|,2)\le d_{12}+d_{13}+2$ since $d_{12}+d_{13}=|X|+|Y|+2|W|$. The reduced vector $g$ is a combination of the three restricted stabilizer states (all three states carry $|0\rangle$ on the discarded qubits), so $\chi(g)\le3$ and $\|g\|=\|f\|$; $F(f)=F(g)$ by (P0).

**C6. Part 1 of the corollary.** Unit $f$ with $\chi(f)\le3$ and $F(f)\le0.27$: $\chi(f)\ne0$ (unit), $\chi(f)\notin\{1,2\}$ since then $F\ge\frac38$ (S43190), so $\chi(f)=3$; take a minimal decomposition and label it. Cases 1 and 2 are excluded by C4, so case 3 holds with $N\le64$. To write $f\sim g\otimes|0\rangle^{\otimes(n-64)}$ with $g$ on exactly 64 qubits one moves $64-N$ of the padding qubits into $g$, which needs $n\ge64$. For $n<64$ the claim is vacuous in content ($f$ already lives on fewer than 64 qubits) but the displayed formula is meaningless; the card's phrase "on $n\ge64$ qubits" (as quoted in my brief) handles this correctly. If the card instead says "$g$ on at most $\min(n,64)$ qubits" that is also correct.

**C7. Part 2 of the corollary.** Suppose $\mu_3<\frac3{11}$ and set $\theta=\frac12(\mu_3+\frac3{11})\in(\mu_3,\frac3{11})$. At $D=14$ the case 1 bound is $0.2815>\frac3{11}>\theta$ (and $3\epsilon_1<1$). The case 2 bound tends to $\frac3{11}>\theta$ as $D'\to\infty$, so some finite $D'$ makes it exceed $\theta$ (with $\frac{11}3\epsilon_2<1$). Then every unit $f$ with $\chi(f)\le3$ and $F(f)<\theta$ has $\chi(f)=3$ and is in case 3, so $F(f)=F(g)$ with $g$ a unit vector of rank $\le3$ on $N_0:=D+D'$ qubits (padding by $|0\rangle$ when $n<N_0$ or $N<N_0$; (P0) keeps $F$, and rank does not increase). Since $\mu_3<\theta$, $\mu_3=\inf\{F(g):g\in\mathcal S_{N_0}\}$, where $\mathcal S_{N_0}$ is the set of unit vectors of rank $\le3$ on $N_0$ qubits ($\ge$ because $\mathcal S_{N_0}$ is part of the set defining $\mu_3$, $\le$ by the reduction).
- Compactness: on $N_0$ qubits there are finitely many stabilizer states up to phase, and phases are absorbed into coefficients, so $\mathcal S_{N_0}=\bigcup_{\{s_1,s_2,s_3\}}\{v\in\mathrm{span}(s_1,s_2,s_3):\|v\|=1\}$, a finite union of unit spheres of subspaces of dimension $\le3$, hence compact. (Rank $\le3$ allows repeated or fewer terms; these are the spans of fewer states, included in the union.)
- Continuity: on unit vectors $F(v)=\max_\phi|\langle\phi|v\rangle|^2$ is a maximum of finitely many continuous functions, so continuous.
- Hence the infimum over $\mathcal S_{N_0}$ is attained at some $g^*$ with $F(g^*)=\mu_3$. The infimum over all $n$ is attained because it equals the infimum over the single compact set $\mathcal S_{N_0}$. Correct. ("Bounded number of qubits" here means $N_0=14+D'(\mu_3)$, which depends on the unknown $\mu_3$; the statement says only "bounded", which is accurate. By part 1 one can in fact take $N_0=64$ whenever $\mu_3<0.27$, but not for $\mu_3\in[0.27,\frac3{11})$.)


## Problems

- P1 (minor, proof file only). Theorem R3D's "otherwise" clause includes the cases where $3\epsilon_1\ge1$ or $\frac{11}3\epsilon_2\ge1$; the proof of case 3 does not cover them (C1). The corollary never uses those cases, so the card statement is unaffected.
- P2 (minor). Part 1's display $g\otimes|0\rangle^{\otimes(n-64)}$ needs $n\ge64$ (C6). Fine if the card says "on $n\ge64$ qubits", as my brief quotes it.
- P3 (presentation). The proof of part 2 does not say why $g$ has rank $\le3$ or how vectors on $n<N_0$ qubits are handled; both are one line (C5, C7).
- P4 (process). I could not open the card file itself (no file-listing tool in this session); my comparison is against the candidate statement in Section 4 of `01-agent-triples.md` and the phrase quoted in the brief.

## Required fixes

1. In `01-agent-triples.md`, Theorem R3D: make $3\epsilon_1<1$ and $\frac{11}3\epsilon_2<1$ standing hypotheses (or restrict "otherwise" to "$d_{12}\le D-1$ and $\min(d_{13},d_{23})\le D'-1$"). If the card's Statement quotes Theorem R3D with the same "otherwise", it must be superseded; if it states only Corollary R3D' (as the Section 4 candidate does), no card change.
2. Coordinator: confirm the card's Statement restricts part 1 to $n\ge64$ (or says "$g$ on at most $\min(n,64)$ qubits").

## Optional fixes

- Part 2: add "the reduced $g$ is a combination of the three restricted states, so $\chi(g)\le3$; vectors on fewer than $N_0$ qubits are padded by (P0)".
- Case 2 needs only $d_{13}\ge D'$ for PS; say that $d_{23}\ge D'$ is there so that case 3 is the complement.
- Note that part 2 can take $N_0=64$ when $\mu_3<0.27$ (from part 1), and that otherwise $N_0$ depends on $\frac3{11}-\mu_3$.
- Cite PS's radius as an upper bound ($R=D-1$, not $R=d_{12}$), to match $\epsilon_2$.

## Novelty

I know of no published fidelity floor or finiteness reduction for stabilizer rank three; the literature (Bravyi et al. on extent and fidelity, the aligned-state multiplicativity results) treats products and alignment, not low-rank floors. The result is a straightforward combination of the triple normal form (S46820), the parallel-sum bound (S46822) and the rank-two floor (S43190); its content is that the only infinite family is the separated one, whose limit is $\frac3{11}$. Modest but genuinely new as far as I can tell; it settles nothing about $\mu_3$ itself.

## Verdict

The card statement (Corollary R3D': part 1 with $D=14$, $D'=50$, $N\le64$ on $n\ge64$ qubits; part 2 the dichotomy with attainment) is proved, given S46820, S46822 and S43190. The defect of Theorem R3D's "otherwise" clause is fixable and is not used.

Verdict: Correct
