# F27 receipts

Supporting files for [F27](../../../../../findings/F27_wallet_a_deposit_address_wave_pool_owners.md). All figures come from Cardano mainnet through the public Koios mirror.

| File | Contents |
|---|---|
| `exact_totals.csv` | Exact per-entity totals, recomputed with `offset`/`limit` pagination, so the 1,000-row cap on Koios list endpoints does not apply. |
| `ops_wallet_payments.csv` | Every payment from `stake1uy807crqvtpr0qq0ccvptgsvfvpaul2x3ae4vxlgcegrwgs4mltrr` to Wave-run pool owner keys and to the six unredeemed-voucher vehicle keys, with full tx hashes and UTC/CT times. |
| `wave_pool_registrations.csv` | Every registration, update and retirement certificate of pools whose metadata URL is hosted by Wave / WavePool (32 pools), with owners, reward accounts, metadata URLs and the input keys that paid each tx. |

IOG's own report, *The Voucher Program, Redemptions, and Use of Unredeemed Ada* (McDermott Will & Schulte LLP and BDO USA, P.C., 2025-09-02), is public at https://www.adaredemptiontransparency.com/investigative-report.pdf and is cited by page.
