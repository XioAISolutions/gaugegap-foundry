"""Finite audit for Ariadne discrete tokenization claims
(Lingsch, Mousavi, De Lorenzis, Mishra, arXiv:2612.19893v1,
submitted 2026-12-12): patches refined by point density, each patch
represented by a 23-bit token, one vocabulary shared across grids,
meshes and point clouds, surface geometry as the zero level set of
a signed distance function (SDF).

This module does NOT run Ariadne, does NOT load its code or weights,
and does NOT reproduce any paper benchmark. It does two finite
things that are checkable in this sandbox:

1. Token-budget arithmetic. Given points per patch, fields per
   point and coordinate dimension, it computes the compression
   ratio of a 23-bit-per-patch-per-field token scheme against raw
   float32 storage, in two accounting modes: coordinates kept raw
   per point, and geometry carried by the tokens themselves. The
   point of the audit is the gap between the modes: on a point
   cloud or surface mesh the coordinates are most of the bytes, so
   a headline ratio depends on whether geometry is inside the
   token budget or sitting next to it uncounted. A car-style
   scenario (pressure plus a 3-component wall-shear-stress field)
   shows what assumptions make a roughly 2.2x ratio in the first
   mode and a roughly 25x ratio in the second mode arithmetically
   consistent; it does not verify any reported car number.

2. A synthetic toy baseline. A smooth 2D field and an SDF geometry
   channel on a 64x64 grid are cut into 4x4 patches. Each patch is
   split into an amplitude (quantized to 10 bits) and a normalized
   pattern (assigned to the nearest entry of a small codebook
   clustered, Lloyd-style, from a separate synthetic ensemble, so
   the test field is not memorized). Relative L1 reconstruction
   error is measured against the token bitrate and against scalar
   quantization at bracketing bitrates. This is a naive baseline
   built here, not Ariadne's trained model: it exercises only
   64 pattern entries (6 bits) of the 13-bit pattern budget, uses
   a regular grid where coordinates are implicit, and its error
   numbers say nothing about the paper's accuracy on real solvers.

CLAIM BOUNDARY
--------------
Finite arithmetic and a synthetic toy baseline only. Nothing here
runs Ariadne, checks its benchmarks, or registers a tokenizer.
Paper numbers that could not be read in the arXiv abstract are
recorded as reported_not_checked, never as verified.
"""
from __future__ import annotations

import json
import math
import random
from datetime import datetime, timezone
from pathlib import Path

CLAIM_BOUNDARY = (
    "Finite token-budget arithmetic and a synthetic toy baseline "
    "only; nothing here runs Ariadne, checks its benchmarks, or "
    "registers a tokenizer, and paper numbers not read in the "
    "arXiv abstract are recorded as reported_not_checked."
)

SCHEMA = "gaugegap.ariadne_check_audit.v1"

PAPER = {
    "arxiv": "2612.19893",
    "title": (
        "Ariadne: Discrete Tokenization for the Physical Sciences "
        "on Arbitrary Domains"
    ),
    "authors": [
        "Levi Lingsch",
        "Sepehr Mousavi",
        "Laura De Lorenzis",
        "Siddhartha Mishra",
    ],
    "version_observed": "v1, submitted 2026-12-12",
    "pages_as_listed": 78,
    "abstract_claims_read_directly": [
        "patches refined according to point density, each patch "
        "represented by a 23-bit token",
        "tokens decoded as neural fields, queryable anywhere "
        "within the support of the patch",
        "surface geometries represented as the zero level set of "
        "a signed distance function",
        "one model trained jointly on 22 datasets (2D fields, 3D "
        "fields, surface fields, 3 geometric shape datasets)",
        "more accurate than CNN tokenizers on 9 of 11 regular-grid "
        "datasets and than transformer tokenizers on 29 PDE "
        "datasets on 26 of them",
        "competitive alternative to implicit neural "
        "representations at similar accuracy, encoding 20x to "
        "8,000x faster, into one shared vocabulary",
        "geometry reconstruction more accurate than classical "
        "codecs and learned approaches at identical bit rates",
    ],
    "reported_not_checked": {
        "token_split": (
            "13 bits local pattern + 10 bits amplitude, as "
            "summarized in the LinkedIn post; the abstract states "
            "23 bits total and does not give the split"
        ),
        "car_example": (
            "4 simulated cars, pressure plus wall shear stress: "
            "2.2x compression with raw 32-bit coordinates kept, "
            "25.4x including metadata when geometry is encoded "
            "too, 4.34 percent relative L1 error, as summarized "
            "in the LinkedIn post; none of these numbers appears "
            "in the abstract text read here"
        ),
        "code_and_weights": (
            "listed as public in the submission comments; not "
            "downloaded or run in this packet"
        ),
        "next_token_prediction": (
            "the abstract frames tokens as representations for "
            "downstream learning and storage; a trained "
            "next-token model predicting new simulations is not "
            "among the abstract's stated results"
        ),
    },
    "provenance": (
        "arXiv abstract page for 2612.19893v1 read 2026-12-18; "
        "LinkedIn post by Daniel Vikulov, 2026-12-17, as relayed "
        "in the commissioning note; full PDF text was not "
        "retrieved in this sandbox"
    ),
}

TOKEN_BITS = 23
PATTERN_BITS_REPORTED = 13
AMPLITUDE_BITS_REPORTED = 10
FLOAT32_BITS = 32


# ------------------------------------------------------------------
# 1. Token-budget arithmetic
# ------------------------------------------------------------------

def token_budget() -> dict:
    """Closed-form vocabulary arithmetic for the reported split."""
    return {
        "token_bits": TOKEN_BITS,
        "pattern_bits_reported": PATTERN_BITS_REPORTED,
        "amplitude_bits_reported": AMPLITUDE_BITS_REPORTED,
        "split_sums_to_token_bits": (
            PATTERN_BITS_REPORTED + AMPLITUDE_BITS_REPORTED
            == TOKEN_BITS
        ),
        "pattern_vocabulary": 2 ** PATTERN_BITS_REPORTED,
        "amplitude_levels": 2 ** AMPLITUDE_BITS_REPORTED,
        "joint_vocabulary": 2 ** TOKEN_BITS,
        "joint_vocabulary_equals_product": (
            2 ** PATTERN_BITS_REPORTED * 2 ** AMPLITUDE_BITS_REPORTED
            == 2 ** TOKEN_BITS
        ),
    }


def raw_bits_per_patch(points_per_patch: int, fields: int,
                       coord_dim: int) -> int:
    """Raw float32 storage: coordinates plus fields, per point."""
    return points_per_patch * FLOAT32_BITS * (coord_dim + fields)


def encoded_bits_per_patch(points_per_patch: int, fields: int,
                           coord_dim: int, mode: str,
                           metadata_bits: int = 0) -> int:
    """Encoded size under one of two accounting modes.

    mode == "coordinates_raw": field patches become 23-bit tokens
    (one per field per patch) but every point keeps raw float32
    coordinates next to the tokens.
    mode == "geometry_encoded": coordinates/geometry are carried
    by the tokens; only per-patch metadata (patch location, scale,
    tree structure) is added, as an explicit parameter because
    headline ratios live or die on whether it is counted.
    ``fields`` counts tokens per patch, so a scheme that spends a
    token on geometry must pass it in metadata_bits or the ratio
    comes out too high; see car_style_scenario.
    """
    tokens = fields * TOKEN_BITS
    if mode == "coordinates_raw":
        return points_per_patch * FLOAT32_BITS * coord_dim + tokens \
            + metadata_bits
    if mode == "geometry_encoded":
        return tokens + metadata_bits
    raise ValueError(f"unknown mode: {mode!r}")


def compression_ratio(points_per_patch: int, fields: int,
                      coord_dim: int, mode: str,
                      metadata_bits: int = 0) -> float:
    return raw_bits_per_patch(points_per_patch, fields, coord_dim) / \
        encoded_bits_per_patch(points_per_patch, fields, coord_dim,
                               mode, metadata_bits)


def ratio_table() -> list:
    rows = []
    for fields in (1, 2, 4):
        for points in (4, 8, 16, 32, 64, 128):
            rows.append({
                "fields_per_point": fields,
                "coord_dim": 3,
                "points_per_patch": points,
                "raw_bits_per_patch": raw_bits_per_patch(
                    points, fields, 3),
                "ratio_coordinates_raw": round(compression_ratio(
                    points, fields, 3, "coordinates_raw"), 4),
                "ratio_geometry_encoded_no_metadata": round(
                    compression_ratio(points, fields, 3,
                                      "geometry_encoded"), 4),
                "ratio_geometry_encoded_64bit_metadata": round(
                    compression_ratio(points, fields, 3,
                                      "geometry_encoded", 64), 4),
            })
    return rows


def coordinate_share(fields: int, coord_dim: int = 3) -> float:
    """Fraction of raw bytes that are coordinates, not fields.

    This is the whole story of the two accounting modes: with
    3 coordinates and 2 fields, 60 percent of the raw file is
    geometry, so tokenizing fields alone can never beat
    1 / 0.6 = 1.67x no matter how large the patches get.
    """
    return coord_dim / (coord_dim + fields)


def coordinates_raw_ceiling(fields: int, coord_dim: int = 3) -> float:
    """Ratio limit as points per patch grows, coordinates kept raw."""
    return (coord_dim + fields) / coord_dim


def car_style_scenario() -> dict:
    """What assumptions make ~2.2x and ~25x mutually consistent?

    Stated assumptions, chosen to mirror the reported car example
    without claiming to reproduce it: fields = 4 (pressure plus a
    3-component wall-shear-stress vector), coord_dim = 3, one
    23-bit token per field per patch. Solve for the points per
    patch at which the coordinates-raw ratio equals 2.2, then ask
    what per-patch metadata the geometry-encoded ratio of 25.4
    would imply at that same patch size.
    """
    fields, coord_dim = 4, 3
    target_raw_mode = 2.2
    target_geo_mode = 25.4
    # raw = P*32*7 ; encoded_raw_mode = P*32*3 + 4*23
    # P*224 = 2.2*(P*96 + 92)  ->  P = 2.2*92 / (224 - 2.2*96)
    points = target_raw_mode * fields * TOKEN_BITS / (
        FLOAT32_BITS * (coord_dim + fields)
        - target_raw_mode * FLOAT32_BITS * coord_dim)
    raw = points * FLOAT32_BITS * (coord_dim + fields)
    implied_encoded_geo = raw / target_geo_mode
    implied_metadata = implied_encoded_geo - fields * TOKEN_BITS
    # The four field tokens carry no shape. If geometry costs one more
    # token per patch, as the SDF channel does in synthetic_baseline,
    # it comes out of that remainder before any metadata does.
    after_geometry_token = implied_metadata - TOKEN_BITS
    return {
        "assumptions": {
            "fields_per_point": fields,
            "fields_note": "pressure + 3-component wall shear stress",
            "coord_dim": coord_dim,
            "tokens_per_patch": fields,
            "token_bits_each": TOKEN_BITS,
        },
        "reported_ratios_status": "reported_not_checked",
        "points_per_patch_at_2p2x_coordinates_raw": round(points, 3),
        "ratio_coordinates_raw_at_16_points": round(
            compression_ratio(16, fields, coord_dim,
                              "coordinates_raw"), 4),
        "ratio_geometry_encoded_at_16_points_no_metadata": round(
            compression_ratio(16, fields, coord_dim,
                              "geometry_encoded"), 4),
        "implied_metadata_bits_per_patch_at_25p4x": round(
            implied_metadata, 2),
        "if_geometry_takes_one_token_per_patch": {
            "ratio_geometry_encoded_at_16_points_no_metadata": round(
                compression_ratio(16, fields, coord_dim,
                                  "geometry_encoded", TOKEN_BITS), 4),
            "implied_metadata_bits_per_patch_at_25p4x": round(
                after_geometry_token, 2),
        },
        "reading": (
            "the two reported ratios are arithmetically consistent "
            "with roughly 16 points per patch and roughly 47 bits "
            "per patch beyond the four field tokens in the "
            "geometry-encoded mode; those 47 bits have to cover the "
            "geometry as well as the metadata, so if geometry takes "
            "one 23-bit token per patch about 24 are left for "
            "metadata; the gap between 25.4x and the 39x of field "
            "tokens alone is geometry plus metadata, and the gap "
            "between 2.2x and 25.4x is the raw coordinates"
        ),
    }


# ------------------------------------------------------------------
# 2. Synthetic toy baseline (not Ariadne's trained model)
# ------------------------------------------------------------------

GRID = 64
PATCH = 4
CODEBOOK_SIZE = 64
AMPLITUDE_LEVELS = 2 ** AMPLITUDE_BITS_REPORTED
ENSEMBLE_FIELDS = 16
TRAIN_PATCH_SAMPLE = 1536
KMEANS_ITERATIONS = 10
SEED = 20261218


def smooth_field(grid: int = GRID, phase_a: float = 0.0,
                 phase_b: float = 1.3, freq_a: float = 1.3,
                 freq_b: float = 2.1) -> list:
    """Deterministic smooth scalar field on the unit square."""
    out = []
    for j in range(grid):
        y = j / (grid - 1)
        row = []
        for i in range(grid):
            x = i / (grid - 1)
            v = math.sin(2 * math.pi * (freq_a * x + 0.7 * y)
                         + phase_a)
            v += 0.6 * math.cos(2 * math.pi * (freq_b * y - 0.5 * x)
                                + phase_b)
            v += 0.9 * math.exp(-((x - 0.35) ** 2
                                  + (y - 0.62) ** 2) / 0.02)
            row.append(v)
        out.append(row)
    return out


def sdf_field(grid: int = GRID, cx: float = 0.5, cy: float = 0.5,
              a: float = 0.32, b: float = 0.22) -> list:
    """Approximate signed distance to an ellipse; zero on surface."""
    out = []
    for j in range(grid):
        y = j / (grid - 1)
        row = []
        for i in range(grid):
            x = i / (grid - 1)
            q = math.sqrt(((x - cx) / a) ** 2 + ((y - cy) / b) ** 2)
            row.append((q - 1.0) * b)
        out.append(row)
    return out


def extract_patches(field: list, patch: int = PATCH) -> list:
    grid = len(field)
    patches = []
    for pj in range(0, grid, patch):
        for pi in range(0, grid, patch):
            vec = []
            for j in range(pj, pj + patch):
                for i in range(pi, pi + patch):
                    vec.append(field[j][i])
            patches.append(vec)
    return patches


def split_amplitude_pattern(vec: list) -> tuple:
    """Amplitude = signed largest-magnitude entry; pattern = vec/a."""
    a = max(vec, key=abs)
    if a == 0.0:
        return 0.0, [0.0] * len(vec)
    return a, [v / a for v in vec]


def _dist2(u: list, v: list) -> float:
    return sum((x - y) ** 2 for x, y in zip(u, v))


def train_codebook(patterns: list, size: int = CODEBOOK_SIZE,
                   iterations: int = KMEANS_ITERATIONS) -> list:
    """Deterministic Lloyd clustering; stride-spaced initial picks."""
    if size > len(patterns):
        raise ValueError("codebook larger than training sample")
    stride = len(patterns) / size
    centroids = [list(patterns[int(k * stride)]) for k in range(size)]
    for _ in range(iterations):
        sums = [[0.0] * len(patterns[0]) for _ in range(size)]
        counts = [0] * size
        for p in patterns:
            best = min(range(size),
                       key=lambda k: _dist2(p, centroids[k]))
            counts[best] += 1
            for d, val in enumerate(p):
                sums[best][d] += val
        for k in range(size):
            if counts[k]:
                centroids[k] = [s / counts[k] for s in sums[k]]
    return centroids


def quantize_amplitude(a: float, lo: float, hi: float,
                       levels: int = AMPLITUDE_LEVELS) -> float:
    """Uniform quantization, midpoint reconstruction per bin."""
    if hi <= lo:
        return lo
    width = (hi - lo) / levels
    k = int((a - lo) / width)
    k = min(levels - 1, max(0, k))
    return lo + (k + 0.5) * width


def encode_decode_patches(patches: list, codebook: list,
                          amp_lo: float, amp_hi: float) -> list:
    decoded = []
    for vec in patches:
        a, pattern = split_amplitude_pattern(vec)
        best = min(range(len(codebook)),
                   key=lambda k: _dist2(pattern, codebook[k]))
        a_q = quantize_amplitude(a, amp_lo, amp_hi)
        decoded.append([a_q * c for c in codebook[best]])
    return decoded


def relative_l1(original: list, decoded: list) -> float:
    num = sum(abs(o - d) for ov, dv in zip(original, decoded)
              for o, d in zip(ov, dv))
    den = sum(abs(o) for ov in original for o in ov)
    return num / den if den else 0.0


def scalar_quantization_error(field: list, bits: int) -> float:
    """Uniform scalar quantization of every point, global range."""
    flat = [v for row in field for v in row]
    lo, hi = min(flat), max(flat)
    levels = 2 ** bits
    decoded = [[quantize_amplitude(v, lo, hi, levels) for v in row]
               for row in field]
    orig = [[v] for v in flat]
    dec = [[v] for row in decoded for v in row]
    return relative_l1(orig, dec)


def training_patterns() -> list:
    """Patterns from a synthetic ensemble disjoint from the test
    field's parameters, pooled across field and SDF channels so
    one codebook serves both, mirroring a shared vocabulary."""
    rng = random.Random(SEED)
    patterns = []
    for _ in range(ENSEMBLE_FIELDS):
        f = smooth_field(phase_a=rng.uniform(0, 6.28),
                         phase_b=rng.uniform(0, 6.28),
                         freq_a=rng.uniform(0.8, 1.9),
                         freq_b=rng.uniform(1.4, 2.8))
        g = sdf_field(cx=rng.uniform(0.38, 0.62),
                      cy=rng.uniform(0.38, 0.62),
                      a=rng.uniform(0.24, 0.4),
                      b=rng.uniform(0.16, 0.3))
        for field in (f, g):
            for vec in extract_patches(field):
                _a, pattern = split_amplitude_pattern(vec)
                patterns.append(pattern)
    rng.shuffle(patterns)
    return patterns[:TRAIN_PATCH_SAMPLE]


def synthetic_baseline() -> dict:
    field = smooth_field()
    sdf = sdf_field()
    channels = {"smooth_field": field, "sdf_geometry": sdf}
    patterns = training_patterns()
    codebook = train_codebook(patterns)

    patches_per_channel = (GRID // PATCH) ** 2
    points_per_patch = PATCH * PATCH
    # Amplitude range per channel from the test channel itself: two
    # float32 values the decoder needs, charged to the bitrate below.
    results = {}
    for name, chan in channels.items():
        patches = extract_patches(chan)
        amps = [split_amplitude_pattern(v)[0] for v in patches]
        decoded = encode_decode_patches(patches, codebook,
                                        min(amps), max(amps))
        results[name] = {
            "relative_l1_patch_token": round(
                relative_l1(patches, decoded), 6),
            "relative_l1_scalar_1bit": round(
                scalar_quantization_error(chan, 1), 6),
            "relative_l1_scalar_2bit": round(
                scalar_quantization_error(chan, 2), 6),
            "relative_l1_scalar_4bit": round(
                scalar_quantization_error(chan, 4), 6),
        }

    total_token_bits = patches_per_channel * len(channels) * TOKEN_BITS
    range_bits = 2 * FLOAT32_BITS
    total_bits = total_token_bits + len(channels) * range_bits
    total_points = GRID * GRID
    bits_per_point = total_bits / (total_points * len(channels))
    range_per_point = range_bits / total_points
    raw_field_bits = total_points * len(channels) * FLOAT32_BITS
    raw_with_coords_bits = total_points * (
        len(channels) + 2) * FLOAT32_BITS
    return {
        "setup": {
            "grid": GRID,
            "patch": PATCH,
            "points_per_patch": points_per_patch,
            "patches_per_channel": patches_per_channel,
            "channels": list(channels),
            "codebook_size_used": CODEBOOK_SIZE,
            "pattern_bits_exercised": int(math.log2(CODEBOOK_SIZE)),
            "pattern_bits_budget_reported": PATTERN_BITS_REPORTED,
            "amplitude_bits": AMPLITUDE_BITS_REPORTED,
            "training": (
                "Lloyd clustering on normalized patterns pooled "
                "from a 16-field synthetic ensemble with parameters "
                "disjoint from the test field; codebook itself is "
                "shared side information and is not charged to the "
                "per-sample bitrate, exactly as a trained "
                "tokenizer's weights are not"
            ),
            "coordinates": (
                "regular grid, coordinates implicit in the index; "
                "geometry enters only as the SDF channel, unlike a "
                "point cloud where coordinates are stored per point"
            ),
        },
        "bitrate": {
            "total_token_bits": total_token_bits,
            "amplitude_range_bits": len(channels) * range_bits,
            "total_bits": total_bits,
            "bits_per_point_all_channels": round(
                total_bits / total_points, 6),
            "bits_per_point_per_channel": round(bits_per_point, 6),
            "compression_vs_float32_fields_only": round(
                raw_field_bits / total_bits, 2),
            "compression_vs_float32_fields_plus_2d_coords": round(
                raw_with_coords_bits / total_bits, 2),
            "scalar_bracket_note": (
                f"patch bitrate is {bits_per_point:.6f} bits per "
                "point per channel, its amplitude range included; "
                "scalar quantization stores the same two range "
                f"values, so its brackets are {1 + range_per_point:.6f} "
                f"and {2 + range_per_point:.6f}; scalar errors at "
                "both brackets are reported"
            ),
        },
        "channels": results,
        "reading": (
            "the toy patch scheme beats scalar quantization at "
            "both bracketing bitrates on both channels in this "
            "synthetic test, which is the expected direction for "
            "any patch codebook on smooth data and is not evidence "
            "about Ariadne's accuracy; the SDF channel comes out "
            "easier here, not harder, because a distance field is "
            "locally near-linear so its normalized patterns repeat "
            "across patches, which need not hold for a car surface "
            "with sharp features"
        ),
    }


# ------------------------------------------------------------------
# Audit assembly
# ------------------------------------------------------------------

def evaluate_kill_criteria(audit: dict) -> list:
    budget = audit["token_budget"]
    car = audit["car_style_scenario"]
    synth = audit["synthetic_baseline"]
    chans = synth["channels"]
    checks = [
        ("split_sums_to_23_bits",
         budget["split_sums_to_token_bits"]
         and budget["joint_vocabulary_equals_product"]),
        ("coordinates_raw_ceiling_below_geometry_mode",
         audit["coordinate_accounting"][
             "ceiling_fields_2"] < 2.0
         and car["ratio_geometry_encoded_at_16_points_no_metadata"]
         > 10 * car["ratio_coordinates_raw_at_16_points"]),
        ("car_style_gap_reproduced_arithmetically",
         15.0 < car["points_per_patch_at_2p2x_coordinates_raw"] < 17.0
         and 30.0 < car["implied_metadata_bits_per_patch_at_25p4x"]
         < 70.0),
        ("toy_patch_beats_scalar_brackets",
         all(c["relative_l1_patch_token"]
             < c["relative_l1_scalar_2bit"]
             < c["relative_l1_scalar_1bit"]
             for c in chans.values())),
        ("reported_numbers_marked_not_checked",
         audit["paper"]["reported_not_checked"][
             "car_example"].startswith("4 simulated cars")),
        ("no_trained_model_claimed",
         "not Ariadne" in audit["claim_boundary"]
         or "nothing here runs Ariadne" in audit["claim_boundary"]),
    ]
    return [{"criterion": name, "passed": bool(ok)}
            for name, ok in checks]


def build_audit() -> dict:
    audit = {
        "schema": SCHEMA,
        "source": (
            "LinkedIn post by Daniel Vikulov, 2026-12-17, as "
            "relayed in the commissioning note; arXiv:2612.19893v1 "
            "abstract read 2026-12-18"
        ),
        "checked_at": datetime.now(timezone.utc).date().isoformat(),
        "paper": PAPER,
        "claim_boundary": CLAIM_BOUNDARY,
        "token_budget": token_budget(),
        "coordinate_accounting": {
            "coordinate_share_of_raw_bytes_fields_1": round(
                coordinate_share(1), 4),
            "coordinate_share_of_raw_bytes_fields_2": round(
                coordinate_share(2), 4),
            "coordinate_share_of_raw_bytes_fields_4": round(
                coordinate_share(4), 4),
            "ceiling_fields_1": round(coordinates_raw_ceiling(1), 4),
            "ceiling_fields_2": round(coordinates_raw_ceiling(2), 4),
            "ceiling_fields_4": round(coordinates_raw_ceiling(4), 4),
            "reading": (
                "with coordinates kept raw, compression is capped "
                "at (3+F)/3 however large patches grow; every "
                "headline ratio above that cap is a statement "
                "about geometry being inside the token budget"
            ),
        },
        "ratio_table": ratio_table(),
        "car_style_scenario": car_style_scenario(),
        "synthetic_baseline": synthetic_baseline(),
        "not_checked": [
            "Ariadne code and weights (not downloaded or run)",
            "all paper benchmark tables (9/11, 26/29, INR speed, "
            "geometry bit-rate comparisons) beyond the abstract's "
            "own statements",
            "car example numbers and the 13+10 token split "
            "(reported_not_checked; not in the abstract text)",
            "any downstream next-token prediction model",
        ],
    }
    audit["kill_criteria"] = evaluate_kill_criteria(audit)
    audit["passed"] = all(c["passed"] for c in audit["kill_criteria"])
    return audit


def main() -> None:
    audit = build_audit()
    root = Path(__file__).resolve().parents[2]
    out = root / "evidence" / "ariadne-0001.audit.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(audit, indent=2) + "\n")
    synth = audit["synthetic_baseline"]["channels"]
    print(f"passed: {audit['passed']}")
    for name, c in synth.items():
        print(f"{name}: patch rel-L1 {c['relative_l1_patch_token']}"
              f" vs scalar 1-bit {c['relative_l1_scalar_1bit']}"
              f" / 2-bit {c['relative_l1_scalar_2bit']}")
    car = audit["car_style_scenario"]
    print("car-style: 2.2x at "
          f"{car['points_per_patch_at_2p2x_coordinates_raw']} "
          "points/patch, implied metadata at 25.4x: "
          f"{car['implied_metadata_bits_per_patch_at_25p4x']} bits")
    print(f"evidence written to {out}")


if __name__ == "__main__":
    main()
