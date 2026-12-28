# Signed Prototype-Decision Log — PD-01 through PD-08 (plus Revision PD-09–PD-15 Opening)

**Decision date:** 2026-12-28 UTC; **Revision alignment:** 2026-12-27b  
**Owner / signer:** jolly (jollydinger; anonymous public identity)  
**Sign-off form:** typed owner approval (`"Approve Option A and all PD defaults"`; owner confirmed repo role names for fixes and typed sign-off enough)  
**Status:** PD-01–PD-08 **CLOSED AND FROZEN** at design/specification level; revision **PD-09–PD-15 OPEN** (not closed). Implementation evidence remains a later-sprint obligation where noted; a closed decision does not claim later implementation passed.  
**Profile:** `pf.nft.pointer.v1` v1.0 (`docs/specs/pq-nft-pointer-v1.md`).

## Disposition table — PD-01 through PD-08 (frozen; revision notes applied)

| ID | Decision frozen (owner-approved recommended default) | Sprint 1 closure state | Implementation / future evidence obligation |
| --- | --- | --- | --- |
| **PD-01** | Put one versioned RFC 8785 canonical JSON string in signed `NftMetadata.extensions` under key `pf.nft.storage.v1`; treat as descriptive only, never authority. Frozen schema/4,096-byte limit in profile §7; fields `v`, `providers`, `creator_archive`, `retention_hint`, `policy_uri`; unknown keys reject. | **CLOSED** — namespace/schema/byte-stability/size check frozen in profile B10/B11. | S2 produces canonical round-trip/byte-stability vectors (positive + invalid noncanonical/oversize negatives); S3/S4 never use hint as authority; StoreNet provider IDs may be descriptive only. |
| **PD-02** | SHA3-384 48-byte digest for all required content integrity; CIDv1 raw SHA-256 only as compatibility locator alias; no SHA2-256 `ContentHash` accepted in new PQ profile. | **CLOSED** — profile A06/A07/B07/B08 and error codes frozen. | S2 anchor vectors reject SHA2-256 `ContentHash`, 32-byte digest, digest/length mismatch; StoreNet S2 tree/roots use SHA3-384 domain-separated ≥384-bit digests; legacy two-provider IPFS probe/tooling removed; frozen CIDv1 raw SHA-256 remains compatibility locator alias only. |
| **PD-03** | ML-DSA-65 only for v1; trusted chain/genesis-bound verification context; root/Option D (ML-DSA-87, appointment epochs) deferred to v2. | **CLOSED** — profile A01/E04/E07/E10/E11/E12; envelope fields 11–17 absent; genesis bound as verifier context because header has chain_id only. | S2 vector covers alg=2, sender_key_epoch=1, wrong chain context; S6 flags cryptographic drift; StoreNet receipts alg tags versioned under PD-09/11. |
| **PD-04** | Wallet default refuses mint unless two independent provider acknowledgments plus creator archive are recorded outside consensus; distinct legal/control/network domains (not two accounts of one provider); hint alone is not proof. | **CLOSED (decision) — historically frozen in Sprint-1 profile V07; OPERATIVE CRITERION SUPERSEDED for revised storage layer by PD-11/PD-15.** Original two-provider IPFS probe/tooling cut and removed. | StoreNet S3: independent operator/control domains + creator archive retention gate; explicit independence-gap record if Foundation-only fleet; S4 wallet gate test; no live provider probe claimed; do not treat removed IPFS probe as StoreNet admission. |
| **PD-05** | Separate collector status vocabulary: `ownership_verified`, `metadata_verified`, `assets_verified`, `availability_observed`, each with timestamp/source where applicable; fail closed on missing check. | **CLOSED (decision)** — profile §6/V02/V03 frozen. | S4 positive + tamper/missing UX/API tests; S7 live resolver evidence; revision adds separate storage-grade evidence without conflation. |
| **PD-06** | Pin-only provenance for launch; burn-first parked behind separate protocol-admission track unless new scope approved; never display pin-only as live migrated ownership; default command refuses active/unknown gate. | **CLOSED (decision)** — profile B04/V04/V05 frozen; burn-first out of scope. | S5 inventory audit/gate record/migration decision sign-off; S5/S7 dry-run refusal tests; StoreNet alias serves bytes only, never title. |
| **PD-07** | Authoritative title read path: approved validator RPC plus receipt/state finality checks using `mempool_submit_signed_nft_transaction_finality` when minting enabled; gateway/provider data never supplies title. | **CLOSED (decision)** — profile A01/V02 frozen; no provider-JSON title. | S4 RPC integration tests; S7 testnet receipts after findings 01–02 clear; testnet-1 live read endpoint pending approved endpoint. |
| **PD-08** | Default public projection omits encrypted prompt/digest, media with `encrypted=true` or role 6, ContentHash references to private assets, and extension keys prefixed `pf.private.`; all other signed metadata public; raw public envelope remains public on content-addressed store. | **CLOSED (decision)** — profile B10/B12/B13 frozen. | S4 privacy fixture/access review; S6 abuse/privacy tests; raw-block exposure documented as residual; StoreNet/traces/retrieval logs must not leak private fields. |

## Revision decisions PD-09–PD-15 (OPEN — not closed in Sprint 1)

These decisions are opened by plan revision 2026-12-27b; full open-decision table/recommended defaults are in `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md` §3 and plan §2.7. Status here: **OPEN**, close before S2/S3/S4.

| ID | Open decision | Close before | Status |
| --- | --- | --- | --- |
| PD-09 | StoreNet content tree/manifest profile (`pf.store.manifest.v1` working name): SHA3-384 domain-separated raw tile leaves/internal nodes; full-copy first; codec field reserved; no dag-pb/SHA2-256 root | Sprint 2 | **OPEN** |
| PD-10 | Locator compatibility vs native v2: keep frozen `ipfs://` CIDv1 raw SHA-256 as locator alias; StoreNet indexes raw CID and verifies anchor SHA3-384; defer native v2 | Sprint 2 | **OPEN** |
| PD-11 | Validator-sidecar opt-in binding/host isolation: validator-signed single-use binding; separate provider account; isolated user/cgroup/disk/port; no validator key access | Sprint 3 | **OPEN** |
| PD-12 | Weekly Dynamic UNL storage-grade integration: new pinned prompt/manifest evidence section; storage grade separate from consensus uptime/title; shadow-only; old rounds under old pins; weight/cutoff governed | Sprint 3 | **OPEN** |
| PD-13 | Escrow rental/surety rail: native `EscrowCreate/Finish/Cancel` SHA3-384 condition hash; short renewable prepaid term; proof-gated epoch/bundle installments; separate provider bond; bonded arbiter/DAO forfeiture; no consensus auto-slash | Sprint 3 | **OPEN** |
| PD-14 | Retrieval/prepaid credits: same StoreNet operators expose verified range endpoints; creator prepaid credits; resolver verifies anchor SHA3-384; sampled drills; open consumer bounty deferred | Sprint 4 | **OPEN** |
| PD-15 | Initial operator set/independence: permissioned opt-in validator sidecars bootstrap + creator archive; no multiple nodes of one operator counted independent; external operators/UNL roadmap not live; consequences via grade/escrow/DAO not consensus uptime formula | Sprint 3 | **OPEN** |

## Closure evidence summary

- PD-01–PD-03, PD-06, PD-07 meet original Sprint 1 acceptance condition (`decisions closed`).
- PD-04, PD-05, PD-08 also closed as decisions per owner approval; later implementation evidence remains tracked and not claimed complete. **Revision:** PD-04 operative criterion superseded for StoreNet admission by PD-11/PD-15; frozen Sprint-1 text retained historically.
- Rule-to-decision mapping: PD-01 → B10/B11/V07; PD-02 → A06/A07/B05–B08; PD-03 → A01/E04/E07/E10–E12; PD-04 → V07; PD-05 → V02–V03; PD-06 → B04/V04/V05; PD-07 → A01/V02; PD-04/05/06/07/08 → §6 output/privacy rules.
- Revision storage-layer package: PQ StoreNet (working name) = off-chain hash-only PDP retention market + native-escrow rental/surety rail + operator retrieval/prepaid credits + opt-in validator-sidecar operators + weekly Dynamic UNL grade evidence section; no consensus storage op.

## Signature block

```text
SIGNED: jolly (jollydinger) — typed approval, Sprint 1 planning exchange
APPROVAL: "Approve Option A and all PD defaults"
OWNER RECORD: jolly confirmed public repo role names goodalexander/dravlic for fixes and typed sign-off is enough
DATE: 2026-12-28 UTC; Revision direction dated 2026-12-27b
RECORDED BY: OpenCode agent
CRYPTOGRAPHIC SIGNATURE: none required by owner; typed sign-off evidence retained
```

No claim is made that later-sprint implementation gates passed. Original two-provider IPFS probe/tooling is cut and removed from the active pack (never run); testnet-1 live preflight remains pending approved endpoint; PD-09–PD-15 remain open. See `sprint-1-acceptance-checklist.md`, `revision-record-2026-12-27b.md`, and current revision handoff.
