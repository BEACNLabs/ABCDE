"""Rebuild the public ID and relationship indexes from an archived X export."""

import argparse
import csv
import io
import json
import re
from pathlib import Path


COLUMNS = (
    "post_id", "created_at_utc", "reply_to_id", "quoted_post_id",
    "reposted_post_id", "conversation_id", "permalink",
)
RELATIONS = {
    "replied_to": "reply_to_id", "quoted": "quoted_post_id",
    "retweeted": "reposted_post_id",
}


def public_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+", value):
        raise ValueError("Expected a decimal X ID stored as text")
    return value


def project(path, sample):
    rows = {}
    with path.open(encoding="utf-8") as source:
        for line in source:
            original = json.loads(line)
            post_id = public_id(original["id"])
            if post_id in rows:
                raise ValueError(f"Duplicate ID {post_id} in {path.name}")
            timestamp = original["created_at"]
            if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z", timestamp):
                raise ValueError(f"Invalid UTC timestamp for {post_id}")
            permalink = (original["url"] if sample else f"https://x.com/i/web/status/{post_id}")
            allowed_links = {
                f"https://x.com/IOHK_Charles/status/{post_id}",
                f"https://x.com/i/status/{post_id}", f"https://x.com/i/web/status/{post_id}",
            }
            if permalink not in allowed_links:
                raise ValueError(f"Unexpected permalink for {post_id}")
            row = {"post_id": post_id, "created_at_utc": timestamp, "permalink": permalink}
            if original.get("conversation_id"):
                row["conversation_id"] = public_id(original["conversation_id"])
            for edge in original.get("referenced_tweets", []):
                column = RELATIONS[edge["type"]]
                if column in row:
                    raise ValueError(f"Multiple {column} values for {post_id}")
                row[column] = public_id(edge["id"])
            rows[post_id] = row
    return rows


def csv_bytes(rows, columns):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, columns, quoting=csv.QUOTE_ALL, lineterminator="\n")
    writer.writeheader()
    writer.writerows(sorted(rows, key=lambda row: (row["created_at_utc"], row["post_id"])))
    return buffer.getvalue().encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Directory with posts.jsonl and refs.jsonl")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--check", action="store_true", help="Compare without writing")
    args = parser.parse_args()
    posts = project(args.source / "posts.jsonl", sample=True)
    refs = project(args.source / "refs.jsonl", sample=False)
    for post_id, row in refs.items():
        row["in_posts_sample"] = "true" if post_id in posts else "false"
    outputs = {
        "posts.csv": csv_bytes(posts.values(), COLUMNS),
        "references.csv": csv_bytes(refs.values(), (*COLUMNS, "in_posts_sample")),
    }
    for name, content in outputs.items():
        path = args.output / name
        if args.check:
            if path.read_bytes() != content:
                raise SystemExit(f"Mismatch in {name}")
        else:
            with path.open("xb") as target:
                target.write(content)
    print(f"{len(posts)} posts, {len(refs)} references, {len(posts.keys() & refs.keys())} shared IDs")


if __name__ == "__main__":
    main()
