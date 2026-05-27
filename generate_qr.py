#!/usr/bin/env python3
"""Generate a QR code for your coffee shop menu."""

from __future__ import annotations

import argparse
from pathlib import Path

import qrcode
from qrcode.image.pil import PilImage

DEFAULT_MENU_FILE = Path("menu.txt")
DEFAULT_OUTPUT = Path("qr_menu.png")

SAMPLE_MENU = (
    "Cafe Menu\n\n"
    "Espresso - $2.50\n"
    "Americano - $3.00\n"
    "Latte - $3.50\n"
    "Cappuccino - $3.50\n"
    "Flat White - $3.75\n"
    "Mocha - $4.00\n"
    "Cold Brew - $4.00\n"
    "Tea (Black/Green/Herbal) - $2.75\n"
    "Pastries: Croissant - $2.75, Muffin - $2.50, Cookie - $2.00\n\n"
    "Thank you for visiting!"
)


def load_menu_text(path: Path | None) -> str:
    if path is None:
        if DEFAULT_MENU_FILE.exists():
            return DEFAULT_MENU_FILE.read_text(encoding="utf-8").strip()
        return SAMPLE_MENU

    if not path.exists():
        raise FileNotFoundError(f"Menu file not found: {path}")

    return path.read_text(encoding="utf-8").strip()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a QR code image from a menu text or URL."
    )
    parser.add_argument(
        "--menu-file",
        type=Path,
        default=DEFAULT_MENU_FILE,
        help="Path to a text file containing your menu. Defaults to menu.txt.",
    )
    parser.add_argument(
        "--url",
        type=str,
        help="Encode a website URL instead of plain text. Use this when your menu is hosted online.",
    )
    parser.add_argument(
        "--text",
        type=str,
        help="Encode the given text directly into the QR code.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Output PNG file for the QR code.",
    )
    parser.add_argument(
        "--box-size",
        type=int,
        default=10,
        help="Pixel size of each QR code box.",
    )
    parser.add_argument(
        "--border",
        type=int,
        default=4,
        help="Border width around the QR code.",
    )
    return parser


def generate_qr(data: str, output: Path, box_size: int = 10, border: int = 4) -> Path:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)

    image: PilImage = qr.make_image(fill_color="black", back_color="white")
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output)
    return output


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.url and args.text:
        raise SystemExit("Please use only one of --url or --text.")

    if args.url:
        data = args.url.strip()
    elif args.text:
        data = args.text.strip()
    else:
        data = load_menu_text(args.menu_file)

    output_path = generate_qr(data, args.output, box_size=args.box_size, border=args.border)
    print(f"QR code saved to: {output_path}")
    print("Scan this PNG with a phone QR reader to view your menu.")


if __name__ == "__main__":
    main()
