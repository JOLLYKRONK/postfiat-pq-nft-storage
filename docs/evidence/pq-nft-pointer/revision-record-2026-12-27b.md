# Sprint 1 Revision Record — PQ StoreNet Storage-Layer Amendment (Revision 2026-12-27b)

**Date:** 2026-12-27 UTC (revision 2026-12-27b)  
**Status:** **RECORDED / DIRECTION APPROVED** at jolly direction level; detailed decisions PD-09–PD-15 remain **OPEN** until their close-before dates.  
**Owner:** jolly (jollydinger; anonymous public identity; typed direction recorded in the revision planning exchange).  
**Scope:** controlled-testnet planning only; no production/mainnet/real-value custody/external-audit claim.

## 0. Purpose

The Sprint 1 pack was completed against the original plan revision. Plan revision **2026-12-27b** keeps the Sprint 1 anchor/profile decision frozen but replaces the storage-layer implementation and expands S2–S8 scope. This record is the Sprint 1 addendum that:

- preserves the frozen Option A PQ Pointer anchor/profile (`pf.nft.pointer.v1` v1.0) and PD-01–PD-08 unchanged in substance;
- records the revised **PQ StoreNet** storage-layer direction and PD-09–PD-15 openings;
- cuts the original two-provider IPFS probe/tooling and old handoff from the active pack (never run; no longer retained);
- supersedes PD-04's operative pre-mint acknowledgment criterion with StoreNet decisions PD-11/PD-15;
- updates the Sprint 1 acceptance/exit-gate status without claiming later-sprint implementation passed; and
- applies public-safe naming: owner as jolly/jollydinger, public repo handles goodalexander/dravlic retained, local paths/usernames/timezone notation removed.

## 1. Revised direction recorded

- **Anchor unchanged:** Option A PQ Pointer anchor, immutable native NFT v1 fields, 48-byte SHA3-384 `metadata_hash`, frozen v1 canonical `ipfs://` CIDv1 raw SHA-256 locator treated as **compatibility locator alias only**, no consensus storage op, no mutable metadata, no anchor rewrite.
- **Storage layer revised:** **PQ StoreNet** (working name), the agreed 1+4+2 package:
  1. off-chain hash-only PQ-PDP retention market (SHA3-384 domain-separated tile tree/manifest, certified-ledger-hash-derived challenge, sampled tile bytes + Merkle path proofs, bonded provider operators, full-copy replicas first, codec field reserved for later erasure coding);
  2. native-escrow rental/surety rail (`EscrowCreate`/`EscrowFinish`/`EscrowCancel`, SHA3-384 condition hash, short renewable prepaid term, proof-gated epoch/bundle installments, separate provider bond with bonded verifier/DAO forfeiture, no consensus auto-slash);
  3. operator retrieval with creator prepaid credits, sampled retrieval drills, open consumer bounty mesh deferred.
- **Operators:** opt-in validator-sidecar operators are the initial permissioned provider set; validator ML-DSA-65 key signs only a single-use provider binding; separate provider account key signs receipts/bond; isolated host/resources; validator consensus unaffected when the sidecar fails; multiple sidecars of one operator never count as independent replicas. Current six Foundation-run testnet-1 validators are bootstrap; Dynamic UNL expansion is recorded only as jolly-stated roadmap, not observed live.
- **Weekly grading piggyback:** storage-service performance becomes a new pinned evidence section/prompt revision in the existing reproducible weekly off-chain Dynamic UNL grading rounds; historical rounds remain under old prompt/manifest pins; storage grade is separate from consensus `postfiat-validator-uptime-v1` and shadow-only initially; exact weight/cutoff eligibility is governed decision PD-12. This is off-chain governance evidence, not this L1 consensus.
- **Not selected:** consensus-native lease/Option C (parked under validity condition), Option B/history inscription, erasure `k-of-n` now, open consumer retrieval bounty now, perpetual endowment/storage yields, Arweave/Filecoin/DA/KZG/pairing/BLS/drand/Orchard/Halo2.
- **Explicit non-claim:** no protocol guarantee of retention/delivery, no consensus-enforced slash, no production/mainnet readiness, no live UNL claim, no audit claim.

## 2. Sprint 1 artifact disposition after revision

| Artifact / item | Revised disposition | Impact on frozen Sprint 1 PQ Pointer prototype |
| --- | --- | --- |
| `docs/specs/pq-nft-pointer-v1.md` | Keep frozen anchor/profile rules; owner attribution updated to jolly | Rule catalog, error codes, SHA3-384/CID/locator semantics, validation outputs unchanged |
| Decision record + rejection record | Keep anchor decision; revision note added | Option A anchor selected; B/C rejections unchanged; storage-layer narrative amended |
| PD-01–PD-08 prototype decision log | Keep closed/frozen; revision note added | PD-01–03/05–08 unchanged; PD-04 operative criterion superseded by PD-11/PD-15; historical PD-04 text preserved |
| `docs/fixtures/nft-content-v1/` anchor matrix | Keep 82-vector plan and rule/error identifiers | Anchor vectors unchanged; S2 StoreNet annex moved to `docs/fixtures/store-net-v1/` as a planned placeholder (PD-09 open) |
| Threat model v0.1 | Retained as anchor baseline; revision banner added | Anchor T01–T34 retained; storage-provider/IPFS wording superseded by new v0.2 revision addendum |
| `docs/evidence/pq-nft-pointer/threat-model-v0.2.md` | New revision addendum (T35–T47) | Adds StoreNet/sidecar/escrow/grade/retrieval/alias threats without altering anchor prototype |
| Provider profile plumbing + two-provider raw-CIDv1 live probe + old handoff/provider runbook/tooling/selftest/smoke fixture | **CUT/REMOVED from active pack** under revision cleanup; never run; not retained; not a StoreNet/Sprint-1 exit gate | Prototype unchanged; StoreNet admission moves to Sprint 3 PD-11/PD-15; optional IPFS fallback is resolver alias policy only |
| PD-04 pre-mint acknowledgment criterion | Superseded for new storage layer by PD-11/PD-15; frozen Sprint-1 text retained historically | Anchor/profile unaffected; pre-mint gate now StoreNet independent operator-domain retention + archive with explicit gap record when only Foundation fleet available |
| Testnet preflight recapture | Keep; public naming applied (jolly; named repo roles goodalexander); pending approved endpoint unchanged | Prototype unaffected; S7 minting gate/findings 01–02 unchanged |
| Handoff | Revision handoff only; original Sprint 1 handoff removed from active pack | Frozen Sprint-1 decisions preserved; S2–S8 guidance in revised handoff/plan |
| README / acceptance checklist / manifest / threat models | Updated to revision 2026-12-27b; legacy provider references removed | Original Sprint 1 acceptance for anchor/profile preserved; two-provider IPFS gate removed/not claimed as StoreNet gate |

## 3. New carry-forward decisions opened (PD-09–PD-15; not closed in Sprint 1)

| ID | Open decision | Recommended default | Close before | Evidence to close |
|---|---|---|---|---|
| PD-09 | StoreNet content tree/manifest profile (`pf.store.manifest.v1` working name) | SHA3-384 domain-separated raw tile leaves/internal nodes, 48-B root, tile size/count/length/alg tags/policy; full-copy first; erasure-codec field reserved; no dag-pb/SHA2-256 root | Sprint 2 | Canonical vectors, second-preimage/ambiguity/tamper rejection, Rust/Python parity, manifest round-trip |
| PD-10 | Locator compatibility vs native v2 | Keep frozen `pf.nft.pointer.v1` `ipfs://` CIDv1 raw SHA-256 as locator alias; StoreNet indexes raw CID and verifies anchor SHA3-384; defer `pftstore://` v2 | Sprint 2 | Resolver fixture proving no IPFS daemon/gateway on critical path; existing v1 anchors unchanged; alias rules documented |
| PD-11 | Validator-sidecar opt-in binding and host isolation | Validator ML-DSA-65 key signs single-use provider binding to validator id/chain/genesis/provider account/node/nonce/expiry; separate provider account key signs receipts/bond; isolated user/cgroup/disk/port; no validator signing-key access; validator consensus unaffected when sidecar fails | Sprint 3 | Sandbox sidecars, binding verify/expiry/revocation, simulated sidecar crash/disk-full without validator interruption, key-isolation test |
| PD-12 | Weekly Dynamic UNL storage-grade integration | New pinned prompt/manifest version with storage-service evidence section; storage grade separate from `postfiat-validator-uptime-v1`; exact dimension weight/cutoff/eligibility thresholds a governed scoring decision; shadow-only initially; historical rounds stay under old pins | Sprint 3 | Frozen prompt diff, evidence schema, manifest section/pin, deterministic sub-scorer/formula fixtures, unchanged old-round replay, shadow row with storage grade |
| PD-13 | Escrow rental and surety rail | Native `EscrowCreate/Finish/Cancel` with SHA3-384 condition hash (96 hex; ≤128-B condition/fulfillment); creator prepaid short renewable term with proof-gated epoch/bundle installments; separate provider bond with bonded arbiter/DAO forfeiture; no protocol auto-slash | Sprint 3 | Escrow lifecycle fixtures (create/finish/cancel/expired/wrong fulfillment), wrong-proof release refusal, honest-exit refund, secret-holder/threat analysis |
| PD-14 | Retrieval and prepaid credits | Same StoreNet operators expose verified content-range endpoints; creator prepaid retrieval credits; resolver/consumer verifies anchor SHA3-384; sampled retrieval drills; open consumer bounty mesh deferred | Sprint 4 | Fetch/verify/credit fixture, missing/tampered/slow operator fail-closed, drill evidence, no credit replay/double-claim |
| PD-15 | Initial operator set and independence | Permissioned opt-in validator sidecars for controlled-testnet bootstrap plus creator archive; do not count multiple nodes of one operator as independent; admit external operators/UNL expansion as jolly-stated roadmap, not assumed live; storage consequences via grade/escrow/DAO, not consensus uptime formula | Sprint 3 | Provider registry/inventory with control-domain attestation, two-independent-domain+archive test (or explicit gap on Foundation-only fleet), exit/transfer runbook |

## 4. Before/after change log (missed verification item)

No sprint was moved or reordered: original order `S1→S2→S3→S4→S6→S7→S8`, with S5 after S2/S3, is retained. S1 is complete/frozen for the anchor/profile; its IPFS-provider acceptance items are cut/reclassified legacy; operative pre-mint gate superseded by StoreNet decisions.

| Original eight-sprint item / assumption | Action | New sprint / artifact location | Impact on Sprint 1 PQ Pointer prototype |
|---|---|---|---|
| Architecture: Option A PQ Pointer, immutable NFT v1 anchor/profile, SHA3-384 commitments, no consensus storage op | Keep | Revision 2026-12-27b §0, §1.2–1.4, §2.1–2.4; frozen `docs/specs/pq-nft-pointer-v1.md`; Sprint-1 pack | Base prototype fully retained: anchor fields, digest/CID rules, verifier output and PD-01–PD-08 unchanged |
| Storage-layer assumption: two independent paid IPFS pin/retrieval providers plus creator archive | Revise | §1.4, §2.2 C4/C7/C9, §2.3, §2.5, §2.7 PD-09–PD-15, §4.3 S3–S4; planned `docs/specs/pf-store-net-v1.md`, `docs/fixtures/store-net-v1/`, `docs/evidence/pq-store-net/` | Anchor/profile unchanged; frozen `ipfs://` URI becomes compatibility locator alias only; StoreNet is critical fetch path with no IPFS daemon/gateway required |
| Sprint 1 deliverable: profile v1.0 spec, PD-01–PD-08 log, threat model v0.1, vector matrix, partial testnet preflight | Keep (completed/frozen) | §4.3 S1; Sprint-1 pack: `docs/specs/pq-nft-pointer-v1.md`, `docs/evidence/pq-nft-pointer/`, `docs/fixtures/nft-content-v1/` | Sprint-1 prototype preserved as approved; becomes immutable anchor-verifier input for S2; no profile or vector rewrite |
| Original Sprint 1 two-provider IPFS live raw-CIDv1 probe / provider acceptance | Cut/removed from active pack | No legacy provider artifact retained; StoreNet admission moves to S3 PD-11/PD-15; compatibility alias policy remains | No prototype/profile change; probe never run/not claimed; optional IPFS fallback is resolver alias semantics only; StoreNet admission not gated by it |
| PD-04 pre-mint gate: wallet refuses default mint unless two independent provider acknowledgments plus creator archive are recorded | Revise (superseded for StoreNet admission; historical PD-04 text remains frozen) | Frozen PD-04 in §2.6; operative replacement PD-11/PD-15 in §2.7, §2.3 step 4 and §2.5 | No anchor/profile change; pre-mint check now requires StoreNet retention across ≥2 independent operator/control domains + archive, with explicit independence-gap record for Foundation-only fleet; original PD-04 not rewritten |
| Baseline/schedule assumptions: six Foundation-run validators; minting blocked by findings 01–02; S1 after sign-off; S7 blocked until minting unblocked; S8 final | Revise (S1 now complete; baseline and minting gate kept; UNL expansion recorded as owner-stated roadmap, not observed live) | §1 baseline note, §4.1, §4.3 S7, §6 | Prototype delivered; no live-chain/UNL claim; S7 still gated by findings 01–02; future UNL adoption is not assumed for anchor prototype |
| Effort assumption: 204 PD +15% contingency (31) = 235 PD; ~3.5 FTE across 8 two-week sprints (16 weeks); up to 2 extra weeks procurement/testnet | Revise | §4.1: 234 PD +15% (35) = 269 PD (+30 PD); same FTE baseline; up to two extra weeks for provider/escrow/testnet/UNL shadow scheduling | Anchor prototype scope unchanged; added effort funds StoreNet, sidecar, escrow, retrieval and weekly-UNL evidence work; S1 remains 20 PD |
| Dependency spine assumption: `S1→S2→S3→S4→S6→S7→S8`; S5 after S2/S3 and before S6 | Revise (order retained; added gates, no reorder) | §4.1; S3 adds dependency on S2 manifest/PDP API freeze + PD-11/12/13/15; S4 adds PD-14; S6 includes weekly-UNL grade pins; S7 adds sidecar/escrow shadow evidence | Original prototype path preserved; S2 must freeze anchor+StoreNet verifier API before S3; anchor verification remains independent of later storage decisions |
| Artifact-path assumption: `docs/specs/pq-nft-pointer-v1.md`; `docs/fixtures/nft-content-v1/`; `docs/evidence/pq-nft-pointer/`; `docs/runbooks/pq-nft-pointer/` | Revise (existing paths kept; new revision paths added) | §4.1; add planned `docs/specs/pf-store-net-v1.md`, `docs/fixtures/store-net-v1/`, `docs/evidence/pq-store-net/`, `docs/runbooks/pq-store-net/` | Sprint-1 prototype paths/files remain unchanged; StoreNet artifacts are separate/additive |
| Sprint 2 — anchor reference builder/verifier, Python parity, ≥40 vectors, mutation/fuzz (28 PD) | Revise (scope added; 32 PD) | §4.3 S2; keep `crates/nft_content` + Python anchor parity and ≥40 anchor vectors; add `crates/store_content`/Python StoreNet manifest/tree/challenge proof, ≥32 StoreNet vectors and fuzz; PD-09/10 | PD-01–PD-03 anchor library, vectors and profile outputs preserved unchanged; StoreNet verifier is additive |
| Sprint 3 — storage service, two independent provider adapters, creator archive, retention ops (34 PD) | Revise (major scope added; 46 PD) | §4.3 S3; replace two-provider service with PQ StoreNet operator daemon/challenger, sidecar binding/isolation, native-escrow rental/surety, archive and weekly-UNL storage-grade pack; PD-11/12/13/15 | Anchor prototype untouched; IPFS-provider admission replaced by StoreNet; legacy probe/tooling removed (PD-04 text historically frozen); no consensus op |
| Sprint 4 — wallet/CLI, resolver/indexer, ownership/metadata/assets/availability UX (26 PD) | Revise (scope added; 30 PD) | §4.3 S4; add StoreNet replicate/fetch without IPFS, compatibility CID alias resolver, sidecar binding/registration CLI, creator prepaid retrieval-credit endpoint and separate storage-grade evidence; PD-14 | Existing anchor verification/transfer flow preserved; only fetch path changes; anchor SHA3-384 and CID checks unchanged |
| Sprint 5 — legacy migration tooling, compatibility classifier, pin-only provenance, burn-first gate (22 PD) | Revise (minor scope added; 22 PD unchanged) | §4.3 S5; add StoreNet compatibility CID alias inventory/resolver and alias tests | Sprint-1 v1 anchors remain read-only/immutable; StoreNet alias can serve bytes but never promotes pin-only/provenance to live title |
| Sprint 6 — security validation and independent review incl 6 external reviewer days (24 PD) | Revise (scope added; 27 PD) | §4.3 S6; add StoreNet PDP/tree and challenge-grinding review, sidecar key/isolation boundary, escrow secret-holder/arbiter, retrieval-credit and weekly-UNL grade pin/shadow-only review | Anchor-profile threat model remains reviewed unchanged; new boundaries additive; production-audit exclusion retained |
| Sprint 7 — controlled-testnet E2E verification and migration/rollback drill (30 PD) | Revise (scope added; 35 PD) | §4.3 S7; add opt-in sidecar binding/isolation, valid/invalid PDP proof, escrow installment release/refusal, independent-operator failure/retrieval, no-IPFS alias fetch and storage-grade shadow evidence (fixture/shadow round or explicit gap) | Prototype lifecycle tests still run against frozen anchor validation; no live claim without findings cleared; storage/grade shadow does not alter anchor title |
| Sprint 8 — docs, operations and final launch-readiness evidence/checklist (20 PD) | Revise (scope added; 22 PD) | §4.3 S8; add StoreNet/sidecar/escrow/retrieval-credit/alias/weekly-UNL-grade specs and runbooks; expand final evidence pack | Sprint-1 spec/docs preserved; revision docs additive; final checklist records new exclusions |
| Final milestone M8 evidence assumptions: E2E, migration/rollback, security, operational docs, launch readiness (five pillars) | Revise (one pillar added; existing rows expanded) | §5; add **Incentivized PQ storage layer** pillar; expand E2E/migration/security/operations rows | Prototype evidence remains valid; M8 now also requires StoreNet/sidecar/escrow/grade evidence; still no production/public claim |
| Original exclusions/risk/governance assumptions: no consensus payload/vault/lease, no mutable metadata, no KZG/pairing/Orchard, no burn-first, public-launch boundary, no production claim | Keep (residual risks expanded) | §0, §1.3–1.4, §2.1, §6–§7, §8 | Sprint-1 prototype authority/exclusions unchanged; Option C remains parked; added sidecar/escrow/grade risk controls only |

## 5. Sprint 1 exit-gate status under revision

| Exit-gate component | Status | Evidence / next step |
|---|---|---|
| Anchor/profile rules and PD-01–PD-08 frozen | **PASS** | Frozen Sprint-1 profile spec + decision/prototype logs; owner attribution jolly (jollydinger) |
| Revision storage-layer direction recorded | **PASS (recorded)** | This revision record; plan revision 2026-12-27b §1.4/§2.7 |
| PD-09–PD-15 opened/tracked | **PASS (opened)** | §3 table above; closure due in S2/S3/S4; not claimed closed |
| Original two-provider IPFS raw-CIDv1 live probe/tooling | **CUT/REMOVED — NOT AN EXIT GATE; NEVER RUN** | No legacy provider artifact retained; do not claim run/passed; StoreNet admission PD-11/PD-15 in S3 |
| StoreNet provider/PDP/escrow/retrieval/grade implementation evidence | **PENDING S2–S4** | PD-09–PD-15; S2 reference/vector role; S3 sidecar/PDP/escrow/UNL evidence pack |
| Live testnet-1 preflight observation | **PENDING approved endpoint** | `testnet-preflight-recapture-2026-12-28.md`; unchanged S7/minting gate findings 01–02 |
| Preflight capture tooling offline selftest | **PASS** | `testnet-preflight-capture-selftest.json`; 2/2 loopback mock tests, read-only, no credentials/chain writes |
| Public-safe naming / pack hash refresh | **PASS** | Owner as jolly (jollydinger); public repo handles goodalexander/dravlic retained; local paths/usernames removed; legacy files removed; `manifest.json` regenerated |

**No-go policy:** this revision does not claim PD-09–PD-15 closed or later-sprint evidence passed. Raising pending/no-go for live preflight and StoreNet admission remains honest. Legacy provider probe/tooling is removed and was never run. No production/mainnet/public-value/consensus-lease/permanence claim is made.

## 6. Next actions

1. jolly/testnet developer supplies approved testnet-1 read endpoint; run `tools/pq-nft-pointer/testnet_preflight_capture.py` and complete dated preflight addendum.
2. Sprint 2 kickoff: close PD-09/PD-10; implement anchor `crates/nft_content` + Python parity and anchor 82 vectors unchanged; add StoreNet `crates/store_content` + Python manifest/tree/challenge-proof verifier and ≥32 StoreNet vectors in `docs/fixtures/store-net-v1/` (currently planned placeholder only); assign `sprint2_reference_vector_role`.
3. Sprint 3: close PD-11/PD-12/PD-13/PD-15; implement StoreNet sidecar/binding/isolation, PQ-PDP challenger, native-escrow rental/surety rail, creator archive and weekly Dynamic UNL storage-grade evidence extension (team implements into existing pinned grading prompt; shadow-only; historical rounds unchanged).
4. Sprint 4: close PD-14; add StoreNet fetch without IPFS, compatibility CID alias resolver, sidecar/binding CLI, creator prepaid retrieval credits and separate storage-grade evidence.
5. Do not reintroduce the removed two-provider IPFS provider probe/tooling/old handoff; compatibility locator alias is resolver policy only; do not claim removed probe as StoreNet admission.

## 7. Public-safety note and sources

- Public-safe conventions applied across this pack: owner referred to as jolly (jollydinger); public repo handles goodalexander/dravlic retained; local paths/usernames, hostnames/emails/account IDs/keys and local-timezone notation omitted.
- Plan: `SPRINT-PLAN.md` (revision 2026-12-27b); evidence cut `postfiatorg/postfiatl1v2@81ce9a9fa9952f2d2982a76c1c32ec8e435fbb35`.
- Frozen anchor profile: `docs/specs/pq-nft-pointer-v1.md`; revision StoreNet planned fixtures: `docs/fixtures/store-net-v1/README.md`; revision runbook placeholder: `docs/runbooks/pq-store-net/README.md`; legacy provider probe/tooling removed from active pack.
- Escrow source evidence: `crates/types/src/transactions_validation_helpers.rs:496-501`; `crates/types/src/market_nav_asset_types.rs:2053-2058`; `crates/types/src/core_chain.rs:274-275,308-312` at `81ce9a9`.
- Weekly Dynamic UNL grading evidence references: `docs/status/postfiatorg-dynamic-unl-whitepaper-notes-2026-05-22.md`; `docs/status/live-testnet-unl-rounds-evidence-2026-05-31.md`; `docs/plans/active/z2-advisory-flag-execution-plan-20261022.md`; `docs/governance/dunl-subscorer-shadow-weekly-2026.md`; `benchmarks/genesis-registry/fixtures/README.md:37-38` at `81ce9a9`; current live values must be recaptured at preflight.
