# Handoff — PQ Pointer Sprint 1 to Sprint 2+ under Revision 2026-12-27b (Post Fiat team agent instructions)

**Date:** 2026-12-27 UTC (revision 2026-12-27b)  
**From:** OpenCode agent, Sprint 1 revision maintainer under jolly direction  
**To:** Post Fiat team agent at Sprint 2 kickoff / full-build handoff, with immediate attention for PD-09–PD-15 and the pending testnet-1 preflight  
**Scope:** controlled-testnet planning evidence only; no production/mainnet/real-value custody/external audit. All paths are pack-relative; no local usernames/absolute paths, hostnames, emails, account IDs or keys are recorded. Owner is jolly (jollydinger); public repo handles goodalexander/dravlic are retained where relevant.

## BLUF

Sprint 1 anchor/profile decisions remain **complete and frozen**: Option A PQ Pointer selected; PD-01–PD-08 approved at decision level; `pf.nft.pointer.v1` v1.0 frozen. Plan revision **2026-12-27b** amends the **storage layer** beneath that anchor to **PQ StoreNet** (working name; agreed 1+4+2 package) and expands S2–S8. The frozen anchor profile, rule IDs, static digest/locator rules, and PD-01–PD-08 in substance are unchanged.

**Legacy cleanup completed:** the original two-provider IPFS provider probe/tooling, related provider statuses/runbook/selftest/smoke fixture, and the original Sprint 1 handoff were **cut and removed from the active pack**. They were never run and are **not a StoreNet admission gate**. StoreNet operator admission now closes in Sprint 3 under PD-11/PD-15 (opt-in validator-sidecar binding/isolation, separate provider account, bonded operator registry, independence). Compatibility `ipfs://` CIDv1 raw SHA-256 remains a resolver locator alias policy only; no IPFS daemon/gateway/probe is required on the critical path.

One Sprint 1 carry-forward gate remains **PARTIAL/PENDING (not falsely passed):** **Testnet-1 live preflight** pending approved read endpoint. Repository/handoff recapture, findings 01–02 and named public repo-role fix owners (goodalexander) are recorded; stale public devnet-2 is rejected. jolly/testnet developer supplies the approved endpoint for live chain/genesis/binary/validator/activation/minting capture. Findings 01–02 remain a Sprint 7 gate; UNL expansion is jolly-stated roadmap, not observed live.

PD-09–PD-15 are **OPEN** and tracked in `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md`; none may be claimed closed until their S2/S3/S4 gates.

## 1. Current state summary

| Item | Status at revision 2026-12-27b | Where recorded |
| --- | --- | --- |
| Option A anchor (PQ Pointer, immutable NFT v1 profile) selection | **Approved/Frozen by jolly**; storage-layer amendment recorded separately | `docs/evidence/pq-nft-pointer/decision-record-2026-12-28.md`; revision record |
| Options B/C + exclusions | **Rejected/closed** for current plan; Option C stays parked under validity condition | `docs/evidence/pq-nft-pointer/rejection-record-options-b-c.md` |
| PD-01–PD-08 recommended defaults | **Closed/frozen** at decision level; PD-04 operative criterion superseded for StoreNet by PD-11/PD-15; historical text retained | `docs/evidence/pq-nft-pointer/prototype-decision-log-2026-12-28.md` |
| PD-09–PD-15 | **OPEN**; defaults/targets in revision record; close S2–S4 | `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md` §3 |
| Profile spec `pf.nft.pointer.v1` v1.0 | **FROZEN**; 39 rules A/E/B/V, stable codes; rule text/locator semantics unchanged; owner attribution jolly | `docs/specs/pq-nft-pointer-v1.md` |
| PQ StoreNet storage-layer direction | **Recorded/approved by jolly:** hash-only PDP retention, native-escrow rental/surety, operator retrieval/prepaid credits, opt-in validator sidecars, weekly Dynamic UNL storage-grade piggyback; no consensus op | Revision record; plan revision 2026-12-27b §1.4/§2.7 |
| Threat model | v0.1 retained as anchor baseline + **v0.2 revision addendum** (T35–T47) | `docs/evidence/pq-nft-pointer/threat-model-v0.1.md`; `threat-model-v0.2.md` |
| Anchor vector matrix | **PLANNED** 82 vectors (14 valid + 68 negative) + 13 scenarios + ≥10,000 fuzz; unchanged; S2 materializes | `docs/fixtures/nft-content-v1/vector-matrix.json` / `.md` |
| StoreNet vector matrix | **PLANNED placeholder only**; PD-09 open; S2 adds ≥32 vectors (≥10 valid + ≥22 negative) + fuzz | `docs/fixtures/store-net-v1/README.md` |
| Testnet preflight recapture | **PARTIAL**; live chain/genesis/binary/validators/activation/minting pending approved endpoint; findings 01–02 block live minting | `docs/evidence/pq-nft-pointer/testnet-preflight-recapture-2026-12-28.md` |
| Preflight-capture offline selftest | **2/2 tests passed** read-only loopback mock | `docs/evidence/pq-nft-pointer/testnet-preflight-capture-selftest.json` |
| Legacy IPFS provider tooling/handoff | **CUT/REMOVED from active pack; never run; never passed; not a StoreNet admission gate** | revision record; not retained |
| StoreNet admission/PDP/escrow/UNL grade implementation | **PENDING S2–S4 (PD-09–PD-15)**; no live proof/escrow/grade evidence claimed | Revision record; plan revision 2026-12-27b §4.3 S2–S4 |
| README / acceptance checklist / manifest | Updated to revision 2026-12-27b with refreshed hashes | `README.md`; `sprint-1-acceptance-checklist.md`; `manifest.json` |

**Artifact roots (pack-relative / repo-relative targets):**
- `docs/specs/pq-nft-pointer-v1.md` (frozen anchor profile)
- `docs/fixtures/nft-content-v1/` (anchor vectors planned; S2 materializes)
- `docs/fixtures/store-net-v1/` (revision planned StoreNet vectors; S2 materializes; PD-09/10)
- `docs/evidence/pq-nft-pointer/` (Sprint 1 evidence incl revision record, threat model v0.1/v0.2, preflight-selftest, manifest)
- `docs/runbooks/pq-store-net/` (revision runbook placeholder; S3 closes PD-11/13/15)
- `tools/pq-nft-pointer/` (read-only testnet preflight capture + 2 offline tests; legacy provider probe/tooling removed)

**Evidence cut/context:** upstream `postfiatorg/postfiatl1v2` commit `81ce9a9fa9952f2d2982a76c1c32ec8e435fbb35` (23 Dec 2026); public main recapture `f29b578f3396dd9ac11ddfd38caa1d90c1f43de1`; branch `docs/handoff-20261228-final` `c9e35a76e71a421750f52c66ef1ecea446e68f43`. The source checkout was read-only and untouched. This pack is an evidence artifact, not an upstream repo push.

## 2. Hard constraints and owner direction

- **Owner/public identity:** jolly (jollydinger; anonymous public identity). Public repo handles goodalexander/dravlic are acceptable and retained where relevant. Do not add local paths/usernames, hostnames/IPs, emails, account IDs, keys or private personal details.
- **Preserve frozen Sprint 1 anchor decisions:** do not reopen Option A anchor/profile or frozen PD-01–PD-08 defaults without jolly change-control approval. Profile rule/error changes require owner sign-off and version bump if incompatible. Storage-layer plan direction 2026-12-27b is approved by jolly; open PD-09–PD-15 gates remain.
- **Storage layer is off-chain only:** PQ StoreNet is hash-only PDP retention market + native-escrow rental/surety + operator retrieval/prepaid credits + opt-in validator sidecars + weekly Dynamic UNL storage-grade evidence. No new consensus payload/vault/lease operation; Option C stays parked unless consensus-enforced retention becomes a hard requirement.
- **No claim of production/mainnet/real-value custody/external audit; no protocol permanence/consensus-enforced slash/automatic availability guarantee.**
- **Compatibility locator:** frozen v1 `ipfs://` CIDv1 raw SHA-256 strings remain compatibility aliases only; StoreNet resolves/indexes raw CID and verifies anchor SHA3-384 digest; no IPFS daemon/gateway required on critical path; native locator v2 deferred.
- **Sidecar safety:** opt-in validator sidecar binds with validator-key-signed single-use binding; separate provider account signs receipts/bond; isolated OS user/cgroup/disk/port/caps; no validator signing-key access; sidecar crash cannot stop validators; storage grade separate from `postfiat-validator-uptime-v1` and consensus title/eligibility semantics.
- **Independence:** current six Foundation-run testnet-1 validators are bootstrap fleet; multiple nodes/sidecars of one operator never count as independent replicas. Require creator archive plus a second independent operator/control domain where available; record explicit independence gap rather than inventing one. UNL expansion is jolly-stated roadmap, not observed live.
- **Payments/surety:** native `EscrowCreate`/`Finish`/`Cancel` with SHA3-384 condition hash (96 hex; ≤128-B condition/fulfillment) and block-height deadlines; short renewable prepaid term; proof-gated epoch/bundle installment release; separate provider bond with bonded verifier/DAO/arbiter forfeiture; no consensus auto-slash.
- **Weekly UNL grade piggyback:** new pinned prompt/manifest version and storage-service evidence section for the existing reproducible weekly Dynamic UNL rounds; deterministic storage inputs; old rounds stay under old pins; shadow-only initially; exact dimension weight/cutoff/thresholds governed by PD-12; no consensus uptime metric/ownership change.
- **Never commit API tokens/secrets**, include auth headers/env values in evidence/logs/chat; no signing keys enter storage service/availability controller; provider credentials live only in approved secret store/env.
- **No legacy burn-first execution** in launch scope; pin-only provenance only; default command refuses active/unknown gate/missing approved protocol admission. No real legacy burn in exercises.
- **No false verification:** existing v1 tokens with legacy markers are `legacy-limited` read-only, never rewritten/promoted; resolver fails closed on missing/tampered bytes; ownership only from approved validator RPC + confirmed receipts, never provider JSON or storage grade.
- **No live chain writes** from Sprint 1 tooling. `testnet_preflight_capture.py` is read-only. Live minting remains blocked pending findings 01–02.

## 3. Action A — Close PD-09/PD-10 and build Sprint 2 anchor + StoreNet verifier/vectors

**Trigger:** Sprint 2 kickoff; PD-09/PD-10 close before implementation.

**Steps for team agent:**
1. Preserve frozen anchor library plan: `crates/nft_content` / package `postfiat-nft-content` and Python `python/postfiat_rpc/nft_content.py`; obey rule IDs/stable codes/profile §4–§7; materialize anchor corpus 82 vectors + scenarios + fuzz ≥10,000 in `docs/fixtures/nft-content-v1/`; byte parity Rust/Python; boundary tests 1,048,576/1,048,577 etc.
2. Close **PD-09** (StoreNet manifest/tree/challenge-proof profile, working name `pf.store.manifest.v1`): SHA3-384 domain-separated raw tile leaves/internal nodes; 48-B root; tile size/count/byte-length/algorithm tags/policy; full-copy first; erasure-codec field reserved; no dag-pb/dag-cbor/SHA2-256 root; unknown algorithm tags reject.
3. Close **PD-10** (compatibility locator): keep frozen v1 `ipfs://` CIDv1 raw SHA-256 as locator alias; StoreNet indexes raw CID and verifies anchor SHA3-384; no IPFS daemon/gateway critical path; native `pftstore://` v2 deferred; existing v1 anchors unchanged.
4. Add working StoreNet crate `crates/store_content` / package working name `postfiat-store-content` and Python parity module for manifest/tree/challenge derivation/proof verification/tile receipts/compatibility alias. Materialize **≥32 StoreNet vectors (≥10 valid, ≥22 negative)** + mutation/fuzz ≥10,000 across both profiles under `docs/fixtures/store-net-v1/`; assign `sprint2_reference_vector_role`; planned placeholder currently there only.
5. Challenge derivation: domain-separated from certified ledger history value at future epoch boundary + content root + epoch; provider response must include sampled **tile bytes** + Merkle paths; hash-only/path-only/wrong tile/root/replay reject; ML-DSA-65 provider receipt under separate provider account; algorithm tags versioned.
6. Preserve rule IDs/stable error codes/PD-01–03 anchor outputs exactly; byte-identical Rust/Python outputs; S6 security later reviews assumptions; no production/audit claim.

**Acceptance:** anchor parity + 100% planned vector pass + fuzz clean; StoreNet manifest/tree/proof positive/negative/fuzz pass; second-preimage/ambiguity rejection; unknown algorithm tags reject; no StoreNet spec/vector closure claimed until PD-09/PD-10 closed.

## 4. Action B — StoreNet provider admission, PDP/escrow retention and weekly UNL evidence integration (Sprint 3)

**Trigger:** Sprint 2 manifest/PDP verifier API freeze; close PD-11/PD-12/PD-13/PD-15; funded test accounts for escrow; weekly UNL integration owner/team access.

**Deliverables the team builds:**
1. **PD-11 sidecar binding/isolation:** validator-key-signed single-use provider binding (chain_id/genesis/validator_id/provider account/node/nonce/expiry); separate provider account signs receipts/bond; isolated OS user/cgroup/disk/port and resource caps; no validator key access; sidecar crash/disk-full/bandwidth cap does not stop consensus; provider registry/admission.
2. **PD-15 operators/independence:** permissioned opt-in validator sidecars bootstrap + creator archive; external operator/UNL admission later as jolly-stated roadmap; control-domain attestation; two-independent-domain+archive test where available or explicit independence-gap record; no claim multiple nodes of one fleet are independent.
3. **PD-13 escrow rental/surety rail:** native `EscrowCreate`/`EscrowFinish`/`EscrowCancel` source layout at `81ce9a9` uses domain SHA3-384 `postfiat.escrow_condition_hash.v1` (96 hex; condition/fulfillment ≤128 B; block-height deadlines); short renewable prepaid term; proof-gated epoch/bundle installment release with verifier-held secret; separate provider bond and bonded arbiter/DAO forfeiture; honest-exit refund; no protocol auto-slash.
4. **PD-12 weekly Dynamic UNL storage-grade integration:** team implements new pinned prompt/manifest evidence section into existing reproducible weekly off-chain Dynamic UNL grading pipeline; deterministic storage proof/uptime inputs; 2-of-3/owner replay discipline where pipeline requires; historical rounds reproduce under old pins; shadow-only initially; grade gates StoreNet eligibility/consequences only; separate from consensus `postfiat-validator-uptime-v1` and title/ownership; exact weight/cutoff/threshold governed decision.
5. **StoreNet retention daemon/challenger + archive:** ingest/verify/replicate/challenge/retrieve/status APIs; compatibility raw-CID alias index; certified-ledger-hash epoch/bundle challenges; tile-byte+path verifier; batched ML-DSA-65 provider receipts; creator archive; renewal alerts 30/7 days; backup/restore; staging fault injection; provider contract/SLA/policy template (no credentials).
6. **Legacy provider probe/tooling removed:** do not reintroduce retired two-provider IPFS tooling/handoff; compatibility alias remains resolver policy only; do not claim removed probe as StoreNet admission.

**Acceptance:** two-independent-operator/domain replication test or explicit gap; sidecar crash does not interrupt validator; secret isolation; missing/hash-only/wrong-tile/stale proof refuses escrow release; wrong fulfillment/cancel/expiry tested; honest exit refunds bond; weekly UNL prompt diff/evidence schema/manifest pin; old-round replay byte-identical; storage grade shadow-only and reproducible; no consensus slash/permanence claim.

## 5. Action C — Complete testnet-1 live preflight (pending approved endpoint; unchanged)

Use the existing read-only tooling and instructions in `docs/evidence/pq-nft-pointer/testnet-preflight-recapture-2026-12-28.md` with these revisions:

- Do not use public `https://rpc.testnet.postfiat.org/l1v2/rpc`; it was probed 2026-12-28 and confirmed stale `postfiat-wan-devnet-2` (build 9f04bf2a, height 2259, replica_ready false); see `stale-devnet2-probe-2026-12-28.json`. It is not testnet-1.
- jolly/testnet developer supplies approved testnet-1 read endpoint/read-only credential via approved secret runner; never record credential in evidence.
- Run `python3 tools/pq-nft-pointer/testnet_preflight_capture.py --rpc-url "$APPROVED_TESTNET1_RPC_URL" --expected-chain-id postfiat-testnet-1 --out docs/evidence/pq-nft-pointer/testnet1-live-capture-<YYYYMMDD>.json` (or `--tcp` variant); only `status`, `validators`, `server_info`, `account_tx_index_status` reads; fail closed on chain mismatch.
- Complete pending fields: full 96-hex genesis, protocol/release/source commit, binary SHA-256/release manifest provenance, all six validator IDs/keys/quorum/height/tip/state root, account-history index readiness, governed activation heights for `nft_scaling_v1`/`asset_gate_v1`/`fastpay_fee_v1`/root profile, live Task Node minting status and findings 01–02 deployment/gate status.
- Update acceptance checklist/handoff/manifest with dated addendum; preserve 21 Dec baseline and old evidence. S7 cannot start until findings 01–02 clear/live minting unblocked and fresh preflight passes on approved chain/genesis/release.

## 6. Carry-forward Sprints 2–8 (revised plan 2026-12-27b)

| Sprint | Direct handoff from Sprint 1 revision |
| --- | --- |
| S2 (32 PD) | Preserve anchor `crates/nft_content`/Python parity and 82 planned anchor vectors; close PD-09/PD-10; add StoreNet `crates/store_content`/Python manifest/tree/challenge verifier and ≥32 vectors+fuzz under `docs/fixtures/store-net-v1/`; no production claim. Sprint 2 PD includes anchor + StoreNet parity/100% vector/fuzz. |
| S3 (46 PD) | PQ StoreNet sidecar/binding/isolation, PDP challenger, native-escrow rental/surety rail, creator archive, provider admission and weekly Dynamic UNL storage-grade evidence pack; close PD-11/PD-12/PD-13/PD-15; supersede PD-04 operative gate; no IPFS critical path; no consensus op. |
| S4 (30 PD) | StoreNet replicate/fetch without IPFS, compatibility CID alias resolver, sidecar binding/registration CLI, creator prepaid retrieval credits/content-range serving, separate storage-grade evidence; close PD-14; separate evidence vocabulary; keep private projection. |
| S5 (22 PD) | Legacy pin-only provenance only; burn-first refuses active/unknown gate/missing approval; classify legacy v1 `legacy-limited`; add StoreNet compatibility CID alias inventory/resolver; reconcile 194 devnet-2 mints/1 pending claim/200 live legacy/195 owed; jolly signs gate record; no anchor rewrite. |
| S6 (27 PD) | Finalize threat model v0.2→final; abuse/fuzz/dependency/supply-chain/secret scans; external review; sidecar isolation/key boundary; PDP/challenge-grinding; escrow secret/arbiter; retrieval-credit; weekly-UNL grade pin/shadow-only boundary; zero open Critical/High; flag crypto drift; no production audit claim. |
| S7 (35 PD) | Prerequisite findings 01–02 cleared/live minting unblocked + fresh testnet-1 preflight; ≥3 complete lifecycles/mints/transfers/burn where flags permit ≥5 mints; sidecar binding/crash-does-not-stop-validator; valid/invalid PDP proof; escrow release/refusal; independent-operator failure/retrieval; no-IPFS alias fetch; storage-grade shadow; rollback and migration dry-runs; raw evidence hashes. No UNL live claim. |
| S8 (22 PD) | Final profile/StoreNet/sidecar/escrow/retrieval-credit/alias/weekly-UNL-grade guides/runbooks/SLA/evidence pack/signed go/no-go; fresh-operator walkthrough; residual-risk register; controlled-testnet scope only; public/mainnet requirements explicit open. |

**Integration path guidance:** When incorporated into upstream, map `docs/...` to matching repo paths without overwriting `docs/status/*` snapshots; add dated evidence/docs. Keep `tools/pq-nft-pointer/` preflight-capture tool at matching path; new StoreNet code/runbooks materialize at planned S2/S3 paths. Never commit secrets; run secret scans; do not push upstream without jolly/team branch policy.

## 7. Artifact index (updated/revision)

- Top-level summary: `README.md`
- Frozen anchor profile: `docs/specs/pq-nft-pointer-v1.md`
- Decisions/revision: `docs/evidence/pq-nft-pointer/decision-record-2026-12-28.md`, `rejection-record-options-b-c.md`, `prototype-decision-log-2026-12-28.md`, `revision-record-2026-12-27b.md`
- Threat model: `docs/evidence/pq-nft-pointer/threat-model-v0.1.md`, `threat-model-v0.2.md`
- Anchor matrix: `docs/fixtures/nft-content-v1/vector-matrix.json`, `vector-matrix.md`
- StoreNet planned matrix placeholder: `docs/fixtures/store-net-v1/README.md`
- Preflight/blockers: `docs/evidence/pq-nft-pointer/testnet-preflight-recapture-2026-12-28.md`, `stale-devnet2-probe-2026-12-28.json`, `testnet-preflight-capture-selftest.json`
- StoreNet runbook placeholder: `docs/runbooks/pq-store-net/README.md`
- Acceptance/manifest: `docs/evidence/pq-nft-pointer/sprint-1-acceptance-checklist.md`, `manifest.json` (hashes refreshed at revision close)
- Preflight-capture tooling: `tools/pq-nft-pointer/testnet_preflight_capture.py`, `tests/test_testnet_preflight_capture.py`
- This revision handoff: `docs/handoffs/2026-12-27___pq-nft-pointer__sprint-1-to-s2-revision-handoff.md`
- Legacy provider tooling/runbook/status/selftest/smoke fixture and old Sprint 1 handoff **removed from active pack**.

## 8. Handoff acceptance checklist for the team agent

- [ ] Acknowledge frozen anchor profile/PD-01–08 preserved; owner alias jolly; public repo handles goodalexander/dravlic allowed; route change-control to jolly.
- [ ] Close PD-09/PD-10 before S2 implementation; preserve anchor vector IDs/rules; materialize StoreNet vectors under `docs/fixtures/store-net-v1/`.
- [ ] Close PD-11/PD-12/PD-13/PD-15 before S3 StoreNet sidecar/PDP/escrow/UNL-grade implementation; no IPFS critical path; creator archive; two independent operator domains+archive or explicit gap.
- [ ] Close PD-14 before S4 retrieval credits/fetch UX; keep storage grade separate from consensus uptime/title.
- [ ] Obtain approved testnet-1 endpoint, run preflight capture; update pending fields; preserve stale devnet-2 rejection.
- [ ] Confirm findings 01–02 deployment and Task Node minting gate for S7; do not enable live minting in S1/S2 tooling.
- [ ] Do not reintroduce removed legacy two-provider IPFS probe/tooling/old handoff; never commit secrets.
- [ ] Update acceptance checklist/manifest with new evidence; use public-safe conventions (jolly/jollydinger; handles goodalexander/dravlic allowed; no local paths/usernames/hostnames/emails/keys).

No claim in this handoff is a production/mainnet/external-audit/consensus-lease/permanence claim. Sprint 1 anchor deliverables remain frozen; revision opens the StoreNet storage-layer work and preserves all honest pending/no-go gates.
