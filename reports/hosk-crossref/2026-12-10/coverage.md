# Source coverage, evidence limits and replay instructions

**AUDIT_REVIEW_CUT** · December 10, 2026 UTC. A mainnet Koios reference point was block **14,309,184** at **03:05:55 UTC**. Claims and evidence were cross-referenced at the level of the transaction output, action index, dated post, or timestamped media passage. Subsequent read-only requests checked historical events and the status of selected outputs.

The final transcript inventory is fixed at **03:43 UTC** so that the moving Space queue can be reproduced. It covers **751 completed transcript files** and a separate screen of **four completed, transcript-free recordings**. X speaker rosters establish that Hoskinson was listed in all four. The archive’s own transcript, index and spend-table limitations are detailed below.

The register has **158 selected assertions from 102 distinct source records**, including **41 reply rows, 15 post/quote/posted-clip rows, 61 YouTube-origin rows and 41 Space rows**. Several statements from one source may be independently testable. The additional source-level screening below is broader than that register. The principal forensic limit is access to off-chain payee and cost records. Attribution to Hoskinson personally requires stronger evidence than a role at IO, an address label, a delegation or an adjacent transaction.

| Source | What was available | Most important constraint |
|---|---|---|
| A · X audio | 43 X transcript JSONs at the fixed 03:43 UTC cutoff, comprising 40 full Spaces and three clips. Four additional complete audio-only Spaces were screened separately. | Moving queue, reposted clips and multi-speaker ASR. |
| B · YouTube and other media | 707 regular transcripts plus one preserved deleted video. | 45 catalog IDs missing transcripts and audio in the inspected archive. |
| C · X posts and replies | 1,588 posts, including 606 replies, and 1,021 referenced records. | About 5% of the stated lifetime output, heavily date-clustered. |
| D · Combined index | 709 media and 17,548 chunks. | No text posts or full Spaces indexed. |
| E · Spending traces | 55 exported tables, governance and NIGHT views, genesis traces, prior targeted case files. | Historical cutoff and important mislabeling of proposal submissions. |
| F · Direct PostgreSQL | The mainnet catalog query could not execute. | No direct db-sync SQL results were available. |
| G · BEACN Koios | Mainnet proposals, spendable rewards, transactions, native assets, addresses and pool records. | Chain events establish transfer and time. Names or fiat settlement need separate records. |
| H · Discovery notes and lists | Original brief, source summary, five URL lists and one empty supplementary list. | A shared link or a host’s feed does not establish that Hoskinson spoke. |

All quotations, voice attributions and projections should be used with their context. “Confirmed” means the recorded fact can be reproduced by the cited evidence. A LEAD needs the additional proof specified. Import source_id as text when using a spreadsheet to preserve long X IDs. The date column of claims.csv gives the date of publication or recording, including a full UTC timestamp where available. The claim column carries event dates or deadlines when they differ. Matched transaction references include a #index when the action or output index matters. A transaction listed against an exploration or forecast may establish a later result or cancellation only. The CSV uses the requested four source types: the attributed audio excerpt posted by @FredCardano is classified as a post, with its publisher, native post ID, archive audio ID, URL and offset. The deleted YouTube-origin recording is identified by its neutral archive ID and [public transcript](../../../data/hosk-transcripts/deleted/deleted_2026-12-08.json). Reposts and other panelists’ views were not attributed to Hoskinson.

### A. X audio and transcript inventory

At the 2026-12-10 03:07 UTC transcription snapshot, 40 X JSON files contained 47,840 timestamped snippets and about 70.3 hours through the last recorded snippet. Of these, 37 were full Spaces and three were posted video clips. The earliest and latest recordings were 2022-09-22 and 2026-11-23. Of the 186 distinct URLs then in x_urls.txt, 39 had transcripts. One pre-existing clip was outside that queue. The ingest log contained 39 OK and 59 FAIL lines; 59 distinct queued URLs appeared in its failure lines and 88 further queued URLs had neither a transcript nor a failure line. A failure line records an attempt, not permanent loss.

Each JSON record has video_id, title, date, url, source_status, and snippets with start, duration and text. The ingest script uses faster-whisper base.en without speaker labels. The date copied into JSON is the upload date, which can precede the live event. For each full Space below we independently requested public X metadata through yt-dlp in no-download/no-cache mode. Host is uploader_id; event date is release_timestamp converted to UTC. Clip dates use the post timestamp and the credited account published the clip. The original Space host of those three clips is unconfirmed. The linked native source is the timestamp reference; offsets for a clip run from the clip start. H denotes the discovery-summary line, which is discovery evidence.

| Archive ID | Event or post date UTC | JSON date | Host or clip publisher | Native source | H line |
|---|---|---|---|---|---|
| x_1dRKZMBXqoVxB | 2022-09-22 | 2022-09-22 | @IOHK_Charles | [Vasil Hardfork Watch Party with Charles](https://x.com/i/spaces/1dRKZMBXqoVxB) | 54 |
| x_1mrGmkdlkpzxy | 2022-10-25 | 2022-10-19 | @BakerHostetler | [Bulls, Bears, and Blockchain: BakerHostetler Fireside Chat Series](https://x.com/i/spaces/1mrGmkdlkpzxy) | 139 |
| x_1djGXlkmXoPGZ | 2022-12-13 | 2022-12-13 | @IOHK_Charles | [Hangout with Charles](https://x.com/i/spaces/1djGXlkmXoPGZ) | 53 |
| x_1kvJpmZlvWXxE | 2022-12-26 | 2022-12-26 | @IOHK_Charles | [Special Twitter space with Charles and William Hoskinson](https://x.com/i/spaces/1kvJpmZlvWXxE) | 52 |
| x_1gqxvyMlnRqJB | 2023-01-01 | 2023-01-01 | @IOHK_Charles | [New Years Eve Hangout with Charles](https://x.com/i/spaces/1gqxvyMlnRqJB) | 51 |
| x_1OdKrzZpvMYKX | 2023-04-09 | 2023-04-09 | @IOHK_Charles | [Live Space with Charles Hoskinson. Let's chat about anything](https://x.com/i/spaces/1OdKrzZpvMYKX) | 48 |
| x_1lPKqBeAdDeGb | 2023-05-31 | 2023-05-24 | @WorldMobileTeam | [World Mobile Community Update](https://x.com/i/spaces/1lPKqBeAdDeGb) | 130 |
| x_1lPKqBVdmPYGb | 2023-06-09 | 2023-06-08 | @proofoftalk | [Trust in Web3: A Candid Conversation with Industry Titans](https://x.com/i/spaces/1lPKqBVdmPYGb) | 129 |
| x_1MnGnpQdBMXxO | 2023-06-10 | 2023-06-10 | @IOHK_Charles | [let's talk crypto](https://x.com/i/spaces/1MnGnpQdBMXxO) | 47 |
| x_1lDxLnyeWlQGm | 2023-06-16 | 2023-06-16 | @IOHK_Charles | [live from Pacific Ocean hunting Aliens](https://x.com/i/spaces/1lDxLnyeWlQGm) | 46 |
| x_1BRJjZPWgvQJw | 2023-07-30 | 2023-07-30 | @IOHK_Charles | [Hangout with Charles](https://x.com/i/spaces/1BRJjZPWgvQJw) | 45 |
| x_1mnxeRAAjZrKX | 2023-08-21 | 2023-08-17 | @ClaysAfterDark | [Clays After Dark](https://x.com/i/spaces/1mnxeRAAjZrKX) | 128 |
| x_1OwxWwXvaZqxQ | 2023-08-23 | 2023-08-23 | @IOGroup | [Introducing SanchoNet](https://x.com/i/spaces/1OwxWwXvaZqxQ) | 127 |
| x_1mnxeRgElLqKX | 2023-08-29 | 2023-08-25 | @IOGroup | [Exclusive Fund10 Twitter Space](https://x.com/i/spaces/1mnxeRgElLqKX) | 126 |
| x_1MYGNgwPXbXJw | 2023-08-31 | 2023-08-28 | @WorldMobileTeam | [World Mobile Community Update](https://x.com/i/spaces/1MYGNgwPXbXJw) | 124 |
| x_1BdxYrlBDpyKX | 2023-09-30 | 2023-09-30 | @coc_space | [Cardano Over Coffee Live with Charles NFTxLV](https://x.com/i/spaces/1BdxYrlBDpyKX) | 122 |
| x_1nAJEamDyvgJL | 2023-10-10 | 2023-10-05 | @IOGroup | [📢Introducing Midnight](https://x.com/i/spaces/1nAJEamDyvgJL) | 121 |
| x_1mnxepMromoJX | 2023-10-22 | 2023-10-22 | @IOHK_Charles | [Hang out with Charles](https://x.com/i/spaces/1mnxepMromoJX) | 42 |
| x_1mrGmyXknQWGy | 2023-11-18 | 2023-11-18 | @IOHK_Charles | [Hangout with Charles](https://x.com/i/spaces/1mrGmyXknQWGy) | 41 |
| x_1lPJqbjaEdQxb | 2023-12-22 | 2023-12-16 | @CheekyCrypto | [Cardano uncensored with Charles Hoskinson](https://x.com/i/spaces/1lPJqbjaEdQxb) | 119 |
| x_1OdKrjbRdzwKX | 2024-02-21 | 2024-02-21 | @jj_siler | [Hangout with Charles](https://x.com/i/spaces/1OdKrjbRdzwKX) | 112 |
| x_1MYxNoXrdoPKw | 2024-04-04 | 2024-04-01 | @ClaysAfterDark | [Clays After Dark](https://x.com/i/spaces/1MYxNoXrdoPKw) | 101 |
| x_1LyxBnQbWVPxN | 2024-04-26 | 2024-04-23 | @Genzio | [All in this Together- Interoperability, Decentralization, & The Future](https://x.com/i/spaces/1LyxBnQbWVPxN) | 36 |
| x_1jMJgmXgQDqKL | 2024-05-23 | 2024-05-22 | @CryptoConANZ | [Crypto Roundtable](https://x.com/i/spaces/1jMJgmXgQDqKL) | 91 |
| x_1OyJAWWaLEgKb | 2024-06-15 | 2024-06-15 | @IOHK_Charles | [Ask Charles Anything including ICC Questions](https://x.com/i/spaces/1OyJAWWaLEgKb) | 34 |
| x_1djxXraDkVoGZ | 2024-08-12 | 2024-08-11 | @rod_drmz | [Cardano Ministry #130](https://x.com/i/spaces/1djxXraDkVoGZ) | 87 |
| x_1dRKZdaVYnzJB | 2025-02-05 | 2025-01-31 | @benohanlon | [🏛️ CARDANO; Connecting Delegates & dReps on the Path to Governance](https://x.com/i/spaces/1dRKZdaVYnzJB) | 30 |
| x_1eaJbWdyRpZxX | 2025-02-14 | 2025-02-11 | @benohanlon | [🖋️ Cardano: For the ❤️ of Wallets, Governance & the Roadmap](https://x.com/i/spaces/1eaJbWdyRpZxX) | 68 |
| x_1jMJgkNEaWmJL | 2025-02-14 | 2025-02-13 | @bigpey | [Charles x bigpey talk Cardano!](https://x.com/i/spaces/1jMJgkNEaWmJL) | 67 |
| x_1lPKqMajOrmKb | 2025-02-22 | 2025-02-22 | @IOHK_Charles | [Let's Talk Budget](https://x.com/i/spaces/1lPKqMajOrmKb) | 28 |
| x_1kvJpyZjOPoxE | 2025-04-14 | 2025-04-11 | @cryptstitution | [DRep Forum: The IO Budget Proposals](https://x.com/i/spaces/1kvJpyZjOPoxE) | 26 |
| x_1lDxLzRzOBQGm | 2025-05-11 | 2025-05-11 | @IOHK_Charles | [Crypto Chat with Charles](https://x.com/i/spaces/1lDxLzRzOBQGm) | 23 |
| x_1923449131277676545 | 2025-05-16 | 2025-05-16 | @FredCardano | [FRED](https://x.com/FredCardano/status/1923460979733512555) | 164 |
| x_1923452654765662209 | 2025-05-16 | 2025-05-16 | @FredCardano | [FRED](https://x.com/FredCardano/status/1923460989095137422) | 163 |
| x_1923455876741869568 | 2025-05-16 | 2025-05-16 | @FredCardano | [FRED](https://x.com/FredCardano/status/1923460996808704098) | — |
| x_1OwGWXNvXoDJQ | 2025-07-31 | 2025-07-28 | @builder__dao | [CB DAO Weekly Space. dRep and Community Concerns and DAO updates](https://x.com/i/spaces/1OwGWXNvXoDJQ) | 63 |
| x_1mnxeNogRVNKX | 2025-12-10 | 2025-12-10 | @EpochsEnd | [Epochs End 599](https://x.com/i/spaces/1mnxeNogRVNKX) | 57 |
| x_1dKrPErwLrzJX | 2026-03-02 | 2026-03-02 | @coc_space | [🌙 Midnight Over Coffee ☕️ w/ @IOHK_Charles](https://x.com/i/spaces/1dKrPErwLrzJX) | 14 |
| x_1lKQRvzPZvkGE | 2026-04-22 | 2026-04-22 | @IOGroup | [Kick-Off: The Cardano 2026 Proposals by IOG](https://x.com/i/spaces/1lKQRvzPZvkGE) | 56 |
| x_1NgyQVaMJpBnoo | 2026-11-23 | 2026-11-23 | @IOHK_Charles | [hangout with charles](https://x.com/i/spaces/1NgyQVaMJpBnoo) | 5 |

### B. YouTube and other archived media

The 752 distinct catalog IDs and video URLs span 2013-07-22 through 2026-12-07. There were 707 regular YouTube transcript JSONs, all in the catalog, leaving 45 catalog IDs without transcripts. An additional video posted 2026-12-08, described by the archive as deleted, had an archived MP4 and a [public faster-whisper transcript](../../../data/hosk-transcripts/deleted/deleted_2026-12-08.json). Across the 708 videos, 649,544 timestamped snippets span approximately 432.1 hours through the last snippet. These are lengths of captured recordings, not hours hand-reviewed.

The YouTube source inventory contained 697 metadata files, 1,394 raw caption files in JSON3 format, 600 OPUS recordings and one MP4. The initial X inventory contained 44 OPUS files, four M4A files and partial downloads. No additional raw subtitle files or separate YouTube directory were found. The catalog provides video ID, date and URL. Transcript files add title and timestamped snippets. Source archive utilities fetch transcripts, convert captions, backfill missing captions, download audio, sync catalogs, transcribe preserved recordings, ingest completed Spaces, build the searchable index and run queries. The two caption files per video are alternative encodings.

All transcript JSONs present at the snapshot were screened across 50,479 nonempty 36-second windows, adding three neighboring snippets on each side. A context term (e.g. treasury, budget, Cardano Foundation, EMURGO, voucher, audit, ADA, Midnight, Glacier, Catalyst, grant, vendor or integration) plus an amount, financial/action verb or voucher/Glacier marker flagged 6,239 windows, including overlapping or incidental matches. Review prioritized relevant titles, explicit financial quantities, speaker introductions and the sentences before and after the amount. Claims listed in the CSV are selected assertions, not a word-perfect transcript or a census of semantic claims. The method can miss unrecognized names, isolated promises, long-range pronoun references and ASR errors. The original full-corpus pass used existing captions. Three high-impact excerpts were subsequently checked against decoded original audio as described below. Speaker diarization was unavailable.

### C. X posts, replies and quotes

At extraction, the SQLite and JSONL copies contained exactly 1,588 unique @IOHK_Charles records. SHA-256 of the normalized text (note_tweet.text when present, otherwise text) matched the database for every ID. The first record is 2016-12-21 12:58:35 UTC, the last 2026-12-10 00:22:12 UTC (December 9 Central). This is approximately 5% of the user's estimated 31,700 lifetime posts. There are 606 replies, 214 quotes, 309 retweets and 459 plain posts. No record is both a reply and quote. The sample spans 243 dates. The yearly counts for 2016 through 2026 are 50, 50, 49, 50, 98, 100, 100, 224, 273, 294 and 300. In particular, every 2017 record was posted on December 31.

The database has a posts table (IDs, UTC times, full text, conversation, reply/quote/retweet relationships, URLs, entities and engagement), its external-content FTS5 index, and refs (ID, author, username, UTC time, text). refs.jsonl and refs both contained 1,021 records. Joined references or other archived posts supplied 552/606 immediate reply parents and 188/214 quoted posts. The archive supplied 873 conversation IDs, 793 entity-bearing posts and 37 long-post expansions. Some text stops mid-sentence in both the database and the source JSONL. Exact-match parity establishes faithful ingestion, not completeness at X. posts.jsonl SHA-256 e74da08d9ab799249ec995e6ee48f9e9c65ccfceeeb8b85123eec5756238a41e. refs.jsonl SHA-256 f92b0da8907585c77b8468d4ca84df1e52e94e8c394693c87185bd3524f2d2ea. Newer posts and refetched expansion fields may change these counts.

Schema-first read-only URI with immutable=1 on databases without visible WAL sidecars. The FTS5 expression in queries.sql produced 349 hits, 196 after excluding retweets. An additional regular-expression pass covered all 1,588 post texts and expanded parents/quotes for the 820 replies/quotes, locating short responses invisible to keyword-only searches. Screen terms outside the FTS query included CF, RATS, ADA, currency symbols, amount abbreviations, addresses, DReps, stablecoins, treasury, wallet, cards and founders. Row-level conversation queries recovered available same-thread account posts for high-priority candidates. Dates on X rows are UTC publication dates. In claims.csv quote posts are typed post, and another speaker’s quoted financial figure is distinguished in the prose. January 2026 onward, use “the account said” unless another source authenticates personal authorship: on 2025-12-27 it announced a digital twin, with later public reporting, without a per-post signer. [Account announcement](https://x.com/IOHK_Charles/status/2004785457209770092) [CoinDesk interview description](https://www.youtube.com/watch?v=cjGMCpAMnFk)

D's schema has videos/chunks, text FTS5 and a vector index. There is no posts table and no source_type column. The two databases must be joined in analysis, rather than treating a failed post match in hosk.db as evidence of absence. The x_posts README likewise describes the separation. No archive builder was run.



### D. Combined index

hosk.db contained 709 media rows and 17,548 overlapping chunks covering those 709. The videos table stores video_id, title, date, url and audio_path; chunks stores id, video_id, start_sec, end_sec, text and source_url. It has FTS5 text and vec0 384-dimension embedding tables. Date range was 2013-07-22 to 2026-12-08. SQL using canonical URLs found 707 YouTube rows, one [preserved video transcript](../../../data/hosk-transcripts/deleted/deleted_2026-12-08.json) and one X clip; there were zero full Space or text-post rows. At the initial 40-file X snapshot, 39 X transcripts lay outside the index. At the final 43-file cutoff, 42 lay outside it. A broad FTS search returned 6,269 chunks in 640 videos. build_index.py indexes JSON snippets in 120-second windows on 90-second strides and generates a youtu.be link even for non-YouTube archive IDs. X pointers use the native post or Space URL. The preserved transcript uses its public repository path. A–D were joined analytically by topic and source pointers, with posts searched in their own FTS table.

### E. Spending and wallet traces

- The September 2026 legacy mainnet export catalog lists 55 tables across nine schemas. Its recorded chain tip is block 13,938,331 at 2026-09-14 04:25:58 UTC. The comparison used the schema, row counts, project documentation and compact ABCDE research cut at commit `ef36d0c060c28055cc795b642c77e08b077d3593`. The older WavePool case supplies a historical 318m ADA trace. These sources document dated snapshots. [Method and availability](https://github.com/BEACNLabs/ABCDE/blob/ef36d0c060c28055cc795b642c77e08b077d3593/docs/22_DATA_TOPOLOGY_AND_FRESHNESS.md)
- The governance export contains 157 proposals submitted September 3, 2024–September 11, 2026, 154 vote-power summaries, 31,004 DRep votes, 1,684 DRep registry rows, 870 delegation snapshots, 74 genesis address tags, 112 proposed treasury recipient rows dated June 25, 2025–September 8, 2026 and 447 treasury-pot epochs (209–655). The proposal key is transaction hash plus index. Recipient rows have amount in ADA and stake address. The archive's `withdrawal_time` is the submission-block timestamp. Preserve enactment and disbursement as separate timestamps.
- The three founder roots are IOHK `fa2d2a70c0b5fd45cb6c3989f02813061f9d27f15f30ecddd38780c59f413c62`, CF `208c7d54c1c24059c9314ddbe866edc80adcb8894539b27b6a1430d5c078b998` and EMURGO `242608fc18552a4ac83adabcef7155f3b909e83d469ce89735db8f11d3637e38`. Depth-14 files contain 2,837,056 trace UTxO rows, an equal-size frontier, 1,126,913 spend rows, 81,677 live/governance rows, 75,203 IOG-labeled current-trace UTxOs and 3,515 latest-vote rows. Its governance-surface stamp is July 3, 2026, epoch 640. The separate September 13 general genesis run reached 3,860,095 records from 14,505 seeds with depth bound 8 and fanout cap 50, plus 3,483 wide transactions. Downstream mixed inputs prevent assigning these whole amounts to a founder.
- NIGHT's September 13 build receipt records block 13,934,267, 2,148,971 NIGHT-bearing outputs, 225,994 then-unspent outputs, zero orphans, and a raw supply of 24,000,000,000,000,000 (six decimal places). `night.flow` links transaction internal ID, output index, address, stake address, quantity, block/time, spend transaction and depth. It covers spending reachability from mint. Its integer transaction IDs require a hash crosswalk to use in Koios. A companion SQL model was available without a completed independent CSV export.
- The mirrored MIR trace's 49,000 ADA first-pass threshold yielded 70 external-stake and 142 enterprise outputs. No direct address-label hits at that boundary. Its README inferred intent and ruled out exchange exits from label absence. The thresholds and incomplete labels cannot establish either claim. The December review instead matches four hash-address-output tuples against the commissioned report and independently verifies the two original input stake credentials. [Historical module](https://github.com/BEACNLabs/ABCDE/blob/ef36d0c060c28055cc795b642c77e08b077d3593/reports/iogp_voucher_followup.md)
- The source inventory included prior treasury, governance, project and wallet traces. No comprehensive live ADA transaction-output table or current vendor invoice register was available. Signed records or independently replayed chain transactions are required to resolve beneficiaries.
- Optional historical comparison from the compact repo: in April–November 2021 nine large payments totaling 184,580,695.400465 ADA reached the same address. Across 11 receipts, 184,837,020.994894 ADA went onward to one consolidation address. Koios confirms that the 20,980,696.75 ADA April 2 output at `a28bddfaa018937419357e94f564d4919ee36a68b494a74348bf2ad7de3a9483#0` and a separate 9.25 ADA input funded `45adef248a5cb8adb3d85576d1208677fee493a60d1a20c2cc35a42656c8abe8#0` of 20,980,705.832871 ADA. The archival nine largest-input paths end at IOHK's 2017 root. The destination, custody and whether it was a vendor, exchange or internal movement are unknown. [Case receipts](https://github.com/BEACNLabs/ABCDE/blob/ef36d0c060c28055cc795b642c77e08b077d3593/findings/F10_genesis_trail_monthly_stream.md)

### F. Direct mainnet db-sync SQL

The initial table-list query could not execute against a live mainnet db-sync database. Source F contributed no direct table or transaction results. The recorded query appears in [queries.sql](queries.sql). Historical export results and live mainnet API replays are documented separately in E and G. A current read-only mainnet replica would allow independent SQL replay.

### G. BEACN Koios mainnet

`https://koios.beacn.workers.dev/api/v1/tip` returned epoch 672, block 14,309,184, hash `b64c13ab25a80209de04af399ebc8bd789004cd1c5c462c5b0d3410df8525ea0`. The treasury-only proposal_list with limit 500 returned 111 actions: 70 enacted, 37 with an expired epoch, and four with neither at the check. Fields include the action hash and index, policy and credentials, proposal/ratification/enactment/expiration epochs, and amount in lovelace. All 70 enacted actions also occurred in the E snapshot. Spot checks used tx_info for stake and ordinary inputs, indexed outputs, certificates, metadata and optional withdrawals. The review checked original 2017 roots, the 2021 test and main reserve certificates, the four 2023 escrow transfers, the eight 2024–25 IOI invoice outputs, linked onward payments, and 81 transaction IDs returned for the two known invoice addresses from block 11,771,611 inclusive. One was the cutoff settlement itself. At the other 80 txs there was no exact 7,350,000 ADA or 7,349,990 ADA output to either known address. The two credential-specific address queries establish recorded transfers, while who paid which invoice still requires contractual records. Koios independently delivers chain data from a remote provider; two chain indexers answering about one transaction are the same underlying ledger event. [Mainnet tip](https://koios.beacn.workers.dev/api/v1/tip) · [Treasury actions](https://koios.beacn.workers.dev/api/v1/proposal_list?proposal_type=eq.TreasuryWithdrawals&limit=500)

All 81 address txs were re-read with metadata. Forty-two withdrawals with both a budget-script input and an output to the two invoiced addresses were traced backwards using the consumed output, through singleton ordinary script-input transactions, until the originating “fund” record supplied the contract identifier and program label. Every trace resolved. The 42 were all EC-0002-25 disbursements. Across this search and its linked ancestors there were 265 unique transactions. See the Koios replay dates, hashes and amounts grouped in the queries appendix. Aggregate the confirmed ordinary outputs at the two recipient addresses, preserving distinct transaction hashes. Reward withdrawals, treasury appropriation values and fee/change outputs are excluded from this payout subtotal.

For **every** enacted treasury allocation, the Koios `account_rewards` endpoint was queried with `_stake_addresses` set to all 17 recipients. The multiset (stake address, enactment epoch, requested lovelace) for all 78 enacted withdrawal lines exactly matched the multiset (stake address, spendable epoch, amount) of returned rewards with `type=treasury`. No missing or extra record was present across these recipients. The matched treasury credits total **804,427,136 ADA**. `account_info` also recorded that the 2025 Intersect reserve reward account had cumulatively withdrawn all 569,625,624 ADA, and the 2026 account all 158,509,512 ADA. Such a withdrawal moves rewards into spendable transaction outputs. It cannot alone identify end contractors. [Verified treasury proposals](https://koios.beacn.workers.dev/api/v1/proposal_list?proposal_type=eq.TreasuryWithdrawals&limit=500)

### H. Supplementary discovery material

- Cardano Over Coffee host feed, 1,099 distinct source URLs.
- Second host feed, 464 distinct source URLs.
- Third host feed, 64 distinct source URLs.
- Initial Space list, 161 distinct source URLs.
- Second-round Space list, 25 distinct source URLs.

The five lists contained 1,773 distinct URLs in union, many from broad host inventories without evidence of a Hoskinson appearance. The discovery summary had 232 lines, with 192 distinct URL strings and date-prefixed entries from 2022-01-09 through 2026-12-09. The 47-line brief describes discovery and clip prioritization. All were read as provenance. A post sharing a Space did not establish host identity; for example, jj_siler hosted 1OdKrjbRdzwKX and EpochsEnd hosted 1mnxeNogRVNKX. Live X metadata supplied the host even where the discovery summary listed IOHK_Charles as the account sharing the link.

The supplementary post-linked Space list was empty. The discovery material combines general host feeds with lists assembled specifically for this investigation.

## Fixed transcript cutoff at 03:43 UTC and the last completed Space

The 2026-12-10 03:43:00 UTC cutoff contained 751 completed transcript JSONs, including 708 YouTube-origin recordings and 43 X downloads. The X set contained 40 Spaces and three clips, 51,574 timestamped snippets, and 76.10 hours through each last snippet. Of 186 unique queue URLs, 42 had completed transcripts, 60 had a logged failure and 84 had neither. One clip was outside the queue. The log had 42 OK lines and 60 FAIL lines. The newest completed file and last log write both date to 03:36:45 UTC. Only one new complete transcript arrived after x_1OyKAWQLVwyJb. At this cutoff there were 47 completed .opus and four .m4a files.

The newly completed file was x_1qGoNNbkldBKv with 1,430 snippets over 02:41:44. Its host was @coc_space (Cardano Over Coffee). X’s creation timestamp was 2026-06-02 23:26:55 UTC, matching its archive date. Its release/broadcast timestamp was 2026-06-03 13:30:17 UTC. The discovery summary confirms him as a guest at lines 9 and 225. The host hands the question to Charles at 15:08 and thanks him by name at 31:51. C4 participants and the host also speak. [Space and audio](https://x.com/i/spaces/1qGoNNbkldBKv).

### Ten proposals on the date Hoskinson spoke

At 15:14–15:26 he described ten proposals, six through, three unsuccessful and IO Research pending. His whole broadcast was in epoch 634. Six of the nine actions submitted together on April 22 had already been enacted, and three had expired. The standalone IO Research proposal submitted May 7 was pending. It was ratified in epoch 636 and enacted in epoch 637 on June 13 at 21:44:51 UTC. The count is an exact fit. The batch includes joint and separately named proposers. The names come from the original anchors. [April submission](https://cardanoscan.io/transaction/73e171a4c0730b4b59ecae271ab89f12a9d56360b02920e1f95107dbdc1d6762) · [Research action](https://app.cgov.io/governance/5ad10ad39f49a0f93ac91e70482f114fdbcbc05b20ac774dbe23a82efbcb820a%3A0).

| Transaction/index | Filed title | Status at broadcast |
|---|---|---|
| April #0 | IO: Developer Experience Initiative | Enacted 634 |
| April #1 | IO: Cardano Upgrades | Enacted 634 |
| April #2 | IO: Consensus Initiative | Enacted 634 |
| April #3 | IO & Ensurable Systems: Cardano Maintenance Initiative | Enacted 634 |
| April #4 | IO & Midgard Labs: L2 Scalability Initiative | Expired 633 |
| April #5 | IO: Cardano High Assurance Technical Collaboration | Enacted 634 |
| April #6 | IO & VacuumLabs: Enhancing Plutus - Performance, Correctness, and Usability | Enacted 634 |
| April #7 | Blockfrost: Maintenance and Next Generation Indexing | Expired 633 |
| April #8 | Pogun: Capital Without Compromise | Expired 633 |
| May #0 | Cardano Vision 2026: Human Centred, Scalable, Post Quantum Secure - IO Research | Pending, later enacted 637 |

### Research spending testimony

At 17:19–17:33 Hoskinson says IO Research requested about $7.9m for a $13m spend. At 27:39 he says its budget had already been halved and he was running at a $5m loss. The 32,916,000 ADA enacted for the proposal equals $7,899,840 at the $0.24 reference specified in the filing. The filing describes 36 FTEs across three functions for this program. The oral arithmetic implies a $5.1m shortfall. Actual expenditure, loss, other funding sources and the claimed budget cut remain leads. Reconcile the same legal entity and fiscal period with dated group management accounts, expense/payroll records, the previous comparable budget, and amounts actually drawn. [Proposal anchor CID Qmd1pXncVGaAwaZEBcDQqyj9jLjixk2mRpBwpuf24occP9](https://gateway.pinata.cloud/ipfs/Qmd1pXncVGaAwaZEBcDQqyj9jLjixk2mRpBwpuf24occP9).

### Creator consortium endorsement

At 01:00:45 an applicant described roughly 1.5m ADA, $370k or $435 per video and at 01:01:02 the quoted budget was exactly 1,524,400 ADA. At 01:54:13 Hoskinson said he was friends with all the proposers and voiced support for funding them. Another speaker thanked Charles at 01:54:32. The filed ask for six creators comprised 1,440,000 ADA for production, 40,000 ADA for audits and 44,400 ADA for Intersect. The proposal did not appear among the eleven that met Intersect’s 67% audited off-chain threshold in June. This establishes an endorsement and an unsuccessful application through this round. [C4 budget](https://c4.learncardano.io/faq) · [Intersect audited result](https://docs.intersectmbo.org/intersect-knowledge-base/cardano-facilitation-services/cardano-budget-2026/2026-budget-process-final-audited-results).

No additional SQL was run. Mainnet Koios proposal fields (proposal_list, keyed by hash and index) and the existing treasury-action export supplied the status/amount check.

## Intermediate inventory at 03:26 UTC

**Intermediate read, 2026-12-10 03:26:19 UTC.** The snapshot contained 750 transcript JSONs, including 708 YouTube-origin recordings and 42 X downloads. The X set consisted of 39 full Spaces plus three clips, 50,144 snippets and 73.40 hours measured through the last snippet of each recording. Forty-one of 186 current queue URLs had transcripts, and one earlier clip was outside the queue. Sixty distinct queued URLs had a failure line and 85 had neither a completed transcript nor a failure line. The log had 41 OK and 60 FAIL lines. The last two completed Spaces appeared after the initial full-corpus screen and were screened separately. The study uses this fixed cutoff.

| Final arrival | X host | Event start UTC | JSON creation date | Source |
|---|---|---|---|---|
| x_1OyKAWQLVwyJb | @xSpac3s | 2024-05-03 20:00:06 | 2024-04-26 | [Securing tomorrow EP1, Insights From Industry Leaders](https://x.com/i/spaces/1OyKAWQLVwyJb) |

The final arrival had 1,281 snippets through 01:37:43. The host introduced Hoskinson at 03:31 and handed the discussion to him at 10:02. At 11:57 he put the chain-controlled treasury at roughly $1 billion. This is a contemporaneous dollar estimate. The epoch 482 balance and contemporaneous Coinbase minute candle imply about $705.5m, roughly $294.5m below the estimate. H line 95 correctly records his shared link and event day, while X's no-download release metadata identifies @xSpac3s as host.

There were 46 completed OPUS files, four completed M4A files and 12 partial downloads in audio_x/. The four M4A files duplicate four OPUS source IDs. All 42 transcripts have OPUS audio. Four more IDs had completed audio but no JSON; read-only ffprobe verified a positive duration for both formats in each pair. Their combined duration counts each ID once (15.36 hours). The 12 partial-only IDs were distinct and had no completed OPUS, M4A or transcript.

| Completed audio without transcript | X host | Release date UTC | OPUS duration |
|---|---|---|---:|
| [Solana After Dark with the Founder of Cardano](https://x.com/i/spaces/1LyxBnQjqXPxN) | @0rdlibrary | 2024-04-24 | 03:12:25 |
| [Rare Perks NFT Mint Day MegaSpace](https://x.com/i/spaces/1dRKZEyadZgxB) | @RareEvo | 2024-01-15 | 03:20:37 |
| [PITCH SPACE, Real Investors & Feedback](https://x.com/i/spaces/1djGXrwRnBdxZ) | @AlexDamsker | 2024-09-22 | 04:55:16 |
| [Chapter 8, Emotional Intelligence](https://x.com/i/spaces/1eaJbgyQjpnxX) | @CryptoBilly111 | 2024-01-10 | 03:53:16 |

None of these four had an archive transcript by the fixed cutoff. All four had complete recordings, and X lists @IOHK_Charles as a speaker in all four. The supplemental original-audio review is described below.

The treasury estimate uses the epoch 482 balance and a Coinbase minute candle centered on the utterance. [May 3 Space, 11:57](https://x.com/i/spaces/1OyKAWQLVwyJb) · [Epoch 482 treasury](https://koios.beacn.workers.dev/api/v1/totals?epoch_no=eq.482&select=epoch_no,treasury) · [Coinbase ADA/USD minute candle](https://api.exchange.coinbase.com/products/ADA-USD/candles?start=2024-05-03T20%3A12%3A00Z&end=2024-05-03T20%3A13%3A00Z&granularity=60)

## Full-duration screening of four audio-only Spaces

These four audio-only rooms were identified at 03:26 UTC. They remained without archive transcripts at the 03:43 UTC inventory cutoff. A separate local pass covered all four completed OPUS recordings that lacked archive transcripts, including all 55,293.45 seconds (15.36 hours). We used PocketSphinx with an English acoustic model and 34 keyword patterns for monetary amounts, funding, treasury, budget, contracts, entities, wallets and governance. Each 90-second chunk overlapped the preceding chunk by one second. Additional aligned tail workers shortened runtime on the two longest recordings. We selected likely hits using their phrase, likelihood, and neighboring amount/entity/finance terms, and selected additional passages across the length of the rooms. The screen can miss wording, and false triggers were common. It covered every minute with keywords. Full-sentence speech recognition was selective.

The local original-audio checks used faster-whisper tiny.en and small. We transcribed 201 candidate and context windows, comprising 114.73 unique minutes after merging overlaps within each recording (12.4% of audio). We used chronological exchanges, host handoffs and first-person references alongside X’s named speaker roster for attribution. The audio-processing cutoff was 2026-12-10 03:57:56 UTC. Decoded audio durations differ from the rounded container durations by about 0.01 second per file, consistent with codec/sample rounding. The supplemental analysis used completed original audio from the source archive. This supplement ran no SQL.

| Room | Available seconds | Keyword screen seconds | Context windows | Unique context minutes |
|---|---:|---:|---:|---:|
| [Solana After Dark](https://x.com/i/spaces/1LyxBnQjqXPxN) | 11,545.35 | 11,545.34 | 44 | 25.78 |
| [Rare Perks NFT Mint Day](https://x.com/i/spaces/1dRKZEyadZgxB) | 12,036.72 | 12,036.71 | 62 | 32.78 |
| [Pitch Space](https://x.com/i/spaces/1djGXrwRnBdxZ) | 17,715.68 | 17,715.67 | 48 | 28.83 |
| [Emotional Intelligence](https://x.com/i/spaces/1eaJbgyQjpnxX) | 13,995.70 | 13,995.69 | 47 | 27.33 |

**Rare Perks, 2024-01-15.** The hosts explicitly welcome Charles at 01:04:23–01:04:32 and ask him about his 2024 Cardano/Midnight plans. At 01:07:19–01:07:27 he describes $1 billion in ADA as technically accessible. He identifies the government as still forming, describes the budget mechanism as a next step at 01:08:59, and describes CIP-1694 and governance as prerequisites at 01:25:58. His hypothetical $10m for Circle assumed a $100m annual budget and discloses no quote or transfer. He also forecasts second-half 2024 elections. Intersect's charter dates the interim budget committee from July 2024 and its October election report names two elected board members plus budget committee winners. [Audio](https://x.com/i/spaces/1dRKZEyadZgxB) · [Budget committee charter](https://committees.docs.intersectmbo.org/intersect-budget-committee/standards-operational-procedures/page) · [Intersect election results](https://intersectmbo.org/news/celebrating-the-completion-of-intersects-first-ever-full-scale-elections)

**Rare Network sponsorship and ticket mint.** The host, after Hoskinson's answer, says at 01:25:13–01:25:26 that Catalyst supported the first year's stage and the NFT ticketing/mint live that day. The Fund 9 award reports $250,000 distributed for the whole Rare Bloom event; the reporting tracker records November 2022 completion. The Fund 10 Rare Perks ticketing award reports 75,000 ADA distributed (22,500, 22,500 and 30,000 milestone amounts). A separate Fund 10 application for 471,903 ADA for the 2024/25 main stage failed. The host cited no grant payment hash, wallet, or itemized first-year stage cost. The issuer linked the 2024 NFT collection in a later Catalyst application. [First-year event](https://projectcatalyst.io/funds/9/dapps-products-and-integrations/rare-bloom-cardano-community-event) · [Funded NFT ticketing](https://projectcatalyst.io/funds/10/catalyst-open/integration-of-rare-perks-nfts-into-a-cardano-based-ticketing-platform) · [Rejected main-stage request](https://projectcatalyst.io/funds/10/products-and-integrations/project-catalyst-as-main-stage-sponsorship-for-rare-evo-202425) · [Issuer's collection reference](https://projectcatalyst.io/funds/13/cardano-use-cases-product/rare-events-mobile-app-cardano-nft-ticketing-and-conference-goer-platform-powered-by-rare-network-rare-evo) · [NFT collection](https://www.jpg.store/collection/rareperksrareevo2024collection) · [Reporting tracker](https://docs.google.com/spreadsheets/d/1bfnWFa94Y7Zj0G7dtpo9W1nAYGovJbswipxiHT4UE3g/edit)

**Emotional Intelligence, 2024-01-10.** Tiny.en and small agree at 02:07:31–02:07:44 on twice-stated $50,000 for the Ethiopian ATA fertilizer voucher tender and an expected $400,000 loss. At 02:08:09–02:08:19, Hoskinson says the rival obtained $750,000 after returning to renegotiate. On 2020-07-26 he said $100,000 bid/$500,000 estimated cost/~$35,000 competing bid at 00:15:43–00:16:03. On 2020-08-30 he reiterated $100,000 bid/$500,000 cost/$400,000 planned shortfall at 01:29:42–01:29:53. The inconsistent oral figures are directly checkable. None of the recordings establishes an executed IO contract, a Cardano payment, or the competitor's identity or award. His Space discussion continues from his Consensus 2022 interview about his Ethiopia work. Earlier the room audibly identifies Hoskinson in his Wyoming ranch story at 01:25:33. The earlier $10m token-influence claim at 00:39:28 came in the interview whose guest is addressed as Crow at ~00:40:50; we excluded it from Hoskinson's claims. [Space](https://x.com/i/spaces/1eaJbgyQjpnxX) · [July video](https://www.youtube.com/watch?v=GV52k4FomsI&t=943s) · [August video](https://www.youtube.com/watch?v=lIz3GnCHbOc&t=5382s) · [Government description of its voucher system](https://ati.gov.et/ivs/)

**Solana After Dark, 2024-04-24.** At 00:47:56–00:48:18, Hoskinson estimates that recursive-proof cross-chain bridging would be standard industry practice in 12–24 months, says the approach was being built with Midnight for partner chains to Cardano and expresses interest in Ethereum and Solana. Both speech models agree on this sequence. The hosts name and thank Charles for the recursion explanation at ~01:02:14–01:02:42. His forecast, active work and desired future ports are distinct; mainnet deployment/adoption requires independent dated records. The unrelated $8.6m token valuation at ~00:21:57 recurs as a guest's memecoin account at 01:49:42 and supplies no evidence of Cardano spending. [Space](https://x.com/i/spaces/1LyxBnQjqXPxN)

**Pitch Space, 2024-09-22.** The public roster includes his exact account; the host names Robert and Charles at ~02:23:03. At 03:08:20–03:08:35, Hoskinson describes starting Input Output and running it for its first year on less than $200,000, then describes Cardano as a $12 billion ecosystem. The company’s starting capital is distinct from the later valuation. His Feb 4, 2025 video says he started Input Output with $200,000 and lived on about $2,000 per month. These are two consistent personal accounts in round numbers. Neither supplies a bank record, capital contribution agreement, mainnet recipient or transaction. [Space](https://x.com/i/spaces/1djGXrwRnBdxZ) · [YouTube](https://www.youtube.com/watch?v=FABT-b11EFc&t=1882s)

X’s public AudioSpaceById roster identified the exact account @IOHK_Charles in the speaker list of each event. All four completed recordings corresponded to a logged timeout. Speaker presence and host handoffs were checked separately for each attributed statement. The following queue positions and speaker counts document those identifications.

| Full Space | Number of speaker entries | Queue row | Ingest outcome |
|---|---:|---:|---|
| [Solana After Dark](https://x.com/i/spaces/1LyxBnQjqXPxN) | 13 | 63 | Download/conversion subprocess timed out at about 600 seconds |
| [Rare Perks NFT Mint Day MegaSpace](https://x.com/i/spaces/1dRKZEyadZgxB) | 36 | 21 | Same timeout |
| [Pitch Space, Real Investors & Feedback](https://x.com/i/spaces/1djGXrwRnBdxZ) | 25 | 13 | Same timeout |
| [Emotional Intelligence, Billy Goat Tales](https://x.com/i/spaces/1eaJbgyQjpnxX) | 19 | 30 | Same timeout |


The Rare Perks host’s ticketing claim was independently matched to mainnet policy `3b6369db42ebaa4c3f13d8abfcfd1729ddc67c36599193a4349b45dc`. The replay uses the `creation_time` of each named ticket, counted once, over the broadcast interval beginning at Unix timestamp 1705337996 and lasting 12,036.72 seconds. That gives **16 tickets in 15 distinct transactions**. A later closeout reported 156 tickets. All 156 were present by May 13, 2024. [Filtered Koios policy history](https://koios.beacn.workers.dev/api/v1/policy_asset_mints?_asset_policy=3b6369db42ebaa4c3f13d8abfcfd1729ddc67c36599193a4349b45dc&limit=250)

The April 2024 recursive bridge forecast was compared to Midnight’s launch FAQ, which describes the phased protocol bridge and says it was still unavailable at launch. Network genesis alone cannot establish a bridge using the described proof mechanism, or an industry standard by April 2026. [Space, 00:47:56](https://x.com/i/spaces/1LyxBnQjqXPxN) · [Issuer’s mainnet launch FAQ](https://midnight.network/faq)

## Subsequent transcript and original-audio checks

**Late transcript and source-audio checks.** One more completed transcript, x_1OyKAVApjWyGb ([Love Lace Twitter Space](https://x.com/i/spaces/1OyKAVApjWyGb)), appeared after the first media screen. X live metadata identifies @lace_io as host and gives 2023-02-14 17:13:28 UTC as the release time. The JSON date was also 2023-02-14. H line 133 records Hoskinson sharing the link; it does not identify him as host. The 1,023 snippets through 01:26:51 were checked for budget, treasury, funding, withdrawals, payments, audit and delivery markers. At 09:46 the Lace team expected a dynamic security audit in a few days. The passage identifies neither an invoice nor its speaker as Hoskinson. At 03:17 UTC, coverage was 41 X transcripts (38 full Spaces and three clips), 48,863 snippets, approximately 71.8 hours, 40/186 current queue URLs transcribed, one pre-existing unqueued clip, 59 logged failures and 87 queued URLs with neither a completed transcript nor a failure. The combined media total was 749.

The original archived OPUS files for 4yIQrtC-EKQ, Hk8AAFoPvA4 and x_1dKrPErwLrzJX were decoded directly in memory. A second extraction using offline faster-whisper base.en with beam size 5 corroborated the two YouTube self-introductions, the ~$8m crowd-sale valuation at 76.9–90.9s in the first video, and the 8%, less than $6m, 20% and 12% assertions at 94–185s in the second. It also corroborated the March USDCx Space wording around 02:10:42–02:11:18. This was machine transcription of original audio. Two single-speaker videos include self-identification. The multi-speaker Space contained no identity statement in the selected passage; the guest list, personal phrasing and surrounding discussion support attribution but do not independently identify a voice or establish ownership. Neither human listening nor biometric matching was performed.

A follow-up screen searched all available JSONs for Acropolis and nearby Hydra/Lightning/Bitcoin mentions from 2024 onward, and for Leios/Peras/Mithril beside delivery markers from 2025 onward. It yielded 61 overlapping candidate windows; nearby speaker handoffs were reviewed. We did not establish a distinct Hoskinson promise of a paying Lightning customer, a guaranteed Acropolis mainnet launch date, or a specific invoice from these passages. Input Output reported an Acropolis Data Node already delivered and reallocation of its developers, and Intersect reported a 1,448,574 ADA return for its remaining milestones. The archived statements concern continued investment and exploration. [IO's change of course](https://www.iog.io/news/change-of-course-acropolis-tiered-pricing) and [Intersect's May 15 delivery assurance](https://intersectmbo.org/blog-intersect-weekly-update-111-may-15-2026/)

IO's published 2025 roadmap proposed taking Peras to final engineering and mainnet deployment during 2025. The live roadmap later showed Peras still in development with code completion targeted for Q2 2027. On 2026-04-03 Hoskinson described it as being implemented and said it was not in production. His April 22 colleague's stated 2026 Leios-mainnet target was still prospective on December 9; Cardano's roadmap targeted code completion in Q4 2026. An observed mainnet contract or acceptance milestone should be required to count actual delivery. [2025 IO roadmap, p. 7](https://static.iohk.io/cdec/cardano-roadmap.pdf#page=7) and [Cardano network upgrades](https://cardano.org/roadmap/)

For cross-checking published results, IO credits one Hydra head with processing 3.5bn NIGHT over nine days and reports 39 IO Research papers across its delivery-report period. These are different products, periods and units from a Treasury contractor's annual invoice, paid headcount or a proof that Lightning shipped. [IO delivery review](https://www.iog.io/news/a-record-run-what-io-delivered-for-cardano-2025-and-2026)


## Independent catalogs and agency records

The September 6 AskHosk sitemap capture of the public catalog contains 729 video identifiers, without transcripts or publication dates. A Python ID intersection found 684 overlaps with the 708 YouTube-origin archive identifiers, 45 sitemap-only entries and 24 archive-only entries, including the preservation ID. The two catalogs were taken at different times. Separately, the live archive’s 752-ID catalog has 45 entries with neither a transcript nor any matching file under audio/. These are different gap measures. [AskHosk](https://askhosk.com/)

The formal public voucher report was commissioned by Input Output and prepared by McDermott and BDO. Its September 2, 2025 PDF used here has SHA-256 4769bc698432af1bc64282cfca560adcd090d9e98784b93e5b35f81cc64cfd43. The official Midnight tokenomics PDF used for the May allocation table has SHA-256 04dfcc111ff81ba13354c90c04bb7114a79ab1f681dd89c077f825dd6436a97e. We checked the paper’s full-precision amounts against the chain. Fiat payments, documents reviewed by auditors and commercial assurances have the stated documentary provenance. [Voucher investigation](https://www.adaredemptiontransparency.com/investigative-report.pdf) · [Midnight tokenomics](https://45047878.fs1.hubspotusercontent-na1.net/hubfs/45047878/Midnight-Tokenomics-And-Incentives-Whitepaper.pdf)

The April NIGHT allocation review and its supporting CSV records were read at the recorded April 29, 2026 tip 13,353,474. The April study ruled out a direct match to ten supplied Foundation stake credentials. Its interpretation of February 24 as a NIGHT funding event is corrected in the findings. The September Justin Bons case file supplied the dated source for the Foundation/TGE comparison. Its technical observations are distinct from customer identity and token ownership. [Source thread](https://x.com/Justin_Bons/status/2104633719327773158)

### Availability of post context by finding

Each arrow follows a stored reply or quote ID to the referenced post. The final count in each entry is the number of account posts with the same conversation ID, including the anchor if present. An omitted ID means the API returned no conversation field.

- **Blockfrost, Pogun and RealFi**
  - [2101065153408041089](https://x.com/IOHK_Charles/status/2101065153408041089) · reply → [2101063533975019839](https://x.com/i/status/2101063533975019839) (available). Conversation ID absent.
- **Monument forecast and allocation**
  - [2036820079942517231](https://x.com/IOHK_Charles/status/2036820079942517231) · quote → [2036780020991930876](https://x.com/i/status/2036780020991930876) (available). Conversation 2036820079942517231 has 2 account post(s).
  - [2036866889801216168](https://x.com/IOHK_Charles/status/2036866889801216168) · reply → [2036866480390787435](https://x.com/i/status/2036866480390787435) (available). Conversation 2036820079942517231 has 2 account post(s).
- **Glacier Drop participants**
  - [2004309566025040256](https://x.com/IOHK_Charles/status/2004309566025040256) · reply → [2004308413602582686](https://x.com/i/status/2004308413602582686) (available). Conversation 2004261509971824761 has 1 account post(s).
- **NIGHT control**
  - [2104643403652976797](https://x.com/IOHK_Charles/status/2104643403652976797) · reply → [2104633719327773158](https://x.com/i/status/2104633719327773158) (available). Conversation 2104633719327773158 has 2 account post(s).
- **Midnight shipment**
  - [1873889708218212707](https://x.com/IOHK_Charles/status/1873889708218212707) · standalone. Conversation ID absent.
  - [1873895032501244086](https://x.com/IOHK_Charles/status/1873895032501244086) · reply → [1873894244668367289](https://x.com/i/status/1873894244668367289) (available). Conversation 1873889708218212707 has 1 account post(s).
  - [2038634598695846113](https://x.com/IOHK_Charles/status/2038634598695846113) · standalone. Conversation ID absent.
- **Voucher closure, custody and 99.7%**
  - [2005466717762228268](https://x.com/IOHK_Charles/status/2005466717762228268) · reply → [2005444484465819944](https://x.com/i/status/2005444484465819944) (available). Conversation ID absent.
  - [2129983023752049023](https://x.com/IOHK_Charles/status/2129983023752049023) · reply → [2129935937954042082](https://x.com/i/status/2129935937954042082) (available). Conversation 2128670726932607062 has 4 account post(s).
  - [2129994974041366787](https://x.com/IOHK_Charles/status/2129994974041366787) · reply → [2129994296619331757](https://x.com/i/status/2129994296619331757) (available). Conversation 2128670726932607062 has 4 account post(s).
- **CF budget reduction**
  - [1903083325784555739](https://x.com/IOHK_Charles/status/1903083325784555739) · reply → [1903082719417966754](https://x.com/i/status/1903082719417966754) (available). Conversation 1902975701243888060 has 1 account post(s).
- **RATS attribution**
  - [1774153160145109380](https://x.com/IOHK_Charles/status/1774153160145109380) · quote → [1774150575229128870](https://x.com/i/status/1774150575229128870) (available). Conversation ID absent.
- **Stablecoin liquidity**
  - [2038789439003222244](https://x.com/IOHK_Charles/status/2038789439003222244) · reply → [2038710908726178052](https://x.com/i/status/2038710908726178052) (available). Conversation ID absent.
  - [1970683969961390446](https://x.com/IOHK_Charles/status/1970683969961390446) · quote → [1970498154836664680](https://x.com/i/status/1970498154836664680) (available). Conversation ID absent.
- **Circle and Chainlink**
  - [1970017205267190059](https://x.com/IOHK_Charles/status/1970017205267190059) · reply → [1970012761041293764](https://x.com/i/status/1970012761041293764) (available). Conversation 1969723791770374508 has 3 account post(s).
- **Vendor spending**
  - [2061905502930694253](https://x.com/IOHK_Charles/status/2061905502930694253) · reply → [2061905131134738535](https://x.com/i/status/2061905131134738535) (available). Conversation 2061897215044387099 has 2 account post(s).
- **DRep approval and process**
  - [1905078287036019105](https://x.com/IOHK_Charles/status/1905078287036019105) · reply → [1905074712545488918](https://x.com/i/status/1905074712545488918) (available). Conversation ID absent.
  - [1905082566471787000](https://x.com/IOHK_Charles/status/1905082566471787000) · reply → [1905082266302492897](https://x.com/i/status/1905082266302492897) (available). Conversation ID absent.


## How to repeat the financial checks

The exact SQLite, DuckDB and attempted PostgreSQL statements are preserved by database in queries.sql. Invoke each dialect separately. The actual ledger verification used the public mainnet HTTP endpoint, never an unrestricted tx_out or ma_tx_out scan. HTTP requests and computations are different from SQL. Public receipts can be re-checked as follows.

1. On the BEACN endpoint, GET /proposal_list?proposal_type=eq.TreasuryWithdrawals&limit=500. Key by proposal_tx_hash **and** proposal_index. For dates through October 31, 2025, restrict enacted_epoch to at most 591. For the enacted population, use the 17 reward credentials from withdrawal and POST /account_rewards with _stake_addresses. Compare full multisets keyed by credential, lovelace and enactment/spendable epoch; filter rewards to type treasury. For epoch 541, GET /totals?epoch_no=eq.541&select=epoch_no,treasury.
2. For every hash in the receipt tables POST /tx_info with _tx_hashes set to a short array of hashes, _inputs=true and _metadata=true. Add _assets=true for native assets. Inspect tx_index, payment_addr.bech32, stake_addr, value and asset_list, sorting by tx_index. Transaction arrays can arrive in a different order. Verify each input using its **previous hash plus previous output index**. For refunds also inspect the dedicated treasury_donation field. The two Catalyst sweeps spend the exact outputs created in June and July.
3. For the March split POST /utxo_info with _utxo_refs equal to the March tx hash followed by #0, #1 and #2 and _extended=true. For engineering cancellations use the three amendment hashes followed by #1. Each returned is_spent=false. Repeat on the same chainpoint where possible; this field is time-sensitive.
4. GET /asset_info with _asset_policy=0691b2fecca1ac4f53cb6dfb00b7013e561d1f34403b957cbb5af1fa and _asset_name=4e49474854 for NIGHT. For USDCx use GET /asset_history with _asset_policy=1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34 and _asset_name=5553444378. Filter its minting_txs array by UTC block_time, divide quantities by one million and separate positive mints from burns. Asset identity requires **both policy and asset name**.
5. For each of the six engineering projects, compare its dashboard Withdrawn milestone sum by withdrawnTransaction with the exact output to the invoice address. Independently trace back the consumed script output until a metadata fund event identifies the project. Count each vendor output once. To reproduce the stale cutoff, sort those 42 outputs by UTC and compute a running sum. The dashboard’s CF Summit mapping shows why a project-wide sum should not be accepted without checking each transaction.
6. Intersect’s administration-data REST service returned HTTP 500 for /api/v1/projects, /treasury and /statistics. Its public Sundae dashboard’s GraphQL backend was working, reported a healthy indexer and returned 45 projects from Intersect Treasury Contracts 1 and 25 from Contracts 2. The additional DeFi Liquidity Budget instance returned zero projects. The read-only dashboard query below returns project labels, asset amounts, milestone state and transaction references. A second instanceById query for the 2025 instance requested milestones {identifier label status pauseReason cancelledTransaction}. [Dashboard](https://treasury.sundae.fi/) · [REST documentation](https://github.com/IntersectMBO/administration-data) · [Koios mainnet](https://koios.beacn.workers.dev/api/v1/tip)

```graphql
{
  instances {
    identifier label
    projects {
      identifier label vendor { label }
      milestones {
        identifier label value { assetId quantity }
        status withdrawnTransaction cancelledTransaction
      }
    }
  }
  indexerStatus { healthy secondsSinceLastBlock }
}
```

POST this query to https://api.treasury.sundae.fi/graphql. The table below reports indexed milestone amounts, grouped by state and asset. The main findings identify the programs independently reconciled to individual output receipts. A cancelled milestone and a later treasury sweep require different event hashes. Amounts for non-ADA assets retain base units and exact asset ID to avoid unsupported decimal conversions.

<details><summary>All 70 indexed treasury projects at review</summary>

| Instance | Project ID | Administrator label | Milestone amounts by status |
|---|---|---|---|
| 1 | EC-0001-25 | Midgard - Optimistic Rollups | Paused 338,725 ADA, Withdrawn 1,823,371 ADA |
| 1 | EC-0006-25,EC-0007-25,EC-0010-25 | TxPipe - Pallas, UTxO RPC, Dolos | Withdrawn 662,742 ADA |
| 1 | EC-0008-25 | Midgard Labs - Lucid Evolution Maintenance | Withdrawn 130,903 ADA |
| 1 | EC-0009-25 | zkFold ZK Rollup | Withdrawn 1,161,000 ADA |
| 1 | EC-0011-25 EC-0005-25 | VacuumLabs - Hardware Wallets Maintenance & Ledger App Rewrite | Withdrawn 724,800 ADA |
| 1 | EC-0012-25 | GO MAESTRO INC - Complete Web3 developer stack | Withdrawn 600,000 ADA |
| 1 | EC-0013(1,2,7)-25 | OSC - Maintainer Retainer, Tooling Sustainability, Security Incident Management Programs | Active 10,000 ADA, Cancelled 865,000 ADA, Paused 1,175,000 ADA, Withdrawn 1,925,000 ADA |
| 1 | EC-0013(3,9)-25 | OSC - Project Support Services, Accelerator Program | Paused 50,000 ADA, Withdrawn 200,000 ADA |
| 1 | EC-0013(6,10,4)-25 | Open Source Committee - Developer Advocates Program, Committee Travel Budget, Bug Bounty | Matured 10 ADA, Paused 100,000 ADA, Withdrawn 909,990 ADA |
| 1 | EC-0014-25 | Harmonic Laboratories: Gerolamo - Cardano Node in typescript | Withdrawn 578,571 ADA |
| 1 | EC-0017-25 | Cooperativa de Trabajo Eryx - ZK Bridge | Withdrawn 700,000 ADA |
| 1 | EC-0018-25 | Tastenkunst GmbH - Eternl Maintenance | Withdrawn 583,000 ADA |
| 1 | EC-0019-25 | BloxBean Java Tools Maintenance and Enhancement | Matured 19,920 ADA, Withdrawn 79,680 ADA |
| 1 | EC-0020-25 | Lantr - Scalus: DApps Development Platform | Withdrawn 657,692 ADA |
| 1 | EC-0021-25 | Vellum Labs: Developer-Focused Blockchain Explorer for Cardano | Withdrawn 266,667 ADA |
| 1 | EC-0022-25,EC-0015-25,ER-0005-25 | MLabs- Core Tool Maintenance: Cardano.nix & Plutarch, Research towards Tooling for Elliptical Curves | Withdrawn 393,042 ADA |
| 1 | EC-0023-25 | NFTCDN - A free Native Asset CDN for Cardano Developers | Active 110,000 ADA, Withdrawn 495,000 ADA |
| 1 | EG-0001-25 | AdaStat.net Cardano blockchain explorer (1 of 2) | Active 17,666 ADA, Withdrawn 134,618 ADA |
| 1 | EG-0001-25-02 | AdaStat.net Cardano blockchain explorer (2 of 2) | Active 59,716 ADA |
| 1 | EG-0002-25 | Intersect MBO - A member-based organization for the Cardano ecosystem | Withdrawn 15,750,000 ADA |
| 1 | EMI-0001a-25 | Catalyst FC - Catalyst 2025 Proposal | Cancelled 21,000,000 ADA, Withdrawn 43,300,000 ADA |
| 1 | EMI-0002-25 | Cardano Foundation - Cardano Summit 2025 and regional tech events | Withdrawn 6,000,000 ADA |
| 1 | EMI-0003-25 | Cardano Foundation - Unveiling the First Unified Global Events Marketing Strategy for Cardano | Withdrawn 6,000,000 ADA |
| 1 | EMI-0004-25 | Rainfire DAO - Cardano Builder DAO  | Withdrawn 12,000,000 ADA |
| 1 | EMI-0006a-25&EMI-0006b-25 | Flowdesk - Market Making as a service & Ecosystem Exchange Listing | Paused 2,516,580 ADA, Withdrawn 609,420 ADA |
| 1 | EMI-0007-25 | Supplyoneers FZ-LLC - Cardano Ecosystem Pavilions at Exhibitions | Matured 69,750 ADA, Withdrawn 819,750 ADA |
| 1 | EMI-0009-25 | Anzens - Expanding Stablecoin / Cardano Native Asset Support / Fiat Ramps | Paused 800,000 ADA, Withdrawn 3,200,000 ADA |
| 1 | EMI-0010-25 | Snek Foundation - ₳5M Loan for Cardano's Global Listing Expansion  | Withdrawn 5,000,000 ADA |
| 1 | ER-0002-25 | OpShin - Python Smart Contracts for Cardano | Withdrawn 199,911 ADA |
| 1 | ER-0003-25 | PyCardano - FAIR IO, LLC | Matured 26,233 ADA, Paused 75,555 ADA, Withdrawn 213,012 ADA |
| 1 | ER-0004a-25 | Product Committee - Local Gatherings, Business Calls, Workshops | Cancelled 60,000 ADA, Withdrawn 351,000 ADA |
| 1 | ER-0004b-25 | Product Research (1of2) | Withdrawn 80,000 ADA |
| 1 | ER-0004b-25(2of2) | Product Committee: Research (2of2) | Active 20,000 ADA, Withdrawn 300,000 ADA |
| 1 | EX-000-01 | PSSC Fund Test 2 | Matured 10 ADA |
| 1 | EX-000-02 | Allowlist Fund Test | Withdrawn 10 ADA |
| 1 | UTXO-EC-0002-25-01 | Input Output Engineering Core Development Proposal (1of6) | Paused 5,531,761 ADA, Withdrawn 18,668,519 ADA |
| 1 | UTXO-EC-0002-25-02 | Input Output Engineering Core Development Proposal (2of6) | Cancelled 2,192,174 ADA, Withdrawn 5,581,826 ADA |
| 1 | UTXO-EC-0002-25-03 | Input Output Engineering Core Development Proposal (3of6) | Withdrawn 8,870,001 ADA |
| 1 | UTXO-EC-0002-25-04 | Input Output Engineering Core Development Proposal (4of6) | Paused 1,982,934 ADA, Withdrawn 8,833,066 ADA |
| 1 | UTXO-EC-0002-25-05 | Input Output Engineering Core Development Proposal (5of6) | Cancelled 2,704,000 ADA, Paused 832,000 ADA, Withdrawn 7,956,000 ADA |
| 1 | UTXO-EC-0002-25-06 | Input Output Engineering Core Development Proposal (6of6) | Withdrawn 33,664,800 ADA |
| 1 | UTXO-EC-0003-25 | IOG - Blockfrost Platform Community Budget Proposal | Paused 162,500 ADA, Withdrawn 1,137,500 ADA |
| 1 | UTXO-EG-0003-25 | IOG - Beyond Minimum Viable Governance | Withdrawn 592,780 ADA |
| 1 | UTXO-EMI-0001-25 | IOG - Advancing Decentralised Community Innovation Funding & Infrastructure | Cancelled 2,063,600 ADA, Withdrawn 3,095,400 ADA |
| 1 | UTXO-ER-0001-25 | IOR - Cardano Vision Work Program 2025 | Withdrawn 26,840,000 ADA |
| 2 | 12345 | PSSC USDCx Test | Withdrawn 10,000,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Withdrawn 1.15939 ADA |
| 2 | CTW-26-0001 | IO: Cardano Developer Experience | Active 1,363,586.26 ADA, Withdrawn 2,130,281.96 ADA |
| 2 | CTW-26-0002 | IO & Ensurable Systems: Cardano Upgrades | Active 6,420,489.09 ADA, Paused 851,697.54 ADA, Withdrawn 5,437,761.2 ADA |
| 2 | CTW-26-0003 | IO: Consensus – Leios (Ship It) | Active 1,911,498,690,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Active 5.88315 ADA, Paused 1,194,686,690,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Paused 2.35326 ADA, Withdrawn 1,529,198,960,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Withdrawn 2.35326 ADA |
| 2 | CTW-26-0004 | IO: Cardano Maintenance & Support | Active 6,428,274,478,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Active 7.05978 ADA, Paused 1,071,379,070,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Paused 1.17663 ADA, Withdrawn 2,892,723,490,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Withdrawn 3.52989 ADA |
| 2 | CTW-26-0005 | IO: Cardano High Assurance Technical Collaboration (1of2) | Active 750,323,340,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Active 1.17663 ADA, Withdrawn 494,556,270,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378 |
| 2 | CTW-26-0005-2of2 | IO: Cardano High Assurance Technical Collaboration (2of2) | Active 942,588,372,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Active 1.22404 ADA |
| 2 | CTW-26-0006 | IO & Partners: Enhancing Plutus - Performance, Correctness, and Usability | Active 5,297,398.45 ADA, Withdrawn 6,223,849.3 ADA |
| 2 | CTW-26-0007 | Cardano at TOKEN2049 Singapore 2026: Baseline ‘Platinum' Sponsorship Proposal | Paused 320,762 ADA, Withdrawn 2,886,773 ADA |
| 2 | CTW-26-0008 | Pallas by TxPipe: Maintaining Cardano's Core Rust Libraries, Year 2 | Active 393,750 ADA, Withdrawn 131,250 ADA |
| 2 | CTW-26-0009 | Dolos by TxPipe: Maintaining Cardano's Lightweight Data Node, Year 2 | Active 393,750 ADA, Withdrawn 131,250 ADA |
| 2 | CTW-26-0010 | UTxO RPC by TxPipe: Maintaining Cardano's Integration Standard, Year 2 | Active 393,750 ADA, Withdrawn 131,250 ADA |
| 2 | CTW-26-0011 | Tx3 by TxPipe: Open API Layer for Cardano's dApp Protocols | Active 817,500 ADA, Paused 408,750 ADA, Withdrawn 408,750 ADA |
| 2 | CTW-26-0012 | Oura by TxPipe: Maintaining Cardano's Event Pipeline | Active 393,750 ADA, Withdrawn 131,250 ADA |
| 2 | CTW-26-0013 | Mithril Protocol | Active 1,602,356 ADA, Withdrawn 2,093,754 ADA |
| 2 | CTW-26-0014 | Intersect: Governance coordination and technical stewardship for the Cardano  ecosystem | Active 1.18956 ADA, Active 2,703,571,000,000 base units of c48cbb3d5e57ed56e276bc45f99ab39abe94e6cd7ac39fb402da47ad.0014df105553444d, Withdrawn 1,802,384,000,000 base units of c48cbb3d5e57ed56e276bc45f99ab39abe94e6cd7ac39fb402da47ad.0014df105553444d |
| 2 | CTW-26-0016 | MLabs Core Tool Maintenance & Enhancement: Plutarch and Ply | Active 148,779,277,200 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Active 1.22404 ADA, Withdrawn 49,593,092,400 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378 |
| 2 | CTW-26-0017 | Hardware Wallet Maintenance 2026 | Active 1,060,647.5 ADA, Withdrawn 212,129.5 ADA |
| 2 | CTW-26-0018 | Technical Coordination, Protocol Governance and Technical Review | Active 634,500 ADA, Paused 94,500 ADA, Withdrawn 464,000 ADA |
| 2 | CTW-26-0019 | IOR: Cardano Vision 2026: Human Centred, Scalable, Post Quantum Secure | Active 1,319,196,080,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Active 1.17663 ADA, Paused 1,319,196,090,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Paused 1.17663 ADA, Withdrawn 2,638,392,180,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Withdrawn 2.35326 ADA |
| 2 | CTW-26-0020 | 5am.earth Foundation: Decentralized Agricultural Trust Layer on Cardano | Active 4,850,000 ADA, Withdrawn 4,850,000 ADA |
| 2 | CTW-26-0022 | Tweag Core Cardano Infrastructure: Treasury Withdrawal 2026–2027 | Active 343,645,900,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Active 1.17663 ADA, Paused 343,645,900,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378, Withdrawn 2,749,167,230,000 base units of 1f3aec8bfe7ea4fe14c5f121e2a92e301afe414147860d557cac7e34.5553444378 |
| 2 | CTW-26-0023 | IO: Hydra | Active 2,152,274.54 ADA, Withdrawn 2,795,483.02 ADA |
| 2 | CTW-26-0024 | Se7en Labs - Daedalus Wallet Maintenance and Improvements 2026-2027 | Active 1.18956 ADA, Active 200,430,773,400 base units of c48cbb3d5e57ed56e276bc45f99ab39abe94e6cd7ac39fb402da47ad.0014df105553444d, Matured 36,948,994,800 base units of c48cbb3d5e57ed56e276bc45f99ab39abe94e6cd7ac39fb402da47ad.0014df105553444d, Paused 15,685,799,400 base units of c48cbb3d5e57ed56e276bc45f99ab39abe94e6cd7ac39fb402da47ad.0014df105553444d, Withdrawn 63,188,312,000 base units of c48cbb3d5e57ed56e276bc45f99ab39abe94e6cd7ac39fb402da47ad.0014df105553444d |
| 2 | CTW-26-0025 | AlphaGrowth - Cardano PRIME - Treasury Funding, Custody and Program Execution | Active 240,000 ADA, Withdrawn 118,800,000 ADA |

</details>

## Transcript search and exclusions

The initial JSON screen grouped snippets into 36-second windows with up to three neighboring snippets on either side; it required an entity/context match and either a number or financial verb, or a Glacier/voucher mention. Targeted second passes added engineering and deadline terms. The screening expressions used on the initial pass were as follows.

```python
num=re.compile(r'(?:\$\s*\d|\d[\d.,]*\s*(?:[mkb]\b|million|billion|trillion|thousand|percent|%|dollars?|ada\b)|\b(?:million|billion|trillion|thousand|hundred|percent|per cent)\b)',re.I)
term=re.compile(r'(?:treasur|intersect|(?:input output|iog|iohk)\b|emurgo|emerg[oau]|catalyst|budget|midnight|glacier|scavenger|voucher|genesis (?:ada|wallet|account|distribution)|redeem|audit|withdrawal|vendor|invoice|cardano foundation|reserve|stablecoin|allied to govern|constitutional committee|council|project [Cc]atalyst|development fund|integration|grant|investment|liquidity|[Aa]da\b)',re.I)
fin=re.compile(r'\b(?:bought|buy|contract|paid|cost|spend|spent|allocate|fund|withdraw|receiv|deposit|grant|hire|rebate|sponsor|invest|deliver|airdrop|distribut|deadline|promis|allocation|claim|budget|reimburse|funding|sold|sale|proposal|request|redeem)\w*',re.I)
```

Narrow manual review checked the nearby exchange for guesses, host introductions, small talk, third-party quotes, changes of speaker, and whether an amount was a cost, estimate, proposal or delivery. A second machine transcription of original audio is still a machine reading. No statistical estimate of false negatives is implied. A complete X export, source-aligned speaker labels, missing videos, corporate ledgers and exchange/fiat settlement records would each resolve different gaps.

<details><summary>All 708 YouTube-origin transcript IDs, dates and initial search coverage</summary>

A candidate count of zero describes the initial screen. Supplemental targeted checks also used direct JSON and date/topic lookups. Hours and snippet totals above refer to the underlying media.

| Source | Date | Title | Snippets | Candidate windows |
|---|---|---|---:|---:|
| [qjoJJ1ZO8nE](https://www.youtube.com/watch?v=qjoJJ1ZO8nE) | 2013-07-22 | How to Use PGP for Secure Email | 496 | 0 |
| [xKDk3l6nRc4](https://www.youtube.com/watch?v=xKDk3l6nRc4) | 2013-12-03 | How To Use Mailvelope | 258 | 0 |
| [9d3bp33AJFk](https://www.youtube.com/watch?v=9d3bp33AJFk) | 2015-02-26 | Foundations of a Programmable Society | 675 | 4 |
| [3bY66Zgr8Cs](https://www.youtube.com/watch?v=3bY66Zgr8Cs) | 2015-10-17 | A Brief Introduction to Smart Contracts | 455 | 1 |
| [-IBwDvxMnBc](https://www.youtube.com/watch?v=-IBwDvxMnBc) | 2017-02-09 | A Brief Update on ETC and Grothendieck | 1164 | 7 |
| [ugmOeNlxwqs](https://www.youtube.com/watch?v=ugmOeNlxwqs) | 2017-12-22 | Charles Hoskinson on Real Vision | 894 | 9 |
| [AYCfikWgEzg](https://www.youtube.com/watch?v=AYCfikWgEzg) | 2018-01-10 | Quick Update from Charles | 570 | 2 |
| [Z_WrH6EPAQs](https://www.youtube.com/watch?v=Z_WrH6EPAQs) | 2018-07-07 | Surprise AMA with Charles | 3360 | 18 |
| [T2naZzzsaus](https://www.youtube.com/watch?v=T2naZzzsaus) | 2018-08-10 | Surprise AMA with Charles Hoskinson 08/10/2018 | 3068 | 23 |
| [8gvd_EmIht4](https://www.youtube.com/watch?v=8gvd_EmIht4) | 2018-08-14 | August 15th Announcement | 389 | 4 |
| [jM4qbRkWeX0](https://www.youtube.com/watch?v=jM4qbRkWeX0) | 2018-09-09 | Surprise AMA with Bonus Questions | 3312 | 14 |
| [brmocm3ttQo](https://www.youtube.com/watch?v=brmocm3ttQo) | 2018-10-12 | A Brief Statement from Charles Hoskinson | 362 | 7 |
| [kmnbzUwlm0s](https://www.youtube.com/watch?v=kmnbzUwlm0s) | 2018-10-17 | Surprise AMA from Charles | 2441 | 20 |
| [AEP84LIBBuU](https://www.youtube.com/watch?v=AEP84LIBBuU) | 2018-11-14 | The Babylonian Captivity of Cardano has Ended | 285 | 6 |
| [zgSLvhlZ1LI](https://www.youtube.com/watch?v=zgSLvhlZ1LI) | 2018-11-16 | Surprise AMA 11/16/2018 | 2174 | 13 |
| [fqz1xXM3KL0](https://www.youtube.com/watch?v=fqz1xXM3KL0) | 2018-12-15 | End of Year Update for Cardano 12/15/2018 | 1016 | 11 |
| [GZidMiXYwTY](https://www.youtube.com/watch?v=GZidMiXYwTY) | 2018-12-20 | Some Thoughts on Shelley and Cardano Features | 787 | 1 |
| [bcMNm6QeGkY](https://www.youtube.com/watch?v=bcMNm6QeGkY) | 2018-12-22 | Surprise Holiday AMA | 2349 | 23 |
| [KY3MBrc1rak](https://www.youtube.com/watch?v=KY3MBrc1rak) | 2018-12-31 | Good News | 443 | 4 |
| [pQakcFK72Oc](https://www.youtube.com/watch?v=pQakcFK72Oc) | 2019-01-15 | AMA 01/15/2019 | 2410 | 14 |
| [3-rbn73cUEk](https://www.youtube.com/watch?v=3-rbn73cUEk) | 2019-02-09 | In Defense of Peer Review | 477 | 1 |
| [1zR9gMSIZKs](https://www.youtube.com/watch?v=1zR9gMSIZKs) | 2019-02-16 | Another Surprise AMA 02/16/2019 | 2920 | 24 |
| [GYEOL9oxqac](https://www.youtube.com/watch?v=GYEOL9oxqac) | 2019-02-18 | CryptoCandor & Charles Hoskinson \| IOHK & Cardano | 2076 | 14 |
| [kL6Tl17BGGw](https://www.youtube.com/watch?v=kL6Tl17BGGw) | 2019-02-26 | Charles Hoskinson interviewed by EMURGO 2019 - #10yearchallenge #sparkjoy | 313 | 0 |
| [f-rqaTLwWgs](https://www.youtube.com/watch?v=f-rqaTLwWgs) | 2019-03-12 | Surprise AMA 03/12/2019 | 1704 | 6 |
| [j5txNZN39_A](https://www.youtube.com/watch?v=j5txNZN39_A) | 2019-03-22 | Quick Update 03/22/2019 | 364 | 0 |
| [K866-fSg9yg](https://www.youtube.com/watch?v=K866-fSg9yg) | 2019-03-24 | Surprise AMA 03/24/2019 | 1199 | 4 |
| [sc4D2KrvaNA](https://www.youtube.com/watch?v=sc4D2KrvaNA) | 2019-03-31 | Surprise AMA 03/31/2019 | 2389 | 5 |
| [IvXlvgaRSPc](https://www.youtube.com/watch?v=IvXlvgaRSPc) | 2019-04-09 | A brief statement on the Recent Breaker Magazine Article | 277 | 0 |
| [pBXZVrBQ6U8](https://www.youtube.com/watch?v=pBXZVrBQ6U8) | 2019-04-21 | Post Conference recap, thoughts and an AMA 04/21/2019 | 2821 | 21 |
| [hO8eOlMJggM](https://www.youtube.com/watch?v=hO8eOlMJggM) | 2019-04-25 | Surprise AMA 04/25/2019 | 2599 | 19 |
| [A6x0CAWyCs8](https://www.youtube.com/watch?v=A6x0CAWyCs8) | 2019-05-05 | A brief chat from Mongolia | 323 | 1 |
| [18cHBNdScOw](https://www.youtube.com/watch?v=18cHBNdScOw) | 2019-05-14 | Other projects and Interoperability | 430 | 6 |
| [AnamZnCe67A](https://www.youtube.com/watch?v=AnamZnCe67A) | 2019-05-16 | Consensus Wrap Up and Some Housecleaning | 567 | 6 |
| [umQDlQkHeQM](https://www.youtube.com/watch?v=umQDlQkHeQM) | 2019-05-20 | Short AMA 05/20/2019 | 1367 | 6 |
| [K6_EcEMbFoY](https://www.youtube.com/watch?v=K6_EcEMbFoY) | 2019-05-21 | Some more info on the Testnet 05/21/2019 | 600 | 2 |
| [1dbTs1pPJIg](https://www.youtube.com/watch?v=1dbTs1pPJIg) | 2019-05-24 | 499 Block Korea Questions | 1151 | 7 |
| [tz7oMMsdOtM](https://www.youtube.com/watch?v=tz7oMMsdOtM) | 2019-05-26 | Surprise AMA 05/26/2019 | 2619 | 19 |
| [nwMZFGHo1p4](https://www.youtube.com/watch?v=nwMZFGHo1p4) | 2019-06-06 | Post-Roadmap Comments and Some Reddit Questions | 1180 | 7 |
| [v2718ahybAc](https://www.youtube.com/watch?v=v2718ahybAc) | 2019-06-18 | Georgia Special AMA 06/18/2019 | 797 | 2 |
| [1qoeLinJ3rg](https://www.youtube.com/watch?v=1qoeLinJ3rg) | 2019-07-04 | Special 4th of July Surprise AMA | 1575 | 16 |
| [RVyi-0BcyqM](https://www.youtube.com/watch?v=RVyi-0BcyqM) | 2019-07-14 | Brief Update on Cardano | 385 | 1 |
| [OlnZZ0Uq4JA](https://www.youtube.com/watch?v=OlnZZ0Uq4JA) | 2019-07-17 | A brief statement about social media and my health | 193 | 1 |
| [TjV4KG90_LU](https://www.youtube.com/watch?v=TjV4KG90_LU) | 2019-08-04 | Surprise AMA 08/04/2019 | 2219 | 12 |
| [bmkQDlhsNGc](https://www.youtube.com/watch?v=bmkQDlhsNGc) | 2019-08-30 | Surprise AMA 08-30-2019 | 1471 | 2 |
| [qEySNR8NQvg](https://www.youtube.com/watch?v=qEySNR8NQvg) | 2019-10-06 | Surprise AMA 10/06/2019 | 2430 | 14 |
| [LHjbIVxNQY4](https://www.youtube.com/watch?v=LHjbIVxNQY4) | 2019-10-21 | Surprise AMA 10/21/2019 | 1535 | 14 |
| [5WnbqhFkwJo](https://www.youtube.com/watch?v=5WnbqhFkwJo) | 2019-11-02 | Surprise AMA November 2nd, 2019 | 1836 | 4 |
| [Ch2EgLZYtxE](https://www.youtube.com/watch?v=Ch2EgLZYtxE) | 2019-11-07 | Surprise Quick AMA November 7th, 2019 | 670 | 8 |
| [TKOGrOUP0-I](https://www.youtube.com/watch?v=TKOGrOUP0-I) | 2019-11-13 | Quick Update on the Balance Check | 453 | 6 |
| [lSVNj3g6sDM](https://www.youtube.com/watch?v=lSVNj3g6sDM) | 2019-11-21 | Surprise AMA 11/21/2019 From Dubai | 1223 | 5 |
| [iihGKFoQpvk](https://www.youtube.com/watch?v=iihGKFoQpvk) | 2019-11-29 | Surprise AMA November 29th, 2019 | 1146 | 6 |
| [ahqkXyq5L3c](https://www.youtube.com/watch?v=ahqkXyq5L3c) | 2019-12-05 | Some Thoughts about the Cardano Foundation | 456 | 6 |
| [lxTeoSN02T4](https://www.youtube.com/watch?v=lxTeoSN02T4) | 2019-12-05 | Surprise AMA December 5th, 2019 | 1311 | 12 |
| [xr4UWKAg2Lw](https://www.youtube.com/watch?v=xr4UWKAg2Lw) | 2019-12-13 | Brief Update from Sweden: Waking the Jormungandr | 131 | 0 |
| [CBGYIHb600w](https://www.youtube.com/watch?v=CBGYIHb600w) | 2020-01-03 | Cardano AMA Jan 3rd, 2020 | 2009 | 6 |
| [a_KCEFk1QY0](https://www.youtube.com/watch?v=a_KCEFk1QY0) | 2020-01-12 | Update 01/12/2020 | 491 | 7 |
| [74UdVaxyMec](https://www.youtube.com/watch?v=74UdVaxyMec) | 2020-01-27 | Cardano Update 01/27/2020 | 715 | 2 |
| [VGOR6nQFkiE](https://www.youtube.com/watch?v=VGOR6nQFkiE) | 2020-02-03 | Update 02/03/2020 | 372 | 2 |
| [T4hjGjredpw](https://www.youtube.com/watch?v=T4hjGjredpw) | 2020-02-04 | Some Brief Comments on Process | 794 | 8 |
| [RiDabsloBHA](https://www.youtube.com/watch?v=RiDabsloBHA) | 2020-02-12 | Update 02/12/2020 | 844 | 2 |
| [FiGORu0f8jU](https://www.youtube.com/watch?v=FiGORu0f8jU) | 2020-02-24 | Update 02/24/2020 | 685 | 4 |
| [hFItbvj-EJw](https://www.youtube.com/watch?v=hFItbvj-EJw) | 2020-02-28 | Brief Update 02/28/2020 | 262 | 2 |
| [QuvC0BWkfTo](https://www.youtube.com/watch?v=QuvC0BWkfTo) | 2020-03-09 | Goodbye 20th Century, Cryptocurrency is the Future | 275 | 1 |
| [fmq28tYtXqs](https://www.youtube.com/watch?v=fmq28tYtXqs) | 2020-03-09 | Hail Hydra!!! | 251 | 0 |
| [N9ujlHHfgg4](https://www.youtube.com/watch?v=N9ujlHHfgg4) | 2020-03-14 | An Update | 473 | 0 |
| [ZQEZvK8sHxg](https://www.youtube.com/watch?v=ZQEZvK8sHxg) | 2020-03-15 | Sunday AMA March 15, 2020 | 1669 | 11 |
| [jlZqbfFqAl4](https://www.youtube.com/watch?v=jlZqbfFqAl4) | 2020-03-16 | Cf Lawsuit | 96 | 1 |
| [PFN_QENwNQw](https://www.youtube.com/watch?v=PFN_QENwNQw) | 2020-03-18 | Virtual Conference | 140 | 0 |
| [9rClM2pLNmo](https://www.youtube.com/watch?v=9rClM2pLNmo) | 2020-03-19 | Surprise AMA 03/19/2020 | 1906 | 9 |
| [Cc96-Mj20w0](https://www.youtube.com/watch?v=Cc96-Mj20w0) | 2020-03-23 | Deadlines and Delays | 849 | 0 |
| [EkOnYhZuWHE](https://www.youtube.com/watch?v=EkOnYhZuWHE) | 2020-03-24 | On Wikipedia | 269 | 0 |
| [M67Z1d-sUug](https://www.youtube.com/watch?v=M67Z1d-sUug) | 2020-04-02 | ZKProof Workshop | 132 | 0 |
| [XOm5XT5IzQk](https://www.youtube.com/watch?v=XOm5XT5IzQk) | 2020-04-03 | Some Updates and Some COVID Thoughts 04/03/2020 | 2527 | 12 |
| [ruYuyKNUWK4](https://www.youtube.com/watch?v=ruYuyKNUWK4) | 2020-04-13 | Farewell to Conway | 112 | 0 |
| [g7uySEgt06c](https://www.youtube.com/watch?v=g7uySEgt06c) | 2020-04-17 | How we will launch Shelley | 973 | 5 |
| [a3bQ1u4DYns](https://www.youtube.com/watch?v=a3bQ1u4DYns) | 2020-04-19 | Saturday Night Live AMA 04/18/2020 | 3168 | 18 |
| [jfq0bbubaQo](https://www.youtube.com/watch?v=jfq0bbubaQo) | 2020-04-21 | How Byron to Shelley Wallet Migration and ITN Reward Redemption Works | 498 | 12 |
| [Ld8aK0gv1ks](https://www.youtube.com/watch?v=Ld8aK0gv1ks) | 2020-04-25 | Audit is out! | 200 | 7 |
| [EydKfaRDKJs](https://www.youtube.com/watch?v=EydKfaRDKJs) | 2020-04-26 | Few Updates | 2344 | 20 |
| [l0lNjYuSrpc](https://www.youtube.com/watch?v=l0lNjYuSrpc) | 2020-04-26 | On Propaganda Part 2 | 1140 | 2 |
| [B-CDHfx23C4](https://www.youtube.com/watch?v=B-CDHfx23C4) | 2020-04-28 | Update 04/28/2020 | 521 | 1 |
| [vA2MKMCp4NY](https://www.youtube.com/watch?v=vA2MKMCp4NY) | 2020-04-30 | Quick Update 04/30/2020 | 473 | 0 |
| [WWUCgaKO77k](https://www.youtube.com/watch?v=WWUCgaKO77k) | 2020-05-03 | Strawman Authentication and Anti-Counterfeiting with Cardano | 708 | 0 |
| [rpNe1qkjnz4](https://www.youtube.com/watch?v=rpNe1qkjnz4) | 2020-05-04 | Some Reddit Questions | 3978 | 17 |
| [EnRzmInvlbY](https://www.youtube.com/watch?v=EnRzmInvlbY) | 2020-05-06 | Legends of Valour | 620 | 2 |
| [bGt1l6Syr0E](https://www.youtube.com/watch?v=bGt1l6Syr0E) | 2020-05-07 | Marketing and Adoption | 806 | 6 |
| [4jb5r-O5Uhk](https://www.youtube.com/watch?v=4jb5r-O5Uhk) | 2020-05-11 | Pioneers! | 275 | 1 |
| [9lXbZtiUa_8](https://www.youtube.com/watch?v=9lXbZtiUa_8) | 2020-05-12 | Legends of Valour and Other Stuff (Not Cardano) | 2011 | 3 |
| [oA6V3LQ_wYY](https://www.youtube.com/watch?v=oA6V3LQ_wYY) | 2020-05-14 | Brief Update on Pioneers | 227 | 0 |
| [-CJ5pcullgg](https://www.youtube.com/watch?v=-CJ5pcullgg) | 2020-05-17 | Sunday AMA 05/17/2020 | 2980 | 25 |
| [caGuh653wVI](https://www.youtube.com/watch?v=caGuh653wVI) | 2020-05-29 | Surprise AMA 05/29/2020 | 2460 | 19 |
| [w3xEAwFeD7o](https://www.youtube.com/watch?v=w3xEAwFeD7o) | 2020-05-29 | Quick Thoughts on Politics | 291 | 0 |
| [4LUN7O5OD3c](https://www.youtube.com/watch?v=4LUN7O5OD3c) | 2020-06-01 | The Path Ahead | 442 | 1 |
| [RUacIpfCA_M](https://www.youtube.com/watch?v=RUacIpfCA_M) | 2020-06-03 | ITN | 133 | 1 |
| [aDLKGmMVKMA](https://www.youtube.com/watch?v=aDLKGmMVKMA) | 2020-06-12 | Cardano Summit | 79 | 0 |
| [hGtijUxl0q4](https://www.youtube.com/watch?v=hGtijUxl0q4) | 2020-06-16 | Surprise AMA 06/16/2020 | 1534 | 6 |
| [vJ_8zQlqMCI](https://www.youtube.com/watch?v=vJ_8zQlqMCI) | 2020-06-18 | Some more comments on the vote | 257 | 6 |
| [NaR5W78eFo4](https://www.youtube.com/watch?v=NaR5W78eFo4) | 2020-06-20 | Surprise AMA 06/20/2020 | 3060 | 19 |
| [aZRBDTDM8OM](https://www.youtube.com/watch?v=aZRBDTDM8OM) | 2020-06-24 | Cardano's Charles Hoskinson: 3rd Gen Blockchains, ADA & Shelley Developments \| Cryptonites | 1651 | 8 |
| [nYX3rnUM89Y](https://www.youtube.com/watch?v=nYX3rnUM89Y) | 2020-06-28 | Welcome to the Mess of Voting | 887 | 5 |
| [T5Z3OcBmzGw](https://www.youtube.com/watch?v=T5Z3OcBmzGw) | 2020-06-29 | Surprise AMA 06/29/2020 | 1543 | 8 |
| [YU4TIEMoa6k](https://www.youtube.com/watch?v=YU4TIEMoa6k) | 2020-06-29 | Brief Update on Dates | 141 | 0 |
| [M54bmPpqaeU](https://www.youtube.com/watch?v=M54bmPpqaeU) | 2020-07-02 | How to Build Great Things | 184 | 1 |
| [4BmzIvCjtWU](https://www.youtube.com/watch?v=4BmzIvCjtWU) | 2020-07-03 | Bitcoin Magazine Telegram | 77 | 0 |
| [Ne4hIYnKEVg](https://www.youtube.com/watch?v=Ne4hIYnKEVg) | 2020-07-04 | Happy 4th of July | 182 | 0 |
| [QKYnGvkcFfE](https://www.youtube.com/watch?v=QKYnGvkcFfE) | 2020-07-06 | Quick comment on PPP | 246 | 0 |
| [W54G1igwWNU](https://www.youtube.com/watch?v=W54G1igwWNU) | 2020-07-06 | RIP Charlie Daniels | 54 | 0 |
| [jGg_1tZid00](https://www.youtube.com/watch?v=jGg_1tZid00) | 2020-07-07 | Overzealous? | 417 | 0 |
| [zyPfAgXBuBw](https://www.youtube.com/watch?v=zyPfAgXBuBw) | 2020-07-07 | PPP | 272 | 7 |
| [HvIAgDEUC4o](https://www.youtube.com/watch?v=HvIAgDEUC4o) | 2020-07-10 | Thoughts on Cross Chain Communication, Sidechains, NiPoPoWs and Litecoin | 749 | 14 |
| [OmzmXfVe7Ww](https://www.youtube.com/watch?v=OmzmXfVe7Ww) | 2020-07-14 | Scams Scams and more Scams! | 340 | 0 |
| [pgEzoYeWK_Q](https://www.youtube.com/watch?v=pgEzoYeWK_Q) | 2020-07-15 | Twitter Hacks | 93 | 0 |
| [0QtQGzqAIiU](https://www.youtube.com/watch?v=0QtQGzqAIiU) | 2020-07-17 | Decentralized? | 825 | 3 |
| [ALG0OkFTg0A](https://www.youtube.com/watch?v=ALG0OkFTg0A) | 2020-07-18 | A bit of detail on the rest of the year for Cardano | 738 | 5 |
| [qsD8AWJ_fpY](https://www.youtube.com/watch?v=qsD8AWJ_fpY) | 2020-07-21 | Feedback Loops | 327 | 1 |
| [eilQyJJQY9c](https://www.youtube.com/watch?v=eilQyJJQY9c) | 2020-07-23 | How to Fix Twitter: Prism, Crypto, dids and Verified Tweets | 791 | 1 |
| [jrY9sXv0FLw](https://www.youtube.com/watch?v=jrY9sXv0FLw) | 2020-07-23 | The Coming Update | 261 | 1 |
| [GV52k4FomsI](https://www.youtube.com/watch?v=GV52k4FomsI) | 2020-07-26 | Saturday Night Live | 1439 | 10 |
| [SROZk6AZ6pM](https://www.youtube.com/watch?v=SROZk6AZ6pM) | 2020-07-27 | A Few Thoughts for August | 587 | 4 |
| [_9prKEdVvrE](https://www.youtube.com/watch?v=_9prKEdVvrE) | 2020-07-29 | Shelley is fully launched! | 253 | 1 |
| [dHo_EUyShOg](https://www.youtube.com/watch?v=dHo_EUyShOg) | 2020-07-30 | The Haskell Elephant in the Room | 487 | 2 |
| [6dhbg_hJTqA](https://www.youtube.com/watch?v=6dhbg_hJTqA) | 2020-08-01 | August 1st, 2020 Surprise AMA | 2517 | 17 |
| [fqrAzBAi64c](https://www.youtube.com/watch?v=fqrAzBAi64c) | 2020-08-05 | Security Foundations: How to Secure Your Wallet Recovery Phrase for Cryptocurrency Wallets | 2504 | 2 |
| [xiDHg-Ql2hU](https://www.youtube.com/watch?v=xiDHg-Ql2hU) | 2020-08-06 | The Shelley Hybrid Era and the d parameter | 783 | 3 |
| [JwhB2YKYFKs](https://www.youtube.com/watch?v=JwhB2YKYFKs) | 2020-08-07 | The Proposed New Paper Wallet (PGP Secured QR Codes with Bounty) | 351 | 5 |
| [oHUQuXOwYeU](https://www.youtube.com/watch?v=oHUQuXOwYeU) | 2020-08-09 | ETC at  Crossroads | 745 | 16 |
| [tNF4q2aB9uo](https://www.youtube.com/watch?v=tNF4q2aB9uo) | 2020-08-09 | Some Thoughts on Stakepool Guilds and Portfolios | 542 | 2 |
| [Cspqt-nZqsc](https://www.youtube.com/watch?v=Cspqt-nZqsc) | 2020-08-10 | Bailout? | 534 | 6 |
| [beIzGT_19Tw](https://www.youtube.com/watch?v=beIzGT_19Tw) | 2020-08-10 | Brief Comments on the Yubikey PGP Step (Security Foundations) | 244 | 0 |
| [rUT4Ou16HIw](https://www.youtube.com/watch?v=rUT4Ou16HIw) | 2020-08-11 | Humbled | 355 | 2 |
| [4kB_bnYNGlc](https://www.youtube.com/watch?v=4kB_bnYNGlc) | 2020-08-14 | Surprise AMA 08/14/2020 | 3193 | 16 |
| [m1BgTNmn2AM](https://www.youtube.com/watch?v=m1BgTNmn2AM) | 2020-08-16 | More Podcasts in the Cardano Ecosystem | 282 | 5 |
| [D4Ucaf8clbg](https://www.youtube.com/watch?v=D4Ucaf8clbg) | 2020-08-18 | Delegation Portfolios and Hardware Updates for Cardano | 235 | 0 |
| [_njXzbOuXvg](https://www.youtube.com/watch?v=_njXzbOuXvg) | 2020-08-18 | A Special Thank You | 83 | 0 |
| [BscNtet7TLo](https://www.youtube.com/watch?v=BscNtet7TLo) | 2020-08-19 | Thursday Release | 263 | 0 |
| [F0lR_u7BVho](https://www.youtube.com/watch?v=F0lR_u7BVho) | 2020-08-20 | Process for Decision Making and Innovation for ETC | 964 | 3 |
| [aO1S6MOrZcE](https://www.youtube.com/watch?v=aO1S6MOrZcE) | 2020-08-22 | The Future of ETC | 810 | 8 |
| [w20JmQDeqxU](https://www.youtube.com/watch?v=w20JmQDeqxU) | 2020-08-27 | Cardano Update | 880 | 3 |
| [ojLCSaxfGgw](https://www.youtube.com/watch?v=ojLCSaxfGgw) | 2020-08-28 | ETC ECIP Meetings Next Week | 819 | 8 |
| [EtIu5w2A7Vw](https://www.youtube.com/watch?v=EtIu5w2A7Vw) | 2020-08-30 | A Few Quick Thoughts | 478 | 0 |
| [lIz3GnCHbOc](https://www.youtube.com/watch?v=lIz3GnCHbOc) | 2020-08-30 | Surprise AMA 08/30/2020 | 3570 | 13 |
| [8U91YBoQbVs](https://www.youtube.com/watch?v=8U91YBoQbVs) | 2020-09-02 | Shelley Update | 525 | 5 |
| [qM192wAV4LA](https://www.youtube.com/watch?v=qM192wAV4LA) | 2020-09-04 | Rough Days | 513 | 0 |
| [uZgDxPCXgPo](https://www.youtube.com/watch?v=uZgDxPCXgPo) | 2020-09-07 | Atala versus Cardano (Permissioned versus Permissionless) | 448 | 2 |
| [wxJf4SJKZxI](https://www.youtube.com/watch?v=wxJf4SJKZxI) | 2020-09-07 | A Brief Update on Foundation Community Roadmap | 309 | 1 |
| [JITBR2SwynU](https://www.youtube.com/watch?v=JITBR2SwynU) | 2020-09-08 | Surprise AMA 09/08/2020 | 2537 | 15 |
| [UI5zWd1gRLI](https://www.youtube.com/watch?v=UI5zWd1gRLI) | 2020-09-15 | Brief Update | 184 | 1 |
| [7_zIzjWZHgg](https://www.youtube.com/watch?v=7_zIzjWZHgg) | 2020-09-16 | Governance and Cardano | 1330 | 14 |
| [BFa9zL_Dl_w](https://www.youtube.com/watch?v=BFa9zL_Dl_w) | 2020-09-16 | Update and Few Thoughts | 987 | 5 |
| [TF9nfwmgWPA](https://www.youtube.com/watch?v=TF9nfwmgWPA) | 2020-09-26 | Surprise AMA 09/26/2020 | 4051 | 12 |
| [pv8Y4ZXoYoE](https://www.youtube.com/watch?v=pv8Y4ZXoYoE) | 2020-10-03 | Surprise AMA 10/03/2020 | 2670 | 9 |
| [3_wJOF4Y8gU](https://www.youtube.com/watch?v=3_wJOF4Y8gU) | 2020-10-07 | Accountability in Funding from Voltaire | 369 | 11 |
| [Fvri92MyTpw](https://www.youtube.com/watch?v=Fvri92MyTpw) | 2020-10-11 | Surprise AMA 10/10/2020 | 1985 | 12 |
| [LyFigdBWVis](https://www.youtube.com/watch?v=LyFigdBWVis) | 2020-10-23 | Politics, Expensify and Business | 299 | 0 |
| [Q9wc36xuIEk](https://www.youtube.com/watch?v=Q9wc36xuIEk) | 2020-10-23 | Brief Statement on Wikipedia | 638 | 4 |
| [6n_CxVxOHUQ](https://www.youtube.com/watch?v=6n_CxVxOHUQ) | 2020-10-26 | My Speech at the Independent National Convention | 643 | 1 |
| [Vbg8qmWH5Zs](https://www.youtube.com/watch?v=Vbg8qmWH5Zs) | 2020-10-27 | Surprise AMA 10/27/2020 | 2649 | 13 |
| [l5wADba8kCw](https://www.youtube.com/watch?v=l5wADba8kCw) | 2020-10-29 | Brief Comments on Goguen | 755 | 10 |
| [ZwWg2SsvCw4](https://www.youtube.com/watch?v=ZwWg2SsvCw4) | 2020-10-30 | Friday Night Musings | 1391 | 8 |
| [2yPUj2oFgY0](https://www.youtube.com/watch?v=2yPUj2oFgY0) | 2020-11-03 | Charles Hoskinson Interviews Everipedia's  Sam Kazemian | 1515 | 1 |
| [42IPWYvC5Ms](https://www.youtube.com/watch?v=42IPWYvC5Ms) | 2020-11-06 | Birthday Musings and Wisdom | 1181 | 2 |
| [zaTcYGkY7YU](https://www.youtube.com/watch?v=zaTcYGkY7YU) | 2020-11-07 | The QFS Blockchain Conspiracy | 942 | 1 |
| [76xuDjULDts](https://www.youtube.com/watch?v=76xuDjULDts) | 2020-11-08 | Burdens of Proof | 738 | 6 |
| [eWPhHqWU-gc](https://www.youtube.com/watch?v=eWPhHqWU-gc) | 2020-11-10 | Surprise AMA 11/10/2020 | 1517 | 15 |
| [DZf-LE-LZAI](https://www.youtube.com/watch?v=DZf-LE-LZAI) | 2020-11-17 | Going from Bad to Worse: From Internet Voting to Blockchain Voting | 717 | 1 |
| [FFPxND5yVnk](https://www.youtube.com/watch?v=FFPxND5yVnk) | 2020-11-22 | Community Led Hubs | 722 | 11 |
| [k8a6tX53YPs](https://www.youtube.com/watch?v=k8a6tX53YPs) | 2020-12-03 | The Island, The Ocean and the Pond (Soon) | 797 | 8 |
| [A0Ixk45vGTA](https://www.youtube.com/watch?v=A0Ixk45vGTA) | 2020-12-08 | Vaccines: What Next? | 817 | 0 |
| [hhAOJyi_3lA](https://www.youtube.com/watch?v=hhAOJyi_3lA) | 2020-12-10 | Happy Birthday Ada! | 922 | 3 |
| [GlVU8ZiVUL0](https://www.youtube.com/watch?v=GlVU8ZiVUL0) | 2020-12-12 | Surprise AMA! 12/12/2020 | 3776 | 9 |
| [M5k9VinN9rs](https://www.youtube.com/watch?v=M5k9VinN9rs) | 2020-12-18 | Oracle Special | 426 | 3 |
| [o5iL4qCHrRU](https://www.youtube.com/watch?v=o5iL4qCHrRU) | 2020-12-22 | More on Ripple | 661 | 1 |
| [t8i9DnR2t0Q](https://www.youtube.com/watch?v=t8i9DnR2t0Q) | 2020-12-22 | Ripple Lawsuit | 399 | 1 |
| [Ofj9u6e1tUo](https://www.youtube.com/watch?v=Ofj9u6e1tUo) | 2020-12-27 | Governance Thoughts for 2021 | 1117 | 12 |
| [TFf2cRfJ-d0](https://www.youtube.com/watch?v=TFf2cRfJ-d0) | 2021-01-03 | Happy Birthday Bitcoin | 238 | 0 |
| [4f9mQ61md0c](https://www.youtube.com/watch?v=4f9mQ61md0c) | 2021-01-06 | A Republic if you can Keep it | 530 | 0 |
| [fDxLwjdMWxQ](https://www.youtube.com/watch?v=fDxLwjdMWxQ) | 2021-01-09 | Freedom of Speech and Expression | 423 | 1 |
| [iLq6mRk2dyg](https://www.youtube.com/watch?v=iLq6mRk2dyg) | 2021-01-10 | Surprise AMA 01/10/2021 | 2188 | 5 |
| [JilEb42q-CI](https://www.youtube.com/watch?v=JilEb42q-CI) | 2021-01-11 | Social Media Curation | 1680 | 8 |
| [tISWdySUuXQ](https://www.youtube.com/watch?v=tISWdySUuXQ) | 2021-01-12 | Congratulations to the Fund2 Recipients | 321 | 6 |
| [8stwgHzs-fY](https://www.youtube.com/watch?v=8stwgHzs-fY) | 2021-01-16 | Blue Skies and Social Media | 913 | 2 |
| [yzqY8zwVYp4](https://www.youtube.com/watch?v=yzqY8zwVYp4) | 2021-01-16 | Surprise AMA 01/16/2021 | 2477 | 13 |
| [0bDAo3scd6c](https://www.youtube.com/watch?v=0bDAo3scd6c) | 2021-01-19 | Rays of Hope for Coronavirus | 355 | 3 |
| [Zaw7uw6hWAs](https://www.youtube.com/watch?v=Zaw7uw6hWAs) | 2021-01-21 | Upcoming Tax Policy | 297 | 2 |
| [U43ewK1tyv0](https://www.youtube.com/watch?v=U43ewK1tyv0) | 2021-01-23 | Surprise AMA 01/22-23/2021 | 3239 | 16 |
| [qdpfuuHbxPI](https://www.youtube.com/watch?v=qdpfuuHbxPI) | 2021-01-23 | RIP Larry King | 153 | 0 |
| [P2sNyAZLLqg](https://www.youtube.com/watch?v=P2sNyAZLLqg) | 2021-01-24 | Global Events, Coronavirus, and the Information Age | 1350 | 0 |
| [TlF7bNf6xkw](https://www.youtube.com/watch?v=TlF7bNf6xkw) | 2021-01-29 | Freya | 28 | 0 |
| [IQMdjfEC_5k](https://www.youtube.com/watch?v=IQMdjfEC_5k) | 2021-01-30 | Ripple Responds and FOIA | 685 | 5 |
| [q8OjPwB25PM](https://www.youtube.com/watch?v=q8OjPwB25PM) | 2021-01-30 | Doge Special | 3405 | 11 |
| [u6sqlvvCXUo](https://www.youtube.com/watch?v=u6sqlvvCXUo) | 2021-01-31 | Johnson and Johnson and Novavax | 839 | 0 |
| [QcUkFNT0yiY](https://www.youtube.com/watch?v=QcUkFNT0yiY) | 2021-02-01 | Market Stability and Pump and Dumps | 372 | 4 |
| [LYS9sUP0BoI](https://www.youtube.com/watch?v=LYS9sUP0BoI) | 2021-02-02 | Welcome to Cardano | 260 | 2 |
| [sSq--hqgJl8](https://www.youtube.com/watch?v=sSq--hqgJl8) | 2021-02-02 | Cointelegraph | 448 | 0 |
| [5Etbrp3Z_lY](https://www.youtube.com/watch?v=5Etbrp3Z_lY) | 2021-02-03 | SpaceX Hiring | 202 | 0 |
| [xFn3R3jmBJI](https://www.youtube.com/watch?v=xFn3R3jmBJI) | 2021-02-04 | Congratulations to the Community Delegation Pools | 128 | 2 |
| [K3l3_SAGXEE](https://www.youtube.com/watch?v=K3l3_SAGXEE) | 2021-02-09 | Surprise AMA 02/09/2021 | 2517 | 10 |
| [lFs8mBrdtCY](https://www.youtube.com/watch?v=lFs8mBrdtCY) | 2021-02-12 | Coming Birds | 802 | 9 |
| [5d8dChQV2WY](https://www.youtube.com/watch?v=5d8dChQV2WY) | 2021-02-14 | Progress | 517 | 4 |
| [I__TfoBEqh8](https://www.youtube.com/watch?v=I__TfoBEqh8) | 2021-02-16 | Brief Comment on Peer Review | 228 | 0 |
| [eO1et6tKCXk](https://www.youtube.com/watch?v=eO1et6tKCXk) | 2021-02-16 | Update on Mary | 155 | 0 |
| [faF78o1d3gg](https://www.youtube.com/watch?v=faF78o1d3gg) | 2021-02-16 | Fan Mail | 174 | 2 |
| [vlHGgIipSks](https://www.youtube.com/watch?v=vlHGgIipSks) | 2021-02-17 | RIP Rush Limbaugh | 306 | 0 |
| [06Wo6tjqef0](https://www.youtube.com/watch?v=06Wo6tjqef0) | 2021-02-19 | Giveaway Scams | 274 | 3 |
| [36BMWCB9I2w](https://www.youtube.com/watch?v=36BMWCB9I2w) | 2021-02-19 | Trillion Dollar Bitcoin | 312 | 2 |
| [BFNhXQKzN4E](https://www.youtube.com/watch?v=BFNhXQKzN4E) | 2021-02-20 | Some Housekeeping | 424 | 6 |
| [VPUiy0PZ4zU](https://www.youtube.com/watch?v=VPUiy0PZ4zU) | 2021-02-22 | Surprise AMA 02/22/2021 | 1372 | 4 |
| [6nTPsUXTIa4](https://www.youtube.com/watch?v=6nTPsUXTIa4) | 2021-02-24 | Tuesday Night Roll-up | 830 | 3 |
| [6eD_rnII3ms](https://www.youtube.com/watch?v=6eD_rnII3ms) | 2021-02-26 | Surprise AMA 02/26/2021 | 1413 | 7 |
| [EaNLgFf6zVc](https://www.youtube.com/watch?v=EaNLgFf6zVc) | 2021-03-01 | Welcome to the Mary Era | 270 | 0 |
| [w2bhIQdzeI4](https://www.youtube.com/watch?v=w2bhIQdzeI4) | 2021-03-01 | On Governance (The Nick Szabo Video) | 1049 | 3 |
| [RnfF7xIL-jQ](https://www.youtube.com/watch?v=RnfF7xIL-jQ) | 2021-03-04 | Some real talk about Lockdowns | 706 | 0 |
| [i49HcT3vOOY](https://www.youtube.com/watch?v=i49HcT3vOOY) | 2021-03-04 | Fan Mail and some Updates | 182 | 0 |
| [zoRYts9vp2s](https://www.youtube.com/watch?v=zoRYts9vp2s) | 2021-03-05 | People of IOG: Dr. Mihaela Ulieru | 3012 | 7 |
| [Z8vN6Ol7cgI](https://www.youtube.com/watch?v=Z8vN6Ol7cgI) | 2021-03-07 | Sunday AMA 03/07/2021 | 1552 | 6 |
| [63XbuZZjhkk](https://www.youtube.com/watch?v=63XbuZZjhkk) | 2021-03-08 | Brief comments on belief and culture | 672 | 3 |
| [vjfn0CBRJ3A](https://www.youtube.com/watch?v=vjfn0CBRJ3A) | 2021-03-09 | Morning Update | 488 | 6 |
| [JJorRPk767s](https://www.youtube.com/watch?v=JJorRPk767s) | 2021-03-10 | Cardano Protocol Parameters | 611 | 6 |
| [T7Da6sFAxuI](https://www.youtube.com/watch?v=T7Da6sFAxuI) | 2021-03-13 | Bright Horizons | 465 | 0 |
| [KUg2Zee4EmE](https://www.youtube.com/watch?v=KUg2Zee4EmE) | 2021-03-16 | People of IOG: Dan Friedman | 4597 | 10 |
| [Z2gcNkeJ4Rk](https://www.youtube.com/watch?v=Z2gcNkeJ4Rk) | 2021-03-16 | Welcome to the Family Coinbase | 68 | 0 |
| [oMRGUCLQPYo](https://www.youtube.com/watch?v=oMRGUCLQPYo) | 2021-03-19 | Short Thoughts: When Does Cardano Realize its Potential? | 315 | 3 |
| [VQi0_qJ36M8](https://www.youtube.com/watch?v=VQi0_qJ36M8) | 2021-03-21 | Some Thoughts on DApps | 965 | 6 |
| [BmJ8j0bSr2Y](https://www.youtube.com/watch?v=BmJ8j0bSr2Y) | 2021-03-23 | Closing the Auction and Donation | 160 | 0 |
| [TRnfxbdh0H4](https://www.youtube.com/watch?v=TRnfxbdh0H4) | 2021-03-23 | Passing Thoughts | 313 | 1 |
| [z3D3toGtFDQ](https://www.youtube.com/watch?v=z3D3toGtFDQ) | 2021-03-23 | King Soopers | 118 | 0 |
| [bLwyFADws8w](https://www.youtube.com/watch?v=bLwyFADws8w) | 2021-03-24 | NFTs | 475 | 8 |
| [-CdzVz9TjcM](https://www.youtube.com/watch?v=-CdzVz9TjcM) | 2021-03-28 | Surprise AMA March 27, 2021 | 2328 | 22 |
| [6God9Xtzuqs](https://www.youtube.com/watch?v=6God9Xtzuqs) | 2021-03-29 | Anti-Scam Group for Cardano Ecosystem | 121 | 1 |
| [AGWZ2HBSI7E](https://www.youtube.com/watch?v=AGWZ2HBSI7E) | 2021-03-29 | Price and Value | 943 | 14 |
| [06VoXkEI4xU](https://www.youtube.com/watch?v=06VoXkEI4xU) | 2021-03-31 | People of IOG: Dr. Lars Brunjes | 3767 | 5 |
| [jkgdxcGq6hE](https://www.youtube.com/watch?v=jkgdxcGq6hE) | 2021-03-31 | D=0 :) | 351 | 4 |
| [2mleC9eJiLM](https://www.youtube.com/watch?v=2mleC9eJiLM) | 2021-04-02 | Yet Again on Covid | 822 | 0 |
| [b_Sas_sAWPw](https://www.youtube.com/watch?v=b_Sas_sAWPw) | 2021-04-02 | Congratulation to the Fund3 Award Winners! | 199 | 6 |
| [WRYRjmMvkJM](https://www.youtube.com/watch?v=WRYRjmMvkJM) | 2021-04-05 | Some Musings about the Roadmap | 947 | 9 |
| [5YoulQ2SkJA](https://www.youtube.com/watch?v=5YoulQ2SkJA) | 2021-04-08 | More Fan Mail | 156 | 0 |
| [IxlL3RA3UyI](https://www.youtube.com/watch?v=IxlL3RA3UyI) | 2021-04-12 | Interview with Alessandro Konrad (SpaceBudz) | 590 | 3 |
| [dtVQl5ks2r0](https://www.youtube.com/watch?v=dtVQl5ks2r0) | 2021-04-12 | Pfizer Vaccine Experience | 631 | 2 |
| [QQqx4AOK8NQ](https://www.youtube.com/watch?v=QQqx4AOK8NQ) | 2021-04-14 | Work Life Balance and the Valley | 614 | 5 |
| [rM9DWe3-glg](https://www.youtube.com/watch?v=rM9DWe3-glg) | 2021-04-16 | Doge Bubble Edition | 186 | 1 |
| [nQR9nI9z_M4](https://www.youtube.com/watch?v=nQR9nI9z_M4) | 2021-04-19 | Regulation | 1032 | 9 |
| [8mP0JSgf9CU](https://www.youtube.com/watch?v=8mP0JSgf9CU) | 2021-04-22 | Surprise AMA 04/22/2021 | 2466 | 9 |
| [6-SzMKqvE_4](https://www.youtube.com/watch?v=6-SzMKqvE_4) | 2021-04-26 | People of IOG: Dr. Dynal Patel | 3067 | 8 |
| [yOTRp3PQKVk](https://www.youtube.com/watch?v=yOTRp3PQKVk) | 2021-04-27 | Birds | 854 | 7 |
| [Xm5BLHCcgl8](https://www.youtube.com/watch?v=Xm5BLHCcgl8) | 2021-04-29 | Africa Special Wrap-up | 527 | 2 |
| [786mOp2Xq7s](https://www.youtube.com/watch?v=786mOp2Xq7s) | 2021-05-04 | Short Update | 598 | 6 |
| [2zjMI0-83bE](https://www.youtube.com/watch?v=2zjMI0-83bE) | 2021-05-06 | More Fan Mail (@Cryptofly777) | 93 | 1 |
| [lbffkDq_7Go](https://www.youtube.com/watch?v=lbffkDq_7Go) | 2021-05-06 | Models, Game Theory, and Policy | 1625 | 1 |
| [uIIZrwokdwI](https://www.youtube.com/watch?v=uIIZrwokdwI) | 2021-05-12 | Tax Question | 150 | 2 |
| [C_9bxJUjGsc](https://www.youtube.com/watch?v=C_9bxJUjGsc) | 2021-05-15 | Mark Cuban Cardano | 332 | 3 |
| [iQd9XjEm8EE](https://www.youtube.com/watch?v=iQd9XjEm8EE) | 2021-05-17 | How to Fix Doge (For Elon Musk) | 262 | 0 |
| [Fe8nAz6Gdd4](https://www.youtube.com/watch?v=Fe8nAz6Gdd4) | 2021-05-19 | AMA 05/19/2021 | 2255 | 13 |
| [uLlIJT_J5u4](https://www.youtube.com/watch?v=uLlIJT_J5u4) | 2021-05-19 | Congratulations to the SPOs | 98 | 3 |
| [lMZ1xQzWtl4](https://www.youtube.com/watch?v=lMZ1xQzWtl4) | 2021-05-21 | Video for Jack: PoW versus PoS | 1380 | 0 |
| [oS5k_hT0aA4](https://www.youtube.com/watch?v=oS5k_hT0aA4) | 2021-05-23 | Mindfulness and Resilience | 711 | 4 |
| [ymrEvC_PA5o](https://www.youtube.com/watch?v=ymrEvC_PA5o) | 2021-05-29 | Thoughts on the Market and the Ecosystem | 486 | 2 |
| [PVcVyCOjMgs](https://www.youtube.com/watch?v=PVcVyCOjMgs) | 2021-06-04 | This is for Lex (On Vitalik and Ethereum) | 397 | 0 |
| [nkr1EKQrVeQ](https://www.youtube.com/watch?v=nkr1EKQrVeQ) | 2021-06-08 | Resources and 1 to N for Consensus | 768 | 2 |
| [FKh8hjJNhWc](https://www.youtube.com/watch?v=FKh8hjJNhWc) | 2021-06-16 | Charles Hoskinson: Cardano \| Lex Fridman Podcast #192 | 9507 | 34 |
| [mgDhIZg-ZAo](https://www.youtube.com/watch?v=mgDhIZg-ZAo) | 2021-06-21 | Surprise AMA 06/21/2021 | 1840 | 8 |
| [p7Cwy7BFQXw](https://www.youtube.com/watch?v=p7Cwy7BFQXw) | 2021-06-23 | RIP  John Mcafee | 166 | 0 |
| [NTHhgO85_iA](https://www.youtube.com/watch?v=NTHhgO85_iA) | 2021-06-25 | Fasting: Day 4 of 11 | 162 | 0 |
| [aKOtsnZ4Bfo](https://www.youtube.com/watch?v=aKOtsnZ4Bfo) | 2021-06-28 | Day 6 of 11 for my Fast | 386 | 0 |
| [E4PsKqIzdZA](https://www.youtube.com/watch?v=E4PsKqIzdZA) | 2021-07-04 | Congratulations Fund4 Winners and Happy July 4th | 164 | 8 |
| [yd1eg4QopV8](https://www.youtube.com/watch?v=yd1eg4QopV8) | 2021-07-08 | Brief Update on Alonzo | 216 | 3 |
| [MOOQgyG1-Aw](https://www.youtube.com/watch?v=MOOQgyG1-Aw) | 2021-07-15 | Djed StableCoin | 464 | 6 |
| [kC2JlXAMNnY](https://www.youtube.com/watch?v=kC2JlXAMNnY) | 2021-07-20 | Brief Update | 397 | 9 |
| [6z3j2AkiBd0](https://www.youtube.com/watch?v=6z3j2AkiBd0) | 2021-07-30 | Brief Update 07/30/2021 | 336 | 0 |
| [yKY6VwVq02s](https://www.youtube.com/watch?v=yKY6VwVq02s) | 2021-08-01 | Surprise AMA August 1st, 2021 | 3216 | 14 |
| [8y261_eImsE](https://www.youtube.com/watch?v=8y261_eImsE) | 2021-08-04 | Alonzo Hardfork Combinator Event Date | 818 | 6 |
| [JEF8dwF36qY](https://www.youtube.com/watch?v=JEF8dwF36qY) | 2021-08-06 | Warner-Portman-Sinema v Toomey-Wyden-Lummis | 721 | 3 |
| [KfADQiZ4zgw](https://www.youtube.com/watch?v=KfADQiZ4zgw) | 2021-08-06 | Being Productive in the Face of Chaos | 552 | 0 |
| [ZTExHbqVHAM](https://www.youtube.com/watch?v=ZTExHbqVHAM) | 2021-08-06 | Alonzo Purple | 213 | 1 |
| [hrE5YQGEBpA](https://www.youtube.com/watch?v=hrE5YQGEBpA) | 2021-08-07 | On ETC, the Treasury, and Other Concerns | 809 | 15 |
| [_G3v9boXc_U](https://www.youtube.com/watch?v=_G3v9boXc_U) | 2021-08-09 | Shelby and Sausage | 272 | 1 |
| [cPjUzOSim7Y](https://www.youtube.com/watch?v=cPjUzOSim7Y) | 2021-08-09 | Catalyst Fund5 Results | 210 | 10 |
| [xSXSZ5xLpYI](https://www.youtube.com/watch?v=xSXSZ5xLpYI) | 2021-08-10 | Brief Update | 698 | 11 |
| [rRDKbMEd_aY](https://www.youtube.com/watch?v=rRDKbMEd_aY) | 2021-08-13 | Surprise AMA 08/13/2021 | 2849 | 12 |
| [NKTnM5WzCBA](https://www.youtube.com/watch?v=NKTnM5WzCBA) | 2021-08-18 | Giveaway Scams | 326 | 3 |
| [wuZOXsMwmFg](https://www.youtube.com/watch?v=wuZOXsMwmFg) | 2021-08-18 | Afghanistan | 554 | 1 |
| [KaLZJs5Y_rE](https://www.youtube.com/watch?v=KaLZJs5Y_rE) | 2021-08-20 | Proof of Burn Challenge | 143 | 2 |
| [bUHFEmcyEE8](https://www.youtube.com/watch?v=bUHFEmcyEE8) | 2021-08-22 | Saturday Night Thoughts | 1754 | 10 |
| [p_3rVkKkl5o](https://www.youtube.com/watch?v=p_3rVkKkl5o) | 2021-08-23 | Scams and Misinformation about Cardano | 234 | 2 |
| [yIRdX3x0mhE](https://www.youtube.com/watch?v=yIRdX3x0mhE) | 2021-08-24 | Brief Update | 556 | 9 |
| [KbFBKO6zm8k](https://www.youtube.com/watch?v=KbFBKO6zm8k) | 2021-08-27 | Brief Update on Alonzo | 126 | 0 |
| [3ESn46Hj9Y4](https://www.youtube.com/watch?v=3ESn46Hj9Y4) | 2021-08-30 | FUD on Compliance | 212 | 3 |
| [w6jCJ7UMiZw](https://www.youtube.com/watch?v=w6jCJ7UMiZw) | 2021-08-30 | Surprise AMA August 30th, 2021 | 2830 | 15 |
| [dOQf7TtA7U4](https://www.youtube.com/watch?v=dOQf7TtA7U4) | 2021-09-01 | Vaccine Passports | 460 | 4 |
| [8lDE2FmtD20](https://www.youtube.com/watch?v=8lDE2FmtD20) | 2021-09-02 | Afghanistan and Cryptocurrency | 894 | 3 |
| [FVA54yAaLC8](https://www.youtube.com/watch?v=FVA54yAaLC8) | 2021-09-04 | Smart Contracts and Beyond | 1815 | 9 |
| [QJltrL1J_rs](https://www.youtube.com/watch?v=QJltrL1J_rs) | 2021-09-06 | More on Smart Contracts and Some Housekeeping | 774 | 3 |
| [3RX3fX0PJYs](https://www.youtube.com/watch?v=3RX3fX0PJYs) | 2021-09-07 | Congratulations Bitcoin | 261 | 3 |
| [vhujKbMpTEA](https://www.youtube.com/watch?v=vhujKbMpTEA) | 2021-09-07 | Alonzo Update Proposal Submitted | 712 | 2 |
| [OVh-eiACtzY](https://www.youtube.com/watch?v=OVh-eiACtzY) | 2021-09-10 | More on Concurrency | 1012 | 6 |
| [f-340dkf7mQ](https://www.youtube.com/watch?v=f-340dkf7mQ) | 2021-09-11 | Remembering September 11th | 334 | 0 |
| [0etFJrRFO7o](https://www.youtube.com/watch?v=0etFJrRFO7o) | 2021-09-19 | Surprise AMA 09/19/2021 | 2323 | 11 |
| [3snIzhjqsk0](https://www.youtube.com/watch?v=3snIzhjqsk0) | 2021-09-22 | Hoskinson Center for Formal Mathematics | 619 | 4 |
| [L5au7JEPMaM](https://www.youtube.com/watch?v=L5au7JEPMaM) | 2021-10-30 | Surprise AMA 10/30/2021 (From Ethiopia) | 2714 | 25 |
| [nnDWc6uP6gs](https://www.youtube.com/watch?v=nnDWc6uP6gs) | 2021-11-13 | Musings and a bit of an AMA (Back from Africa) | 2499 | 12 |
| [AcBuk0zHLfU](https://www.youtube.com/watch?v=AcBuk0zHLfU) | 2021-11-16 | Brief Regulatory Update | 157 | 0 |
| [5Mp3XlYCMTU](https://www.youtube.com/watch?v=5Mp3XlYCMTU) | 2021-11-18 | Wikipedia Photos | 107 | 1 |
| [BkgOMGhXV5w](https://www.youtube.com/watch?v=BkgOMGhXV5w) | 2021-11-18 | Regulatory Update | 115 | 0 |
| [Lf2C4fq4ZY4](https://www.youtube.com/watch?v=Lf2C4fq4ZY4) | 2021-11-18 | Calm | 776 | 4 |
| [saiZefjF4PM](https://www.youtube.com/watch?v=saiZefjF4PM) | 2021-11-20 | Post-Truth Economy | 920 | 6 |
| [NJcVEJ1a6eg](https://www.youtube.com/watch?v=NJcVEJ1a6eg) | 2021-11-21 | Surprise AMA 11/21/2021 | 2039 | 17 |
| [WYQTkf8ndpY](https://www.youtube.com/watch?v=WYQTkf8ndpY) | 2021-11-23 | Liquidity and Etoro | 359 | 8 |
| [IjXkP_DGRgY](https://www.youtube.com/watch?v=IjXkP_DGRgY) | 2021-11-24 | Caravan Moving On: MicroSummits | 1285 | 8 |
| [Y7zcYSQarI0](https://www.youtube.com/watch?v=Y7zcYSQarI0) | 2021-11-27 | DApp certification and Community Curation | 640 | 1 |
| [bCEYizNPptY](https://www.youtube.com/watch?v=bCEYizNPptY) | 2021-11-30 | Some Thoughts on ISPOs | 826 | 6 |
| [7WjQbY1nnsc](https://www.youtube.com/watch?v=7WjQbY1nnsc) | 2021-12-02 | On DApps | 1005 | 9 |
| [b9zqOZg1rZU](https://www.youtube.com/watch?v=b9zqOZg1rZU) | 2021-12-10 | Meditation and Silence | 462 | 0 |
| [bEGCrUe378M](https://www.youtube.com/watch?v=bEGCrUe378M) | 2021-12-10 | RIP Vasil Dabov | 189 | 1 |
| [A5vN3IRyIeU](https://www.youtube.com/watch?v=A5vN3IRyIeU) | 2021-12-18 | I'm Back and Live from Warm Sunny Colorado | 2082 | 13 |
| [UcjYi73kJzI](https://www.youtube.com/watch?v=UcjYi73kJzI) | 2021-12-21 | More Letters and the DoD | 115 | 0 |
| [g94qwKpCvO0](https://www.youtube.com/watch?v=g94qwKpCvO0) | 2021-12-24 | Happy Christmas Eve | 812 | 3 |
| [lR2Ljy1CPTI](https://www.youtube.com/watch?v=lR2Ljy1CPTI) | 2021-12-27 | DApps and Cardano DeFi Alliance | 695 | 3 |
| [nAFZRtrIdHA](https://www.youtube.com/watch?v=nAFZRtrIdHA) | 2021-12-28 | Sun, Water, Being | 147 | 0 |
| [sQIoB5xwsLU](https://www.youtube.com/watch?v=sQIoB5xwsLU) | 2021-12-31 | Little Bit of Everything | 1942 | 5 |
| [Yt4Sg6rs80Q](https://www.youtube.com/watch?v=Yt4Sg6rs80Q) | 2022-01-02 | Whiteboard: DApps and Development | 1728 | 6 |
| [ZQsRyPMfhYw](https://www.youtube.com/watch?v=ZQsRyPMfhYw) | 2022-01-22 | RIP Thich Nhat Hanh | 254 | 0 |
| [HvXBnJLyXEM](https://www.youtube.com/watch?v=HvXBnJLyXEM) | 2022-01-24 | Cardstarter and SundaeSwap | 628 | 5 |
| [3HtyZQtp3qE](https://www.youtube.com/watch?v=3HtyZQtp3qE) | 2022-01-25 | Special Edition: Interview with Drunken Dragon Games and dIP | 1344 | 4 |
| [a2IP9ApZuUU](https://www.youtube.com/watch?v=a2IP9ApZuUU) | 2022-01-26 | America COMPETES (Another Dumpster Fire) | 388 | 1 |
| [Jbuoszz3w0g](https://www.youtube.com/watch?v=Jbuoszz3w0g) | 2022-02-04 | Moxie's Thoughts on Cryptocurrencies and Web3 | 1065 | 4 |
| [o90IOUUhBqg](https://www.youtube.com/watch?v=o90IOUUhBqg) | 2022-02-06 | すべてのビット (a bit of everything) | 852 | 3 |
| [U3r45qHbrbs](https://www.youtube.com/watch?v=U3r45qHbrbs) | 2022-02-21 | Surprise AMA 02/21/2022 | 4358 | 6 |
| [_HeP6ez97XU](https://www.youtube.com/watch?v=_HeP6ez97XU) | 2022-02-23 | Thank you | 571 | 1 |
| [6nrrJ3lTuAI](https://www.youtube.com/watch?v=6nrrJ3lTuAI) | 2022-02-25 | Ukraine | 478 | 3 |
| [41ryyrTAZ5c](https://www.youtube.com/watch?v=41ryyrTAZ5c) | 2022-03-03 | Donations to Ukraine | 337 | 1 |
| [H9wAyW_EcDA](https://www.youtube.com/watch?v=H9wAyW_EcDA) | 2022-03-07 | Some Updates | 985 | 2 |
| [YT0mEetZT9U](https://www.youtube.com/watch?v=YT0mEetZT9U) | 2022-03-11 | Angels and Demons | 475 | 0 |
| [CjIamv7640I](https://www.youtube.com/watch?v=CjIamv7640I) | 2022-03-14 | 03/14/2022 Surprise AMA | 1575 | 3 |
| [lb1dm1SnVoo](https://www.youtube.com/watch?v=lb1dm1SnVoo) | 2022-03-17 | Snowpunkz | 213 | 0 |
| [baBpzk6EwFE](https://www.youtube.com/watch?v=baBpzk6EwFE) | 2022-03-26 | Dubai Surprise AMA: 03/26/2022 | 1366 | 5 |
| [LZ3SdmiTcSs](https://www.youtube.com/watch?v=LZ3SdmiTcSs) | 2022-04-12 | Rollup | 801 | 1 |
| [AejphsMjkPc](https://www.youtube.com/watch?v=AejphsMjkPc) | 2022-04-13 | Surprise AMA 04/13/2022 | 2868 | 10 |
| [sAZCm92hlsA](https://www.youtube.com/watch?v=sAZCm92hlsA) | 2022-05-06 | Back from California (Milken Institute) | 543 | 1 |
| [pNH_PvkVN74](https://www.youtube.com/watch?v=pNH_PvkVN74) | 2022-05-11 | A Few Musings | 507 | 5 |
| [g-ojntIkCVY](https://www.youtube.com/watch?v=g-ojntIkCVY) | 2022-05-19 | Gifts, Obsidian, and Back in the Office | 327 | 1 |
| [gHOO_fP75aM](https://www.youtube.com/watch?v=gHOO_fP75aM) | 2022-05-27 | Update from Washington | 709 | 2 |
| [qJdx3kwURZ4](https://www.youtube.com/watch?v=qJdx3kwURZ4) | 2022-05-31 | More Gifts | 226 | 1 |
| [2M_g4aWpHXU](https://www.youtube.com/watch?v=2M_g4aWpHXU) | 2022-06-07 | Lummis-Gillibrand Responsible Financial Innovation Act | 381 | 1 |
| [qRtKYENe-f8](https://www.youtube.com/watch?v=qRtKYENe-f8) | 2022-06-13 | Post-Consensus, Markets, and Thoughts | 628 | 6 |
| [fxWfdd2MJOc](https://www.youtube.com/watch?v=fxWfdd2MJOc) | 2022-06-20 | Vasil Upgrade - The State of Play | 443 | 5 |
| [MwP-omMwd3A](https://www.youtube.com/watch?v=MwP-omMwd3A) | 2022-06-30 | Let's Talk Roadmap and Governance | 734 | 6 |
| [_uztiQHqZJE](https://www.youtube.com/watch?v=_uztiQHqZJE) | 2022-07-16 | Mongolia Special AMA 07/16/2022 | 2239 | 6 |
| [Na09S56FwuY](https://www.youtube.com/watch?v=Na09S56FwuY) | 2022-08-01 | Some Brief Comments on Vasil | 168 | 0 |
| [5cvf-DHjw70](https://www.youtube.com/watch?v=5cvf-DHjw70) | 2022-08-10 | Free Thought | 669 | 4 |
| [crd8Ti2CaJ0](https://www.youtube.com/watch?v=crd8Ti2CaJ0) | 2022-08-10 | Thresholds and Precedents | 803 | 2 |
| [T5xPARqP2Z8](https://www.youtube.com/watch?v=T5xPARqP2Z8) | 2022-08-14 | DefCon and Crypto 2022 | 316 | 1 |
| [0wNdrbLDJt4](https://www.youtube.com/watch?v=0wNdrbLDJt4) | 2022-08-19 | Vasil Upgrade (Node Version 1.35.3) | 267 | 0 |
| [K85M3c4VfBQ](https://www.youtube.com/watch?v=K85M3c4VfBQ) | 2022-08-19 | Some Additional Thoughts on Vasil (with better internet) | 663 | 1 |
| [fKRlwp6o7BU](https://www.youtube.com/watch?v=fKRlwp6o7BU) | 2022-08-19 | Surprise AMA 08/19/2022 | 3229 | 5 |
| [zvaYKGKhDrk](https://www.youtube.com/watch?v=zvaYKGKhDrk) | 2022-08-26 | Vasil Update 08-26-2022 | 156 | 1 |
| [j9IS8W4V27U](https://www.youtube.com/watch?v=j9IS8W4V27U) | 2022-09-02 | Vasil is Coming September 22nd, 2022 | 311 | 1 |
| [03YCJgvPOA4](https://www.youtube.com/watch?v=03YCJgvPOA4) | 2022-09-06 | Beating a Dead Horse (Choose Ergo) | 245 | 5 |
| [5A38FfvtoZ0](https://www.youtube.com/watch?v=5A38FfvtoZ0) | 2022-09-07 | Medicine | 443 | 2 |
| [TEpC2PN2IGY](https://www.youtube.com/watch?v=TEpC2PN2IGY) | 2022-09-08 | Climate and Energy Implications of Crypto-Assets in the United States | 353 | 0 |
| [lb12PUbRAiI](https://www.youtube.com/watch?v=lb12PUbRAiI) | 2022-09-09 | RIP Queen Elizabeth II | 391 | 0 |
| [l8w8wPkL4kY](https://www.youtube.com/watch?v=l8w8wPkL4kY) | 2022-09-17 | Surprise AMA 09/17/2022 | 2032 | 7 |
| [QgAhcfL_ISk](https://www.youtube.com/watch?v=QgAhcfL_ISk) | 2022-09-18 | Vasil is in the Air | 247 | 1 |
| [skcCg1WaedA](https://www.youtube.com/watch?v=skcCg1WaedA) | 2022-09-26 | Road to a Polyglot Ecosystem for Cardano | 514 | 5 |
| [z9uM2AVGU-g](https://www.youtube.com/watch?v=z9uM2AVGU-g) | 2022-09-27 | Daedalus Turbo | 233 | 5 |
| [CWSUatgdd5U](https://www.youtube.com/watch?v=CWSUatgdd5U) | 2022-10-03 | Bitcoin is Digital Gold. Let's talk about the mine... | 398 | 2 |
| [fhVo-2QUjLM](https://www.youtube.com/watch?v=fhVo-2QUjLM) | 2022-10-03 | Let's Talk Basho | 867 | 4 |
| [mtIcX_xuKYs](https://www.youtube.com/watch?v=mtIcX_xuKYs) | 2022-10-07 | Live from Wyoming | 2449 | 6 |
| [-AWSkz6xaiQ](https://www.youtube.com/watch?v=-AWSkz6xaiQ) | 2022-10-11 | On XRP | 364 | 2 |
| [hqpGRrRjB0g](https://www.youtube.com/watch?v=hqpGRrRjB0g) | 2022-10-13 | Update from Washington | 546 | 3 |
| [oH5AZ5f43Qo](https://www.youtube.com/watch?v=oH5AZ5f43Qo) | 2022-10-25 | Musings on Cryptocurrency Infrastructure | 295 | 2 |
| [QMoDKolBMP8](https://www.youtube.com/watch?v=QMoDKolBMP8) | 2022-11-05 | Birthday Musings | 737 | 1 |
| [G7dmU2CCJoY](https://www.youtube.com/watch?v=G7dmU2CCJoY) | 2022-11-06 | Video to Elon: How to Build Decentralized Twitter Using Doge and Cardano for Profit and Pleasure | 1462 | 5 |
| [KRewC7OajeY](https://www.youtube.com/watch?v=KRewC7OajeY) | 2022-11-09 | FTX and the Integrity of the Cryptocurrency Markets | 478 | 0 |
| [EvVKGVJQJ98](https://www.youtube.com/watch?v=EvVKGVJQJ98) | 2022-11-12 | More on FTX and the Industry | 657 | 4 |
| [AA6_kHwxFpA](https://www.youtube.com/watch?v=AA6_kHwxFpA) | 2022-11-25 | Rugs and Failed Projects | 273 | 1 |
| [IT8hh0swY9k](https://www.youtube.com/watch?v=IT8hh0swY9k) | 2022-12-07 | Snowden, Privacy, and Martyrs | 624 | 1 |
| [yXXMFNPuaRk](https://www.youtube.com/watch?v=yXXMFNPuaRk) | 2022-12-08 | What is RealFi? | 314 | 0 |
| [EW2QDxVlpIY](https://www.youtube.com/watch?v=EW2QDxVlpIY) | 2022-12-10 | Surprise AMA 12/10/2022 | 3037 | 16 |
| [H_dsg9jYqg8](https://www.youtube.com/watch?v=H_dsg9jYqg8) | 2022-12-16 | Comments on XRP | 158 | 0 |
| [JmzDpKEB0NA](https://www.youtube.com/watch?v=JmzDpKEB0NA) | 2022-12-19 | Surprise AMA 12-19-2022 | 3660 | 14 |
| [npjkSacJypM](https://www.youtube.com/watch?v=npjkSacJypM) | 2022-12-24 | Lastpass Hack | 265 | 1 |
| [RKAcgM_q4XQ](https://www.youtube.com/watch?v=RKAcgM_q4XQ) | 2023-01-03 | PFP, Art, and Sharing | 337 | 3 |
| [djhKk-3rYhU](https://www.youtube.com/watch?v=djhKk-3rYhU) | 2023-01-07 | Surprise AMA 01/07/2023 | 1794 | 1 |
| [gg5SoaX0P0Y](https://www.youtube.com/watch?v=gg5SoaX0P0Y) | 2023-01-18 | Thank You | 108 | 0 |
| [DVQuGQIAxoI](https://www.youtube.com/watch?v=DVQuGQIAxoI) | 2023-01-19 | Buying Coindesk | 336 | 1 |
| [4HQPMPkYqCs](https://www.youtube.com/watch?v=4HQPMPkYqCs) | 2023-01-23 | Prevention versus Recovery in Distributed Systems [Whiteboard] | 547 | 0 |
| [RJvy2tqkE4U](https://www.youtube.com/watch?v=RJvy2tqkE4U) | 2023-01-23 | Cardano Stall | 228 | 0 |
| [fKjjR6EcmeM](https://www.youtube.com/watch?v=fKjjR6EcmeM) | 2023-01-26 | The State of Journalism | 332 | 0 |
| [cvROzVEAxAM](https://www.youtube.com/watch?v=cvROzVEAxAM) | 2023-01-28 | Cardano SL versus Cardano CL (whiteboard) | 612 | 3 |
| [J7y2tvpHY5w](https://www.youtube.com/watch?v=J7y2tvpHY5w) | 2023-02-09 | Staking and Regulation | 500 | 5 |
| [36WUIyk0T9g](https://www.youtube.com/watch?v=36WUIyk0T9g) | 2023-02-14 | Contingent Staking | 678 | 3 |
| [jALVU1T7QMA](https://www.youtube.com/watch?v=jALVU1T7QMA) | 2023-02-14 | Kraken SEC Settlement | 985 | 18 |
| [C_a9F0aSUSk](https://www.youtube.com/watch?v=C_a9F0aSUSk) | 2023-02-16 | Contingent Staking (Part 2) | 1199 | 6 |
| [4wzsLeU2u0E](https://www.youtube.com/watch?v=4wzsLeU2u0E) | 2023-02-17 | Cardano for the Masses: Age of Voltaire Edition | 853 | 2 |
| [GNS0uwYcbP8](https://www.youtube.com/watch?v=GNS0uwYcbP8) | 2023-02-17 | CS Conversation Board | 805 | 6 |
| [LIjos6V0r-4](https://www.youtube.com/watch?v=LIjos6V0r-4) | 2023-02-25 | Surprise AMA 02/25/2023 | 2536 | 13 |
| [A2sHSecdkvc](https://www.youtube.com/watch?v=A2sHSecdkvc) | 2023-02-27 | An Open Letter to Me | 806 | 1 |
| [ufJDejF0WLA](https://www.youtube.com/watch?v=ufJDejF0WLA) | 2023-03-06 | Chaz and Gingersnaps Episode 1: Tragically Hip | 1058 | 4 |
| [rmkEcq9yRIM](https://www.youtube.com/watch?v=rmkEcq9yRIM) | 2023-03-08 | Why I Care | 379 | 3 |
| [ZXHxT10CRw8](https://www.youtube.com/watch?v=ZXHxT10CRw8) | 2023-03-16 | Drama and FUD with Governance | 801 | 6 |
| [VdCNCe1bWfs](https://www.youtube.com/watch?v=VdCNCe1bWfs) | 2023-03-20 | Markets and Contagion | 478 | 6 |
| [BC0ACe72dG8](https://www.youtube.com/watch?v=BC0ACe72dG8) | 2023-03-22 | Silent Danger | 316 | 5 |
| [rqjb4NDBuvs](https://www.youtube.com/watch?v=rqjb4NDBuvs) | 2023-03-23 | Ryan's Open Letter | 906 | 16 |
| [aWvcTgP66tU](https://www.youtube.com/watch?v=aWvcTgP66tU) | 2023-03-28 | Cooper and Kirk Choke Point 2.0 | 329 | 2 |
| [uragYmFhNIk](https://www.youtube.com/watch?v=uragYmFhNIk) | 2023-03-29 | The Five Pillars of the 21st Century | 1081 | 0 |
| [pX48ovp-_a0](https://www.youtube.com/watch?v=pX48ovp-_a0) | 2023-04-02 | Surprise AMA 04/02/2023 | 2869 | 6 |
| [mOKo2SM3hvQ](https://www.youtube.com/watch?v=mOKo2SM3hvQ) | 2023-04-07 | The Lovely Crypto Media | 341 | 0 |
| [J8zGjFJ6zLU](https://www.youtube.com/watch?v=J8zGjFJ6zLU) | 2023-04-12 | Okonomiyaki お好み焼き | 902 | 5 |
| [57u3R52c59A](https://www.youtube.com/watch?v=57u3R52c59A) | 2023-04-13 | Surprise AMA 04/13/2023 | 4247 | 4 |
| [AiEFbCBErfU](https://www.youtube.com/watch?v=AiEFbCBErfU) | 2023-04-18 | MBO, Right Clicking, and Growth Hacking | 757 | 13 |
| [0tv4B7eo0WA](https://www.youtube.com/watch?v=0tv4B7eo0WA) | 2023-04-20 | Congratulations to SpaceX for the Remarkable Starship Launch | 366 | 0 |
| [izWtDDROnBI](https://www.youtube.com/watch?v=izWtDDROnBI) | 2023-04-28 | Political | 437 | 2 |
| [PHy81Ci5WZ8](https://www.youtube.com/watch?v=PHy81Ci5WZ8) | 2023-05-09 | Brief Comments on the Private Jet | 237 | 1 |
| [w7fg0FxBVRU](https://www.youtube.com/watch?v=w7fg0FxBVRU) | 2023-05-09 | Node 8.0.0 SPOs Unite! | 102 | 0 |
| [PLOm-dWje-M](https://www.youtube.com/watch?v=PLOm-dWje-M) | 2023-05-18 | Congratulations Professor Wadler | 76 | 2 |
| [KfL2U2hAGWw](https://www.youtube.com/watch?v=KfL2U2hAGWw) | 2023-05-25 | Cardano Update | 844 | 6 |
| [kDMKO4uwO2s](https://www.youtube.com/watch?v=kDMKO4uwO2s) | 2023-05-26 | Hoskinson Health and Wellness Opening | 36 | 0 |
| [_iMYApsyt2U](https://www.youtube.com/watch?v=_iMYApsyt2U) | 2023-05-27 | Surprise AMA 05/27/2023 | 3026 | 12 |
| [z0SFptE-fi4](https://www.youtube.com/watch?v=z0SFptE-fi4) | 2023-06-01 | Twin Pine LoFi Adventure | 39 | 0 |
| [Qv3s14CEvBU](https://www.youtube.com/watch?v=Qv3s14CEvBU) | 2023-06-02 | Conferences, AMAs, Interviews, and Hanging Out | 208 | 0 |
| [-AnksNTWbIc](https://www.youtube.com/watch?v=-AnksNTWbIc) | 2023-06-05 | The Future of Crypto Scams | 291 | 4 |
| [1zBZ-aGqldA](https://www.youtube.com/watch?v=1zBZ-aGqldA) | 2023-06-05 | Why we fight | 506 | 5 |
| [BW4V9EZTxv8](https://www.youtube.com/watch?v=BW4V9EZTxv8) | 2023-06-30 | Good to be Back | 826 | 1 |
| [5_3WDIqRmm4](https://www.youtube.com/watch?v=5_3WDIqRmm4) | 2023-07-20 | Great Momentum and Growing Up | 466 | 4 |
| [OxMzD9-_tg8](https://www.youtube.com/watch?v=OxMzD9-_tg8) | 2023-07-28 | Surprise AMA 07/28/2023 | 2285 | 13 |
| [LGNF62adx4E](https://www.youtube.com/watch?v=LGNF62adx4E) | 2023-07-29 | Intersect, Repos, and Cardano Product Backlog | 1306 | 13 |
| [mp83Pd9m3jU](https://www.youtube.com/watch?v=mp83Pd9m3jU) | 2023-07-29 | Getting to a Minimum Viable Constitution and Beyond | 418 | 6 |
| [EYc7r5s8cco](https://www.youtube.com/watch?v=EYc7r5s8cco) | 2023-07-30 | Basho, Input Endorsers, and the Future of Scalability | 1275 | 3 |
| [HYzTlQlzVy0](https://www.youtube.com/watch?v=HYzTlQlzVy0) | 2023-08-02 | LK-99 and Good Science | 170 | 0 |
| [YVitl_qDG8g](https://www.youtube.com/watch?v=YVitl_qDG8g) | 2023-08-14 | HoskSaid | 94 | 0 |
| [1z5OcdXmeuI](https://www.youtube.com/watch?v=1z5OcdXmeuI) | 2023-08-22 | Rare Evo | 60 | 0 |
| [CqsS9shJh1M](https://www.youtube.com/watch?v=CqsS9shJh1M) | 2023-08-29 | Discovery of Spherules of Likely Extrasolar Composition in the Pacific Ocean | 522 | 0 |
| [2n3ZlObM6Lo](https://www.youtube.com/watch?v=2n3ZlObM6Lo) | 2023-08-30 | HoskSaid.com Questions | 616 | 5 |
| [cDKbOFi5BPQ](https://www.youtube.com/watch?v=cDKbOFi5BPQ) | 2023-08-30 | On NFTs | 101 | 0 |
| [vep6yMM-l3k](https://www.youtube.com/watch?v=vep6yMM-l3k) | 2023-10-05 | On Hydra Scaling | 534 | 0 |
| [dll41K03U_o](https://www.youtube.com/watch?v=dll41K03U_o) | 2023-10-06 | Okonomiyaki | 660 | 5 |
| [Bvedd--CoPw](https://www.youtube.com/watch?v=Bvedd--CoPw) | 2023-10-08 | Surprise AMA October 8th, 2023 | 3544 | 16 |
| [C87xdB-R2xU](https://www.youtube.com/watch?v=C87xdB-R2xU) | 2023-10-11 | The Rings of Power: Cardano's Genesis Keys | 1103 | 17 |
| [d9nFIvM0Fdg](https://www.youtube.com/watch?v=d9nFIvM0Fdg) | 2023-10-15 | Something a Little New | 1214 | 6 |
| [RNzIYhI0YdA](https://www.youtube.com/watch?v=RNzIYhI0YdA) | 2023-10-18 | RIP Roland Griffiths | 203 | 0 |
| [J4qWq5vGbRE](https://www.youtube.com/watch?v=J4qWq5vGbRE) | 2023-11-15 | Thesis & Dysmorphia Interview | 1161 | 4 |
| [660Udcpl5xs](https://www.youtube.com/watch?v=660Udcpl5xs) | 2023-11-16 | Cardano Ballot and CIP 1694 | 217 | 4 |
| [q8NrHs7zC8o](https://www.youtube.com/watch?v=q8NrHs7zC8o) | 2023-11-16 | Ethereum Restructuring | 563 | 0 |
| [tBxk79svC78](https://www.youtube.com/watch?v=tBxk79svC78) | 2023-11-17 | Midnight Special | 1120 | 7 |
| [hCu0qFJLDWo](https://www.youtube.com/watch?v=hCu0qFJLDWo) | 2023-11-22 | The End of an Era | 285 | 2 |
| [2ItsXSY2qfA](https://www.youtube.com/watch?v=2ItsXSY2qfA) | 2023-11-26 | Surprise AMA 11/26/2023 | 2666 | 12 |
| [VeVQEY5l-Hk](https://www.youtube.com/watch?v=VeVQEY5l-Hk) | 2023-11-30 | On Bitcoin, Ethereum, and Cardano | 1068 | 6 |
| [_FEMA9VAjho](https://www.youtube.com/watch?v=_FEMA9VAjho) | 2023-12-13 | Free Speech | 618 | 4 |
| [Tmg6QS0a2Oo](https://www.youtube.com/watch?v=Tmg6QS0a2Oo) | 2023-12-20 | Due Process and the Constitution | 662 | 0 |
| [V2o3Iyzu4_o](https://www.youtube.com/watch?v=V2o3Iyzu4_o) | 2023-12-22 | On the Nature of the Propagandized and Damage to the Mind | 603 | 3 |
| [9qGWa1SIjTk](https://www.youtube.com/watch?v=9qGWa1SIjTk) | 2024-01-03 | Happy Birthday Bitcoin (15 Years) | 510 | 3 |
| [Ocjd1X_UBF8](https://www.youtube.com/watch?v=Ocjd1X_UBF8) | 2024-01-05 | Fasting (day 4 of 7) | 353 | 0 |
| [XThVlSKo0WA](https://www.youtube.com/watch?v=XThVlSKo0WA) | 2024-01-09 | Verified Tweets | 610 | 2 |
| [AwEcqLuT_SA](https://www.youtube.com/watch?v=AwEcqLuT_SA) | 2024-01-16 | Qsig | 784 | 8 |
| [FetkBnt5X_g](https://www.youtube.com/watch?v=FetkBnt5X_g) | 2024-01-20 | Growth, Strategy, and Electric Capital | 892 | 17 |
| [VbhvlEif2Iw](https://www.youtube.com/watch?v=VbhvlEif2Iw) | 2024-02-12 | Legacy is Eating Crypto | 438 | 1 |
| [Vp50Q224QK0](https://www.youtube.com/watch?v=Vp50Q224QK0) | 2024-02-14 | State of Cardano Q4 2023 | 284 | 7 |
| [e_SYSA2oSQI](https://www.youtube.com/watch?v=e_SYSA2oSQI) | 2024-02-19 | Surprise AMA 02/19/2024 | 2978 | 22 |
| [OQesduXEkFw](https://www.youtube.com/watch?v=OQesduXEkFw) | 2024-02-20 | Authenticating Charles Hoskinson | 595 | 1 |
| [NHsGJgtgiKI](https://www.youtube.com/watch?v=NHsGJgtgiKI) | 2024-02-21 | Showcasing the Cardano Ecosystem | 184 | 3 |
| [kWtco6wn67E](https://www.youtube.com/watch?v=kWtco6wn67E) | 2024-02-24 | Gemini and the Future | 665 | 0 |
| [oyg3UFIPhgo](https://www.youtube.com/watch?v=oyg3UFIPhgo) | 2024-03-04 | 9-0 and the Rule of Law | 756 | 9 |
| [IhI1PfZsPuM](https://www.youtube.com/watch?v=IhI1PfZsPuM) | 2024-03-08 | Drama and Growing Up | 477 | 0 |
| [MA3bsY8c8KA](https://www.youtube.com/watch?v=MA3bsY8c8KA) | 2024-03-09 | Infinity Room Help | 119 | 1 |
| [w3pJpnq97to](https://www.youtube.com/watch?v=w3pJpnq97to) | 2024-03-11 | Scale | 1462 | 8 |
| [5MMAeEwSLQg](https://www.youtube.com/watch?v=5MMAeEwSLQg) | 2024-03-13 | Metatransactions | 601 | 7 |
| [GD9s1ljKHsg](https://www.youtube.com/watch?v=GD9s1ljKHsg) | 2024-03-13 | The Insanity of Cults | 841 | 0 |
| [RnshfdRwTSI](https://www.youtube.com/watch?v=RnshfdRwTSI) | 2024-03-15 | Daedalus Turbo | 333 | 1 |
| [1KNDiU_QG0A](https://www.youtube.com/watch?v=1KNDiU_QG0A) | 2024-04-02 | Interesting Thread | 1178 | 23 |
| [NOGFUZvId6Y](https://www.youtube.com/watch?v=NOGFUZvId6Y) | 2024-04-03 | Voting and Identity | 1048 | 4 |
| [MF8HsBp9krE](https://www.youtube.com/watch?v=MF8HsBp9krE) | 2024-04-04 | Crypto Kayfabe | 227 | 0 |
| [Va6nj28YjFQ](https://www.youtube.com/watch?v=Va6nj28YjFQ) | 2024-04-04 | On RFK | 478 | 3 |
| [5UnJlZ5MVT0](https://www.youtube.com/watch?v=5UnJlZ5MVT0) | 2024-04-07 | Hydra | 1197 | 5 |
| [Iu3eiX7lJyA](https://www.youtube.com/watch?v=Iu3eiX7lJyA) | 2024-04-10 | Liquidity and Value | 1852 | 23 |
| [Jvdz7QiBrCg](https://www.youtube.com/watch?v=Jvdz7QiBrCg) | 2024-04-16 | Fake Heroes and Real Ones | 374 | 0 |
| [VLT1NI9UDLE](https://www.youtube.com/watch?v=VLT1NI9UDLE) | 2024-04-16 | The True Cost of Regulation | 398 | 1 |
| [4PKtBhYc_8I](https://www.youtube.com/watch?v=4PKtBhYc_8I) | 2024-04-23 | On Pragma | 565 | 13 |
| [OAhgMhM3VNQ](https://www.youtube.com/watch?v=OAhgMhM3VNQ) | 2024-04-23 | RFLXT and Voyager | 245 | 1 |
| [2YDyCKEvnl8](https://www.youtube.com/watch?v=2YDyCKEvnl8) | 2024-04-30 | Roger Ver | 251 | 0 |
| [Ic6ZZlNmtGQ](https://www.youtube.com/watch?v=Ic6ZZlNmtGQ) | 2024-04-30 | Rogan and Other Podcasts | 308 | 4 |
| [Q8ScmWvu46Y](https://www.youtube.com/watch?v=Q8ScmWvu46Y) | 2024-05-01 | Ouroboros Leios (Sneak Peak) | 714 | 5 |
| [W0ZlDL16yYc](https://www.youtube.com/watch?v=W0ZlDL16yYc) | 2024-05-03 | To Mike | 8 | 0 |
| [2FkymIAW-k0](https://www.youtube.com/watch?v=2FkymIAW-k0) | 2024-05-08 | Biden and Crypto | 355 | 4 |
| [DWjOnPiOBps](https://www.youtube.com/watch?v=DWjOnPiOBps) | 2024-05-11 | Reading is Hard | 624 | 6 |
| [6jwqliqYMEY](https://www.youtube.com/watch?v=6jwqliqYMEY) | 2024-05-17 | Humility | 535 | 3 |
| [21YZsbDj0e8](https://www.youtube.com/watch?v=21YZsbDj0e8) | 2024-05-29 | Run for the ICC | 394 | 11 |
| [MFlf4hf34z0](https://www.youtube.com/watch?v=MFlf4hf34z0) | 2024-06-03 | Fauci and Science | 904 | 3 |
| [AjLQA6plnAk](https://www.youtube.com/watch?v=AjLQA6plnAk) | 2024-06-05 | Wyoming | 363 | 4 |
| [wZehX3nB94E](https://www.youtube.com/watch?v=wZehX3nB94E) | 2024-06-06 | Bankless | 211 | 0 |
| [TddvBoflGDM](https://www.youtube.com/watch?v=TddvBoflGDM) | 2024-06-28 | Welcome ICC | 507 | 9 |
| [xncdaXUpQX4](https://www.youtube.com/watch?v=xncdaXUpQX4) | 2024-07-01 | Roadmaps and Polarization | 674 | 2 |
| [QeUMJfW11zw](https://www.youtube.com/watch?v=QeUMJfW11zw) | 2024-07-03 | THE BREAK DOWN #451 - THE CRYPTO BULL RUN IS OVER. BIDEN STEPPING DOWN? | 2347 | 6 |
| [yvJLrNTCP4Y](https://www.youtube.com/watch?v=yvJLrNTCP4Y) | 2024-07-06 | Surprise AMA 07/06/2024 | 109 | 1 |
| [3Q5y9UUgEBU](https://www.youtube.com/watch?v=3Q5y9UUgEBU) | 2024-07-08 | Node 9.0.0: Chang in a Box | 406 | 8 |
| [ePZqFP-gBY0](https://www.youtube.com/watch?v=ePZqFP-gBY0) | 2024-07-15 | Ai4 at Vegas @Ai4Conferences | 77 | 0 |
| [kJso6W5Y4Ps](https://www.youtube.com/watch?v=kJso6W5Y4Ps) | 2024-07-15 | Congratulations J.D. | 491 | 0 |
| [XDhr5-F2uE8](https://www.youtube.com/watch?v=XDhr5-F2uE8) | 2024-07-18 | THE BREAK DOWN #461 - CRYPTO TALK. TRUMP TO SPEAK TONIGHT!  WHO HAS THE LOUDEST COMMUNITY? | 2586 | 0 |
| [cCakCnisgFs](https://www.youtube.com/watch?v=cCakCnisgFs) | 2024-07-27 | Live Reaction Video: Trump's Bitcoin Speech | 2599 | 10 |
| [ScHab3_lDBw](https://www.youtube.com/watch?v=ScHab3_lDBw) | 2024-08-09 | Back in the office: AMA 08/09/2024 | 2550 | 24 |
| [o5l2BCIk7yI](https://www.youtube.com/watch?v=o5l2BCIk7yI) | 2024-08-15 | THE BREAK DOWN #467 -- IS $CRYING A LEGIT MEME ASSET? MARKET UPDATES -- WILL TRUMP WIN IN NOVEMBER? | 1914 | 5 |
| [7aPfTT8MZbI](https://www.youtube.com/watch?v=7aPfTT8MZbI) | 2024-08-17 | If you can hack it; You can keep it! 1 million dollars! | 144 | 1 |
| [akjxm000HQs](https://www.youtube.com/watch?v=akjxm000HQs) | 2024-08-21 | The Age of Voltaire: August 27th | 336 | 2 |
| [QzjCH9manUE](https://www.youtube.com/watch?v=QzjCH9manUE) | 2024-08-23 | End of the Line and the Next Steps for 2024 | 1074 | 2 |
| [rqvymw3gEeA](https://www.youtube.com/watch?v=rqvymw3gEeA) | 2024-09-01 | One small step for Cardano; One giant leap for the industry | 826 | 6 |
| [4RQXuvkvQZQ](https://www.youtube.com/watch?v=4RQXuvkvQZQ) | 2024-09-02 | Next Steps Post-Chang | 1055 | 31 |
| [57d2_Knd4mI](https://www.youtube.com/watch?v=57d2_Knd4mI) | 2024-09-06 | The Wildfire of Social Media: Burning Tokens | 466 | 9 |
| [kJgk92BFsco](https://www.youtube.com/watch?v=kJgk92BFsco) | 2024-10-05 | Cardano Number 1 | 477 | 8 |
| [2FIi50rJyFc](https://www.youtube.com/watch?v=2FIi50rJyFc) | 2024-10-13 | Cardano Blockchain Tenets | 1480 | 8 |
| [4PshuINmOSM](https://www.youtube.com/watch?v=4PshuINmOSM) | 2024-11-01 | The Profane Unaccountability of Social Media | 809 | 2 |
| [lbWvtcHZ0eQ](https://www.youtube.com/watch?v=lbWvtcHZ0eQ) | 2024-11-02 | 40 Years of Zen | 137 | 2 |
| [rxSNweKDAPg](https://www.youtube.com/watch?v=rxSNweKDAPg) | 2024-11-02 | Surprise AMA 11/02/2024 | 2709 | 34 |
| [sURpM-_PxOg](https://www.youtube.com/watch?v=sURpM-_PxOg) | 2024-11-02 | One Last Thing | 477 | 1 |
| [87BhFqL92SA](https://www.youtube.com/watch?v=87BhFqL92SA) | 2024-11-09 | I'm Back | 1020 | 13 |
| [usJNZarn0-A](https://www.youtube.com/watch?v=usJNZarn0-A) | 2024-11-10 | Happy Birthday Marines | 545 | 4 |
| [9FTu_HOUPEY](https://www.youtube.com/watch?v=9FTu_HOUPEY) | 2024-11-11 | Happy Veterans Day | 118 | 1 |
| [InZKKglh2O4](https://www.youtube.com/watch?v=InZKKglh2O4) | 2024-11-15 | Healthcare is Wyoming and our Research | 917 | 2 |
| [dM_ixXFEl-0](https://www.youtube.com/watch?v=dM_ixXFEl-0) | 2024-11-17 | Project Möbius | 113 | 0 |
| [iXA1oAVLHVo](https://www.youtube.com/watch?v=iXA1oAVLHVo) | 2024-11-17 | Surprise AMA 11/17/2024 | 3116 | 19 |
| [Tmkq93VKRhc](https://www.youtube.com/watch?v=Tmkq93VKRhc) | 2024-11-19 | Free Roger | 147 | 0 |
| [-TokTMmyI78](https://www.youtube.com/watch?v=-TokTMmyI78) | 2024-11-25 | Wyoming Stablecoin | 323 | 2 |
| [C7QzZ36CpP4](https://www.youtube.com/watch?v=C7QzZ36CpP4) | 2024-11-25 | XRP and Wyoming | 192 | 4 |
| [1qh7PlT2tq4](https://www.youtube.com/watch?v=1qh7PlT2tq4) | 2024-11-26 | On Bitcoin | 478 | 3 |
| [JovB2Ledsi0](https://www.youtube.com/watch?v=JovB2Ledsi0) | 2024-11-27 | RWA and Cardano | 643 | 10 |
| [lL3ueyWSQkA](https://www.youtube.com/watch?v=lL3ueyWSQkA) | 2024-12-10 | World Mobile | 695 | 1 |
| [eemgH5ZleQw](https://www.youtube.com/watch?v=eemgH5ZleQw) | 2024-12-12 | On Governance and 2025 | 956 | 25 |
| [Xl5xsxxvH0Q](https://www.youtube.com/watch?v=Xl5xsxxvH0Q) | 2024-12-19 | Closing Things Off | 975 | 22 |
| [4jagYsu7COA](https://www.youtube.com/watch?v=4jagYsu7COA) | 2024-12-22 | Partnerships | 966 | 17 |
| [Siiuev4YEqQ](https://www.youtube.com/watch?v=Siiuev4YEqQ) | 2024-12-27 | Surprise AMA 12/26/2024 | 2901 | 5 |
| [6izh7ubic0w](https://www.youtube.com/watch?v=6izh7ubic0w) | 2025-01-09 | Cargo Cults and the Reality of Crypto | 487 | 2 |
| [2ghZLVzhcRo](https://www.youtube.com/watch?v=2ghZLVzhcRo) | 2025-01-11 | Some Thoughts on Wallets (Part 1) | 716 | 3 |
| [4SzcEguTbX8](https://www.youtube.com/watch?v=4SzcEguTbX8) | 2025-01-21 | Inauguration, WEF, and Concrete | 489 | 1 |
| [xsPmN616tg8](https://www.youtube.com/watch?v=xsPmN616tg8) | 2025-01-22 | Ross is Free | 479 | 4 |
| [27yD55JJFco](https://www.youtube.com/watch?v=27yD55JJFco) | 2025-01-28 | Lace 1.19 | 390 | 6 |
| [6Xt5k7xHrKI](https://www.youtube.com/watch?v=6Xt5k7xHrKI) | 2025-01-29 | SpacePlace #145 Forking in Public | 3798 | 38 |
| [xA3bzPcl6LQ](https://www.youtube.com/watch?v=xA3bzPcl6LQ) | 2025-01-29 | Welcome to the Plomin Era | 451 | 11 |
| [QA5eO2bHEj8](https://www.youtube.com/watch?v=QA5eO2bHEj8) | 2025-01-30 | $Charles | 164 | 3 |
| [Sr_czkpoMRE](https://www.youtube.com/watch?v=Sr_czkpoMRE) | 2025-01-31 | Fun with Lace | 250 | 3 |
| [4x-LEOeEpFM](https://www.youtube.com/watch?v=4x-LEOeEpFM) | 2025-02-02 | The first paper wallet to ever be backed up via an X Post | 183 | 0 |
| [ciOqHA4_WFo](https://www.youtube.com/watch?v=ciOqHA4_WFo) | 2025-02-02 | Surprise AMA 02/02/2025 | 3585 | 34 |
| [61ezJg97iw4](https://www.youtube.com/watch?v=61ezJg97iw4) | 2025-02-04 | Grok and Government | 341 | 2 |
| [FABT-b11EFc](https://www.youtube.com/watch?v=FABT-b11EFc) | 2025-02-04 | The Other Side of Elon Musk | 1013 | 2 |
| [yMotDSKbUVI](https://www.youtube.com/watch?v=yMotDSKbUVI) | 2025-02-04 | PRD and the Lies of Process | 1120 | 10 |
| [F_yMFz44ECE](https://www.youtube.com/watch?v=F_yMFz44ECE) | 2025-02-06 | Budget | 549 | 27 |
| [nhfCt6tRRew](https://www.youtube.com/watch?v=nhfCt6tRRew) | 2025-02-10 | The Social Consequences of Constant Criticism | 880 | 27 |
| [WwXglktbtQc](https://www.youtube.com/watch?v=WwXglktbtQc) | 2025-02-12 | Intersect Structure | 464 | 21 |
| [CbfjfpyH9Do](https://www.youtube.com/watch?v=CbfjfpyH9Do) | 2025-02-13 | Taxes | 104 | 5 |
| [fuER_6ds4zQ](https://www.youtube.com/watch?v=fuER_6ds4zQ) | 2025-02-13 | Congratulations to RFK | 380 | 0 |
| [m_llrJK-WoE](https://www.youtube.com/watch?v=m_llrJK-WoE) | 2025-02-13 | Thinking Tools | 1518 | 8 |
| [H4dqe9G7KJY](https://www.youtube.com/watch?v=H4dqe9G7KJY) | 2025-02-14 | Not Cardano | 295 | 10 |
| [MYRqWy-4OUY](https://www.youtube.com/watch?v=MYRqWy-4OUY) | 2025-02-14 | Open Source Politics | 219 | 2 |
| [gO29in7ted4](https://www.youtube.com/watch?v=gO29in7ted4) | 2025-02-16 | $Libra | 360 | 2 |
| [FBKD_ayUgmM](https://www.youtube.com/watch?v=FBKD_ayUgmM) | 2025-02-18 | Congratulations Cardano | 425 | 4 |
| [TIqAiqhuREs](https://www.youtube.com/watch?v=TIqAiqhuREs) | 2025-02-18 | Project One Page | 341 | 4 |
| [ezy0V5N7QqI](https://www.youtube.com/watch?v=ezy0V5N7QqI) | 2025-02-18 | Milei and Argentina | 407 | 3 |
| [dMFzG0Fb2Is](https://www.youtube.com/watch?v=dMFzG0Fb2Is) | 2025-02-20 | Majorana (Brief Discussion) | 488 | 1 |
| [e9l2Wi5v4-E](https://www.youtube.com/watch?v=e9l2Wi5v4-E) | 2025-02-20 | Treasury Questions | 1172 | 30 |
| [nozlBDEzhZE](https://www.youtube.com/watch?v=nozlBDEzhZE) | 2025-02-20 | Post-Quantum Cardano | 757 | 6 |
| [TtdyK-MlfWY](https://www.youtube.com/watch?v=TtdyK-MlfWY) | 2025-02-21 | Community Notes | 700 | 1 |
| [Bk-KhT_G85I](https://www.youtube.com/watch?v=Bk-KhT_G85I) | 2025-02-22 | Congratulations Fluid Token | 436 | 5 |
| [RkM6AIb-zPc](https://www.youtube.com/watch?v=RkM6AIb-zPc) | 2025-02-22 | Secure Voting in US Elections | 667 | 1 |
| [xgGTW_GK9vM](https://www.youtube.com/watch?v=xgGTW_GK9vM) | 2025-03-03 | True Grit | 372 | 1 |
| [F0H_moKYmgQ](https://www.youtube.com/watch?v=F0H_moKYmgQ) | 2025-03-04 | woolly mouse | 105 | 0 |
| [mkNcA29vYXA](https://www.youtube.com/watch?v=mkNcA29vYXA) | 2025-03-06 | Japan | 759 | 4 |
| [M3IAZxA9fmw](https://www.youtube.com/watch?v=M3IAZxA9fmw) | 2025-03-20 | CDS level 10 | 939 | 9 |
| [qI7izd1Ky28](https://www.youtube.com/watch?v=qI7izd1Ky28) | 2025-04-12 | See you on the other side | 496 | 7 |
| [9xf-RcWQLDI](https://www.youtube.com/watch?v=9xf-RcWQLDI) | 2025-04-23 | Surprise AMA 04/23/2025 | 4991 | 48 |
| [_BGKIwReb0o](https://www.youtube.com/watch?v=_BGKIwReb0o) | 2025-04-25 | Product Development and Commercial Success in Tough Markets | 995 | 32 |
| [zAE6L4Xh9IY](https://www.youtube.com/watch?v=zAE6L4Xh9IY) | 2025-05-02 | Brief Notes on Leios | 421 | 5 |
| [CxzEFJ9UffU](https://www.youtube.com/watch?v=CxzEFJ9UffU) | 2025-05-08 | I'll Finally Talk about that Diet Coke Meeting | 564 | 2 |
| [1h-x6fhOoYE](https://www.youtube.com/watch?v=1h-x6fhOoYE) | 2025-05-17 | Update from Argentina | 826 | 27 |
| [aCLwYXxFi4c](https://www.youtube.com/watch?v=aCLwYXxFi4c) | 2025-05-20 | Resilience and the Other Side | 711 | 4 |
| [rgmMuaX10Lo](https://www.youtube.com/watch?v=rgmMuaX10Lo) | 2025-05-24 | Surprise AMA 05/24/2025 | 3419 | 45 |
| [iVxcuticgeA](https://www.youtube.com/watch?v=iVxcuticgeA) | 2025-06-08 | Surprise AMA 06/08/2025 | 3505 | 27 |
| [-sOI_yaMQV4](https://www.youtube.com/watch?v=-sOI_yaMQV4) | 2025-06-13 | Cardano Decentralized Sovereign Wealth Fund | 498 | 26 |
| [4V4zMigtKs8](https://www.youtube.com/watch?v=4V4zMigtKs8) | 2025-06-15 | Surprise AMA 06/15/2025 | 2938 | 37 |
| [mMERy6CyNso](https://www.youtube.com/watch?v=mMERy6CyNso) | 2025-06-16 | Brief Whiteboard on CSWF | 698 | 25 |
| [aAn2LImz_g4](https://www.youtube.com/watch?v=aAn2LImz_g4) | 2025-07-05 | Hoskinson Health Phase II Opening Speech | 438 | 0 |
| [-j7IF2ElzRE](https://www.youtube.com/watch?v=-j7IF2ElzRE) | 2025-07-07 | Epstein | 378 | 0 |
| [gKKiEq6D28g](https://www.youtube.com/watch?v=gKKiEq6D28g) | 2025-07-21 | Whale | 394 | 11 |
| [jutZTTgjMP4](https://www.youtube.com/watch?v=jutZTTgjMP4) | 2025-08-06 | Hello from Las Vegas | 380 | 16 |
| [q3AND5VcRUM](https://www.youtube.com/watch?v=q3AND5VcRUM) | 2025-08-23 | Surprise AMA 08/22/2025 | 2033 | 33 |
| [Hv9B86LdIjo](https://www.youtube.com/watch?v=Hv9B86LdIjo) | 2025-08-31 | Surprise AMA 8/31/2025 | 4050 | 48 |
| [TRNAS71NlxA](https://www.youtube.com/watch?v=TRNAS71NlxA) | 2025-09-02 | On Alternative Clients and Nodes | 1761 | 27 |
| [bnnpT1cKVSY](https://www.youtube.com/watch?v=bnnpT1cKVSY) | 2025-09-03 | A Return to Fun and Happy Times | 143 | 5 |
| [xqbKf4eyS6A](https://www.youtube.com/watch?v=xqbKf4eyS6A) | 2025-09-03 | McDermott Will & Schulte and BDO to conduct an Investigative Report and Forensic Audit | 519 | 31 |
| [OaHLmgeWDU8](https://www.youtube.com/watch?v=OaHLmgeWDU8) | 2025-09-12 | Charlie Kirk | 431 | 3 |
| [OZ1jcGMb5XI](https://www.youtube.com/watch?v=OZ1jcGMb5XI) | 2025-09-14 | Some Thoughts | 580 | 11 |
| [XyznIjokPWk](https://www.youtube.com/watch?v=XyznIjokPWk) | 2025-10-10 | Update on US Market Structure Bill | 680 | 7 |
| [89_sG1ZQW2E](https://www.youtube.com/watch?v=89_sG1ZQW2E) | 2025-10-13 | Bots Bots Bots, AI Slop, and the Death of the Internet | 1305 | 5 |
| [WOcGTUgtwMk](https://www.youtube.com/watch?v=WOcGTUgtwMk) | 2025-10-13 | Brief Thoughts on Djed | 234 | 10 |
| [HybXioqRr9A](https://www.youtube.com/watch?v=HybXioqRr9A) | 2025-10-15 | Live with Crypto Crow | 3501 | 59 |
| [Y1S9JwIQpnc](https://www.youtube.com/watch?v=Y1S9JwIQpnc) | 2025-10-30 | The Best Days are Ahead of Us | 707 | 4 |
| [IO711KWrDkY](https://www.youtube.com/watch?v=IO711KWrDkY) | 2025-10-31 | X Questions | 1808 | 24 |
| [rCAqGTdlA50](https://www.youtube.com/watch?v=rCAqGTdlA50) | 2025-11-03 | The Crypto Media | 154 | 1 |
| [fAk9lgAsndk](https://www.youtube.com/watch?v=fAk9lgAsndk) | 2025-11-05 | Leios | 512 | 8 |
| [kqSPGUFfLgk](https://www.youtube.com/watch?v=kqSPGUFfLgk) | 2025-11-07 | Midnight Community | 446 | 8 |
| [ssqktIjx-V0](https://www.youtube.com/watch?v=ssqktIjx-V0) | 2025-11-08 | Quantum Computers. Midnight, and DARPA's QBI | 506 | 4 |
| [pXPH4XCwFK8](https://www.youtube.com/watch?v=pXPH4XCwFK8) | 2025-11-10 | Happy 250th Birthday USMC | 99 | 1 |
| [kYAmqrZJkmc](https://www.youtube.com/watch?v=kYAmqrZJkmc) | 2025-11-11 | Surprise AMA 11/11/2025 📱 | 4064 | 73 |
| [kesrRpXsQI4](https://www.youtube.com/watch?v=kesrRpXsQI4) | 2025-11-11 | Surprise AMA 11/11/2025 | 4070 | 71 |
| [z00sFQ3iL2s](https://www.youtube.com/watch?v=z00sFQ3iL2s) | 2025-11-11 | PGP and Me | 323 | 1 |
| [eushS-UtxLM](https://www.youtube.com/watch?v=eushS-UtxLM) | 2025-11-14 | Midnight Network Discord and Ambassador Signup | 116 | 2 |
| [gAZRwBZJ9QA](https://www.youtube.com/watch?v=gAZRwBZJ9QA) | 2025-11-15 | Markets | 602 | 1 |
| [143ZFqSeHE8](https://www.youtube.com/watch?v=143ZFqSeHE8) | 2025-11-21 | Update | 281 | 5 |
| [9qkTekPck1Y](https://www.youtube.com/watch?v=9qkTekPck1Y) | 2025-11-22 | Newfound Unity | 455 | 5 |
| [3ZbmOaWBgvM](https://www.youtube.com/watch?v=3ZbmOaWBgvM) | 2025-11-24 | Preventing Future Issues: Where Good Engineering meets Good Process | 1332 | 8 |
| [LlBY3OktecM](https://www.youtube.com/watch?v=LlBY3OktecM) | 2025-11-24 | Poison Piggy - After Action Report (Thanks Pi) | 1364 | 7 |
| [N0DZiW4ZayY](https://www.youtube.com/watch?v=N0DZiW4ZayY) | 2025-11-24 | Code is Law | 986 | 4 |
| [WfS1nwfWgy4](https://www.youtube.com/watch?v=WfS1nwfWgy4) | 2025-11-25 | Midnight, Unison, FBI, and Tweets :) | 1342 | 26 |
| [xue39jebGyQ](https://www.youtube.com/watch?v=xue39jebGyQ) | 2025-11-27 | Thanksgiving for Unity | 253 | 3 |
| [4yIQrtC-EKQ](https://www.youtube.com/watch?v=4yIQrtC-EKQ) | 2025-11-30 | Genesis Ada | 327 | 16 |
| [9j5e1rDUJUo](https://www.youtube.com/watch?v=9j5e1rDUJUo) | 2025-12-01 | Thoughts on Growth for Cardano in 2026 (Pentad Series) | 1021 | 18 |
| [xaLOpwWS2Ds](https://www.youtube.com/watch?v=xaLOpwWS2Ds) | 2025-12-01 | Hang in there | 365 | 1 |
| [OEIj4fhmjoQ](https://www.youtube.com/watch?v=OEIj4fhmjoQ) | 2025-12-09 | Congratulations Midnight | 245 | 5 |
| [fVDeJPeFMN8](https://www.youtube.com/watch?v=fVDeJPeFMN8) | 2025-12-10 | Midnight Launch AAR | 529 | 17 |
| [BMdpZXnUUEI](https://www.youtube.com/watch?v=BMdpZXnUUEI) | 2025-12-11 | Congratulations Iagon | 286 | 8 |
| [CPbHozLwdSU](https://www.youtube.com/watch?v=CPbHozLwdSU) | 2025-12-11 | Addiction to Bad Faith; the evil of algorithms | 982 | 5 |
| [M6ovJKI_XIE](https://www.youtube.com/watch?v=M6ovJKI_XIE) | 2025-12-11 | Pentad Integration Update: Pyth | 205 | 2 |
| [3RPJcd7WrRw](https://www.youtube.com/watch?v=3RPJcd7WrRw) | 2025-12-15 | Some End of Year Thoughts | 1017 | 11 |
| [VZiqLsch6Vs](https://www.youtube.com/watch?v=VZiqLsch6Vs) | 2025-12-15 | RIP Rob Reiner | 86 | 0 |
| [X10xf09sV7I](https://www.youtube.com/watch?v=X10xf09sV7I) | 2025-12-19 | Rays of Sunshine in 2026 | 801 | 10 |
| [1Cvcob322B4](https://www.youtube.com/watch?v=1Cvcob322B4) | 2026-01-01 | Happy New Year and Farewell | 857 | 5 |
| [cxZCQjkrm8k](https://www.youtube.com/watch?v=cxZCQjkrm8k) | 2026-01-10 | Happy New Year | 360 | 2 |
| [k6mtIrvfvl4](https://www.youtube.com/watch?v=k6mtIrvfvl4) | 2026-01-18 | Happy Sunday | 704 | 4 |
| [jeYsYO6cQPk](https://www.youtube.com/watch?v=jeYsYO6cQPk) | 2026-01-22 | Japan Tour | 255 | 1 |
| [3tiCOCsxRnU](https://www.youtube.com/watch?v=3tiCOCsxRnU) | 2026-01-30 | Circle and Pentad | 166 | 2 |
| [Xcuf-57ue2s](https://www.youtube.com/watch?v=Xcuf-57ue2s) | 2026-01-31 | Punkrocker and Crypto | 295 | 1 |
| [oalkCo0pqas](https://www.youtube.com/watch?v=oalkCo0pqas) | 2026-02-06 | Red Days | 310 | 1 |
| [dOT562w8ItE](https://www.youtube.com/watch?v=dOT562w8ItE) | 2026-02-19 | Back in Colorado | 578 | 1 |
| [_TZnG7kd6S4](https://www.youtube.com/watch?v=_TZnG7kd6S4) | 2026-02-26 | Midnight.city | 298 | 0 |
| [MwgeenxXVgM](https://www.youtube.com/watch?v=MwgeenxXVgM) | 2026-03-02 | H.R. 3633 and the Idiocy of the Masses | 611 | 8 |
| [BFGKyFDHqrc](https://www.youtube.com/watch?v=BFGKyFDHqrc) | 2026-03-06 | Update on Pentad | 811 | 20 |
| [CK6PlBGh3r8](https://www.youtube.com/watch?v=CK6PlBGh3r8) | 2026-03-07 | Stem Cell Freedom Act | 409 | 1 |
| [HyW3UA7iyCE](https://www.youtube.com/watch?v=HyW3UA7iyCE) | 2026-03-10 | Cardano Funding 2026 | 1899 | 52 |
| [vszb29dlCYU](https://www.youtube.com/watch?v=vszb29dlCYU) | 2026-03-11 | Welcome Binance | 153 | 7 |
| [hj1fiYk1Q0w](https://www.youtube.com/watch?v=hj1fiYk1Q0w) | 2026-03-20 | Live from Warm Sunny Colorado | 1035 | 3 |
| [LyD8WdTEK7M](https://www.youtube.com/watch?v=LyD8WdTEK7M) | 2026-03-23 | Midnight Launch Week | 681 | 9 |
| [Yn3x0s_tqZ0](https://www.youtube.com/watch?v=Yn3x0s_tqZ0) | 2026-03-25 | Welcome Monument | 233 | 6 |
| [_xrnw4l58_8](https://www.youtube.com/watch?v=_xrnw4l58_8) | 2026-03-27 | Weekly Rollup | 1809 | 13 |
| [aIIEeyTfC7U](https://www.youtube.com/watch?v=aIIEeyTfC7U) | 2026-03-28 | I wrote a book | 159 | 1 |
| [xlWrMwWxeV0](https://www.youtube.com/watch?v=xlWrMwWxeV0) | 2026-03-30 | Midnight is Live | 190 | 1 |
| [LSntEM5sphU](https://www.youtube.com/watch?v=LSntEM5sphU) | 2026-04-03 | 332 | 1302 | 44 |
| [pbFEexyOwkw](https://www.youtube.com/watch?v=pbFEexyOwkw) | 2026-04-08 | Finding Satoshi | 364 | 0 |
| [1TRwThp7PxU](https://www.youtube.com/watch?v=1TRwThp7PxU) | 2026-04-14 | Midnight | 636 | 5 |
| [dV7enjf2cJY](https://www.youtube.com/watch?v=dV7enjf2cJY) | 2026-04-21 | Kelp DAO Hack | 730 | 12 |
| [-ih0-eMaha8](https://www.youtube.com/watch?v=-ih0-eMaha8) | 2026-04-24 | Uncomfortable Wisdom from Moxie | 1239 | 11 |
| [mJXdbXy8ovY](https://www.youtube.com/watch?v=mJXdbXy8ovY) | 2026-04-24 | Remember Kids, X isn't reality | 806 | 11 |
| [F39YHz0Gsw4](https://www.youtube.com/watch?v=F39YHz0Gsw4) | 2026-04-27 | Red Lines | 534 | 10 |
| [mFiLJasSNmM](https://www.youtube.com/watch?v=mFiLJasSNmM) | 2026-04-27 | The Hundred Flowers of Surveillance Capitalism | 418 | 0 |
| [jf68eX0UGMM](https://www.youtube.com/watch?v=jf68eX0UGMM) | 2026-05-21 | On Science | 356 | 2 |
| [f15Q5BBopyI](https://www.youtube.com/watch?v=f15Q5BBopyI) | 2026-05-22 | Happy Voting | 1171 | 24 |
| [axKHZEiKQ60](https://www.youtube.com/watch?v=axKHZEiKQ60) | 2026-05-27 | Hoskinson Health | 779 | 6 |
| [B5BgaRPbYTY](https://www.youtube.com/watch?v=B5BgaRPbYTY) | 2026-06-02 | Summit Ideas | 296 | 2 |
| [lPOonwAN58Y](https://www.youtube.com/watch?v=lPOonwAN58Y) | 2026-06-02 | TapTools | 658 | 13 |
| [8xtmi6mEnF8](https://www.youtube.com/watch?v=8xtmi6mEnF8) | 2026-06-04 | No I'm not leaving | 687 | 5 |
| [SQNwaGx6Mn8](https://www.youtube.com/watch?v=SQNwaGx6Mn8) | 2026-06-09 | Why Cardano is the only Ecosystem that can run the world | 1525 | 6 |
| [BUyOnk21e3k](https://www.youtube.com/watch?v=BUyOnk21e3k) | 2026-06-12 | Surprise AMA 06/11/2026 | 2291 | 31 |
| [qJtB4DjGgWc](https://www.youtube.com/watch?v=qJtB4DjGgWc) | 2026-06-13 | Discord, Governance, and Community Management | 1514 | 18 |
| [06u1GjxQz_Y](https://www.youtube.com/watch?v=06u1GjxQz_Y) | 2026-06-14 | Discord Part 2 | 1866 | 19 |
| [cjNnqPvGGiw](https://www.youtube.com/watch?v=cjNnqPvGGiw) | 2026-06-15 | Discord, Part 3 | 1268 | 12 |
| [i5B22SGGlFI](https://www.youtube.com/watch?v=i5B22SGGlFI) | 2026-06-16 | More comments on Discord | 1142 | 21 |
| [mmt2ZzK6aNU](https://www.youtube.com/watch?v=mmt2ZzK6aNU) | 2026-06-17 | On with Jason | 2059 | 37 |
| [D6GX4huF2QQ](https://www.youtube.com/watch?v=D6GX4huF2QQ) | 2026-06-20 | AI Slop, IOG X, and the Future of Marketing | 522 | 5 |
| [hEMSuPVTJeM](https://www.youtube.com/watch?v=hEMSuPVTJeM) | 2026-06-22 | Block 45 and Leios | 868 | 8 |
| [-E8Xyg5-1Ok](https://www.youtube.com/watch?v=-E8Xyg5-1Ok) | 2026-06-23 | SecondFi | 323 | 9 |
| [yLGKVoUudBY](https://www.youtube.com/watch?v=yLGKVoUudBY) | 2026-06-23 | Welcome Leios | 233 | 1 |
| [4ITUaRL-g8k](https://www.youtube.com/watch?v=4ITUaRL-g8k) | 2026-06-24 | Update | 226 | 6 |
| [lxkAkFBTDoU](https://www.youtube.com/watch?v=lxkAkFBTDoU) | 2026-06-29 | Update | 823 | 15 |
| [FDz3uev6Q-M](https://www.youtube.com/watch?v=FDz3uev6Q-M) | 2026-07-01 | Welcome Monument and Mayo to Gillette Wyoming | 180 | 0 |
| [e45W6FJfQks](https://www.youtube.com/watch?v=e45W6FJfQks) | 2026-07-07 | doesn't look like anything to me (Ethereum's C Word) | 345 | 2 |
| [DAihWYZkyTQ](https://www.youtube.com/watch?v=DAihWYZkyTQ) | 2026-07-09 | No I'm not leaving | 76 | 0 |
| [THtekUKPUZ8](https://www.youtube.com/watch?v=THtekUKPUZ8) | 2026-07-14 | RealFi | 227 | 3 |
| [cXys2NTeevk](https://www.youtube.com/watch?v=cXys2NTeevk) | 2026-07-15 | repo for zero knowledge recovery | 115 | 1 |
| [YjP2M_VCAxg](https://www.youtube.com/watch?v=YjP2M_VCAxg) | 2026-07-16 | Blockfrost | 434 | 12 |
| [5SneBFbr3Rk](https://www.youtube.com/watch?v=5SneBFbr3Rk) | 2026-07-21 | Brief Update on WanChain | 341 | 7 |
| [bGBbU65EFMM](https://www.youtube.com/watch?v=bGBbU65EFMM) | 2026-07-21 | Getting Bridges back on Track | 1068 | 19 |
| [5ynNw9dfUHQ](https://www.youtube.com/watch?v=5ynNw9dfUHQ) | 2026-07-27 | On Gareth | 456 | 5 |
| [Bt_PsY9PYhY](https://www.youtube.com/watch?v=Bt_PsY9PYhY) | 2026-07-27 | Surprise AMA 07-27-2026 | 2805 | 21 |
| [NjKWb8gvM68](https://www.youtube.com/watch?v=NjKWb8gvM68) | 2026-07-28 | Blockfrost | 396 | 0 |
| [e3z-IPQahVY](https://www.youtube.com/watch?v=e3z-IPQahVY) | 2026-08-03 | Wallets in 2026 | 1175 | 12 |
| [jCbw_QjonMo](https://www.youtube.com/watch?v=jCbw_QjonMo) | 2026-08-11 | Claude is crossing a Rubicon | 301 | 1 |
| [QRmcUr3DBqE](https://www.youtube.com/watch?v=QRmcUr3DBqE) | 2026-08-23 | Welcome to Midnight Sony (S.Blox) | 110 | 0 |
| [AembF0-NPvI](https://www.youtube.com/watch?v=AembF0-NPvI) | 2026-08-31 | Voting Update | 176 | 5 |
| [93q-XSrOlIY](https://www.youtube.com/watch?v=93q-XSrOlIY) | 2026-09-03 | Insanity and the future of judged by our peers | 401 | 0 |
| [dcQxe9ohHOw](https://www.youtube.com/watch?v=dcQxe9ohHOw) | 2026-09-08 | Navier-Stokes | 468 | 2 |
| [VI5OuB6o5BU](https://www.youtube.com/watch?v=VI5OuB6o5BU) | 2026-09-13 | Devs versus Builders | 1354 | 24 |
| [Xt05z3xJnBE](https://www.youtube.com/watch?v=Xt05z3xJnBE) | 2026-09-15 | Clarity Act | 667 | 3 |
| [q5sZIdeC8eM](https://www.youtube.com/watch?v=q5sZIdeC8eM) | 2026-09-18 | Hanging out with Charles 09/18/2026 | 2227 | 48 |
| [Iyrt2fNAWQ4](https://www.youtube.com/watch?v=Iyrt2fNAWQ4) | 2026-10-10 | What comes after the smart contract? Welcome to Nightframes | 1443 | 5 |
| [7dhDpHYklZ4](https://www.youtube.com/watch?v=7dhDpHYklZ4) | 2026-10-29 | RIP Patrick Stewart | 242 | 0 |
| [uJbMwgCkm2o](https://www.youtube.com/watch?v=uJbMwgCkm2o) | 2026-11-06 | Some Birthday Wisdom | 1079 | 2 |
| [h1aLIGigpDw](https://www.youtube.com/watch?v=h1aLIGigpDw) | 2026-11-07 | Surprise AMA November 7th, 2026 | 3604 | 29 |
| [Hk8AAFoPvA4](https://www.youtube.com/watch?v=Hk8AAFoPvA4) | 2026-11-13 | Finishing Cardano | 885 | 25 |
| [sRAqFPeHA08](https://www.youtube.com/watch?v=sRAqFPeHA08) | 2026-11-17 | Welcome to Midnight Monument Bank | 229 | 10 |
| [xBhOfyGTodU](https://www.youtube.com/watch?v=xBhOfyGTodU) | 2026-11-17 | December 15th and Closing Out the Year | 1351 | 18 |
| [f0djbxJgxkQ](https://www.youtube.com/watch?v=f0djbxJgxkQ) | 2026-11-23 | Bull by the horns | 623 | 8 |
| [IU6JSRWv6Ts](https://www.youtube.com/watch?v=IU6JSRWv6Ts) | 2026-11-30 | On Cryptography | 434 | 0 |
| [qu3FN9yHkAM](https://www.youtube.com/watch?v=qu3FN9yHkAM) | 2026-11-30 | Selune and Moonbit | 698 | 0 |
| [DBhv2SV69tk](https://www.youtube.com/watch?v=DBhv2SV69tk) | 2026-12-02 | Silverfire | 268 | 1 |
| [mQTmqlaztho](https://www.youtube.com/watch?v=mQTmqlaztho) | 2026-12-02 | Thank you Blockfrost | 367 | 9 |
| [bxMLaKIzETA](https://www.youtube.com/watch?v=bxMLaKIzETA) | 2026-12-03 | A Post-Quantum Migration Roadmap for Cardano | 171 | 2 |
| [qXiUB42jSjY](https://www.youtube.com/watch?v=qXiUB42jSjY) | 2026-12-03 | Midnight and Cardano's Response to the NSA Announcement | 1859 | 11 |
| [-qkSWvZZTjo](https://www.youtube.com/watch?v=-qkSWvZZTjo) | 2026-12-04 | Cardano Post Quantum | 450 | 0 |
| [m1_8vID0FVM](https://www.youtube.com/watch?v=m1_8vID0FVM) | 2026-12-05 | Closing out the week | 669 | 1 |
| [wxuU2CST0vs](https://www.youtube.com/watch?v=wxuU2CST0vs) | 2026-12-06 | Cardano : Welcome to the Post-Quantum Era | 50 | 0 |
| [fs3tRqnBEgA](https://www.youtube.com/watch?v=fs3tRqnBEgA) | 2026-12-07 | Update on Cardano's PQS Work | 1362 | 10 |
| [xOk06NnAvtA](https://www.youtube.com/watch?v=xOk06NnAvtA) | 2026-12-07 | December 15th for Midnight | 251 | 2 |
| [deleted_2026-12-08](../../../data/hosk-transcripts/deleted/deleted_2026-12-08.json) | 2026-12-08 | Deleted YouTube-origin recording, public archive transcript | 161 | 17 |

</details>

<details><summary>45 missing transcript IDs in the archive catalog</summary>

[D_QLfnucgh0](https://www.youtube.com/watch?v=D_QLfnucgh0) (2018-01-11), [3EIyuF-aT1M](https://www.youtube.com/watch?v=3EIyuF-aT1M) (2018-08-23), [iRIRbsEOp1I](https://www.youtube.com/watch?v=iRIRbsEOp1I) (2019-01-23), [aVUU5EWuBQI](https://www.youtube.com/watch?v=aVUU5EWuBQI) (2019-12-20), [0z1ZQF2JeAc](https://www.youtube.com/watch?v=0z1ZQF2JeAc) (2020-01-17), [WxQm18eeSk0](https://www.youtube.com/watch?v=WxQm18eeSk0) (2020-02-16), [DWsHSurS7zA](https://www.youtube.com/watch?v=DWsHSurS7zA) (2020-03-11), [Kf5ri1RIUU0](https://www.youtube.com/watch?v=Kf5ri1RIUU0) (2020-03-12), [ttFptsL5hN0](https://www.youtube.com/watch?v=ttFptsL5hN0) (2020-03-25), [6vJ4cDxhWl4](https://www.youtube.com/watch?v=6vJ4cDxhWl4) (2020-03-31), [F2j6EkZuguw](https://www.youtube.com/watch?v=F2j6EkZuguw) (2020-04-12), [ILglnEC0iqU](https://www.youtube.com/watch?v=ILglnEC0iqU) (2020-04-21), [dII4hgYfnaM](https://www.youtube.com/watch?v=dII4hgYfnaM) (2020-04-27), [4M4A2uUsatg](https://www.youtube.com/watch?v=4M4A2uUsatg) (2020-05-08), [VCm8sYmrr_Y](https://www.youtube.com/watch?v=VCm8sYmrr_Y) (2020-05-16), [EDyQEUZ0PlY](https://www.youtube.com/watch?v=EDyQEUZ0PlY) (2020-05-16), [zIpM6cQlZbU](https://www.youtube.com/watch?v=zIpM6cQlZbU) (2020-06-03), [6pQzQbVgX7c](https://www.youtube.com/watch?v=6pQzQbVgX7c) (2020-06-05), [UgBt737xZRQ](https://www.youtube.com/watch?v=UgBt737xZRQ) (2020-06-09), [KuyT_m-FABo](https://www.youtube.com/watch?v=KuyT_m-FABo) (2020-06-16), [Wetjp1M--gE](https://www.youtube.com/watch?v=Wetjp1M--gE) (2020-06-18), [gFU_JOuhkhE](https://www.youtube.com/watch?v=gFU_JOuhkhE) (2020-07-05), [W0RKoiThLKU](https://www.youtube.com/watch?v=W0RKoiThLKU) (2020-07-05), [zhFTO1jYjbk](https://www.youtube.com/watch?v=zhFTO1jYjbk) (2020-07-14), [S3CqzP93z7g](https://www.youtube.com/watch?v=S3CqzP93z7g) (2020-07-15), [Ejg1UbJ3-I4](https://www.youtube.com/watch?v=Ejg1UbJ3-I4) (2020-07-25), [QRMC2WRqoPY](https://www.youtube.com/watch?v=QRMC2WRqoPY) (2020-08-04), [S7AxvzrQdbI](https://www.youtube.com/watch?v=S7AxvzrQdbI) (2020-08-13), [OvD_Rm_zrvI](https://www.youtube.com/watch?v=OvD_Rm_zrvI) (2020-08-13), [47DhB1obZNs](https://www.youtube.com/watch?v=47DhB1obZNs) (2020-08-18), [RXQrm18XhQ8](https://www.youtube.com/watch?v=RXQrm18XhQ8) (2020-08-20), [jmxuVU-oXKM](https://www.youtube.com/watch?v=jmxuVU-oXKM) (2020-08-25), [W0ZoYhMQEyQ](https://www.youtube.com/watch?v=W0ZoYhMQEyQ) (2020-09-07), [9cV5pRhMaMI](https://www.youtube.com/watch?v=9cV5pRhMaMI) (2020-09-09), [rVuBCJZqvxU](https://www.youtube.com/watch?v=rVuBCJZqvxU) (2020-09-28), [LrtaEPwb7lc](https://www.youtube.com/watch?v=LrtaEPwb7lc) (2020-10-01), [ASmd21LGIQs](https://www.youtube.com/watch?v=ASmd21LGIQs) (2020-10-02), [hW4q4Hvb6FI](https://www.youtube.com/watch?v=hW4q4Hvb6FI) (2020-10-26), [jWyBjjgdWWU](https://www.youtube.com/watch?v=jWyBjjgdWWU) (2020-10-30), [HyJX9R9WSsE](https://www.youtube.com/watch?v=HyJX9R9WSsE) (2020-11-20), [goAlik05-fY](https://www.youtube.com/watch?v=goAlik05-fY) (2020-11-27), [lj9SlvOIBgU](https://www.youtube.com/watch?v=lj9SlvOIBgU) (2020-12-03), [MEBOps7K-Mk](https://www.youtube.com/watch?v=MEBOps7K-Mk) (2020-12-23), [GtWt68kp1dg](https://www.youtube.com/watch?v=GtWt68kp1dg) (2020-12-31), [e_C90pUrfKs](https://www.youtube.com/watch?v=e_C90pUrfKs) (2021-01-28)

</details>

## NIGHT mint and every first-distribution outpoint

The mint occurred November 25, 2025 at 22:00:10 UTC. Its first spend at 22:30:23 UTC on December 2 carried 24bn NIGHT across 20 token-bearing outputs. The table lists all 20, the original payment address and the first consuming transaction. For archive-tag scope, compare the 10 public stake identifiers in the April trace’s provisional Foundation label list to all 17 corporate-remainder outputs. Each match is a public stake credential. Checking every one of the 131,072 subsets of those 17 raw integer quantities finds zero exact sums of 8.4bn or 3.66bn NIGHT. Quantities here use six decimals, with one STAR the smallest unit. Query BEACN mainnet `tx_info` with `_assets=true` and `_inputs=true` for the source and consuming hashes. [Issuance](https://adastat.net/transactions/ce75b0e1e203c66d5dbce3b37865114163f577a58d3d12b0ae2593f8d3a64eb2) · [First distribution](https://adastat.net/transactions/7a906cde274e3cbdc7e78945b8c0b46bedeb22bba83c40424ebe6d84f546986c) · [Updated token allocations](https://midnight.network/whitepaper)

| Original output | NIGHT | Original payment address | First spend |
|---:|---:|---|---|
| 0 | 4,547,399,400.634954 | `addr1wxgp2xvmvh0lrfdeu2q3jtqp2lprej6hjvgjx2u5lcwqxlqfvty7h` | [5d9cbf249c9580…](https://adastat.net/transactions/5d9cbf249c958006891d5945f7a6d08f0a56ba9b9cd19a24732490f216500ad5) |
| 1 | 6,000,000,000.873988 | `addr1w9m77uujyd6069nfdly22ejtslcdkf8w6z3f4603pzf42tqt6a398` | [03b5d301678204…](https://adastat.net/transactions/03b5d301678204ee48c7f93d3446fd4ad0427da6d1966e8d3df423c720657b0e) |
| 2 | 533,782,364.690000 | `addr1qxmz3l8y50rmqp3smjda5a8c3k3z0uk4xs65zr8v2ws09e72npy58ky0jqcc5s4y0anwfmjjfzezqkljtqddwwtphnts3qtgsm` | [2a9eae2718acd3…](https://adastat.net/transactions/2a9eae2718acd38f6c61ac254dd3ca32754044176bb7bc58545e3e3358f68e9c) |
| 3 | 463,194,414.070000 | `addr1q92c0vnsmkcn7vnc2whfz8u5runz76qs0l987jrs9ndjvqy4u7h70d5ljzmg6qjsa0q9xx2c7yuxmhkh587gkf53davq7zln59` | [077498ac476050…](https://adastat.net/transactions/077498ac476050c6dfec1ee763773f1d9e8e52152854adeaf6e2fcc9db8ed462) |
| 4 | 446,351,799.870000 | `addr1q8uk0hmsgz2xya8hxdc5vx7meg7sh8xjuznhzkj0kvvfc954yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zqakkurt` | [577ba55edaf035…](https://adastat.net/transactions/577ba55edaf035933848b78b78846a742512394669a3c89967a555d28ce9a79c) |
| 5 | 415,764,571.320000 | `addr1qxx5k89drkc3fye66kwepdukdazqjagx6wd9e59xezn89pv4yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zqanwlyj` | [bed1b544898b60…](https://adastat.net/transactions/bed1b544898b60b4e3f27c99ec625b683f2b46cf1e320dcf6d2cbf270108527e) |
| 6 | 501,313,347.430000 | `addr1qynf5py55mftnjuc8kkffyz3jmgf39vhr2lxc57tgh8j8s54yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zq3jydfu` | [c534ff06fa802e…](https://adastat.net/transactions/c534ff06fa802e6bf7a2aafb2c7341b0b32fea9a2b2ed787c99abaa0b4d6225e) |
| 7 | 529,390,466.190000 | `addr1qxc0t6q5httku8a325pqjmynyrqd33xk2l9f4yyvxjv32eu4yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zqx65ct3` | [1289de197bf993…](https://adastat.net/transactions/1289de197bf993590af1b1abfdf7b6a2c441cf17457133ec9878fdcde893e890) |
| 8 | 508,756,038.030000 | `addr1q8vf40lyqgywzlsg0v9hkccf8qaemj3lv592taakwe6l5054yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zqllma3f` | [c77d8a1f3ecc5c…](https://adastat.net/transactions/c77d8a1f3ecc5cf7b9fce5d69b3b7e60b146f6c0f842b977910fad227b997a96) |
| 9 | 531,223,397.920000 | `addr1q9a88d86g8vn73fku89t6knd68twhk8znp4t8gagkjy6r854yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zqvs9njl` | [4aaa24fa436869…](https://adastat.net/transactions/4aaa24fa436869d82517ed776966fd65e5597ad2ef06cf0ddef1ba0bb1872fbc) |
| 10 | 429,100,377.110000 | `addr1qxugps685x40wx09u5tec6qp85ux6wake964hrc5d6eurlu4yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zq35wu7j` | [c643bdc74e63a2…](https://adastat.net/transactions/c643bdc74e63a2ff0f1ce4a704aaecfc700d15b2334ba2e8e7411047bf90f3d6) |
| 11 | 441,123,223.360000 | `addr1qxeuag80cl5rfx5yxrjyhj6nhz599jtcsqsrpe52m3724ty4yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zqzel6t3` | [39215c96e8837f…](https://adastat.net/transactions/39215c96e8837f425221043c36a79e6fb3d1d61ea46b244f6557a13e70d3880d) |
| 12 | 980,032,813.640000 | `addr1qy92vsgra9hpwatnc8x29w4prkrla9s8s9awxhtd75mqu6lledeczpq4dap894u9ne785cxphchzhnuulk03wlxcwhlq608rcf` | [5c3bc72e646ac8…](https://adastat.net/transactions/5c3bc72e646ac8aa80660acf71e00d45c2518053ff5af320afca67feec0dad36) |
| 13 | 889,829,960.870000 | `addr1q9er8vp44ntgk4g84yymdygmztqz5yxp9sqt65as6va44hqssd8lz98gc8frxupvujlayc0jhmzvy2jf77ycjtfec9yszrquhu` | [c820f587123eae…](https://adastat.net/transactions/c820f587123eaed8ebc1e31b53d9018b6e3d9978fa7071bda9f76b75fe4eaf2c) |
| 14 | 988,395,534.150000 | `addr1q9h2wzhswqvx8ul6lvny7ymhgjx978avycuj9p38pt3scxwxmf2xxuef400pk08r9y8sls8p6wr8t2ap90vdmqh7fa6s6hq86p` | [9ddaf5b1d4248e…](https://adastat.net/transactions/9ddaf5b1d4248eb06cbd134e0e667b2279462b1c733e805ea3dd28282b545849) |
| 15 | 801,741,691.350000 | `addr1q8gm43m4x0avkvkxwhn99p74jde3rq03ek7jd9dd57n0gwh687fq5dpdlny4j9asmmyrw3tk2cgakq4uw3x6vj8yzvqqcqee8m` | [f3aaa0dd2daa5e…](https://adastat.net/transactions/f3aaa0dd2daa5e96f1920fea47a236f3e57e1007eb56d970fa51e619e8d130c3) |
| 16 | 1,179,365,294.770000 | `addr1qx5vruvrm9708ge5p74pv22w8eglpflypptm92xfdzepvrnyuzet687wvt9y2vte6xzyyd06tve3h452tk43d2hdgm6qazg88j` | [2cbbdf59a0aa3b…](https://adastat.net/transactions/2cbbdf59a0aa3b0ee122a2c6b9385ba74109565030f6595e5a26758d76e63aa5) |
| 17 | 1,196,131,119.880000 | `addr1qyelpa7an79qr7z9uw506vs56qhgsfr8eq7f5ruguuhfgsvsrrrehtfu7m7ql049e5qnaep75yv0ml527fujmy7xgpcs42cvyc` | [98cca31ce44593…](https://adastat.net/transactions/98cca31ce445936485fd0db664b3e3475932e0db878ac816cdb63aa08aaa74cc) |
| 18 | 1,224,503,585.350000 | `addr1q9n95zkx4w4l77t8szwvnsn6h6ny4khcl30m4xy7f8v49p74qne3dqwqmnejaa55wzwvkamlux2w23xcumda5ne5t2fsadgxjv` | [fe66a44bd8483a…](https://adastat.net/transactions/fe66a44bd8483adbb463592effddad4333614d7aadd5fd01c1798a96d9aa6b15) |
| 19 | 1,392,600,598.491058 | `addr1w9m77uujyd6069nfdly22ejtslcdkf8w6z3f4603pzf42tqt6a398` | [03b5d301678204…](https://adastat.net/transactions/03b5d301678204ee48c7f93d3446fd4ad0427da6d1966e8d3df423c720657b0e) |

Eight first spends in the table (outputs 4–11) pass their entire balances to `addr1qx2jr033c4ywyr8d86nj72azm3tv4tn9ve8rf5kee0d623y4yxlrr32gugxw60489u469hzke2hx2ejwxnfdnj7m54zqgddhlg`. Total **3,803,023,221.230000 NIGHT**.

At the April 14, 2025 DRep forum, a participant projecting the year-end treasury under a liberal-spending scenario put it near 1.4bn ADA. Epoch 604 held **1,668,608,510.843424 ADA**, 268.61m more. The spending assumptions were conditional, and this speaker’s identity remains a LEAD. [Space, 01:10:49](https://x.com/i/spaces/1kvJpyZjOPoxE) · [Epoch 604 treasury](https://koios.beacn.workers.dev/api/v1/totals?epoch_no=eq.604&select=epoch_no,treasury)

## IO engineering outputs and their next spending transactions

Each child transaction consumes the listed project outputs as ordinary inputs. Amounts are integer lovelace. Across all 42 inputs, 83,574,212 ADA was spent, zero unspent. A separate Koios /utxo_info request returned is_spent=true for all 42 outpoints. Rechecked via /tx_info with _inputs, _withdrawals, _metadata true. All amounts in the table are integer lovelace.

|Spending tx|Paid outpoints spent|EC funds consumed (lovelace)|#0 amount (lovelace)|#0 address|#1 paid back to invoice address (lovelace)|
|---|---|---:|---:|---|---:|
|76d76da9af75ace535754bfc4943e3d05b2dcb7c81a84ebe4e162d25b755b186|170dccffdd3701d047299a83ae33af600559d12d7caa12db4b1eb1a65927a4d5#1, 1b5a5fc86eefe55afae921c62de0da1677b5c5d7924b0dc56a47ddc99bc7c26d#1, 3f0ff9d9586764354e1a968a0c81ae97b29315d3f6bfa5c1ce28960a5a5f51df#1, 621a181087a0f573245581f3777602e17bdb7bb70cd9bfcfc33e4635421a379b#1, 9f6955957498395572d14a406a320a34ea15ec6c30fd83b2d0a0f37275c255d0#1, efd0f792cf0dbddcd2752d29b0d4bfd9525b6276bd25a56f0deae074ed9d8189#1|18884353000000|10000000000000|addr1qylhvs6aqlprthdqk7tesf4ae35y9q7x863kd4n00q349khxf8e63qndynpyn0hfumxgynmj0nfq902xj6d9v56xhfzqre4ls4|10189639682283|
|3adde8a80270c05aeed0e3c6419e36b4c939ff3475e090dfc3c116d06087031b|d3ffacb7fc7134e95f56543e94c764be5d6c2f57f3aeedf46c2f9113f0e1d748#1|450667000000|10640200670000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|12601012|
|cbe50c1f7cbe85101e22d897cb034098bb419d107dd35be7991fad6bba017be3|60fa07df1aeefd446f2affd2395f6316b60378f71ed85ffa6f5d764137ad6569#1, 6564acc24d698d3ffd157f8a3ed2eb2b3ce626613b143fd4bfbbbb1d9d2ad08b#1, 6e8cc595739a8d3f387fa60d22bc48314ed04b7a2d9df792c5882a4684faf34c#1, 90af90a74390b1241f89953f202630bb9b9fa2ca9232e0a20c31a2b667777fd3#1, a98d686ae792e60e589d68694ab721c3078f51c23b143711c8583fc771d07ab9#1|9489954000000|9494245010000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|2400169|
|30c657d89c27e915ee3468dbb9f25411429e1925248749d2bf9270babc4e6525|16b2c24e07abbad48e407a5257de4722a99d6b83f2a215a46455e5c0283a9041#1|1248000000000|1248000000000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|5826778|
|70f900a0579e5b66bf3b22d4e3e8cb6ae304c68f799100086da227ad7c5572f7|1bab42f67e8d2b1cd6cd4dd2fd8b00f05731a353cec79033124c216a80bdb3f8#1, 30dfc1db2b6bba350def97fa8d7f95381b85874f54ea970c9ba8c2ddab6fd41d#1, 52f8a352fa679928443ca4aa86d6ea13ad34f753be06519d35c8d3ad3fda8241#1, 611908d07eac7ba5a88733d175737ae941db9e3ecb44df436b0e1027613067aa#1, a28447dc07b01a7505a3c7ef4d0701448f8bdaa715c993bfaa791cfbb61c229b#1|14121420000000|14121423240000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|2403225|
|39f4c49cac39d43d32a6635df089cbbaf0b75f9859fe1e659ac22a8dd13897e3|c05538a93bc366ee7e521e55d3f529a9dddd32d5d475c13b0f25773f88d449c9#1|2447000000000|2447430000000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|4124984|
|fe83bf9ac4206637c4b999d91a23ca5622d18daabfa8c4f5adeec89b61eff40d|316da2a0bc434c5e64ca30e46eccef09c6410b9e47d30eae9310117ea1d42ecb#1|518093000000|518093000000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|4137467|
|af836c1bb6d873a4c36a888b1f6e2a5eec6da1b7a5344ac36c067ca11eb0d3a0|b284d6775c038dd5d6841a75f217fc2c33f0af9bea5868275f271b01143b4938#1|3402734000000|3402735570000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|2409000|
|9b9cbb581e73f2330023140bc1db57079d6ccac84b80a1c7a12bbc575e6d98ab|9aaa3fc4f5d056aea7a18d5194b8b55c6258e986a31576f4d0e808fd7fbdd39e#1|2924867000000|2924870000000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|1829879|
|56409ef8123d930bd0c94f9b1d7ac78bf13a12ee029fbad612fbaa13ebe98cb8|00ad591c1c4a41a40fbe0237aade45c60a7ea56bbf840b5b062626fd94620a82#1, f91a6d6ef52c0f87aac019c9103b9bbbb84774ff054d369190de25df2fd74ac3#1|643809000000|643810000000|addr1q9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26txwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45scr6egv|3061146|
|474e0ab465783c3422fab97768bacfeef0f5a3a4b592d42d2e1fc54c6fc2a18b|1c3574aa85c2b67e537358ef755cd69b0783d485bb78d69868401cf0905da271#1, 60c1aa5d63da0dac0403604baac4e09d1c069e61a5b63b48a4227e852129a1ec#1|4047510000000|4047510000000|addr1q9977tfzaq7u84xud0dj8vkvf6m7wfucpvz6lvdevyf8h6rxwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45s7350ju|2884997|
|5811be723181e8964f3de08bd1c135072eee8adf7a33db9cd4b117e3b427894b|5f0759c52aac6b3097abad28d0f8bb7b2435c277502075734431c8bbcf53de11#1|832000000000|832000000000|addr1q9977tfzaq7u84xud0dj8vkvf6m7wfucpvz6lvdevyf8h6rxwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45s7350ju|2710432|
|49084833aadfde32c5d2ee6c23774e8096609ae73a2f9553e9c0a2e0770dc6c5|edbaad2e7a6cbc4c796ea16dd8d82a7f9b481873410176c29151f9cb88a9c675#1, fa35f7d88be9423a87b5b325b18d4cc89c13d0baef335b62a310323086b0d4f4#1|4502200000000|4502200000000|addr1q9977tfzaq7u84xud0dj8vkvf6m7wfucpvz6lvdevyf8h6rxwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45s7350ju|2534283|
|85eea0759f06ef6e74ae0aed5d4aa430efae13f46b48fb0fd434666dcf417738|0a42ca767ca2ef3667f1f7525ab285c64db7b7d061fc0fbbf366f3177a73452d#1, 47ce66dead45efbbccf5775c1a7d84080b1710626b6c1e546208813af5fd7ef4#1, 9ccf4afeaf9708a5d60c633422260aca76ee0db458853425d85241763f8d02c8#1, b7f66bb1e4aee5dd9725d95fb16c92e7859e41bb96f35402e8effc3ad97c53af#1|6726363000000|6726360000000|addr1q9977tfzaq7u84xud0dj8vkvf6m7wfucpvz6lvdevyf8h6rxwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45s7350ju|5354966|
|bbb03c75cb48b17e17e87699058c89a3df15c20cc3380c60a05a28a26b994384|11ad26739c0faf669cab7e5899da7765724ccb62b49538de00b87523aeb7fc50#1, 16b3ce99d2b1fdc1ae5b6f7f6e67d25b18d5d3492eaf99456261e912f7fb4431#0, 63da1889846fd967c80ec44cbc5c97d06344486dc0f8cbf03e785042600335bb#1|5682142000000|2787454000000|addr1q9977tfzaq7u84xud0dj8vkvf6m7wfucpvz6lvdevyf8h6rxwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45s7350ju|2894687828119|
|a88a6058051790211a2ae52294e544e3210251dd229d3337154574195976c311|4724e77de15d440bbde142fbae995cdb6a2e20b0f6e92bf3b9a212b98627f938#1, 7c5108507c39ad64c211f26f5cbd25152cbac8b5c4cfb87573b3fd0a3723a678#1, 7cd001abdb140893d35dbfd9def32aae1fc4d0300ca3b043233043abcef0fd75#0|3222266000000|3222267000000|addr1q9977tfzaq7u84xud0dj8vkvf6m7wfucpvz6lvdevyf8h6rxwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45s7350ju|1830787|
|1db926803a9ce67a1a97b1b2760195d90b5dc179c9a617c4d6d49def1bee9115|080ecd511d856aea436ca95e5c507d8634ecdb8d3d743b7814cc9639de5bf264#1|1248000000000|1248000000000|addr1q9977tfzaq7u84xud0dj8vkvf6m7wfucpvz6lvdevyf8h6rxwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45s7350ju|1656222|
|a2ded36c52f6a179a6c044e52209ccebad4f4ed74270871dbe38e4ba9b26b317|0bc93c2eada00ad7d32c28efc1f82665a5b5fcd6e52152cd0211b2da503f6e31#1, 960192d01951e7a6f6c83c9df4c038791fded1d4ff93ac4fce8ea25435f70a87#0|3182834000000|3182830000000|addr1q9977tfzaq7u84xud0dj8vkvf6m7wfucpvz6lvdevyf8h6rxwrm7xgz6dpwx29t844gwwqp326wegwvcv2fq74pzj45s7350ju|5480073|

The first consolidation spends 18,884,353 ADA of project funds over six outpoints, 1,303,951.928541 ADA of a seventh outpoint and 1,334.942475 ADA of stake rewards. Output 0 pays 10,000,000 ADA; #1 pays 10,189,639.682283 back to the known invoice address; fee 0.188733 ADA. The seventh input has an ordinary-input path to the old continuity receipts. No original 2024–25 IOI invoice output itself directly occurs among the spending inputs of the 42 project disbursements. The 17 other spenders pay 71,989,428.49 ADA gross to 2 addresses with the same staking credential; they include other inputs and rewards. This is a shared routing fact, not a unique-funds/beneficial-owner attribution.

Example directed path from April 23 2025 IOI MSA receipt to December 15 2025 six-project consolidation; each previous outpoint occurs among next tx ordinary inputs:

4c5f59310050dff45495ed1231cb1ced623f0e84787cd17aea419749b5443aef#0 → c692df3f2b5bcd7fb57ec0e7785b3062c1dc18b092f3fbe3c1ae8021ef4d7cef#1 → 55ea731af2db4a369f46ac4f7a3c89c684ac1b2f9788af7a44a60ce32d7763c5#1 → 1f8c0bd4609bd259be58123678e4f09ec9565a2a0c97cfb8093a1a279c786209#1 → c4c1e97753230920f3d8ad322b205cba9cda606c79a0f9c181c29cc779868717#1 → 6585d82296238ec1119e4e8ca1ccaacedb3335bc568d2d5943203eaae6f4c253#1 → 7ad90d6351924d8c05fb7e3ea6fbc59c6f26e91e8fa29ae517f075e94546860b#1 → 50683528f6328d768393a7a48f5d12a169b80e50d03f205ea9fc6f22a6ca9749#0 → 76d76da9af75ace535754bfc4943e3d05b2dcb7c81a84ebe4e162d25b755b186

The November 20, 2023 cross-check used the receiving credential from the 10m ADA output, `stake1u8nynuagsfkjfsjfhm57dnyzfae8e5szh4rfdxjk2drt53qwhz039`. All 107 ordinary inputs of [the earlier transaction](https://adastat.net/transactions/8d9d406cefb7831cc85933b23baf7179b884907d86f480134771d7e737957b4d) share that credential. Its output 0 paid the exact address identified in the [commissioned investigation, p. 98](https://www.adaredemptiontransparency.com/investigative-report.pdf#page=98). Output indices are the returned `tx_index`, independent of JSON array position. The other 17 spenders paid to two addresses sharing `stake1u9n8palrypdxshr9z4n66588qqc4d8v58xvx9ys02s3f26g2dq8n9`. Both recipient credentials were compared with published trace labels and a limited supplementary exchange-label sample (51 records). Those checks did not identify either recipient. The supplementary sample is not an independent source of ownership evidence. A delegation pool does not authenticate its individual delegators. [Trace module](https://github.com/BEACNLabs/ABCDE/blob/ef36d0c060c28055cc795b642c77e08b077d3593/reports/iogp_voucher_followup.md#direct-funder-context)
