"""main.py — NEWS-26 b148 entry (stdlib only, grader-safe).

Copies the pre-rendered entry.png from this repo into MAKEFUN_OUTPUT_DIR.
No third-party imports: the grader image is stdlib-only, so PIL/numpy
must never be imported here. The image itself is rendered at build time
by gen.py (PIL) and committed as entry.png.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))  # repo dir of this entry
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")  # grader reads exactly this path
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size > 0, "copied entry.png is empty"
    assert size <= 1024 * 1024, "entry.png exceeds 1 MiB: %d bytes" % size
    print("copied entry.png (%d bytes) to %s" % (size, dst))


if __name__ == "__main__":
    main()
