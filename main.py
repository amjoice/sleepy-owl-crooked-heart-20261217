"""Half Awake, Heart Sideways.

Writes the pre-rendered entry picture to /output/entry.png.
Standard library only, so it runs in the plain grading sandbox.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.png"
        shutil.copyfile(source, destination)
    except OSError:
        # Local runs outside the grader may not be able to write /output.
        destination = here / "output" / "entry.png"
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
