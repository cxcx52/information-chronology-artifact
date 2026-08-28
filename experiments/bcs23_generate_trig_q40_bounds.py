"""Generate Arb-certified Q40 bounds for the fixed conductor-256 trig table.

The binary format is little-endian uint64:

    magic[8] = b'B23Q40V1'
    64*256 lower bounds for 2*abs(sin(pi*s*d/256))
    64*256 upper bounds for 2*abs(cos(pi*s*d/256))

Every value is scaled by 2^40.  Lower sine bounds are rounded down and upper
cosine bounds are rounded up using 256-bit Arb intervals.
"""

from __future__ import annotations

import hashlib
import struct
from pathlib import Path

from flint import arb, ctx


ctx.prec = 256
SCALE_BITS = 40
SCALE = 1 << SCALE_BITS
OUTPUT = Path(__file__).with_name("bcs23_trig_q40_bounds.bin")


def lower_fixed(value: arb) -> int:
    return int((value.lower() * SCALE).floor().unique_fmpz())


def upper_fixed(value: arb) -> int:
    return int((value.upper() * SCALE).ceil().unique_fmpz())


def main() -> None:
    pi = arb.pi()
    sine_lower: list[int] = []
    cosine_upper: list[int] = []
    for index in range(64):
        embedding = 2 * index + 1
        for residue in range(256):
            angle = pi * embedding * residue / 256
            sine_lower.append(lower_fixed(2 * abs(angle.sin())))
            cosine_upper.append(upper_fixed(2 * abs(angle.cos())))
    payload = bytearray(b"B23Q40V1")
    payload.extend(struct.pack(f"<{len(sine_lower)}Q", *sine_lower))
    payload.extend(struct.pack(f"<{len(cosine_upper)}Q", *cosine_upper))
    OUTPUT.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest().upper()
    positive_sines = [value for value in sine_lower if value]
    print(f"output={OUTPUT}")
    print(f"bytes={len(payload)}")
    print(f"sha256={digest}")
    print(f"scale_bits={SCALE_BITS}")
    print(f"minimum_positive_sine_lower={min(positive_sines)}")
    print(f"maximum_cosine_upper={max(cosine_upper)}")
    print("bounds=PROVED_BY_ARB_OUTWARD_ROUNDING")


if __name__ == "__main__":
    main()
