# Findings Index

Findings are audit artifacts, not standalone narratives. Each finding must carry a claim grade and be reproducible from committed receipts, generated DuckDB tables, or release-artifact manifests.

Labels are defined in `docs/02_GRADING.md`.

## Verified / current v2 findings

1. [F01 — Named founder allocations](F01_named_founder_allocations.md) — `VERIFIED`, `FACT`
2. [F02 — Fourth-entry first-spend operational convergence](F02_fourth_entry_first_spend_convergence.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
3. [F02b — Fourth-entry direct co-spend](F02b_fourth_entry_direct_cospend.md) — `VERIFIED`, `FACT`
4. [F03 — Fourth-entry sale-ticket origin signal](F03_fourth_entry_sale_ticket_origin_signal.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
5. [F06 — SPO and DRep delegation targets](F06_governance_delegation_targets.md) — `VERIFIED`, `FACT`
6. [F09 — IOGP pledge and voucher-address follow-up](F09_iogp_voucher_followup.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
7. [F10 — Genesis Trail monthly stream and consolidation hub](F10_genesis_trail_monthly_stream.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
8. [F11 — Eight-key 35M-ADA custody cohort](F11_eight_key_35m_custody_cohort.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
9. [F12 — High-throughput unstaked 213.8M-ADA bag](F12_high_throughput_unstaked_bag.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
10. [F13 — Reward-plumbing fleet, exchange-scale hubs, and genesis→tracer-mapped-exchange bridge](F13_reward_plumbing_downstream_and_tracer_bridge.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
11. [F14 — Fleet is the same 35M-parcel institutional custody structure (~50 keys, ~1.69B ADA)](F14_fleet_is_same_35m_parcel_structure.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
12. [F15 — Reward-plumbing operation is a closed 115-key component; ~1.694B ADA floor](F15_plumbing_component_is_closed_floor.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`

### Companion module — NIGHT token

13. [F16 — NIGHT genesis mint provenance and supply concentration](F16_night_mint_provenance_and_concentration.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
14. [F17 — Wanchain NIGHT bridge drain, token provenance, and attacker flow](F17_night_wanchain_bridge_incident.md) — `VERIFIED`, `FACT + EXTERNAL_CORROBORATION + STRONG_INFERENCE`
15. [F18 — SecondFi / Yoroi wallet incident (Cardano-side facts)](F18_secondfi_incident.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
16. [F19 — Exchange tracer convergence under the study's canonical method](F19_exchange_tracer_convergence.md) — `VERIFIED`, `FACT + STRONG_INFERENCE (3 clusters) + WORKING_HYPOTHESIS (single-wallet claims)`
17. [F20 — EMURGO genesis ADA was removed from its DReps](F20_emurgo_genesis_drep_removal.md) — `VERIFIED`, `FACT + EXTERNAL_CORROBORATION + STRONG_INFERENCE`
18. [F21 — Relay registration, shared infrastructure, and observed reachability](F21_relay_registration_and_reachability.md) — `VERIFIED`, `FACT (registration + per-sweep observations) + STRONG_INFERENCE (shared infrastructure)`
19. [F22 — Founder-related voting alignment and accountability evidence](F22_founding_entity_voting_and_evidence.md) — `VERIFIED`, `FACT + EXTERNAL_CORROBORATION (published identity and disclosures); WORKING_HYPOTHESIS (interface contribution)`

20. [F23 — IO engineering receipts and the April 2026 disclosure](F23_hoskinson_engineering_receipts.md) — `VERIFIED`, `FACT + EXTERNAL_CORROBORATION`

21. [F24 — IOHK's disclosed 2017 ADA holding moved eight times in 2017; 2019 claims said nothing had moved](F24_iohk_disclosed_holding_moved_2017.md) — `VERIFIED`, `FACT`
22. [F25 — IOHK-lineage ADA deposited to an exchange in 2020, before "we never sold any ADA"](F25_iohk_lineage_exchange_deposits_2020.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`
23. [F26 — The exchange behind the IOHK-lineage deposits: one operator from 2018 to 2026, most likely Binance](F26_exchange_operator_chain_binance.md) — `VERIFIED`, `FACT + STRONG_INFERENCE + EXTERNAL_CORROBORATION`
24. [F27 — Wallet A is very likely an exchange deposit address; its later deposits came through Wave-run pool owner keys funded with IOG-lineage ADA, and the same hub took in Sawyers-vehicle ADA](F27_wallet_a_deposit_address_wave_pool_owners.md) — `VERIFIED`, `FACT + STRONG_INFERENCE`; a deposit is not a sale
25. [F28 — Where the 100 million ADA went after the Coinbase welcome](F28_wallet_a_coinbase_timeline.md) — `VERIFIED`, `FACT` for flows and timing, `STRONG_INFERENCE` for exchange attribution, `UNKNOWN` for sale or seller

## Review cuts / candidate sets

8. [F04 — Bounded depth-3 trace overlap review cut](F04_bounded_trace_overlap_pilot.md) — `REVIEW_CUT`, `FACT within bounded scope`
9. [F05 — Bounded depth-3 merge inventory review cut](F05_bounded_trace_merge_inventory_pilot.md) — `REVIEW_CUT`, `FACT within bounded scope`
10. [F07 — Staged trace extraction and founder merge candidate set](F07_staged_trace_extraction.md) — `CANDIDATE_SET`, requires classification before stronger claims
11. [F08 — IOG current bag audit cut](F08_iog_current_bag_audit_cut.md) — `REVIEW_CUT`, `FACT within depth-14 trace scope`

## Audit backlog

Open questions and refutation tests live in `AUDIT_BACKLOG.md`. They should graduate into findings only after receipt-backed classification.
