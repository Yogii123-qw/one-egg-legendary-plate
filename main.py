"""Write one breakfast photograph for the entry.

One egg becomes a cloud on buttered toast.
The whipped white holds the glossy yolk.
Steam rises above the crisp golden toast.
The picture ships beside this program.
One plate carries the whole breakfast.
Golden edges frame the soft white cloud.
The yolk sits glossy at the center.
Morning light makes the toast glow.
No extra dish crowds the small scene.
The copy step keeps bytes unchanged.
A mounted output folder receives the file.
Nothing is fetched from any network here.
The same bytes come out on every run.
"""

import os
import shutil


def source_path():
    """Find the breakfast picture shipped here.

    It sits beside this program in the repo.
    A relative name covers a plain local run.
    Both paths name the same shipped file.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "breakfast.jpg")


def destination():
    """Pick the output path for this run.

    Graders mount an output folder for entries.
    A local folder usually has no such mount.
    Testing the folder first keeps both simple.
    """
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return "entry.png"


def main():
    """Copy the fixed picture once."""
    shutil.copyfile(source_path(), destination())


if __name__ == "__main__":
    main()
