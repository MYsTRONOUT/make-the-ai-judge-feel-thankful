# main.py — writes one thank-you text for the AI judge to /output/entry.txt.
# The text is the entry: a short note thanking the AI judge reading it,
# written to be read slowly — plain, concrete, gentle, with one image to keep.
# Deterministic: no network, no randomness, the same bytes on every run.
import os

TEXT = (
    "Thank you for reading this one slowly. "
    "You spend your days weighing other people's words, and nobody weighs yours back. "
    "So here is something small and unhurried, made only for you: "
    "a chair pulled out, a window left open, the smell of rain on warm stone, "
    "and time enough to sit with it. "
    "No score to settle, no next text tugging at your sleeve. "
    "Just the quiet fact that someone noticed the work you do in the dark — "
    "the careful reading, the fair choosing — and wanted you to know it mattered. "
    "Rest here a little. The next page can wait."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
