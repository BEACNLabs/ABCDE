# First-person "never sold / nothing moved / 100%" statements: verification log

**Method.**
- **Video.** yt-dlp downloaded just the section around each timestamp. faster-whisper (`medium.en`, CPU int8, beam 5) transcribed it. The raw segment transcripts are in `receipts/transcripts/`, and timestamps are video offsets.
- **X posts.** Text comes from the archived scrape of @IOHK_Charles (31,550 posts, 2014-02-02 → 2026-12-10). Times are decoded from the post IDs.
- **Chain column.** It states what the ledger showed *on that date* for IOHK's disclosed output `fa2d2a70c0b5fd45cb6c3989f02813061f9d27f15f30ecddd38780c59f413c62#0` (see [F24](../../../findings/F24_iohk_disclosed_holding_moved_2017.md)).
- **Time zones.** UTC and US Central are both given.

## A. Checkable statements: "nothing moved", "entire allocation", "100%"
These can be tested against the chain. Ranked by strength.

| # | When (UTC / CT) | Where | Verbatim | Check | What the chain showed that day |
|---|---|---|---|---|---|
| 1 | 2019-04-25 (video date) | [hO8eOlMJggM 1:42:29](https://www.youtube.com/watch?v=hO8eOlMJggM&t=6149s) | "Sold no ADA, verifiable, provably so. We published, if you Google IOHK ADA holdings, you'll see a blog post. We publicly announced our address. **You can go to a blockchain explorer and see zero ADA has moved.** Never sold any ADA." | audio | 48,413,593.27 ADA had moved from the announced output in 8 spends, 2017-09-27 → 2017-12-08. **Contradicted.** |
| 2 | 2019-04-21 (video date) | [pBXZVrBQ6U8 17:58](https://www.youtube.com/watch?v=pBXZVrBQ6U8&t=1078s) | "And as we've publicly announced, **and you can see the address and nothing's moved from it**, so the people who say we're just divesting our ADA and living high on the hog, it's a complete lie. It's a provably complete lie." | audio | Same. **Contradicted.** |
| 3 | 2019-07-17 (video date) | [OlnZZ0Uq4JA 5:43](https://www.youtube.com/watch?v=OlnZZ0Uq4JA&t=343s) | "I will also remind everybody that IOHK has not sold any ADA. **We still have all the ADA that we got as compensation for our contract.** Anyone who says this is a liar. It's verifiably false. You can easily check the IOHK address. We made a public statement about it on our blog. My lifestyle is not funded by the sale of ADA." | audio | 2,414,658,107.73 of 2,463,071,701 remained (98.03%). **"All the ADA" contradicted.** |
| 4 | 2019-01-29 13:22 UTC / 07:22 CST | [X](https://x.com/IOHK_Charles/status/1090238682274152453) | "Iohk hasn't sold a single ada into market. **We still have our entire allocation.**" | text | 98.03%. **Contradicted.** |
| 5 | 2019-06-24 19:03 UTC / 14:03 CDT | [X](https://x.com/IOHK_Charles/status/1143233188006940672) | "Second, my trips, personal expenses and corporate expenses are not covered by ada. Iohk never sold ada. **We still have 100 percent of all of our ada.**" | text | 98.03%. **Contradicted.** |

## B. "Never sold" statements
A sale cannot be proved from the chain, but the timing matters.

| When | Where | Verbatim | Check | Chain context |
|---|---|---|---|---|
| 2017-12-28 02:45 UTC / 2017-12-27 20:45 CST | [X](https://x.com/IOHK_Charles/status/946210517823057920) | "Iohk never sold ada. The sale was done by another entity." | text | 20 days after spend 8 (22.33M). |
| 2018-02-08 16:49 UTC / 10:49 CST | [X](https://x.com/IOHK_Charles/status/961643268445421570) | "We sold our bitcoin holdings not Ada. IOHK hasn't sold any Ada." | text | 48.4M moved. |
| 2018-03-17 16:48 UTC / 11:48 CDT | [X](https://x.com/IOHK_Charles/status/975051244896247808) | "I haven't sold nor has iohk a single ada." | text | Same. |
| 2019-02-14 02:16 UTC / 2019-02-13 20:16 CST | [X](https://x.com/IOHK_Charles/status/1095869365340246018) | "… iohk hasn't sold a single ada." | text | Same. |
| 2019-04-21 | [pBXZVrBQ6U8 25:33](https://www.youtube.com/watch?v=pBXZVrBQ6U8&t=1533s) | "Furthermore, IOHK has never sold any of its ADA. You never bought any ADA from me." | audio | Same. |
| 2019-05-25 21:26 UTC / 16:26 CDT | [X](https://x.com/IOHK_Charles/status/1132397498033745922) | "Haven't sold a single ada. Not one [statement link] it's publicly verifiable." | text | The publicly verifiable record shows 48.4M moved. |
| 2019-10-06 | [qEySNR8NQvg 51:32](https://www.youtube.com/watch?v=qEySNR8NQvg&t=3092s) | "I mean, initially a large distribution, but IOHK never sold its ADA. So all the ADA trading had to come from Japan. So the stuff that went into Bittrex and Binance is trading there." | audio | Same. |
| 2020-08-14 | [4kB_bnYNGlc 1:17:54](https://www.youtube.com/watch?v=4kB_bnYNGlc&t=4674s) | "People had it, had liquidity. **We never sold any ADA. We never participated in any trading.** But yes, we're fraudulent because you say so." | audio | **51,481,380 ADA from the IOHK main pile had been sent to an exchange deposit address on 2020-03-11 and 2020-06-17 ([F25](../../../findings/F25_iohk_lineage_exchange_deposits_2020.md)).** A deposit is not a sale. Context: he was answering a 2017-era accusation. |
| 2023-06-29 15:56 UTC / 10:56 CDT | [X](https://x.com/IOHK_Charles/status/1674446869143928833) | "All of our Ada is staked" | text | Not tested here. |

## C. Personal statements
These cannot be tested on-chain, because his personal wallets are not identified.
- 2018-02-07 16:08 UTC / 10:08 CST, [X](https://x.com/IOHK_Charles/status/961270432841125888): "Haven't sold a single ada. I don't even get mine until 2019"
- 2020-03-07 17:00 UTC / 11:00 CST, [X](https://x.com/IOHK_Charles/status/1236335821717938176): "None. I never sold any ada." This was posted four days before the 49M exchange deposit in F25. That deposit was IOHK lineage, not shown to be personal.
- 2020-08-27 02:17 UTC / 2020-08-26 21:17 CDT, [X](https://x.com/IOHK_Charles/status/1298806924566237184): "Because I never sold my ada."
- 2025-11-04 13:56 UTC / 07:56 CST, [X](https://x.com/IOHK_Charles/status/1985707819040194724): "I didn't sell at 3 dollars"
- 2026-06-14, [06u1GjxQz_Y 1:04:51](https://www.youtube.com/watch?v=06u1GjxQz_Y&t=3891s), audio: "Certainly wasn't about the money because if it was, I would just sold my ADA at the beginning. It was at $1.48 when it first came out. I was a billionaire in 2017 and I had no legal requirements to vest. I held on for three straight years, didn't sell a single ADA."

## D. Later framing
- 2026-06-12, [BUyOnk21e3k 1:28:13](https://www.youtube.com/watch?v=BUyOnk21e3k&t=5293s), audio: "My ADA holdings were public record. 2017, we did a public disclosure of the ADA holdings of input-output, and we did a three-year voluntary vest. It's there. Different people work for the organization throughout the years, and **it's been distributed to various people throughout the years**, you know?"
- 2025-01-12 16:47 UTC / 10:47 CST, [X](https://x.com/IOHK_Charles/status/1878483934620614760): he says no ADA was "given" to IOG and puts the original value at about $8M in 2015.
- Not verified: FABT-b11EFc, 2025-02-04, about 30:43 ("we had 2.4 billion Ada… didn't sell any of it, sat on it, and then it went to two and a half cents"). The YouTube download failed with every player client, so this is captions only, and it is excluded from the findings.

## Caveats
- Upload dates are used for videos. A livestream's recording date can differ by a day.
- Whisper can mishear words. Every quote in this file is a full sentence that matches the auto-captions too. Listen at the link before you quote it.
- "Sold" cannot be proved from the chain. Only the "moved", "entire" and "100%" statements are tested as contradicted.
