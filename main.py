"""Write the one-line review entry for make.fun."""

import os
from pathlib import Path

ENTRY = "Returns department ignored me after my knees started making popcorn noises every time I stood up, ★★☆☆☆."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    try:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
