"""Solana lowest-price call for the next 24 hours.

Writes the entry line to entry.txt in the output directory.
"""

import os

ENTRY = "$55.54 \u2014 Dec 4 flushed 16% in one day; half that move from $60.37 breaks the $58.54 shelf and stops nobody until the Dec 5 lows."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.getcwd()
    else:
        _probe_path = os.path.join(out_dir, ".write-probe.tmp")
        try:
            with open(_probe_path, "w", encoding="utf-8") as _probe_file:
                _probe_file.write("probe")
            os.remove(_probe_path)
        except OSError:
            out_dir = os.getcwd()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
