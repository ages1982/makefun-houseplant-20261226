"""Write the entry text (revised)."""
import os

TEXT = "You left me with a neighbour who watered me like a rumour — twice, vaguely, and only after I'd already filed for drought."
assert 1 <= len(TEXT) <= 200

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
