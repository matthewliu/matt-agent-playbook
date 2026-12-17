"""Export the guide's HTML diagrams to SVG with offline fonts.

Pass the installed Diagram Design export_svg.py as the first argument.
"""

import argparse
from pathlib import Path
import subprocess
import sys

ASSETS = Path(__file__).resolve().parent


def export_diagrams(exporter: Path) -> None:
    faces = (ASSETS / "diagram-fonts.css").read_text(encoding="utf-8")
    fonts = f"<style>\n{faces}</style>"

    for source in sorted(ASSETS.glob("*.html")):
        output = source.with_suffix(".svg")
        subprocess.run(
            [sys.executable, str(exporter), str(source), str(output), "--system-fonts"],
            check=True,
        )
        svg = output.read_text(encoding="utf-8")
        if "<defs>" not in svg:
            raise ValueError(f"{source.name} needs a <defs> element")
        output.write_text(svg.replace("<defs>", f"<defs>\n{fonts}", 1), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exporter", type=Path, help="Path to Diagram Design's export_svg.py")
    export_diagrams(parser.parse_args().exporter)
