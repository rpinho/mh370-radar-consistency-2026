"""Check that data/fixes.csv matches the inputs typed in code/radar_check.py (fails with exit 1 on mismatch).

Checked: unique ids; the id set; times and nominal coordinates of every position (derived ones recomputed);
blip times, heights, speeds and headings; heights, speeds and headings repeated on position rows; Kota Bharu
times, labels and pixels; Fig 1.1G times, labels, readings and speeds. Not checked: free-text source pages and
descriptions beyond those tokens, and the 'used_in' column.

Run from the release root:  python -I code/check_inputs.py
"""
import csv, importlib.util, os, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('rc', os.path.join(here, 'radar_check.py'))
rc = importlib.util.module_from_spec(spec)
sys.argv = sys.argv[:1]
spec.loader.exec_module(rc)

raw = list(csv.DictReader(open(os.path.join(here, '..', 'data', 'fixes.csv'), newline='')))
bad = []
ids = [r['id'] for r in raw]
dups = sorted({i for i in ids if ids.count(i) > 1})
if dups: bad.append(f'duplicate ids: {dups}')
rows = {r['id']: r for r in raw}

def same(a, b, tol=1e-5):
    return abs(float(a) - float(b)) <= tol

def chk(cond, msg):
    if not cond: bad.append(msg)

# positions: time and nominal coordinates
g41 = rc.georef41(); s43 = rc.similarity43()
derived = {f['id']: rc.nominal(f) for f in rc.FIXES + rc.VARIANTS}
derived['M3c'] = g41['end_latlon']; derived['M3d'] = s43['inv'](rc.PX43_END)
times = {f['id']: f['time'] for f in rc.FIXES + rc.VARIANTS}
times.update(M3c='18:22:12', M3d='18:22:12')
for k, (lat, lon) in derived.items():
    chk(k in rows, f'{k} missing from CSV')
    if k not in rows: continue
    r = rows[k]
    chk(r['time_utc'].split(' ')[0] == times[k], f'{k} time {r["time_utc"]} != {times[k]}')
    chk(same(r['nominal_lat'], lat) and same(r['nominal_lon'], lon), f'{k} position {r["nominal_lat"]},{r["nominal_lon"]} != {lat:.6f},{lon:.6f}')

# blips: time, height, speed; headings
for i, (tm, h, v) in enumerate(rc.BLIPS, 1):
    k = f'B{i:02d}'; r = rows.get(k)
    chk(r is not None, f'{k} missing')
    if r is None: continue
    chk(r['time_utc'] == tm and same(r['altitude_ft'], h) and same(r['ground_speed_kt'], v), f'{k} blip mismatch')
for tm, hd, _ in rc.HEADINGS:
    hit = [r for r in rows.values() if r['kind'] == 'blip' and r['time_utc'] == tm]
    chk(len(hit) == 1 and same(hit[0]['heading_deg'], hd), f'heading at {tm} mismatch')

# position rows that repeat a blip's height, speed or heading must agree with that blip
for k, r in rows.items():
    if r['kind'] != 'position': continue
    blip = [b for b in rows.values() if b['kind'] == 'blip' and b['time_utc'] == r['time_utc'].split(' ')[0]]
    for col in ('altitude_ft', 'ground_speed_kt', 'heading_deg'):
        if r[col]:
            chk(len(blip) == 1 and blip[0][col] and same(r[col], blip[0][col]), f'{k} {col} differs from the blip at {r["time_utc"]}')

# Kota Bharu plot points: time and pixels
for i, (lab, tm, (x, y)) in enumerate(rc.KB, 1):
    k = f'K{i}'; r = rows.get(k)
    chk(r is not None, f'{k} missing')
    if r is None: continue
    chk(r['time_utc'] == tm and f'x={x} y={y}' in r['published_description'] and lab in r['published_description'],
        f'{k} plot point mismatch')

# Fig 1.1G label fields
for i, (trk, tm, v, rd) in enumerate(rc.FIG11G, 1):
    k = f'G{i}'; r = rows.get(k)
    ok = r is not None and r['time_utc'] == tm and trk in r['published_description'] and rd in r['published_description']
    ok = ok and ((v is None and r['ground_speed_kt'] == '') or (v is not None and r['ground_speed_kt'] != '' and same(r['ground_speed_kt'], v)))
    chk(ok, f'{k} Fig 1.1G mismatch')

expected = set(derived) | {f'B{i:02d}' for i in range(1, 13)} | {f'K{i}' for i in range(1, len(rc.KB) + 1)} | \
    {f'G{i}' for i in range(1, len(rc.FIG11G) + 1)}
chk(set(rows) == expected, f'CSV ids differ from code: extra {sorted(set(rows) - expected)}, missing {sorted(expected - set(rows))}')

if bad:
    print('INPUT CHECK FAILED'); print('\n'.join(bad)); sys.exit(1)
print(f'input check passed: {len(rows)} CSV rows match the code')
