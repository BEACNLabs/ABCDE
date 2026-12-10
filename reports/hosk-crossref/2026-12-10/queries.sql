-- Claim and spending investigation, 2026-12-09 America/Chicago.
-- This is a log for multiple engines, NOT a script to execute wholesale.
-- Each SQLite query below names its database; the DuckDB query reads the exported CSVs
-- in memory; the PostgreSQL catalog probe did not connect. No service was started.
-- All successful SQL is read-only. Preserve IDs as text. Amounts in the archive
-- CSV are ADA; amounts in Koios rewards and outputs are integer lovelace.
-- Equivalent statements used in independent reviews are retained.

-- hosk.db, SQLite file opened mode=ro&immutable=1
SELECT name,sql FROM sqlite_master WHERE type='table' ORDER BY name;
SELECT CASE WHEN url LIKE '%youtu%' THEN 'youtube' WHEN url LIKE '%/spaces/%' THEN 'space' WHEN url LIKE '%/status/%' THEN 'status' ELSE 'other' END AS source, COUNT(*), MIN(NULLIF(date,'')), MAX(date) FROM videos GROUP BY source;
SELECT COUNT(*), COUNT(DISTINCT video_id) FROM chunks;
SELECT COUNT(*),COUNT(DISTINCT c.video_id) FROM chunks_fts f JOIN chunks c ON c.id=f.rowid WHERE chunks_fts MATCH 'treasury OR budget OR intersect OR emurgo OR "glacier drop" OR midnight OR vendor OR genesis OR voucher OR audit OR reserve OR withdrawal OR million OR billion OR IOG OR IOHK';
SELECT video_id FROM videos ORDER BY video_id;


-- schema_posts | SQLite posts.db opened mode=ro&immutable=1
SELECT type,name,sql FROM sqlite_schema WHERE name NOT LIKE 'sqlite_%' ORDER BY type,name;

-- schema_hosk | SQLite hosk.db opened mode=ro&immutable=1
SELECT type,name,sql FROM sqlite_schema WHERE name NOT LIKE 'sqlite_%' ORDER BY type,name;

-- coverage | SQLite posts.db opened mode=ro&immutable=1
SELECT COUNT(*) AS n,MIN(created_at) AS first_utc,MAX(created_at) AS last_utc,COUNT(reply_to) AS replies,COUNT(quoted_id) AS quotes,COUNT(retweeted_id) AS retweets,SUM(reply_to IS NULL AND quoted_id IS NULL AND retweeted_id IS NULL) AS plain,COUNT(conversation_id) AS with_conversation,SUM(has_entities) AS with_entities,SUM(is_long) AS long_posts,COUNT(DISTINCT id) AS unique_ids,SUM(reply_to IS NOT NULL AND quoted_id IS NOT NULL) AS reply_and_quote,SUM(reply_to IS NOT NULL AND (EXISTS(SELECT 1 FROM refs r WHERE r.id=posts.reply_to) OR EXISTS(SELECT 1 FROM posts p WHERE p.id=posts.reply_to))) AS resolvable_parent,SUM(quoted_id IS NOT NULL AND (EXISTS(SELECT 1 FROM refs r WHERE r.id=posts.quoted_id) OR EXISTS(SELECT 1 FROM posts p WHERE p.id=posts.quoted_id))) AS resolvable_quote,(SELECT COUNT(*) FROM refs) AS refs FROM posts;

-- per_year | SQLite posts.db opened mode=ro&immutable=1
SELECT substr(created_at,1,4) AS year,COUNT(*) AS rows,COUNT(reply_to) AS replies,COUNT(quoted_id) AS quotes,MIN(created_at) AS first,MAX(created_at) AS last FROM posts GROUP BY year ORDER BY year;

-- keyword_claims | SQLite posts.db opened mode=ro&immutable=1
SELECT p.id,p.created_at,p.full_text,p.url,p.urls,p.reply_to,p.quoted_id,p.retweeted_id,p.conversation_id,coalesce(r.text,rp.full_text) AS parent_text,coalesce(q.text,qp.full_text) AS quote_text FROM posts_fts JOIN posts p ON p.rowid=posts_fts.rowid LEFT JOIN refs r ON r.id=p.reply_to LEFT JOIN posts rp ON rp.id=p.reply_to LEFT JOIN refs q ON q.id=p.quoted_id LEFT JOIN posts qp ON qp.id=p.quoted_id WHERE posts_fts MATCH 'treasury OR treasuries OR budget* OR withdraw* OR emurgo OR intersect OR IOG OR IOHK OR "Cardano Foundation" OR foundation OR midnight OR NIGHT OR DUST OR glacier OR airdrop* OR distribution OR fund* OR spend* OR spent OR sponsor* OR allocat* OR rede*m OR redeem* OR redemption OR genesis OR voucher* OR audit* OR reserve* OR investment OR invest* OR million* OR billion* OR paid OR payment* OR contract* OR grant* OR purchas* OR buyback* OR selling OR sell* OR "stable coins" OR stablecoin* OR integrat* OR catalyst OR vendor* OR ballot OR incentive* OR deliver* OR deadline* OR launch* OR roadmap OR prometheum OR "input output" OR "input global" OR bitcoinOS OR USDM OR USDC OR chainlink OR circle OR hyperledger OR pentad OR amend* OR reimburs* OR emolument OR custody OR giveaway OR ETHIOPIA OR peer* OR Leios OR Mithril OR hydra OR peras OR ouroboros OR asics OR lightwallet OR "Cardano 360"' ORDER BY p.created_at;

-- all_posts | SQLite posts.db opened mode=ro&immutable=1
SELECT id,created_at,url,urls,full_text,reply_to,quoted_id,retweeted_id,conversation_id FROM posts ORDER BY created_at,id;

-- context | SQLite posts.db opened mode=ro&immutable=1
SELECT p.id,p.created_at,p.url,p.conversation_id,p.reply_to,p.quoted_id,coalesce(r.username,'') AS replied_username,coalesce(r.text,rp.full_text) AS parent_text,coalesce(q.username,'') AS quoted_username,coalesce(q.text,qp.full_text) AS quoted_text,c.id AS thread_post_id,c.created_at AS thread_created_at,c.full_text AS thread_post_text FROM posts p LEFT JOIN refs r ON r.id=p.reply_to LEFT JOIN posts rp ON rp.id=p.reply_to LEFT JOIN refs q ON q.id=p.quoted_id LEFT JOIN posts qp ON qp.id=p.quoted_id LEFT JOIN posts c ON c.conversation_id=p.conversation_id WHERE p.id IN ('1674446869143928833','1674737034332700672','2005466717762228268','2061858544195182675','2061905502930694253','2038789439003222244','1774153160145109380','1905082566471787000','1903083325784555739','1905078287036019105','1905081408411906523','1905081842341945418','1905084558183186912','1939383952911036453','1969769570908168671','1970017205267190059','2004309566025040256','2036820079942517231','2036866889801216168','1873889708218212707','1873895032501244086','2038634598695846113','2067326148338647341','2069472807399141399','2070612850218078469','2101065153408041089','2104643403652976797','2129983023752049023','2129988787069681924','2129991938166382843','2129994974041366787','2004785457209770092') ORDER BY p.id,c.created_at,c.id;

-- relation_screen | SQLite posts.db opened mode=ro&immutable=1
SELECT p.id,p.created_at,p.full_text,p.url,p.reply_to,p.quoted_id,p.retweeted_id,p.conversation_id,coalesce(r.text,rp.full_text) AS parent_text,coalesce(q.text,qp.full_text) AS quote_text FROM posts p LEFT JOIN refs r ON r.id=p.reply_to LEFT JOIN posts rp ON rp.id=p.reply_to LEFT JOIN refs q ON q.id=p.quoted_id LEFT JOIN posts qp ON qp.id=p.quoted_id WHERE p.reply_to IS NOT NULL OR p.quoted_id IS NOT NULL ORDER BY p.created_at,p.id;

-- E/F/G. Mainnet PostgreSQL db-sync catalog. This table-list query was attempted first.
-- The live database was unavailable and the query did not execute.
SELECT schemaname, tablename FROM pg_catalog.pg_tables WHERE schemaname IN ('public','governance') ORDER BY schemaname, tablename LIMIT 300;

-- E. DuckDB in memory with archive data. Run in a working directory containing the two CSVs
-- Inputs: treasury_withdrawals.csv.gz.part-000 and proposals.csv.gz.part-000 from the September 2026 governance export, decompressed with gzip -dc.
-- For the following read-only SELECT, the joins and sums on the CSV exports run locally.
SELECT p.status, count(*) AS recipient_rows, count(DISTINCT (w.proposal_tx_hash,w.proposal_index)) AS action_count,
       sum(cast(w.amount_ada AS DECIMAL(30,6))) AS ada,
       min(w.withdrawal_time) AS first_submission, max(w.withdrawal_time) AS last_submission
FROM read_csv_auto('treasury_withdrawals.csv') AS w
JOIN read_csv_auto('proposals.csv') AS p ON p.proposal_tx_hash=w.proposal_tx_hash AND p.index=w.proposal_index
GROUP BY p.status ORDER BY p.status;

-- Non-SQL mainnet Koios receipt replay (CSV in comments). POST /api/v1/tx_info with _tx_hashes, _inputs=true, _metadata=true.
-- These are all audited EC-0002-25 payout rows at the two remittance addresses, with origin funding hash for each trace.
-- UTC,tx_hash,contract_id,matched_output_sum_ada,funding_tx
-- 2025-12-09T16:07:25+00:00,1b5a5fc86eefe55afae921c62de0da1677b5c5d7924b0dc56a47ddc99bc7c26d,UTXO-EC-0002-25-01,6179593,f72112685409f6150e12f5dd9ab604fd321940eb39fa8c55d209b7c833959902
-- 2025-12-11T08:04:45+00:00,3f0ff9d9586764354e1a968a0c81ae97b29315d3f6bfa5c1ce28960a5a5f51df,UTXO-EC-0002-25-06,7341000,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2025-12-11T08:09:43+00:00,efd0f792cf0dbddcd2752d29b0d4bfd9525b6276bd25a56f0deae074ed9d8189,UTXO-EC-0002-25-05,1248000,8396401240b5d64858d5cf5e2c6bda2234548988ed44054c7af07b14b6cacba3
-- 2025-12-11T08:11:15+00:00,170dccffdd3701d047299a83ae33af600559d12d7caa12db4b1eb1a65927a4d5,UTXO-EC-0002-25-04,450667,dd9269e5f7a7a6e7bd77cda65bf9c121c73477852470b6caf2b2e7a57a20e6b6
-- 2025-12-11T08:15:33+00:00,621a181087a0f573245581f3777602e17bdb7bb70cd9bfcfc33e4635421a379b,UTXO-EC-0002-25-03,2177893,b39d013cc75f10984902116c47144bdc2668508a7741187c082d17bb5b4676df
-- 2025-12-11T08:20:10+00:00,9f6955957498395572d14a406a320a34ea15ec6c30fd83b2d0a0f37275c255d0,UTXO-EC-0002-25-02,1487200,f28924a93850c949da234ebe70fb1f06212e7aafe9d5a096e9c5874211b17d89
-- 2025-12-17T13:04:10+00:00,d3ffacb7fc7134e95f56543e94c764be5d6c2f57f3aeedf46c2f9113f0e1d748,UTXO-EC-0002-25-04,450667,dd9269e5f7a7a6e7bd77cda65bf9c121c73477852470b6caf2b2e7a57a20e6b6
-- 2026-01-20T10:06:47+00:00,90af90a74390b1241f89953f202630bb9b9fa2ca9232e0a20c31a2b667777fd3,UTXO-EC-0002-25-01,2366000,f72112685409f6150e12f5dd9ab604fd321940eb39fa8c55d209b7c833959902
-- 2026-01-20T10:08:13+00:00,6564acc24d698d3ffd157f8a3ed2eb2b3ce626613b143fd4bfbbbb1d9d2ad08b,UTXO-EC-0002-25-02,289714,f28924a93850c949da234ebe70fb1f06212e7aafe9d5a096e9c5874211b17d89
-- 2026-01-20T10:10:17+00:00,6e8cc595739a8d3f387fa60d22bc48314ed04b7a2d9df792c5882a4684faf34c,UTXO-EC-0002-25-03,772572,b39d013cc75f10984902116c47144bdc2668508a7741187c082d17bb5b4676df
-- 2026-01-20T10:11:30+00:00,a98d686ae792e60e589d68694ab721c3078f51c23b143711c8583fc771d07ab9,UTXO-EC-0002-25-04,2658934,dd9269e5f7a7a6e7bd77cda65bf9c121c73477852470b6caf2b2e7a57a20e6b6
-- 2026-01-20T10:13:44+00:00,60fa07df1aeefd446f2affd2395f6316b60378f71ed85ffa6f5d764137ad6569,UTXO-EC-0002-25-06,3402734,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-02-12T15:10:28+00:00,16b2c24e07abbad48e407a5257de4722a99d6b83f2a215a46455e5c0283a9041,UTXO-EC-0002-25-05,1248000,8396401240b5d64858d5cf5e2c6bda2234548988ed44054c7af07b14b6cacba3
-- 2026-02-20T08:29:53+00:00,611908d07eac7ba5a88733d175737ae941db9e3ecb44df436b0e1027613067aa,UTXO-EC-0002-25-01,4732000,f72112685409f6150e12f5dd9ab604fd321940eb39fa8c55d209b7c833959902
-- 2026-02-20T08:31:38+00:00,30dfc1db2b6bba350def97fa8d7f95381b85874f54ea970c9ba8c2ddab6fd41d,UTXO-EC-0002-25-02,2192170,f28924a93850c949da234ebe70fb1f06212e7aafe9d5a096e9c5874211b17d89
-- 2026-02-20T08:33:45+00:00,a28447dc07b01a7505a3c7ef4d0701448f8bdaa715c993bfaa791cfbb61c229b,UTXO-EC-0002-25-03,2154250,b39d013cc75f10984902116c47144bdc2668508a7741187c082d17bb5b4676df
-- 2026-02-20T08:36:21+00:00,52f8a352fa679928443ca4aa86d6ea13ad34f753be06519d35c8d3ad3fda8241,UTXO-EC-0002-25-04,2118133,dd9269e5f7a7a6e7bd77cda65bf9c121c73477852470b6caf2b2e7a57a20e6b6
-- 2026-02-20T08:39:30+00:00,1bab42f67e8d2b1cd6cd4dd2fd8b00f05731a353cec79033124c216a80bdb3f8,UTXO-EC-0002-25-06,2924867,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-03-19T15:13:06+00:00,c05538a93bc366ee7e521e55d3f529a9dddd32d5d475c13b0f25773f88d449c9,UTXO-EC-0002-25-06,2447000,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-03-30T11:32:46+00:00,316da2a0bc434c5e64ca30e46eccef09c6410b9e47d30eae9310117ea1d42ecb,UTXO-EC-0002-25-01,518093,f72112685409f6150e12f5dd9ab604fd321940eb39fa8c55d209b7c833959902
-- 2026-03-31T15:29:57+00:00,b284d6775c038dd5d6841a75f217fc2c33f0af9bea5868275f271b01143b4938,UTXO-EC-0002-25-06,3402734,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-05-21T04:38:35+00:00,9aaa3fc4f5d056aea7a18d5194b8b55c6258e986a31576f4d0e808fd7fbdd39e,UTXO-EC-0002-25-06,2924867,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-06-04T13:17:34+00:00,00ad591c1c4a41a40fbe0237aade45c60a7ea56bbf840b5b062626fd94620a82,UTXO-EC-0002-25-03,193143,b39d013cc75f10984902116c47144bdc2668508a7741187c082d17bb5b4676df
-- 2026-06-04T13:18:42+00:00,f91a6d6ef52c0f87aac019c9103b9bbbb84774ff054d369190de25df2fd74ac3,UTXO-EC-0002-25-04,450666,dd9269e5f7a7a6e7bd77cda65bf9c121c73477852470b6caf2b2e7a57a20e6b6
-- 2026-06-25T08:40:36+00:00,1c3574aa85c2b67e537358ef755cd69b0783d485bb78d69868401cf0905da271,UTXO-EC-0002-25-06,2924867,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-06-25T08:42:27+00:00,60c1aa5d63da0dac0403604baac4e09d1c069e61a5b63b48a4227e852129a1ec,UTXO-EC-0002-25-03,1122643,b39d013cc75f10984902116c47144bdc2668508a7741187c082d17bb5b4676df
-- 2026-06-30T07:28:22+00:00,5f0759c52aac6b3097abad28d0f8bb7b2435c277502075734431c8bbcf53de11,UTXO-EC-0002-25-05,832000,8396401240b5d64858d5cf5e2c6bda2234548988ed44054c7af07b14b6cacba3
-- 2026-07-15T09:38:03+00:00,fa35f7d88be9423a87b5b325b18d4cc89c13d0baef335b62a310323086b0d4f4,UTXO-EC-0002-25-01,1577333,f72112685409f6150e12f5dd9ab604fd321940eb39fa8c55d209b7c833959902
-- 2026-07-15T09:39:14+00:00,edbaad2e7a6cbc4c796ea16dd8d82a7f9b481873410176c29151f9cb88a9c675,UTXO-EC-0002-25-06,2924867,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-08-10T14:04:15+00:00,9ccf4afeaf9708a5d60c633422260aca76ee0db458853425d85241763f8d02c8,UTXO-EC-0002-25-01,929500,f72112685409f6150e12f5dd9ab604fd321940eb39fa8c55d209b7c833959902
-- 2026-08-10T14:06:09+00:00,b7f66bb1e4aee5dd9725d95fb16c92e7859e41bb96f35402e8effc3ad97c53af,UTXO-EC-0002-25-03,1520000,b39d013cc75f10984902116c47144bdc2668508a7741187c082d17bb5b4676df
-- 2026-08-10T14:07:48+00:00,47ce66dead45efbbccf5775c1a7d84080b1710626b6c1e546208813af5fd7ef4,UTXO-EC-0002-25-04,1351999,dd9269e5f7a7a6e7bd77cda65bf9c121c73477852470b6caf2b2e7a57a20e6b6
-- 2026-08-10T14:10:12+00:00,0a42ca767ca2ef3667f1f7525ab285c64db7b7d061fc0fbbf366f3177a73452d,UTXO-EC-0002-25-06,2924864,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-09-07T15:57:01+00:00,11ad26739c0faf669cab7e5899da7765724ccb62b49538de00b87523aeb7fc50,UTXO-EC-0002-25-01,2366000,f72112685409f6150e12f5dd9ab604fd321940eb39fa8c55d209b7c833959902
-- 2026-09-07T16:03:03+00:00,63da1889846fd967c80ec44cbc5c97d06344486dc0f8cbf03e785042600335bb,UTXO-EC-0002-25-02,869142,f28924a93850c949da234ebe70fb1f06212e7aafe9d5a096e9c5874211b17d89
-- 2026-09-10T16:49:56+00:00,16b3ce99d2b1fdc1ae5b6f7f6e67d25b18d5d3492eaf99456261e912f7fb4431,UTXO-EC-0002-25-06,2447000,77089e5f2e140e0b1305dbc4682de6847f861856698c4b647d43483b50341cf3
-- 2026-09-17T09:36:37+00:00,7cd001abdb140893d35dbfd9def32aae1fc4d0300ca3b043233043abcef0fd75,UTXO-EC-0002-25-02,743600,f28924a93850c949da234ebe70fb1f06212e7aafe9d5a096e9c5874211b17d89
-- 2026-09-17T09:38:24+00:00,7c5108507c39ad64c211f26f5cbd25152cbac8b5c4cfb87573b3fd0a3723a678,UTXO-EC-0002-25-04,1352000,dd9269e5f7a7a6e7bd77cda65bf9c121c73477852470b6caf2b2e7a57a20e6b6
-- 2026-09-17T09:39:54+00:00,4724e77de15d440bbde142fbae995cdb6a2e20b0f6e92bf3b9a212b98627f938,UTXO-EC-0002-25-05,1126666,8396401240b5d64858d5cf5e2c6bda2234548988ed44054c7af07b14b6cacba3
-- 2026-10-12T09:10:29+00:00,080ecd511d856aea436ca95e5c507d8634ecdb8d3d743b7814cc9639de5bf264,UTXO-EC-0002-25-05,1248000,8396401240b5d64858d5cf5e2c6bda2234548988ed44054c7af07b14b6cacba3
-- 2026-10-23T09:05:59+00:00,960192d01951e7a6f6c83c9df4c038791fded1d4ff93ac4fce8ea25435f70a87,UTXO-EC-0002-25-03,929500,b39d013cc75f10984902116c47144bdc2668508a7741187c082d17bb5b4676df
-- 2026-10-23T09:08:24+00:00,0bc93c2eada00ad7d32c28efc1f82665a5b5fcd6e52152cd0211b2da503f6e31,UTXO-EC-0002-25-05,2253334,8396401240b5d64858d5cf5e2c6bda2234548988ed44054c7af07b14b6cacba3

-- No further SQL was used to compute report totals. The read-only mainnet HTTP/GraphQL
-- queries, identifiers, precise fields and amount filters are recorded in coverage.md
-- and the linked output receipt tables in findings.md.
