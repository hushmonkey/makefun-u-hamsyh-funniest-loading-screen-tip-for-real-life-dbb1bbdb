import os

TIP = "Tip: fold the laundry now, or it becomes the chair's permanent resident."
LIMIT = 160


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TIP.strip()
    if not (1 <= len(text) <= LIMIT):
        raise ValueError(f"entry length {len(text)} outside gate 1..{LIMIT}")
    if len(text.split()) > 25:
        raise ValueError("entry exceeds 25 words")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
