import os

# Pure telemetry: the percentage is calm, the elapsed time is the crack.
# Draft note: the update sounds routine until the day count lands.
# Ninety-nine percent promises the end is practically here already.
# The remaining slice turns out to contain the whole original job.
# Five minutes was the estimate, so day three needs no extra scolding.
# No feelings are named; the numbers quietly confess everything.
# A semicolon keeps it one sentence, like a real status feed.
TEXT = "Day 3 update: 99% complete; the remaining 1% is the five-minute task."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
