"""Independent Arb verifier for the frozen conductor-256 Q40 trig table.

This program does not import the table generator.  It parses the binary file,
recomputes every interval at 320-bit precision, and checks that each stored
sine lower bound and cosine upper bound is exactly the directed Q40 endpoint
used by the proof DP.
"""

from __future__ import annotations

import hashlib
import struct
from pathlib import Path

from flint import arb, ctx


ctx.prec = 320
ORDER = 256
EMBEDDINGS = 64
SCALE = 1 << 40
PATH = Path(__file__).with_name("bcs23_trig_q40_bounds.bin")
EXPECTED_SHA256 = (
    "37A694EB4317A9384622FC76704A7E1F3215A36BC1A6F6CD5DF7BC6392EA6F10"
)


def floor_lower(value: arb) -> int:
    return int((value.lower() * SCALE).floor().unique_fmpz())


def ceil_upper(value: arb) -> int:
    return int((value.upper() * SCALE).ceil().unique_fmpz())


def main() -> None:
    payload = PATH.read_bytes()
    digest = hashlib.sha256(payload).hexdigest().upper()
    if digest != EXPECTED_SHA256:
        raise AssertionError(("sha256", digest))

    entries = EMBEDDINGS * ORDER
    expected_bytes = 8 + 2 * entries * 8
    if len(payload) != expected_bytes or payload[:8] != b"B23Q40V1":
        raise AssertionError(("format", len(payload), expected_bytes, payload[:8]))

    values = struct.unpack(f"<{2 * entries}Q", payload[8:])
    sine = values[:entries]
    cosine = values[entries:]
    pi = arb.pi()
    positive_sine_min: int | None = None
    cosine_max = 0
    checked = 0

    for embedding_index in range(EMBEDDINGS):
        s = 2 * embedding_index + 1
        for residue in range(ORDER):
            index = embedding_index * ORDER + residue
            angle = pi * s * residue / ORDER
            exact_sine = 2 * abs(angle.sin())
            exact_cosine = 2 * abs(angle.cos())
            sine_expected = floor_lower(exact_sine)
            cosine_expected = ceil_upper(exact_cosine)
            if sine[index] != sine_expected:
                raise AssertionError(
                    ("sine", embedding_index, residue, sine[index], sine_expected)
                )
            if cosine[index] != cosine_expected:
                raise AssertionError(
                    (
                        "cosine",
                        embedding_index,
                        residue,
                        cosine[index],
                        cosine_expected,
                    )
                )
            if residue == 0:
                if sine[index] != 0:
                    raise AssertionError(("zero sine", embedding_index, sine[index]))
            else:
                if sine[index] <= 0:
                    raise AssertionError(
                        ("nonzero sine lower", embedding_index, residue, sine[index])
                    )
                positive_sine_min = (
                    sine[index]
                    if positive_sine_min is None
                    else min(positive_sine_min, sine[index])
                )
            cosine_max = max(cosine_max, cosine[index])
            checked += 1

    assert positive_sine_min is not None
    print(f"table_sha256={digest}")
    print(f"entries_checked_per_function={checked}")
    print(f"minimum_positive_sine_lower={positive_sine_min}")
    print(f"maximum_cosine_upper={cosine_max}")
    print("binary_format=PROVED")
    print("all_q40_endpoints=PROVED_BY_INDEPENDENT_ARB_RECOMPUTATION")


if __name__ == "__main__":
    main()
