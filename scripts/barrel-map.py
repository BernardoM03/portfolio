#!/usr/bin/env python3
"""Generate public/crt-map.png, the displacement map behind the CRT curvature.

The map encodes dx in red and dy in green, with 128 meaning no displacement:

    u, v = normalised coordinates in [-1, 1]
    r2   = u*u + v*v
    dx   = u * r2 * K
    dy   = v * r2 * K

Because dy depends on u, horizontal lines bow. A separable map built from CSS
or SVG gradients cannot do this: it can only stretch, never bend.

Resolution matters more than it looks. feDisplacementMap samples this map per
pixel, so if one texel covers more than a glyph stroke, different parts of the
same letter get displaced by different amounts and the text tears. At N=512 a
texel is under 4px on a 1920px screen, which is fine. At N=64 it was 30px --
roughly one character -- which is exactly what tore the glyphs apart.

Raise K for a rounder tube, lower it for a flatter one. Displacement in pixels
is set by the `scale` attribute on feDisplacementMap, not here.
"""

import struct
import zlib
from pathlib import Path

N = 512
K = 0.5
OUT = Path(__file__).resolve().parent.parent / "public" / "crt-map.png"


def chunk(tag: bytes, data: bytes) -> bytes:
    return (
        struct.pack(">I", len(data))
        + tag
        + data
        + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    )


def build() -> bytes:
    rows = bytearray()
    for j in range(N):
        rows.append(0)  # PNG per-row filter byte: none
        v = 2 * j / (N - 1) - 1
        for i in range(N):
            u = 2 * i / (N - 1) - 1
            r2 = u * u + v * v
            rows.append(max(0, min(255, round(128 + u * r2 * K * 127))))
            rows.append(max(0, min(255, round(128 + v * r2 * K * 127))))
            rows.append(0)

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", N, N, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(bytes(rows), 9))
        + chunk(b"IEND", b"")
    )


if __name__ == "__main__":
    OUT.write_bytes(build())
    print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes, {N}x{N})")
