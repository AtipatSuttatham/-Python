"""หาว่าแต่ละบรรทัดของบทพูดจบตรงไหนในเสียงก้อนยาว โดยเทียบกับเสียงอ้างอิงที่รู้จุดแบ่งบรรทัดอยู่แล้ว

ใช้กับเสียง Gemini (ส่งบทพูดรวมหลายบรรทัด ไม่มีเวลาของแต่ละบรรทัดกลับมา) เทียบกับเสียง Azure รายบรรทัดในแคช
หลักการ: แปลงเสียงทั้งสองเป็น MFCC ตัดช่วงเงียบออก แล้วจับคู่ด้วย dynamic time warping
ต้องมี numpy (BSD License): py -m pip install numpy
"""

import numpy as np

SR = 24000
HOP, WIN, FFT = 960, 1200, 2048     # เฟรมละ 40 ms


def _mel_bank(bands=26, top=8000):
    freqs = np.linspace(0, SR / 2, FFT // 2 + 1)
    mels = np.linspace(0, 2595 * np.log10(1 + top / 700), bands + 2)
    edges = 700 * (10 ** (mels / 2595) - 1)
    return np.array([np.clip(np.minimum((freqs - lo) / (mid - lo), (hi - freqs) / (hi - mid)), 0, None)
                     for lo, mid, hi in zip(edges, edges[1:], edges[2:])])


_BANK = _mel_bank()
_DCT = np.array([[np.cos(np.pi * k * (j + 0.5) / 26) for j in range(26)] for k in range(1, 14)])


def _features(pcm):
    """MFCC ของเฟรมที่มีเสียงพูด และลำดับเฟรมเหล่านั้นในเสียงเดิม"""
    x = np.frombuffer(pcm, "<i2").astype(float)
    count = (len(x) - WIN) // HOP + 1
    frames = x[np.arange(count)[:, None] * HOP + np.arange(WIN)] * np.hanning(WIN)
    peak = np.abs(frames).max(axis=1)
    voiced = np.flatnonzero(peak > peak.max() * 0.02)
    power = np.abs(np.fft.rfft(frames[voiced], FFT)) ** 2
    return np.log(power @ _BANK.T + 1) @ _DCT.T, voiced


def _unit(feats, scale=True):
    """ปรับให้เสียงคนละคนเทียบกันได้"""
    if scale:
        feats = (feats - feats.mean(axis=0)) / feats.std(axis=0)
    return feats / np.linalg.norm(feats, axis=1)[:, None]


def _warp(a, b):
    """dynamic time warping ทีละแนวทแยง คืนคู่เฟรม (i ใน a, j ใน b)"""
    n, m = len(a), len(b)
    cost = (1 - a @ b.T).astype(np.float32)
    step = np.zeros((n, m), np.uint8)
    prev = prev2 = np.full(n + 1, np.inf)
    for d in range(n + m - 1):
        i = np.arange(max(0, d - m + 1), min(n - 1, d) + 1)
        c = cost[i, d - i]
        options = np.stack([prev2[i] + 2 * c, prev[i] + 1.3 * c, prev[i + 1] + 1.3 * c])
        if d == 0:
            options[0, 0] = 0
        best = options.argmin(axis=0)
        cur = np.full(n + 1, np.inf)
        cur[i + 1] = options[best, np.arange(len(i))]
        step[i, d - i] = best
        prev2, prev = prev, cur
    i, j, path = n - 1, m - 1, [(n - 1, m - 1)]
    while i or j:
        s = step[i, j]
        if j == 0 or (i and s == 1):
            i -= 1
        elif i == 0 or s == 2:
            j -= 1
        else:
            i, j = i - 1, j - 1
        path.append((i, j))
    return np.array(path[::-1])


def line_ends(refs, pcm):
    """เวลา (วินาที) ใน pcm ที่แต่ละบรรทัดจบ ยกเว้นบรรทัดสุดท้าย refs = เสียงอ้างอิงรายบรรทัด"""
    parts = [_features(ref)[0] for ref in refs]
    feats, voiced = _features(pcm)
    path = _warp(_unit(np.concatenate(parts)), _unit(feats))
    times = []
    for end in np.cumsum([len(p) for p in parts])[:-1]:
        near = path[(path[:, 0] >= end - 1) & (path[:, 0] <= end), 1]
        times.append((voiced[near].mean() * HOP + WIN / 2) / SR)
    return times


def match_costs(refs, k, pcm, spans):
    """บรรทัดที่ k ตรงกับเสียงแต่ละช่วงใน spans (วินาที) แค่ไหน ยิ่งน้อยยิ่งตรง"""
    parts = [_features(ref)[0] for ref in refs]
    whole = np.concatenate(parts)
    feats, voiced = _features(pcm)
    times = voiced * HOP / SR
    ref = _unit((parts[k] - whole.mean(axis=0)) / whole.std(axis=0), scale=False)
    feats = (feats - feats.mean(axis=0)) / feats.std(axis=0)
    costs = []
    for start, end in spans:
        part = _unit(feats[(times >= start) & (times < end)], scale=False)
        path = _warp(ref, part)
        costs.append(float(np.mean(1 - (ref[path[:, 0]] * part[path[:, 1]]).sum(axis=1))))
    return costs
