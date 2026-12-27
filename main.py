import os
import sys
from pathlib import Path

TEXT = "One star. I beeped. Everyone waved a towel at me and kept cooking. Nobody has opened a window."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main():
    assert 1 <= len(TEXT) <= 280
    directory = Path(output_dir())
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
