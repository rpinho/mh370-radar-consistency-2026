# usage: zoom.py in.png out.png x0 y0 x1 y1 [gridstep]
import sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
im = plt.imread(sys.argv[1]); x0,y0,x1,y1 = map(int, sys.argv[3:7]); g = int(sys.argv[7]) if len(sys.argv)>7 else 10
sub = im[y0:y1, x0:x1]
fig, ax = plt.subplots(figsize=(10, 10*(y1-y0)/(x1-x0)+0.5), dpi=110)
ax.imshow(sub, extent=(x0-0.5, x1-0.5, y1-0.5, y0-0.5), interpolation='nearest')
ax.set_xticks(range((x0//g)*g, x1, g)); ax.set_yticks(range((y0//g)*g, y1, g))
ax.tick_params(labelsize=6); plt.xticks(rotation=90); ax.grid(color='r', lw=0.3, alpha=0.6)
plt.tight_layout(); plt.savefig(sys.argv[2])
