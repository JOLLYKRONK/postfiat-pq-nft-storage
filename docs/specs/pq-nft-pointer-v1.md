# PQ Pointer Profile v1.0

**Profile ID:** `pf.nft.pointer.v1`  
**Profile version:** `1.0`  
**Status:** **FROZEN — Sprint 1**  
**Date frozen:** 2026-12-28 UTC; **Revision:** 2026-12-27b note added (anchor profile rules unchanged)  
**Evidence cut:** `postfiatorg/postfiatl1v2` commit `81ce9a9fa9952f2d2982a76c1c32ec8e435fbb35` (23 Dec 2026), plus the 21 Dec 2026 testnet-1 snapshot and the 28 Dec 2026 handoff recapture recorded in `docs/evidence/pq-nft-pointer/testnet-preflight-recapture-2026-12-28.md`.  
**Owner:** jolly (jollydinger; anonymous public identity; typed sign-off recorded in `docs/evidence/pq-nft-pointer/prototype-decision-log-2026-12-28.md`).  
**Scope:** controlled-testnet specification profile only. This document makes no production, mainnet, real-value custody, or external-audit claim.  
**Revision note:** the anchor profile rules, stable error codes, SHA3-384 digest/locator semantics are frozen and unchanged; revision 2026-12-27b amends the storage layer beneath the anchor to PQ StoreNet in `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md`. Frozen canonical `ipfs://` CIDv1 raw SHA-256 strings remain compatibility locator aliases only; no IPFS daemon/gateway is required on the StoreNet critical path; native locator profile v2 is deferred. Any historical Sprint-1 implementation wording in this document naming two-provider IPFS/pinning interfaces, `pft-nft-store`, or a pre-mint acknowledgment tied to those interfaces (e.g., component notes, frozen-interface §9, V07 operative gateway) is retained for anchor-rule compatibility but is superseded in the storage layer by revision 2026-12-27b / PD-11/PD-15; legacy provider tooling/handoff were removed from the active pack; anchor validation A/E/B/V semantics and error codes remain frozen.

Normative words **MUST**, **MUST NOT**, **REQUIRED**, **SHOULD**, and **MAY** have the meanings in RFC 2119. Every rule below has an authority column: either an exact source reference at the evidence cut, or **Proposed (S1)** for a profile rule frozen by this sprint. Source paths and line ranges start at the repository root and refer to commit `81ce9a9fa9952f2d2982a76c1c32ec8e435fbb35` unless a dated handoff is named explicitly.

## 1. Purpose, components, and non-goals

The profile validates an existing native NFT v1 anchor (`NftDefinition`) plus a public, ML-DSA-65-signed, canonical `pf.nft.metadata.v1` envelope and its committed asset set. The anchor is created with existing NFT builders and the existing finality-submission RPC. The profile adds no consensus operation, no fee-equation change, and no mutable metadata field.

- **C1 native anchor:** existing `NftDefinition` fields only; ownership is the native ledger `owner` plus confirmed receipt finality.
- **C2 shared profile code (Sprint 2 deliverables):** Rust crate directory `crates/nft_content` (package name `postfiat-nft-content`) and Python parity module `python/postfiat_rpc/nft_content.py` (import path `postfiat_rpc.nft_content`). Names, rule IDs, error codes, and artifact paths in this document are frozen for Sprint 2.
- **C3 signed manifest:** public Pillar 2 `postfiat.message.v1.Envelope` carrying body `pf.nft.metadata.v1` (schema registry ID 400), with SHA3-384 asset digests and CIDv1 raw SHA-256 locators.
- **C4 storage layer:** off-chain content-addressed store with at least two independent providers plus a creator archive (Sprint 3). The profile never treats storage evidence as ownership.
- **C5 resolver/indexer:** read model exposing separate ownership, metadata, asset, and availability evidence (Sprint 4).
- **C6 wallet/CLI:** creator/collector flows over the existing NFT transaction path (Sprint 4).
- **C7 availability controller:** renewal/replication/probe/drill operations; holds provider credentials only, never account signing keys (Sprints 3 and 8).
- **C8 migration tooling:** existing-v1 classifier and legacy provenance/burn-first guards (Sprint 5).

**Non-goals:** any consensus payload/inscription/vault/lease operation; mutable metadata or rotatable content-authority field in v1; full media in consensus state; pairing/KZG/BLS/drand retention or Orchard/Halo2 ownership; plain IPFS/Arweave as a retention guarantee; encryption as ownership evidence; production/mainnet launch; unapproved legacy burn-first migration.

## 2. Frozen constants and canonical emitters

| Name | Frozen value / rule | Authority |
| --- | --- | --- |
| Profile ID | `pf.nft.pointer.v1`; profile version `1.0` | Proposed (S1); plan §2.2 |
| Artifact paths | `docs/specs/pq-nft-pointer-v1.md`; `docs/fixtures/nft-content-v1/`; `docs/evidence/pq-nft-pointer/`; `docs/runbooks/pq-nft-pointer/` | Proposed (S1); plan §4.1 freezes provisional paths |
| Envelope schema name / ID | `pf.nft.metadata.v1` / `400` | `crates/wallet_wasm/src/nft_signing.rs:31-34`; `docs/specs/message-protocol-v1.md:90-97` |
| Envelope kind | `CONTENT_KIND_NFT = 13` | `crates/wallet_wasm/src/nft_signing.rs:36`; `proto/postfiat/message/v1/message.proto:35` |
| Visibility | `VISIBILITY_PUBLIC = 1` | `crates/wallet_wasm/src/nft_signing.rs:37`; `proto/postfiat/message/v1/message.proto:65-73` |
| Body encoding / cipher suite | `BODY_ENCODING_PROTOBUF = 1` / `CIPHER_SUITE_NONE = 1` | `crates/wallet_wasm/src/nft_signing.rs:38-39`; `proto/postfiat/message/v1/message.proto:75-106` |
| Signature algorithm | `SIGNATURE_ALGORITHM_ML_DSA_65 = 1`; public key 1,952 bytes; signature 3,309 bytes | `crates/wallet_wasm/src/nft_signing.rs:40`; `proto/postfiat/message/v1/message.proto:86-93`; `docs/specs/message-protocol-v1.md:239-244` |
| Envelope signing domain | ASCII `postfiat-l1-v2/message-envelope/v1`, also used as the ML-DSA verification context | `crates/wallet_wasm/src/nft_signing.rs:28,228-253,892-895`; `docs/specs/nft-v1.md:488-499`; `docs/specs/message-protocol-v1.md:245-251` |
| Signing preimage | `domain || 0x00 || BE32(version) || BE32(len(H)) || H || BE32(len(E)) || E || BE32(len(B)) || B` | `crates/wallet_wasm/src/nft_signing.rs:228-253`; `docs/specs/message-protocol-v1.md:222-237` |
| Envelope byte ceiling | `1,048,576` bytes inclusive | `crates/wallet_wasm/src/nft_signing.rs:41,842-844`; `docs/specs/message-protocol-v1.md:213` |
| Anchor metadata_hash | exactly 48 bytes = 96 lowercase hex characters; `SHA3-384(raw_envelope_bytes)` | `docs/specs/nft-v1.md:188,501`; `proto/postfiat/nft/v1/metadata.proto:123-131`; `crates/wallet_wasm/src/nft_signing.rs:202-205,845-851` |
| CIDv1 raw locator | 36 bytes `01 55 12 20 || SHA-256(raw_bytes)`; multibase `b || base32lower_unpadded(cid_bin)`; URI `ipfs://` followed by that multibase string | `docs/specs/message-protocol-v1.md:201-214`; `crates/wallet_wasm/src/nft_signing.rs:189-200`; `docs/specs/nft-v1.md:501` |
| Anchor URI ceiling | 256 bytes; profile canonical form is exactly 64 bytes (`ipfs://b` + 58 base32 characters) | `crates/types/src/core_chain.rs:380-382`; `docs/specs/nft-v1.md:189,501`; Proposed (S1) exact 64-byte canonical form |
| Legacy address derivation | `pf` + lowercase hex of first 20 bytes of `SHA3-384("postfiat.address.v1" || 0x00 || public_key)`; 42 characters | `docs/integrate/addresses-keys-signatures.md:11-22`; `docs/specs/message-protocol-v1.md:253-257` |
| NFT ID derivation | lowercase hex SHA3-384 with domain `postfiat.nft_id.v1` over the §2 template (`chain_id`, `issuer`, `collection_id_bytes`, `collection_id`, `serial`) | `crates/types/src/market_nav_asset_types.rs:1917-1934`; `docs/specs/nft-v1.md:65-75` |
| Native anchor bounds | collection ID ≤ 64 bytes; serial nonzero; flags only `TRANSFERABLE` `0x01` / `ISSUER_BURNABLE` `0x02`; collection flags only `TRANSFER_LOCKED` `0x01` / `BURN_LOCKED` `0x02`; hash hex cap 64 bytes at consensus | `crates/types/src/core_chain.rs:380-389`; `crates/types/src/market_nav_asset_types.rs:1867-1903`; `docs/specs/nft-v1.md:184-198` |
| Storage hint extension key | `pf.nft.storage.v1` in signed `NftMetadata.extensions`; descriptive JSON only | Proposed (S1); PD-01 |
| Private extension prefix | `pf.private.` | Proposed (S1); PD-08 |
| Provider profile schema ID | `pq-nft-pointer.provider-profile.v1` | Proposed (S1); historical legacy provider plumbing removed under revision 2026-12-27b |
| Error-code namespace | snake_case codes in §4; stable across Rust, Python, and API output | Proposed (S1) |

**One-hash rule:** `metadata_hash` is lowercase hex SHA3-384 over the complete raw signed envelope bytes. The CID is computed as a locator only and MUST NOT be accepted as a substitute for that SHA3-384 commitment. The hash helper `H(domain, bytes)` used for IDs and domain-separated hashing is not the metadata commitment rule.

## 3. Validation stages and trusted input

A verifier executes these stages in order. Stage failure yields a stable error code from §4 and a fail-closed result in §6.

| Stage | Inputs / checks | Rules |
| --- | --- | --- |
| 0 — trusted context | Approved chain ID and full genesis hash from trusted testnet configuration; chain/genesis-bound options; approved validator RPC identity; read receipts/state through the approved read path | A01, A02, A03, A04 |
| 1 — anchor and envelope commitment | Native `NftDefinition` shape, derived `nft_id`, exact `metadata_hash` shape, canonical `metadata_uri` shape | A02–A07 |
| 2 — raw envelope | Fetch original bytes; enforce size ceiling; strict canonical protobuf parse; envelope fields, algorithm, signature context, header fields, sender/issuer binding; compare SHA3-384 digest and CID locator to anchor | E01–E12, A05–A07 |
| 3 — body | Strict canonical `NftMetadata` parse; schema version, name, enums, origin exclusion, image/media/collection/extensions/storage-hint/prompt-digest rules; required asset set coverage | B01–B13 |
| 4 — asset bytes | Fetch original asset bytes from any mirror/provider/archive; verify exact length, CIDv1 SHA-256 locator, and SHA3-384 digest for every required asset before setting `assets_verified` | V01 |
| 5 — output and lifecycle | Emit separate evidence fields with timestamps; apply classification/read-only legacy behavior; never use provider JSON for title or availability inference | V02–V07 |

**Zero re-serialization:** verifiers MUST retain the received raw block and original `header_bytes`, `encryption_header_bytes`, and `body_bytes`; signature and hash checks run on those bytes before nested decoding. Never rebuild signed fields from decoded objects for signature or digest verification (`docs/specs/message-protocol-v1.md:77-81`; `proto/postfiat/message/v1/message.proto:337-350`).

**Trusted context binding:** `MessageHeader` carries `chain_id` (field 2) but no `genesis_hash` field (`proto/postfiat/message/v1/message.proto:311-335`). PD-03 therefore binds the envelope to chain and genesis as follows: (1) verifier configuration pins `chain_id` and the full trusted `genesis_hash` from approved testnet configuration; (2) `header.chain_id` MUST equal that trusted `chain_id`; (3) the anchor MUST be read from an approved validator/RPC with that same trusted chain/genesis context and confirmed finality; (4) the same envelope bytes verified under a different trusted genesis context MUST fail A01 even if `chain_id` text collides. This is an explicit profile precondition, not an envelope wire field.

## 4. Rule catalog

### 4.1 Anchor and context rules (A)

| Rule | Requirement | Authority | Stable error code |
| --- | --- | --- | --- |
| **A01** | Chain/genesis context MUST pin trusted chain ID and full genesis hash; approved validator read path and confirmed receipt/state context required; wrong/unknown context is fail-closed. | Proposed (S1); `docs/architecture/overview.md:42-50`; `docs/rpc/overview.md:12-16` | `context_untrusted` |
| **A02** | Anchor MUST be a valid `NftDefinition`: nonblank issuer/owner; collection ID required text ≤ 64 bytes; serial nonzero; flags only `TRANSFERABLE`/`ISSUER_BURNABLE`; collection flags only `TRANSFER_LOCKED`/`BURN_LOCKED`; `issuer_transfer_fee` is `u64`; burned is boolean; `nft_id` is 96 lowercase hex characters. | `crates/types/src/core_chain.rs:380-389`; `crates/types/src/market_nav_asset_types.rs:1867-1903`; `docs/specs/nft-v1.md:184-198` | `anchor_definition_invalid` |
| **A03** | `anchor.nft_id` MUST equal the §2-derived ID from trusted `chain_id`, anchor `issuer`, `collection_id`, and `serial`; mismatch rejects. | `crates/types/src/market_nav_asset_types.rs:1905-1934`; `docs/specs/nft-v1.md:65-75` | `anchor_nft_id_mismatch` |
| **A04** | `anchor.metadata_hash` MUST be exactly 96 lowercase hex characters = 48 bytes; any other length, uppercase/non-hex, or empty rejects. | `docs/specs/nft-v1.md:188`; `crates/types/src/market_nav_asset_types.rs:1886-1890`; Proposed (S1) exact lowercase 96 | `anchor_metadata_hash_shape` |
| **A05** | `anchor.metadata_uri` MUST be canonical `ipfs://` plus `b` + unpadded lowercase base32 of the 36-byte CIDv1 raw SHA-256 locator of exactly the raw envelope bytes; byte length ≤ 256; no query, fragment, path suffix, alternate gateway URL, uppercase padded base32, or CIDv0; anchor URI equals the computed locator. | `docs/specs/nft-v1.md:189,501`; `docs/specs/message-protocol-v1.md:201-214`; `crates/wallet_wasm/src/nft_signing.rs:189-200`; Proposed (S1) canonical-only | `anchor_metadata_uri_invalid` |
| **A06** | `anchor.metadata_hash` MUST equal lowercase hex `SHA3-384(raw_envelope_bytes)` over the complete original signed envelope; compare raw bytes without re-serialization. | `docs/specs/nft-v1.md:501`; `proto/postfiat/nft/v1/metadata.proto:123-131`; `crates/wallet_wasm/src/nft_signing.rs:845-851` | `metadata_hash_mismatch` |
| **A07** | The CIDv1 raw SHA-256 identifier is a locator only and MUST NOT replace the SHA3-384 metadata/asset integrity commitment. Profile-v1 rejects any SHA2-256 `ContentHash` as PQ asset integrity; CID must have the canonical 36-byte prefix `01 55 12 20` and a matching multibase string. | `docs/specs/message-protocol-v1.md:201-214`; `docs/specs/nft-v1.md:501`; Proposed (S1); PD-02 | `pq_digest_locator_conflated` |

### 4.2 Signed envelope and header rules (E)

| Rule | Requirement | Authority | Stable error code |
| --- | --- | --- | --- |
| **E01** | Envelope byte length MUST be `1 <= len <= 1,048,576` inclusive; empty and 1,048,577 reject. | `crates/wallet_wasm/src/nft_signing.rs:41,842-844`; `docs/specs/message-protocol-v1.md:213`; `docs/specs/nft-v1.md:497` | `envelope_size_out_of_bounds` |
| **E02** | Envelope MUST be strict canonical proto3: fields 1–7 with exact wire types, ascending known field order, minimal varints and lengths, repeated elements in order, no unknown fields, no duplicate singular fields, no truncated fields, no unsupported wire types, no trailing bytes. | `docs/specs/message-protocol-v1.md:44-59,77-81`; `crates/wallet_wasm/src/nft_signing.rs:122-163,277-302`; Proposed (S1) strict unknown/duplicate rejection (the existing Rust helper skips unknown envelope fields at `:874`) | `envelope_noncanonical_protobuf` |
| **E03** | Envelope `version` MUST equal `1`. | `crates/wallet_wasm/src/nft_signing.rs:877-879`; `proto/postfiat/message/v1/message.proto:343-345` | `envelope_version_unsupported` |
| **E04** | Envelope `signature_algorithm` MUST equal `SIGNATURE_ALGORITHM_ML_DSA_65 = 1`; ML-DSA-87 or any other value rejects in v1. | `crates/wallet_wasm/src/nft_signing.rs:883-885`; `proto/postfiat/message/v1/message.proto:86-93`; `docs/specs/message-protocol-v1.md:239-244`; Proposed (S1) PD-03 | `signature_algorithm_unsupported` |
| **E05** | `sender_pubkey` MUST be exactly 1,952 bytes; `signature` MUST be exactly 3,309 bytes; `header_bytes` and `body_bytes` MUST be nonempty. | `proto/postfiat/message/v1/message.proto:89-92,354-357`; `docs/specs/message-protocol-v1.md:239-244`; `docs/integrate/addresses-keys-signatures.md:13-18` | `signature_material_length_invalid` |
| **E06** | `encryption_header_bytes` MUST be empty for a public envelope, header visibility MUST be public, and cipher suite MUST be `CIPHER_SUITE_NONE = 1`. Private/sealed encrypted envelopes are not profile-v1 anchors. | `crates/wallet_wasm/src/nft_signing.rs:269-271,880-882`; `proto/postfiat/message/v1/message.proto:348-351`; `docs/specs/message-protocol-v1.md:111-130` | `public_envelope_encryption_header_present` |
| **E07** | Signature MUST verify over the exact §2 preimage using the declared 1,952-byte ML-DSA-65 public key with verification context equal to ASCII `postfiat-l1-v2/message-envelope/v1` (not the generic empty context). | `docs/specs/nft-v1.md:488-499`; `docs/specs/message-protocol-v1.md:222-251`; `crates/wallet_wasm/src/nft_signing.rs:228-253,892-895`; Proposed (S1) context binding | `envelope_signature_invalid` |
| **E08** | `header_bytes` MUST be strict canonical `MessageHeader` proto3 containing fields 1–10 only; tags 11–17 (`task_id`, `thread_id`, `context_id`, `reply_to_cid`, `payment_ref`, `x402_receipt`, `sender_key_epoch`) MUST be absent/zero; no unknown or duplicate singular fields; ascending minimal wire encoding. | `proto/postfiat/message/v1/message.proto:311-335`; `docs/specs/message-protocol-v1.md:61-70`; `crates/wallet_wasm/src/nft_signing.rs:255-275,901-930`; Proposed (S1) absence/rejection of tags 11–17 | `header_noncanonical_protobuf` |
| **E09** | Header fields MUST satisfy: `protocol_version=1`; `schema_name="pf.nft.metadata.v1"`; `schema_id=400`; `kind=13`; `visibility=1`; `body_encoding=1`; `cipher_suite=1`; `created_at_unix_ms > 0`; `sender_account` is nonempty legacy account text. | `crates/wallet_wasm/src/nft_signing.rs:31-41,255-275,920-930`; `docs/specs/nft-v1.md:490`; Proposed (S1) `created_at_unix_ms > 0` | `header_field_mismatch` |
| **E10** | `header.chain_id` MUST equal the trusted chain ID pinned by the verifier context; a well-formed envelope bound to another chain rejects. | `proto/postfiat/message/v1/message.proto:314`; `crates/wallet_wasm/src/nft_signing.rs:265`; Proposed (S1) PD-03 | `header_chain_mismatch` |
| **E11** | Address derived from `sender_pubkey` by the §2 legacy ML-DSA-65 address formula MUST equal `header.sender_account` and MUST equal `anchor.issuer`. | `proto/postfiat/nft/v1/metadata.proto:130-131`; `docs/specs/nft-v1.md:503`; `docs/specs/message-protocol-v1.md:253-257`; `crates/wallet_wasm/src/nft_signing.rs:886-891,928-930` | `sender_issuer_mismatch` |
| **E12** | Profile v1 accepts legacy ML-DSA-65 accounts only. `sender_key_epoch` MUST be absent/zero; no Option D root authority, ML-DSA-87 appointment, rotation epoch, or root-profile signature is accepted. | `docs/specs/message-protocol-v1.md:239-278`; `proto/postfiat/message/v1/message.proto:332-334`; `docs/specs/nft-v1.md:499`; Proposed (S1) PD-03 root deferred to v2 | `root_profile_not_allowed_v1` |

### 4.3 Metadata body and asset commitment rules (B)

| Rule | Requirement | Authority | Stable error code |
| --- | --- | --- | --- |
| **B01** | `body_bytes` MUST be strict canonical `NftMetadata` proto3: `schema_version=1`; fields 1–14 only; ascending known order; repeated fields in original order; string map entries sorted by UTF-8 key bytes; minimal varints/lengths; no unknown/duplicate fields; no trailing bytes; exact deterministic re-encoding equals `body_bytes`. | `crates/wallet_wasm/src/nft_signing.rs:105-115,538-580`; `docs/specs/message-protocol-v1.md:44-59`; `proto/postfiat/nft/v1/metadata.proto:132-153`; Proposed (S1) strict re-encode equality | `body_noncanonical_protobuf` |
| **B02** | `name` MUST be nonblank trimmed UTF-8, without leading/trailing whitespace or control characters, ≤ 256 UTF-8 bytes; all text fields MUST be valid UTF-8; optional text fields MAY be empty within their field rule. | `crates/wallet_wasm/src/nft_signing.rs:542-544`; `docs/specs/nft-v1.md:47-51`; Proposed (S1) explicit trim/control/UTF-8 enforcement | `body_name_invalid` |
| **B03** | Enum fields MUST be known defined values; `MediaRole` MUST be 1–6; any boolean wire field MUST encode 0 or 1; `HashAlgorithm` is governed by B07; unknown enum values reject. | `proto/postfiat/nft/v1/metadata.proto:27-46,48-70`; Proposed (S1) strict enum/bool domain | `body_enum_invalid` |
| **B04** | `OriginProvenance` field 13 MUST be absent in profile-v1. A valid legacy envelope carrying origin is classified `legacy-limited` for Sprint 5 migration handling and is never verified as a freshly minted profile-v1 anchor and never rewrite-logged. | `proto/postfiat/nft/v1/metadata.proto:149-150`; `docs/specs/nft-v1.md:517-544`; Proposed (S1) fresh-profile exclusion; PD-06 | `origin_not_profile_v1` |
| **B05** | `image` MUST be present and nonblank canonical `ipfs://` CIDv1 raw URI; `image_cid` MUST be present; its `cid_bin` MUST be 36 canonical bytes with prefix `01 55 12 20`, its multibase display string MUST match `b` + unpadded lowercase base32 of `cid_bin`, its `byte_length > 0`, and `image` MUST equal the canonical CID URI of `image_cid`. | `proto/postfiat/nft/v1/metadata.proto:137-139`; `docs/specs/message-protocol-v1.md:201-214`; Proposed (S1) presence/consistency | `primary_image_invalid` |
| **B06** | Every `MediaAttachment` MUST use a known role 1–6. A **required** media attachment is any entry with `encrypted=false` and `role != MEDIA_ROLE_ENCRYPTED_PROMPT (6)`; each MUST carry a canonical `ipfs://` URI with consistent 36-byte CIDv1 locator, `byte_length > 0`, and exactly 48-byte `sha3_384_digest`. An **encrypted/private** entry (`encrypted=true` or `role=6`) is excluded from the public required integrity set; any URI, CID, or digest it supplies MUST still be structurally canonical and digest length 48 bytes if present. | `proto/postfiat/nft/v1/metadata.proto:36-46,56-70`; plan §2.4 required-asset definition; `docs/specs/message-protocol-v1.md:201-214`; Proposed (S1) encrypted exclusion and field validation | `media_attachment_invalid` |
| **B07** | Every `ContentHash` MUST have `uri` canonical `ipfs://` CIDv1 raw URI, `algorithm=HASH_ALGORITHM_SHA3_384 (1)`, `digest` exactly 48 bytes, and `byte_length > 0`; duplicate `uri` entries reject; any `algorithm=HASH_ALGORITHM_SHA2_256 (2)` or 32-byte SHA2 digest MUST reject as non-PQ profile-v1 integrity. | `proto/postfiat/nft/v1/metadata.proto:27-34,48-54`; plan §2.4; `docs/specs/nft-v1.md:501`; Proposed (S1) strict algorithm/duplicate rule; PD-02 | `content_hash_invalid` |
| **B08** | Required asset coverage: every required asset (primary image plus every non-encrypted media entry) MUST have exactly one matching `ContentHash` with the same canonical URI; the `ContentHash.digest` MUST equal that asset's signed digest (for media, `media.sha3_384_digest`; for image, the matching record) and `ContentHash.byte_length` MUST equal the asset's `byte_length` (image: `image_cid.byte_length`). Every `ContentHash` MUST resolve to an existing image or media URI; no orphan records; encrypted assets are not required but if covered their record follows B07 and is private in projection. | Plan §2.4 required-asset rule; `proto/postfiat/nft/v1/metadata.proto:132-153`; Proposed (S1) set equality/no-orphan/no-duplicate mapping | `required_asset_hash_missing` |
| **B09** | If `collection` is present, `collection_id` and `issuer_account` MUST be nonblank; `collection.issuer_account` MUST equal anchor `issuer`; `collection.collection_id` MUST equal anchor `collection_id`; else reject. | `proto/postfiat/nft/v1/metadata.proto:79-89`; `crates/wallet_wasm/src/nft_signing.rs:709-716`; Proposed (S1) anchor binding | `collection_binding_mismatch` |
| **B10** | `extensions` wire entries MUST be canonical sorted by UTF-8 key bytes, nonempty keys/values per proto canonical emission, no duplicate keys; keys prefixed `pf.private.` are private and MUST be omitted from the default public projection; all other extension keys are public signed metadata with no authority semantics. | `docs/specs/message-protocol-v1.md:53-55`; `crates/wallet_wasm/src/nft_signing.rs:105-115,578`; `proto/postfiat/nft/v1/metadata.proto:151-152`; Proposed (S1) private namespace; PD-08 | `extensions_noncanonical` |
| **B11** | `pf.nft.storage.v1` extension, if present, MUST be ≤ 4,096 UTF-8 bytes and exactly canonical RFC 8785 JSON matching §7; unknown keys, duplicate JSON keys, floats, trailing data, or `v != 1` reject; absence is valid; the hint is strictly descriptive and never authority. | Proposed (S1); PD-01 | `storage_hint_invalid` |
| **B12** | `prompt_digest` field 10, if present, MUST be exactly 48 bytes; it is not required to have a `ContentHash` record; it MUST be omitted from the default public projection and never used as ownership or public asset integrity proof. | `proto/postfiat/nft/v1/metadata.proto:145-146`; `crates/wallet_wasm/src/nft_signing.rs:565-572`; Proposed (S1) PD-08 | `prompt_digest_invalid` |
| **B13** | Default public projection MUST omit `prompt_digest`, every media entry with `encrypted=true` or `role=6`, every `ContentHash` whose URI references a private media asset, and every extension key starting `pf.private.`; omit entries entirely without counts/derived digests; all other signed metadata is public. Raw public envelope bytes remain public on the content-addressed network. | Proposed (S1); PD-08 | `private_projection_violation` |

### 4.4 Verification, evidence, and lifecycle rules (V)

| Rule | Requirement | Authority | Stable error code |
| --- | --- | --- | --- |
| **V01** | Asset and envelope content verification MUST fetch original bytes by CID from any mirror/provider/archive, then recompute exact byte length, CIDv1 SHA-256 locator, and SHA3-384 digest for metadata and every required asset before setting `metadata_verified` / `assets_verified`; missing, shortened, altered, or wrong-CID bytes fail closed. | Plan §2.3–2.4; `docs/specs/message-protocol-v1.md:14-20`; Proposed (S1) | `content_verification_failed` |
| **V02** | Output MUST expose separate evidence fields — `ownership_verified`, `metadata_verified`, `assets_verified`, `availability_observed` — with timestamps/sources; ownership comes only from approved validator ledger state plus confirmed mint/transfer/offer receipts; provider JSON/keywords never supply title; resolver recomputes checks client-side or with the pinned verifier library. | Proposed (S1); PD-05/PD-07; `docs/rpc/overview.md:12-16`; trust-boundary table in plan §2.4 | `evidence_field_separation_violation` |
| **V03** | Every availability observation MUST record timestamp, source/provider, success/failure, and digest-check result; missing or tampered content is an explicit unavailable/fail-closed state; never infer availability from ownership; no UI uses `permanent`, `consensus-guaranteed`, or unverified retention claims. | Proposed (S1); PD-05; plan §2.5 | `availability_evidence_invalid` |
| **V04** | Native transfer changes only `owner` and offer state; mint freezes `metadata_hash`, `metadata_uri`, flags, collection flags and fee; burn removes live title and resolver marks `no_live_title` without fabricating new state or promising deletion from copies; no operation updates anchor metadata; issuer mints a new/companion token for changes; no mutable metadata or rotatable content-authority in v1. | `docs/specs/nft-v1.md:194,210,218,625-626`; `crates/types/src/market_nav_asset_types.rs:1816-1835`; Proposed (S1) no authority rotation v1 | `lifecycle_mutation_forbidden` |
| **V05** | Existing v1 anchors preserve state, owner, and envelope read-only; conforming tokens may be classified/re-verified; nonconforming tokens are labeled `legacy-limited` with a reason and never rewritten or verified as profile-v1 PQ asset integrity; SHA2-256 `ContentHash` or missing required asset hashes are `legacy-limited`, not auto-upgraded. | Plan §2.4 and §3.1; `docs/specs/nft-v1.md:188,625-626`; Proposed (S1) | `legacy_profile_limited` |
| **V06** | Consensus does not fetch the URI or inspect scheme/envelope. Availability is operated/contracted; the availability controller cannot change or prove consensus ownership; profile outputs MUST NOT claim protocol permanence or unverified retention. Public/mainnet requirements remain governed by the public-launch boundary. | `docs/specs/nft-v1.md:189,625-626`; `docs/security/public-launch-boundary.md:21-42`; `docs/architecture/overview.md:42-50`; Proposed (S1) | `availability_claim_overstated` |
| **V07** | Default wallet mint path refuses to mint unless external pre-mint evidence records two independent provider acknowledgments (distinct legal/control/network domains, not two accounts of one provider) plus a creator archive copy of the envelope and every asset; that evidence lives outside consensus and never substitutes for title; implementation gate Sprint 3/Sprint 4. | Proposed (S1); PD-04; plan §2.3 step 4 and §2.5; `docs/specs/nft-v1.md:189` | `premint_storage_gate_unsatisfied` |

## 5. Validation precedence and deterministic error selection

When multiple faults coexist, the first matching stage/rule in the order below is the primary stable error code; implementations MAY include additional detail fields but MUST preserve this precedence in Rust/Python parity tests.

1. Stage 0 context: A01.
2. Stage 1 anchor definition: A02, A03, A04, A05.
3. Stage 2 raw envelope structure: E01, E02, E03, E04, E05, E06, E08, then signature verification E07, then E09, E10, E11, E12.
4. Stage 2 anchor commitment equality: A06, A07, A05 locator equality.
5. Stage 3 body structure: B01; then B02, B03; then B04, B05, B06, B07, B08, B09, B10, B11, B12.
6. Stage 4 content bytes: V01.
7. Stage 5 output/lifecycle: V02–V07 (classified as fail-closed evidence flags or policy/fixture violations, not alternative envelope acceptance).

A token retrieving an unavailable envelope, or an envelope failing signature or hash equality against the anchor, is a fail-closed content/tamper result, not `legacy-limited`. `legacy-limited` is reserved for an existing v1 anchor whose signed envelope passes signature verification and legacy shape, but fails profile-v1 modernization (metadata hash length ≠ 48 bytes in the legacy lower-hex anchor format, noncanonical legacy URI ≤ 256 bytes, SHA2-256 ContentHash, missing required ContentHash coverage, or legacy OriginProvenance present). In all cases anchors are never rewritten and existing ownership reads remain authoritative.

## 6. Evidence output vocabulary and classification

The read model returns separate fields; it never collapses them into a single verified badge:

| Field | True only when | Never implies |
| --- | --- | --- |
| `ownership_verified` | Approved validator chain/genesis context matches; a live anchor exists; confirmed mint/transfer/offer receipt finality and ledger `owner` agrees; required signatures/state checks pass | metadata authorship, asset integrity, availability |
| `metadata_verified` | Raw envelope bytes are available and A06/A05/A07 CID+hash+signature+header+body structural rules pass | ownership, asset integrity, retention |
| `assets_verified` | Every required asset bytes fetched and B05/B06/B08 content checks plus V01 digest/byte-length/CID checks pass | ownership, availability |
| `availability_observed` | Observation record has timestamp, source/provider, success/failure, and digest-check result for the relevant bytes; not a promise | future retention, title, protocol guarantee |

**Classification precedence for a live anchor:**

1. `no_live_title` — burned or absent live token; availability/copies remain separate evidence.
2. `fail_closed_tamper_or_missing` — anchor/envelope mismatch, invalid signature, malformed bytes, wrong chain/genesis context, missing content, or failed asset digest/length/CID; all verified fields stay false/unverified.
3. `legacy-limited` — existing v1 anchor with valid legacy signed envelope but one or more legacy markers listed in §5; read-only, reason recorded, never auto-upgraded.
4. `profile_v1` — anchor/envelope passes Stage 0–3; asset bytes pass V01; separate evidence fields reflect lifecycle and availability. Transfer preserves all anchor commitments and raw envelope bytes; burn marks `no_live_title`.

## 7. `pf.nft.storage.v1` descriptive hint (PD-01)

The optional extension value is a single UTF-8 string containing canonical RFC 8785 JSON. Its exact allowed object keys are a subset of:

| Key | Type and rules |
| --- | --- |
| `creator_archive` | Optional boolean. |
| `policy_uri` | Optional canonical `ipfs://` CIDv1 raw URI for a signed policy/SLA document; descriptive only. |
| `providers` | Optional array of 0–8 unique nonempty UTF-8 strings, each ≤ 128 bytes; provider identifiers only, never API tokens/credentials or ownership claims. |
| `retention_hint` | Optional UTF-8 string ≤ 256 bytes; human-readable descriptive hint, never a guarantee. |
| `v` | **Required** integer exactly `1`. |

Serialization MUST be RFC 8785 canonical JSON (UTF-8, sorted keys, shortest numbers, no insignificant whitespace), parsed without duplicate keys or trailing data, and re-serialized byte-identical to the stored string. Total value byte length MUST be ≤ 4,096. Unknown keys, floats, arrays of objects, credentials, or authority claims reject. Absence is valid and means no hint. The hint MUST NOT affect ownership, metadata verification, asset verification, availability, or pre-mint gate outcomes; any provider/retention evidence is recorded separately outside consensus (V07).

## 8. Default public projection and privacy (PD-08)

The public index/API projection removes private entries entirely before serialization: `prompt_digest`; every media entry with `encrypted=true` or `role=6`; every `ContentHash` whose URI matches a private media entry; every extension entry whose key begins `pf.private.`. Do not replace removed entries with counts, hashes, or existence markers. All remaining signed metadata is public. The raw envelope is stored as a public IPFS block and its bytes remain available to anyone who fetches the CID; projection suppression is an API/UI policy, not confidentiality, and encryption alone never establishes ownership.

## 9. Frozen interfaces for subsequent sprints

- **S2 Rust:** crate directory `crates/nft_content`, package `postfiat-nft-content`; expose `encode_metadata_body`, `sign_metadata_envelope`, `verify_profile_v1`, `classify_legacy_v1`, and canonical constants `PROFILE_ID`, `PROFILE_VERSION`, `STORAGE_HINT_KEY`, error-code table. Uses existing `wallet_wasm` helpers for envelope bytes, ML-DSA-65, SHA3-384 and CIDv1; adds semantic body/asset validation.
- **S2 Python:** module `python/postfiat_rpc/nft_content.py`; byte-identical outputs and error codes for the same API names.
- **S2 vectors:** `docs/fixtures/nft-content-v1/` with deterministic corpus, matrix in `vector-matrix.json`, planned minimum ≥ 40 vectors (≥ 12 valid, ≥ 28 negative) plus mutation/fuzz harness.
- **S3 storage (historical Sprint-1 interface; superseded by revision 2026-12-27b):** legacy working service `pft-nft-store` with two provider adapters and creator archive; provider profile schema `pq-nft-pointer.provider-profile.v1`; profile templates/probe tooling removed from active pack. StoreNet S3 interfaces/PD-11/PD-15 supersede this in revision record; anchor profile unchanged.
- **S4 resolver:** exposes the §6 fields, timestamps, and classification; `pf.nft.storage.v1` remains ignored for title/integrity/availability.
- **S5 classifier/migration:** B04/B07/V05 legacy-limited handling, origin migration scope, burn-first guard.
- **S6 review:** threat model finalized; fuzz/static/dependency/supply-chain/secret scans; independent review signature; no production audit claim.

## 10. Decision crosswalk

| PD | Decision frozen | Rules implementing |
| --- | --- | --- |
| PD-01 | Optional descriptive `pf.nft.storage.v1` signed extension | B10, B11, V07 |
| PD-02 | SHA3-384 48 B integrity; CIDv1 raw SHA-256 locator only; no SHA2 ContentHash | A06, A07, B05–B08 |
| PD-03 | ML-DSA-65 only; trusted chain/genesis header binding; root/Option D deferred | A01, E04, E07, E10–E12 |
| PD-04 | Pre-mint two independent providers + creator archive gate | V07 |
| PD-05 | Separate collector evidence vocabulary; fail closed | V02, V03 |
| PD-06 | Pin-only launch provenance; burn-first parked | B04, V04, V05 |
| PD-07 | Approved validator RPC + receipt/state checks as sole title path | A01, V02 |
| PD-08 | Omit encrypted prompt/digest, encrypted media, `pf.private.` extensions from default public projection | B06, B10, B12, B13 |

## 11. Verification checklist for this specification

- Every rule row maps to a source line at `81ce9a9` or is explicitly labeled **Proposed (S1)**.
- No unresolved placeholder exists in the profile rule catalog; decisions PD-01–PD-08 are signed in the prototype log.
- Rule IDs and stable error codes are frozen and cross-referenced to the planned `docs/fixtures/nft-content-v1/vector-matrix.json` and Sprint 2 corpus.
- Known limits that this profile does not solve: consensus does not fetch or verify URI bytes; storage durability is operational/contractual; legacy burn-first cannot run while `nft_scaling_v1` is active/unknown; testnet-1 activation and live minting remain subject to the Sprint 1 preflight recapture in the evidence folder.
