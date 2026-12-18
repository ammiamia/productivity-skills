"""Check rounded traffic labels and optional two-post English copy offline."""
import argparse
import re
from decimal import Decimal as D
from pathlib import Path


def label(raw):
    match = re.fullmatch(r"(\d+(?:\.\d+)?)([km]?)", raw.lower())
    if not match:
        raise argparse.ArgumentTypeError("Use nonnegative labels like 63000 or 14.3k")
    number, suffix = match.groups()
    unit = {"": 1, "k": 1000, "m": 1000000}[suffix]
    value = D(number)
    half = D(1).scaleb(value.as_tuple().exponent) * unit / 2 if suffix else D(0)
    return value * unit, half


def percent(raw):
    if not re.fullmatch(r"[+-]?\d+(?:\.\d+)?", raw):
        raise argparse.ArgumentTypeError("Use a percentage like 947.9")
    value = D(raw)
    return value, D(1).scaleb(value.as_tuple().exponent) / 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=label)
    parser.add_argument("current", type=label)
    parser.add_argument("--reported", type=percent, help="Signed growth without percent sign")
    parser.add_argument("--posts", type=Path)
    args = parser.parse_args()
    a, da = args.previous
    b, db = args.current
    if a:
        print(f"Approx {b/a:.2f}x, {(b/a-1)*100:+.2f}%")
        if args.reported:
            p, dp = args.reported
            low = max(0, b-db)/(a+da)*100-100
            high = (b+db)/(a-da)*100-100
            print("Compatible" if low-dp <= p <= high+dp else "Review: use endpoints only")
    else:
        print("Zero baseline: use endpoints only")
    if args.posts:
        posts = args.posts.read_text(encoding="utf-8-sig").strip().split("\n---\n")
        if len(posts) != 2:
            parser.error("Expected two posts separated by a line containing ---")
        for i, post in enumerate(posts, 1):
            post = post.strip()
            if not post.startswith(f"{i}/2") or not post[3:].strip():
                parser.error("Check post numbering and content")
            # Standalone URLs count as 23. Conservative estimate for non-ASCII.
            body = re.sub(r"https?://\S+", "x"*23, post)
            size = sum(1 if ord(c) < 128 else 2 for c in body)
            print(f"{i}/2 estimated length {size}")
            if size > 280:
                parser.error("Shorten this post")


if __name__ == "__main__":
    main()
