#!/usr/bin/env python3
"""Measure the ball centre in the decoded frames of a review package.

Usage: python measure.py review-001
Prints one normalized centre-y value per frame, ready for review.json.
Standard library plus FFmpeg. Specific to this example's ball colour.
"""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def centre_y(png):
    with tempfile.TemporaryDirectory() as temp:
        ppm = Path(temp) / "frame.ppm"
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(png), "-pix_fmt", "rgb24", str(ppm)], check=True)
        blob = ppm.read_bytes()
    header = re.match(rb"P6\s+(\d+)\s+(\d+)\s+255\s", blob)
    width, height = map(int, header.groups())
    pixels = blob[header.end():]
    rows = []
    for y in range(height):
        row = pixels[y * width * 3:(y + 1) * width * 3]
        # Ball body and highlight are the only strongly red pixels in the picture.
        if any(row[i] - row[i + 2] > 60 for i in range(0, len(row), 3)):
            rows.append(y)
    # Centre of the ball's vertical extent, at pixel centres, as a share of canvas height.
    return (rows[0] + rows[-1] + 1) / 2 / height


def main():
    frames = sorted((Path(sys.argv[1]) / "frames").glob("frame-*.png"))
    print(json.dumps([round(centre_y(p), 4) for p in frames]))


if __name__ == "__main__":
    main()
