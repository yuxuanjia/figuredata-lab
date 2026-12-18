"""A fixed synthetic benchmark. No external files or application code required."""
import csv
import math
import statistics
import time
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).parent / "results"
BLUE = (26, 100, 182)


def signal(x):
    return 50 + 28 * math.sin(x) + 8 * math.cos(2.5 * x)


def axes():
    im = Image.new("RGB", (581, 260), "white")
    draw = ImageDraw.Draw(im)
    draw.line([(40, 20), (40, 220), (540, 220)], fill="black")
    for x in range(11):
        draw.text((37 + x * 50, 225), str(x), fill="black")
    for y in range(0, 101, 20):
        draw.text((12, 214 - 2 * y), str(y), fill="black")
    return im


def fixture(hidden):
    im = axes()
    pen = ImageDraw.Draw(im)
    pen.line([(40+i, round(220-2*signal(i/50))) for i in range(501)], fill=BLUE)
    if hidden:
        pen.rectangle((240, 20, 290, 219), fill="#eee")
    return im


def sample(im):
    pixels = im.load()
    for i in range(501):
        ys = [y for y in range(20, 221) if pixels[i+40, y] == BLUE]
        yield i/50, (220-statistics.median(ys))/2 if ys else None


def run(name, hidden):
    source = OUT / (name + ".png")
    fixture(hidden).save(source)
    with Image.open(source) as im:
        im.load()
        times = []
        for _ in range(21):
            start = time.perf_counter()
            rows = list(sample(im))
            times.append((time.perf_counter()-start)*1000)
    with (OUT / (name + ".csv")).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["x", "recovered_y"])
        writer.writerows(rows)
    chart = axes()
    errors = []
    with (OUT / (name + ".csv")).open() as f:
        for row in csv.DictReader(f):
            if row["recovered_y"]:
                x, y = map(float, row.values())
                errors.append(abs(y-signal(x)))
                chart.putpixel((round(40+x*50), round(220-2*y)), (177, 66, 42))
    chart.save(OUT / (name + "-replot.png"))
    assert len(errors) == (450 if hidden else 501)
    assert max(errors) < 1
    print(f"| {name} | {len(errors)}/501 | {statistics.mean(errors):.4f} | {max(errors):.4f} | {statistics.median(times):.2f} ms |")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    run("clean", False)
    run("occluded", True)
