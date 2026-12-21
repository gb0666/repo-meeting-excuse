import os

# Funniest excuse for missing a meeting, within 150 chars.
ENTRY = "Sorry I missed the meeting; my calendar invited me, but my courage declined."

def main():
    assert "\n" not in ENTRY and 0 < len(ENTRY) <= 150
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
