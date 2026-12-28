# Rejection Record — Options B and C, and Excluded Alternatives

**Date:** 2026-12-28 UTC; **Revision:** 2026-12-27b note appended  
**Owner:** jolly (jollydinger; typed approval)  
**Scope:** controlled-testnet planning only; no production/mainnet/audit claim.

This record closes the comparative selection from the 2026-12-27 decision plan and 2026-12-26 options memo. Option A anchor was selected; Options B and C are rejected for this plan. Rejection is a scope decision, not a claim that B/C are permanently impossible.

**Revision 2026-12-27b note:** the anchor selection stands, and the storage layer beneath Option A is amended to PQ StoreNet (off-chain hash-only PDP retention market + native-escrow rental/surety + operator retrieval/prepaid credits + opt-in validator sidecars + weekly Dynamic UNL storage-grade evidence). Option B remains rejected; Option C remains parked under the decision validity condition and is NOT used by revised StoreNet (no consensus lease/slash state). Off-chain StoreNet proofs/payment rail do not change this rejection.

## 1. Option B — PQ Inscription (commit–reveal + archival quorum): REJECTED

**Mechanism:** proposed typed commit/reveal; a small state commit holds content root, length, count, and profile; chunks live in block/batch history and archive-window bundles; consensus verifies payload signature/order/count/root/fee, while collectors also need archive-window proof.

**Rejection reasons:**

1. **Compatibility:** current NFT v1 fields cannot carry a payload of this class. B requires a new typed operation/state machine, quotas, DoS rules, fee/activation changes, and archive-window integration. Legacy memos cap at 512 bytes; batch cap is 1 MiB / 1,024 transactions. This is not compatible with Sprints 1–5 as scoped.
2. **Verifier burden:** highest across node, archive operator, wallet, and explorer. Consensus must verify payload signature/order/count/root/fee; collectors still need archive-window proofs; ordinary validators prune old payloads, so availability relies on Foundation or paid archive operators and replay/window correctness.
3. **Cost:** PFT per full signed payload byte (512 B quantum), signature-verification surcharge, state fee/reserve, plus archive disk/bandwidth; capacity bound by batch/block budgets. Source fixture is an example only, not a price quote.
4. **Implementation risk and readiness:** new consensus payload family, archive proof/verifier, quotas, fee/activation, and audit; requires governed protocol expansion without demonstrated demand. The target chain's `nft_scaling_v1`/activation gate is not exposed by status, and activation would be a separate governance/protocol track.
5. **Attack surface:** new consensus state machine, payload verifier, archive proof strength/correctness, replay/retention assumptions, and pruning/replay gaps. This exceeds Option A's attack surface without overcoming A's core advantage of correct signed metadata/asset commitments.

**Reviewer constraints preserved:** no production-readiness claim; approximate cost drivers only; explicit cryptographic assumptions; hash-only ≥ 384-bit digests; reject KZG/pairings, BLS/drand randomness, Orchard/Halo2 ownership; encryption alone never establishes ownership; source line refs and access dates; unverified facts marked.

## 2. Option C — PQ Vault (proof-of-possession retention lease): REJECTED for this plan

**Mechanism:** proposed vault/lease state holds root, manifest hash, provider slots, term, and bond; chunks stay off-chain; ledger-history challenge plus provider Merkle proof release escrow or slash.

**Rejection reasons:**

1. **Does not solve retrieval:** active lease proves possession only while active; provider exit, collusion, expiry, abandonment, or insufficient bond can still lose access; a bond cannot recreate unavailable bytes. Retrieval remains a separate contracted/operated system. Option A's revised off-chain StoreNet path (hash-only PDP retention + native-escrow rental/surety + operator retrieval/prepaid credits + creator archive) is simpler than a consensus lease/vault and addresses the actual availability requirement without new consensus state.
2. **Protocol complexity and risk:** requires a new state machine, challenge cadence, bond/payment/slash accounting, unpredictable randomness source, proof verifier, governance activation, and audit. Current v1 has no lease/challenge state.
3. **Security assumptions:** relies on unpredictable challenge generation, sound payment/bond/slashing incentives, provider liveness/retention, and proof-system correctness; pairing/KZG/drand-style assumptions are excluded by the hash-only posture, so a compliant design would require another hash-only proof/verifier not present in source.
4. **Cost:** recurring challenge transactions, provider storage and bond capital, retrieval contracts, development, and audit; not justified without demonstrated demand for consensus-enforced retention.
5. **Scope condition:** the prior options memo records no evidence that consensus-enforced retention is a hard product requirement. If Post Fiat later establishes that requirement, reopen Option C; until then, reject for the current controlled-testnet plan.

## 3. Excluded alternatives (all rejected)

| Alternative | Rejection basis |
| --- | --- |
| Full media in consensus state | State growth, fees/DoS, pruning; media stays off-chain in Option A. |
| KZG/pairing DA or drand-style retention | Reintroduces ECDLP/pairing assumptions; fails hash-only post-quantum posture. |
| Encryption alone as ownership security | Encryption gives confidentiality only, never authority/signature validity. |
| Plain IPFS/Arweave as a retention guarantee | Consensus never fetches or pins the URI; gateway/endowment/operator lapse remains; Arweave's authorization layer is RSA/ECDSA-based with no account delegation. |
| Orchard/Halo2 for ownership | Explicitly not post-quantum; excluded from ownership roots. |
| Mutable NFT metadata / rotatable content authority in v1 | Immutable v1 anchor rule; changes require a new/companion governed token/profile in a future version. |
| Unapproved legacy burn-first migration | Blocked under `nft_scaling_v1` for bit-63 serials; separate approved protocol-admission track required; S5 only implements pin-only provenance and safe dry-run refusal. |
| Production/mainnet/public-value launch in this plan | Out of scope; public-launch requirements remain governed by the upstream public-launch boundary. |

## 4. Closure

Option A anchor is approved for Sprints 1–8; revision 2026-12-27b amends only the storage layer beneath it to PQ StoreNet. Options B/C and exclusions remain closed for this plan. No open implementation work is assigned to B/C. The decision validity condition for reopening Option C is recorded in the decision record, revision record, and threat model v0.2.
