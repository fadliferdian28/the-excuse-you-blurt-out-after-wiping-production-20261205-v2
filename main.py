# One line, one write: the excuse is fixed text, so the program's only job
# is to put that exact line into entry.txt, byte for byte, every run.
import os

LINE = "Okay, I saw the red banner. I assumed it was a theme.\n"


# The output directory comes from the harness; falling back to /output keeps
# a local run honest without changing what the graded run writes.
def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
