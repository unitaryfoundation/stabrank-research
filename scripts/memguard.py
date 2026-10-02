"""Hard memory cap for every research script in this repo.

Import FIRST, before numpy:

    import memguard   # noqa: F401   (caps this process at 2 GiB of address space)

or cap explicitly:  memguard.cap_gib(4).

Rationale: on 12 Sept 2026 five concurrent dense searches exhausted the machine's
RAM and forced a reboot.  RLIMIT_AS makes an over-allocating job die with
MemoryError instead of taking the laptop down.  Also pins BLAS to one thread so
that k concurrent jobs do not spawn k*P threads.
"""
import os
import resource

_DEFAULT_GIB = float(os.environ.get("MEMGUARD_GIB", "2"))


def cap_gib(gib=None):
    g = _DEFAULT_GIB if gib is None else float(gib)
    n = int(g * (1 << 30))
    soft, hard = resource.getrlimit(resource.RLIMIT_AS)
    if hard != resource.RLIM_INFINITY:
        n = min(n, hard)
    resource.setrlimit(resource.RLIMIT_AS, (n, hard))
    return n


for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")

cap_gib()
