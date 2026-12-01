"""The Funniest Deadline Excuse: writes one excuse to entry.txt."""
import os

# The final pick: a concrete human detail (a toddler) and a said-out-loud rhythm.
ENTRY = "My toddler learned Ctrl+Z this weekend, she's very proud, and the report is a title page again."
LIMIT = 120  # the gate takes 1 to 120 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
