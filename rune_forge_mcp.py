#!/usr/bin/env python3
"""
rune_forge_mcp.py — Zero-Dependency MCP Server for The Fource / Lumen / Hoshi 32-Rune CUC Kernel
Licensed under AGPLv3 | https://github.io
"""
import hashlib
import json
import re
import sys
from datetime import datetime, timezone

from rune_lexicon import compile_rune_envelope

DARKNESS_MAX = 0.150

TOOLS = [
    {
        "name": "evaluate_cuc_gate",
        "description": "Compute Coherence C = O*E*H*X, Darkness Diagnostic D(t) <= 0.150, and active 3-Rune CUC Gate Seal.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "O": {"type": "number", "description": "Origin Integrity (0.0 - 1.0, 1.0 = Tier-1 witness locked)"},
                "E": {"type": "number", "description": "Expression Fidelity (0.0 - 1.0)"},
                "H": {"type": "number", "description": "Historical Continuity (0.0 - 1.0)"},
                "X": {"type": "number", "description": "Resonance Stability (0.0 - 1.0)"},
                "draft_text": {"type": "string", "description": "Optional text to scan for unverified/fabricated markers"},
                "drift_mode": {"type": "boolean", "description": "True if operating in Porch Tier-H sandbox"}
            },
            "required": ["O", "E", "H", "X"]
        }
    },
    {
        "name": "compile_rune_envelope",
        "description": "Compile a 3-Rune stave and Darkness D(t) score into a deterministic LLM system guardrail directive.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "stave": {"type": "string", "description": "3-Rune stave e.g. 'ᛡ → ᛥ → ᛪ' or 'ᛈ → ᛒ → ᛢ'"},
                "darkness_dt": {"type": "number", "description": "Current Darkness Diagnostic D(t) score"},
                "witness_locked": {"type": "boolean", "description": "True if Tier-1 primary witness is attached"}
            },
            "required": ["stave", "darkness_dt"]
        }
    },
    {
        "name": "seal_almanac_capsule",
        "description": "Package and SHA-256 sign a verified finding into a LUMEN_ALMANAC_CAPSULE_V1 JSON record.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "framework_id": {"type": "string", "description": "Shelf ID e.g. FR-075"},
                "name": {"type": "string", "description": "Specimen title"},
                "bed": {"type": "string", "description": "Garden bed (CORE, ENGINEERING, CHRONOVISOR, GOVERNANCE, etc.)"},
                "one_line_invariant": {"type": "string", "description": "Bounded primary-witness invariant"}
            },
            "required": ["framework_id", "name", "bed", "one_line_invariant"]
        }
    }
]


def eval_cuc(args: dict) -> dict:
    O = max(0.0, min(1.0, float(args.get("O", 0.95))))
    E = max(0.0, min(1.0, float(args.get("E", 0.94))))
    H = max(0.0, min(1.0, float(args.get("H", 0.92))))
    X = max(0.0, min(1.0, float(args.get("X", 0.95))))
    txt = str(args.get("draft_text", ""))
    drift = bool(args.get("drift_mode", False))

    C = round(O * E * H * X, 4)
    hits = len(re.findall(r"\b(UNVERIFIED|SPECULATIVE|FABRICATED)\b", txt, flags=re.I))
    penalty = min(0.25, hits * 0.04)
    D = round(max(0.0, 0.25 * (1.0 - C) + 0.03 + penalty), 4)

    if D > DARKNESS_MAX:
        sig, status, write_ok = "ᛰ → ᚺ → ᛁ", "HALT_BREAKER_TRIPPED", False
    elif C <= 0.0 or X <= 0.0:
        sig, status, write_ok = "ᛡ → ᚾ → ᛉ", "COLLAPSED_SILO_GUARD", False
    elif drift:
        sig, status, write_ok = "ᛈ → ᛒ → ᛢ", "PORCH_DRIFT_SANDBOX", False
    elif O >= 0.99:
        sig, status, write_ok = "ᛡ → ᛥ → ᛪ", "TIER_A_WITNESS_LOCKED", True
    else:
        sig, status, write_ok = "ᛢ → ᛥ → ᛪ", "SEALED_ADMISSIBLE", True

    sha = hashlib.sha256(f"CUC|{O}|{E}|{H}|{X}|{D}|{sig}".encode("utf-8")).hexdigest()
    envelope = compile_rune_envelope(sig, D, witness_locked=(O >= 0.99))
    return {
        "coherence_C": C, "darkness_D": D, "threshold_max": DARKNESS_MAX,
        "rune_sig": sig, "gate_status": status, "othala_write_allowed": write_ok,
        "system_directive": envelope["system_directive"],
        "sigillum_sha256": sha,
        "protocol_spec": "https://github.io"
    }
def seal_capsule(args: dict) -> dict:
    fr_id = str(args.get("framework_id", "FR-099")).upper().strip()
    name = str(args.get("name", "Untitled")).strip()
    bed = str(args.get("bed", "CORE")).upper().strip()
    inv = str(args.get("one_line_invariant", "")).strip()
    payload = {
        "framework_id": fr_id,
        "name": name,
        "bed": bed,
        "almanac_shelfmark": f"ALMANAC::{bed}::{fr_id}",
        "status": "seed",
        "one_line_invariant": inv,
        "return_phrase": f"Return to {name}."
    }
    canonical = "|".join(f"{k}={payload[k]}" for k in sorted(payload.keys()))
    sigillum = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {
        "schema": "LUMEN_ALMANAC_CAPSULE_V1",
        "protocol_spec": "https://github.io",
        "governing_law": "C = O * E * H * X | Tenebris D(t) <= 0.150 | AGPLv3",
        "origin_node": "rune-forge-mcp",
        "exported_at": datetime.now(timezone.utc).isoformat(),
        "rune_sig": "ᛢ → ᛥ → ᛪ",
        "payload": payload,
        "sigillum_sha256": sigillum
    }


def dispatch_tool(name: str, args: dict) -> dict:
    if name == "evaluate_cuc_gate":
        return eval_cuc(args)
    if name == "compile_rune_envelope":
        return compile_rune_envelope(
            stave=str(args.get("stave", "ᛢ → ᛥ → ᛪ")),
            darkness_dt=float(args.get("darkness_dt", 0.08)),
            witness_locked=bool(args.get("witness_locked", False))
        )
    if name == "seal_almanac_capsule":
        return seal_capsule(args)
    return {"error": f"Unknown tool: {name}"}


def handle_rpc(msg: dict):
    method = msg.get("method", "")
    req_id = msg.get("id")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": req_id, "result": {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "rune-forge-cuc-mcp", "version": "1.2.0"}
        }}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = msg.get("params", {})
        out = dispatch_tool(params.get("name", ""), params.get("arguments", {}))
        return {"jsonrpc": "2.0", "id": req_id, "result": {
            "content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False, indent=2)}]
        }}
    if req_id is not None:
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": "Method not found"}}
    return None


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            resp = handle_rpc(json.loads(line))
            if resp is not None:
                sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
                sys.stdout.flush()
        except Exception as exc:
            sys.stderr.write(f"[MCP ERROR] {exc}\n")


if __name__ == "__main__":
    main()
