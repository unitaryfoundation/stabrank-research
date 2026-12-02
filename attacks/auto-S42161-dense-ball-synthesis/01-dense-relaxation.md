# 01. Dense ball-supported states suffice; the positive (AND-gadget) model

Agent B, 2026-12-02. Proofs for the cards S42084-S42088 (see the README for the map).

Notation. $\rho=\alpha\theta=0.1973598\ldots$, $t=t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor\le\rho K$,
$B(K,r)=\{x\in\mathbb F_2^K:|x|\le r\}$, $L_w=\{|x|=w\}$, $h=h_2$. "Output" means: the output,
up to a nonzero scalar, of a circuit of Clifford gates, stabilizer ancillas and Pauli
postselections applied to $|T\rangle^{\otimes n}$ (the model of S42161 and S42164).
$h(\rho)=0.716616\ldots$ (S42163 writes $\beta=0.71661\ldots$).

## Proposition A (dense relaxation; card S42085, reduction into S41810)

Let $\varepsilon\ge0$, $\tau>0$. Suppose that for all large even $K$ and every $w\le t_K$ there is a
vector $\phi_{K,w}$ on $K$ qubits with
(i) $\mathrm{supp}\,\phi_{K,w}\subseteq B(K,t_K)$,
(ii) $|\mathrm{supp}\,\phi_{K,w}\cap L_w|\ge2^{-\varepsilon K-o(K)}|L_w|$,
(iii) $\phi_{K,w}$ a sum of $2^{o(K)}$ outputs on $n_K\le\tau K+o(K)$ copies of $|T\rangle$.
Then $c_T\ge(0.02298134-\varepsilon)/\tau$.

*Proof.* Fix $K$, $w$ and write $D=\mathrm{supp}\,\phi_{K,w}\cap L_w$, $p=|D|/|L_w|$. The symmetric
group $S_K$ acts transitively on $L_w$, so for a uniform random permutation $\pi$ and a fixed
$y\in L_w$, $\Pr[y\in\pi(D)]=p$. With $N_w=\lceil K/p\rceil$ independent permutations,
$\Pr[y\notin\bigcup_j\pi_j(D)]\le(1-p)^{N_w}\le e^{-K}$, and a union bound over the at most
$2^K$ points of $L_w$ leaves positive probability that every point of $L_w$ is covered
($2^Ke^{-K}<1$). Fix such $\pi_{w,1},\dots,\pi_{w,N_w}$ for each $w\le t$.

Let $P_\pi$ be the qubit permutation (a product of SWAPs, Clifford) and put
$\psi=\sum_{w\le t}\sum_{j\le N_w}c_{w,j}P_{\pi_{w,j}}\phi_{K,w}$ with complex $c_{w,j}$.
Permutations preserve weight, so $\mathrm{supp}\,\psi\subseteq B(K,t)$ and
$|\mathrm{supp}\,\psi|\le|B(K,t)|\le2^{h(t/K)K}\le2^{h(\rho)K}$ ($t/K\le\rho<\frac12$, $h$
increasing on $[0,\frac12]$). For $y\in B(K,t)$, $\langle y|\psi\rangle$ is a linear form in the
$c_{w,j}$; it is not identically zero, because $y\in\pi_{|y|,j}(D)$ for some $j$ and then the
coefficient of $c_{|y|,j}$ is $\langle\pi^{-1}_{|y|,j}y|\phi_{K,|y|}\rangle\ne0$. Choosing the $c$
outside the finitely many hyperplanes where one of these forms vanishes makes
$\langle y|\psi\rangle\ne0$ on all of $B(K,t)$. So $\psi$ satisfies the hypotheses of S42163
($\beta=h(\rho)$), and $\log_2\chi(\psi)\ge0.02298134K-O(\log K)$.

On the other side, each $P_\pi\phi_{K,w}$ is a sum of $2^{o(K)}$ outputs on $n_K$ copies
(append the SWAPs to each circuit), each of rank at most $\chi(T^{\otimes n_K})$, because
postselected stabilizer circuits send stabilizer states to multiples of stabilizer states or to
$0$ (as in S42164). The number of summands is at most
$(t+1)\max_wN_w\,2^{o(K)}\le2^{\varepsilon K+o(K)}$ by (ii). Hence
$\log_2\chi(T^{\otimes n_K})\ge(0.02298134-\varepsilon)K-o(K)$. In particular $n_K\to\infty$
when $\varepsilon<0.02298134$ (otherwise the claim is empty), and with $n_K\le\tau K+o(K)$ and
$c_T=\lim_n n^{-1}\log_2\chi(T^{\otimes n})$ (S0300), $c_T\ge(0.02298134-\varepsilon)/\tau$. $\square$

With $\varepsilon=0$ this is S42164 for ball-supported states, with every layer only
exponentially-in-$o(K)$ densely filled; with $\varepsilon>0$ it trades density for exponent.
Reaching S41810 needs $0.02298134-\varepsilon>0.014\,\tau$, e.g. $\tau=1$, $\varepsilon<0.00898$.
