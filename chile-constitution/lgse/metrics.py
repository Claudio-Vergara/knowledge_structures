#!/usr/bin/env python3
"""Measure the pilot: the numbers the full-corpus estimate will be scaled from.

Usage:
    python metrics.py            # reads lgse.txt, lgse-ethica.json, _parts/verdicts.json, _parts/log.json

_parts/log.json (optional) records effort: [{"step": ..., "who": "agent|human", "minutes": n, "tokens": n}].
"""
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent


def main():
    text = (HERE / "lgse.txt").read_text(encoding="utf-8") if (HERE / "lgse.txt").is_file() else ""
    words = len(text.split())
    articles = len(set(re.findall(r"(?m)^\s*Art[íi]culo\s+(\d+[°º]?(?:\s*(?:bis|ter|quáter|quinquies|sexies|septies|octies|nonies|decies))?)", text)))
    data = json.loads((HERE / "lgse-ethica.json").read_text(encoding="utf-8"))
    els = data["elements"]
    lg = [e for e in els if e.get("src") == "lgse"]
    cpr = [e for e in els if e.get("src") == "cpr"]
    links = [p for e in lg for p in (e.get("parent") or []) if p.startswith("CPR:")]
    verdicts = Counter(e.get("verdict", "unjudged") for e in lg)
    weak = sum(1 for e in lg if (e.get("flag") or {}).get("kind") == "weak")
    refs = {e.get("ref") for e in lg if e.get("ref")}

    print(f"source: {words:,} words, {articles} distinct article headings")
    print(f"LGSE elements: {len(lg)}  ({words / max(len(lg), 1):.0f} words per element; {len(refs)} distinct refs)")
    print(f"constitutional links: {len(links)} edges to {len(set(links))} distinct CPR elements; "
          f"{len(cpr)} CPR elements imported with ancestry")
    print("verdicts: " + ", ".join(f"{k} {v}" for k, v in sorted(verdicts.items())))
    print(f"weak reconstructions: {weak}")
    parts = HERE / "_parts"
    draft = {k: v for p in sorted(parts.glob("verdicts_*.json"))
             for k, v in json.loads(p.read_text(encoding="utf-8")).items()}
    print("draft verdicts: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(v["verdict"] for v in draft.values()).items())))
    review = {k: v for p in sorted(parts.glob("review_*.json"))
              for k, v in json.loads(p.read_text(encoding="utf-8")).get("verdicts", {}).items()}
    if review:
        acts = Counter(v.get("action", "keep") for v in review.values())
        print(f"review: {len(review)} entries; " + ", ".join(f"{k} {v}" for k, v in sorted(acts.items())))
        for label, pred in (("non-compatible", lambda d: d != "compatible"), ("compatible", lambda d: d == "compatible")):
            ex = [i for i, v in review.items() if i in draft and pred(draft[i]["verdict"])]
            tot = sum(1 for v in draft.values() if pred(v["verdict"]))
            kept = sum(1 for i in ex if review[i].get("action", "keep") == "keep")
            if ex:
                print(f"  draft {label}: {len(ex)}/{tot} examined, {kept} kept unchanged ({100 * kept / len(ex):.0f}%)")
        print(f"  verdicts added on unjudged elements: {acts.get('add', 0)}")
    log = parts / "log.json"
    if log.is_file():
        steps = json.loads(log.read_text(encoding="utf-8"))
        for who in ("agent", "human"):
            s = [x for x in steps if x.get("who") == who]
            print(f"effort ({who}): {sum(x.get('minutes', 0) for x in s)} min, "
                  f"{sum(x.get('tokens', 0) for x in s):,} tokens over {len(s)} steps")


if __name__ == "__main__":
    main()
