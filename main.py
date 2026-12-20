import os

# A bug-report subject line an ordinary reader gets in one breath: the
# reporter caused it, never noticed, and the turn lands on the last
# words ("to cancel it"). No tech in-joke, no second sentence, concrete
# everyday blunder. Well under the 200-character gate.
ENTRY = (
    "[BUG] All email sends twice since I clicked Send, panicked, "
    "and clicked Send again to cancel it"
)


def main():
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
