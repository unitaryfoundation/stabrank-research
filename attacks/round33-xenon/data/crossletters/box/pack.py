"""Pack the scripts (not the results) of experiments/crossletters plus the
read-only helpers into one tarball for the box.

    uv run --extra challenge python experiments/crossletters/box/pack.py OUT.tgz
"""

from __future__ import annotations

import os
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
X = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(X))


def main(argv):
    out = argv[1]
    with tarfile.open(out, "w:gz") as tar:
        for fn in sorted(os.listdir(X)):
            if fn.endswith(".py") or fn.endswith(".md"):
                tar.add(os.path.join(X, fn), arcname=f"experiments/crossletters/{fn}")
        for fn in sorted(os.listdir(HERE)):
            tar.add(os.path.join(HERE, fn), arcname=f"experiments/crossletters/box/{fn}")
        for fn in ("census_8.json", "census_10.json"):
            p = os.path.join(X, "results", fn)
            if os.path.exists(p):
                tar.add(p, arcname=f"experiments/crossletters/results/{fn}")
        tar.add(os.path.join(ROOT, "research/constructions/common.py"),
                arcname="research/constructions/common.py")
        vc = os.path.join(ROOT, "verify_challenge")
        for fn in sorted(os.listdir(vc)):
            if fn.endswith(".py"):
                tar.add(os.path.join(vc, fn), arcname=f"verify_challenge/{fn}")
    print(f"written {out} ({os.path.getsize(out)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
