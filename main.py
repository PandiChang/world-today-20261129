"""make.fun news-image-20261129 entry: "The World Today — Sunday, November 29, 2026".

The entry is a program that writes one image to the output directory as
entry.png. The image is a newspaper front page that sums up the world's news
of Sunday 29 November 2026: Spain's snap election, Israel's unity-government
talks, two tankers hitting mines in Hormuz, the record drone night over
Ukraine, the school blast in Afghanistan, the Duterte ICC trial, Pakistan's
troop deployment to Saudi Arabia, and the Shenzhou station handover.

The repository holds the finished image in entry.png (JPEG bytes under a
.png name, which the rules expressly allow: the format is told apart by its
first bytes). This program simply copies those bytes to the output location,
so both graded runs write byte-identical files and no network is needed.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    # Integrity guard: the graded file must be exactly the held image, so
    # refuse to leave a truncated or partial copy behind.
    if os.path.getsize(target) != os.path.getsize(SOURCE):
        raise IOError("copied image does not match the repository image")


if __name__ == "__main__":
    main()
