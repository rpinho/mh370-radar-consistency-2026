"""MH370 radar consistency screen, version 2 (revised after referee report R1).

Plan: ../FREEZE.md (a disclosed internal plan for exploratory work). Executed-versus-planned differences are
listed in RESULT.md. Inputs are typed below from the sources (SOURCES.md) and checked against
data/fixes.csv by code/check_inputs.py before every run.

Run from the release root:  python -I code/radar_check.py results
"""
import json, sys, math, os
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'results'
SEED = 20261213
RNG = np.random.default_rng(SEED)
N = 20000
NM = 1.852            # km per nm
KT = NM / 3600.0      # km/s per kt
RE = 6371.0088        # km, mean sphere (speeds and moves; WGS84 only for the satellite range)

# ---------------------------------------------------------------- reference coordinates (deg)
def dms(d, m, s): return d + m / 60 + s / 3600
REF = {
    # Malaysian eAIP (CAAM) ENR 4.4 / AD 2, cycle 2026-11-03
    'IGARI': (dms(6, 56, 12.00), dms(103, 35, 6.00)),
    'VAMPI': (dms(6, 10, 56), dms(97, 35, 8)),
    'MEKAR': (dms(6, 30, 14.04), dms(96, 29, 27.96)),
    'NILAM': (dms(6, 45, 23.04), dms(95, 58, 35.04)),
    'WMKB': (dms(5, 28, 2.905), dms(100, 23, 29.995)),   # Butterworth ARP (proxy for the military radar)
    'WMKP': (dms(5, 17, 44), dms(100, 16, 20)),
    'WMKC': (dms(6, 10, 4), dms(102, 17, 27)),
    'WMKK': (dms(2, 44, 36), dms(101, 41, 53)),
    'VPG': (dms(5, 16, 46.7), dms(100, 15, 37.4)),
    'PERAK': (5.68056, 98.94083),                        # Wikipedia, Perak Island
    'PENANG_S': (5.284749833, 100.287472),               # Wikipedia, Batu Maung (south end of Penang Island)
}

# ---------------------------------------------------------------- spherical helpers
def to_rad(x): return np.radians(x)

def gc_dist_km(lat1, lon1, lat2, lon2):
    p1, p2 = to_rad(lat1), to_rad(lat2)
    dl = to_rad(np.asarray(lon2) - np.asarray(lon1))
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * RE * np.arcsin(np.sqrt(np.clip(a, 0, 1)))

def bearing_deg(lat1, lon1, lat2, lon2):
    p1, p2 = to_rad(lat1), to_rad(lat2)
    dl = to_rad(np.asarray(lon2) - np.asarray(lon1))
    y = np.sin(dl) * np.cos(p2)
    x = np.cos(p1) * np.sin(p2) - np.sin(p1) * np.cos(p2) * np.cos(dl)
    return (np.degrees(np.arctan2(y, x)) + 360) % 360

def dest(lat, lon, brg_deg, d_km):
    p1, l1, b, dd = to_rad(lat), to_rad(lon), to_rad(brg_deg), np.asarray(d_km) / RE
    p2 = np.arcsin(np.sin(p1) * np.cos(dd) + np.cos(p1) * np.sin(dd) * np.cos(b))
    l2 = l1 + np.arctan2(np.sin(b) * np.sin(dd) * np.cos(p1), np.cos(dd) - np.sin(p1) * np.sin(p2))
    return np.degrees(p2), np.degrees(l2)

def jitter_nm(lat, lon, sig_nm, n):
    dn = RNG.normal(0, sig_nm, n) * NM
    de = RNG.normal(0, sig_nm, n) * NM
    return lat + np.degrees(dn / RE), lon + np.degrees(de / (RE * np.cos(to_rad(lat))))

def local_en_nm(lat, lon, lat0, lon0):
    """(north, east) in nm of (lat, lon) from (lat0, lon0), local flat approximation."""
    return ((lat - lat0) * math.pi / 180 * RE / NM,
            (lon - lon0) * math.pi / 180 * RE * math.cos(math.radians(lat0)) / NM)

def sensor_sigma_nm(lat, lon):
    r_nm = gc_dist_km(lat, lon, *REF['WMKB']) / NM
    return np.maximum(0.25, 0.0035 * r_nm)

# ---------------------------------------------------------------- ISA and screening envelope (assumptions labelled)
def isa(h_ft):
    h = np.asarray(h_ft, float) * 0.3048
    T = np.where(h < 11000, 288.15 - 0.0065 * h, 216.65)
    p = np.where(h < 11000, 101325 * (T / 288.15) ** 5.25588,
                 22632.06 * np.exp(-9.80665 * (h - 11000) / (287.053 * 216.65)))
    return T, p, np.sqrt(1.4 * 287.053 * T)

def tas_from_cas_kt(cas_kt, h_ft):
    a0, p0 = 340.294, 101325.0
    vc = cas_kt * 0.514444
    qc = p0 * ((1 + 0.2 * (vc / a0) ** 2) ** 3.5 - 1)
    _, p, a = isa(h_ft)
    M = np.sqrt(5 * ((qc / p + 1) ** (2 / 7) - 1))
    return M * a / 0.514444

def tas_max_kt(h_ft, vmo=330.0, mmo=0.87):
    _, _, a = isa(h_ft)
    return np.minimum(tas_from_cas_kt(vmo, h_ft), mmo * a / 0.514444)

WIND = 50.0          # ASSUMPTION: wind allowance
VMO, MMO = 330.0, 0.87   # JCAB TCDS No. 37 gives 330 KIAS / M0.87 (reported by referee; not downloaded here)
def gs_max(h_ft, generous=True):
    if generous:   # ASSUMPTION: screening margins 1.15 Vmo and Mmo + 0.05 (not certified dive limits)
        return tas_max_kt(np.clip(h_ft, 0, None), VMO * 1.15, MMO + 0.05) + WIND
    return tas_max_kt(np.clip(h_ft, 0, None), VMO, MMO) + WIND

H_GRID = np.arange(0, 43101, 100)
GS_MAX_ANY = float(np.max(gs_max(H_GRID)))
GS_MAX_ANY_OP = float(np.max(gs_max(H_GRID, False)))
CEIL = 43100.0                       # EASA TCDS IM.A.003 Iss 16 (pressure altitude; service limitation)
ROC_MAX, ROD_MAX = 6000.0, 15000.0   # ASSUMPTION (ft/min)
ACC_MAX = 3.0                        # ASSUMPTION (kt/s)
BANK_MAX = 60.0                      # ASSUMPTION (deg)
Z_SCREEN = 3.0                       # screen threshold: excess / SD > 3 (a descriptive ratio, not a probability)
Q_SCREEN = 0.99865                   # one-sided quantile equivalent of 3 SD, for simulated-null comparisons

# ---------------------------------------------------------------- times
def t(hms):
    h, m, s = hms.split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)

TIME_HALFWIDTH = {'military': 5.0, 'ssr': 2.5, 'acars': 1.0, 'civil_psr': 5.0}   # as planned in FREEZE.md

# ---------------------------------------------------------------- fixes
def range_on_leg(R_nm, a='VAMPI', b='MEKAR'):
    """Point on the VAMPI->MEKAR leg of N571 at range R_nm from Butterworth."""
    pa, pb = REF[a], REF[b]
    brg = bearing_deg(pa[0], pa[1], pb[0], pb[1])
    L = gc_dist_km(pa[0], pa[1], pb[0], pb[1])
    s = np.linspace(0, L, 4001)
    la, lo = dest(pa[0], pa[1], brg, s)
    rr = gc_dist_km(la, lo, *REF['WMKB']) / NM
    out = np.interp(np.asarray(R_nm), rr, s)
    return dest(pa[0], pa[1], brg, out)

BRG_N571 = float(bearing_deg(*REF['MEKAR'], *REF['NILAM']))
BRG_IGARI_IN = float(bearing_deg(*REF['IGARI'], 5.3, 102.8))

FIXES = [
    dict(id='A1', time='16:42:31', src='reconstructed', tkind='acars', model='ashton', latlon=(2.8, 101.7)),
    dict(id='A2', time='16:55:53', src='reconstructed', tkind='acars', model='ashton', latlon=(4.0, 102.2)),
    dict(id='A3', time='17:07:19', src='reconstructed', tkind='acars', model='ashton', latlon=(5.3, 102.8)),
    dict(id='T1', time='17:19:26', src='civil_ssr', tkind='ssr', model='along', ref='IGARI', brg=BRG_IGARI_IN,
         dbrg=5, d_nm=8.6, dd=0.5, cross=0.5),
    dict(id='T2', time='17:20:31', src='civil_ssr', tkind='ssr', model='along', ref='IGARI', brg=0, d_nm=0.0,
         dd=0.5, cross=0.5),
    dict(id='T3', time='17:21:13', src='civil_ssr', tkind='ssr', model='along', ref='IGARI', brg=0, dbrg=180,
         d_nm=3.2, dd=0.5, cross=0.5),
    dict(id='M1', time='17:52:31', src='military', tkind='military', model='polar', ref='PENANG_S', ref_sig=2.0,
         brg=180, dbrg=15, d_nm=10, dd=1.0),
    dict(id='C1', time='17:52:35', src='civil_psr', tkind='civil_psr', model='polar', ref='VPG', ref_sig=2.0,
         brg=180, dbrg=15, d_nm=6, dd=1.5, d_gauss=True),
    dict(id='M2', time='18:01:59', src='military', tkind='military', model='area', ref='PERAK', sig=5.0),
    dict(id='M3', time='18:22:12', src='military', tkind='military', model='along', ref='MEKAR', brg=BRG_N571,
         d_nm=10, dd=0.5, cross=0.5),
]
VARIANTS = [
    dict(id='M3n', time='18:22:12', src='military', tkind='military', model='along', ref='MEKAR', brg=0.0,
         d_nm=10, dd=0.5, cross=0.5, note='SIR PDF p. 328: about 10 nm north of MEKAR'),
    dict(id='M3b', time='18:22:12', src='military', tkind='military', model='range_on_leg', R=195,
         note='SIR PDF p. 50: about 195 nm from Butterworth, IF it refers to 18:22:12; on VAMPI-MEKAR leg'),
]
FX = {f['id']: f for f in FIXES}

def nominal(f):
    k = f['model']
    if k in ('ashton', 'digitised'): return tuple(f['latlon'])
    if k == 'along':
        w = REF[f['ref']]; return tuple(float(x) for x in dest(w[0], w[1], f['brg'], f['d_nm'] * NM))
    if k == 'polar':
        r = REF[f['ref']]; return tuple(float(x) for x in dest(r[0], r[1], f['brg'], f['d_nm'] * NM))
    if k == 'area': return REF[f['ref']]
    if k == 'range_on_leg': return tuple(float(x) for x in range_on_leg(f['R']))
    raise ValueError(k)

def fix_samples(f, n, centre=None, t_pub=None):
    """Samples of (lat, lon, time) under the description model of fix f. If centre is given, the description
    noise is centred there (synthetic controls: centre = the published synthetic position)."""
    k = f['model']
    if k == 'ashton':
        lat0, lon0 = f['latlon'] if centre is None else centre
        lat = lat0 + RNG.uniform(-0.05, 0.05, n); lon = lon0 + RNG.uniform(-0.05, 0.05, n)
    elif k == 'along':
        w = REF[f['ref']]
        if centre is not None:
            f = dict(f, d_nm=float(gc_dist_km(w[0], w[1], *centre) / NM),
                     brg=float(bearing_deg(w[0], w[1], *centre)), dbrg=0)
        d = f['d_nm'] + RNG.uniform(-f['dd'], f['dd'], n)
        brg = f['brg'] + RNG.uniform(-f['dbrg'], f['dbrg'], n) if f.get('dbrg') else f['brg']
        lat, lon = dest(w[0], w[1], brg, np.abs(d) * NM)
        lat, lon = jitter_nm(lat, lon, f['cross'], n)
    elif k == 'polar':
        r = REF[f['ref']]
        rl, ro = jitter_nm(np.full(n, r[0]), np.full(n, r[1]), f['ref_sig'], n)
        d = f['d_nm'] + (RNG.normal(0, f['dd'], n) if f.get('d_gauss') else RNG.uniform(-f['dd'], f['dd'], n))
        brg = RNG.uniform(f['brg'] - f['dbrg'], f['brg'] + f['dbrg'], n)
        lat, lon = dest(rl, ro, brg, d * NM)
    elif k == 'area':
        r = REF[f['ref']]
        lat, lon = jitter_nm(np.full(n, r[0]), np.full(n, r[1]), f['sig'], n)
    elif k == 'range_on_leg':
        lat, lon = range_on_leg(RNG.uniform(f['R'] - 2.5, f['R'] + 2.5, n))
    elif k == 'digitised':
        lat, lon = jitter_nm(np.full(n, f['latlon'][0]), np.full(n, f['latlon'][1]), f['sig'], n)
    else:
        raise ValueError(k)
    if centre is not None and k not in ('ashton', 'along'):
        nom = nominal(f)
        lat = lat - nom[0] + centre[0]; lon = lon - nom[1] + centre[1]
    if f['src'] == 'military':
        lat, lon = jitter_nm(lat, lon, sensor_sigma_nm(np.mean(lat), np.mean(lon)), n)
    w = TIME_HALFWIDTH[f['tkind']]
    t0 = t(f['time']) if t_pub is None else t_pub
    return lat, lon, t0 + RNG.uniform(-w, w, n)

# Fig 1.1B blips (time, height ft, speed kt) and text headings
BLIPS = [('17:21:13', 31150, 451), ('17:24:57', 31150, 451), ('17:37:35', 39116, 529),
         ('17:37:59', 24450, 532), ('17:45:00', 47500, 571), ('17:52:31', 44700, 525),
         ('17:54:52', 36700, 501), ('18:00:59', 58200, 589), ('18:01:59', 4800, 492),
         ('18:03:09', 4800, 500), ('18:15:25', 29500, 516), ('18:22:12', 29500, 516)]
SIG_H, SIG_V = 1000.0, 15.0     # ASSUMPTION: per-blip errors (no published error)
HEADINGS = [('17:24:57', 273, 'time imputed'), ('17:37:59', 239, ''), ('17:52:31', 261, ''),
            ('18:01:59', 22, ''), ('18:22:12', 285, 'stated for 18:15:25-18:22:12')]
# Fig 1.1G label speed fields (4-digit field read as ground speed in kt: an inference), descriptive only
FIG11G = [('MAS370', '16:58:43.48', 471, '0471'), ('MAS370', '17:07:08.2x', 467, '0467 (time .28 or .26)'),
          ('MAS370', '17:19:45.48', 473, '0473'), ('P1778', '17:30:37.02', 476, '0476'),
          ('P1793', '17:38:56.90', 501, '0501'), ('P1805', '17:47:01.62', None, '059x (0590 or 0594)'),
          ('P1812', '17:51:44.38', None, '060x (0601 or 0607)')]

# ---------------------------------------------------------------- S1 (shared draws across legs)
CHAIN = ['A1', 'A2', 'A3', 'T1', 'T2', 'T3', 'M1', 'M2', 'M3']

def sample_all(fixes, n, centres=None, t_pubs=None):
    S = {}
    for f in fixes:
        c = None if centres is None else centres[f['id']]
        tp = None if t_pubs is None else t_pubs[f['id']]
        S[f['id']] = fix_samples(f, n, c, tp)
    return S

def leg_speed(S, a, b):
    la, oa, ta = S[a]; lb, ob, tb = S[b]
    d = gc_dist_km(la, oa, lb, ob); dt = tb - ta
    return d / dt / KT, d, dt

def summarise_speed(v, dt):
    med, sd = float(np.median(v)), float(np.std(v))
    z = (med - GS_MAX_ANY) / sd
    return dict(v_med=med, v_sd=sd, v_p2=float(np.percentile(v, 2.5)), v_p97=float(np.percentile(v, 97.5)),
                dt_s=float(np.median(dt)), ratio_over_gsmax=z, ratio_over_gsmax_operational=(med - GS_MAX_ANY_OP) / sd,
                decision='exceeds_screen' if z > Z_SCREEN else 'within_screen',
                below_cruise_note=bool((480 - med) / sd > 3))

def run_chain(S):
    out = []
    for a, b in zip(CHAIN[:-1], CHAIN[1:]):
        v, d, dt = leg_speed(S, a, b)
        s = summarise_speed(v, dt); s['chord_nm_med'] = float(np.median(d) / NM)
        out.append((a, b, s))
    return out

# ---------------------------------------------------------------- S2-S5 (propagated, as planned) and fixed-time (v1)
def blip_tests(blips, n=N, propagate=True, sig_h=SIG_H, sig_v=SIG_V, t_override=None):
    tt = np.array([t(b[0]) for b in blips]) if t_override is None else np.asarray(t_override)
    H = np.array([b[1] for b in blips], float); V = np.array([b[2] for b in blips], float)
    if propagate:
        Ts = tt[None] + RNG.uniform(-5, 5, (n, len(tt)))
    else:
        Ts = np.repeat(tt[None], n, 0)
    Hs = H[None] + RNG.normal(0, sig_h, (n, len(H)))
    Vs = V[None] + RNG.normal(0, sig_v, (n, len(V)))
    rows = []
    for i in range(len(H)):
        zc = (H[i] - CEIL) / sig_h
        hs = Hs[:, i] if propagate else np.full(n, min(H[i], CEIL))
        exc = Vs[:, i] - gs_max(np.minimum(hs, CEIL))
        zs = float(np.median(exc) / np.std(exc))
        rows.append(dict(time=blips[i][0], h=H[i], v=V[i], ratio_ceiling=zc,
                         decision_ceiling='exceeds_screen' if zc > Z_SCREEN else 'within_screen',
                         breakeven_sig_h=float(max(H[i] - CEIL, 0) / 3),
                         speed_excess_med=float(np.median(exc)), speed_excess_sd=float(np.std(exc)), ratio_speed=zs,
                         decision_speed='exceeds_screen' if zs > Z_SCREEN else 'within_screen'))
    pairs = []
    for i in range(len(H) - 1):
        dt = Ts[:, i + 1] - Ts[:, i]
        rate = (Hs[:, i + 1] - Hs[:, i]) / dt * 60
        med = float(np.median(rate)); sd = float(np.std(rate))
        lim = ROC_MAX if med > 0 else ROD_MAX
        z = (abs(med) - lim) / sd
        # alternative estimand: height-change excess over what the limit allows in the interval (ft)
        hx = np.abs(Hs[:, i + 1] - Hs[:, i]) - lim * dt / 60
        zh = float(np.median(hx) / np.std(hx))
        acc = (Vs[:, i + 1] - Vs[:, i]) / dt
        za = (abs(float(np.median(acc))) - ACC_MAX) / float(np.std(acc))
        dt0 = tt[i + 1] - tt[i]
        be = max(abs(H[i + 1] - H[i]) / dt0 * 60 - lim, 0) / 3 * dt0 / 60 / math.sqrt(2)
        pairs.append(dict(t1=blips[i][0], t2=blips[i + 1][0], dt=float(dt0), rate_med=med, rate_sd=sd,
                          rate_p2=float(np.percentile(rate, 2.5)), rate_p97=float(np.percentile(rate, 97.5)),
                          ratio_rate=z, decision_rate='exceeds_screen' if z > Z_SCREEN else 'within_screen',
                          ratio_height_excess=zh, breakeven_sig_h_fixed_time=be,
                          acc_med=float(np.median(acc)), ratio_acc=za,
                          decision_acc='exceeds_screen' if za > Z_SCREEN else 'within_screen'))
    return rows, pairs

def heading_tests():
    out = []
    for (t1, a, _), (t2, b, _) in zip(HEADINGS[:-1], HEADINGS[1:]):
        d = (b - a + 540) % 360 - 180
        rate = abs(d) / (t(t2) - t(t1))
        omax = math.degrees(9.80665 * math.tan(math.radians(BANK_MAX)) / (500 * 0.514444))
        out.append(dict(t1=t1, t2=t2, min_turn_deg=d, mean_rate_deg_s=rate, limit=omax,
                        decision='exceeds_screen' if rate > omax else 'within_screen',
                        note='nominal mean rate over the interval; no heading error law'))
    return out

def min_turn_for_chord(chord_nm, v_kt, dt):
    ratio = chord_nm / (v_kt * dt / 3600)
    if ratio >= 1: return 0.0
    th = np.linspace(1e-4, 2 * np.pi, 200000)
    return float(np.degrees(th[np.argmin(np.abs(np.sin(th / 2) / (th / 2) - ratio))]))

def bank_for_rate(rate_deg_s, v_kt):
    return float(np.degrees(np.arctan(np.radians(rate_deg_s) * v_kt * 0.514444 / 9.80665)))

# ---------------------------------------------------------------- S8: agreement of two descriptions (simulated null)
def agreement(fa, fb, allowance_nm=0.0, n=N):
    na, nb = nominal(fa), nominal(fb)
    D = float(gc_dist_km(na[0], na[1], nb[0], nb[1]) / NM)
    la, lo, _ = fix_samples(fa, n); lb, ob, _ = fix_samples(fb, n)
    ea = np.stack(local_en_nm(la, lo, na[0], na[1]), -1); eb = np.stack(local_en_nm(lb, ob, nb[0], nb[1]), -1)
    null = np.linalg.norm(ea - eb, axis=1)          # separation if both described the same true point
    q = float(np.quantile(null, Q_SCREEN))
    stat = D - allowance_nm
    return dict(a=fa['id'], b=fb['id'], nominal_sep_nm=D, allowance_nm=allowance_nm,
                null_median_nm=float(np.median(null)), null_q99865_nm=q,
                null_exceedance_fraction=float(np.mean(null >= stat)),
                decision='exceeds_screen' if stat > q else 'within_screen')

# ---------------------------------------------------------------- BTO ring
C_KM_US = 299792.458e-6
GES = np.array([-2368.8, 4881.1, -3342.0])
SAT_1825 = np.array([18136.7, 38071.8, 1148.5]) + 27 * np.array([0.00188, -0.00117, 0.02690])
BTO_1825, BIAS = 12520.0, -495679.0
SIG_BTO = 62.0
T_1825 = t('18:25:27')

def ecef(lat, lon, h_ft):
    a, f = 6378.137, 1 / 298.257223563
    e2 = f * (2 - f)
    p, l = to_rad(lat), to_rad(lon)
    h = np.asarray(h_ft) * 0.0003048
    Nn = a / np.sqrt(1 - e2 * np.sin(p) ** 2)
    return np.stack([(Nn + h) * np.cos(p) * np.cos(l), (Nn + h) * np.cos(p) * np.sin(l),
                     (Nn * (1 - e2) + h) * np.sin(p)], -1)

def sat_range(lat, lon, h_ft):
    return np.linalg.norm(ecef(lat, lon, h_ft) - SAT_1825, axis=-1)

def ring_range(bto):
    return C_KM_US * (bto - BIAS) / 2 - np.linalg.norm(SAT_1825 - GES)

def forward_root(lat, lon, h_ft, R, brg, smax=400.0):
    """Forward distance (km) along brg to range R; NaN if no forward intersection within smax."""
    f0 = sat_range(lat, lon, h_ft) - R
    la1, lo1 = dest(lat, lon, brg, np.full_like(lat, smax))
    f1 = sat_range(la1, lo1, h_ft) - R
    ok = np.sign(f0) != np.sign(f1)
    a, b = np.zeros_like(lat), np.full_like(lat, smax)
    for _ in range(50):
        m = (a + b) / 2
        la, lo = dest(lat, lon, brg, m)
        fm = sat_range(la, lo, h_ft) - R
        left = np.sign(fm) == np.sign(f0)
        a = np.where(left, m, a); b = np.where(left, b, m)
    return np.where(ok, (a + b) / 2, np.nan), f0

def min_distance(lat, lon, h_ft, R):
    """Absolute minimum surface distance to the ring: search bearings, take the smallest forward root."""
    best = np.full_like(lat, np.inf)
    for brg in np.arange(0, 360, 5.0):
        d, _ = forward_root(lat, lon, h_ft, R, np.full_like(lat, brg))
        best = np.fmin(best, np.where(np.isfinite(d), d, np.inf))
    return best

def ring_test(f, n=4000):
    lat, lon, tt = fix_samples(f, n)
    h = RNG.uniform(25000, 40000, n)
    R = ring_range(BTO_1825 + RNG.normal(0, SIG_BTO, n))
    dt = T_1825 - tt
    res = dict(fix=f['id'], n=n)
    dmin = min_distance(lat, lon, h, R)
    _, f0 = forward_root(lat, lon, h, R, np.zeros_like(lat))
    res['frac_already_inside_ring'] = float(np.mean(f0 < 0))
    v = dmin / dt / KT
    res['min_abs'] = dict(v_med=float(np.median(v)), v_sd=float(np.std(v)), v_p2=float(np.percentile(v, 2.5)),
                          v_p97=float(np.percentile(v, 97.5)))
    for name, brg in (('track285', 285.0), ('N571', BRG_N571)):
        d, _ = forward_root(lat, lon, h, R, np.full(n, brg))
        v = d / dt / KT
        res[name] = dict(no_forward_intersection_frac=float(np.mean(~np.isfinite(v))),
                         v_med=float(np.nanmedian(v)), v_sd=float(np.nanstd(v)),
                         v_p2=float(np.nanpercentile(v, 2.5)), v_p97=float(np.nanpercentile(v, 97.5)),
                         ratio_over_gsmax=float((np.nanmedian(v) - GS_MAX_ANY) / np.nanstd(v)))
    return res

# ---------------------------------------------------------------- digitisation (DSTG Figs 4.1, 4.3)
TOWNS = {'Kota Bharu': (6.133, 102.250), 'Kuala Terengganu': (5.32917, 103.13611), 'Kuantan': (3.817, 103.333),
         'Kuala Lumpur': (3.14778, 101.69528), 'Medan': (3.58944, 98.67389), 'Ipoh': (4.59722, 101.07500),
         'Sungai Petani': (5.650, 100.500), 'Malacca': (2.19444, 102.24861),
         'Banda Aceh': (5.55, 95.3175), 'Lhokseumawe': (5.18806, 97.14028)}
# pixels in 150-dpi renders of DSTG PDF pages 33 (Fig 4.1) and 35 (Fig 4.3); origin = page top-left
PX41 = {'Kota Bharu': (612, 272.5), 'Kuala Terengganu': (667.5, 323.5), 'Kuantan': (679, 421),
        'Kuala Lumpur': (572, 466.5), 'Medan': (377, 437.5), 'Ipoh': (535, 373.5),
        'Sungai Petani': (497, 302.5), 'Malacca': (606.5, 525)}
PX41_END = (229, 243.5)
PX43 = {'Banda Aceh': (209.5, 409.5), 'Lhokseumawe': (442, 464.5)}
PX43_END = (343, 279.5)
PX43_ARC = [(292.5, 122), (307.5, 225), (312, 265), (314.5, 279.5), (316, 295), (340, 538)]

def affine_fit(names, px, geo):
    A = np.array([[geo[k][1], geo[k][0], 1] for k in names]); P = np.array([px[k] for k in names])
    M, *_ = np.linalg.lstsq(A, P, rcond=None)
    return M

def affine_inv(M, xy):
    lon, lat = np.linalg.solve(M[:2].T, np.asarray(xy) - M[2])
    return float(lat), float(lon)

def georef41():
    names = list(PX41)
    M = affine_fit(names, PX41, TOWNS)
    loo, jack = [], []
    for k in names:
        Mk = affine_fit([o for o in names if o != k], PX41, TOWNS)
        lat, lon = affine_inv(Mk, PX41[k])
        dn, de = local_en_nm(lat, lon, *TOWNS[k])
        loo.append(dict(town=k, miss_nm=float(math.hypot(dn, de)), dn=float(dn), de=float(de)))
        jack.append(affine_inv(Mk, PX41_END))
    rms_axis = math.sqrt(np.mean([r['dn'] ** 2 + r['de'] ** 2 for r in loo]) / 2)
    end = affine_inv(M, PX41_END)
    J = np.array([local_en_nm(a, b, *end) for a, b in jack])
    nJ = len(J)
    se_jack = np.sqrt((nJ - 1) / nJ * np.sum((J - J.mean(0)) ** 2, axis=0))   # (north, east) nm
    shifts = np.hypot(J[:, 0], J[:, 1])
    px_per_nm = np.linalg.norm(M[0, :]) / 60 / math.cos(math.radians(5))
    sig = math.sqrt(rms_axis ** 2 + float(np.mean(se_jack ** 2)) + (1 / px_per_nm) ** 2)
    return dict(loo=loo, rms_axis_nm=rms_axis, jackknife_se_nm=[float(x) for x in se_jack],
                drop_one_endpoint_shift_nm=dict(zip(names, [float(x) for x in shifts])),
                px_per_nm=float(px_per_nm), sig_nm=sig, end_latlon=end)

def similarity43():
    lat0 = 6.0; c = math.cos(math.radians(lat0))
    a, b = 'Banda Aceh', 'Lhokseumawe'
    za, zb = complex(TOWNS[a][1] * c, -TOWNS[a][0]), complex(TOWNS[b][1] * c, -TOWNS[b][0])
    wa, wb = complex(*PX43[a]), complex(*PX43[b])
    s = (wb - wa) / (zb - za); t0 = wa - s * za
    def inv(xy):
        z = (complex(*xy) - t0) / s
        return float(-z.imag), float(z.real / c)
    return dict(inv=inv, px_per_nm=abs(s) / 60, rot_deg=math.degrees(math.atan2(s.imag, s.real)))

# ---------------------------------------------------------------- S9: civil Kota Bharu PSR (Fig 1.1F), scale-free
# pixels in a 300-dpi render of SIR PDF page 58 cropped to PDF points (120, 200, 400, 380):
# px = (x_pt - 120) * 300/72, py = (y_pt - 200) * 300/72
KB = [('P1778', '17:30:33.14', (1074, 174)), ('P1778', '17:32:39.00', (993, 247)),
      ('P1778', '17:34:44.79', (908, 318)), ('P1778', '17:36:50.32', (808, 367)),
      ('P1793', '17:38:55.00', (688, 440)), ('P1793', '17:41:00.82', (589, 503)),
      ('P1793', '17:43:06.89', (486, 570))]
KB_SIG_PX = 4.0
KB_GAP = 3   # segment index spanning P1778 -> P1793

def kb_test(points=KB, n=N):
    tt = np.array([t(x[1]) for x in points]); P = np.array([x[2] for x in points], float)
    Ps = P[None] + RNG.normal(0, KB_SIG_PX, (n, len(points), 2))
    seg = np.diff(Ps, axis=1); d = np.linalg.norm(seg, axis=-1); v = d / np.diff(tt)
    ref = [i for i in range(v.shape[1]) if i != KB_GAP]
    ratio = v / v[:, ref].mean(axis=1)[:, None]
    ang = np.degrees(np.arctan2(seg[..., 1], seg[..., 0])); turn = np.diff(ang, axis=1)
    vabs = ratio * RNG.normal(500, 30, n)[:, None]       # ASSUMPTION for an absolute-scale illustration only
    segs = [dict(seg=f'{points[i][1]} -> {points[i+1][1]}', ratio_med=float(np.median(ratio[:, i])),
                 ratio_sd=float(np.std(ratio[:, i])), v_kt_if_500_30=float(np.median(vabs[:, i])),
                 v_kt_sd_if_500_30=float(np.std(vabs[:, i]))) for i in range(v.shape[1])]
    turns = [dict(at=points[i + 1][1], dpsi_deg=float(np.median(turn[:, i])), sd_deg=float(np.std(turn[:, i])))
             for i in range(turn.shape[1])]
    return dict(segments=segs, turns=turns, decision='descriptive (no scale-free envelope)')

# ---------------------------------------------------------------- synthetic truth and controls (S1-S5 pipeline only)
def synthetic_truth():
    pts = [REF['WMKK'], (4.0, 102.2), (5.3, 102.8), REF['IGARI'], (7.05, 103.62), (6.6, 102.9), REF['WMKC'],
           (5.05, 100.25), REF['PERAK'], REF['VAMPI'], REF['MEKAR'], REF['NILAM'], (7.2, 94.6)]
    seg = [float(gc_dist_km(*pts[i], *pts[i + 1])) for i in range(len(pts) - 1)]
    cum = np.concatenate([[0], np.cumsum(seg)])
    def pos_at(ts):
        tt = t('16:42:31'); s = 0.0
        while tt < ts:
            step = min(1.0, ts - tt); s += (330.0 if tt < t('16:55:53') else 480.0) * KT * step; tt += step
        i = max(min(np.searchsorted(cum, s) - 1, len(seg) - 1), 0)
        b = bearing_deg(*pts[i], *pts[i + 1])
        return tuple(float(x) for x in dest(pts[i][0], pts[i][1], b, s - cum[i]))
    return {f['id']: pos_at(t(f['time'])) for f in FIXES}

def publish_synthetic(truth):
    """One published-style dataset: truth + one draw of description noise (outer noise), noisy times."""
    cen, tp = {}, {}
    for f in FIXES:
        la, lo, tt = fix_samples(f, 1, truth[f['id']])
        cen[f['id']] = (float(la[0]), float(lo[0])); tp[f['id']] = float(tt[0])
    return cen, tp

def analyse_synthetic(cen, tp, n=400):
    S = sample_all([FX[i] for i in CHAIN], n, cen, tp)
    flags = [f'{a}->{b}' for a, b, s in run_chain(S) if s['decision'] == 'exceeds_screen']
    return flags

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [max(0.0, c - h), min(1.0, c + h)]

def controls(R=1000, Rp=200):
    truth = synthetic_truth()
    out = {}
    fp = 0
    for r in range(R):
        cen, tp = publish_synthetic(truth)
        flags = analyse_synthetic(cen, tp)
        tb = [t(b[0]) + RNG.uniform(-5, 5) for b in BLIPS]
        hb = [(b[0], 35000 + RNG.normal(0, SIG_H), 480 + RNG.normal(0, SIG_V)) for b in BLIPS]
        rows, prs = blip_tests(hb, n=400, propagate=True, t_override=tb)
        anyb = any(x['decision_ceiling'] != 'within_screen' or x['decision_speed'] != 'within_screen' for x in rows) or \
            any(p['decision_rate'] != 'within_screen' or p['decision_acc'] != 'within_screen' for p in prs)
        fp += bool(flags) or anyb
    out['C1'] = dict(trials=R, any_flag=fp, fraction=fp / R, wilson95=wilson(fp, R),
                     pass_=bool(fp / R <= 0.05),
                     scope='S1-S5 only; synthetic track has sharp corners and a 330->480 kt step; one outer noise draw per trial')
    power = []
    for fid in CHAIN:
        for km in (5, 10, 20, 30, 50):
            det = 0
            for r in range(Rp):
                cen, tp = publish_synthetic(truth)
                la, lo = dest(cen[fid][0], cen[fid][1], float(RNG.uniform(0, 360)), float(km))
                cen[fid] = (float(la), float(lo))      # planted error in the published record
                flags = analyse_synthetic(cen, tp)
                det += any(fid in fl.split('->') for fl in flags)
            power.append(dict(fix=fid, jump_km=km, trials=Rp, detected=det, fraction=det / Rp, wilson95=wilson(det, Rp)))
    out['power'] = power
    c2 = [p for p in power if p['fix'] == 'T3' and p['jump_km'] == 30][0]
    out['C2'] = dict(c2, pass_=bool(c2['fraction'] >= 0.95))
    return out

# ---------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    res = dict(version='2', seed=SEED, envelope=dict(
        GS_MAX_ANY=GS_MAX_ANY, GS_MAX_ANY_OP=GS_MAX_ANY_OP, CEIL=CEIL, ROC_MAX=ROC_MAX, ROD_MAX=ROD_MAX,
        ACC_MAX=ACC_MAX, BANK_MAX=BANK_MAX, WIND=WIND, VMO=VMO, MMO=MMO, Z_SCREEN=Z_SCREEN,
        gs_max_at_4800=float(gs_max(4800)), gs_max_op_at_4800=float(gs_max(4800, False))))
    # controls first; gate below
    c = controls()
    res['controls'] = c
    # C3: real pre-17:21 pairs, same machinery
    S = sample_all(FIXES, N)
    chain = run_chain(S)
    c3 = [x for x in chain if x[1] in ('A2', 'A3', 'T1', 'T2')]
    res['controls']['C3'] = dict(pairs=c3, pass_=all(s['decision'] == 'within_screen' for *_, s in c3))
    # georeferencing and C4
    g41 = georef41(); s43 = similarity43()
    end43 = s43['inv'](PX43_END)
    R0 = float(ring_range(BTO_1825))
    offs, sigs = [], []
    sig43 = g41['sig_nm']        # ASSUMPTION: Fig 4.3 position uncertainty taken equal to Fig 4.1's (unvalidated)
    for p in PX43_ARC:
        la, lo = s43['inv'](p)
        b = float(bearing_deg(la, lo, 0.6, 64.5))
        la2, lo2 = dest(la, lo, b, 1.0)
        grad = float(sat_range(la, lo, 35000) - sat_range(la2, lo2, 35000))
        offs.append(float((sat_range(la, lo, 35000) - R0) / grad))
        sigs.append(math.hypot(sig43 * NM, C_KM_US * SIG_BTO / 2 / grad))
    zc4 = max(abs(o) / s for o, s in zip(offs, sigs))
    res['controls']['C4'] = dict(offsets_km=offs, sigma_km=sigs, max_ratio=zc4, pass_=bool(zc4 < 3),
                                 note='six correlated evaluations of one drawing: one check, not six')
    gate = dict(C1=c['C1']['pass_'], C2=c['C2']['pass_'], C3=res['controls']['C3']['pass_'], C4=bool(zc4 < 3))
    res['gate'] = gate
    res['status'] = 'controls passed' if all(gate.values()) else 'CONTROLS FAILED: results below are not interpretable'
    res['georef41'] = g41
    res['georef43'] = dict(px_per_nm=s43['px_per_nm'], rot_deg=s43['rot_deg'], sig_nm_assumed=sig43, end_latlon=end43)
    dig = [dict(id='M3c', time='18:22:12', src='military', tkind='military', model='digitised',
                latlon=g41['end_latlon'], sig=g41['sig_nm'])]
    if gate['C4']:
        dig.append(dict(id='M3d', time='18:22:12', src='military', tkind='military', model='digitised',
                        latlon=end43, sig=sig43))
    # nominal positions
    res['nominal_positions'] = {f['id']: nominal(f) for f in FIXES + VARIANTS + dig}
    # S1
    res['S1'] = chain
    var = []
    m2 = S['M2']
    for f in VARIANTS + dig:
        la, lo, tt = fix_samples(f, N)
        S2 = dict(M2=m2, X=(la, lo, tt))
        v, d, dt = leg_speed(S2, 'M2', 'X')
        var.append(('M2', f['id'], summarise_speed(v, dt)))
    res['S1_variants_1822'] = var
    # S2-S5: as planned (propagated) and as first executed (fixed time, exact altitude for speed limit)
    rows, prs = blip_tests(BLIPS, propagate=True)
    rows1, prs1 = blip_tests(BLIPS, propagate=False)
    res['S2_S4_propagated'] = rows; res['S3_S5_propagated'] = prs
    res['S2_S4_fixed_time_v1'] = rows1; res['S3_S5_fixed_time_v1'] = prs1
    res['S6'] = heading_tests()
    # S7
    def rep_mean(t1, t2):
        vs = [v for tm, _, v in BLIPS if t(t1) <= t(tm) <= t(t2)]
        return float(np.mean(vs)), len(vs)
    s7 = []
    for a, b, s in chain:
        if (a, b) in (('M1', 'M2'), ('M2', 'M3')):
            vr, nr = rep_mean(FX[a]['time'], FX[b]['time'])
            sig = math.hypot(s['v_sd'], SIG_V / math.sqrt(nr))
            s7.append(dict(pair=f'{a}->{b}', implied=s['v_med'], reported_unweighted_mean=vr, n=nr,
                           ratio=(s['v_med'] - vr) / sig))
    res['S7'] = s7
    # S8
    allow = GS_MAX_ANY * 4 / 3600
    res['S8'] = [agreement(FX['M3'], VARIANTS[1]), agreement(FX['M3'], VARIANTS[0]),
                 agreement(FX['M1'], FX['C1'], allowance_nm=allow)] + [agreement(FX['M3'], f) for f in dig]
    # S9
    res['S9'] = kb_test()
    alt = [KB[0], KB[1], (KB[2][0], KB[2][1], (908, 312)), KB[3], KB[4], KB[5], (KB[6][0], KB[6][1], (486, 565))]
    res['S9_alt_readings'] = kb_test(alt)
    # S10
    res['ring'] = dict(R_km=R0, sat=SAT_1825.tolist(), sigma_bto_us=SIG_BTO)
    m = REF['MEKAR']; s_grid = np.linspace(-80, 80, 3201)
    la, lo = dest(m[0], m[1], BRG_N571, s_grid * NM)
    rr = sat_range(la, lo, 35000) - R0
    res['ring']['crosses_N571_nm_after_MEKAR_35kft'] = float(s_grid[int(np.argmin(np.abs(rr)))])
    res['S10'] = [ring_test(f) for f in [FX['M3']] + VARIANTS + dig]
    # Fig 1.1G label speed fields (descriptive)
    res['fig11g_speeds'] = [dict(track=a, time=b, speed=v, reading=r,
                                 ratio_over_gsmax=None if v is None else (v - GS_MAX_ANY) / SIG_V)
                            for a, b, v, r in FIG11G]
    # written even when a control fails (status field says so); the exit code below then fails the run
    with open(os.path.join(OUT, 'results.json'), 'w') as fh:
        json.dump(res, fh, indent=1, default=lambda o: o.item() if isinstance(o, np.generic) else str(o))
    print(res['status'], gate)
    if not all(gate.values()):
        sys.exit(2)

if __name__ == '__main__':
    main()
