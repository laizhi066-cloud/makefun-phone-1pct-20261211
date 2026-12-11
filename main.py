"""Phone Dies at 1% entry: one line, written to /output/entry.txt."""
from pathlib import Path

# One line, 112 chars; the bounty requires a single funny line about the
# moment a phone dies at 1% battery: the panic must feel lived-in, the turn
# unexpected, the wording tight enough to land in one breath.
ENTRY = "At 1% my phone dimmed the screen, killed the Wi-Fi, and whispered 'good luck' in a font I had never seen before."

def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") != 1:
        raise ValueError("entry must be one sentence")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
