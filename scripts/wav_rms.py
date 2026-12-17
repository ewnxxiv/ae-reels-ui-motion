#!/usr/bin/env python3
"""Measure RMS and peak (dBFS) of 16-bit PCM WAV sections, including
WAVE_FORMAT_EXTENSIBLE files written by afconvert (which `wave` cannot read).

Usage:
  afconvert -f WAVE -d LEI16@48000 render.mp4 /tmp/a.wav
  python3 wav_rms.py /tmp/a.wav 0-3 3-10 26.8-27.2

Rule of thumb for phone playback: VO RMS around -20 dBFS, music 4-6 dB below it.
"""
import math
import struct
import sys


def read_pcm16(path):
    d = open(path, "rb").read()
    if d[:4] != b"RIFF" or d[8:12] != b"WAVE":
        raise SystemExit("not a WAV file")
    i, fmt, data = 12, None, None
    while i < len(d):
        cid = d[i:i + 4]
        size = struct.unpack("<I", d[i + 4:i + 8])[0]
        if cid == b"fmt ":
            fmt = struct.unpack("<HHIIHH", d[i + 8:i + 24])
        elif cid == b"data":
            data = d[i + 8:i + 8 + size]
            break
        i += 8 + size + (size & 1)
    if fmt is None or data is None:
        raise SystemExit("missing fmt/data chunk")
    channels, rate, bits = fmt[1], fmt[2], fmt[5]
    if bits != 16:
        raise SystemExit("only 16-bit PCM supported; convert with afconvert -d LEI16")
    samples = struct.unpack("<%dh" % (len(data) // 2), data)
    return samples, channels, rate


def db(x):
    return 20 * math.log10(x + 1e-9)


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    s, ch, sr = read_pcm16(sys.argv[1])
    total = len(s) / ch / sr
    ranges = sys.argv[2:] or ["0-%.2f" % total]
    print("file: %s  (%.2f s, %d ch, %d Hz)" % (sys.argv[1], total, ch, sr))
    for r in ranges:
        a, b = (float(v) for v in r.split("-"))
        seg = s[int(a * sr) * ch:int(b * sr) * ch]
        if not seg:
            print("%s: empty" % r)
            continue
        rms = math.sqrt(sum(x * x for x in seg) / len(seg)) / 32768
        peak = max(abs(x) for x in seg) / 32768
        print("%-12s RMS %6.1f dBFS   peak %6.1f dBFS" % (r, db(rms), db(peak)))


if __name__ == "__main__":
    main()
