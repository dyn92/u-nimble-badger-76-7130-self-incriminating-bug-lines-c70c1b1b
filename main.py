import os

# Subject-line craft notes, second pass:
# - Open with the bug-report tag so the format reads instantly.
# - The symptom is mundane: duplicate email, no jargon anywhere.
# - The cause is the reporter's own panic, confessed without noticing.
# - The final three words flip "cancel" into the actual trigger.
# - One breath, one sentence, no trailing explanation needed.
# - Length check: the line sits far below the 200-character gate.
SUBJECT = "[BUG] All email sends twice since I clicked Send, panicked, "
PUNCHLINE = "and clicked Send again to cancel it"
ENTRY = SUBJECT + PUNCHLINE


def write_entry():
    # Guard the gate before writing: one line, bounded, non-blank.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return target


if __name__ == "__main__":
    write_entry()
