import os
from pathlib import Path


ENTRY = (
    "I loaded your robot, but the sleigh's GPS rerouted me to the toy warehouse, "
    "so I grabbed the first 'urgent' box: a singing toaster."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
