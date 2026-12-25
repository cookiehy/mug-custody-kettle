"""Empty mug, 3 PM: the refill text.

The mug sounds wronged, not just thirsty: the plant got watered twice
and the keyboard drank its coffee, so the refill plea ends with a
custody threat over the kettle. The line is 136 characters, under the
159-character limit, with the time, the grievance and the threat all
landing in one breath.
"""

import os
from pathlib import Path

LINE = (
    "3 PM, still empty. The plant's been watered twice and your keyboard "
    "drank my coffee — refill me before I file for custody of the kettle."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
