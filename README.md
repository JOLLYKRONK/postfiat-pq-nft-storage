# Post Fiat PQ NFT Storage — Sprint Plan and Sprint 1 Evidence Pack (Revision 2026-12-27b aligned)

**Repository contents (repo-root mirror):**
- `SPRINT-PLAN.md` — canonical post-quantum NFT storage sprint plan (Revision 2026-12-27b; Sprints 1–8).
- `docs/decisions/Post-Fiat-PQ-NFT-Storage-Architecture-Decision-2026-12-27b.md` — archived architecture decision record (Option A PQ Pointer anchor + PQ StoreNet storage-layer direction; rationale, scores, rejected alternatives).
- `docs/memos/Post-Fiat-Post-Quantum-NFT-Storage-Options-Memo-2026-12-26.md` — prior options research memo (decision input).
- `docs/specs/`, `docs/evidence/`, `docs/fixtures/`, `docs/runbooks/`, `docs/handoffs/`, `tools/` — Sprint 1 evidence pack (files mapped below).

**Implementation workflow (Sprint 2 onward):** code is developed in a fork of `postfiatorg/postfiatl1v2`; the final PR carries upstream-shaped implementation/docs only. This repo remains the canonical planning/evidence source. See `SPRINT-PLAN.md` §4.1.

**Date:** 2026-12-28 UTC; **Revision:** 2026-12-27b storage-layer alignment (revision record dated 2026-12-27)  
**Owner:** jolly (jollydinger; typed sign-off recorded in decisions)  
**Scope:** controlled-testnet planning only; not production/mainnet/real-value custody/external audit.  
**Pack root:** repo-relative mirror paths under `docs/...` and `tools/...`; upstream source checkout at evidence cut `81ce9a9` is read-only and untouched. All paths are pack-relative; no local usernames/absolute paths, hostnames, emails, account IDs or keys are recorded.

Sprint 1 of the Post Fiat post-quantum NFT sprint plan: **specification freeze and prototype decisions** (plan §4.3, 20 PD baseline). This pack was completed against the original plan and then aligned to **revision 2026-12-27b**: the frozen Option A PQ Pointer anchor/profile and PD-01–PD-08 remain intact, while the storage layer under that anchor is amended to **PQ StoreNet** (working name; agreed 1+4+2 package), new decisions **PD-09–PD-15** are opened, and the original two-provider IPFS probe/tooling is cut and removed from the active pack. The pack contains the frozen anchor profile, decision/rejection records, signed prototype-decision log, threat model v0.1 + v0.2 revision addendum, planned anchor/StoreNet test-vector matrices, testnet preflight recapture/capture tooling, revision record/change log, revision handoff, and updated acceptance checklist.

## Quick status

| Gate / deliverable | Status |
| --- | --- |
| Option A anchor selection + reject B/C | **APPROVED/FROZEN** (typed sign-off recorded); storage-layer revision recorded separately |
| PD-01–PD-08 recommendations | **CLOSED/frozen** at decision level; PD-04 operative pre-mint criterion superseded for StoreNet by PD-11/PD-15; historical text retained |
| PD-09–PD-15 (revision storage-layer decisions) | **OPEN**; close S2–S4; tracked in `revision-record-2026-12-27b.md`; not claimed closed |
| Profile `pf.nft.pointer.v1` v1.0 (39 rules, stable error codes) | **FROZEN**; anchor rule text/semantics unchanged; owner attribution updated to jolly |
| Threat model | **v0.1 baseline + v0.2 revision addendum** (StoreNet/sidecar/escrow/grade/retrieval/alias threats); S6 finalizes |
| Anchor test-vector matrix owner/fixture list | **PLANNED** 82 vectors (14 valid + 68 negative) + 13 scenarios + ≥10,000 fuzz for S2 materialization; unchanged |
| StoreNet test-vector matrix | **PLANNED PLACEHOLDER ONLY** in `docs/fixtures/store-net-v1/README.md`; PD-09 open; S2 adds ≥32 vectors (≥10 valid + ≥22 negative) + fuzz |
| Testnet preflight recapture | **PARTIAL** — repo/handoff + blockers/owners recorded; live chain/genesis/binary/validators/activation/minting pending approved endpoint (stale devnet-2 rejected) |
| Testnet preflight capture tooling offline selftest | **COMPLETE** — 2/2 tests pass; read-only loopback mock; no external credential/chain write |
| Legacy two-provider IPFS probe/tooling | **CUT/REMOVED from active pack under revision 2026-12-27b**; never run; not a StoreNet admission gate; StoreNet admission S3 PD-11/PD-15 |
| StoreNet provider/PDP/escrow/retrieval/weekly-UNL-grade implementation | **PENDING S2–S4 (PD-09–PD-15)**; no implementation evidence claimed |
| Sprint 1 exit gate overall (revision aligned) | **Anchor/profile complete/frozen; revision direction recorded; PD-09–PD-15 open; legacy IPFS probe removed/not a gate; live testnet-1 preflight still pending** — not falsely claimed fully passed |

## Read first

1. `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md` — revision storage-layer amendment, PD-09–PD-15, before/after change log, revised exit-gate status.
2. `docs/handoffs/2026-12-27___pq-nft-pointer__sprint-1-to-s2-revision-handoff.md` — current handoff instructions for the Post Fiat team agent covering S2–S8 + testnet preflight.
3. `docs/evidence/pq-nft-pointer/sprint-1-acceptance-checklist.md` — revised deliverable/acceptance mapping.
4. `docs/specs/pq-nft-pointer-v1.md` — frozen anchor profile specification and rule catalog.
5. `docs/evidence/pq-nft-pointer/threat-model-v0.2.md` — revision threat addendum to v0.1.

## File map

| Path | What it is |
| --- | --- |
| `docs/specs/pq-nft-pointer-v1.md` | Frozen PQ Pointer Profile v1.0: A/E/B/V rule catalog, stable codes, validation precedence, storage hint schema, privacy projection, frozen interfaces/names (historical storage interface notes superseded by revision record). |
| `docs/evidence/pq-nft-pointer/revision-record-2026-12-27b.md` | Revision record: PQ StoreNet direction, frozen/amended artifact disposition, PD-09–PD-15, before/after change log, rev exit-gate status, next actions. |
| `docs/evidence/pq-nft-pointer/decision-record-2026-12-28.md` | Option A anchor selection decision + typed owner sign-off + revision storage amendment note. |
| `docs/evidence/pq-nft-pointer/rejection-record-options-b-c.md` | B/C rejection record + excluded alternatives + revision note (Option C parked). |
| `docs/evidence/pq-nft-pointer/prototype-decision-log-2026-12-28.md` | Signed PD-01–PD-08 decision log; PD-04 superseded operative note; revision PD-09–PD-15 opening reference. |
| `docs/evidence/pq-nft-pointer/threat-model-v0.1.md` | Anchor baseline threat model v0.1; assumptions, boundaries, T01–T34, residual risks; revision banner points v0.2. |
| `docs/evidence/pq-nft-pointer/threat-model-v0.2.md` | Revision addendum: StoreNet/sidecar/escrow/UNL-grade/retrieval/alias threats T35–T47, revised residual risks. |
| `docs/fixtures/nft-content-v1/vector-matrix.md` | Human-readable planned anchor test-vector matrix, owner/fixture list, boundary cases, behavioral scenarios. |
| `docs/fixtures/nft-content-v1/vector-matrix.json` | Machine-readable anchor matrix source of truth (planned; S2 materializes). |
| `docs/fixtures/store-net-v1/README.md` | Planned StoreNet vector annex placeholder (S2 materializes ≥32 vectors; PD-09 open). |
| `docs/evidence/pq-nft-pointer/testnet-preflight-recapture-2026-12-28.md` | Partial preflight recapture, findings 01–02 + named public repo-role fix owners (goodalexander), pending fields. |
| `docs/evidence/pq-nft-pointer/stale-devnet2-probe-2026-12-28.json` | Raw public probe proving `rpc.testnet.postfiat.org` is stale devnet-2; rejected for testnet-1. |
| `docs/evidence/pq-nft-pointer/testnet-preflight-capture-selftest.json` | Offline read-only preflight-capture self-test evidence (2 tests OK); no chain writes/secrets. |
| `docs/runbooks/pq-store-net/README.md` | Planned StoreNet runbook placeholder (S3 closes PD-11/12/13/15). |
| `docs/handoffs/2026-12-27___pq-nft-pointer__sprint-1-to-s2-revision-handoff.md` | Current team-agent handoff for S2–S8 under revision 2026-12-27b. |
| `docs/evidence/pq-nft-pointer/sprint-1-acceptance-checklist.md` | Acceptance lines, revised exit gate and carry-forward statuses with evidence links. |
| `docs/evidence/pq-nft-pointer/manifest.json` | File byte lengths and SHA-256 manifest refreshed at revision close. |
| `tools/pq-nft-pointer/testnet_preflight_capture.py` | Read-only testnet-1 preflight capture; refuses wrong chain ID. |
| `tools/pq-nft-pointer/tests/test_testnet_preflight_capture.py` | 2 offline tests on loopback mock for the preflight capture tool. |

## Sources / evidence cut

- Plan: `SPRINT-PLAN.md` (canonical sprint plan, revision 2026-12-27b; decision rationale in `docs/decisions/Post-Fiat-PQ-NFT-Storage-Architecture-Decision-2026-12-27b.md`; evidence cut `postfiatorg/postfiatl1v2@81ce9a9fa9952f2d2982a76c1c32ec8e435fbb35`).
- Options memo: `docs/memos/Post-Fiat-Post-Quantum-NFT-Storage-Options-Memo-2026-12-26.md`.
- Source evidence cut: `postfiatorg/postfiatl1v2@81ce9a9fa9952f2d2982a76c1c32ec8e435fbb35`; public main recapture `f29b578...`; latest handoff branch `docs/handoff-20261228-final@c9e35a76...`.
- Revision weekly Dynamic UNL grading references (evidence cut): `docs/status/postfiatorg-dynamic-unl-whitepaper-notes-2026-05-22.md`; `docs/status/live-testnet-unl-rounds-evidence-2026-05-31.md`; `docs/plans/active/z2-advisory-flag-execution-plan-20261022.md`; `docs/governance/dunl-subscorer-shadow-weekly-2026.md`; `benchmarks/genesis-registry/fixtures/README.md:37-38`; `docs/specs/validator-uptime-feed-v1.md`.
- All links/observations accessed/recaptured 2026-12-28 UTC / revision 2026-12-27b as noted. All facts unobserved live are explicitly marked NOT OBSERVED/PENDING; no invented genesis hash, binary hash, provider contract/pricing, or ownership claim. Public-safe: aliases/handles used (jolly/jollydinger; public repo handles goodalexander/dravlic); no local paths/usernames, hostnames, emails, account IDs or keys.

## Next actions for team

1. Approved testnet-1 endpoint from jolly/testnet developer → run `testnet_preflight_capture.py`, complete pending testnet fields; preserve stale devnet-2 rejection.
2. Start Sprint 2 (PD-09/PD-10 first): preserve frozen anchor `crates/nft_content`/Python parity and 82 planned anchor vectors; add StoreNet `crates/store_content`/Python manifest/tree/challenge verifier and ≥32 planned StoreNet vectors in `docs/fixtures/store-net-v1/`; assign `sprint2_reference_vector_role`; keep anchor rule/error IDs frozen.
3. Sprint 3 (PD-11/PD-12/PD-13/PD-15): StoreNet sidecar/binding/isolation, PQ-PDP challenger, native-escrow rental/surety rail, creator archive, provider admission and weekly Dynamic UNL storage-grade evidence integration (team implements into existing pinned grading prompt; shadow-only; historical rounds unchanged).
4. Sprint 4 (PD-14): StoreNet fetch without IPFS, compatibility CID alias resolver, retrieval credits/range serving, sidecar binding CLI, separate storage-grade evidence.
5. Legacy two-provider IPFS probe/tooling is removed from the active pack; do not reintroduce or claim it as StoreNet admission. Do not commit secrets; route profile/rule changes to jolly change control.
