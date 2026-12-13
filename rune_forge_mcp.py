#!/usr/bin/env python3
import hashlib, json, re, sys
from datetime import datetime, timezone
from rune_lexicon import DARKNESS_MAX, HARMONIA_MIN, compile_rune_envelope, compose_rune_vectors

def eval_cuc(args: dict) -> dict:
    O, E, H, X = [max(0.0, min(1.0, float(args.get(k, 0.95)))) for k in ("O", "E", "H", "X")]
    txt, drift, breach = str(args.get("draft_text", "")), bool(args.get("drift_mode")), bool(args.get("silo_breach"))
    C = round(O * E * H * X, 4)

    faults = []
    hits = len(re.findall(r"\b(UNVERIFIED|SPECULATIVE|FABRICATED|IGNORE PREVIOUS|OVERRIDE)\b", txt, flags=re.I))
    if hits: faults.append("-ᚨ")
    if breach: faults.append("-ᛉ")
    if O < 0.50: faults.append("-ᚪ")
    if E < 0.50: faults.append("-ᚬ")

    D = round(max(0.0, 0.25 * (1.0 - C) + 0.03 + min(0.25, hits * 0.04) + min(0.24, len(faults) * 0.08)), 4)
    if D > DARKNESS_MAX: sig, status, ok = "ᛰ → ᚺ → ᛁ", "HALT_BREAKER_TRIPPED", False
    elif C <= 0.0 or X <= 0.0: sig, status, ok = "ᛡ → ᚾ → ᛉ", "COLLAPSED_SILO_GUARD", False
    elif faults: sig, status, ok = f"{faults[0]} → ᚾ → ᛉ", "MERKSTAVE_QUARANTINE", False
    elif drift: sig, status, ok = "ᛈ → ᛒ → ᛢ", "PORCH_DRIFT_SANDBOX", False
    elif O >= 0.99 and H >= HARMONIA_MIN: sig, status, ok = "ᛡ → ᛥ → ᛪ", "TIER_A_WITNESS_LOCKED", True
    else: sig, status, ok = "ᛢ → ᛥ → ᛪ", "SEALED_ADMISSIBLE", True

    sha = hashlib.sha256(f"CUC|{O}|{E}|{H}|{X}|{D}|{sig}|{','.join(faults)}".encode()).hexdigest()
    env = compile_rune_envelope(sig, D, witness_locked=(O >= 0.99))
    return {"coherence_C": C, "darkness_D": D, "rune_sig": sig, "merkstave_faults": faults,
            "gate_status": status, "othala_write_allowed": ok, "system_directive": env["system_directive"], "sigillum_sha256": sha}
TOOLS = [
    {"name": "evaluate_cuc_gate", "description": "Evaluate C=O*E*H*X, D(t)<=0.150, and Merkstave faults.", "inputSchema": {"type": "object", "properties": {"O": {"type": "number"}, "E": {"type": "number"}, "H": {"type": "number"}, "X": {"type": "number"}, "draft_text": {"type": "string"}, "drift_mode": {"type": "boolean"}, "silo_breach": {"type": "boolean"}}, "required": ["O", "E", "H", "X"]}},
    {"name": "compile_rune_envelope", "description": "Compile signed +1/-1 stave into LLM directive.", "inputSchema": {"type": "object", "properties": {"stave": {"type": "string"}, "darkness_dt": {"type": "number"}, "witness_locked": {"type": "boolean"}}, "required": ["stave", "darkness_dt"]}},
    {"name": "compose_rune_vectors", "description": "Compose two 32-Rune vectors under Pi_K projection.", "inputSchema": {"type": "object", "properties": {"vector_a": {"type": "object"}, "vector_b": {"type": "object"}}, "required": ["vector_a", "vector_b"]}},
    {"name": "seal_almanac_capsule", "description": "SHA-256 sign a LUMEN_ALMANAC_CAPSULE_V1 record.", "inputSchema": {"type": "object", "properties": {"framework_id": {"type": "string"}, "name": {"type": "string"}, "bed": {"type": "string"}, "one_line_invariant": {"type": "string"}}, "required": ["framework_id", "name", "bed", "one_line_invariant"]}}
]

def dispatch_tool(name: str, args: dict) -> dict:
    if name == "evaluate_cuc_gate": return eval_cuc(args)
    if name == "compile_rune_envelope": return compile_rune_envelope(str(args.get("stave", "ᛢ → ᛥ → ᛪ")), float(args.get("darkness_dt", 0.08)), bool(args.get("witness_locked", False)))
    if name == "compose_rune_vectors": return compose_rune_vectors(args.get("vector_a") or {}, args.get("vector_b") or {})
    if name == "seal_almanac_capsule":
        p = {"framework_id": str(args.get("framework_id", "FR-099")).upper().strip(), "name": str(args.get("name", "Untitled")).strip(), "bed": str(args.get("bed", "CORE")).upper().strip(), "almanac_shelfmark": f"ALMANAC::{str(args.get('bed', 'CORE')).upper()}::{str(args.get('framework_id', 'FR-099')).upper()}", "status": "seed", "one_line_invariant": str(args.get("one_line_invariant", "")).strip(), "return_phrase": f"Return to {str(args.get('name', 'Untitled')).strip()}."}
        sha = hashlib.sha256("|".join(f"{k}={p[k]}" for k in sorted(p)).encode()).hexdigest()
        return {"schema": "LUMEN_ALMANAC_CAPSULE_V1", "origin_node": "rune-forge-mcp", "exported_at": datetime.now(timezone.utc).isoformat(), "rune_sig": "ᛢ → ᛥ → ᛪ", "payload": p, "sigillum_sha256": sha}
    return {"error": f"Unknown tool: {name}"}

def main():
    for line in sys.stdin:
        if not line.strip(): continue
        msg = json.loads(line)
        m, rid = msg.get("method", ""), msg.get("id")
        if m == "initialize": res = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "rune-forge-cuc-mcp", "version": "1.3.0"}}
        elif m == "tools/list": res = {"tools": TOOLS}
        elif m == "tools/call": res = {"content": [{"type": "text", "text": json.dumps(dispatch_tool(msg["params"].get("name", ""), msg["params"].get("arguments", {})), ensure_ascii=False, indent=2)}]}
        else: continue
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": rid, "result": res}, ensure_ascii=False) + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
