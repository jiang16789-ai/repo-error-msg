"""Emit the entry: one error message for an everyday human problem.

The whole entry is the single line below; the judge reads it verbatim, so the
program writes it and nothing else. MAKEFUN_OUTPUT_DIR keeps the same file
runnable on this machine while the grader hands in its own /output mount.
"""
import os

LINE = (
    "ERR_PHONE_IN_HAND: You used your phone's flashlight to search for your "
    "phone; the request timed out after 4 minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
