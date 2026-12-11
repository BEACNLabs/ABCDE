# F27 — Wallet A is very likely an exchange deposit address; its later deposits came through Wave-run pool owner keys funded with IOG-lineage ADA, and the same hub took in Sawyers-vehicle ADA

**Date:** 2026-12-10 · **Source:** Koios mainnet (`address_txs`, `account_txs`, `pool_info`, `pool_updates`, `tx_info`) via the BEACN mirror; IOG's published investigative report (McDermott Will & Schulte LLP and BDO USA, P.C., 2025-09-02); Wave, CoinDesk and WavePool public pages cited inline.

## Claim
Wallet A (`DdzFFzCqrhsrXsbkxPpSvhAMXrj8tuEWVk7obBSnCvRnhsJw1BryyuHquGX4eYyFTBhqqwtThiBYrP61pQWMMcwUgp6f6Xwj1iSnQrCa`) is very likely an exchange deposit address of the operator in [F26](F26_exchange_operator_chain_binance.md), which is most likely Binance. It was not a private IOG wallet.

From 2022 to 2025 the money deposited into Wallet A and its successor deposit address came mostly through keys that were the registered owners of Wave-run staking pools:
- WAV1: `stake1uxumgkkyn0gdkntgsg90jkq3wkwqxqfhh46s6j3xd0z8h6see3xh6`
- WAV9: `stake1u8uyvds0n2zahq9c0u9ttuvqtx8vdhf7kxwg335qdr67gtskf6gl7`
- WAV10: `stake1u90z89xl6qkgt0lpn79svmpmz9evstxy4wfp8wgpyfcgg5seurw78`

Those keys were funded by an aggregator that received IOG-lineage ADA.

The same settlement hub took in 13,736,202 ADA from the Sawyers unredeemed-voucher vehicle held at Wave. IOG's own report identifies that vehicle.

A deposit is not a sale. Whose ADA each deposit was, and whether any was sold, is not shown.

## Grade
- `FACT` (PROVEN on-chain or by primary document):
  - the pool-owner certificates;
  - all flows and totals below, exact and paginated;
  - the 2021-10-13 pre-funding of the six report-identified Wave staking addresses;
  - the 13.74M moved from vehicle keys into the aggregator;
  - the report's own text.
- `STRONG_INFERENCE`:
  - Wallet A and `addr1v85h0hrt…` are exchange deposit addresses;
  - the WAV1/WAV9/WAV10 owner keys were Wave-administered client accounts;
  - `stake1uxe0y2kd…` is the report's "Wave SME 1010" IO treasury account;
  - the aggregator is a multi-client settlement hub;
  - the hub and the feeder credited the same exchange account.
- `WORKING_HYPOTHESIS` / LEAD: whose ADA (IOG's or another Wave client's) was in each deposit, and whether it was sold.
- **Not shown or claimed:** any sale, theft, fraud or wrongdoing.

## Wallets (full)
| Role | Address / stake key |
|---|---|
| Wallet A (Byron) | `DdzFFzCqrhsrXsbkxPpSvhAMXrj8tuEWVk7obBSnCvRnhsJw1BryyuHquGX4eYyFTBhqqwtThiBYrP61pQWMMcwUgp6f6Xwj1iSnQrCa` ([cardanoscan](https://cardanoscan.io/address/DdzFFzCqrhsrXsbkxPpSvhAMXrj8tuEWVk7obBSnCvRnhsJw1BryyuHquGX4eYyFTBhqqwtThiBYrP61pQWMMcwUgp6f6Xwj1iSnQrCa)), 974 txs, 938,922,525.93 ADA in and out, 2021-02-01 → 2024-03-27 |
| Successor deposit address | `addr1v85h0hrt7n7ez2hn3g79exs3v5cxl4p55tmhwnyncek4ctslh5djs` ([cardanoscan](https://cardanoscan.io/address/addr1v85h0hrt7n7ez2hn3g79exs3v5cxl4p55tmhwnyncek4ctslh5djs)) |
| Hub that funded Wallet A in 2021–22 (IOGP-burst lineage) | `stake1uygm7m8hjqjgyd2qnrthl49g3jwzvnw8e8zfqqefrdx3d0s0m4hg0` |
| Pass-through to IOG-lineage funds | `addr1vymu4620q8vqf4xsstfrk6dy72787syvezet8ujsdj2k3jsfvlx47` (received 154,564,895 from the IOGP pool reward account `stake1uxnwfdn9samwjqj6n3sfgtflxmca47l4dns8snkz0tp9v6c5nnhs3`) |
| Aggregator (settlement hub) | `stake1uxt2ggq005kfm3uwe89emy3ka2zgdtrpxfarvz6033l3fqgve6ku2`, 7,060 txs, 1,524,072,508.59 ADA in/out (exact) |
| Wave-program operations wallet | `stake1uy807crqvtpr0qq0ccvptgsvfvpaul2x3ae4vxlgcegrwgs4mltrr`, 6,435 txs, 553,404,380 ADA (exact) |
| WAV1 owner, 2021-09-25 → 2023-01-30 | `stake1uxumgkkyn0gdkntgsg90jkq3wkwqxqfhh46s6j3xd0z8h6see3xh6`, pool `pool1axzm26vduyuxgw0x9ddh4vkvn7q5hyd558l0t9c08p556lf2zaj` |
| WAV1 owner, 2024-02-24 → | `stake1uxe0y2kdsal9tx96spzgvh204ursn2p4pvlxeganldqu75g70ycl3` (same pool) |
| WAV9 owner, 2021-07-08 → 2024-02-24 | `stake1u8uyvds0n2zahq9c0u9ttuvqtx8vdhf7kxwg335qdr67gtskf6gl7`, pool `pool134qwr4wczuvr5r9zvylhmxv2dtpevgtz4khn65tk4a7tkh9cd52` (metadata: "Wave-9 is a Cardano staking pool owned and operated by Wave Financial.") |
| WAV10 owner, 2022-03-08 → 2023-03-17 | `stake1u90z89xl6qkgt0lpn79svmpmz9evstxy4wfp8wgpyfcgg5seurw78`, pool `pool1z0f60shmc83ppn5h4sdrjuauf0yaq0ma8yr9gkse0qhh56q49af` |
| Collector | `stake1uyjt4zyj35fpnjxwwxn46tg883nztzvvr6wx3x5e0n8388cv45cv4` |
| Feeder | `stake1uyx5y52u38x385y3ad0x3fn3kr26t43rr5e757sc0kftycg688gpn` |
| Six Sawyers vehicle keys at Wave (MIR recipients, 2021-10-23) | `stake1uy86sf5xrzcpg2ncddkzz6z2ca2m59qsnu4qxar08g9rvkgwkpjjv`, `stake1uykws5pmwjxktdhlkz0pac3cu2guw6fjys2zaanmdew6xrs5lgv4n`, `stake1u80y77jjfcdymt38amg3na9w4p4d89ffw66xqsspdwsa2sqt8epdn`, `stake1u8kgcfdpefrnf5570v47manyyg85jshlrg4p2hrsx3wdspccdda8v`, `stake1u9mymn640v59n3mwyfdsg5t6yu34ut9ufvynavsn0ey40ugqdj6lh`, `stake1u887jrylddch0vh4d2kx72h2ax8t7aeq49zvmry4g9wcj4g3gty8j` |
| Vehicle → aggregator pass-through | `addr1v98pnns6yw8zja9uxzufddpm8tsk5swxf7vv5j4vqjlswgczd4d2t` |

## Evidence

- `reports/hosk-crossref/2026-12-10/receipts/f27/README.md`: index of the F27 receipts.
- `reports/hosk-crossref/2026-12-10/receipts/f27/exact_totals.csv`: exact totals for Wallet A, the aggregator, the operations wallet, the collector and the feeder.
- `reports/hosk-crossref/2026-12-10/receipts/f27/ops_wallet_payments.csv`: operations-wallet payments to Wave pool owner keys and to the six vehicle keys.
- `reports/hosk-crossref/2026-12-10/receipts/f27/wave_pool_registrations.csv`: all certificates of the 32 Wave-hosted pools.

### 1. Wallet A behaves like an exchange deposit address (STRONG INFERENCE)
- **Co-spend pattern.** Wallet A's 401 spending transactions co-spend it with **4,916 other Byron addresses**. Sampled co-spent addresses receive deposits from external, unrelated senders. That is the pattern of an exchange sweeping customer deposits into its hot wallets.
- **Sweep destinations.** Wallet A was swept into the F26 hot wallets, ≈453.31M ADA in total: hot wallet 2 248.02M, hot wallet 5 122.66M, hot wallet 4 67.55M, hot wallet 3 15.08M and hot wallet 6 72.
- **Correction to [F26](F26_exchange_operator_chain_binance.md).** F26 described Wallet A as having "paid" those hot wallets directly, "not through per-user deposit addresses". The sweep pattern indicates the opposite: Wallet A is itself very likely a per-customer deposit address. F26 has been corrected in this commit.
- **Depositors of Wallet A (exact):**

| Depositor | Amount (ADA) | Window |
|---|---|---|
| Hub `stake1uygm7m8h…` | 745,424,378.64 | 2021–22 |
| Feeder `stake1uyx5y52u…` | 178,577,838.21 | 2021-08-10 → 2023-08-31 |
| Aggregator `stake1uxt2ggq0…` | 4,996,073.50 | 2021-06-25, e.g. [`555ae4d8…`](https://cardanoscan.io/transaction/555ae4d865daa071a6d9a0cc24b20fac63c7741e0545bce7fa9bb0cae98ce35e) |
| Others | 9,924,235.57 | |

- **Successor deposit address.** From 2023-09-29 the feeder deposited into `addr1v85h0hrt…` instead. That address forwards to F26 hot wallets (`addr1vx7j284m…`, `addr1v94725lv…`, `addr1v804tgee…`).

### 2. Wave-run pool owner keys (PROVEN, registration certificates)
A pool registration certificate must be witnessed by the pool's owner key. So a key named as owner signed the registration. 32 pools carry Wave / WavePool metadata URLs (`meta.wavepool.digital`, `raw.githubusercontent.com/wavemkr/wf`, `monitoring.wavelovelace.com`).

WavePool runs per-client private pools; pool metadata names clients such as "operated by WavePool for GMO coin exchange" and "for BitPoint".

| Pool | Owner/reward key | Tenure (certificate txs) |
|---|---|---|
| WAV1 | `stake1uxumgkky…` | from [2021-09-25 17:18 CDT `0df0b069…`](https://cardanoscan.io/transaction/0df0b0694527c4fbad2586baf1983f2ea7f924adff2c61b9a5d229e6059accd3) to [2023-01-30 `1aee7b0c…`](https://cardanoscan.io/transaction/1aee7b0cba32528204c6edb4fd3878c3c1055170806be1c0c6e2fcb790e126a3) |
| WAV1 | `stake1uxe0y2kd…` | from [2024-02-24 12:32 CST `251f599d…`](https://cardanoscan.io/transaction/251f599ddf185060164a3377705886d316206ee6f684106a635fc458619dbe73) |
| WAV9 | `stake1u8uyvds0…` | from [2021-07-08 11:44 CDT `8359bb86…`](https://cardanoscan.io/transaction/8359bb86b84436a152335d1bbc045b5af633d42c61bb25754f8161dbf23b8516); retired [2024-02-24 12:37 CST `be1a08fe…`](https://cardanoscan.io/transaction/be1a08fed4aa0c917019ad5df2d946cc393e9c9e5acde3ca372d02b88e71cc1c) |
| WAV10 | `stake1u90z89xl…` | from [2022-03-08 12:56 CST `b4044e06…`](https://cardanoscan.io/transaction/b4044e06dde3ad3a3b1d851b1534a4d38a6c86f8e2c8094b25b864ad33f49089) to [2023-03-17 `03b66959…`](https://cardanoscan.io/transaction/03b66959db7bb8ad344eedc1a24a989736ca186b545b893580bd8d4aa524e1c6) |
| WAV2 / w11 / WAV10 (2024) | `stake1uxph9lynh…` / `stake1u8496dh8…` / `stake1u8pcm5q2…` | re-keyed in the same minute, 2024-02-24 12:32 CST: [`6f1f0761…`](https://cardanoscan.io/transaction/6f1f07614e6a5ad480a4ae50a2e1e70857fc04ce3715e69b48a95ed80519e1e0), [`d859b748…`](https://cardanoscan.io/transaction/d859b748beba694bab86775bbb6d8e25457dfe9f933ee5f3dcd42c508dfaa60b), [`6876dd79…`](https://cardanoscan.io/transaction/6876dd7953187eff6af13e2f80d9e9da24e672c3b42957d30893f41570e3db06) |

### 3. Funding of the owner keys (PROVEN, exact totals)
- **Through `addr1vymu4620…`.** The aggregator received 907,112,253 ADA from `addr1vymu4620…`, which received 154,564,895 from the IOGP reward account.
- **Aggregator → owner keys:** 204,348,949 ADA to `stake1uxumgkky…`, 200,832,812 to `stake1u8uyvds0…` and 128,000,000 to `stake1u90z89xl…`.
- **Operations wallet.** `stake1uy807crq…` received 155,492,753 ADA from `addr1vymu4620…`. It funded Wave pool owner keys with 64M-scale lots:

| UTC (CT) | Tx | ADA | To |
|---|---|---|---|
| 2021-03-24 18:24 (13:24 CDT) | [`2c73fb19ee37c6ea032d7eb148389f3b39d9d3d367b8f883ec2aebe4d00a0a71`](https://cardanoscan.io/transaction/2c73fb19ee37c6ea032d7eb148389f3b39d9d3d367b8f883ec2aebe4d00a0a71) | 64,000,000 | WAV1 owner-to-be `stake1uxumgkky…` |
| 2021-04-01 16:17 (11:17 CDT) | [`9cfec1f7ea61d4a71035124028bdbc2338334b7ab2461bec48efea1ae803b707`](https://cardanoscan.io/transaction/9cfec1f7ea61d4a71035124028bdbc2338334b7ab2461bec48efea1ae803b707) | 63,999,999.5 | WAV4 owner `stake1u92gwh7gn2x02au0wtte2sklqjrv0u5gjzxccd9t7puwg7sa4gjam` |
| 2021-04-01 16:19 (11:19 CDT) | [`a372a875cf1a439bbfe22925b9d849439c96c6b9fb1954da64c0fba4f5b6b2b8`](https://cardanoscan.io/transaction/a372a875cf1a439bbfe22925b9d849439c96c6b9fb1954da64c0fba4f5b6b2b8) | 63,999,999.5 | WAV5 owner `stake1u95t7tqcvpzkww6anhzspvlu0gw2eflxtqx45mdda5lt98g85csuy` |
| 2021-04-01 16:45 (11:45 CDT) | [`60e22f7cbd6781dcfa8407d0fd0001071d938dac21ebcfd35cf80ebe514bc338`](https://cardanoscan.io/transaction/60e22f7cbd6781dcfa8407d0fd0001071d938dac21ebcfd35cf80ebe514bc338) | 50,000,000 | WAV3 owner `stake1u8wh6mjgfxhlvq3fn2mzzcds8l3cps0hmhh48ktp8lcfjhsmrsyww` |

### 4. The same operations wallet pre-funded the six Sawyers vehicle keys (PROVEN on-chain; the link to Wave is from IOG's report)
- **Pre-funding.** On 2021-10-13, 14:13–14:43 CDT, `stake1uy807crq…` sent 509.5 ADA to each of six stake keys:
  - [`64238b123b3005321e5263956611d54e3abbc9041d67d0e497ae63e028961ec9`](https://cardanoscan.io/transaction/64238b123b3005321e5263956611d54e3abbc9041d67d0e497ae63e028961ec9)
  - [`5d8d4252c46fa8947b42a25c486171a44586675a127636437c6296673941c976`](https://cardanoscan.io/transaction/5d8d4252c46fa8947b42a25c486171a44586675a127636437c6296673941c976)
  - [`118a360cd0b4712a60970c7cd2cbf5c5698035bbad52e3ec9c6e9dfff4a0325a`](https://cardanoscan.io/transaction/118a360cd0b4712a60970c7cd2cbf5c5698035bbad52e3ec9c6e9dfff4a0325a)
  - [`7b6ea670687e50a698cf82bb0ed790cef878f3c5e30cf1cc07401374d88159cb`](https://cardanoscan.io/transaction/7b6ea670687e50a698cf82bb0ed790cef878f3c5e30cf1cc07401374d88159cb)
  - [`409010d1116ae352b17e8455d1f340bb0f12c458fabe9267f673c425819e3728`](https://cardanoscan.io/transaction/409010d1116ae352b17e8455d1f340bb0f12c458fabe9267f673c425819e3728)
  - [`18be23ecaf0af6f02faafecaa29a69ff1a6ece162f993ac292b7acbcea6f41a9`](https://cardanoscan.io/transaction/18be23ecaf0af6f02faafecaa29a69ff1a6ece162f993ac292b7acbcea6f41a9)
- **The MIR.** Ten days later, the genesis-key MIR [`03b02cff29a5f2dfc827e00345eaab8b29a3d740e9878aa6e5dd2b52da0763c5`](https://cardanoscan.io/transaction/03b02cff29a5f2dfc827e00345eaab8b29a3d740e9878aa6e5dd2b52da0763c5) (2021-10-23 14:33 UTC, 09:33 CDT; metadata "presale-escrow") credited 318,200,580 ADA to those same six keys: four × 66,000,000 and two × 27,099,990.
- **The report.** IOG's report (p.66) says the MIR allocated the unredeemed ada "to the six different Wave staking addresses". It adds (p.67) that Input Output, on behalf of Sawyers, entered a Subscription Agreement with "Wave SME 632 Ltd."
- **Reading (STRONG INFERENCE).** The operations wallet was used to run the Wave staking program. Who signs for it (Wave, its custodian, or IOG as client) is not established.

### 5. Sawyers vehicle ADA entered the aggregator (PROVEN on-chain)
| UTC (CT) | Vehicle key → `addr1v98pnns6…` | `addr1v98pnns6…` → aggregator |
|---|---|---|
| 2022-08-31 16:17 (11:17 CDT) | `stake1u9mymn64…` 8,499,999.83, [`c21c8caf6d6b8b15f758fd15d071b9479ec9418f3531bee042af74311e582138`](https://cardanoscan.io/transaction/c21c8caf6d6b8b15f758fd15d071b9479ec9418f3531bee042af74311e582138) | 8,499,999.66, [`aa465fb56dbe0cb85c5d0265235ddab745c6f89d38833999d3432918a2e00b73`](https://cardanoscan.io/transaction/aa465fb56dbe0cb85c5d0265235ddab745c6f89d38833999d3432918a2e00b73) |
| 2022-08-31 16:18 (11:18 CDT) | `stake1u887jryl…` 4,000,000.00, [`f4482f7e15ba234d83416d948c99522c144dbd4db2052c9612d35bf2557d6900`](https://cardanoscan.io/transaction/f4482f7e15ba234d83416d948c99522c144dbd4db2052c9612d35bf2557d6900) | 3,999,999.83, [`f33a314200f796bd7d1d55052a9bc1eecd9a6ff2f15d81627bca25737e4c67d5`](https://cardanoscan.io/transaction/f33a314200f796bd7d1d55052a9bc1eecd9a6ff2f15d81627bca25737e4c67d5) (14:40 CDT) |
| 2022-10-31 15:34 (10:34 CDT) | `stake1u9mymn64…` 1,236,202.77, [`04b69e6825df029e3e5c701e09bc8d9c41b16efc281b106251c7ac916d78cbd6`](https://cardanoscan.io/transaction/04b69e6825df029e3e5c701e09bc8d9c41b16efc281b106251c7ac916d78cbd6) | 1,236,202.60, [`d8f717d753c9a5320a1672b678e7054dd8cc421f54578eae1d52254c18e098cc`](https://cardanoscan.io/transaction/d8f717d753c9a5320a1672b678e7054dd8cc421f54578eae1d52254c18e098cc) |

- **Total: 13,736,202.09 ADA.**
- The report (pp.91–92) dates the vehicle's staking-reward liquidations "8/31/22–11/22/24 … 24,240,127 ada", carried out through Copper, Coinbase and OTC.
- **Reading (STRONG INFERENCE).** The aggregator is a custodian-side settlement hub that handled Wave-client liquidations and commingled at least two clients.

### 6. IO treasury at Wave → later WAV1 owner (primary document; account identity STRONG INFERENCE)
- **The report** (pp.120–121) says IOI transferred "18,927,679 ada to Wave SME 1010, an account described as an Input Output treasury account". Its footnote cites, among others, tx [`63817ac10638ad5cef3f84761e36ceb97f029f68f97ffbb2a76abd6a7c7882e0`](https://cardanoscan.io/transaction/63817ac10638ad5cef3f84761e36ceb97f029f68f97ffbb2a76abd6a7c7882e0).
- **The tx.** On 2024-11-27 16:36 CST that tx moved 34,999,990 ADA from `stake1u8nynuagsfkjfsjfhm57dnyzfae8e5szh4rfdxjk2drt53qwhz039` to `stake1uxe0y2kd…`, which has been WAV1's registered owner since 2024-02-24.
- **Reading.** `stake1uxe0y2kd…` is very likely the IO treasury account at Wave. It received 11.40M from the former WAV1 owner `stake1uxumgkky…` and sent 5,150,623 to the collector (largest [`e68f3079…`](https://cardanoscan.io/transaction/e68f3079ec6dbd3e89239d1943b12551fd3379d250b2fd2fc85b72c278825aa9)).

### 7. Collector → feeder → exchange deposit addresses (PROVEN, exact)
- **Collector inflows.** The collector received 307,271,448.82 ADA. **290,615,993.89 ADA (94.58%) came from ten keys that were registered owners of Wave-run pools:**

| Source key | Pool role | ADA into collector | Window | Largest tx |
|---|---|---|---|---|
| `stake1u90z89xl…` | WAV10 owner | 97,963,596.53 | 2023-01-31 → 2024-01-26 | [`0f044223ac666f04491cb915897df64cd3a357d5a06c9a26f272d78d13850f8f`](https://cardanoscan.io/transaction/0f044223ac666f04491cb915897df64cd3a357d5a06c9a26f272d78d13850f8f) |
| `stake1uy88uenysztnswv6u3cssgpamztc25q5wea703rnp50s4qq0ddctn` | WAV2 owner | 56,035,900.00 | 2023-01-24 → 2023-10-25 | [`c44ac173ba1129c0eac89d3baab9ea031f068f6a242567fffa95bffd58f22169`](https://cardanoscan.io/transaction/c44ac173ba1129c0eac89d3baab9ea031f068f6a242567fffa95bffd58f22169) |
| `stake1uxumgkky…` | WAV1 owner | 46,532,474.45 | 2022-07-26 → 2023-01-24 | [`e9a291f8cdaf6dc920e798862c49cc5d5451195f28d6f66fae453f39b781709f`](https://cardanoscan.io/transaction/e9a291f8cdaf6dc920e798862c49cc5d5451195f28d6f66fae453f39b781709f) |
| `stake1u8uyvds0…` | WAV9 owner | 30,745,299.82 | 2022-07-28 → 2023-07-13 | [`e1a0ade02144ad050e54fbdee02f7ec0c66f27cb077467c1190f45ab173a7162`](https://cardanoscan.io/transaction/e1a0ade02144ad050e54fbdee02f7ec0c66f27cb077467c1190f45ab173a7162) |
| `stake1u8496dh8evwzcngs2zqd9zuyrykqq323vavcfhhltuxzc9c8cfsa0` | w11 owner (2024–25) | 28,501,924.00 | 2024-04-03 → 2025-03-23 | [`4a87a4110bcc4de20baa805a0c68fc805e45ae2f591ea93217589e50822a74d3`](https://cardanoscan.io/transaction/4a87a4110bcc4de20baa805a0c68fc805e45ae2f591ea93217589e50822a74d3) |
| `stake1uxf2huqdxhzdrhyjw5qytu6p3zygkecvhnnnc77wcxj72zq3h3hv5` | WAV12 owner | 20,005,700.00 | 2022-09-12 → 2024-02-14 | [`b38cdcc2d53fa586f4fac5910f7e57d4452a140322f09edd26fd0b55e953f629`](https://cardanoscan.io/transaction/b38cdcc2d53fa586f4fac5910f7e57d4452a140322f09edd26fd0b55e953f629) |
| `stake1uxe0y2kd…` | WAV1 owner (2024–) | 5,150,623.26 | 2024-11-11 → 2025-10-07 | [`e68f3079ec6dbd3e89239d1943b12551fd3379d250b2fd2fc85b72c278825aa9`](https://cardanoscan.io/transaction/e68f3079ec6dbd3e89239d1943b12551fd3379d250b2fd2fc85b72c278825aa9) |
| `stake1u8pcm5q2m2qel9682437gygz2e9xr62d7j3890nlpft7wzgqsgfhz` | WAV10 owner (2024) | 3,498,076.00 | 2024-04-01 → 2024-07-09 | [`fc541339aa1e820fb762f85948c825d11dcf4db8912e452fa1cfbeb2945434c9`](https://cardanoscan.io/transaction/fc541339aa1e820fb762f85948c825d11dcf4db8912e452fa1cfbeb2945434c9) |
| `stake1uydpj0spk3jx6n9kchpdtzlgqwq59rzedqy86nk82q7ug8gy45mdu` | w11 owner (2022–23) | 1,635,900.00 | 2023-07-13 | [`884bfa773fc02e61c9a291d8ae0e9df45e4c84390344419f67cf30048ccd91b6`](https://cardanoscan.io/transaction/884bfa773fc02e61c9a291d8ae0e9df45e4c84390344419f67cf30048ccd91b6) |
| `stake1uxph9lynh5z3hxvnxwz659l2e8jj9qcdw4d0tzcesh7hv3qjd2g42` | WAV2 owner (2024–) | 546,499.84 | | |

- **Collector → feeder:** 304,271,322 ADA. The first collector-to-feeder transfer was [`475dc91cf94621b74916cd016a5db6f4f6c427d5d00ce0450785d9202242f84a`](https://cardanoscan.io/transaction/475dc91cf94621b74916cd016a5db6f4f6c427d5d00ce0450785d9202242f84a), 23,499,900 ADA, 2022-07-29 17:16 CDT.
- **Feeder → Wallet A:** 178,577,838.21 ADA in 177 txs, 2021-08-10 → 2023-08-31; largest [`f19606b6ed18e16c93574d59be2feb958f1595d09caaa76f5d11fecd3b50c270`](https://cardanoscan.io/transaction/f19606b6ed18e16c93574d59be2feb958f1595d09caaa76f5d11fecd3b50c270).
- **Feeder → successor deposit address:** 128,168,067.07 ADA in 78 txs, 2023-09-29 → 2025-04-16; largest [`af7134491bb1a8eee8c51c2d121d849eb5b9f261c42a1dff83dd31a30bce2c22`](https://cardanoscan.io/transaction/af7134491bb1a8eee8c51c2d121d849eb5b9f261c42a1dff83dd31a30bce2c22).
- **Collector → successor deposit address:** 3,000,015.83 ADA, 2024-11-22, [`9553c0adec1263e4b06f94a1c87b363628037b967bb0437c3e4ce18acf2f6abb`](https://cardanoscan.io/transaction/9553c0adec1263e4b06f94a1c87b363628037b967bb0437c3e4ce18acf2f6abb).
- **No direct deposits.** No Wave pool owner key deposited into a likely-Binance address directly.
- **No returns to IOG.** No outflow was found from Wallet A, the feeder, the collector, the WAV1/WAV9/WAV10 owner keys, the operations wallet or the aggregator to the IOI invoice address `addr1q8dcgmlr67rhkqhmwq8c3h2gjce9pne8a2zntwe0l2zclag80hs90fk5emrln2pkjwskwwwnztp6pja5ttrtdp4paqcszjqdu9` or the IOGP reward account.

### 8. Context (EXTERNAL_CORROBORATION)
- **IOHK–Wave relationship.** IOHK anchored the cFund managed by Wave. In July 2020 IOHK invested in Wave, and Hoskinson became an adviser ([CoinDesk, 2020-07-06](https://www.coindesk.com/business/2020/07/06/iohk-invests-six-figure-sum-into-crypto-asset-manager-wave-financial)).
- **Wave's services.** Wave says it "manages the native token treasuries … of large protocols". It advertises "Asset disposal, liquidity management for concentrated positions" and liquidation of large positions across exchanges through Copper custody (Fundstrat/Wave deck, 2021-11).
- **WavePool.** WavePool says it runs "12+ private and public Cardano staking pools" ([wavepool.digital](https://www.wavepool.digital/)).
- **IOG's report.** It states that the Sawyers vehicle's staking rewards "were not misappropriated by any Cardano insiders". Nothing on-chain here contradicts the report's reconciliation.

### 9. Flow diagram
Source: `reports/hosk-crossref/2026-12-10/receipts/f27/flow-walletA-wave.mmd`.

```mermaid
flowchart TD
  IOGP["IOGP pool reward account<br/>stake1uxnwfdn9samwjqj6n3sfgtflxmca47l4dns8snkz0tp9v6c5nnhs3"] -->|"154.56M"| VYMU["Pass-through<br/>addr1vymu4620q8vqf4xsstfrk6dy72787syvezet8ujsdj2k3jsfvlx47"]
  LOTS["Two 64.33M lots, 2021-08-23"] --> VYMU
  VYMU -->|"907.11M"| AGG["Operator hub (aggregator)<br/>stake1uxt2ggq005kfm3uwe89emy3ka2zgdtrpxfarvz6033l3fqgve6ku2<br/>7,060 txs, 1.524B in/out (exact)"]
  VYMU -->|"155.49M"| OPS["Wave-program operations wallet<br/>stake1uy807crqvtpr0qq0ccvptgsvfvpaul2x3ae4vxlgcegrwgs4mltrr<br/>6,435 txs (exact)"]
  AGG -->|"102.90M"| OPS
  MIR["MIR tx 03b02cff… 2021-10-23<br/>318.2M unredeemed-voucher ADA<br/>(report: six Wave staking addresses)"] --> VEH["Sawyers vehicle keys (Wave SME 632)<br/>u9mymn64… / u887jryl… / +4"]
  OPS -->|"509.5 ADA ×6, 2021-10-13<br/>(10 days before MIR)"| VEH
  VEH -->|"13.74M, 2022-08-31 & 2022-10-31<br/>via addr1v98pnns6…"| AGG
  AGG -->|"204.35M"| K1["WAV1 owner 2021-09→2023-01<br/>stake1uxumgkky…"]
  AGG -->|"200.83M"| K9["WAV9 owner<br/>stake1u8uyvds0…"]
  AGG -->|"128.00M"| K10["WAV10 owner 2022-03→2023-03<br/>stake1u90z89xl…"]
  OPS -->|"64M, 2021-03-24"| K1
  K10 -->|"97.96M"| COL["Collector<br/>stake1uyjt4zyj35fpnjxwwxn46tg883nztzvvr6wx3x5e0n8388cv45cv4"]
  K1 -->|"46.53M"| COL
  K9 -->|"30.75M"| COL
  W2["WAV2 owner stake1uy88ueny… 56.04M<br/>w11 owner u8496dh8… 28.50M<br/>WAV12 owner uxf2huqd… 20.01M"] --> COL
  IO["IO-side wallet stake1u8nynuag…<br/>(report tx 63817ac1…, 2024-11-27)"] -->|"35.00M"| SME["WAV1 owner 2024-02→<br/>stake1uxe0y2kd…<br/>(likely Wave SME 1010, IO treasury)"]
  SME -->|"5.15M"| COL
  COL -->|"304.27M"| FEED["Feeder<br/>stake1uyx5y52u38x385y3ad0x3fn3kr26t43rr5e757sc0kftycg688gpn"]
  HUB["Hub (IOGP-burst lineage)<br/>stake1uygm7m8h…"] -->|"745.42M, 2021–22"| WA["Wallet A = exchange deposit address<br/>(swept with 4,916 other addresses)"]
  FEED -->|"178.58M, 2021-08→2023-08"| WA
  AGG -->|"5.00M, 2021-06-25"| WA
  FEED -->|"128.17M, 2023-09→2025-04"| DEP2["Successor deposit address<br/>addr1v85h0hrt7n7ez2hn3g79exs3v5cxl4p55tmhwnyncek4ctslh5djs"]
  COL -->|"3.00M"| DEP2
  WA -->|"swept ≈453.3M"| HOT["Likely-Binance hot wallets (F26)"]
  DEP2 -->|"swept"| HOT
```

## Leads
- **LEAD:** who signs for the operations wallet and the aggregator (Wave, its custodian Copper, or a client such as IOG or Sawyers).
- **LEAD:** which Wave client each deposit belonged to, and whether any deposited ADA was sold.
- **LEAD:** after 2025-04-16, `stake1u9khyyu47q0cvxqagakm8vgemhkrdss2c6n4r4mwfenh8wq3pdv9d` deposited 65.16M into the successor deposit address (2025-04-18 → 2026-05-21). Its link to this chain is not established.
- **LEAD (documentary, can be reconciled):** on 2022-11-25 Hoskinson posted "Cfund is my private vc that invests my personal money" ([X](https://x.com/IOHK_Charles/status/1596194212982460417)). Wave's cFund page ([archived 2023-05-22](https://web.archive.org/web/20230522025452/https://wavegp.com/funds/cfund/)) says "IOHK is currently the controlling interest-holder in the Fund". Hoskinson owns IOHK, so the two statements can describe the same arrangement from different sides.

## Caveats
- A deposit is not a sale. Custody, collateral, OTC settlement or later withdrawal are all possible; exchange records are not public.
- Wave runs per-client pools for several institutions. A key owning a Wave-run pool does not by itself show whose ADA it holds.
- The aggregator commingles clients, so UTXO-level attribution through it was not attempted.
- Registration certificates show which key signed as owner, not which company held that key.
- The deposit-address reading of Wallet A rests on the co-spend/sweep pattern, not on an exchange-published label.
- The IOGP-lineage link of the hub `stake1uygm7m8h…` comes from earlier findings and was not re-verified here.

## Receipts
- `reports/hosk-crossref/2026-12-10/receipts/f27/README.md`
- `reports/hosk-crossref/2026-12-10/receipts/f27/exact_totals.csv`
- `reports/hosk-crossref/2026-12-10/receipts/f27/ops_wallet_payments.csv`
- `reports/hosk-crossref/2026-12-10/receipts/f27/wave_pool_registrations.csv`
- `reports/hosk-crossref/2026-12-10/receipts/f27/flow-walletA-wave.mmd`
- IOG's report: https://www.adaredemptiontransparency.com/investigative-report.pdf

## Reproduce
```
curl -s -A curl/8.5.0 -X POST https://koios.beacn.workers.dev/api/v1/tx_info -H 'content-type: application/json' -d '{"_tx_hashes":["03b02cff29a5f2dfc827e00345eaab8b29a3d740e9878aa6e5dd2b52da0763c5","64238b123b3005321e5263956611d54e3abbc9041d67d0e497ae63e028961ec9","aa465fb56dbe0cb85c5d0265235ddab745c6f89d38833999d3432918a2e00b73","63817ac10638ad5cef3f84761e36ceb97f029f68f97ffbb2a76abd6a7c7882e0","2c73fb19ee37c6ea032d7eb148389f3b39d9d3d367b8f883ec2aebe4d00a0a71","475dc91cf94621b74916cd016a5db6f4f6c427d5d00ce0450785d9202242f84a"],"_inputs":true}'
curl -s -A curl/8.5.0 'https://koios.beacn.workers.dev/api/v1/pool_updates?_pool_bech32=pool134qwr4wczuvr5r9zvylhmxv2dtpevgtz4khn65tk4a7tkh9cd52'
```
