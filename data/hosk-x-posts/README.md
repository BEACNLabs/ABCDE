# Hoskinson X post and reply index

This December 2026 snapshot indexes 1,588 sampled posts from the public [@IOHK_Charles account](https://x.com/IOHK_Charles). It covers December 21, 2016 at 12:58:35 UTC through December 10, 2026 at 00:22:12 UTC (December 9 in US Central time). The sample represents roughly 5% of an estimated 31,700 account posts. Yearly sample sizes range from 49 to 300. Counts and topic frequencies describe this sample.

| File | Rows | Coverage |
| --- | ---: | --- |
| `posts.csv` | 1,588 | 606 replies, 214 quotes, 309 reposts and 459 posts with none of those relationships. Each row belongs to exactly one of these four categories. |
| `references.csv` | 1,021 | Available public posts referenced by the sample. Two IDs also appear in `posts.csv`, giving 2,607 distinct IDs across both files. Four context posts are both a reply and a quote. |

Each row gives a public post ID, its original UTC publication time, available relationships and a native X permalink. Relationships point outward from the row. For example, join a sampled row’s `reply_to_id` to `post_id` in either CSV to find its parent. Blank fields mean that the archived record supplied no value. Import IDs as **text** in spreadsheet software to preserve every digit.

The archive resolves 552 of 606 immediate reply parents, 188 of 214 quoted posts and all 309 repost targets across the two files. Of 873 sampled posts with a conversation ID, 758 have a corresponding root in the index. Context posts range from December 25, 2016 to December 9, 2026 UTC. A permalink identifies the original post even if its availability later changes. Quoted and reposted statements belong to their original speakers.

## Reproduction

`build_index.py` reads the original X API JSONL snapshot and projects only the published columns. It preserves the sampled posts’ archived links. Reference links use X’s numeric status route. Both CSVs use UTF-8 and sort by publication time, then post ID. The sampled IDs, times, relationships and permalinks were also checked against an independent extraction from the archive’s SQLite post index.

With the matching `posts.jsonl` and `refs.jsonl` in a directory, run the following from this folder to verify both CSVs byte-for-byte.

```sh
python3 build_index.py /path/to/x_posts --check
```

To regenerate the CSVs in an existing empty directory, use `--output /path/to/empty-directory` in place of `--check`.

| Source file | SHA-256 of input bytes |
| --- | --- |
| `posts.jsonl` | `e74da08d9ab799249ec995e6ee48f9e9c65ccfceeeb8b85123eec5756238a41e` |
| `refs.jsonl` | `f92b0da8907585c77b8468d4ca84df1e52e94e8c394693c87185bd3524f2d2ea` |
