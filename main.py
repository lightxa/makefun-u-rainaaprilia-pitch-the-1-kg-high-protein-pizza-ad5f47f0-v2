"""One-kilo high-protein pizza pitch entry.

Writes the pitch text for the 1 kg high-protein pizza competition to
``entry.txt`` inside the output directory chosen by the environment.
The text is a single fixed paragraph of at most 600 characters.
"""

PITCH = (
    "One kilo of pizza, one tray, dinner for four, cheaper than a single "
    "takeaway. The dough is flour and cottage cheese, no yeast wait: 300 "
    "grams of flour, 250 of cottage cheese, 150 of mozzarella, 200 of "
    "spiced turkey mince, and the kilo lands near 130 grams of protein, "
    "over 30 a quarter. The crust blisters, the cheese bubbles brown, the "
    "turkey crisps in garlicky sauce. One tray, one home oven at 220 "
    "degrees, fifteen minutes from raw to table. No protein powder, no "
    "special flour, nothing the supermarket does not sell. Cut it in big "
    "squares and eat like it is Friday night, protein target sorted."
)


def check_pitch(text):
    """Validate the pitch against the competition gate.

    The gate requires UTF-8 text of 1 to 600 characters that is not
    only whitespace. Returns the text unchanged when it passes.
    """
    if not isinstance(text, str):
        raise TypeError("pitch must be a string")
    if not text.strip():
        raise ValueError("pitch must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single paragraph without newlines")
    if not 1 <= len(text) <= 600:
        raise ValueError("pitch must be between 1 and 600 characters")
    text.encode("utf-8")
    return text


import os


def resolve_output_dir():
    """Pick the output directory from the environment.

    OUTPUT_DIR wins, then MAKEFUN_OUTPUT_DIR, then /output.
    """
    return (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )


def main():
    """Validate the pitch and write it to entry.txt."""
    text = check_pitch(PITCH)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print("wrote {} ({} characters)".format(target, len(text)))


if __name__ == "__main__":
    main()
