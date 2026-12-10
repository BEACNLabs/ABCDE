# Mainnet transaction and governance receipts

The CSVs contain selected public fields from the dated checks in the [report](../findings.md). ADA amounts use integer lovelace (1,000,000 per ADA). NIGHT amounts use STAR (1,000,000 per NIGHT). Each transaction outpoint is keyed by its hash and ledger output index. Each governance action is keyed by its hash and action index. Times are UTC.

| Files | Contents and replay |
|---|---|
| [Engineering payments](engineering_payments.csv) and [following spends](engineering_next_spends.csv) | The 42 exact milestone payment outpoints and 18 consuming transactions. Match an outpoint against an ordinary input in mainnet Koios `tx_info`, then inspect its two indexed outputs. Other inputs and rewards can contribute to the outgoing value. |
| [Voucher payment outputs](voucher_payment_outputs.csv) | Four payments into the CDH address and eight matching continuity invoice payments. The transfer values come from the ledger. See the cited investigation for the invoice and entity attributions. |
| [First NIGHT distribution](night_first_distribution.csv) and [March split](night_march_outputs.csv) | All 20 original token-bearing outputs and their first spends. The three March quantities use the same policy and token name. Compare the full-precision balances with the issuer’s May disclosure. |
| [September treasury requests](archived_treasury_requests.csv) and [December reward credits](treasury_reward_credits.csv) | 112 archived proposal-recipient rows, including expired and then-active requests. All 78 enacted allocations match independently fetched spendable treasury rewards by stake credential, epoch and lovelace. |
| [Catalyst refunds](catalyst_refunds.csv) | The two reserve outpoints and their subsequent protocol treasury donations. Compare their dates and `treasury_donation` amounts with their input outpoints. |
| [Blockfrost payments](blockfrost_payments.csv) | Three project payments from the 2025 grant, each at output 1. Their total was paid before the September 2026 reply. |

From the repository root, run `python scripts/verify_claim_receipts.py` with the base dependencies installed. The [SQL](../../../../claims/sql/hosk_mainnet_spending.sql) reads these CSVs directly and reproduces the [17 results](../../../../claims/outputs/hosk_mainnet_spending.tsv). For chain replay use the [mainnet Koios API](https://koios.beacn.workers.dev/api/v1/tip), specifying the receipt hashes in `tx_info` with `_inputs=true`, and `_assets=true` when checking tokens. The TSV checks the multiset of treasury reward lines in both directions, preserving duplicate amounts paid to different accounts or epochs.
