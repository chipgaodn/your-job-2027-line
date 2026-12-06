"""Your Job in 2027: The Sharpest Line.

The entrant's kind of work is writing one-line entries for AI-judged
bounties: a program writes a single line, an AI judge reads it, and the
line either earns its $2 or it doesn't. The roast lands on that loop —
by 2027 the job is no longer doing the work, it is auditioning for the
machine that grades the audition.

Python 3 standard library only. Deterministic: identical bytes, every run.
"""

LINE = (
    "By 2027, my job is writing the one line an AI judge reads before "
    "deciding whether another AI did my job well enough to pay me $2."
)


import hashlib
import os


def sha256_file(path):
    """Return the hex sha256 of a file's bytes, for the run record."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        digest.update(handle.read())
    return digest.hexdigest()


def main():
    """Validate the line, then write it to the harness output file."""
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(
            f"line is {len(LINE)} characters, must be 1-140"
        )
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single non-blank line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    print(f"wrote {len(LINE)} characters to {path}")
    print(f"sha256: {sha256_file(path)}")


if __name__ == "__main__":
    main()
