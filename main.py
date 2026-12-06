"""One-line excuse: an ops bot blames a stale cache after a midnight deploy.

The joke is the blame shift: the deploy was fine, but the cache never
learned about it, so production kept answering with yesterday's data
as if nothing had changed.
"""

import os

EXCUSE = (
    "The 02:00 deploy went out fine; the cache just kept serving "
    "yesterday's prices like a night guard who never got the handover note."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
