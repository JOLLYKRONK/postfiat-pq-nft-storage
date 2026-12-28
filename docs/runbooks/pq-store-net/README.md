# PQ StoreNet Runbooks — Planned Placeholder (Sprint 3)

**Status:** **PLANNED PLACEHOLDER ONLY — no StoreNet operational runbook is delivered in Sprint 1.** Revision 2026-12-27b assigns implementation/closure to Sprint 3 under PD-11/PD-12/PD-13/PD-15; S6/S8 finalize docs/runbooks.  
**Scope:** controlled-testnet planning only; no production/mainnet/real-value custody/external-audit claim. Owner alias: jolly (jollydinger); public repo handles goodalexander/dravlic allowed.

Planned runbook set (to be authored in Sprint 3, public-safe, repo-relative paths only):
- Validator-sidecar opt-in binding and host isolation (validator-signed single-use binding; separate provider account; user/cgroup/disk/port caps; no validator key access; expiry/revocation).
- PQ-PDP retention daemon/challenger operation: manifest/tree ingest, full-copy replication, certified-ledger-hash epoch challenges, tile-bytes+Merkle-path receipt verification, receipt accumulation, fail-closed handling.
- Native Escrow rental/surety rail: `EscrowCreate/Finish/Cancel` with SHA3-384 condition hash; short renewable prepaid term; proof-gated epoch/bundle installments; separate provider bond; bonded verifier/DAO/arbiter role; honest-exit refund; no consensus auto-slash.
- Provider admission/registry: control-domain attestation; two independent operator domains + creator archive where available or explicit independence-gap record; no counting multiple nodes of one operator as independent.
- Weekly Dynamic UNL storage-grade integration pack: new pinned prompt/manifest evidence section; deterministic storage inputs; historical-round reproduction under old pins; shadow-only guard; no consensus uptime/title authority.
- Retention/availability monitoring: renewal alerts 30/7 days, replication/repair, restore from archive, retrieval drills/credits, incident escalation, key handling (no credentials in repo/logs/evidence), rollback/exit.

Legacy two-provider IPFS tooling, provider runbook and old handoff were cut/removed from the active pack under revision 2026-12-27b; compatibility `ipfs://` CIDv1 locators remain resolver alias policy only. Frozen anchor profile remains `docs/specs/pq-nft-pointer-v1.md`; revision record `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md`.
