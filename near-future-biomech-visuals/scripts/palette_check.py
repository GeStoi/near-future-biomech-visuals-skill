import json
import re
import sys
from pathlib import Path


HEX = re.compile(r"#(?:[0-9a-fA-F]{3}){1,2}\b")


def luminance(hex_color):
    value = hex_color.lstrip("#")
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    r, g, b = [int(value[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    channels = []
    for c in (r, g, b):
        channels.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(a, b):
    la = luminance(a)
    lb = luminance(b)
    high, low = max(la, lb), min(la, lb)
    return (high + 0.05) / (low + 0.05)


def main():
    if len(sys.argv) != 2:
        print("Usage: palette_check.py <text-or-json-file>")
        return 2

    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    colors = sorted(set(HEX.findall(text)))
    print(json.dumps({"colors": colors, "count": len(colors)}, indent=2))

    if len(colors) >= 2:
        print("Contrast pairs below 4.5:")
        found = False
        for i, first in enumerate(colors):
            for second in colors[i + 1 :]:
                ratio = contrast(first, second)
                if ratio < 4.5:
                    found = True
                    print(f"{first} {second}: {ratio:.2f}")
        if not found:
            print("none")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
