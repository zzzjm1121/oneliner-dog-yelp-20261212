import os
from pathlib import Path

LINE = "★★★★☆ Renewing despite fraud: he fake-throws the ball daily, charges me a bath for rolling in one (1) dead pigeon, and hogs the couch arm — but the warm laundry pile is reserved in my name."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
