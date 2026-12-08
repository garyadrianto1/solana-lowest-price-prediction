import os

ENTRY_TEXT = "$53.96 — Dec 5's $52.97 low is the magnet: SOL slid from $70.47 this week and $56 will not hold it."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        probe_path = os.path.join(output_dir, ".write_probe")
        with open(probe_path, "w", encoding="utf-8") as probe:
            probe.write("")
        os.remove(probe_path)
    except OSError:
        output_dir = os.getcwd()
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        with open(output_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
