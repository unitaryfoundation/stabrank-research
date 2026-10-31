# Referee R35 (round 37)

Cards: S0365, S0366. Proof pointer read: `attacks/round37-referee/referee-R25.md`, its notes on these two cards and the rows that name them; the notes on the other four cards of R25 were on screen but play no part here. Private directories not opened. No History of a batch card read before these verdicts. I am not the author of the R25 notes. Every step below was re-derived, including the two lemmas S0363 and S0364 that the notes rest on.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0365 | Correct | yes | Caps $d_L\le5-3=2$, $d_R\le5-4=1$ from S0363 and its swap; floors $\ge1$ from S0364 and its swap; S0337 then gives largest $c=\max(d_L/6,d_R/3)=\frac13$. Tested on an explicit five-term decomposition. |
| S0366 | Correct | yes | Difference $\ge1$ from S0364 and S0363 swapped to $(b,3)$; $\le2$ from S0350 and $\gamma(3,2)=2$. $h(k)=k+1+D_k$ gives $\delta=2\lambda(3)-1$; $\lambda(3)\le\frac56$ gives $\delta\le\frac23$. |

## 2. Clauses that stand

Both cards are Correct, so nothing is listed. S0365 is conditional on the `proved` computation S0372, S0366 on no computation in substance (notes).

## 3. `uses` corrections

- **S0365:** add S0318 ($\gamma(1,6)=3$ in the cap on the left). Nothing to remove. Optional: S0323 may be replaced by S0319 (note 6).
- **S0366:** add S0318 ($\gamma(3,2)=2$). Add S0337 if `uses` is to list definitions directly, since the proof speaks of drops; it is already reached through S0363. Nothing to remove.

## 4. Notes

**S0365.**
1. Swap: exchanging registers is a qubit permutation $P$, a Clifford, with $P\psi_{a,b}=\psi_{b,a}$. $P\Pi P^{-1}$ is the Pauli projector with $u_L,u_R$ exchanged, and $\dim\mathrm{span}$ is unchanged. So optimality and drops pass over, and $\gamma(a,b)=\gamma(b,a)$.
2. Cap re-derived: for $i,j\in\mathrm{supp}\,u_L$ and $x_i=x_j=0$, $(Q\psi)(x)$ is a phase times $\psi(x+u)$, and $x+u$ has two ones in $L$, so $\langle00|_{ij}\Pi\psi=\frac12\psi_{a-2,b}$ with no condition on $u_R$. A basis of $\{\Pi s\}$, restricted, gives $\gamma(a-2,b)\le|T|-$ drop. So a triple heavy on both sides obeys both caps.
3. Floor re-derived at $(3,6)$ and $(6,3)$: if no term has an $X$-direction on $R$ (on $L$), every term is a product with a basis state and $|T|\ge6\cdot2=12$ (resp. $3\cdot3=9$), against $|T|=5$. S0316 makes $|u_R|,|u_L|$ even, and the opposite sign annihilates the term, so drop $\ge1$.
4. Separability, with $c>0$ as S0337 defines it: $c=\frac13$ is met by R-drop $1\ge3c$; $c>\frac13$ needs L-drop $>2$ or R-drop $>1$, both capped. The triple set is finite, so largest drops exist.
5. Test: with $w=\delta_{3,1}$, $e=|111\rangle$, $o=|000\rangle$, $p=w+e$, $m=w-e$, the identity $\psi_{3,6}=\frac12(p\otimes p\otimes o+p\otimes o\otimes p+m\otimes m\otimes o+m\otimes o\otimes m)-e\otimes(e\otimes o+o\otimes e)$ has five stabilizer terms. $Q=X_1X_2$, $\epsilon=-1$ kills the two $p$ terms and sends $m,e$ to multiples of $|001\rangle-|111\rangle$; the images span dimension $3$, so L-drop $2$. $Q=X_4\cdots X_9$, $\epsilon=-1$ kills the last term: R-drop $\ge1$. Consistent with every clause.
6. Dependencies: $\gamma(3,6)\le5$ is S0319 at $k=1,l=2$ (the identity above), no computation; $\gamma(3,6)\ge\gamma(3,4)+1=5$ follows from S0363, S0364. So S0372 is the only computation needed.

**S0366.**
1. For $b\ge3$: S0364 applies at $(3,b)$, S0363 at $(b,3)$ with $b-2\ge1$, so the convention $\gamma(0,\cdot)=0$ is not touched. Then $1\le$ drop $\le\gamma(3,b)-\gamma(b-2,3)$.
2. Upper bound: $\psi_{3,b}=\psi_{3,b-2}\otimes|00\rangle+\psi_{3,2}$ placed on the other columns, which is S0350's subadditivity, and $\gamma(3,2)=2$ (S0318).
3. Density: $d_j\in\{1,2\}$ for $j\ge2$ as $b=2j\ge4$, so $h(k)=2+(k-1)+D_k$ and $D_k/k=h(k)/k-1-1/k\to2\lambda(3)-1$ along $b=2k$, since $\lambda(3)$ exists (S0350).
4. The index $k=1$ involves $\gamma(3,0)$, which S0301 does not define. One index, so the density does not change on any reading.
5. $\lambda(3)=\inf_b\gamma(3,b)/b\le\gamma(3,6)/6\le\frac56$ needs only S0319 at $(1,2)$. So no step of the proof uses a computation, though S0350 carries computation cards in its `uses` for other clauses.
6. The Description's differences $1,2,2,1$ use computed values; they are not sealed and agree with S0318, S0321, S0372, S0323.

## 5. Flags outside the batch

- S0366 closes cells of S0339: $\gamma(3,7)\ge\gamma(3,5)+1=6$, $\gamma(3,8)\ge\gamma(3,6)+1=6$, $\gamma(3,9)\ge7$, given S0323. So "smallest open cells" in S0339's Description and S0350's sealed Statement are stale; $(3,10)$ is not reached.
- S0323's lower bound at $(3,6)$ has a short second proof from S0372, S0363, S0364 (S0365 note 6). The $(3,5)$ bound does not follow this way.
- S0365 rests on S0372, which is `proved` with private proofs and no referee.
- S0337 uses $Q_{u,v}$ without defining it; I read the Hermitian Pauli with $X$-part $u$ and $Z$-part $v$. No clause depends on the phase.
