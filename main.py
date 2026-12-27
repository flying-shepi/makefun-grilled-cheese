"""make.fun grilled-cheese contest entry: one concrete, cookable recipe in a single line."""

import os

MAX_CHARS = 200

# Final: exact blend, mayo outside, covered low-heat timings and the parmesan frico crust.
MESSAGE = (
    "Spread mayo outside 2 sourdough slices, fill with 50 g sharp cheddar and 30 g gruyere, "
    "cook covered on low 4 min, flip and press 3 min; dust the outside with grated parmesan "
    "for a crisp frico crust."
)


def main():
    length = len(MESSAGE)
    if length > MAX_CHARS:
        raise ValueError(f"MESSAGE is {length} characters; limit is {MAX_CHARS}")
    if "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("MESSAGE must stay on one line")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(MESSAGE)


if __name__ == "__main__":
    main()
