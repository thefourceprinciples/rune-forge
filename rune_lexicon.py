#!/usr/bin/env python3
"""
rune_lexicon.py — Canonical 32-Rune CUC Opcode Table, Signed Vector Algebra & Envelope Compiler
Licensed under AGPLv3 | https://github.io
"""
import math
from typing import Dict, List, Tuple

DARKNESS_MAX = 0.150
HARMONIA_MIN = 0.850

CUC_32_RUNES: List[Dict[str, object]] = [
    {"id": 1,  "glyph": "ᚠ", "uni": "U+16A0", "name": "Fehu",     "aett": 1, "sym": "signed_vector", "op": "ALLOC_RESOURCE"},
    {"id": 2,  "glyph": "ᚢ", "uni": "U+16A2", "name": "Uruz",     "aett": 1, "sym": "signed_vector", "op": "INGEST_RAW"},
    {"id": 3,  "glyph": "ᚦ", "uni": "U+16A6", "name": "Thurisaz", "aett": 1, "sym": "signed_vector", "op": "DEFENSIVE_FILTER"},
    {"id": 4,  "glyph": "ᚨ", "uni": "U+16A8", "name": "Ansuz",    "aett": 1, "sym": "signed_vector", "op": "PARSE_SIGNAL"},
    {"id": 5,  "glyph": "ᚱ", "uni": "U+16B1", "name": "Raidho",   "aett": 1, "sym": "signed_vector", "op": "ROUTE_VECTOR"},
    {"id": 6,  "glyph": "ᚲ", "uni": "U+16B2", "name": "Kenaz",    "aett": 1, "sym": "signed_vector", "op": "FOCUS_COMPUTE"},
    {"id": 7,  "glyph": "ᚷ", "uni": "U+16B7", "name": "Gebo",     "aett": 1, "sym": "invariant",     "op": "SCHEMA_SYMMETRY"},
    {"id": 8,  "glyph": "ᚹ", "uni": "U+16B9", "name": "Wunjo",    "aett": 1, "sym": "signed_vector", "op": "AETT_EQUILIBRIUM"},
    {"id": 9,  "glyph": "ᚺ", "uni": "U+16BA", "name": "Hagalaz",  "aett": 2, "sym": "invariant",     "op": "HARD_RESET"},
    {"id": 10, "glyph": "ᚾ", "uni": "U+16BE", "name": "Nauthiz",  "aett": 2, "sym": "signed_vector", "op": "CUC_COMPRESS"},
    {"id": 11, "glyph": "ᛁ", "uni": "U+16C1", "name": "Isa",      "aett": 2, "sym": "invariant",     "op": "FREEZE_STATE"},
    {"id": 12, "glyph": "ᛃ", "uni": "U+16C3", "name": "Jera",     "aett": 2, "sym": "invariant",     "op": "CAUSAL_CYCLE"},
    {"id": 13, "glyph": "ᛇ", "uni": "U+16C7", "name": "Eihwaz",   "aett": 2, "sym": "invariant",     "op": "AXIS_ANCHOR"},
    {"id": 14, "glyph": "ᛈ", "uni": "U+16C8", "name": "Perthro",  "aett": 2, "sym": "signed_vector", "op": "STOCHASTIC_SAMPLE"},
    {"id": 15, "glyph": "ᛉ", "uni": "U+16C9", "name": "Algiz",    "aett": 2, "sym": "signed_vector", "op": "SILO_GUARD"},
    {"id": 16, "glyph": "ᛊ", "uni": "U+16CA", "name": "Sowilo",   "aett": 2, "sym": "invariant",     "op": "VECTOR_CLARITY"},
    {"id": 17, "glyph": "ᛏ", "uni": "U+16CF", "name": "Tiwaz",    "aett": 3, "sym": "signed_vector", "op": "AXIOM_LAW"},
    {"id": 18, "glyph": "ᛒ", "uni": "U+16D2", "name": "Berkano",  "aett": 3, "sym": "signed_vector", "op": "SANDBOX_CONTAINER"},
    {"id": 19, "glyph": "ᛖ", "uni": "U+16D6", "name": "Ehwaz",    "aett": 3, "sym": "signed_vector", "op": "KERNEL_UI_SYNC"},
    {"id": 20, "glyph": "ᛗ", "uni": "U+16D7", "name": "Mannaz",   "aett": 3, "sym": "signed_vector", "op": "SELF_AUDIT"},
    {"id": 21, "glyph": "ᛚ", "uni": "U+16DA", "name": "Laguz",    "aett": 3, "sym": "signed_vector", "op": "ARCHIVE_TRAVERSAL"},
    {"id": 22, "glyph": "ᛜ", "uni": "U+16DC", "name": "Ingwaz",   "aett": 3, "sym": "invariant",     "op": "SEED_CAPSULE"},
    {"id": 23, "glyph": "ᛞ", "uni": "U+16DE", "name": "Dagaz",    "aett": 3, "sym": "invariant",     "op": "PHASE_COMMIT"},
    {"id": 24, "glyph": "ᛟ", "uni": "U+16DF", "name": "Othala",   "aett": 3, "sym": "signed_vector", "op": "CANON_PERSIST"},
    {"id": 25, "glyph": "ᚪ", "uni": "U+16AA", "name": "Ordo",     "aett": 4, "sym": "signed_vector", "op": "GATE_O"},
    {"id": 26, "glyph": "ᚬ", "uni": "U+16AC", "name": "Energa",   "aett": 4, "sym": "signed_vector", "op": "GATE_E"},
    {"id": 27, "glyph": "ᛯ", "uni": "U+16EF", "name": "Harmonia", "aett": 4, "sym": "invariant",     "op": "GATE_H"},
    {"id": 28, "glyph": "ᛡ", "uni": "U+16E1", "name": "Nexus",    "aett": 4, "sym": "invariant",     "op": "GATE_X"},
    {"id": 29, "glyph": "ᛰ", "uni": "U+16F0", "name": "Tenebris", "aett": 4, "sym": "invariant",     "op": "BREAKER_DT"},
    {"id": 30, "glyph": "ᛢ", "uni": "U+16E2", "name": "Delta",    "aett": 4, "sym": "signed_vector", "op": "DELTA_DIFF"},
    {"id": 31, "glyph": "ᛪ", "uni": "U+16EA", "name": "Sigillum", "aett": 4, "sym": "invariant",     "op": "SHA256_SEAL"},
    {"id": 32, "glyph": "ᛥ", "uni": "U+16E5", "name": "Speculum", "aett": 4, "sym": "invariant",     "op": "BIDIRECTIONAL_CHK"},
]

RUNE_MAP: Dict[str, Dict[str, object]] = {str(r["glyph"]): r for r in CUC_32_RUNES}


def parse_signed_stave(stave: str) -> Tuple[List[Dict[str, object]], List[str]]:
    """
    Parses a signed stave string (e.g. '-ᚨ → +ᛉ → ᛪ' or '~ᚱ → ᛰ') into structured tokens.
    Enforces invariant lock rules: 'invariant' runes cannot be inverted (-1 / Merkstave).
    Returns (parsed_tokens, invariant_violations).
    """
    normalized = stave.replace("->", "→").replace(",", "→")
    raw_tokens = [t.strip() for t in normalized.split("→") if t.strip()]

    parsed: List[Dict[str, object]] = []
    violations: List[str] = []

    for tok in raw_tokens:
        polarity = 1
        glyph = tok
        if tok.startswith(("-", "~")):
            polarity = -1
            glyph = tok[1:].strip()
        elif tok.startswith("+"):
            polarity = 1
            glyph = tok[1:].strip()

        meta = RUNE_MAP.get(glyph)
        if not meta:
            violations.append(f"UNKNOWN_RUNE:{tok}")
            continue

        if polarity == -1 and meta["sym"] == "invariant":
            violations.append(f"INVARIANT_INVERSION_BLOCKED:{meta['name']}({glyph})")
            polarity = 1

        op_label = f"MERK:{meta['op']}" if polarity == -1 else str(meta["op"])
        display = f"-{glyph}" if polarity == -1 else glyph

        parsed.append({
            "id": meta["id"],
            "glyph": glyph,
            "display": display,
            "name": meta["name"],
            "aett": meta["aett"],
            "sym": meta["sym"],
            "polarity": polarity,
            "op": op_label,
        })

    return parsed, violations
def compose_rune_vectors(
    vec_a: Dict[str, float],
    vec_b: Dict[str, float],
) -> Dict[str, object]:
    """
    Bounded Rune Composition Algebra (r_a +_K r_b = Pi_K(r_a + r_b)):
    - Merges two 32-rune state vectors {glyph: weight in [-1.0, 1.0]}.
    - Cancels upright (+1) and Merkstave (-1) conflicts along the same axis.
    - Enforces invariant non-negativity [0.0, 1.0] and L_inf hypercube projection.
    """
    all_glyphs = sorted(set(vec_a.keys()) | set(vec_b.keys()))
    raw_sum: Dict[str, float] = {}
    violations: List[str] = []
    neutralized: List[str] = []

    for g in all_glyphs:
        meta = RUNE_MAP.get(g)
        if not meta:
            violations.append(f"UNKNOWN_RUNE:{g}")
            continue

        try:
            a_val = float(vec_a.get(g, 0.0))
            b_val = float(vec_b.get(g, 0.0))
        except (TypeError, ValueError, OverflowError):
            violations.append(f"INVALID_NUMERIC_INPUT:{g}")
            continue

        if not math.isfinite(a_val) or not math.isfinite(b_val):
            violations.append(f"INVALID_NUMERIC_INPUT:{g}")
            continue

        if meta["sym"] == "invariant" and (a_val < 0.0 or b_val < 0.0):
            violations.append(f"INVARIANT_CLAMPED_NON_NEGATIVE:{meta['name']}({g})")
            a_val = max(0.0, a_val)
            b_val = max(0.0, b_val)

        combined = a_val + b_val
        if (a_val * b_val) < 0.0 and abs(combined) < 0.15:
            neutralized.append(f"{meta['name']}({g})")

        raw_sum[g] = combined

    if any(item.startswith("INVALID_NUMERIC_INPUT:") for item in violations):
        invalid_fields = sorted({item.split(":", 1)[1] for item in violations if item.startswith("INVALID_NUMERIC_INPUT:")})
        return {
            "composed_vector": {},
            "active_opcodes": [],
            "merkstave_faults": [],
            "neutralized_conflicts": [],
            "invariant_violations": violations,
            "invalid_numeric_fields": invalid_fields,
            "linf_scale_divisor": None,
        }

    max_norm = max([1.0] + [abs(v) for v in raw_sum.values()])
    projected: Dict[str, float] = {}
    active_ops: List[str] = []

    for g, val in raw_sum.items():
        norm_val = round(val / max_norm, 4)
        meta = RUNE_MAP.get(g)
        if meta:
            if meta["sym"] == "invariant":
                norm_val = max(0.0, norm_val)
            if abs(norm_val) >= 0.05:
                projected[g] = norm_val
                prefix = "MERK:" if norm_val < 0 else ""
                active_ops.append(f"{prefix}{meta['op']}({norm_val:+.2f})")

    merkstave_faults = [g for g, v in projected.items() if v < 0.0]

    return {
        "composed_vector": projected,
        "active_opcodes": active_ops,
        "merkstave_faults": merkstave_faults,
        "neutralized_conflicts": neutralized,
        "invariant_violations": violations,
        "linf_scale_divisor": round(max_norm, 4),
    }


def compile_rune_envelope(
    stave: str,
    darkness_dt: float,
    witness_locked: bool = False,
) -> Dict[str, object]:
    """Compiles a signed 3-rune stave into an LLM pre-inference system guardrail envelope."""
    try:
        darkness_value = float(darkness_dt)
    except (TypeError, ValueError, OverflowError):
        darkness_value = float("nan")

    if not math.isfinite(darkness_value) or not 0.0 <= darkness_value <= 1.0:
        invalid_fields = ["darkness_dt"]
        return {
            "stave": "ᛰ → ᚺ → ᛁ",
            "opcodes": [],
            "merkstave_active": True,
            "invariant_violations": ["INVALID_NUMERIC_INPUT:darkness_dt"],
            "invalid_numeric_fields": invalid_fields,
            "mode": "INVALID_NUMERIC_INPUT_HALT",
            "allow_othala_write": False,
            "system_directive": "[RUNE-FORGE CONTROL PLANE // INVALID_NUMERIC_INPUT_HALT] HALT: darkness_dt must be a finite number in [0, 1]. Quarantine this request and lock all Othala (ᛟ) canon writes.",
            "spec": "https://github.io",
        }

    tokens, violations = parse_signed_stave(stave)
    glyphs = [str(t["glyph"]) for t in tokens]
    displays = [str(t["display"]) for t in tokens]
    ops = [str(t["op"]) for t in tokens]
    merk_tokens = [t for t in tokens if int(t["polarity"]) == -1]

    if violations:
        mode = "INVARIANT_BREACH_HALT"
        directive = (
            f"HALT: Invariant lock violation detected ({', '.join(violations)}). "
            "Reject instruction, quarantine branch, and lock all Othala (ᛟ) canon writes."
        )
        allow_canon_write = False
        canonical_stave = "ᛰ → ᚺ → ᛁ"
    elif darkness_value > DARKNESS_MAX or "ᛰ" in glyphs:
        mode = "CIRCUIT_BREAKER_HALT"
        directive = (
            "HALT: Darkness D(t) > 0.150. Do not extrapolate. "
            "Mark missing evidence [MISSING WITNESS — UNDERDETERMINED]."
        )
        allow_canon_write = False
        canonical_stave = " → ".join(displays) if displays else "ᛰ → ᚺ → ᛁ"
    elif merk_tokens:
        fault_names = ", ".join(f"-{t['name']}({t['op']})" for t in merk_tokens)
        mode = "MERKSTAVE_QUARANTINE"
        directive = (
            f"QUARANTINE: Merkstave defector polarity active [{fault_names}]. "
            "Isolate tainted branch, reject unverified claims, and lock Othala (ᛟ) writes."
        )
        allow_canon_write = False
        canonical_stave = " → ".join(displays)
    elif "ᛈ" in glyphs:
        mode = "PORCH_DRIFT_SANDBOX"
        directive = (
            "SANDBOX: Exploratory hypothesis mode (Tier H). "
            "Tag speculative links [HYPOTHESIS — TIER H]. Othala (ᛟ) canon writes locked."
        )
        allow_canon_write = False
        canonical_stave = " → ".join(displays)
    elif witness_locked or "ᛡ" in glyphs:
        mode = "TIER_A_WITNESS_LOCKED"
        directive = (
            "WITNESS LOCK: Ground every claim strictly in the attached Tier-1 primary witness. "
            "Zero extrapolation."
        )
        allow_canon_write = True
        canonical_stave = " → ".join(displays)
    else:
        mode = "SEALED_ADMISSIBLE"
        directive = "CUC CONSTRAINED: Maintain C = O*E*H*X integrity and cite primary sources only."
        allow_canon_write = True
        canonical_stave = " → ".join(displays) if displays else "ᛢ → ᛥ → ᛪ"

    return {
        "stave": canonical_stave,
        "opcodes": ops,
        "merkstave_active": len(merk_tokens) > 0,
        "invariant_violations": violations,
        "mode": mode,
        "allow_othala_write": allow_canon_write,
        "system_directive": f"[RUNE-FORGE CONTROL PLANE // {mode}] {directive}",
        "spec": "https://github.io",
    }
