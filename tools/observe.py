#!/usr/bin/env python3
"""Low-priority wrapper for tools/observe.cjs.

Runs the headless capture at below-normal priority (and without a console
window on Windows) so screenshots never make the desktop feel sluggish.

Usage:
  python tools/observe.py --scenario street --out artifacts/dev-street.png
  python tools/observe.py --scenario explosion --ascii

Any extra ``--ascii`` flag is consumed here; everything else is forwarded to
the Node tool. After capture, a small standard-library PNG decoder prints
brightness/variance stats (and an optional ASCII preview) for text-only logs.
"""
from __future__ import annotations

import os
import re
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OBSERVE_JS = ROOT / "tools" / "observe.cjs"


def png_pixels(path: Path):
    """Decode an 8-bit RGB/RGBA/grey PNG into (width, height, channels, rows)."""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    pos = 8
    widths = heights = bit_depth = color_type = None
    idat = bytearray()
    palette = None
    while pos + 8 <= len(data):
        length, chunk_type = struct.unpack(">I4s", data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if chunk_type == b"IHDR":
            widths, heights, bit_depth, color_type, _, _, interlace = struct.unpack(">IIBBBBB", chunk)
            if bit_depth != 8 or interlace != 0:
                raise ValueError("unsupported PNG format")
        elif chunk_type == b"PLTE":
            palette = [chunk[i:i + 3] for i in range(0, len(chunk), 3)]
        elif chunk_type == b"IDAT":
            idat.extend(chunk)
        elif chunk_type == b"IEND":
            break
    if widths is None or color_type is None:
        raise ValueError("missing IHDR")
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(color_type)
    if channels is None:
        raise ValueError("unsupported color type")
    raw = zlib.decompress(bytes(idat))
    stride = widths * channels
    rows = []
    prev = bytearray(stride)
    p = 0
    for _ in range(heights):
        filter_type = raw[p]
        p += 1
        line = bytearray(raw[p:p + stride])
        p += stride
        if filter_type == 1:
            for i in range(channels, stride):
                line[i] = (line[i] + line[i - channels]) & 0xFF
        elif filter_type == 2:
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 0xFF
        elif filter_type == 3:
            for i in range(stride):
                left = line[i - channels] if i >= channels else 0
                line[i] = (line[i] + ((left + prev[i]) >> 1)) & 0xFF
        elif filter_type == 4:
            for i in range(stride):
                a = line[i - channels] if i >= channels else 0
                b = prev[i]
                c = prev[i - channels] if i >= channels else 0
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 0xFF
        elif filter_type != 0:
            raise ValueError(f"unsupported PNG filter {filter_type}")
        rows.append(line)
        prev = line
    if color_type == 3 and palette:
        decoded = []
        for line in rows:
            out = bytearray()
            for idx in line:
                out.extend(palette[idx])
            decoded.append(out)
        rows = decoded
        channels = 3
    return widths, heights, channels, rows


def luminance_pixels(widths, heights, channels, rows, step_x=1, step_y=1):
    lum = []
    for y in range(0, heights, step_y):
        line = rows[y]
        for x in range(0, widths, step_x):
            off = x * channels
            if channels >= 3:
                r, g, b = line[off], line[off + 1], line[off + 2]
                lum.append(0.2126 * r + 0.7152 * g + 0.0722 * b)
            else:
                lum.append(float(line[off]))
    return lum


def ascii_preview(widths, heights, channels, rows, cols=72, rows_out=22):
    chars = " .:-=+*#%@"
    step_x = max(1, widths // cols)
    step_y = max(1, heights // rows_out)
    lines = []
    for gy in range(0, min(heights, rows_out * step_y), step_y):
        line = []
        for gx in range(0, min(widths, cols * step_x), step_x):
            off = gx * channels
            if channels >= 3:
                v = 0.2126 * rows[gy][off] + 0.7152 * rows[gy][off + 1] + 0.0722 * rows[gy][off + 2]
            else:
                v = rows[gy][off]
            line.append(chars[min(len(chars) - 1, int(v / 256 * len(chars)))])
        lines.append("".join(line))
    return "\n".join(lines)


def print_stats(image_path: Path, show_ascii: bool) -> None:
    try:
        w, h, ch, rows = png_pixels(image_path)
        lum = luminance_pixels(w, h, ch, rows)
        n = len(lum) or 1
        mean = sum(lum) / n
        var = sum((v - mean) ** 2 for v in lum) / n
        dark = sum(1 for v in lum if v < 12) / n
        bright = sum(1 for v in lum if v > 243) / n
        print(
            f"pixels: {w}x{h} channels={ch} mean_luma={mean:.1f} luma_stddev={var ** 0.5:.1f} "
            f"near_black={dark * 100:.1f}% near_white={bright * 100:.1f}%"
        )
        if show_ascii:
            print("ascii preview (text-only fallback; prefer viewing the PNG when image read is allowed):")
            print(ascii_preview(w, h, ch, rows))
    except Exception as exc:  # noqa: BLE001
        print(f"pixels: (stats unavailable: {exc})")


def main(argv: list[str]) -> int:
    show_ascii = False
    forwarded = []
    for arg in argv:
        if arg == "--ascii":
            show_ascii = True
        else:
            forwarded.append(arg)

    node = "node"
    cmd = [node, str(OBSERVE_JS), *forwarded]
    popen_kwargs = {"cwd": str(ROOT), "stdin": subprocess.DEVNULL, "stdout": subprocess.PIPE, "stderr": subprocess.PIPE, "text": True, "encoding": "utf-8", "errors": "replace"}
    if os.name == "nt":
        # CREATE_NO_WINDOW | BELOW_NORMAL_PRIORITY_CLASS: offscreen, low CPU priority.
        popen_kwargs["creationflags"] = 0x08000000 | 0x00004000
    else:
        def _lower_priority():
            try:
                os.nice(10)
            except OSError:
                pass
        popen_kwargs["preexec_fn"] = _lower_priority

    proc = subprocess.Popen(cmd, **popen_kwargs)
    try:
        out, err = proc.communicate(timeout=150)
    except subprocess.TimeoutExpired:
        proc.kill()
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
        else:
            proc.kill()
        print("OBSERVE_TIMEOUT: capture wrapper exceeded 150s and was killed.", file=sys.stderr)
        return 3
    if out:
        sys.stdout.write(out)
    if err:
        sys.stderr.write(err)
    match = re.search(r"^image:\s*(.+)$", out or "", re.MULTILINE)
    if match and proc.returncode in (0, 9):
        image_path = ROOT / match.group(1).strip()
        if image_path.exists():
            print_stats(image_path, show_ascii)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
