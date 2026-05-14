"""
Create a distribution zip: code plus a sanitized copy of the current .env. The recipient only needs to add OPENAI_API_KEY; switches remain consistent with the local setup.

Do not modify any repository files. By default, output to the parent directory as weiai_adflow_release.zip.

Usage from the project root:
  python scripts/package_release.py
  python scripts/package_release.py --out D:\\dist\\weiai.zip
"""
from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

INCLUDE_ROOT_FILES = ("main.py", "run_demo.py", "requirements.txt", "README.md", ".env.example")
INCLUDE_DIRS = ("ai_adflow",)
OPTIONAL_TOP_DIRS = ("examples", "scripts")

SKIP_PARTS = frozenset(
    {
        ".venv",
        "__pycache__",
        ".git",
        "outputs",
        "mcps",
        ".cursor",
        "node_modules",
        "terminals",
        ".idea",
        ".pytest_cache",
        "dist",
        "build",
    }
)
SKIP_NAMES = frozenset({".env"})


def _skip(rel: Path) -> bool:
    if any(p in SKIP_PARTS for p in rel.parts):
        return True
    # The root .env is written separately by this script in sanitized form. Skip the repository .env during traversal to avoid duplication or leakage.
    return rel.name in SKIP_NAMES and len(rel.parts) == 1


def _redact_env(text: str) -> str:
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    for line in lines:
        if re.match(r"^OPENAI_API_KEY\s*=", line):
            out.append("OPENAI_API_KEY=\n")
            continue
        out.append(line)
    return "".join(out)


def _build_zip(out: Path) -> int:
    env_path = ROOT / ".env"
    if not env_path.is_file():
        raise SystemExit(
            "No .env file was found in the project root. Configure it locally before packaging,"
            "or create a manual zip containing only .env.example. This script cannot reproduce your runtime switches without .env."
        )
    env_body = _redact_env(env_path.read_text(encoding="utf-8"))

    dist = """# Distribution Notes
# The root directory includes a .env file with the packager’s local configuration, except OPENAI_API_KEY has been cleared.
# After extraction, edit .env and add the API key. Other switches usually do not need changes.
# A .env.example file is also included for reference. Use the packaged .env as the primary configuration.

See README.md for details.
"""

    count = 0
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("DISTRIBUTION.txt", dist.encode("utf-8"))
        count += 1
        zf.writestr(".env", env_body.encode("utf-8"))
        count += 1

        for fn in INCLUDE_ROOT_FILES:
            p = ROOT / fn
            if p.is_file():
                zf.write(p, arcname=fn)
                count += 1

        for dname in INCLUDE_DIRS:
            d = ROOT / dname
            if not d.is_dir():
                continue
            for path in sorted(d.rglob("*")):
                if path.is_dir() or path.suffix in {".pyc", ".pyo"}:
                    continue
                rel = path.relative_to(ROOT)
                if _skip(rel):
                    continue
                zf.write(path, arcname=rel.as_posix())
                count += 1

        for dname in OPTIONAL_TOP_DIRS:
            d = ROOT / dname
            if not d.is_dir():
                continue
            for path in sorted(d.rglob("*")):
                if path.is_dir() or path.suffix in {".pyc", ".pyo"}:
                    continue
                rel = path.relative_to(ROOT)
                if _skip(rel):
                    continue
                zf.write(path, arcname=rel.as_posix())
                count += 1

    return count


def main() -> None:
    ap = argparse.ArgumentParser(description="Pack weiai for distribution (redacted .env).")
    ap.add_argument(
        "--out",
        type=Path,
        default=ROOT.parent / "weiai_adflow_release.zip",
        help="Output zip path",
    )
    args = ap.parse_args()
    n = _build_zip(args.out.resolve())
    print(f"Wrote {args.out.resolve()} ({n} entries)")


if __name__ == "__main__":
    main()
