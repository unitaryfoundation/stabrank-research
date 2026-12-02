# Literature watch, 2026-12-02: findings

Four web searches and three fetch agents. Everything below is second-hand unless marked: the fetch agents read the pages named and reported what the authors state; no Lean code was built and no proof was checked. Where an agent read only a machine summary of part of a page, that is said.

## 1. Fixed-error rank of $T$ powers (goal S41800): nothing new

No result beyond $\chi_\delta(T^{\otimes n})=\Omega(n^2/\log n)$ (Sinha and Lovitz, arXiv:2610.06819) was found. Both Lean repositories in item 2 say explicitly that they claim nothing about approximate rank. [[S41800]] is open as far as these searches show.

## 2. Exact rank: two Lean developments after Liu–Zhou

**(a) `github.com/jackryan225/exponential-stabilizer-rank`** (J. Ryan with AI collaborators, late November 2026, not peer reviewed, no arXiv number).
- Claim: for every vector $\psi$ on finitely many qubits that is not a stabilizer vector there is $c_\psi>0$ with $\chi(\psi^{\otimes n})\ge2^{c_\psi n}$ for all $n$. So the exact rank of tensor powers is at most $1$ or exponential. No value of $c$ is computed.
- Dependence: one hypothesis, the statement `matrix_spectral_plane` of the OpenAI preprint (existence of the planar price functions; convexity is not used). A second build imports OpenAI's own Lean proof of that statement. The README reports no `sorry` or extra axioms in its own files, and notes that OpenAI's catalogue marks its formalisation "review: status: unchecked".
- The Lean proof does not use the tripartite normal form of Bravyi, Fattal and Gottesman, nor gate injection.

**(b) `github.com/rajvardhan270/qudit-stabilizer-rank`** (prime-dimensional qudits, four qutrit magic orbits). Its exponential bounds are conditional on three axiomatised interfaces (Euclidean prices and the strict gap, a qudit tripartite price equivalence, Zariski density of Clifford gadgets). Unconditional parts: counting identities for the tripartite normal form over any field, and small rank and extent witnesses. It cites Labib and Russo, arXiv:2605.28586, for the earlier $m/\log m$ qutrit bounds.

**What this changes for the ledger.** The dichotomy itself is not new here: [[S0308]] and [[S0307]] (refereed) already transfer $c_T>0$ to every non-stabilizer state, and [[S41818]] (refereed) gives $c_\psi\ge120/19121$ for all of them. What is new is the dependency. The ledger's route to $c_T>0$ ([[S41570]]) passes through three statements of the OpenAI preprint ([[S41562]], [[S41563]], [[S41564]]), which are declared `proved` on a source check (`attacks/round65-exponent/liu-zhou-source-check.md`) and have no referee. Repository (a) claims a route that needs only one of them in a weaker form, and that one has a Lean proof upstream. If that holds up, $c_T>0$ rests on machine-checked input. **Correction (run 9, `attacks/auto-S41570-lean-route/README.md`):** a reading of the repository shows it uses all three ingredients; the extension and midpoint steps are proved inside its build from OpenAI's Lean library, and the planar prices are a stronger statement than [[S41562]], not a weaker one. It is the Liu–Zhou argument inside one Lean development, with the tripartite normal form replaced by an elementary lemma. This is a claim to referee, not a fact: someone must read the statement files and confirm that the Lean theorem says what the README says.

Neither repository gives an explicit exponent, so nothing here bears on [[S41810]].

## 3. Status of the OpenAI preprint

- `openai/math`, `lean/docs/379.md`: the Lean development covers prices for sites in finite-dimensional Euclidean space (a bit shared by two sites costs their distance; shared by a finite set, the normalised mean width of the hull; three sites, half the perimeter). The extension to infinite-dimensional Hilbert space is stated as not formalised.
- E. Anand, arXiv:2611.36285 (26 November 2026) uses the preprint's curvature theorem as an input and derives the asymptotic rank exponent $49/12$ of the five-cycle tensor. It reports no error and does not discuss the asymptotic rank conjecture.
- P. Vrana and J. Zuiddam, arXiv:2611.34664 (25 November 2026) prove that the asymptotic spectrum of complex $k$-tensors is path-connected, so the spectral values at a tensor fill the interval from asymptotic subrank to asymptotic rank. In the part read it does not engage the Euclidean preprint.
- No challenge to the preprint was found. No independent human verification was found either.

## 4. A method for robust exponential bounds in a neighbouring model

F. Wei, K.-W. Wu, Z. Liu, Z.-W. Liu, arXiv:2610.02172 (1 October 2026): for every fixed non-Gaussian pure state $\psi$ and every fixed $\delta<1$, the approximate (border) Gaussian rank of $\psi^{\otimes k}$ is at least $e^{c_\psi k}$, with explicit bases $343/243$ (a four-mode fermionic state) and $11/10$ (one photon). This is the exact analogue, for fermionic and bosonic Gaussian rank, of a strong form of [[S41800]].

Method, fermionic case: the matrix $F_p(\psi)$ whose columns are the degree-$p$ Majorana monomials applied to $\psi$. Its rank is the same number $C_{n,p}$ on every Gaussian state, because Gaussian unitaries act linearly on Majorana operators and so preserve the degree filtration. The target has $D\gg C$ orthonormal columns. Robustness is a Frobenius-norm argument (Eckart–Young), not continuity. The paper says its techniques do not extend directly to stabilizer rank and lists a stabilizer analogue as an open problem.

The implications for this project are worked out in `02-flattening-note.md`.

## Sources

- https://arxiv.org/abs/2610.06819
- https://github.com/jackryan225/exponential-stabilizer-rank
- https://github.com/rajvardhan270/qudit-stabilizer-rank
- https://github.com/openai/math/blob/main/lean/docs/379.md
- https://arxiv.org/abs/2611.36285
- https://arxiv.org/abs/2611.34664
- https://arxiv.org/abs/2610.02172
- https://arxiv.org/abs/2604.00766
