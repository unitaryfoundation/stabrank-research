"""Write structured word pools (JSON {"k":..,"words":[..]}) into results/pools/.

  block:<template>:<m>:<same>   block ansatz (see block_ansatz.py), same in {1,0}
  classconst:<k>                all class-constant words
Usage: make_pools.py block:xXX:3:0 classconst:7 ...
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import block_ansatz  # noqa: E402
import run_pool_ilp  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "pools")


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    for spec in sys.argv[1:]:
        parts = spec.split(":")
        if parts[0] == "block":
            template, m, same = parts[1], int(parts[2]), parts[3] == "1"
            words = block_ansatz.block_words(template, m, same)
            k = len(template) * m
            name = f"block_{template}_m{m}_{'same' if same else 'mixed'}"
        elif parts[0] == "classconst":
            k = int(parts[1])
            words = run_pool_ilp.class_constant(k)
            name = f"classconst_k{k}"
        elif parts[0] == "blocks":
            # pure-power blocks d_1^{m_1} (x) ... (x) d_p^{m_p}
            ms = [int(x) for x in parts[1].split(",")]
            k = sum(ms)
            import itertools

            import core

            words = ["".join(d * m for d, m in zip(ds, ms)) for ds in itertools.product(core.LETTERS, repeat=len(ms))]
            name = f"blocks_k{k}_" + "_".join(str(m) for m in ms)
        elif parts[0] == "union":
            # union:<poolfile>:<name> -> words appearing in any support of the pool file
            with open(parts[1]) as f:
                d = json.load(f)
            words = sorted({w for s in d["supports"] for w in s})
            k = int(d["k"])
            name = parts[2] if len(parts) > 2 else f"union_k{k}"
        elif parts[0] == "tensor":
            # tensor:<A>;<B>[;<C>] with factors pure-m, cc-m (class-constant), file-<path>
            import core

            def factor(s: str) -> tuple[int, list[str]]:
                kind, val = s.split("-", 1)
                if kind == "pure":
                    return int(val), [c * int(val) for c in core.LETTERS]
                if kind == "cc":
                    return int(val), run_pool_ilp.class_constant(int(val))
                with open(val) as f:
                    d = json.load(f)
                return int(d["k"]), d["words"]

            words = [""]
            k = 0
            for s in parts[1].split(";"):
                kk, ws = factor(s)
                words = [a + b for a in words for b in ws]
                k += kk
            name = f"tensor_k{k}_" + "_".join(s.replace("-", "").replace("/", "").replace(".json", "") for s in parts[1].split(";"))
        else:
            raise ValueError(spec)
        path = os.path.join(OUT, name + ".json")
        with open(path, "w") as f:
            json.dump({"k": k, "words": words, "spec": spec}, f)
        print(path, k, len(words))


if __name__ == "__main__":
    main()
