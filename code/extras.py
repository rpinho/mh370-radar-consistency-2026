"""Extra numbers for RESULT.md, including the POST-HOC items (exploratory; not part of the written plan).
Run after radar_check.py:  python -I code/extras.py results
"""
import sys, os, json, importlib.util
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else 'results'
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location('rc', os.path.join(here, 'radar_check.py'))
rc = importlib.util.module_from_spec(spec); spec.loader.exec_module(rc)
rc.RNG = np.random.default_rng(rc.SEED + 1)

def f(x): return float(x)
out = {}
r = json.load(open(os.path.join(OUT, 'results.json')))
nom = r['nominal_positions']
wmkb = rc.REF['WMKB']
for k in ('M3', 'M3n', 'M3b'):
    out[f'range_from_Butterworth_nm_{k}'] = f(rc.gc_dist_km(*wmkb, *nom[k]) / rc.NM)
sep = f(rc.gc_dist_km(*nom['M3'], *nom['M3b']) / rc.NM)
out['F1_M3_M3b_nominal_sep_nm'] = sep
out['F1_range_sd_for_ratio_3_nm'] = (out['range_from_Butterworth_nm_M3'] - 195.0) / 3

# POST-HOC P1: the 195 nm point (VAMPI-MEKAR leg) read as the 18:15:25 reappearance
f195 = dict(rc.VARIANTS[1], id='P195', time='18:15:25')
S = rc.sample_all([rc.FX['M2'], f195, rc.FX['M3']], rc.N)
p1 = {}
for a, b in (('M2', 'P195'), ('P195', 'M3')):
    v, d, dt = rc.leg_speed(S, a, b)
    p1[f'{a}->{b}'] = dict(v_med=f(np.median(v)), v_sd=f(np.std(v)))
out['posthoc_P1_195nm_at_181525'] = p1

# POST-HOC P2: IGARI turn needed to fit the T2->T3 chord in 42 s (conditional examples, still air)
s = {a + b: v for a, b, v in r['S1']}
chord = s['T2T3']['chord_nm_med']
out['posthoc_P2_T2T3_chord_nm'] = f(chord)
out['posthoc_P2_turn_needed'] = [dict(speed_kt=v, turn_deg=rc.min_turn_for_chord(chord, v, 42.0),
                                      bank_deg=rc.bank_for_rate(rc.min_turn_for_chord(chord, v, 42.0) / 42.0, v))
                                 for v in (420, 450, 476)]

# S10 sensitivity: sigma_BTO 29 us (ordinary R1200 after correction; the 18:25:27 burst is R600, so this is optimistic)
rc.SIG_BTO = 29.0
x = rc.ring_test(rc.FX['M3'])
out['S10_M3_sigBTO29'] = {k: x[k] for k in ('min_abs', 'track285', 'N571')}
with open(os.path.join(OUT, 'extras.json'), 'w') as fh:
    json.dump(out, fh, indent=1)
print(json.dumps(out, indent=1))
