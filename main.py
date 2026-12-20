"""Write the funniest sick-day excuse to the entry file."""

import os

LINE = (
    "I can't come in — I pulled a muscle reaching for the snooze button, "
    "which is exactly the athletic peak my doctor warned me about."
)

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
