#!/usr/bin/env python3
"""Token usage and list-price cost of a Claude Code session, for the provenance block of a problem.

What it does: reads one or more Claude Code session logs (JSON Lines, one event per line), keeps one usage record
per model response (a response is logged once per content block, with the same id), and prints per model the
number of responses, the tokens (fresh input, cache write, cache read, output) and the cost at API list prices.

The cost is an estimate: it is what the same tokens would cost on the pay-as-you-go API. A session run on a
subscription is not billed that way. Prices are in PRICES below, with the date they were read. Update them when
they change, and say in the provenance block which date you used.

Run:
  python3 tools/session_usage.py <session.jsonl> [<subagent.jsonl> ...] [--from ISO] [--to ISO]

--from / --to keep only the responses whose timestamp is in [from, to), for example
  --from 2026-12-10T09:11:40 --to 2026-12-10T10:39:49
Python standard library only.
"""

import argparse
import json
import sys

# US dollars per million tokens: API list prices as published on 2026-11-03.
# Cache writes cost 1.25 x input (5-minute cache) or 2 x input (1-hour cache).
# A model that is not listed is reported without a cost: add its prices from the provider's pricing page.
PRICES = {
    "claude-fable-5-2": {"input": 8.00, "output": 40.00, "cache_read": 0.20},
    "claude-opus-5-5": {"input": 4.00, "output": 20.00, "cache_read": 0.20},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00, "cache_read": 0.10},
}
PRICES_DATE = "2026-11-03"


def responses(paths):
    """One record per model response: the last usage logged for each response id."""
    seen = {}
    for path in paths:
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                message = event.get("message")
                if not isinstance(message, dict) or not message.get("usage"):
                    continue
                model = message.get("model") or ""
                if not model.startswith("claude"):
                    continue
                usage = message["usage"]
                split = usage.get("cache_creation") or {}
                write_1h = split.get("ephemeral_1h_input_tokens", 0)
                write_5m = split.get("ephemeral_5m_input_tokens", 0)
                if not split:
                    write_5m = usage.get("cache_creation_input_tokens", 0)
                seen[message.get("id") or event.get("uuid")] = {
                    "time": event.get("timestamp") or "",
                    "model": model,
                    "input": usage.get("input_tokens", 0),
                    "write_5m": write_5m,
                    "write_1h": write_1h,
                    "cache_read": usage.get("cache_read_input_tokens", 0),
                    "output": usage.get("output_tokens", 0),
                }
    return list(seen.values())


def cost(model, row):
    price = PRICES.get(model)
    if price is None:
        return None
    per_token = 1e-6
    return per_token * (
        row["input"] * price["input"]
        + row["write_5m"] * price["input"] * 1.25
        + row["write_1h"] * price["input"] * 2.0
        + row["cache_read"] * price["cache_read"]
        + row["output"] * price["output"]
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("logs", nargs="+", help="session log files (.jsonl)")
    parser.add_argument("--from", dest="start", default="", help="keep responses at or after this ISO timestamp")
    parser.add_argument("--to", dest="end", default="", help="keep responses before this ISO timestamp")
    args = parser.parse_args()

    fields = ("input", "write_5m", "write_1h", "cache_read", "output")
    totals = {}
    for record in responses(args.logs):
        if args.start and record["time"] < args.start:
            continue
        if args.end and record["time"] >= args.end:
            continue
        row = totals.setdefault(record["model"], dict.fromkeys(fields + ("responses",), 0))
        row["responses"] += 1
        for field in fields:
            row[field] += record[field]

    if not totals:
        print("no model response in that window")
        return 1

    print("prices: API list prices as of %s, US dollars per million tokens" % PRICES_DATE)
    header = "%-20s %9s %10s %12s %12s %12s %10s %9s"
    print(header % ("model", "responses", "input", "cache write", "cache read", "output", "tokens", "cost"))
    grand_tokens, grand_cost, unknown = 0, 0.0, []
    for model in sorted(totals):
        row = totals[model]
        tokens = sum(row[field] for field in fields)
        dollars = cost(model, row)
        grand_tokens += tokens
        if dollars is None:
            unknown.append(model)
        else:
            grand_cost += dollars
        print(header % (
            model, row["responses"], row["input"], row["write_5m"] + row["write_1h"], row["cache_read"],
            row["output"], tokens, "n/a" if dollars is None else "$%.2f" % dollars))
    print(header % ("total", "", "", "", "", "", grand_tokens, "$%.2f" % grand_cost))
    if unknown:
        print("no price known for: %s (not counted in the cost)" % ", ".join(unknown))
    return 0


if __name__ == "__main__":
    sys.exit(main())
