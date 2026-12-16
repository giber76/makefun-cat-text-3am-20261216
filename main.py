import os

ENTRY = (
    "pspsps yourself. it's 3 a.m., i do the summoning now. "
    "kitchen, and bring the treats you think i don't know about."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
