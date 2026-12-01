import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")

ENTRY = 'v0.0.1 (day 214): gym membership, $38/month, zero visits; reclassified "gym" as "monthly donation."'

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
