# StoreNet Planned Test-Vector Annex — `docs/fixtures/store-net-v1/`

**Status:** **PLANNED PLACEHOLDER ONLY — not materialized in Sprint 1.** Revision 2026-12-27b assigns materialization to Sprint 2 (PD-09/PD-10 closed before implementation).  
**Profile/spec:** proposed working name `pf.store.manifest.v1` and `pq-store-net` storage-layer profile; exact hashing/tag/tree field specification is **OPEN PD-09** and not frozen here.  
**Owner:** jolly (jollydinger); Sprint 2 team-assigned `sprint2_reference_vector_role`; public repo handles goodalexander/dravlic allowed.  
**Public-safe:** no local paths/usernames, hostnames, emails, account IDs or keys; use repo-relative paths only.

## Planned corpus (Sprint 2 minimum)

- **≥32 StoreNet vectors** (≥10 valid, ≥22 negative), plus a mutation/fuzz harness across anchor+StoreNet profiles (≥10,000 deterministic cases; no panic, no accepted tamper).
- Planned categories:
  - **Manifest/tree:** canonical `pf.store.manifest.v1` round-trip; root/tile size/count/byte-length/algorithm tags; full-copy profile accepted; reserved erasure codec field rejected until implemented; unknown algorithm/profile tags reject.
  - **Domain separation:** SHA3-384 leaf tag includes index/length; internal node tag distinguishes branches; raw leaves only; no dag-pb/dag-cbor; ambiguous concatenation/second-preimage mutations reject; no SHA2-256 security root.
  - **Challenge derivation:** deterministic domain-separated value from certified ledger history + content root + epoch; stale/replayed/out-of-epoch challenges reject; no drand/BLS/KZG randomness.
  - **Proof verification:** accept only sampled tile bytes + valid Merkle paths to committed root; hash-only/path-only/wrong tile/wrong root/wrong length/truncated path reject.
  - **Receipts:** ML-DSA-65 provider-account signatures over canonical receipt; batched accumulator canonicalization; expired/unsupported algorithm/unknown fields reject.
  - **Compatibility locator alias:** raw 36-byte CIDv1 SHA-256 alias maps to same bytes while anchor SHA3-384 digest/length is authoritative; alias mismatch/alternate CID rejects; no IPFS daemon/gateway required.
  - **Boundary/DoS:** tile-size/count/length caps and manifest field bounds from PD-09; oversized/undersized/empty/malformed reject fail closed.
- **Planned materialized paths (S2):** `docs/fixtures/store-net-v1/vector-matrix.json`, `vector-matrix.md`, fixtures/, expected outputs; none exist yet except this placeholder.
- **Rule mapping:** every StoreNet vector must map to an explicit frozen profile rule/error code once PD-09 closes; existing anchor rule/error IDs in `docs/fixtures/nft-content-v1/` are not repurposed.
- **Not claimed:** no SHA3-384 tree/manifest spec, proof verdict, or vector pass is claimed by Sprint 1; Materialization/parity/fuzz evidence closes in Sprint 2.
