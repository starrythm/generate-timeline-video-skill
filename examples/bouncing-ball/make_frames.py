#!/usr/bin/env python3
"""Draw the eight stills of the bouncing-ball example. Standard library only.

The example uses drawn shapes so that it is small, reproducible and exactly
measurable. In real use the stills come from an image generator or an artist.
"""
import json
from pathlib import Path
import struct
import zlib

SIZE = 256
SCALE = 3  # supersampling factor for smooth edges
GROUND = 208  # y of the ground line in output pixels
SKY, FLOOR = (223, 238, 247), (201, 186, 160)
BALL, SHINE, SHADOW = (226, 84, 48), (250, 190, 160), (150, 138, 118)


def ball_shape(center_y):
    """Round in the air; flattened only while it touches the ground."""
    if center_y >= GROUND - 23:
        return 34, 22
    return 28, 28


def draw(center_y):
    radius_x, radius_y = ball_shape(center_y)
    height = (GROUND - radius_y - center_y) / 116  # 0 on the ground, 1 at the top
    shadow_x, shadow_y = 34 - 16 * height, 6 - 3 * height
    rows = []
    for py in range(SIZE):
        row = bytearray()
        for px in range(SIZE):
            total = [0, 0, 0]
            for sy in range(SCALE):
                for sx in range(SCALE):
                    x = px + (sx + 0.5) / SCALE
                    y = py + (sy + 0.5) / SCALE
                    color = SKY if y < GROUND else FLOOR
                    if ((x - 128) / shadow_x) ** 2 + ((y - GROUND - 6) / shadow_y) ** 2 <= 1:
                        color = SHADOW
                    if ((x - 128) / radius_x) ** 2 + ((y - center_y) / radius_y) ** 2 <= 1:
                        color = BALL
                        shine_x, shine_y = 128 - radius_x * 0.35, center_y - radius_y * 0.35
                        if ((x - shine_x) / (radius_x * 0.28)) ** 2 + ((y - shine_y) / (radius_y * 0.28)) ** 2 <= 1:
                            color = SHINE
                    for i in range(3):
                        total[i] += color[i]
            row.extend(round(value / SCALE ** 2) for value in total)
        rows.append(bytes(row))
    return rows


def write_png(path, rows):
    def chunk(kind, payload):
        body = kind + payload
        return struct.pack(">I", len(payload)) + body + struct.pack(">I", zlib.crc32(body))

    raw = b"".join(b"\x00" + row for row in rows)
    path.write_bytes(b"\x89PNG\r\n\x1a\n"
                     + chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw, 9))
                     + chunk(b"IEND", b""))


def main():
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / "gif.json").read_text(encoding="utf-8"))
    expected = manifest["plan"]["measurements"][0]["expected"]
    for frame, value in zip(manifest["frames"], expected):
        target = root / frame["image"]
        target.parent.mkdir(exist_ok=True)
        write_png(target, draw(value * SIZE))
        print(target.name, f"center y = {value * SIZE:.1f}px")


if __name__ == "__main__":
    main()
