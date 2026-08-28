#!/usr/bin/env python3
"""One-command verifier for the information-chronology artifact.

The full mode independently checks the directed trigonometric table,
reconstructs all 2,763,520 local triples, rebuilds the three Bellman layers
with a different data flow, and verifies the final Arb/Minkowski gates.

The quick mode verifies the frozen hashes and final arithmetic only.  It is a
regression check, not a replacement for the full independent reconstruction.
"""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parent
EXP = ROOT / "experiments"

CERTIFICATE_HASHES = {
    "bcs23_trig_q40_bounds.bin":
        "37a694eb4317a9384622fc76704a7e1f3215a36bc1a6f6cd5df7bc6392ea6f10",
    "bcs23_local_q40_profiles.tsv":
        "0c9dccc643e570aa05dfbc8aaef91894f9b31a83550e794229b63006435c6754",
    "bcs23_rho13_q40_states.tsv":
        "c018bf5188c9d699ddc2c37c22507df2504b5cc785031d94e07c877ebfabf636",
    "bcs23_weighted_graph_lattice_gate_arb.out":
        "93997856e0abefe33c838565de452386974b95cc8b3a83fc9d246d8c11358120",
    "bcs23_trig_q40_independent.out":
        "44292f515f001c72574fb09db821a927b118d8748a22226ccf5a464137d2ebf7",
    "bcs23_local_q40_independent.out":
        "635d8d5de76c3cf24284074b9dbe02bb543f088dcde39d44547cb3518a65cf07",
    "bcs23_inverse_dp_independent.out":
        "ab9350337bfa2ac865862ee9dabcd9e6242bb67ffc8631b38ca6e5cdee383642",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def verify_hashes() -> None:
    for name, expected in CERTIFICATE_HASHES.items():
        path = EXP / name
        actual = sha256(path)
        if actual != expected:
            raise RuntimeError(f"SHA-256 mismatch for {name}: {actual}")
        print(f"HASH PASS  {actual}  experiments/{name}")


def choose_compiler() -> str:
    candidates = []
    if os.environ.get("CXX"):
        candidates.append(os.environ["CXX"])
    candidates.extend(["clang++", "g++"])
    for candidate in candidates:
        resolved = shutil.which(candidate)
        if resolved:
            return resolved
    raise RuntimeError(
        "No GCC/Clang C++ compiler found. Set CXX or install clang++/g++. "
        "The verifiers require unsigned __int128."
    )


class LoggedRunner:
    def __init__(self, output: Path) -> None:
        self.output = output
        self.output.mkdir(parents=True, exist_ok=True)
        self.records: list[tuple[str, float]] = []

    def run(self, label: str, command: list[str]) -> str:
        log_path = self.output / f"{len(self.records) + 1:02d}_{label}.log"
        print(f"\n[{label}] {' '.join(command)}")
        started = time.monotonic()
        process = subprocess.Popen(
            command,
            cwd=ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        chunks: list[str] = []
        assert process.stdout is not None
        with log_path.open("w", encoding="utf-8", newline="\n") as log:
            log.write("COMMAND=" + " ".join(command) + "\n")
            for line in process.stdout:
                print(line, end="")
                log.write(line)
                chunks.append(line)
            return_code = process.wait()
            elapsed = time.monotonic() - started
            log.write(f"EXIT_CODE={return_code}\n")
            log.write(f"ELAPSED_SECONDS={elapsed:.6f}\n")
        if return_code:
            raise RuntimeError(f"{label} failed with exit code {return_code}")
        self.records.append((label, elapsed))
        return "".join(chunks)

    def finish(self, mode: str) -> None:
        summary = self.output / "SUMMARY.txt"
        lines = [f"MODE={mode}", "RESULT=PASS"]
        lines.extend(f"{label}_SECONDS={elapsed:.6f}" for label, elapsed in self.records)
        lines.append(f"TOTAL_SECONDS={sum(value for _, value in self.records):.6f}")
        summary.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("\n" + "\n".join(lines))
        print(f"LOG_DIRECTORY={self.output}")


def python_command(script: str) -> list[str]:
    return [sys.executable, str(EXP / script)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--quick",
        action="store_true",
        help="check hashes and final arithmetic without rebuilding local/DP data",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "outputs" / "latest",
        help="directory for logs and regenerated temporary state data",
    )
    args = parser.parse_args()

    output = args.output.resolve()
    runner = LoggedRunner(output)
    verify_hashes()

    if not args.quick:
        compiler = choose_compiler()
        print(f"CXX={compiler}")
        with tempfile.TemporaryDirectory(prefix="chronology-artifact-") as temp_name:
            temp = Path(temp_name)
            local_binary = temp / ("verify_local.exe" if os.name == "nt" else "verify_local")
            dp_binary = temp / ("verify_dp.exe" if os.name == "nt" else "verify_dp")
            regenerated_states = output / "bcs23_states_inverse.tsv"

            runner.run(
                "compile_local_verifier",
                [
                    compiler,
                    "-O3",
                    "-std=c++20",
                    str(EXP / "verify_bcs23_local_q40_profiles_independent.cpp"),
                    "-o",
                    str(local_binary),
                ],
            )
            runner.run(
                "compile_inverse_dp_verifier",
                [
                    compiler,
                    "-O3",
                    "-std=c++20",
                    str(EXP / "verify_bcs23_q40_dp_inverse.cpp"),
                    "-o",
                    str(dp_binary),
                ],
            )
            runner.run(
                "trig_independent",
                python_command("verify_bcs23_trig_q40_bounds_independent.py"),
            )
            runner.run(
                "local_profiles_independent",
                [
                    str(local_binary),
                    str(EXP / "bcs23_trig_q40_bounds.bin"),
                    str(EXP / "bcs23_local_q40_profiles.tsv"),
                ],
            )
            runner.run(
                "inverse_dp_independent",
                [
                    str(dp_binary),
                    str(EXP / "bcs23_local_q40_profiles.tsv"),
                    str(regenerated_states),
                ],
            )
            frozen = EXP / "bcs23_rho13_q40_states.tsv"
            if regenerated_states.read_bytes() != frozen.read_bytes():
                raise RuntimeError("independently regenerated Bellman states differ")
            print(f"STATE BYTE COMPARISON PASS  {sha256(regenerated_states)}")

    runner.run("q50_prime_order", python_command("verify_q50_prime_order.py"))
    runner.run(
        "weighted_graph_lattice_gate",
        python_command("verify_bcs23_weighted_graph_lattice_gate_arb.py"),
    )
    runner.run("p50_p52_corollaries", python_command("verify_p50_p52_corollaries.py"))
    runner.run(
        "submission_core_identities",
        python_command("verify_submission_core_identities.py"),
    )
    runner.finish("QUICK" if args.quick else "FULL")


if __name__ == "__main__":
    main()
