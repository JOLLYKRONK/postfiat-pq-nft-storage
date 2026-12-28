# Decision Record — Select Option A (PQ Pointer, immutable NFT v1 profile)

**Decision date:** 2026-12-28 UTC; **Revision:** 2026-12-27b storage-layer amendment appended 2026-12-27  
**Owner:** jolly (jollydinger; anonymous public identity)  
**Sign-off form:** typed owner approval in the Sprint 1 planning exchange; cryptographic signature deliberately not required by owner  
**Recorded by:** OpenCode agent, recorded 2026-12-28 UTC  
**Status:** **APPROVED AND FROZEN** for controlled-testnet anchor/profile; storage-layer implementation revised under revision 2026-12-27b; this is not a production, mainnet, real-value custody, or audit approval.

## 1. Decision

**Selected architecture: Option A — PQ Pointer ("receipt NFT"), immutable NFT v1 profile (`pf.nft.pointer.v1`).**

The native NFT v1 anchor stores the issuer-signed metadata digest (`metadata_hash`, 48-byte SHA3-384) and a compatibility locator (`metadata_uri`, frozen canonical `ipfs://` CIDv1 raw SHA-256 of the raw signed envelope; treated as locator alias only). The signed envelope and media remain off-chain in content-addressed storage. **Revision 2026-12-27b:** the storage layer beneath this anchor is amended from two paid IPFS providers to **PQ StoreNet** (working name): off-chain hash-only PQ-PDP retention market + native-escrow rental/surety rail + operator retrieval with prepaid credits + opt-in validator-sidecar operators + weekly Dynamic UNL storage-grade evidence piggyback. No consensus storage payload/vault/lease operation is added. See `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md`.

Consensus proves native ownership, issuer signing authority, immutability of anchor fields, and transaction finality; it does not prove metadata correctness, media integrity, proof of possession, or retrieval.

**Owner approval (typed):** `"Approve Option A and all PD defaults"` — jolly, in response to the Sprint 1 sign-off question. jolly also confirmed that typed sign-off is enough and repository role names (goodalexander, dravlic) are acceptable for fixes; directed legacy provider probe plumbing for the team at full-build handoff (legacy tooling later removed under revision cleanup).

**Revision direction (typed):** jolly approved the 1+4+2 storage-layer package, compatibility locator facade, full-copy-first replication, operator retrieval/prepaid credits, proof-gated native-escrow installments/provider bond, and weekly Dynamic UNL grading-prompt piggyback with validator-sidecar operators. Detailed PD-09–PD-15 remain open until their close-before dates.

## 2. Decision basis

Scores are ordinal 1–5, not measurements; weights come from the approved decision plan. Option A anchor wins security, compatibility, cost, and implementation risk, with operational availability path. Revision preserves anchor selection and adds off-chain StoreNet implementation scope.

| Criterion (weight) | A — Pointer | B — Inscription | C — Vault | Decision basis |
| --- | ---: | ---: | ---: | --- |
| Security / attack surface (25%) | 4 | 3 | 3 | A adds no consensus verifier/state or economic mechanism to attack; residual risk is external content verification and availability. B/C add new state machines, verifiers and failure-accounting edge cases. |
| Compatibility (20%) | 5 | 1 | 1 | A uses existing NFT v1 fields, immutable anchor rules, and the signed metadata profile. |
| Availability (20%) | 3 | 2 | 2 | None guarantees retrieval. **Revision:** anchor A storage layer revised to PQ StoreNet (PDP + escrow + operator retrieval + archive); B depends on archive operators/pruning/replay; C proves possession only while a lease is active. |
| Cost (15%) | 5 | 2 | 2 | A keeps one small burned fee and off-chain storage; revision adds unpriced StoreNet storage/bandwidth, escrow/bond/cancel tx fees and retrieval credits (no invented quotes); B adds per-byte consensus payload; C adds recurring challenge/bond/retrieval costs. |
| Migration (10%) | 4 | 2 | 3 | All share the legacy `postfiatd` gate; A preserves existing v1 anchors read-only; revision keeps compatibility CID alias. |
| Implementation risk (10%) | 5 | 1 | 1 | A is tooling/client/storage integration against stable fields; revision adds off-chain sidecar/PDP/escrow/grade tooling, not consensus ops. |
| **Weighted total / 5** | **4.25** | **1.95** | **2.05** | A anchor selected; revision storage-layer scope tracked separately. |

Key constraints supporting the decision: immutable URI ≤ 256 bytes, hash cap 64 bytes (signed profile requires 48 bytes), consensus does not fetch URI, no account rotation, memos cap 512 bytes, batch cap 1 MiB / 1,024 transactions; ML-DSA-65 accounts today; source root profile feature-gated and not proven live; `nft_scaling_v1` reserves bit-63 migrated serials and requires issuer=owner at mint; legacy migration gate activation not exposed by status. Source citations are carried in the Sprint 1 profile spec and plan revision 2026-12-27b.

## 3. Selected components and responsibility split (revision aligned)

| ID | Component | Layer | Concrete output |
| --- | --- | --- | --- |
| C1 | Native NFT v1 anchor | Consensus | Existing `NftDefinition` fields; immutable `metadata_hash` and compatibility `metadata_uri`; no protocol mutation. |
| C2 | PQ Pointer profile library | Off-chain shared | Canonical protobuf, ML-DSA-65 signed envelope, SHA3-384 digest rule, CIDv1 raw locator, strict body/asset verifier. Frozen names: `crates/nft_content` / package `postfiat-nft-content` and `python/postfiat_rpc/nft_content.py`. |
| C3 | Metadata and asset commitment | Off-chain manifest | `pf.nft.metadata.v1` body in a public Pillar 2 envelope ≤ 1 MiB; required asset SHA3-384 digests, lengths, CID locators. |
| C4 | PQ StoreNet retention layer (replaces IPFS pinning/gateway dependency) | Storage / off-chain | SHA3-384 tile-tree manifest (`pf.store.manifest.v1` proposed: root, tile size/count/length, alg tags, policy; codec field reserved); opt-in validator-sidecar operators + independent operators + creator archive; compatibility raw-CID alias index; hash-only PDP challenge/receipt controller; native-escrow rental/surety adapters; retrieval credits/range serving; full-copy replicas first; receipts/retrieval evidence outside consensus. |
| C5 | Resolver / indexer read model | Off-chain service | Reads approved validator RPC/confirmed ledger; fetches envelope/assets via StoreNet by content root or compatibility CID alias without IPFS gateway; verifies anchor SHA3-384; exposes separate ownership, metadata, assets, availability and storage-grade evidence; never promotes provider JSON/grade to ownership. |
| C6 | Wallet / CLI flow | Client | Prepare assets, compute anchor digests and StoreNet manifest/tree root, replicate copies, sign metadata, mint, verify, transfer, archive; opt-in validator-sidecar binding/registration; private keys stay in browser/WASM boundary; sidecar never receives validator signing key. |
| C7 | StoreNet availability, escrow and grade operations controller | Operational | Provider admission/binding checks, replication health, renewal alerts 30/7 days, failover/re-pin, challenge scheduling/receipt verification, proof-gated escrow installment release coordination, retrieval-credit accounting, sampled retrieval drills, evidence logs/dashboards; provider/escrow coordination secrets only; never creator/provider/validator signing keys or title authority. |
| C8 | Migration / rollback tooling | Operations | Legacy claim inventory, v1 compatibility classifier, StoreNet compatibility CID alias inventory/resolver, pin-only provenance builder/verifier, burn-first dry-run guard, migration gate record, versioned resolver/StoreNet rollback. |
| C9 | Weekly Dynamic UNL storage-grade integration | Off-chain governance evidence | Pinned prompt/manifest extension + evidence schema for existing reproducible weekly Dynamic UNL rounds; deterministic storage proof/uptime metrics/grade; historical rounds stay under old pins; grade gates StoreNet eligibility/consequences only, not consensus uptime/title; shadow-only initially. |

## 4. Decision validity condition and boundary (revision aligned)

- **Reopen trigger:** if Post Fiat makes consensus-enforced retention a hard product requirement, reopen Option C (PQ Vault); the prior options memo establishes no such requirement, and Option C proves possession rather than delivery. StoreNet uses off-chain overlay/escrow, not consensus lease/slash.
- **Controlled-testnet scope only:** this selection does not assert production readiness, mainnet launch, production key custody, independent audit, or permanent storage. Public-launch obligations remain governed by upstream public-launch boundary.
- **Availability is external/operational:** no protocol guarantee of bytes; StoreNet full-copy replication across ≥2 independent operators/control domains + creator archive, PDP possession proofs (not delivery), proof-gated escrow/surety, renewal alerts, retrieval credits and drills are the mitigation. Repeated proof/retrieval failure is a stop condition.
- **Independence:** current six Foundation-run testnet-1 validators are bootstrap fleet; multiple nodes/sidecars of one operator never count as independent replicas; UNL expansion is jolly-stated roadmap, not observed live. Explicit independence-gap record required where only one operator fleet exists.
- **Legacy migration:** pin-only provenance is launch scope; burn-first parked behind separate approved protocol-admission track; default command refuses burn-first while gate active/unknown; existing anchors are never rewritten.
- **Testnet minting blocked:** findings 01–02 must clear before Sprint 7; Sprint 1 preflight recapture records status/public repo-role fix owners.
- **Legacy provider probe:** original two-provider IPFS probe/tooling is cut and removed from the active pack; it was never run and is not a StoreNet admission gate. StoreNet admission/proof/escrow follow Sprint 3 PD-11/PD-15; see revision handoff `docs/handoffs/2026-12-27___pq-nft-pointer__sprint-1-to-s2-revision-handoff.md` and revision record.
- **PD-09–PD-15 open:** storage manifestation/tree (PD-09), compatibility locator (PD-10), validator-sidecar binding/isolation (PD-11), weekly UNL storage-grade integration (PD-12), escrow rental/surety (PD-13), retrieval credits (PD-14), operator/independence (PD-15) remain open until their close dates; no later-sprint claim.

## 5. Sign-off record

| Field | Value |
| --- | --- |
| Owner | jolly (jollydinger; anonymous public identity) |
| Decision | Option A anchor selected; immutable NFT v1 profile frozen as `pf.nft.pointer.v1` v1.0; storage layer amended under revision 2026-12-27b |
| Prototype decisions | PD-01 through PD-08 approved with recommended defaults; see prototype-decision-log-2026-12-28.md; PD-04 operative pre-mint criterion superseded by PD-11/PD-15; PD-09–PD-15 open |
| Typed approval | `"Approve Option A and all PD defaults"`; jolly confirmed repo role names (goodalexander, dravlic) for fixes and typed sign-off enough |
| Recorded at | 2026-12-28 UTC; revision record 2026-12-27b |
| Cryptographic signature | Not required by owner; typed approval accepted as sign-off evidence |
