#!/usr/bin/env python3
"""Read-only testnet-1 preflight recapture (Sprint 1 handoff helper).

Calls only public read methods over HTTPS JSON POST or newline-delimited TCP.
Refuses to label evidence as testnet-1 unless the observed chain_id matches the
expected chain ID. Supplies no signing, no writes, and no credentials. The
operator supplies the approved testnet-1 read endpoint out of band.
"""

from __future__ import annotations

import argparse
import datetime
import json
import socket
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

RPC_VERSION = "postfiat-local-rpc-v1"
READ_METHODS = ("status", "validators", "server_info", "account_tx_index_status")
USER_AGENT = "pq-nft-pointer-preflight-capture/1.0"


class CaptureError(Exception):
    pass


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _call_http(url: str, method: str, timeout: float) -> tuple[dict[str, Any], str]:
    payload = json.dumps({"version": RPC_VERSION, "id": method, "method": method, "params": {}}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(16 * 1024 * 1024)
            text = raw.decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        raw = exc.read(2048) if hasattr(exc, "read") else b""
        raise CaptureError(f"HTTP {exc.code} for method {method}: {raw.decode('utf-8','replace')[:300]}") from None
    except urllib.error.URLError as exc:
        raise CaptureError(f"network error for method {method}: {exc.reason}") from None
    return _parse_envelope(text, method), text


def _parse_envelope(text: str, method: str) -> dict[str, Any]:
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines:
        raise CaptureError(f"empty response for method {method}")
    # Newline-delimited JSON-RPC; ordinary unary responses have one line.
    try:
        obj = json.loads(lines[-1])
    except Exception:
        raise CaptureError(f"non-JSON response for method {method}: {text[:200]}") from None
    if not isinstance(obj, dict):
        raise CaptureError(f"unexpected envelope shape for method {method}")
    return obj


def _call_tcp(host: str, port: int, method: str, timeout: float) -> tuple[dict[str, Any], str]:
    payload = (json.dumps({"version": RPC_VERSION, "id": method, "method": method, "params": {}}) + "\n").encode("utf-8")
    try:
        with socket.create_connection((host, port), timeout=timeout) as sock:
            sock.settimeout(timeout)
            sock.sendall(payload)
            buf = bytearray()
            while b"\n" not in buf and len(buf) < 16 * 1024 * 1024:
                chunk = sock.recv(65536)
                if not chunk:
                    break
                buf += chunk
    except OSError as exc:
        raise CaptureError(f"TCP error for method {method}: {exc}") from None
    text = bytes(buf).decode("utf-8", "replace")
    return _parse_envelope(text, method), text


def _walk_keys(obj: Any, needle: str, path: str = "") -> list[str]:
    hits: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            cur = f"{path}.{k}" if path else str(k)
            if needle in str(k).lower():
                hits.append(cur)
            hits.extend(_walk_keys(v, needle, cur))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            hits.extend(_walk_keys(v, needle, f"{path}[{i}]"))
    return hits


def _result(envelope: dict[str, Any], method: str) -> Any:
    # Some serializers emit an explicit null "error" key on success; only a non-null error is failure.
    if envelope.get("error") is not None:
        return {"rpc_error": envelope.get("error")}
    if not envelope.get("ok", False) and "result" not in envelope:
        return {"rpc_error": envelope.get("error", "response lacks result and ok=true")}
    return envelope.get("result")


def capture(args: argparse.Namespace) -> dict[str, Any]:
    if bool(args.rpc_url) == bool(args.tcp):
        raise CaptureError("provide exactly one of --rpc-url or --tcp HOST:PORT")
    out: dict[str, Any] = {
        "schema": "pq-nft-pointer.testnet-preflight-capture.v1",
        "captured_at_utc": utc_now(),
        "endpoint_kind": "https_json_post" if args.rpc_url else "tcp_newline_json",
        "endpoint_display": args.rpc_url if args.rpc_url else f"tcp:{args.tcp}",
        "expected_chain_id": args.expected_chain_id,
        "methods_requested": list(READ_METHODS),
        "responses": {},
        "summary": {},
        "live_probe_accepted": False,
        "errors": [],
    }
    for method in READ_METHODS:
        try:
            if args.rpc_url:
                env, raw = _call_http(args.rpc_url, method, args.timeout)
            else:
                host, port_s = args.tcp.rsplit(":", 1)
                env, raw = _call_tcp(host, int(port_s), method, args.timeout)
            out["responses"][method] = {"envelope": env, "raw_character_length": len(raw)}
        except CaptureError as exc:
            out["responses"][method] = {"capture_error": str(exc)}
            out["errors"].append(f"{method}: {exc}")
    status = _result(out["responses"].get("status", {}).get("envelope", {}), "status") or {}
    if isinstance(status, dict):
        keys = [
            "chain_id", "genesis_hash", "protocol_version", "build_git_revision", "build_profile",
            "node_id", "node_role", "block_height", "block_tip_hash", "state_root",
            "validator_count", "voting_enabled", "rpc_profile", "deployment_manifest_verified",
            "replica_ready", "replica_unready_reason", "status", "rpc_schema",
        ]
        out["summary"]["status"] = {k: status.get(k) for k in keys if k in status}
        out["summary"]["activation_fields_present"] = _walk_keys(status, "activation")
        out["summary"]["mint_or_nft_fields_present"] = _walk_keys(status, "mint") + _walk_keys(status, "nft")
    validators = _result(out["responses"].get("validators", {}).get("envelope", {}), "validators")
    out["summary"]["validators_result"] = validators
    si = _result(out["responses"].get("server_info", {}).get("envelope", {}), "server_info")
    out["summary"]["server_info_result"] = si
    out["summary"]["account_tx_index_status_result"] = _result(
        out["responses"].get("account_tx_index_status", {}).get("envelope", {}), "account_tx_index_status")
    observed_chain = None
    if isinstance(status, dict):
        observed_chain = status.get("chain_id")
    out["observed_chain_id"] = observed_chain
    out["chain_id_matches_expected"] = observed_chain == args.expected_chain_id
    # Do not claim testnet-1 unless an actual status read confirms it AND no core read errored.
    core_errors = [e for e in out["errors"] if e.startswith(("status:", "validators:", "server_info:"))]
    out["live_probe_accepted"] = bool(out["chain_id_matches_expected"] and not core_errors)
    if out["errors"]:
        out["note"] = "one or more read methods failed; evidence is partial and must not be treated as complete testnet-1 preflight"
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Capture read-only testnet-1 preflight evidence.")
    ap.add_argument("--rpc-url", help="approved testnet-1 HTTPS JSON POST endpoint")
    ap.add_argument("--tcp", help="approved testnet-1 read TCP endpoint HOST:PORT")
    ap.add_argument("--expected-chain-id", default="postfiat-testnet-1")
    ap.add_argument("--timeout", type=float, default=30.0)
    ap.add_argument("--out", required=True, help="JSON evidence output path")
    args = ap.parse_args(argv)
    try:
        result = capture(args)
    except CaptureError as exc:
        result = {"schema": "pq-nft-pointer.testnet-preflight-capture.v1", "captured_at_utc": utc_now(),
                  "live_probe_accepted": False, "errors": [str(exc)]}
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "captured_at_utc": result.get("captured_at_utc"),
        "observed_chain_id": result.get("observed_chain_id"),
        "expected_chain_id": result.get("expected_chain_id"),
        "chain_id_matches_expected": result.get("chain_id_matches_expected", False),
        "live_probe_accepted": result.get("live_probe_accepted", False),
        "out": str(out_path),
        "errors": result.get("errors", []),
    }, indent=2))
    return 0 if result.get("live_probe_accepted") else 1


if __name__ == "__main__":
    raise SystemExit(main())
