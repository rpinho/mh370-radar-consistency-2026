import sys, pdfplumber
pdf, page, res, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
x0,t,x1,b = map(float, sys.argv[5:9])
with pdfplumber.open(pdf) as p:
    p.pages[page-1].crop((x0,t,x1,b)).to_image(resolution=res).save(out)
