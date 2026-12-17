import os
from pathlib import Path

ENTRY = "You named me Pretty Fly for a Wi-Fi in 2019, never dusted me once, and only touch me when I die — so I die at every finale, just to feel your hand on my reset button."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
