# Testnet-1 Preflight Recapture — 2026-12-28 (Partial; live testnet-1 observation pending endpoint)

**Recapture date/time:** 2026-12-28T05:01Z  
**Operator:** OpenCode agent, under jolly direction  
**Scope:** controlled-testnet preflight recapture for Sprint 1 and revision 2026-12-27b; read-only evidence, no chain writes.  
**Result:** **PARTIAL** — repository/handoff evidence and minting blockers/owners recaptured; live chain/binary/genesis/validator/activation observation is **PENDING** because the approved testnet-1 read endpoint/access will be supplied after the testnet developer reply to jolly. The only public RPC tried returned stale devnet-2 and was rejected. **Revision note:** storage-layer StoreNet changes do not alter testnet trust/preflight scope; this gate remains pending and Sprint 7 still requires findings 01–02 cleared/live minting unblocked.

## 1. Recaptured evidence sources

| Source | Observed at | Commit / snapshot | Notes |
| --- | --- | --- | --- |
| Approved plan baseline `docs/status/network-status.md` and `docs/status/chain-state-current.md` | 2026-12-28 recapture | `postfiatorg/postfiatl1v2@81ce9a9fa9952f2d2982a76c1c32ec8e435fbb35` | Snapshot 2026-12-21 01:31 UTC; explicitly a snapshot, no new binary comparison or RPC probe. |
| Source code/docs checkout | 2026-12-28T04:20Z | `81ce9a9fa9952f2d2982a76c1c32ec8e435fbb35` (23 Dec 16:36 +01) | Read-only upstream source checkout at evidence cut; all source line refs in the profile spec use this commit (local absolute path omitted). |
| Public `main` HEAD | 2026-12-28T04:20Z | `f29b578f3396dd9ac11ddfd38caa1d90c1f43de1` (2026-12-27T21:50:43-05:00) | Adds 28 Dec handoff and earlier #894 latency spec; no status-page refresh of testnet-1. |
| Latest dated handoff (branch, not merged to main at recapture) | 2026-12-28T04:20Z | branch `docs/handoff-20261228-final`, commit `c9e35a76e71a421750f52c66ef1ecea446e68f43` (2026-12-28T03:32:08Z), file `docs/handoffs/2026-12-28___goodalexander__release_17_1_live_payment_speed_floor_and_the_overnight_test.md` | Operator log only; explicitly says "Live probe for this page: none." Older main version `f29b578f` recorded height 14,269 at 00:47 UTC; updated branch version records height 14,596 at 02:40 UTC. |
| Public RPC attempt | 2026-12-28T05:01Z | N/A | `https://rpc.testnet.postfiat.org/l1v2/rpc` returned historical devnet-2, not testnet-1. See §4. |

## 2. Recapture table

| Required field | Recaptured value / status | Evidence | Confidence / scope |
| --- | --- | --- | --- |
| Chain ID | `postfiat-testnet-1` | 21 Dec network status + 28 Dec handoff | Repo/handoff confirmed; **live probe pending** approved endpoint. |
| Genesis hash | **NOT OBSERVED** | Not published in 21 Dec snapshot or 28 Dec handoff; docs say verify full genesis hash against trusted testnet-1 configuration before using a reader (`docs/rpc/overview.md:15-16`) | **Pending** live/approved-genesis capture. Do not infer from devnet-2 hash. |
| Protocol version / consensus | Source docs state Consensus v2 (prepare/precommit with commit quorum certificate); quorum 5 of 6 (`floor(2n/3)+1`, tolerates f=1); live protocol field **pending** | 21 Dec network status lines 3-24 | Repo property; live status/server_info pending. |
| Source commit / release | Baseline 21 Dec: six validators on `r15`, equivalent public source lineage `d288ff67cc8d593c1287bb7af4970915d140f8b9` (19 Dec 20:05 -05), from PR #841; source tree evidence cut `81ce9a9` (23 Dec). **Current:** handoff says release **17.1** live on all six since 26 Dec 17:54 UTC (release 17 from 25 Dec 20:22 UTC), updated one at a time. The handoff names no 17.1 source commit; public `main` HEAD is docs-only `f29b578f` / branch `c9e35a76`. | `docs/status/component-observations.json`; handoff branch commit `c9e35a76`; public `main` log | `r15` source lineage is repo-documented; **17.1 source/binary provenance NOT OBSERVED**. Do not claim r15 binary lineage for 17.1. |
| Binary SHA-256 hash | **NOT OBSERVED** | 21 Dec component observation explicitly says "No binary digest reported" (`artifact: null`); 28 Dec handoff reports no binary hash. | **Pending** live/operator release manifest and binary hash verification. |
| Validators / quorum | Baseline 21 Dec: six Foundation-run validators on `r15`, height `4,376`, one state root at 01:31 UTC, 6/6 answering, quorum 5/6; restarted 16 Dec, bootstrap completed 19 Dec. Latest handoff: six validators on release 17.1, updated one at a time; height 14,596 at 02:40 UTC operator log, no live probe. Public IDs/keys/endpoints **NOT OBSERVED**. | `docs/status/network-status.md:3-24`; handoff branch commit `c9e35a76` | Repo/operator-report confirmed; **live individual validator identities/keys/endpoints pending**. |
| Activation state (`nft_scaling_v1`, `asset_gate_v1`, `fastpay_fee_v1`, root profile) | **NOT EXPOSED / UNVERIFIED**. `status`/`server_info` do not expose governed activation heights; inclusion in a binary is not activation proof. Privacy/private swaps unverified after restart. Root account profile feature-gated and not proven live. | `docs/architecture/overview.md:42-50`; `docs/status/network-status.md` privacy/NFT section; `docs/quantum/authorization.md:61-82` as cited in plan | **Pending** live status capture and governance/operator evidence. Profile preflight does not claim gates active. |
| Live NFT minting status | **BLOCKED** per 21 Dec docs: `mempool_submit_signed_nft_transaction_finality` shipped in `r14` (#831) but live Task Node minting remains untested; findings 01–02 block it; Task Node #568 gate closed/open? Public PR #568 remains **OPEN**. Latest 28 Dec handoff does not report clearing the block. | `docs/wallets/web-wallet.md:13-25`; `docs/status/network-status.md` NFT section; PR #841/#842; tasknode PR #568; handoff branch `c9e35a76` | **Blocked as recorded**; live recapture must verify whether fixes/activation/enablement changed. Do not plan Sprint 7 until cleared. |
| Findings 01–02 fix owners | **goodalexander** (public repo roles: author of 20 Dec review handoff, PR #831, PR #842 fix, and Task Node PR #568); **jolly** for this plan. Named by public repo role. | PR #831/#842 merged `5191f5875f4152d256babef9731def87d644ec20`; 20 Dec review commit `73e34beb`; tasknode PR #568 author `goodalexander`, checked open 2026-12-28 | Source fix merged; Task Node gate open; live unblocking unverified. |
| Testnet live network status pages | Stale at 21 Dec snapshot; need fresh reading per 28 Dec handoff next-action item 4. | `docs/status/network-status.md`; handoff | Fresh live reading is a later task; not falsely claimed. |

## 3. Mining blockers record (Findings 01–02)

| Finding | Description | Source fix status | Named fix owner(s) | Residual preflight status |
| --- | --- | --- | --- | --- |
| **Finding 01** | Submitting a second NFT mint from a sender with a queued mint can return a generic failure indistinguishable from wait; queued mint can look like failure. | Fix in PR #842 (`5191f587...`, merged 2026-12-21T18:30Z): typed pending status with tx ID via `rpc_finality_pending` event subject for `receipts`; other transaction using occupied sequence rejected; committed replay recovers original receipt with `idempotent_replay: true`. PR #842 is an ancestor of evidence cut `81ce9a9`, but is **after** r15 source lineage `d288ff67`; live Task Node enablement remains gated. | `goodalexander` (source fix/PR #842); `goodalexander` (`tasknode` PR #568 gate author, open) | Code fix merged in repo; **live testnet/Task Node enablement not verified**. Check receipt before retry. |
| **Finding 02** | Handler can report failure after a succeeded state change if writing the report file fails. | Fix in PR #842: standalone v1 success receipts include `report_status` (`written`, `write_failed`, `serialization_failed`, or `not_applicable` for replay); report failure preserves accepted receipt; local loopback tests include a directory at report filename forcing post-commit failure. | `goodalexander` (source fix/PR #842); `goodalexander` (`tasknode` PR #568 gate author, open) | Code fix merged; **live testnet/Task Node enablement not verified**. |

No live minting enablement is claimed. Task Node PR #568 was open at recapture (checked 2026-12-28). Any testnet-1 preflight must record whether both fixes are deployed and whether Task Node minting is enabled before Sprint 7.

## 4. Rejected public RPC probe (historical devnet-2, not testnet-1)

A read-only probe of `https://rpc.testnet.postfiat.org/l1v2/rpc` at 2026-12-28T04:21Z–05:01Z returned:

- `chain_id: postfiat-wan-devnet-2`
- `build_git_revision: 9f04bf2a`, `build_profile: release`, `protocol_version: 1`
- `block_height: 2259`, `node_id: validator-1`, `node_role: rpc_follower`, `voting_enabled: false`
- `genesis_hash: ce22ca8c932da0998b484483a09647138a30e0bf44408dd49a8d6d452787ad25521aff3ed334da07e150a7233a3e90a9`
- `replica_ready: false`, `replica_unready_reason: "the source tip record is 1848702s old; the catch-up job is not running"` (older seconds at first probe; 1850934s at capture)
- `validators` and `account_tx_index_status` returned `rpc_error` / `replica_lagging` due stale source tip.
- `/l1v2/healthz` returned `{"ready":false}`.

This endpoint is historical devnet-2 per `docs/rpc/overview.md:15-16` and **MUST NOT** be used as testnet-1 preflight evidence. Raw capture: `docs/evidence/pq-nft-pointer/stale-devnet2-probe-2026-12-28.json` (public read; no secrets). It demonstrates why the endpoint must be verified against chain ID + full genesis hash + approved release before use.

## 5. Pending live fields and completion instructions

jolly direction: "do everything you can without the public rpc first — I will provide it after I get a message back from the testnet dev." When the approved testnet-1 read endpoint is supplied:

1. Use `tools/pq-nft-pointer/testnet_preflight_capture.py` with `--rpc-url` or `--tcp` and `--expected-chain-id postfiat-testnet-1`; it refuses to mark testnet-1 if chain ID mismatches and calls only `status`, `validators`, `server_info`, `account_tx_index_status` read methods.
2. Record the observed output path under `docs/evidence/pq-nft-pointer/testnet1-live-capture-<YYYYMMDD>.json`; never paste credentials; endpoints are read-only public/approved.
3. Complete these pending fields: full `genesis_hash`, `protocol_version`, source commit/release ID, binary SHA-256 and release-manifest/provenance verification, all six validator IDs/public keys/quorum/height/tip/state root, `account_tx_index_status` readiness, activation state of `nft_scaling_v1`/`asset_gate_v1`/`fastpay_fee_v1` and root profile, and Task Node minting enablement/finding status.
4. Reconcile height/tip/state root across each approved validator read; never treat a single stale tip as sufficient. Compare source/binary hash to approved release evidence through the upstream repository release process.
5. Update this file with a dated addendum and update the acceptance checklist and handoff status. Do not overwrite the 21 Dec baseline snapshot; retain both.

**Acceptance state:** blockers 01–02 recorded with named fix owners = **PASS**. Source/baseline/handoff recapture = **PASS (repository evidence only)**. Live testnet-1 observations = **PENDING** approved endpoint. No production/mainnet claim.
