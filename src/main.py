"""hojib: ansi diff."""
import sys

VERSION = "0.3.0"


def run(argv):
    """Check the inputs named in argv and return an exit code."""
    if not argv:
        print("usage: hojib FILE", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
