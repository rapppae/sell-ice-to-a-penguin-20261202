"""Entry for make.fun bounty "Sell Ice to a Penguin in One Line".
Entry text (revised v2): This isn't just ice, it's the coldest glacier cube in Antarctica, and it keeps your fish fresher, your igloo cooler, and your feet warm with the free heated coaster included.
Limit: Max 199 characters, one line. No trailing newline is written.
"""
import os
ENTRY = "This isn't just ice, it's the coldest glacier cube in Antarctica, and it keeps your fish fresher, your igloo cooler, and your feet warm with the free heated coaster included."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
