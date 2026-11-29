# Retro coffee mascot mugs

12 coffee pun and dad joke mugs with a walking cup mascot: coffee splashing out
the top, pie-cut eyes, button nose, freckles, white gloves, big shoes, halftone
shading. Five layouts: banner, arched title, ring of text, stacked title, small
line + arch.

`mascot.py` draws the character, `layouts.py` the layouts, `designs.py` lists the
12 mugs. `push.py` uploads 11oz and 15oz wraps to Printify.

```
npm install
mkdir -p svg art
python3 -c "from designs import D; [open(f'svg/{i:02d}.svg','w').write(f()) for i,(n,k,f) in enumerate(D,1)]"
node render.js
```
