# FigureData Lab · How much of a curve survives a screenshot?

[Explore FigureData for iPhone, iPad & Mac ↗](https://figuredata.heynancylab.com/)

A small reproducible experiment using two synthetic plots. The blue curve is the input. The red points are replotted from the recovered CSV.

| Synthetic input | Recovered from CSV |
|---|---|
| ![Clean plot](results/clean.png) | ![Recovered plot](results/clean-replot.png) |
| ![Occluded plot](results/occluded.png) | ![Missing observations](results/occluded-replot.png) |

### Results

| Input | Coverage | Mean absolute error | Max absolute error | Median scan |
|---|---:|---:|---:|---:|
| clean | 501/501 | 0.1275 | 0.4002 | 4.10 ms |
| occluded | 450/501 | 0.1269 | 0.4002 | 4.16 ms |

Errors use y-axis units on a 0–100 scale and exclude missing points. Times cover 21 in-memory scans on one development machine, excluding image loading and CSV export. These numbers describe this Python experiment only.

### 为什么遮挡区域要留空？

两张图使用同一个已知函数。实验固定坐标范围、绘图区和蓝色像素值，逐列取蓝色像素的中位高度。第二张图在 x = 4 到 5 之间遮住 51 列。只看误差会漏掉这个问题，所以表中同时记录覆盖率。打开 [CSV](results/occluded.csv) 可以看到空值，重绘时也保留断点。

### Reproduce

```sh
python3 -m pip install -r requirements.txt
python3 experiment.py
```

The script regenerates the fixtures, scans the PNGs, writes CSV files, reads them back and checks coverage and maximum error. It accepts no user charts. Different colors, rescaled images and unknown axes fall outside this demonstration.

For real charts, see [FigureData](https://figuredata.heynancylab.com/). Its Swift implementation, calibration, PDF extraction and OCR are separate from this experiment.
