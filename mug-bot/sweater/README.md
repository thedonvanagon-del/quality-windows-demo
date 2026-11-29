# Ugly Christmas sweater mugs

10 full-wrap mug prints (2700 x 1120) drawn as knitting: every cell is a V
stitch on a 150 x 62 grid, with Fair Isle bands, pixel-knit motifs (mugs,
reindeer, beans, coffee pots, trees) and the pun knitted in. The Buddha
Beans logo sits on a cream knit patch by the handle.

```
mkdir -p svg art
python3 -c "import designs; [open(f'svg/{i:02d}.svg','w').write(s) for i,(_,s) in enumerate(designs.D,1)]"
node render.js     # art/NN.png, print-ready
```

Needs Playwright with Chromium. No fonts: the letters are knitted from a 5x7 grid in `sweater.py`.
