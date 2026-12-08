#!/usr/bin/env python3
# Copyright (C) 2026 Vektor010
# SPDX-License-Identifier: GPL-3.0-or-later
"""Keep only DTBs matching the given Qualcomm msm-id(s) inside an Image.gz-dtb.

Usage: trim_dtb.py <Image.gz-dtb> <msm-id> [<msm-id> ...]
"""
import struct
import sys
import zlib


def fdt_root_props(blob: bytes):
    (_magic, total, off_struct, off_strings, _rsv, _ver, _lastc, _boot, sz_str, _sz_struct) = (
        struct.unpack_from(">10I", blob, 0)
    )
    strings = blob[off_strings : off_strings + sz_str]
    p, depth, props = off_struct, 0, {}
    while True:
        tok = struct.unpack_from(">I", blob, p)[0]
        p += 4
        if tok == 1:
            e = blob.index(b"\0", p)
            p = (e + 1 + 3) & ~3
            depth += 1
        elif tok == 2:
            depth -= 1
        elif tok == 3:
            ln, name_off = struct.unpack_from(">II", blob, p)
            p += 8
            val = blob[p : p + ln]
            p = (p + ln + 3) & ~3
            if depth == 1:
                e = strings.index(b"\0", name_off)
                props[strings[name_off:e].decode()] = val
        elif tok == 9:
            break
    return total, props


def main() -> None:
    if len(sys.argv) < 3:
        raise SystemExit(f"Usage: {sys.argv[0]} <Image.gz-dtb> <msm-id> [...]")
    path = sys.argv[1]
    keep = {int(x) for x in sys.argv[2:]}
    with open(path, "rb") as f:
        data = f.read()

    dec = zlib.decompressobj(31)
    dec.decompress(data)
    tail = dec.unused_data
    gz = data[: len(data) - len(tail)]

    dtbs, pos = [], 0
    while pos < len(tail):
        if tail[pos : pos + 4] != b"\xd0\x0d\xfe\xed":
            raise SystemExit(f"Unexpected DTB magic at #{len(dtbs)}, leaving {path} untouched")
        total, props = fdt_root_props(tail[pos:])
        raw = props.get("qcom,msm-id", b"")
        ids = struct.unpack(f">{len(raw) // 4}I", raw)
        dtbs.append((tail[pos : pos + total], set(ids[0::2])))
        pos += total

    kept = [blob for blob, ids in dtbs if ids & keep]
    if not kept:
        print(f"No matching msm-id {sorted(keep)} among {len(dtbs)} DTBs; leaving {path} untouched")
        return
    if sys.argv[1:] and any(b"E7T" in blob or b"tulip" in blob.lower() for blob in kept):
        e7t = [blob for blob in kept if b"E7T" in blob or b"tulip" in blob.lower()]
        kept = e7t
    elif not any(b"E7T" in blob or b"tulip" in blob.lower() for blob in kept):
        print(f"No tulip/E7T tag in kept DTBs (total DTBs: {len(dtbs)}); leaving {path} untouched")
        return

    new_data = gz + b"".join(kept)
    with open(path, "wb") as f:
        f.write(new_data)
    print(
        f"Image.gz-dtb: kept {len(kept)}/{len(dtbs)} DTBs (msm-id {sorted(keep)}); "
        f"{len(data)} -> {len(new_data)} bytes (saved {len(data) - len(new_data)})"
    )


if __name__ == "__main__":
    main()
