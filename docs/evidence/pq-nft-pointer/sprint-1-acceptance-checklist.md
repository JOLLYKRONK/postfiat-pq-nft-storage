# Sprint 1 Acceptance Checklist — 2026-12-28 UTC (Revision 2026-12-27b Aligned)

**Date:** 2026-12-28 UTC; revision alignment 2026-12-27b  
**Plan reference:** Sprint 1 — Specification freeze and prototype decisions (20 PD; completed/frozen anchor baseline), plan §4.3; revision 2026-12-27b §2.7 PD-09–PD-15 and §4.3 S1–S8.  
**Scope:** controlled-testnet planning only; no production/mainnet/real-value custody/external-audit claim.  
**Owner sign-off:** jolly, typed approval recorded in prototype decision log; no cryptographic signature required by owner.

**Overall status:** Sprint 1 anchor/profile deliverables are **complete/frozen** under jolly direction to proceed without public testnet-1 RPC. Under revision **2026-12-27b**, the storage layer below the anchor is amended to PQ StoreNet and new PD-09–PD-15 are opened; the legacy two-provider IPFS probe/tooling was **cut/removed from the active pack**. **Open/pending items are not falsely marked passed:** (1) live testnet-1 preflight observation pending approved endpoint; (2) StoreNet sidecar/PDP/escrow/retrieval/weekly-UNL-grade implementation evidence is pending S2–S4; (3) PD-09–PD-15 are open, not closed.

## 1. Sprint 1 deliverable acceptance (anchor baseline preserved + revision addendum)

| Planned deliverable | Evidence path | Status |
| --- | --- | --- |
| Decision record for Option A and rejection record for B/C | `docs/evidence/pq-nft-pointer/decision-record-2026-12-28.md`; `rejection-record-options-b-c.md`; `revision-record-2026-12-27b.md` | **PASS** — Option A anchor approved; B/C + exclusions rejected; revision storage-layer amendment recorded; Option C still parked under validity condition. |
| Profile v1.0 validation specification | `docs/specs/pq-nft-pointer-v1.md` | **PASS** — frozen; 39 rules (A/E/B/V); every rule source-mapped or explicit Proposed (S1); stable error codes/precedence; anchor rule text unchanged; owner attribution updated to jolly. |
| Threat model | `docs/evidence/pq-nft-pointer/threat-model-v0.1.md`; `threat-model-v0.2.md` | **PASS (draft baseline + revision addendum)** — v0.1 T01–T34 anchor baseline retained; v0.2 adds T35–T47 StoreNet/sidecar/escrow/UNL-grade/retrieval/alias; S6 finalizes. |
| Test-vector matrix owner/fixture list (anchor) | `docs/fixtures/nft-content-v1/vector-matrix.json`, `.md` | **PASS (planned)** — 82 planned anchor vectors (14 valid + 68 negative), 13 scenarios, fixture list, owner roles, boundaries, fuzz plan; S2 materializes unchanged. |
| StoreNet planned vector annex | `docs/fixtures/store-net-v1/README.md` | **PASS (planned placeholder only)** — S2 materializes ≥32 vectors (≥10 valid + ≥22 negative) + fuzz; PD-09 open; no StoreNet vector closure claimed. |
| Signed prototype-decision log for PD-01–PD-08 | `docs/evidence/pq-nft-pointer/prototype-decision-log-2026-12-28.md` | **PASS** — typed approval closed all eight at design level; PD-04 operative criterion superseded for StoreNet by PD-11/PD-15; implementation evidence gates remain tracked. |
| Revision storage-layer record + before/after change log | `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md` | **PASS (recorded)** — direction recorded; PD-09–PD-15 opened; legacy two-provider probe/PD-04 dispositions explicit; exit-gate status updated. |
| Testnet preflight recapture | `docs/evidence/pq-nft-pointer/testnet-preflight-recapture-2026-12-28.md`; `stale-devnet2-probe-2026-12-28.json` | **PARTIAL** — repository/handoff recaptured; findings 01–02/named public repo-role owners recorded; stale devnet-2 rejected; live chain/genesis/binary/validators/activation/minting pending approved endpoint. |

## 2. Sprint 1 acceptance tests from plan (anchor baseline, unchanged) + revision gates

| Acceptance test | Evidence / result | Status |
| --- | --- | --- |
| Every profile rule maps to a source line or explicit proposed rule | Profile §4 A01–A07, E01–E12, B01–B13, V01–V07 each has Authority column with repo path/line at `81ce9a9` or `Proposed (S1)`; source traceability §11 | **PASS** |
| No unresolved `TBD` in v1 validation | Profile spec contains no unresolved placeholder; rule catalog frozen; PD log sign-off; anchor matrix error codes fixed | **PASS** |
| Original two-provider candidates accept/retrieve pinned raw CIDv1 envelope | **REMOVED/CUT from active scope**: never run; no provider accounts/tokens/contracts; legacy tooling/handoff/runbook/selftest removed from pack under revision 2026-12-27b. Not a StoreNet admission gate; no claim passed. | **CUT FROM CRITICAL PATH; NOT CLAIMED PASSED** |
| StoreNet operator/PDP/escrow/retrieval/weekly-UNL-grade acceptance (revised) | Revision record §3 PD-09–PD-15; planned StoreNet vectors placeholder; S2–S4 implementation pending | **OPEN/PENDING S2–S4 — NOT CLAIMED PASSED** |
| Testnet blockers 01–02 recorded with named fix owners | Preflight §3: Finding 01 queued mint ambiguity; Finding 02 report write failure; source fix PR #842 merge `5191f587...` (ancestor of `81ce9a9`, after r15 lineage `d288ff67`); Task Node PR #568 open; named repo-role fix owner **goodalexander** (public repo role); jolly for plan | **PASS** |
| Decisions PD-01–PD-03, PD-06, PD-07 closed or documented no-go | Prototype log: closed and typed-approved. PD-01 storage hint; PD-02 SHA3/CID split; PD-03 ML-DSA-65 chain/genesis binding; PD-06 pin-only/burn-first parked; PD-07 approved validator RPC title path | **PASS** |
| Revision decisions PD-09–PD-15 opened/tracked before close dates | Revision record §3; plan revision §2.7 | **OPEN (recorded), not closed** |

## 3. Exit gate status and carry-forward under revision 2026-12-27b

Sprint 1 exit gate from original plan: "Profile rules and PDs frozen; provider probes pass." Revision cuts the legacy IPFS provider probe/tooling from active scope and moves StoreNet admission/proof/escrow/grade evidence to S2–S4 PD-09–PD-15. Current revised result:

| Exit component | Status | Owner / next step |
| --- | --- | --- |
| Anchor/profile rules and PD-01–PD-08 frozen | **PASS** | typed sign-off recorded; owner attribution jolly. |
| Revision storage-layer direction recorded | **PASS (recorded)** | PQ StoreNet 1+4+2 direction; PD-09–PD-15 opened; no consensus op. |
| PD-09–PD-15 implementation closure | **PENDING S2–S4** | S2 closes PD-09/10; S3 closes PD-11/12/13/15; S4 closes PD-14; not claimed passed. |
| Original two-provider IPFS provider probes/tooling | **CUT/REMOVED — NOT CLAIMED PASSED** | Never run; legacy tooling/handoff/provider docs removed from active pack; no provider accounts/tokens; StoreNet admission in S3. |
| StoreNet provider/PDP/escrow/retrieval/weekly-UNL-grade evidence | **PENDING S2–S4** | Build via revised plan S2–S4; creator archive + two independent operator/control domains or explicit gap; no IPFS critical path. |
| Testnet preflight live observation | **PENDING approved endpoint** | jolly/testnet developer supplies endpoint; run `testnet_preflight_capture.py`, add dated addendum; S7 minting gate findings 01–02 remain. |

**No-go policy:** Raising no-go for pending live testnet/provider/StoreNet evidence is honest; this pack does not claim the revised exit gate fully passed. Later-sprint gates (S2 verifier/vector parity, S3 StoreNet sidecar/PDP/escrow/grade, S4 fail-closed UX/retrieval, S5 migration/alias, S6 security, S7 live testnet, S8 final M8) remain governed by revised plan; `nft_scaling_v1`/activation not exposed; live NFT minting blocked pending findings 01–02 and Task Node gate. UNL expansion is jolly-stated roadmap, not observed live.

## 4. Sign-off

```text
ACCEPTED BY OWNER: jolly (jollydinger; typed approval; no cryptographic signature required per owner)
REVISION: 2026-12-27b aligned — anchor selection preserved; storage-layer amendment recorded; PD-09–PD-15 open; legacy IPFS probe/tooling removed
SCOPE: controlled-testnet planning only — no production/mainnet/real-value custody/external-audit claim
RECORDED: 2026-12-28 UTC / revision 2026-12-27b
OPEN ITEMS OWNED: live testnet-1 preflight (pending approved endpoint); PD-09–PD-15 implementation (S2–S4)
```

This checklist is not retroactively updated to claim open gates passed. Future dated addenda must link new evidence and manifest hashes.
