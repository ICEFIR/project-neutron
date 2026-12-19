#!/usr/bin/env python3
"""Deterministic procedural DSP audio generator & validator for Project Neutron.

Synthesizes Minecraft 1.21.1-ready Vorbis `.ogg` sound effects (44.1 kHz, mono for 3D
spatial cues, stereo for 2D altitude beds) and `sounds.json` using numpy + scipy + ffmpeg.
Every SoundId stays aligned 1:1 with `sim/neutron-sim/src/audio.rs`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import numpy as np
from scipy import signal

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_ROOT = REPO_ROOT / "mod" / "src" / "main" / "resources" / "assets" / "neutron"
SOUNDS_DIR = ASSETS_ROOT / "sounds"
SOUNDS_JSON = ASSETS_ROOT / "sounds.json"
LANG_EN_US = ASSETS_ROOT / "lang" / "en_us.json"
RUST_AUDIO_RS = REPO_ROOT / "sim" / "neutron-sim" / "src" / "audio.rs"
JAVA_BRIDGE = REPO_ROOT / "mod" / "src" / "main" / "java" / "dev" / "projectneutron" / "neutron" / "sim" / "NativeSimBridge.java"

SAMPLE_RATE = 44100


@dataclass(frozen=True)
class SoundSpec:
    sound_id: int
    event_key: str
    subtitle: str
    rel_paths: tuple[str, ...]
    stereo: bool
    stream: bool
    synth: Callable[[np.random.Generator, int], np.ndarray]


# ---------------------------------------------------------------------------
# DSP Building Blocks (deterministic, zero clipping, rich timbre)
# ---------------------------------------------------------------------------

def _time(duration: float) -> np.ndarray:
    return np.linspace(0.0, duration, int(SAMPLE_RATE * duration), endpoint=False, dtype=np.float64)


def _pink_noise(rng: np.random.Generator, n: int) -> np.ndarray:
    white = rng.standard_normal(n)
    freqs = np.fft.rfftfreq(n, d=1.0 / SAMPLE_RATE)
    spec = np.fft.rfft(white)
    scale = 1.0 / np.maximum(freqs, 20.0) ** 0.5
    spec *= scale
    out = np.fft.irfft(spec, n=n)
    peak = np.max(np.abs(out)) + 1e-12
    return out / peak


def _bandpass(x: np.ndarray, lo: float, hi: float, order: int = 3) -> np.ndarray:
    nyq = SAMPLE_RATE * 0.5
    sos = signal.butter(order, [max(10.0, lo) / nyq, min(nyq * 0.98, hi) / nyq], btype="band", output="sos")
    return signal.sosfilt(sos, x)


def _lowpass(x: np.ndarray, cutoff: float, order: int = 3) -> np.ndarray:
    nyq = SAMPLE_RATE * 0.5
    sos = signal.butter(order, min(nyq * 0.98, max(20.0, cutoff)) / nyq, btype="low", output="sos")
    return signal.sosfilt(sos, x)


def _highpass(x: np.ndarray, cutoff: float, order: int = 3) -> np.ndarray:
    nyq = SAMPLE_RATE * 0.5
    sos = signal.butter(order, min(nyq * 0.98, max(20.0, cutoff)) / nyq, btype="high", output="sos")
    return signal.sosfilt(sos, x)


def _simple_reverb(x: np.ndarray, rng: np.random.Generator, rt60: float = 1.4, wet: float = 0.35) -> np.ndarray:
    ir_len = int(SAMPLE_RATE * rt60)
    t_ir = np.linspace(0.0, rt60, ir_len, endpoint=False)
    decay = np.exp(-6.9 * t_ir / max(rt60, 0.05))
    ir = rng.standard_normal(ir_len) * decay
    ir = _lowpass(ir, 2400.0, order=2)
    ir /= np.max(np.abs(ir)) + 1e-12
    wet_sig = signal.fftconvolve(x, ir, mode="full")[: len(x) + int(SAMPLE_RATE * min(rt60 * 0.5, 0.8))]
    dry = np.pad(x, (0, len(wet_sig) - len(x)))
    return dry * (1.0 - wet) + wet_sig * wet


def _soft_clip(x: np.ndarray, drive: float = 1.2) -> np.ndarray:
    return np.tanh(x * drive) / math.tanh(drive)


def _normalize(x: np.ndarray, target_peak: float = 0.72) -> np.ndarray:
    peak = float(np.max(np.abs(x)))
    if peak < 1e-9:
        return x
    return (x / peak) * target_peak


def _smooth_gate(t: np.ndarray, onset: float, ramp_ms: float = 2.5) -> np.ndarray:
    ramp_sec = max(ramp_ms / 1000.0, 1.0 / SAMPLE_RATE)
    return np.clip((t - onset) / ramp_sec, 0.0, 1.0)


def _fade_edges(x: np.ndarray, fade_in_ms: float = 4.0, fade_out_ms: float = 25.0) -> np.ndarray:
    out = x.copy()
    fi = min(int(SAMPLE_RATE * fade_in_ms / 1000.0), out.shape[0] // 4)
    fo = min(int(SAMPLE_RATE * fade_out_ms / 1000.0), out.shape[0] // 2)
    if fi > 1:
        ramp = np.linspace(0.0, 1.0, fi)
        out[:fi] *= ramp[:, None] if out.ndim == 2 else ramp
    if fo > 1:
        ramp = np.linspace(1.0, 0.0, fo)
        out[-fo:] *= ramp[:, None] if out.ndim == 2 else ramp
    return out


def _crossfade_loop(x: np.ndarray, overlap_sec: float = 0.35) -> np.ndarray:
    ov = int(SAMPLE_RATE * overlap_sec)
    if x.shape[0] <= ov * 3:
        return x
    body = x[:-ov].copy()
    tail = x[-ov:]
    w = np.linspace(0.0, 1.0, ov)
    if x.ndim == 2:
        w = w[:, None]
    # Equal-power crossfade so seamless loops have no audible seam or volume dip.
    body[:ov] = body[:ov] * np.sin(w * math.pi * 0.5) + tail * np.cos(w * math.pi * 0.5)
    return body


# ---------------------------------------------------------------------------
# Sound Synthesizers (30 tailored Project Neutron cues)
# ---------------------------------------------------------------------------

def synth_leviathan_cannon(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(2.4)
    pitch = 1.0 + (variant - 0.5) * 0.07
    # Sub-bass breech punch (74 Hz -> 26 Hz)
    f_sub = (26.0 + 48.0 * np.exp(-t * 11.0)) * pitch
    sub = np.sin(2.0 * np.pi * np.cumsum(f_sub) / SAMPLE_RATE) * np.exp(-t * 3.1)
    # Sharp muzzle transient blast
    blast = _bandpass(rng.standard_normal(len(t)), 140.0, 3200.0) * np.exp(-t * 9.5)
    # Metallic breech ring + hydraulic honey-damper recoil groan (0.12s - 0.7s)
    breech = (np.sin(2.0 * np.pi * 310.0 * pitch * t) + 0.5 * np.sin(2.0 * np.pi * 745.0 * pitch * t)) * np.exp(-t * 16.0)
    groan_env = np.exp(-((t - 0.34) / 0.19) ** 2)
    groan = np.sin(2.0 * np.pi * (115.0 - 35.0 * t) * t) * groan_env * 0.25
    # Brass casing clank at 0.52s
    clank_t = np.maximum(0.0, t - 0.52)
    clank_mask = (t >= 0.52).astype(np.float64)
    clank = clank_mask * (np.sin(2.0 * np.pi * 1420.0 * clank_t) + 0.6 * np.sin(2.0 * np.pi * 2380.0 * clank_t)) * np.exp(-clank_t * 28.0) * 0.16
    raw = _soft_clip(sub * 1.4 + blast * 1.2 + breech * 0.35 + groan + clank, drive=1.9)
    out = _simple_reverb(raw, rng, rt60=1.9, wet=0.42)[: int(SAMPLE_RATE * 2.8)]
    return _normalize(_fade_edges(out, 2.0, 120.0))


def synth_leviathan_distant(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(2.8)
    pitch = 1.0 + (variant - 0.5) * 0.08
    rumble = _lowpass(_pink_noise(rng, len(t)), 240.0 * pitch, order=3)
    env = (1.0 - np.exp(-t * 18.0)) * np.exp(-t * 1.35)
    thump = np.sin(2.0 * np.pi * (38.0 * pitch) * t) * np.exp(-t * 2.6) * 0.55
    raw = (rumble * 1.3 + thump) * env
    out = _simple_reverb(raw, rng, rt60=2.2, wet=0.55)[: int(SAMPLE_RATE * 3.1)]
    return _normalize(_fade_edges(out, 15.0, 200.0))


def synth_railgun_fire(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.1)
    p = 1.0 + (variant - 0.5) * 0.08
    # Short capacitor pre-whine (0.0 - 0.12s)
    charge_mask = (t < 0.12).astype(np.float64)
    f_chg = (320.0 + 1700.0 * (np.minimum(t, 0.12) / 0.12) ** 2) * p
    charge = charge_mask * np.sin(2.0 * np.pi * np.cumsum(f_chg * charge_mask) / SAMPLE_RATE) * (t / 0.12) * 0.45
    # Supersonic whip-crack at 0.12s (phase starts cleanly at 0 with 2ms attack ramp)
    dt = np.maximum(0.0, t - 0.12)
    fire_mask = (t >= 0.12).astype(np.float64)
    fire_gate = _smooth_gate(t, 0.12, 1.5)
    crack = fire_gate * _highpass(rng.standard_normal(len(t)), 900.0) * np.exp(-dt * 26.0) * 1.4
    snap_f = (980.0 * np.exp(-dt * 18.0) + 65.0) * p
    snap = fire_gate * np.sin(2.0 * np.pi * np.cumsum(snap_f * fire_mask) / SAMPLE_RATE) * np.exp(-dt * 8.5) * 0.9
    ion_tail = fire_gate * _bandpass(rng.standard_normal(len(t)), 2200.0, 7500.0) * np.exp(-dt * 5.2) * 0.35
    out = _simple_reverb(_soft_clip(charge + crack + snap + ion_tail, 1.8), rng, rt60=0.9, wet=0.25)[: int(SAMPLE_RATE * 1.3)]
    return _normalize(_fade_edges(out, 2.0, 80.0))


def synth_ac6_missile_launch(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.95)
    p = 1.0 + (variant - 1.0) * 0.07
    # Cold-launch tube thump
    thump = np.sin(2.0 * np.pi * np.cumsum((55.0 + 105.0 * np.exp(-t * 28.0)) * p) / SAMPLE_RATE) * np.exp(-t * 16.0)
    # Tearing solid-rocket ignition roar (starts cleanly at 0.04s)
    dt = np.maximum(0.0, t - 0.04)
    ign_mask = (t >= 0.04).astype(np.float64)
    ign_gate = _smooth_gate(t, 0.04, 2.5)
    roar = ign_gate * _bandpass(rng.standard_normal(len(t)), 450.0, 5800.0) * (1.0 - np.exp(-dt * 35.0)) * np.exp(-dt * 3.8)
    whistle_f = (1250.0 + 620.0 * np.exp(-dt * 4.5)) * p
    whistle = ign_gate * np.sin(2.0 * np.pi * np.cumsum(whistle_f * ign_mask) / SAMPLE_RATE) * np.exp(-dt * 5.5) * 0.14
    out = _soft_clip(thump * 1.1 + roar * 0.95 + whistle, 1.5)
    return _normalize(_fade_edges(out, 2.0, 60.0))


def synth_ciws_burst(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.75)
    rate = 38.0 + variant * 3.0
    pulse = np.maximum(0.0, np.sin(2.0 * np.pi * rate * t)) ** 4
    gate = (1.0 - np.exp(-t * 40.0)) * np.exp(-np.maximum(0.0, t - 0.55) * 18.0)
    noise = _bandpass(rng.standard_normal(len(t)), 350.0, 4600.0)
    bark = np.sin(2.0 * np.pi * 155.0 * t) * 0.45 + noise * 0.85
    motor = np.sin(2.0 * np.pi * (420.0 + 180.0 * t) * t) * 0.16
    out = _soft_clip((bark * pulse + motor) * gate, 1.7)
    return _normalize(_fade_edges(out, 3.0, 45.0))


def synth_flak_intercept(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.55)
    p = 1.0 + (variant - 0.5) * 0.12
    pop = _bandpass(rng.standard_normal(len(t)), 520.0 * p, 5200.0) * np.exp(-t * 20.0)
    punch = np.sin(2.0 * np.pi * (170.0 * p) * t) * np.exp(-t * 24.0) * 0.7
    shrapnel = _highpass(rng.standard_normal(len(t)), 3500.0) * np.exp(-t * 11.0) * 0.25
    return _normalize(_fade_edges(_soft_clip(pop * 1.2 + punch + shrapnel, 1.6), 1.0, 40.0))


def synth_arcane_missile(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.1)
    root = 440.0 * (1.0 + (variant - 0.5) * 0.08)
    # Crystalline FM shimmer + harmonic fifth chord
    mod = np.sin(2.0 * np.pi * (root * 3.0) * t) * 2.2 * np.exp(-t * 4.0)
    tone = (
        np.sin(2.0 * np.pi * root * t + mod)
        + 0.6 * np.sin(2.0 * np.pi * (root * 1.5) * t)
        + 0.35 * np.sin(2.0 * np.pi * (root * 2.25) * t)
    ) * (1.0 - np.exp(-t * 45.0)) * np.exp(-t * 3.4)
    air = _bandpass(rng.standard_normal(len(t)), 2400.0, 7200.0) * np.exp(-t * 4.5) * 0.22
    out = _simple_reverb(tone + air, rng, rt60=0.85, wet=0.32)[: int(SAMPLE_RATE * 1.2)]
    return _normalize(_fade_edges(out, 3.0, 70.0))


def synth_spell_beam_loop(rng: np.random.Generator, _variant: int) -> np.ndarray:
    # 2.35s with 0.35s equal-power crossfade -> exact 2.00s integer-cycle seamless loop
    t = _time(2.35)
    lfo = 1.0 + 0.08 * np.sin(2.0 * np.pi * 3.0 * t)
    hum = (
        0.65 * np.sin(2.0 * np.pi * 220.0 * t)
        + 0.45 * np.sin(2.0 * np.pi * 330.0 * t)
        + 0.25 * np.sin(2.0 * np.pi * 660.0 * t + 0.8 * np.sin(2.0 * np.pi * 5.0 * t))
    ) * lfo
    shimmer = _bandpass(rng.standard_normal(len(t)), 1800.0, 5600.0) * 0.18
    return _normalize(_crossfade_loop(hum + shimmer, 0.35), 0.70)


def synth_shield_hex_hit(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.85)
    base = 520.0 * (1.0 + variant * 0.14)
    # Inharmonic tempered-glass / crystal bell modes
    ratios = [1.0, 1.503, 2.756, 4.12]
    weights = [0.85, 0.55, 0.38, 0.22]
    bell = np.zeros_like(t)
    for r, w in zip(ratios, weights):
        bell += w * np.sin(2.0 * np.pi * (base * r) * t) * np.exp(-t * (4.5 + r * 2.1))
    click = _bandpass(rng.standard_normal(len(t)), 1400.0, 6200.0) * np.exp(-t * 45.0) * 0.55
    sub = np.sin(2.0 * np.pi * 120.0 * t) * np.exp(-t * 14.0) * 0.35
    out = _simple_reverb(bell + click + sub, rng, rt60=0.65, wet=0.28)[: int(SAMPLE_RATE * 0.95)]
    return _normalize(_fade_edges(out, 1.5, 50.0))


def synth_shield_shatter(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.5)
    p = 1.0 + (variant - 0.5) * 0.08
    # Power-down sweep
    sweep = np.sin(2.0 * np.pi * np.cumsum((640.0 * np.exp(-t * 4.2) + 45.0) * p) / SAMPLE_RATE) * np.exp(-t * 2.6) * 0.8
    # Cascading glass/crystal shards
    shards = np.zeros_like(t)
    for _ in range(18):
        onset = float(rng.uniform(0.0, 0.55))
        freq = float(rng.uniform(1400.0, 5200.0))
        dt = np.maximum(0.0, t - onset)
        mask = (t >= onset).astype(np.float64)
        shards += mask * np.sin(2.0 * np.pi * freq * dt) * np.exp(-dt * rng.uniform(18.0, 42.0)) * 0.16
    burst = _highpass(rng.standard_normal(len(t)), 1600.0) * np.exp(-t * 6.0) * 0.55
    out = _simple_reverb(_soft_clip(sweep + shards + burst, 1.4), rng, rt60=1.2, wet=0.36)[: int(SAMPLE_RATE * 1.7)]
    return _normalize(_fade_edges(out, 1.5, 90.0))


def synth_emp_discharge(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.35)
    p = 1.0 + (variant - 0.5) * 0.08
    # Downward electromagnetic BWWOOOM
    f = (38.0 + 780.0 * np.exp(-t * 5.8)) * p
    drop = np.sin(2.0 * np.pi * np.cumsum(f) / SAMPLE_RATE) * np.exp(-t * 2.2)
    # Violet static crackle
    crackle_gate = (rng.random(len(t)) > 0.988).astype(np.float64)
    crackle = _highpass(signal.lfilter([1.0], [1.0, -0.82], crackle_gate * rng.standard_normal(len(t))), 1800.0)
    crackle *= np.exp(-t * 2.8) * 1.8
    out = _soft_clip(drop * 1.1 + crackle, 1.8)
    return _normalize(_fade_edges(out, 2.0, 90.0))


def synth_steam_leak_loop(rng: np.random.Generator, _variant: int) -> np.ndarray:
    # 2.35s with 0.35s overlap -> exact 2.00s integer-cycle seamless loop
    t = _time(2.35)
    noise = _bandpass(rng.standard_normal(len(t)), 1900.0, 6800.0, order=4)
    whistle = np.sin(2.0 * np.pi * 3450.0 * t + 0.5 * np.sin(2.0 * np.pi * 7.5 * t)) * 0.14
    flutter = 0.85 + 0.15 * np.sin(2.0 * np.pi * 5.5 * t)
    return _normalize(_crossfade_loop((noise + whistle) * flutter, 0.35), 0.68)


def synth_honey_leak_loop(rng: np.random.Generator, _variant: int) -> np.ndarray:
    # 2.35s with 0.35s overlap -> exact 2.00s seamless loop with zero-click gated droplets
    t = _time(2.35)
    out = np.zeros_like(t)
    for i in range(9):
        onset = max(0.02, i * 0.24 + float(rng.uniform(-0.025, 0.025)))
        dt = np.maximum(0.0, t - onset)
        mask = (t >= onset).astype(np.float64)
        gate = _smooth_gate(t, onset, 3.0)
        f0 = float(rng.uniform(155.0, 230.0))
        f_glug = f0 + 210.0 * (1.0 - np.exp(-dt * 24.0))
        bloop = gate * np.sin(2.0 * np.pi * np.cumsum(f_glug * mask) / SAMPLE_RATE) * np.exp(-dt * 22.0)
        out += bloop * 0.75
    ooze = _bandpass(_pink_noise(rng, len(t)), 140.0, 620.0) * 0.25
    return _normalize(_crossfade_loop(out + ooze, 0.35), 0.68)


def synth_barrel_overheat_tick(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.45)
    f = 2450.0 + variant * 310.0
    ping = (np.sin(2.0 * np.pi * f * t) + 0.5 * np.sin(2.0 * np.pi * (f * 1.62) * t)) * np.exp(-t * 36.0)
    sizzle = _highpass(rng.standard_normal(len(t)), 4200.0) * np.exp(-t * 14.0) * 0.22
    return _normalize(_fade_edges(ping + sizzle, 1.0, 35.0), 0.68)


def synth_emp_arc_crackle(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.5)
    out = np.zeros_like(t)
    for onset in (0.02, 0.14 + variant * 0.03, 0.28):
        dt = np.maximum(0.0, t - onset)
        gate = _smooth_gate(t, onset, 1.2)
        out += gate * _highpass(rng.standard_normal(len(t)), 2200.0) * np.exp(-dt * 55.0)
    buzz = np.sin(2.0 * np.pi * 120.0 * t) * np.exp(-t * 9.0) * 0.3
    return _normalize(_fade_edges(_soft_clip(out + buzz, 1.6), 1.0, 30.0), 0.60)


def synth_hull_derelict_groan(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(2.2)
    p = 1.0 + (variant - 0.5) * 0.1
    f = (62.0 + 38.0 * np.sin(np.pi * t / 2.2)) * p
    groan = (
        np.sin(2.0 * np.pi * np.cumsum(f) / SAMPLE_RATE)
        + 0.5 * np.sin(2.0 * np.pi * np.cumsum(f * 1.49) / SAMPLE_RATE)
        + 0.3 * np.sin(2.0 * np.pi * np.cumsum(f * 2.12) / SAMPLE_RATE)
    )
    env = np.sin(np.pi * t / 2.2) ** 1.4
    creak = _bandpass(rng.standard_normal(len(t)), 220.0, 780.0) * env * 0.25
    out = _simple_reverb(_soft_clip((groan * 0.7 + creak) * env, 1.5), rng, rt60=1.3, wet=0.4)[: int(SAMPLE_RATE * 2.4)]
    return _normalize(_fade_edges(out, 40.0, 140.0), 0.72)


def synth_valve_crank(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.85)
    p = 1.0 + (variant - 0.5) * 0.08
    # Two iron wheel clunks + metallic squeak + sudden steam cutoff at 0.58s
    out = np.zeros_like(t)
    for onset, freq in ((0.03, 280.0), (0.30, 320.0), (0.56, 240.0)):
        dt = np.maximum(0.0, t - onset)
        mask = (t >= onset).astype(np.float64)
        out += mask * (np.sin(2.0 * np.pi * freq * p * dt) + 0.5 * np.sin(2.0 * np.pi * freq * 2.6 * p * dt)) * np.exp(-dt * 28.0) * 0.8
    skree_env = np.exp(-((t - 0.24) / 0.14) ** 2)
    skree = np.sin(2.0 * np.pi * (960.0 + 260.0 * t) * p * t) * skree_env * 0.22
    hiss_cut = _bandpass(rng.standard_normal(len(t)), 2000.0, 6200.0) * (t < 0.56).astype(np.float64) * np.exp(-t * 1.4) * 0.32
    return _normalize(_fade_edges(_soft_clip(out + skree + hiss_cut, 1.4), 2.0, 40.0))


def synth_breech_lock(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.65)
    p = 1.0 + (variant - 0.5) * 0.07
    slide = _bandpass(rng.standard_normal(len(t)), 600.0, 2800.0) * np.exp(-((t - 0.12) / 0.08) ** 2) * 0.45
    dt = np.maximum(0.0, t - 0.24)
    mask = (t >= 0.24).astype(np.float64)
    chunk = mask * (np.sin(2.0 * np.pi * 165.0 * p * dt) + 0.6 * np.sin(2.0 * np.pi * 620.0 * p * dt)) * np.exp(-dt * 26.0) * 1.1
    pneu = mask * _bandpass(rng.standard_normal(len(t)), 2400.0, 6500.0) * np.exp(-dt * 12.0) * 0.28
    return _normalize(_fade_edges(_soft_clip(slide + chunk + pneu, 1.5), 2.0, 35.0))


def synth_crystal_socket(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.95)
    p = 1.0 + (variant - 0.5) * 0.06
    click = _bandpass(rng.standard_normal(len(t)), 1200.0, 4500.0) * np.exp(-t * 60.0) * 0.5
    chord = (
        0.7 * np.sin(2.0 * np.pi * 587.33 * p * t)
        + 0.5 * np.sin(2.0 * np.pi * 880.0 * p * t)
        + 0.35 * np.sin(2.0 * np.pi * 1479.98 * p * t)
    ) * np.exp(-t * 3.8)
    out = _simple_reverb(click + chord, rng, rt60=0.7, wet=0.3)[: int(SAMPLE_RATE * 1.0)]
    return _normalize(_fade_edges(out, 2.0, 60.0), 0.72)


def synth_drydock_dwarf(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.1)
    p = 1.0 + (variant - 0.5) * 0.09
    # Heavy anvil hammer strike + molten forge quench hiss
    clang = (
        np.sin(2.0 * np.pi * 410.0 * p * t)
        + 0.7 * np.sin(2.0 * np.pi * 1085.0 * p * t)
        + 0.45 * np.sin(2.0 * np.pi * 2140.0 * p * t)
    ) * np.exp(-t * 9.5)
    dt = np.maximum(0.0, t - 0.14)
    quench = (t >= 0.14).astype(np.float64) * _bandpass(rng.standard_normal(len(t)), 1600.0, 7200.0) * np.exp(-dt * 4.2) * 0.65
    out = _simple_reverb(_soft_clip(clang + quench, 1.5), rng, rt60=0.8, wet=0.28)[: int(SAMPLE_RATE * 1.2)]
    return _normalize(_fade_edges(out, 1.5, 70.0))


def synth_drydock_human(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.0)
    # Pneumatic rivet gun (3 rapid taps) + electric arc welder sizzle
    rivets = np.zeros_like(t)
    for onset in (0.04, 0.16, 0.28):
        dt = np.maximum(0.0, t - onset)
        mask = (t >= onset).astype(np.float64)
        rivets += mask * (np.sin(2.0 * np.pi * (210.0 + variant * 25.0) * dt) + 0.5 * rng.standard_normal(len(t))) * np.exp(-dt * 45.0)
    arc_gate = (t >= 0.36).astype(np.float64)
    arc_crackle = _highpass(rng.standard_normal(len(t)), 2400.0) * (0.5 + 0.5 * np.sin(2.0 * np.pi * 120.0 * t))
    arc = arc_gate * arc_crackle * np.exp(-np.maximum(0.0, t - 0.36) * 3.5) * 0.65
    return _normalize(_fade_edges(_soft_clip(rivets + arc, 1.6), 1.5, 60.0))


def synth_drydock_elf(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.15)
    shift = 1.0 + (variant - 0.5) * 0.06
    notes = (523.25, 783.99, 1174.66, 1760.0)
    out = np.zeros_like(t)
    for idx, freq in enumerate(notes):
        onset = idx * 0.09
        dt = np.maximum(0.0, t - onset)
        mask = (t >= onset).astype(np.float64)
        out += mask * (np.sin(2.0 * np.pi * freq * shift * dt) + 0.3 * np.sin(2.0 * np.pi * freq * 2.0 * shift * dt)) * np.exp(-dt * 4.2) * 0.45
    out = _simple_reverb(out, rng, rt60=0.95, wet=0.35)[: int(SAMPLE_RATE * 1.25)]
    return _normalize(_fade_edges(out, 3.0, 80.0), 0.72)


def synth_drydock_complete_horn(rng: np.random.Generator, _variant: int) -> np.ndarray:
    t = _time(2.8)
    # Pneumatic pressure release (0.0 - 0.35s)
    pneu = _bandpass(rng.standard_normal(len(t)), 1500.0, 5800.0) * np.exp(-t * 7.5) * 0.5
    # Monumental brass shipyard foghorn (starts 0.25s, resonant fifth D2 + A2)
    dt = np.maximum(0.0, t - 0.25)
    mask = (t >= 0.25).astype(np.float64)
    env = mask * (1.0 - np.exp(-dt * 6.0)) * np.exp(-np.maximum(0.0, dt - 1.35) * 2.4)
    horn = np.zeros_like(t)
    for base in (73.42, 110.0):
        for k in range(1, 6):
            horn += (1.0 / k) * np.sin(2.0 * np.pi * (base * k) * dt)
    horn = _lowpass(_soft_clip(horn * 0.4, 1.5), 1150.0) * env
    # Bronze shipyard bell strike at 0.32s
    dt_b = np.maximum(0.0, t - 0.32)
    bell = (t >= 0.32).astype(np.float64) * (
        np.sin(2.0 * np.pi * 293.66 * dt_b) + 0.55 * np.sin(2.0 * np.pi * 587.33 * dt_b) + 0.35 * np.sin(2.0 * np.pi * 880.0 * dt_b)
    ) * np.exp(-dt_b * 1.7) * 0.35
    out = _simple_reverb(pneu + horn + bell, rng, rt60=1.8, wet=0.38)[: int(SAMPLE_RATE * 3.2)]
    return _normalize(_fade_edges(out, 4.0, 180.0), 0.72)


def synth_armor_ricochet(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.95)
    p = 1.0 + (variant - 1.0) * 0.11
    # Sharp steel impact transient + singing high-Q ricochet Doppler whine (3470 -> 820 Hz)
    impact = _bandpass(rng.standard_normal(len(t)), 1400.0, 6800.0) * np.exp(-t * 48.0) * 0.9
    ping = (
        np.sin(2.0 * np.pi * (1850.0 * p) * t)
        + 0.65 * np.sin(2.0 * np.pi * (3120.0 * p) * t)
    ) * np.exp(-t * 14.0) * 0.55
    f_zing = (820.0 + 2650.0 * np.exp(-t * 4.8)) * p
    zing_env = _smooth_gate(t, 0.008, 3.0) * np.exp(-t * 3.8)
    zing = (
        np.sin(2.0 * np.pi * np.cumsum(f_zing) / SAMPLE_RATE)
        + 0.35 * np.sin(2.0 * np.pi * np.cumsum(f_zing * 1.98) / SAMPLE_RATE)
    ) * zing_env * 0.75
    out = _simple_reverb(_soft_clip(impact + ping + zing, 1.4), rng, rt60=0.65, wet=0.25)[: int(SAMPLE_RATE * 1.0)]
    return _normalize(_fade_edges(out, 1.5, 65.0), 0.66)


def synth_era_detonate(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.75)
    p = 1.0 + (variant - 0.5) * 0.10
    # Crisp directional reactive brick snap-crack + steel plate slap + hot brick debris clatter
    snap = _bandpass(rng.standard_normal(len(t)), 700.0, 6200.0) * np.exp(-t * 32.0) * 1.25
    thump = np.sin(2.0 * np.pi * np.cumsum((68.0 + 145.0 * np.exp(-t * 24.0)) * p) / SAMPLE_RATE) * np.exp(-t * 14.0) * 0.85
    dt_c = np.maximum(0.0, t - 0.11)
    clatter = _smooth_gate(t, 0.11, 2.0) * (
        np.sin(2.0 * np.pi * (1620.0 * p) * dt_c) + 0.5 * np.sin(2.0 * np.pi * (2840.0 * p) * dt_c)
    ) * np.exp(-dt_c * 24.0) * 0.25
    out = _simple_reverb(_soft_clip(snap + thump + clatter, 1.6), rng, rt60=0.55, wet=0.22)[: int(SAMPLE_RATE * 0.8)]
    return _normalize(_fade_edges(out, 1.0, 50.0), 0.66)


def synth_torpedo_launch(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.9)
    p = 1.0 + (variant - 0.5) * 0.08
    # Pneumatic prow-tube pressure release + metallic rail clank + deep rumbling thruster ignition
    tube = _bandpass(rng.standard_normal(len(t)), 280.0, 2600.0) * (1.0 - np.exp(-t * 28.0)) * np.exp(-t * 5.0) * 0.75
    clank = (np.sin(2.0 * np.pi * (240.0 * p) * t) + 0.5 * np.sin(2.0 * np.pi * (610.0 * p) * t)) * np.exp(-t * 22.0) * 0.55
    dt_r = np.maximum(0.0, t - 0.16)
    ign_mask = (t >= 0.16).astype(np.float64)
    ign_gate = _smooth_gate(t, 0.16, 12.0)
    rumble = ign_gate * _lowpass(_pink_noise(rng, len(t)), 620.0) * np.exp(-dt_r * 1.4) * 1.15
    sub_f = (42.0 + 36.0 * np.exp(-dt_r * 4.5)) * p
    sub = ign_gate * np.sin(2.0 * np.pi * np.cumsum(sub_f * ign_mask) / SAMPLE_RATE) * np.exp(-dt_r * 1.8) * 0.9
    out = _simple_reverb(_soft_clip(tube + clank + rumble + sub, 1.5), rng, rt60=1.2, wet=0.30)[: int(SAMPLE_RATE * 2.1)]
    return _normalize(_fade_edges(out, 3.0, 120.0), 0.68)


def synth_radar_ping(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.85)
    f0 = 1320.0 + variant * 180.0
    # Crisp Auspex / nautical radar sweep chime + subtle harmonic lock chirp
    ping = (np.sin(2.0 * np.pi * f0 * t) + 0.35 * np.sin(2.0 * np.pi * (f0 * 2.0) * t)) * np.exp(-t * 7.5) * 0.8
    dt2 = np.maximum(0.0, t - 0.16)
    chirp = _smooth_gate(t, 0.16, 2.0) * np.sin(2.0 * np.pi * (f0 * 1.5) * dt2) * np.exp(-dt2 * 14.0) * 0.45
    out = _simple_reverb(ping + chirp, rng, rt60=0.65, wet=0.28)[: int(SAMPLE_RATE * 0.9)]
    return _normalize(_fade_edges(out, 2.0, 60.0), 0.66)


def synth_carrier_catapult(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(1.65)
    p = 1.0 + (variant - 0.5) * 0.08
    # Steam-catapult rail slide + pneumatic hiss + accelerating strike-craft turbine roar
    steam = _bandpass(rng.standard_normal(len(t)), 520.0, 4200.0) * (1.0 - np.exp(-t * 22.0)) * np.exp(-t * 2.4) * 0.85
    rail_f = (190.0 + 340.0 * (1.0 - np.exp(-t * 3.8))) * p
    rail = np.sin(2.0 * np.pi * np.cumsum(rail_f) / SAMPLE_RATE) * np.exp(-t * 3.0) * 0.45
    dt_j = np.maximum(0.0, t - 0.20)
    j_mask = (t >= 0.20).astype(np.float64)
    j_gate = _smooth_gate(t, 0.20, 10.0)
    prop_f = (115.0 + 185.0 * (1.0 - np.exp(-dt_j * 2.2))) * p
    prop = j_gate * (
        np.sin(2.0 * np.pi * np.cumsum(prop_f * j_mask) / SAMPLE_RATE)
        + 0.45 * np.sin(2.0 * np.pi * np.cumsum((prop_f * 2.01) * j_mask) / SAMPLE_RATE)
    ) * np.exp(-dt_j * 1.6) * 0.72
    out = _simple_reverb(_soft_clip(steam + rail + prop, 1.4), rng, rt60=0.95, wet=0.26)[: int(SAMPLE_RATE * 1.8)]
    return _normalize(_fade_edges(out, 3.0, 95.0), 0.66)


def synth_aa_flak_airburst(rng: np.random.Generator, variant: int) -> np.ndarray:
    t = _time(0.95)
    p = 1.0 + (variant - 0.5) * 0.12
    # Sharp HE-VT close-fuse sky-crack + staggered twin flak puffs + metallic shrapnel hiss
    crack1 = _bandpass(rng.standard_normal(len(t)), 420.0, 5600.0) * np.exp(-t * 26.0) * 1.15
    thump1 = np.sin(2.0 * np.pi * np.cumsum((78.0 + 160.0 * np.exp(-t * 22.0)) * p) / SAMPLE_RATE) * np.exp(-t * 14.0) * 0.85
    dt2 = np.maximum(0.0, t - 0.14)
    g2 = _smooth_gate(t, 0.14, 2.0)
    crack2 = g2 * _bandpass(rng.standard_normal(len(t)), 520.0, 6200.0) * np.exp(-dt2 * 24.0) * 0.90
    shrap = _bandpass(rng.standard_normal(len(t)), 2400.0, 7400.0) * np.exp(-t * 8.5) * 0.35
    out = _simple_reverb(_soft_clip(crack1 + thump1 + crack2 + shrap, 1.55), rng, rt60=0.75, wet=0.28)[: int(SAMPLE_RATE * 1.0)]
    return _normalize(_fade_edges(out, 1.5, 60.0), 0.65)


def synth_ambient_cavern(rng: np.random.Generator, _variant: int) -> np.ndarray:
    # 6.5s with 0.5s overlap -> exact 6.00s integer-cycle seamless loop
    t = _time(6.5)
    l_noise = _lowpass(_pink_noise(rng, len(t)), 260.0)
    r_noise = _lowpass(_pink_noise(rng, len(t)), 260.0)
    drill_pulse = 0.65 + 0.35 * np.sin(2.0 * np.pi * 0.5 * t)
    drone = np.sin(2.0 * np.pi * 49.0 * t) * 0.35 + np.sin(2.0 * np.pi * 73.5 * t) * 0.2
    stereo = np.stack([(l_noise * 0.65 + drone) * drill_pulse, (r_noise * 0.65 + drone) * drill_pulse], axis=1)
    return _normalize(_crossfade_loop(stereo, 0.5), 0.55)


def synth_ambient_city(rng: np.random.Generator, _variant: int) -> np.ndarray:
    # 6.5s with 0.5s overlap -> exact 6.00s integer-cycle seamless loop
    t = _time(6.5)
    l_wind = _bandpass(_pink_noise(rng, len(t)), 180.0, 950.0)
    r_wind = _bandpass(_pink_noise(rng, len(t)), 195.0, 980.0)
    swell = 0.75 + 0.25 * np.sin(2.0 * np.pi * 0.5 * t)
    bell = np.sin(2.0 * np.pi * 196.0 * t) * np.exp(-((t - 2.5) / 1.4) ** 2) * 0.18
    stereo = np.stack([l_wind * swell + bell, r_wind * swell + bell * 0.9], axis=1)
    return _normalize(_crossfade_loop(stereo, 0.5), 0.52)


def synth_ambient_highsky(rng: np.random.Generator, _variant: int) -> np.ndarray:
    # 6.5s with 0.5s overlap -> exact 6.00s integer-cycle seamless loop
    t = _time(6.5)
    l_wind = _bandpass(_pink_noise(rng, len(t)), 420.0, 2600.0)
    r_wind = _bandpass(_pink_noise(rng, len(t)), 460.0, 2750.0)
    gust = 0.68 + 0.32 * np.sin(2.0 * np.pi * 0.5 * t)
    shimmer = (np.sin(2.0 * np.pi * 523.0 * t) + 0.6 * np.sin(2.0 * np.pi * 784.5 * t)) * 0.08 * (0.6 + 0.4 * np.sin(2.0 * np.pi * 0.5 * t))
    stereo = np.stack([l_wind * gust + shimmer, r_wind * gust + shimmer * 0.85], axis=1)
    return _normalize(_crossfade_loop(stereo, 0.5), 0.50)


# Canonical 1:1 SoundId catalog shared with `sim/neutron-sim/src/audio.rs`
SOUND_CATALOG: tuple[SoundSpec, ...] = (
    SoundSpec(1, "weapon.leviathan_cannon", "subtitles.neutron.weapon.leviathan_cannon", ("weapon/leviathan_cannon_1", "weapon/leviathan_cannon_2"), False, False, synth_leviathan_cannon),
    SoundSpec(2, "weapon.leviathan_distant", "subtitles.neutron.weapon.leviathan_distant", ("weapon/leviathan_distant_1", "weapon/leviathan_distant_2"), False, False, synth_leviathan_distant),
    SoundSpec(3, "weapon.railgun_fire", "subtitles.neutron.weapon.railgun_fire", ("weapon/railgun_fire_1", "weapon/railgun_fire_2"), False, False, synth_railgun_fire),
    SoundSpec(4, "weapon.ac6_missile_launch", "subtitles.neutron.weapon.ac6_missile_launch", ("weapon/ac6_missile_launch_1", "weapon/ac6_missile_launch_2", "weapon/ac6_missile_launch_3"), False, False, synth_ac6_missile_launch),
    SoundSpec(5, "weapon.ciws_burst", "subtitles.neutron.weapon.ciws_burst", ("weapon/ciws_burst_1", "weapon/ciws_burst_2"), False, False, synth_ciws_burst),
    SoundSpec(6, "weapon.flak_intercept", "subtitles.neutron.weapon.flak_intercept", ("weapon/flak_intercept_1", "weapon/flak_intercept_2"), False, False, synth_flak_intercept),
    SoundSpec(7, "weapon.arcane_missile", "subtitles.neutron.weapon.arcane_missile", ("weapon/arcane_missile_1", "weapon/arcane_missile_2"), False, False, synth_arcane_missile),
    SoundSpec(8, "weapon.spell_beam_loop", "subtitles.neutron.weapon.spell_beam_loop", ("weapon/spell_beam_loop",), False, False, synth_spell_beam_loop),
    SoundSpec(9, "shield.hex_hit", "subtitles.neutron.shield.hex_hit", ("shield/hex_hit_1", "shield/hex_hit_2", "shield/hex_hit_3"), False, False, synth_shield_hex_hit),
    SoundSpec(10, "shield.overload_shatter", "subtitles.neutron.shield.overload_shatter", ("shield/overload_shatter_1", "shield/overload_shatter_2"), False, False, synth_shield_shatter),
    SoundSpec(11, "shield.emp_discharge", "subtitles.neutron.shield.emp_discharge", ("shield/emp_discharge_1", "shield/emp_discharge_2"), False, False, synth_emp_discharge),
    SoundSpec(12, "damage.steam_leak_loop", "subtitles.neutron.damage.steam_leak_loop", ("damage/steam_leak_loop",), False, False, synth_steam_leak_loop),
    SoundSpec(13, "damage.honey_leak_loop", "subtitles.neutron.damage.honey_leak_loop", ("damage/honey_leak_loop",), False, False, synth_honey_leak_loop),
    SoundSpec(14, "damage.barrel_overheat_tick", "subtitles.neutron.damage.barrel_overheat_tick", ("damage/barrel_overheat_tick_1", "damage/barrel_overheat_tick_2"), False, False, synth_barrel_overheat_tick),
    SoundSpec(15, "damage.emp_arc_crackle", "subtitles.neutron.damage.emp_arc_crackle", ("damage/emp_arc_crackle_1", "damage/emp_arc_crackle_2"), False, False, synth_emp_arc_crackle),
    SoundSpec(16, "damage.hull_derelict_groan", "subtitles.neutron.damage.hull_derelict_groan", ("damage/hull_derelict_groan_1", "damage/hull_derelict_groan_2"), False, False, synth_hull_derelict_groan),
    SoundSpec(17, "diegetic.valve_crank", "subtitles.neutron.diegetic.valve_crank", ("diegetic/valve_crank_1", "diegetic/valve_crank_2"), False, False, synth_valve_crank),
    SoundSpec(18, "diegetic.breech_lock", "subtitles.neutron.diegetic.breech_lock", ("diegetic/breech_lock_1", "diegetic/breech_lock_2"), False, False, synth_breech_lock),
    SoundSpec(19, "diegetic.crystal_socket", "subtitles.neutron.diegetic.crystal_socket", ("diegetic/crystal_socket_1", "diegetic/crystal_socket_2"), False, False, synth_crystal_socket),
    SoundSpec(20, "drydock.repair_dwarf", "subtitles.neutron.drydock.repair_dwarf", ("drydock/repair_dwarf_1", "drydock/repair_dwarf_2"), False, False, synth_drydock_dwarf),
    SoundSpec(21, "drydock.repair_human", "subtitles.neutron.drydock.repair_human", ("drydock/repair_human_1", "drydock/repair_human_2"), False, False, synth_drydock_human),
    SoundSpec(22, "drydock.repair_elf", "subtitles.neutron.drydock.repair_elf", ("drydock/repair_elf_1", "drydock/repair_elf_2"), False, False, synth_drydock_elf),
    SoundSpec(23, "drydock.complete_horn", "subtitles.neutron.drydock.complete_horn", ("drydock/complete_horn",), False, False, synth_drydock_complete_horn),
    SoundSpec(24, "ambient.altitude_cavern", "subtitles.neutron.ambient.altitude_cavern", ("ambient/altitude_cavern",), True, True, synth_ambient_cavern),
    SoundSpec(25, "ambient.altitude_city", "subtitles.neutron.ambient.altitude_city", ("ambient/altitude_city",), True, True, synth_ambient_city),
    SoundSpec(26, "ambient.altitude_highsky", "subtitles.neutron.ambient.altitude_highsky", ("ambient/altitude_highsky",), True, True, synth_ambient_highsky),
    SoundSpec(27, "weapon.armor_ricochet", "subtitles.neutron.weapon.armor_ricochet", ("weapon/armor_ricochet_1", "weapon/armor_ricochet_2", "weapon/armor_ricochet_3"), False, False, synth_armor_ricochet),
    SoundSpec(28, "weapon.era_detonate", "subtitles.neutron.weapon.era_detonate", ("weapon/era_detonate_1", "weapon/era_detonate_2"), False, False, synth_era_detonate),
    SoundSpec(29, "weapon.torpedo_launch", "subtitles.neutron.weapon.torpedo_launch", ("weapon/torpedo_launch_1", "weapon/torpedo_launch_2"), False, False, synth_torpedo_launch),
    SoundSpec(30, "diegetic.radar_ping", "subtitles.neutron.diegetic.radar_ping", ("diegetic/radar_ping_1", "diegetic/radar_ping_2"), False, False, synth_radar_ping),
    SoundSpec(31, "weapon.carrier_catapult", "subtitles.neutron.weapon.carrier_catapult", ("weapon/carrier_catapult_1", "weapon/carrier_catapult_2"), False, False, synth_carrier_catapult),
    SoundSpec(32, "weapon.aa_flak_airburst", "subtitles.neutron.weapon.aa_flak_airburst", ("weapon/aa_flak_airburst_1", "weapon/aa_flak_airburst_2"), False, False, synth_aa_flak_airburst),
)


def _seed_for(rel_path: str) -> int:
    digest = hashlib.sha256(f"neutron-audio-v1:{rel_path}".encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "little")


def _write_ogg(samples: np.ndarray, out_path: Path, stereo: bool, ffmpeg_bin: str) -> None:
    if not np.all(np.isfinite(samples)):
        raise ValueError(f"{out_path}: synthesized audio contains non-finite samples")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    clipped = np.clip(samples, -1.0, 1.0)
    pcm = (clipped * 32767.0).astype("<i2")
    channels = 2 if stereo else 1
    if stereo and (pcm.ndim != 2 or pcm.shape[1] != 2):
        raise ValueError(f"{out_path}: expected (N, 2) stereo array, got {pcm.shape}")
    if not stereo and pcm.ndim != 1:
        raise ValueError(f"{out_path}: expected 1D mono array, got {pcm.shape}")

    # Stream raw s16le PCM over stdin (no /tmp files, cross-platform Windows-safe) with bitexact Ogg headers.
    cmd = [
        ffmpeg_bin,
        "-y",
        "-v",
        "error",
        "-f",
        "s16le",
        "-ar",
        str(SAMPLE_RATE),
        "-ac",
        str(channels),
        "-i",
        "pipe:0",
        "-fflags",
        "+bitexact",
        "-flags:a",
        "+bitexact",
        "-map_metadata",
        "-1",
        "-c:a",
        "libvorbis",
        "-q:a",
        "4",
        str(out_path),
    ]
    subprocess.run(cmd, input=pcm.tobytes(), check=True)


def build_sounds_json() -> dict[str, object]:
    manifest: dict[str, object] = {}
    for spec in SOUND_CATALOG:
        entries: list[object] = []
        for rel in spec.rel_paths:
            if spec.stream:
                entries.append({"name": f"neutron:{rel}", "stream": True})
            else:
                entries.append(f"neutron:{rel}")
        manifest[spec.event_key] = {
            "subtitle": spec.subtitle,
            "sounds": entries,
        }
    return manifest


def write_all() -> None:
    ffmpeg_bin = shutil.which("ffmpeg")
    if not ffmpeg_bin:
        raise RuntimeError("ffmpeg is required to encode .ogg audio assets")

    total = 0
    for spec in SOUND_CATALOG:
        for variant_idx, rel in enumerate(spec.rel_paths):
            rng = np.random.default_rng(_seed_for(rel))
            samples = spec.synth(rng, variant_idx)
            out_path = SOUNDS_DIR / f"{rel}.ogg"
            _write_ogg(samples, out_path, stereo=spec.stereo, ffmpeg_bin=ffmpeg_bin)
            total += 1

    SOUNDS_JSON.parent.mkdir(parents=True, exist_ok=True)
    SOUNDS_JSON.write_text(json.dumps(build_sounds_json(), indent=2) + "\n", encoding="utf-8")
    print(f"Generated {total} Vorbis .ogg SFX files across {len(SOUND_CATALOG)} sound events -> {SOUNDS_JSON}")


def check_all() -> int:
    findings: list[str] = []
    ffprobe_bin = shutil.which("ffprobe")
    ffmpeg_bin = shutil.which("ffmpeg")
    if not ffprobe_bin or not ffmpeg_bin:
        print("ERROR: ffmpeg and ffprobe are required for audio validation", file=sys.stderr)
        return 1

    if not SOUNDS_JSON.exists():
        findings.append(f"Missing sounds manifest: {SOUNDS_JSON}")
    else:
        actual = json.loads(SOUNDS_JSON.read_text(encoding="utf-8"))
        expected = build_sounds_json()
        if actual != expected:
            findings.append(f"{SOUNDS_JSON} is out of sync with SOUND_CATALOG (run `just audio-gen`)")

    # Enforce 1:1 SoundId numeric discriminants + event_key parity with Rust `audio.rs`.
    if RUST_AUDIO_RS.exists():
        rust_src = RUST_AUDIO_RS.read_text(encoding="utf-8")
        rust_keys = re.findall(r'Self::[A-Za-z0-9_]+\s*=>\s*"([a-z0-9_.]+)"', rust_src)
        py_keys = [spec.event_key for spec in SOUND_CATALOG]
        if rust_keys != py_keys:
            findings.append(
                f"Rust audio.rs SoundId keys ({len(rust_keys)}) do not match SOUND_CATALOG ({len(py_keys)})"
            )
        enum_match = re.search(r"pub enum SoundId \{(.*?)\}", rust_src, flags=re.S)
        if enum_match:
            rust_ids = [int(m) for m in re.findall(r"=\s*(\d+),", enum_match.group(1))]
            py_ids = [spec.sound_id for spec in SOUND_CATALOG]
            if rust_ids != py_ids:
                findings.append(f"Rust audio.rs SoundId discriminants {rust_ids} != {py_ids}")
        else:
            findings.append(f"Could not parse `pub enum SoundId` in {RUST_AUDIO_RS}")
    else:
        findings.append(f"Missing Rust audio module: {RUST_AUDIO_RS}")

    # Enforce 1:1 SOUND_* constants and SOUND_ID_MAX parity with Java `NativeSimBridge.java`.
    if JAVA_BRIDGE.exists():
        java_src = JAVA_BRIDGE.read_text(encoding="utf-8")
        java_sound_ids = [
            int(m)
            for m in re.findall(r"public static final int SOUND_(?!ID_MAX)[A-Z0-9_]+\s*=\s*(\d+);", java_src)
        ]
        py_ids = [spec.sound_id for spec in SOUND_CATALOG]
        if java_sound_ids != py_ids:
            findings.append(f"Java NativeSimBridge SOUND_* constants {java_sound_ids} != {py_ids}")
        max_match = re.search(r"public static final int SOUND_ID_MAX\s*=\s*(\d+);", java_src)
        if not max_match or int(max_match.group(1)) != max(py_ids):
            findings.append(f"Java NativeSimBridge SOUND_ID_MAX must equal {max(py_ids)}")
    else:
        findings.append(f"Missing Java bridge: {JAVA_BRIDGE}")

    # Enforce subtitle localization keys in `lang/en_us.json`.
    lang_keys: set[str] = set()
    if LANG_EN_US.exists():
        lang_keys = set(json.loads(LANG_EN_US.read_text(encoding="utf-8")).keys())
    else:
        findings.append(f"Missing localization file: {LANG_EN_US}")

    seen_ids: set[int] = set()
    seen_event_keys: set[str] = set()
    seen_rel_paths: set[str] = set()
    expected_oggs: set[Path] = set()

    for spec in SOUND_CATALOG:
        if spec.sound_id in seen_ids:
            findings.append(f"Duplicate sound_id {spec.sound_id}")
        seen_ids.add(spec.sound_id)
        if spec.event_key in seen_event_keys:
            findings.append(f"Duplicate event_key {spec.event_key}")
        seen_event_keys.add(spec.event_key)
        if lang_keys and spec.subtitle not in lang_keys:
            findings.append(f"Missing subtitle key in en_us.json: {spec.subtitle}")

        expected_ch = 2 if spec.stereo else 1
        for rel in spec.rel_paths:
            if rel in seen_rel_paths:
                findings.append(f"Duplicate rel_path {rel}")
            seen_rel_paths.add(rel)
            ogg_path = SOUNDS_DIR / f"{rel}.ogg"
            expected_oggs.add(ogg_path.resolve())
            if not ogg_path.exists():
                findings.append(f"Missing .ogg asset: {ogg_path}")
                continue
            if ogg_path.stat().st_size < 512:
                findings.append(f"Suspiciously tiny .ogg asset ({ogg_path.stat().st_size}B): {ogg_path}")
                continue
            res = subprocess.run(
                [
                    ffprobe_bin,
                    "-v",
                    "error",
                    "-select_streams",
                    "a:0",
                    "-show_entries",
                    "stream=codec_name,channels,sample_rate,duration",
                    "-of",
                    "json",
                    str(ogg_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            if res.returncode != 0:
                findings.append(f"ffprobe failed on {ogg_path}: {res.stderr.strip()}")
                continue
            streams = json.loads(res.stdout).get("streams", [])
            if not streams:
                findings.append(f"No audio stream in {ogg_path}")
                continue
            st = streams[0]
            if st.get("codec_name") != "vorbis":
                findings.append(f"{ogg_path}: expected vorbis codec, got {st.get('codec_name')}")
            if int(st.get("channels", 0)) != expected_ch:
                findings.append(
                    f"{ogg_path}: expected {expected_ch} channel(s) ({'stereo' if spec.stereo else 'mono for 3D spatial'}), got {st.get('channels')}"
                )
            if int(st.get("sample_rate", 0)) != SAMPLE_RATE:
                findings.append(f"{ogg_path}: expected {SAMPLE_RATE} Hz, got {st.get('sample_rate')}")
            dur = float(st.get("duration", 0.0))
            if dur < 0.25 or dur > 12.0:
                findings.append(f"{ogg_path}: duration {dur:.2f}s outside [0.25, 12.0]s")

            # Decode Vorbis back to float32 to catch lossy clipping overshoot (> 0.99) or silence.
            dec = subprocess.run(
                [ffmpeg_bin, "-v", "error", "-i", str(ogg_path), "-f", "f32le", "pipe:1"],
                capture_output=True,
                check=False,
            )
            if dec.returncode != 0 or not dec.stdout:
                findings.append(f"ffmpeg decode failed on {ogg_path}")
                continue
            floats = np.frombuffer(dec.stdout, dtype="<f4")
            if floats.size == 0 or not np.all(np.isfinite(floats)):
                findings.append(f"{ogg_path}: decoded audio is empty or non-finite")
                continue
            peak = float(np.max(np.abs(floats)))
            rms = float(np.sqrt(np.mean(floats * floats)))
            if peak > 0.99:
                findings.append(f"{ogg_path}: decoded Vorbis peak {peak:.3f} clips above 0.99")
            if rms < 0.005:
                findings.append(f"{ogg_path}: decoded audio appears silent (RMS={rms:.5f})")

    # Detect orphan .ogg files not declared in SOUND_CATALOG.
    if SOUNDS_DIR.exists():
        for existing in sorted(SOUNDS_DIR.rglob("*.ogg")):
            if existing.resolve() not in expected_oggs:
                findings.append(f"Orphan .ogg asset not in SOUND_CATALOG: {existing}")

    if findings:
        for item in findings:
            print(f"AUDIO CHECK FAIL: {item}", file=sys.stderr)
        return 1

    total_files = sum(len(s.rel_paths) for s in SOUND_CATALOG)
    total_kb = sum((SOUNDS_DIR / f"{rel}.ogg").stat().st_size for s in SOUND_CATALOG for rel in s.rel_paths) / 1024.0
    print(f"audio-check PASS: {len(SOUND_CATALOG)} sound events, {total_files} verified Vorbis .ogg files ({total_kb:.1f} KiB total)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate and validate Project Neutron Minecraft audio assets.")
    parser.add_argument("--write", action="store_true", help="Generate all .ogg assets and sounds.json")
    parser.add_argument("--check", action="store_true", help="Validate sounds.json and all .ogg streams")
    args = parser.parse_args()
    if not args.write and not args.check:
        args.check = True
    if args.write:
        write_all()
    if args.check:
        return check_all()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
