#!/usr/bin/env python3
"""Show Claude Code token usage per day for this project (for ai-log/COSTS.md).

Run: python3 scripts/token_usage.py

Reads only the token counters in the local Claude Code logs, not the messages.
Cloud sessions are not in these logs. The price is what the same tokens would
cost on the API; on a subscription it is not an extra bill.
"""
import collections
import datetime
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# USD per 1M tokens: input, 5m cache write, 1h cache write, cache read, output.
# https://platform.claude.com/docs/en/about-claude/pricing (checked 2026-12-17)
PRICES = {
    "claude-opus-5-5": (4, 5, 8, 0.20, 20),
    "claude-haiku-5-5": (0.10, 0.125, 0.20, 0.01, 0.50),
}
HAIKU_LONG = (0.50, 0.625, 1, 0.05, 2.50)  # prompts over 100k tokens


def price(model, row):
    rates = PRICES.get(model)
    if rates is None:
        return None
    if model == "claude-haiku-5-5" and sum(row[:4]) > 100_000:
        rates = HAIKU_LONG
    return sum(n * r for n, r in zip(row, rates)) / 1e6


def load():
    folder = re.sub(r"[^A-Za-z0-9]", "-", ROOT)
    pattern = os.path.join(os.path.expanduser("~"), ".claude", "projects", folder, "**", "*.jsonl")
    seen = {}
    for path in glob.glob(pattern, recursive=True):
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(d, dict) or d.get("type") != "assistant":
                    continue
                m = d.get("message") or {}
                u = m.get("usage")
                if not u:
                    continue
                when = datetime.datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")).astimezone()
                write = u.get("cache_creation_input_tokens") or 0
                hour = (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0
                row = [u.get("input_tokens") or 0, write - hour, hour,
                       u.get("cache_read_input_tokens") or 0, u.get("output_tokens") or 0]
                # One reply spans several log lines and is copied into forked chats: count it once.
                key = m.get("id") or d.get("uuid")
                if key in seen:
                    old = seen[key]
                    when, row = min(when, old[0]), [max(a, b) for a, b in zip(row, old[2])]
                seen[key] = (when, m.get("model"), row)
    return seen.values()


def main():
    days = collections.defaultdict(lambda: [0, 0, 0, 0.0, True])
    for when, model, row in load():
        if not any(row):
            continue
        usd = price(model, row)
        for key in ((str(when.date()), model), ("TOTAL", "")):
            t = days[key]
            t[0] += sum(row[:3])
            t[1] += row[3]
            t[2] += row[4]
            t[3] += usd or 0
            t[4] = t[4] and usd is not None
    if not days:
        print("No local Claude Code logs found for this project.")
        return
    print("date | model | new input | cache read | output | API price")
    for (day, model), (new, read, out, usd, known) in sorted(days.items()):
        print(f"{day} | {model} | {new:,} | {read:,} | {out:,} | ${usd:.2f}{'' if known else ' + unknown model price'}")


if __name__ == "__main__":
    main()
