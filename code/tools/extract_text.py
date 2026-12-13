import sys, pdfplumber
pdf, out, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
with pdfplumber.open(pdf) as p, open(out,'w') as f:
    for i in range(a-1, min(b, len(p.pages))):
        f.write(f"\n=== PAGE {i+1} ===\n"); f.write(p.pages[i].extract_text() or '')
