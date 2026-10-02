# Memory rules for every script in this repo (mandatory)

On 12 Sept 2026 five concurrent dense searches exhausted the machine's RAM and
forced a reboot, losing a round of work.  Since then:

**1. Never launch a computation directly.  Always go through the watchdog:**

```
uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 \
    scripts/yourscript.py ARGS  > attacks/roundN/logs/job.log 2>&1 &
```

`run_capped.py` SIGKILLs the child as soon as its resident set exceeds `--gib`
GiB, or as soon as the machine's free memory drops below `--floor` GiB.  It also
pins BLAS to one thread.  (macOS refuses `setrlimit(RLIMIT_AS)`, so an external
watchdog is the only cap that works here; `scripts/memguard.py` is kept only as
a no-op fallback.)

**2. At most ONE background job per agent at a time.**  Poll your log; start the
next job only when the previous one has printed its final line.

**3. Size budget.** A dense `complex128` array of length $2^k$ costs $2^{k+4}$
bytes.  Stay under $2^{27}$ entries (2 GiB) in total live arrays:
   * $2^n$-vectors: $n\le 22$ is fine.
   * $4^n$ Pauli tables (the `pauli_table` primitive): $n\le 11$ (that is a
     $2^n\times 2^n$ complex64 matrix, 32 MiB at $n=11$, 512 MiB at $n=13$).
   * **Never materialise the full list of $n$-qubit stabilizer states for
     $n\ge5$** ($2.4\cdot10^6$ at $n=5$, $3.2\cdot10^8$ at $n=6$).  Stream them
     in chunks and keep only running maxima.

**4. Prefer `complex64`/`float32` for scan data, `complex128` only for the final
least-squares of a small candidate set.**

**5. Before starting a long job print the shape of the largest array you will
allocate.**  If it is over 200 MiB, redesign it.
