"""Build the README preview from the published NHANES case artifacts."""
from argparse import ArgumentParser
import csv
import json
from pathlib import Path
from textwrap import wrap

from matplotlib import get_data_path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 1440, 850
INK, SECONDARY, ACCENT, BORDER = "#162f2a", "#3e5853", "#087565", "#d9e5df"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(Path(get_data_path()) / "fonts" / "ttf" / name), size)


def lines(draw, text, x, y, width, step, size, *, bold=False):
    for line in wrap(text, width=width, break_long_words=False):
        draw.text((x, y), line, fill=INK, font=font(size, bold))
        y += step
    return y


def build(reference, output):
    results = list(csv.DictReader((reference / "table-2.csv").open(encoding="utf-8")))
    evidence = json.loads((reference / "evidence.json").read_text(encoding="utf-8"))["anchors"]["records"]
    draft = (reference / "manuscript.md").read_text(encoding="utf-8")
    result_text = draft.split("## Results\n\n", 1)[1].split("\n\n", 1)[0]

    canvas = Image.new("RGB", (WIDTH, HEIGHT), "#edf4f0")
    draw = ImageDraw.Draw(canvas)
    draw.text((54, 36), "Evidence Skills", fill=ACCENT, font=font(26, True))
    draw.text((54, 82), "A reproducible NHANES study", fill=INK, font=font(54, True))
    draw.text((54, 157), "Food security and blood-pressure control among adults taking antihypertensive medication",
              fill=SECONDARY, font=font(23))

    for x, end, title in ((54, 504, "PubMed evidence"), (524, 1386, "Survey-weighted analysis")):
        draw.rounded_rectangle((x, 216, end, 607), 20, fill="#ffffff", outline=BORDER, width=2)
        draw.text((x + 23, 239), title, fill=INK, font=font(26, True))

    x, y = 78, 297
    for row in evidence:
        draw.text((x, y), f"PMID {row['pmid']}  ·  {row['first_author']}", fill=ACCENT, font=font(16, True))
        y = lines(draw, row["title"], x, y + 27, 48, 21, 16) + 18

    with Image.open(reference / "forest-plot.png") as figure:
        figure.thumbnail((807, 302), Image.Resampling.LANCZOS)
        canvas.paste(figure, (548 + (807 - figure.width) // 2, 282))
    draw.rounded_rectangle((54, 627, 1386, 792), 20, fill="#ffffff", outline=BORDER, width=2)
    draw.text((77, 648), "Manuscript draft · Results", fill=INK, font=font(26, True))
    lines(draw, result_text, 77, 695, 127, 24, 18)
    counts = "  ·  ".join(f"{row['cycle']}: {int(row['treated']):,} treated participants" for row in results)
    draw.text((54, 810), counts, fill=SECONDARY, font=font(17))

    output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output, optimize=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, default=ROOT / "reference")
    parser.add_argument("--output", type=Path, default=ROOT.parents[1] / "assets" / "nhanes-workflow.png")
    args = parser.parse_args()
    build(args.reference, args.output)
