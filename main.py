import os

ENTRY = (
    "It works on my machine because my machine signed my terms: one "
    "undocumented environment variable, a cache from March, three "
    "locally patched dependencies, and it has seen things it will "
    "never testify about."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
