import sys, pdfplumber
pdf, outdir, res = sys.argv[1], sys.argv[2], int(sys.argv[3])
with pdfplumber.open(pdf) as p:
    for s in sys.argv[4:]:
        pg = p.pages[int(s)-1]
        print(s, pg.width, pg.height, 'images:', [(round(i['x0']),round(i['top']),round(i['x1']),round(i['bottom']), i.get('srcsize')) for i in pg.images])
        pg.to_image(resolution=res).save(f"{outdir}/p{s}.png")
