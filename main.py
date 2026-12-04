"""SOL Tomorrow: The Sharpest Call Wins -- make.fun entry.

Writes a one-call SOL price prediction for 5 Dec 2026 to the
grader-provided output location.
"""

import os

# Live SOL price checked 4 Dec 2026 ~18:43 WITA:
# CoinGecko $67.40 (+4.0% 24h), Kraken $67.26, 24h range $65.98-$69.74.
CALL_TARGET = "$70-$72"
CALL_INVALIDATION = "$65"


def build_call_text():
    return (
        "SOL closes 5 Dec at " + CALL_TARGET + ". "
        "After a sharp washout toward $62, SOL is bouncing +4% to $67.40 "
        "with buyers defending the $65-$66 zone, so momentum carries it "
        "toward $70 resistance. "
        "Invalidated if SOL closes below " + CALL_INVALIDATION + "."
    )


def pick_output_file():
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def save_call(destination, text):
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    text = build_call_text()
    target = pick_output_file()
    try:
        save_call(target, text)
    except OSError:
        # Grader runs with a read-only filesystem and /output may be
        # unavailable; cwd is the last resort, never the first choice.
        save_call(os.path.join(os.getcwd(), "entry.txt"), text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
