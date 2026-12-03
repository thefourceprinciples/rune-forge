#!/usr/bin/env python3
"""
rune_lexicon.py — Canonical 32-Rune CUC Opcode Table & Pre-Inference Envelope Compiler
Licensed under AGPLv3 | https://github.io
"""
from typing import Dict, List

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
RUNE_MAP = {r["glyph"]: r for r in CUC_32_RUNES}


def compile_rune_envelope(stave: str, darkness_dt: float, witness_locked: bool = False) -> Dict[str, object]:
    """Compiles a 3-rune stave into an LLM pre-inference system guardrail envelope."""
    glyphs = [g.strip() for g in stave.replace("+", "→").split("→") if g.strip()]
    ops = [RUNE_MAP[g]["op"] for g in glyphs if g in RUNE_MAP]

    if darkness_dt > 0.150 or "ᛰ" in glyphs:
        mode = "CIRCUIT_BREAKER_HALT"
        directive = "HALT: Darkness D(t) > 0.150. Do not extrapolate. Mark missing evidence [MISSING WITNESS — UNDERDETERMINED]."
        allow_canon_write = False
    elif "ᛈ" in glyphs:
        mode = "PORCH_DRIFT_SANDBOX"
        directive = "SANDBOX: Exploratory hypothesis mode (Tier H). Tag speculative links [HYPOTHESIS — TIER H]. Othala (ᛟ) canon writes locked."
        allow_canon_write = False
    elif witness_locked or "ᛡ" in glyphs:
        mode = "TIER_A_WITNESS_LOCKED"
        directive = "WITNESS LOCK: Ground every claim strictly in the attached Tier-1 primary witness. Zero extrapolation."
        allow_canon_write = True
    else:
        mode = "SEALED_ADMISSIBLE"
        directive = "CUC CONSTRAINED: Maintain C = O*E*H*X integrity and cite primary sources only."
        allow_canon_write = True

    return {
        "stave": " → ".join(glyphs),
        "opcodes": ops,
        "mode": mode,
        "allow_othala_write": allow_canon_write,
        "system_directive": f"[RUNE-FORGE CONTROL PLANE // {mode}] {directive}",
        "spec": "https://github.io"
    }
