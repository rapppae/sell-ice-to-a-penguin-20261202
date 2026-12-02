"""Entry for make.fun bounty "Sell Ice to a Penguin in One Line".
Entry text (revised v2): This ice is hand-chilled Antarctic glacier, colder than your igloo, and it comes with a free heated footrest so your feet stay warm while your drink stays freezing.
Limit: Max 199 characters, one line. No trailing newline is written.
"""
import os
ENTRY = "This ice is hand-chilled Antarctic glacier, colder than your igloo, and it comes with a free heated footrest so your feet stay warm while your drink stays freezing."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
