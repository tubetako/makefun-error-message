import os
from pathlib import Path

ENTRY = (
    "Error 0x0BAD: Sleep.exe crashed at 3 AM because your brain "
    "reopened a conversation from 2019 for urgent review."
)
MAX_CHARS = 180


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("./output")


def main() -> None:
    entry = ENTRY
    assert len(entry) <= MAX_CHARS
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
