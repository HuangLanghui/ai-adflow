#!/usr/bin/env python3
"""
Local text-overlay layout test: does not call OpenAI image or copywriting APIs. It only reads local images and applies fixed English copy.

A .env file is still required in the project root, the same as run_demo, so get_settings() can load font paths and other settings.

Example:
  python scripts/test_layout.py --image examples/kettle.png --template poster_a --output outputs/test_poster_a_layout.png
  python scripts/test_layout.py --image examples/kettle.png --template poster_b --output outputs/test_poster_b_layout.png
  python scripts/test_layout.py --image examples/kettle.png --template banner --output outputs/test_banner_layout.png
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env")

from ai_adflow.assembler import render_layout_preview
from ai_adflow.config import clear_settings_cache, get_settings
from ai_adflow.schemas import CopyBlock

_FIXED = CopyBlock(
    tagline="Pure Form. Precise Heat.",
    body="A minimalist kettle designed for calm mornings and focused workspaces.",
    cta="Discover More",
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Debug poster/banner text overlay without consuming image generation tokens."
    )
    parser.add_argument("--image", type=Path, required=True, help="Base image path (PNG/JPEG).")
    parser.add_argument(
        "--template",
        choices=("poster_a", "poster_b", "banner"),
        required=True,
        help="Which safe-area / backplate style to use.",
    )
    parser.add_argument("--output", type=Path, required=True, help="Where to write the composited PNG.")
    parser.add_argument("--logo", type=Path, default=None, help="Optional logo image for smart paste.")
    args = parser.parse_args()

    if not args.image.is_file():
        raise SystemExit(f"Image not found: {args.image}")
    if args.logo is not None and not args.logo.is_file():
        raise SystemExit(f"Logo not found: {args.logo}")

    clear_settings_cache()
    settings = get_settings()
    render_layout_preview(
        args.image,
        args.template,
        _FIXED,
        args.output,
        logo_path=args.logo,
        settings=settings,
    )
    print(f"Wrote {args.output.resolve()}")


if __name__ == "__main__":
    main()
