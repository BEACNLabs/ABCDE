# F26 — The exchange behind the IOHK-lineage deposits: one operator from 2018 to 2026, most likely Binance

**Date:** 2026-12-10 · **Source:** Koios mainnet via the BEACN mirror; the tracer-study CSVs in this repo (`tracers/data/valid_deposits.csv`); public web pages cited inline.
## Claim

The deposit address that received the 2020 IOHK-lineage deposits ([F25](F25_iohk_lineage_exchange_deposits_2020.md)) was swept into hot wallets. Those hot wallets, a cold hub and a cold wallet holding about 2.035B ADA are linked on-chain into one operator active from 2018 to 2026. Three off-chain signals point to that operator being Binance: test deposits credited to Binance in a public tracer study, a user-relayed Binance support reply, and the scale of the wallets. No exchange-published list names these addresses. A deposit is not a sale.

## Grade

`FACT` (every link between the operator's wallets) · `STRONG_INFERENCE` (operator = Binance) · **a deposit is not a sale.**
Confidence: **HIGH that one operator ran every wallet below (PROVEN on-chain).** **MEDIUM-HIGH that the operator is Binance (INFERRED from three independent off-chain signals).** No exchange-published list names these addresses.

## The operator's wallets (full addresses)
| Role | Address / stake key | Active (UTC) |
|---|---|---|
| Byron cold hub | Ae2tdPwUPEYwFx4dmJheyNPPYXtvHbJLeCaA96o6Y2iiUL18cAt7AizN2zG | 2019-07-10 → (still 116M today) |
| Hot wallet 1 | DdzFFzCqrhstmqBkaU98vdHu6PdqjqotmgudToWYEeRmQKDrn4cAgGv9EZKtu1DevLrMA1pdVazufUCK4zhFkUcQZ5Gm88mVHnrwmXvT | 2018-12-06 → 2020-07-03 (150,966 txs, 20.18B ADA through) |
| Hot wallet 2 | Ae2tdPwUPEZ6xYrxCgRDM2NQFM5oajHEoJN3i9ZVV2AbsbvxoJBjVu3yP7W | 2020-07-03 → 2021-10-29 (100,761 txs) |
| Hot wallet 3 | addr1q8g77agasft90nnrln487665tf4nz9tt0z9df0l5z637yavnfrlkaatu28n0qzmqh7f2cpksxhpc9jefx3wrl0a2wu8qu5g9nq (stake1uxf53lmw7479rehspdstly4vqmgrtsuzev5nghplh748wrsz8scjy) | 2021-10-29 → 2022-07 (63,082 txs) |
| Float wallet | stake1u9nc2zdv49eynm0jstx4n47wv67e5ha4texen8jn0g8x5ssfcu2r5 | 2022 |
| Hot wallet 4 | addr1vy4nmtfc4jfftgqg369hs2ku6kvcncgzhkemq6mh0u3zgpslf59wr | 2022-03-08 → 2023-02-08 (178,806 txs) |
| Hot wallet 5 | addr1v94725lv4umktv89cg2t04qjn4qq3p6l6zegvtx5esu2zuqfd487u | 2023-02-08 → 2024-01-02 (404,489 txs) |
| Hot wallet 6 | addr1v804tgee0m3ww7z93zh64wr9flqh9psdhnxg6cykfudgulg6f633p | 2024-01-02 → 2024-08-28 |
| Current hot wallet | addr1vx7j284mqe59w2mka36gf5xq0hvu8ms2989553fk5qh3prcapfpj3 | 2024 → 2026 |
| Cold wallet (largest ADA address on Cardano, ~2.035B ADA, unstaked, stake key not registered) | addr1q8elqhkuvtyelgcedpup58r893awhg3l87a4rz5d5acatuj9y84nruafrmta2rewd5l46g8zxy4l49ly8kye79ddr3ksqal35g (stake1u9zjr6e37w53a474puhx606ayr3rz2l6jljrmzvlzkk3cmg0m2zw0) | 2020-08 → now |
| IOHK-lineage deposit address (2020) | DdzFFzCqrht3NbxHh4HbCiFWKwASqERy5DNZiHEewFdoNNxBkYUmg1VkfyDJJUjJcon3y5wCPatgti3AjgyKezW1EoEacJtbQvvbs1Wq | 2020 → 2021, swept into hot wallets 1 and 2 |

## Proof the wallets share one operator (on-chain, PROVEN)
All times are UTC; CT is in brackets.
1. **Cold hub refills hot wallet 1.** The cold hub sent 274,247,287 ADA to hot wallet 1 in 65 txs. The first was [`8f5ed2f6343877ea1f8dfd40a0c7b53bfda786ffec9e00003e3b1b2af67382bf`](https://cardanoscan.io/transaction/8f5ed2f6343877ea1f8dfd40a0c7b53bfda786ffec9e00003e3b1b2af67382bf) (2019-08-03 01:00:31 [2019-08-02 20:00 CDT], 2,000,000). The last was [`890ae7a21f02213d7a466757ee132f919b62e0830ac24f275bd29e5408f29e9f`](https://cardanoscan.io/transaction/890ae7a21f02213d7a466757ee132f919b62e0830ac24f275bd29e5408f29e9f) (2020-07-03 11:11:11, 46,247,286.83).
2. **Hot wallet 1 opens hot wallet 2.** Tx [`44185cb3f05b38bcc8f0562277e7ad581a70fbced49ea59478d092f47bac24b0`](https://cardanoscan.io/transaction/44185cb3f05b38bcc8f0562277e7ad581a70fbced49ea59478d092f47bac24b0) (2020-07-03 08:13:11 [03:13 CDT]) is a 10 ADA test from hot wallet 1 to hot wallet 2. That same day hot wallet 1 sent its last funds and went quiet.
3. **One transaction funds hot wallet 2 and the 2B cold wallet.** Tx [`c35744789eea4f2f322a04c00dd22cb99a768940599729a983a9e932396f995b`](https://cardanoscan.io/transaction/c35744789eea4f2f322a04c00dd22cb99a768940599729a983a9e932396f995b) (2020-08-18 02:36:42 [2020-08-17 21:36 CDT]) has a single input, the cold hub (671,264,754.99 ADA). It has two outputs: 43,000,000 to hot wallet 2 and 628,264,754.81 to the cold wallet. Tx [`d0a54bee5400a90f7f6ec8713b0eed2158d94776ab10ef6af458fd75053a1bcf`](https://cardanoscan.io/transaction/d0a54bee5400a90f7f6ec8713b0eed2158d94776ab10ef6af458fd75053a1bcf) (2020-08-22) repeats the pattern: 40,000,000 to hot wallet 2 and 759,999,999.65 to the cold wallet. In all, the cold hub sent 3,213,586,965 ADA to the cold wallet.
4. **Hot wallet 2's final sweep goes to hot wallet 3.** Tx [`4c17dab4debe0a4b769889cc3ef6147ba16aa81444796222640e7660c8824f02`](https://cardanoscan.io/transaction/4c17dab4debe0a4b769889cc3ef6147ba16aa81444796222640e7660c8824f02) (2021-10-29 11:46:52 [06:46 CDT]) moves 47,497,048.97 ADA, and hot wallet 2 never spent again.
5. **Hot wallet 3, the float wallet and hot wallet 4 are linked.** The float wallet's coins fund hot wallet 4's first tx, [`a8e49275d4e6295ba28f1f8ace07235085b2a11117fa59dc716d17d774ee7769`](https://cardanoscan.io/transaction/a8e49275d4e6295ba28f1f8ace07235085b2a11117fa59dc716d17d774ee7769) (2022-03-08 10:55:45 [04:55 CST]). Hot wallet 3 later sent the float wallet 25.6M (Jul 2022), and hot wallet 4's early inflows include 4,000,010 from the cold hub.
6. **Hot wallet 4 hands off to hot wallet 5, 41 minutes apart.** Hot wallet 4's last send was [`c79b04aff587f620fe3f4a87ffb7adbd7d4975a3b0de566745cfcc7ae62565ef`](https://cardanoscan.io/transaction/c79b04aff587f620fe3f4a87ffb7adbd7d4975a3b0de566745cfcc7ae62565ef) (2023-02-08 06:42:01, to the cold hub). Hot wallet 5's first receipt was [`090b1a8d90d5fcc9216d8f716056deb32f7201f5eb5bbf9f52c24bbc2ed4c60a`](https://cardanoscan.io/transaction/090b1a8d90d5fcc9216d8f716056deb32f7201f5eb5bbf9f52c24bbc2ed4c60a) (2023-02-08 07:23:56). Both wallets also pay the cold hub.
7. **Hot wallet 5 → cold wallet → hot wallet 6, the same coins within 23 minutes.**
   - Tx [`88de25b6eb4bc3c299c52d461b9246e7419ce3f972a967d2c30cf2201dfbe3d3`](https://cardanoscan.io/transaction/88de25b6eb4bc3c299c52d461b9246e7419ce3f972a967d2c30cf2201dfbe3d3) (2024-01-02 07:42:13 [01:42 CST]) sends 19,904,515 ADA from hot wallet 5 to the cold wallet.
   - Tx [`a49f2a61764479d953e324472a37362b7408806a956cfdb143fff13ee8a351f7`](https://cardanoscan.io/transaction/a49f2a61764479d953e324472a37362b7408806a956cfdb143fff13ee8a351f7) (2024-01-02 08:05:19) spends **that exact UTxO** (88de25b6…#0) and sends 50,000 ADA to hot wallet 6. That is hot wallet 6's first tx.
   - Hot wallet 5's final sweep is [`29d7d91343b33517388f28f27eedf2f5d2d292b4fa0ca11f3284204fa8d30df0`](https://cardanoscan.io/transaction/29d7d91343b33517388f28f27eedf2f5d2d292b4fa0ca11f3284204fa8d30df0) (08:06:59), 100 seconds later. Hot wallet 5 sent 57,674,307 ADA to the cold wallet that day.
8. **Later hot wallets retire into the same cold wallet.**
   - Hot wallet 6 sent 63,777,765 ADA there (5 txs, 2024-08-28, e.g. [`1f257ec5469e8819abeff9ed3e773d6ab8cfe3b1bb28a8c863e21f11e6f77ce0`](https://cardanoscan.io/transaction/1f257ec5469e8819abeff9ed3e773d6ab8cfe3b1bb28a8c863e21f11e6f77ce0)).
   - The current hot wallet sent 43,653,476 ADA there (11 txs, 2026-10-29, e.g. [`41a29df4141c201a6834681dea015247d6152b3610da6add7e6e88fd12514d0e`](https://cardanoscan.io/transaction/41a29df4141c201a6834681dea015247d6152b3610da6add7e6e88fd12514d0e)).
9. **Negative check: not Kraken, not Coinbase.**
   - Hot wallet 5 paid withdrawals into the Kraken-labelled custody cluster stake1u833p40y8cm07ra9wgrqgp70z6khc5pttrena97c6en6p8c7pzxda (7 outputs, 136,093 ADA on 2024-01-02), so it is a different exchange from Kraken.
   - Coinbase did not list ADA until 2021, so hot wallet 1 (2018–20) cannot be Coinbase.

## Why the operator is most likely Binance (INFERRED)
1. **Tracer study, four independent depositors.**
   - The public Genesis Trail / Red-or-Blue-Pill tracer study (https://tracer.adagenesistransparency.com; data mirrored in the BEACNLabs/ABCDE repo, tracers/data/valid_deposits.csv) lists Binance deposits from four distinct participant wallets: stake1u89yxglv…, stake1u9gcdqyq…, stake1uxtmp730… and stake1u8kd52zq….
   - Two of those deposit addresses sweep into hot wallet 6: addr1v852389nj4fsr4z2wj460mpzj8tp0fdhfsm7f75uyvysuqqahxyck and addr1v8ce8ny4d8vrr2zltlarqvzyeydfkp8905p4wgrykgw6ypsumvxtr.
   - The other two sweep into the current hot wallet: addr1v8yq8tt8d024nn03hamg2d35zsn4u5nsaqkfzx2n37j8cccfy5gxs and addr1vygh5z0yneazanzp0pjvyzpmh64mq3s8fy6ys7jx6lqh9kqupgerq.
   - Both hot wallets retire into the same cold wallet.
   - The study itself left "Binance" unresolved, because each claim came from one participant and it did not join the hot wallets. The on-chain links above join them.
2. **Binance support, relayed by a user.**
   - Reddit r/cardano, 2022-11-22 (https://www.reddit.com/r/cardano/comments/z28o44/binance_reserves_for_ada_are_not_complete_anyone/): "Binance support today confirmed me they also own this wallet: https://cardanoscan.io/address/addr1vy4nmtfc4jfftgqg369hs2ku6kvcncgzhkemq6mh0u3zgpslf59wr that holds today 248,383,529 ADA its there non staking wallet."
   - That is hot wallet 4. The source is second-hand and unverified.
3. **Scale and shape.**
   - The cold wallet is the single largest ADA address, with 2.035B ADA, unstaked, and its stake key has never been registered.
   - The hot wallets process 100k–400k txs a year.
   - Rich-list watchers have guessed "Binance cold wallet" (Reddit, 2024-05-26: https://www.reddit.com/r/cardano/comments/1d0v64e/cardano_top_accounts/).
   - Only a top-tier exchange fits this scale. This signal is consistent with Binance but does not prove it.

## What this changes in the IOHK story
- The 51,481,380 ADA of IOHK-lineage ADA deposited on 2020-03-11 and 2020-06-17 went to a deposit address of this operator, **most likely a Binance account**. The deposit address is DdzFFzCqrht3Nb…, swept into hot wallet 1 within about 16 minutes.
- Wallet A (DdzFFzCqrhsrXsbkxPpSvhAMXrj8tuEWVk7obBSnCvRnhsJw1BryyuHquGX4eYyFTBhqqwtThiBYrP61pQWMMcwUgp6f6Xwj1iSnQrCa) was fed by the IOGP-pool hub. It was swept into the same operator's hot wallets:
  - 248.02M to hot wallet 2
  - 15.08M to hot wallet 3
  - 67.55M to hot wallet 4
  - 122.66M to hot wallet 5
  - **≈453M in total, 2021–2023**
- **Correction (2026-12-10):** an earlier version said Wallet A "paid the hot wallets directly, not through per-user deposit addresses". Wallet A is very likely itself an exchange deposit address of this operator: its spending transactions co-spend it with 4,916 other Byron addresses that take deposits from unrelated senders, the pattern of an exchange sweeping customer deposits. See [F27](F27_wallet_a_deposit_address_wave_pool_owners.md). So the direct-payment reading above no longer holds. Who deposited into Wallet A is traced in F27.
- The Wallet A feeder stake1uyx5y52u38x385y3ad0x3fn3kr26t43rr5e757sc0kftycg688gpn also **received** 17.25M from the same operator's hot wallets (withdrawals): 9.58M from hot wallet 5, 4.78M from hot wallet 4 and 2.89M from the current hot wallet. So money flowed both ways.
- A deposit to an exchange is **not proof of a sale**. Custody, collateral, OTC settlement or a later withdrawal are all possible. Binance trade records are not public.

## Evidence

- `tracers/data/valid_deposits.csv`: the tracer-study deposit claims credited to Binance.
- The transaction hashes listed above can be replayed with the Koios `tx_info` call below.
- `reports/hosk-crossref/2026-12-10/quotes_audio_verified.md`: the dated statements compared with the chain.

## Reproduce
```
curl -s -A curl/8.5.0 -X POST https://koios.beacn.workers.dev/api/v1/tx_info -H 'content-type: application/json' -d '{"_tx_hashes":["c35744789eea4f2f322a04c00dd22cb99a768940599729a983a9e932396f995b","88de25b6eb4bc3c299c52d461b9246e7419ce3f972a967d2c30cf2201dfbe3d3","a49f2a61764479d953e324472a37362b7408806a956cfdb143fff13ee8a351f7","29d7d91343b33517388f28f27eedf2f5d2d292b4fa0ca11f3284204fa8d30df0","44185cb3f05b38bcc8f0562277e7ad581a70fbced49ea59478d092f47bac24b0","4c17dab4debe0a4b769889cc3ef6147ba16aa81444796222640e7660c8824f02"],"_inputs":true}'
```

