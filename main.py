"""Entry program for the news-image-20261125 bounty.

Writes the front page image to /output/entry.png.
The image is baked into this repository, so the program needs no
network and writes identical bytes on every run.
"""

import os
import shutil


def entry_image_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def destination_path():
    return os.path.join("/output", "entry.png")


def main():
    source = entry_image_path()
    target = destination_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(source, target)
    print("wrote " + target)


if __name__ == "__main__":
    main()
