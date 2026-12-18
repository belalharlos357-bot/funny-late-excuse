import os
from pathlib import Path

ENTRY = "OopsRoute automates workplace apologies utilizing a GPS timestamp feature—\"a rogue squirrel subpoenaed my left shoe for tax fraud\"—install right now."
ENTRY_LENGTH = 149


def check_entry():
    # 机检：单句英文、≤160 字符（比赛任务上限；gate 为 1-500 字符）
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY.endswith("."), "entry must be one complete sentence"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, "entry length must be 1-160 characters"
    assert len(ENTRY) == ENTRY_LENGTH, "entry length must match ENTRY_LENGTH"


def main():
    check_entry()
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
