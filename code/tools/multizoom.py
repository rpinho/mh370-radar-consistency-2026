# usage: multizoom.py in.png out.png "name:x0,y0,x1,y1" ...
import sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
im = plt.imread(sys.argv[1]); specs = sys.argv[3:]
n = len(specs); cols = 3; rows = (n+cols-1)//cols
fig, axs = plt.subplots(rows, cols, figsize=(15, 5*rows), dpi=80)
for ax, s in zip(axs.flat, specs):
    name, box = s.split(':'); x0,y0,x1,y1 = map(int, box.split(','))
    ax.imshow(im[y0:y1, x0:x1], extent=(x0-0.5, x1-0.5, y1-0.5, y0-0.5), interpolation='nearest')
    ax.set_xticks(range(x0, x1, 2)); ax.set_yticks(range(y0, y1, 2)); ax.tick_params(labelsize=6)
    for l in ax.get_xticklabels()[1::2]+ax.get_yticklabels()[1::2]: l.set_visible(False)
    ax.grid(color='r', lw=0.3, alpha=0.5); ax.set_title(name)
for ax in list(axs.flat)[n:]: ax.axis('off')
plt.tight_layout(); plt.savefig(sys.argv[2])
