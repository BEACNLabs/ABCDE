# F25 — IOHK-lineage ADA deposited to an exchange in 2020, before "we never sold any ADA"

**Date:** 2026-12-10 · **Source:** Koios mainnet via the BEACN mirror; audio of the 2020-08-14 livestream (faster-whisper medium.en).
## Claim

On 2020-03-11 and 2020-06-17, **51,481,380 ADA** descended by single-input change hops from the IOHK main pile left after the 2017 spends (`1e229063…#0`, see [F24](F24_iohk_disclosed_holding_moved_2017.md)). It went to `DdzFFzCqrht3NbxHh4HbCiFWKwASqERy5DNZiHEewFdoNNxBkYUmg1VkfyDJJUjJcon3y5wCPatgti3AjgyKezW1EoEacJtbQvvbs1Wq`, a deposit address of an exchange, most likely Binance ([F26](F26_exchange_operator_chain_binance.md)). Another 147.6M ADA reached the same deposit address from two stake keys that delegated to the IOG11 and IOG12 pools. On 2020-08-14 Hoskinson said "We never sold any ADA. We never participated in any trading." A deposit is not a sale.

## Grade

`FACT` (the 51,481,380 ADA path and deposits) · `STRONG_INFERENCE` (that the receiving address is an exchange deposit address; operator in [F26](F26_exchange_operator_chain_binance.md)) · `STRONG_INFERENCE` (that the staging wallets are IOG-controlled) · **a sale is not shown.**

## Statement (audio-verified)
2020-08-14 livestream, [4kB_bnYNGlc at 1:17:54](https://www.youtube.com/watch?v=4kB_bnYNGlc&t=4674s). He is reading out and answering a viewer's accusation:
> "Fraud is pumping up the ADA market cap of $35 billion. You know, the market did that. We didn't do anything. It's called 2017, son. … People had it, had liquidity. **We never sold any ADA. We never participated in any trading.** But yes, we're fraudulent because you say so."

Context: the answer is about a 2017 accusation. The sentence itself carries no date limit.

## The UTxO-proven path from IOHK's disclosed holding to the deposit address
Deposit address: `DdzFFzCqrht3NbxHh4HbCiFWKwASqERy5DNZiHEewFdoNNxBkYUmg1VkfyDJJUjJcon3y5wCPatgti3AjgyKezW1EoEacJtbQvvbs1Wq` ([cardanoscan](https://cardanoscan.io/address/DdzFFzCqrht3NbxHh4HbCiFWKwASqERy5DNZiHEewFdoNNxBkYUmg1VkfyDJJUjJcon3y5wCPatgti3AjgyKezW1EoEacJtbQvvbs1Wq)).

| UTC | tx | what happens |
|---|---|---|
| 2017-12-08 | [`1e2290638406c1713b7bf211d7211407651b2279433a3d85c005624b411429e9`](https://cardanoscan.io/transaction/1e2290638406c1713b7bf211d7211407651b2279433a3d85c005624b411429e9) | #0 = 2,414,658,107.73 ADA, the IOHK main pile, a descendant of fa2d2a70 (see [F24](F24_iohk_disclosed_holding_moved_2017.md)) |
| 2020-02-20 23:30:31 | [`42555801df43afc300b210370967ea40de6826a2f0b1a3dd817f2448c8f7afc5`](https://cardanoscan.io/transaction/42555801df43afc300b210370967ea40de6826a2f0b1a3dd817f2448c8f7afc5) | spends 1e229063#0 (plus dust); #1 = 1,514,658,191.63 |
| 2020-02-20 23:31:31 | [`23d6ab0ee85004a7328bdb200ae62c905f55e3c2f21b1d0109e18001f35ff51c`](https://cardanoscan.io/transaction/23d6ab0ee85004a7328bdb200ae62c905f55e3c2f21b1d0109e18001f35ff51c) | #0 = 614,658,191.51 |
| 2020-02-20 23:32:31 | [`3e1f3dcd87a7dc3236d247aee2388e5affc501ab3cf34b77f11c25b36d02261c`](https://cardanoscan.io/transaction/3e1f3dcd87a7dc3236d247aee2388e5affc501ab3cf34b77f11c25b36d02261c) | #1 = 241,465,818.49 |
| 2020-03-11 15:27:11 | [`547f47b146464476c2da4184fa9123d147053b2e5c84d1f0ede1479a12afbd97`](https://cardanoscan.io/transaction/547f47b146464476c2da4184fa9123d147053b2e5c84d1f0ede1479a12afbd97) | **10 ADA test** to the deposit address, change 241,465,808.31 |
| 2020-03-11 15:34:11 | [`d632d8f487f156c2c91a46e15b066a22888aa2f71ed61bd2d33dd61f46b9590c`](https://cardanoscan.io/transaction/d632d8f487f156c2c91a46e15b066a22888aa2f71ed61bd2d33dd61f46b9590c) | **25,000,000 ADA → the deposit address** |
| 2020-03-11 18:18:11 | [`6166b4507b60665247d917a5344df42466cf01ba509ccf422a6cbfeadf0e9e64`](https://cardanoscan.io/transaction/6166b4507b60665247d917a5344df42466cf01ba509ccf422a6cbfeadf0e9e64) | 10 ADA test to the same address |
| 2020-03-11 18:24:11 | [`d7188dd6ae1c2060c05abb376cb8e345a376fdc427f9f83b2f9fa50c9456b764`](https://cardanoscan.io/transaction/d7188dd6ae1c2060c05abb376cb8e345a376fdc427f9f83b2f9fa50c9456b764) | **24,000,000 ADA → the deposit address** |
| 2020-06-17 15:53:31 | [`182b699c315dc549c8e8af8d8cfe1a5b2aec5bbee377c6f7301a223a3fe563f9`](https://cardanoscan.io/transaction/182b699c315dc549c8e8af8d8cfe1a5b2aec5bbee377c6f7301a223a3fe563f9) | 10 ADA test to the same address |
| 2020-06-17 15:58:51 | [`77eabde463dbcfd8c5588ba83b4516f8f62adefeed5e5d8d5b059e2debc88d66`](https://cardanoscan.io/transaction/77eabde463dbcfd8c5588ba83b4516f8f62adefeed5e5d8d5b059e2debc88d66) | **2,481,380 ADA → the deposit address** |

Every hop from `1e229063…#0` to `d7188dd6…` is a single-input transaction that spends the previous change output. The only exception is `42555801…`, whose extra inputs are public dust. **Total deposited: 51,481,380 ADA**, of which 49,000,000 went on 2020-03-11, near ADA's all-time low.

## Why it is an exchange deposit address
- Thousands of unrelated Byron wallets each paid this one address.
- Deposits are swept with other users' deposits at fixed :50 or :00 marks. Examples:
  - [`e2be1906b4d3e6e0ea1c5eba169e70abc20fb699529bcb04eaf01746ed2fe018`](https://cardanoscan.io/transaction/e2be1906b4d3e6e0ea1c5eba169e70abc20fb699529bcb04eaf01746ed2fe018), 2020-03-11 15:50:51 UTC
  - [`75ec0bb91c63276f5c2af95ae7ab362af198770d60d0a1a3e2a236ac06eccd3d`](https://cardanoscan.io/transaction/75ec0bb91c63276f5c2af95ae7ab362af198770d60d0a1a3e2a236ac06eccd3d), 2020-03-11 18:50:31 UTC
  - [`5df70263a2b53972e3b30e582383e978cd38f7abfe2aa1ed6a7aa613f800151c`](https://cardanoscan.io/transaction/5df70263a2b53972e3b30e582383e978cd38f7abfe2aa1ed6a7aa613f800151c), 2020-06-17 16:00:31 UTC
- The sweeps go into hot wallet `DdzFFzCqrhstmqBkaU98vdHu6PdqjqotmgudToWYEeRmQKDrn4cAgGv9EZKtu1DevLrMA1pdVazufUCK4zhFkUcQZ5Gm88mVHnrwmXvT`: 150,966 txs and 20.18B ADA throughput.
- The operator is identified in [F26](F26_exchange_operator_chain_binance.md) as **most likely Binance** (`STRONG_INFERENCE`).

## More deposits from IOG-pool-delegating staging wallets (Sep 2020 – Feb 2021)
- **The keys and their registration:** staging key `stake1uxghu8uzc88za5r7n6kghkc6e3y4m37tfrjk4jv8eqjljacqcwrs6` and pass-through `stake1uyypn995exmnwy7d0zvm22dn3kz0j7utyzg620qfplfvyxg2u42vm` were registered **99 seconds apart** on 2020-10-02:
  - [`b818f4273eeed5e90b36f2d04aa47bb45bbbefa7c74cf6647e38b56fbb3a259e`](https://cardanoscan.io/transaction/b818f4273eeed5e90b36f2d04aa47bb45bbbefa7c74cf6647e38b56fbb3a259e), 15:46:25 UTC
  - [`8e3f00bea65550e6e4ce4a83f4d0b9c54c7fbc459d280a0f48550f6c98369c8a`](https://cardanoscan.io/transaction/8e3f00bea65550e6e4ce4a83f4d0b9c54c7fbc459d280a0f48550f6c98369c8a), 15:48:04 UTC
- **First delegation, to IOG pools.** They delegated to two pools whose registered metadata is hosted on **pools.iohk.io**, from epoch 222 to 235:
  - the staging key to IOG11, `pool1x8ujs98g90dchw8kvu7u8jzntdh656u376fv7rv62e84jmznsr9`, with up to 78.9M active stake;
  - the pass-through to IOG12, `pool1welc4vthqtkvcf2e4adza90np6p7v7c4dmkmf567w3xr7ffqd72`, with up to 60.0M.
- **Re-delegation two minutes apart.** On 2020-12-10 both re-delegated within 2 minutes:
  - [`3042686be2c79fd7b1a053afaa98eee34285601b35e968c3c6bbe8179c5dfe39`](https://cardanoscan.io/transaction/3042686be2c79fd7b1a053afaa98eee34285601b35e968c3c6bbe8179c5dfe39), 11:30:41 UTC
  - [`51100a2ec4bc2178f30c157370eb8f88ce6a0268c3ced00cabeac31c3770a444`](https://cardanoscan.io/transaction/51100a2ec4bc2178f30c157370eb8f88ce6a0268c3ced00cabeac31c3770a444), 11:32:46 UTC
- **Inflow lineage.** At least 74% of the staging key's inflow traces to IOHK's disclosed holding. That includes 36.85M from the 70.48M branch of [`7a937c912e632a7890db6b9d677a6f282d3b337eb750d240c0ade10e3e87765c`](https://cardanoscan.io/transaction/7a937c912e632a7890db6b9d677a6f282d3b337eb750d240c0ade10e3e87765c) on 2020-07-30.
- **Deposits.** The two keys sent **50,635,053 + 96,950,115 ADA to the same deposit address**. The staging key's family sent another **150,728,789 ADA** through the single-customer Byron address `DdzFFzCqrhshiSwDjM8zXnr7u7zFy7Tb2FcGiTrYjSBxuciHcBHyDzqs25UMJEF8kMHvfc4zZVrTCfA7TMfb76rdF29c6bBSZZUPofLw` into the same operator's hot wallets.
- **Grade:** `FACT` for the flows and the delegation records. `STRONG_INFERENCE` that the keys are IOG-controlled: same-second-scale registration, delegation to IOG-hosted pools, and IOHK-lineage inflow. No key-control proof.

## Evidence

- `reports/hosk-crossref/2026-12-10/quotes_audio_verified.md`: the 2020-08-14 statement, audio-verified.
- `reports/hosk-crossref/2026-12-10/receipts/transcripts/4kB_bnYNGlc_4530.wav.txt`: the Whisper transcript of that segment.
- The transaction hashes in the tables above can be replayed with the Koios `tx_info` call below.

## Reproduce
```
curl -s -A curl/8.5.0 -X POST https://koios.beacn.workers.dev/api/v1/tx_info -H 'content-type: application/json' -d '{"_tx_hashes":["42555801df43afc300b210370967ea40de6826a2f0b1a3dd817f2448c8f7afc5","23d6ab0ee85004a7328bdb200ae62c905f55e3c2f21b1d0109e18001f35ff51c","3e1f3dcd87a7dc3236d247aee2388e5affc501ab3cf34b77f11c25b36d02261c","547f47b146464476c2da4184fa9123d147053b2e5c84d1f0ede1479a12afbd97","d632d8f487f156c2c91a46e15b066a22888aa2f71ed61bd2d33dd61f46b9590c","d7188dd6ae1c2060c05abb376cb8e345a376fdc427f9f83b2f9fa50c9456b764","77eabde463dbcfd8c5588ba83b4516f8f62adefeed5e5d8d5b059e2debc88d66","8e3f00bea65550e6e4ce4a83f4d0b9c54c7fbc459d280a0f48550f6c98369c8a","b818f4273eeed5e90b36f2d04aa47bb45bbbefa7c74cf6647e38b56fbb3a259e"],"_inputs":true}'
```

## Caveats
- A deposit is not a sale. Exchange trade records are not public. Custody, collateral, OTC settlement or later withdrawal are all possible.
- The 1,000-row cap on Koios `address_txs` means the deposit address's full transaction count is a range, not an exact number.
- Pool metadata hosted on pools.iohk.io is the operator's own declaration.
