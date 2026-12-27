#!/usr/bin/env python3
"""Summarize real token usage and cost from Claude Code session events.

Usage: python3 usage_report.py page1.json [page2.json ...]
Each file is one raw list_events response (kinds ["result"]) saved as JSON.
Prints a session summary, the most expensive turns and context growth.
"""
import json, sys

turns = []
for path in sys.argv[1:]:
    raw = json.load(open(path))
    data = raw.get("ccr", raw).get("data", [])
    for ev in data:
        r = (ev.get("result") or {}).get("internal_anthropic_catchall") or {}
        if not r:
            continue
        since = r.get("model_usage_since_last_result") or {}
        cost = sum(m.get("costUSD", 0) for m in since.values())
        out_tok = sum(m.get("outputTokens", 0) for m in since.values())
        cache_read = sum(m.get("cacheReadInputTokens", 0) for m in since.values())
        cache_write = sum(m.get("cacheCreationInputTokens", 0) for m in since.values())
        turns.append({
            "at": ev.get("created_at", "")[:16].replace("T", " "),
            "session": r.get("session_id", "")[:8],
            "cost": cost,
            "total": r.get("total_cost_usd", 0),
            "context": r.get("first_request_input_tokens") or 0,
            "tool_calls": r.get("num_turns", 0),
            "out": out_tok, "cache_read": cache_read, "cache_write": cache_write,
            "secs": round((r.get("duration_ms") or 0) / 1000),
            "origin": (r.get("origin") or {}).get("kind", ""),
            "reply": (r.get("result") or "").replace("\n", " ")[:70],
        })

if not turns:
    sys.exit("No result events found. Save list_events output with kinds [\"result\"].")

turns.sort(key=lambda t: t["at"])
by_session = {}
for t in turns:
    by_session.setdefault(t["session"], []).append(t)

print("## Sessions")
print("| session | turns | cost (USD) | peak context (tokens) | cache read share |")
print("|---|---|---|---|---|")
for s, ts in by_session.items():
    cost = max(t["total"] for t in ts)
    peak = max(t["context"] for t in ts)
    reads = sum(t["cache_read"] for t in ts); writes = sum(t["cache_write"] for t in ts)
    share = reads / (reads + writes) if reads + writes else 0
    print(f"| {s} | {len(ts)} | {cost:.2f} | {peak:,} | {share:.0%} |")

print("\n## Most expensive turns")
print("| when | session | cost | tool calls | output tokens | context | reply starts |")
print("|---|---|---|---|---|---|---|")
for t in sorted(turns, key=lambda t: -t["cost"])[:10]:
    print(f"| {t['at']} | {t['session']} | {t['cost']:.2f} | {t['tool_calls']} | {t['out']:,} | {t['context']:,} | {t['reply']} |")

print("\n## Flags")
for s, ts in by_session.items():
    peak = max(t["context"] for t in ts)
    floor = [t["cost"] for t in ts if t["tool_calls"] <= 1]
    if peak > 300_000:
        print(f"- {s}: context peaked at {peak:,} tokens. Every request re-reads it, so even a one-line reply is expensive. Start a new session per phase and hand off with a short summary.")
    if floor:
        print(f"- {s}: a reply with no tool work costs about ${min(floor):.2f} at this context size.")
    heavy = [t for t in ts if t["tool_calls"] >= 10]
    if heavy:
        print(f"- {s}: {len(heavy)} turns used 10 or more tool calls. Check them for polling, re-reading or work a script could do.")
