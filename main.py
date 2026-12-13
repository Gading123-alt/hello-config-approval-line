import os
from pathlib import Path

ENTRY = (
    "I only added 400 lines because Priya whispered 'make it configurable' "
    "at 9:04; hello.yaml (approver: priya) now retries 3x, pages her at "
    "3 a.m., and will not print hello without her written approval."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
