#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Head-to-head comparison: wnhhh/iptv-list vs the current dist/liyihua327-cool.m3u.

Same round, same probe() (HTTP 200/206 -> real #EXTM3U -> variant -> first media
segment), same concurrency, so the numbers are directly comparable.

usage:
    python3 scripts/compare_wnhhh.py probe --conc 60      # resumable
    python3 scripts/compare_wnhhh.py report               # per-channel verdicts
    python3 scripts/compare_wnhhh.py apply                # rewrite picked.json + dist

Results are cached in work/h2h.json (one entry per URL); re-running `probe`
skips URLs already measured.
"""

import argparse
import asyncio
import json
import os
import re
import sys
import statistics
import time
from collections import defaultdict
from urllib.parse import urlparse

import aiohttp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_streams as T  # noqa: E402

ROOT = T.ROOT
WORK = T.WORK
FRESH = os.path.join(WORK, "wnhhh-fresh.m3u")
H2H = os.path.join(WORK, "h2h.json")


def parse_wnhhh(path=FRESH):
    """all URL lines per #EXTINF block (wnhhh lists several routes per channel)"""
    blocks, cur = [], None
    for line in open(path, encoding="utf-8", errors="ignore"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            name = line.split(",", 1)[1].strip() if "," in line else ""
            g = re.search(r'group-title="([^"]*)"', line)
            cur = {"name": name, "group": g.group(1) if g else "", "urls": []}
            blocks.append(cur)
        elif line.startswith("#"):
            continue
        elif cur is not None:
            u = line.split("$")[0].strip()   # strip "$LR•IPV4•29『线路21』" annotation
            if u.startswith("http"):
                cur["urls"].append(u)
    for b in blocks:
        if b["urls"]:
            b["canon"], b["disp"], b["cat"], b["sub"] = T.classify(
                b["name"], b["urls"][0], "wnhhh/iptv-list", "iptv.m3u")
        else:
            b.update(canon=None, disp=b["name"], cat="", sub="")
    return blocks


# URLs that are pinned to the issuer's IP / short-lived token: they play in the
# publisher's browser but not on the user's box, and they rot within hours.  We
# measure them for the report but never promote them.
def volatile(url):
    u = url.lower()
    if "client_ip=" in u or "msisdn=" in u:
        return True
    m = re.search(r"expire=(\d{10})", u)
    if m and int(m.group(1)) - time.time() < 7 * 86400:
        return True
    if re.search(r"[?&](sign|token|auth_key|wssecret|txsecret|expires)=", u):
        return True
    return False


def build_items():
    picked = json.load(open(os.path.join(WORK, "picked.json"), encoding="utf-8"))
    items = {}
    for p in picked:
        items[p["url"]] = {"url": p["url"], "origin": "current", "canon": p["canon"],
                           "disp": p["name"], "cat": p["cat"], "sub": p["sub"],
                           "ttl_now": p.get("ttl")}
    # only channels we already publish, plus a handful of missing stations that
    # are worth adding if they test clean (卫视/港澳台缺口)
    WANT_EXTRA = {"nonglin", "nanfang", "sdjy", "kangba", "x_大湾区卫视", "x_星空卫视",
                  "x_tvb星河", "x_hoy78", "x_港台电视32", "x_tvbs亚洲", "x_tvbsasia"}
    have = {p["canon"] for p in picked}
    blocks = parse_wnhhh()
    for b in blocks:
        if not b["canon"] or (b["canon"] not in have and b["canon"] not in WANT_EXTRA):
            continue
        for u in b["urls"]:
            if u in items:
                continue
            items[u] = {"url": u, "origin": "wnhhh", "canon": b["canon"],
                        "disp": b["disp"], "cat": b["cat"], "sub": b["sub"],
                        "volatile": volatile(u)}
    return items


async def run_probe(conc=60, url_list=None, cache=None):
    if url_list:
        us = json.load(open(url_list, encoding="utf-8"))
        items = {u: {"url": u} for u in us}
        cache = cache or os.path.join(WORK, "h2h-round.json")
        return await probe_urls(items, cache, conc)
    items = build_items()
    json.dump(items, open(os.path.join(WORK, "h2h-items.json"), "w",
                          encoding="utf-8"), ensure_ascii=False)
    return await probe_urls(items, H2H, conc)


async def probe_urls(items, cache, conc=60):
    H2H = cache
    done = {}
    if os.path.exists(H2H):
        try:
            done = json.load(open(H2H, encoding="utf-8"))
        except Exception:  # noqa: BLE001
            done = {}
    todo = [u for u in items if u not in done]
    print(f"items={len(items)} cached={len(done)} todo={len(todo)}", flush=True)
    if not todo:
        return
    sem = asyncio.Semaphore(conc)
    lock = asyncio.Lock()
    counter = {"n": 0, "ok": 0}
    t0 = time.time()
    conn = aiohttp.TCPConnector(limit=conc * 2, ttl_dns_cache=600)

    async def one(session, u):
        async with sem:
            r = await T.probe(session, u)
        async with lock:
            done[u] = r
            counter["n"] += 1
            counter["ok"] += 1 if r.get("ok") else 0
            if counter["n"] % 50 == 0:
                T._flush(H2H, done)
                el = time.time() - t0
                rate = counter["n"] / max(el, .01)
                print(f"  {counter['n']}/{len(todo)} ok={counter['ok']} "
                      f"{rate:.1f}/s eta={(len(todo)-counter['n'])/max(rate,.01):.0f}s",
                      flush=True)

    async with aiohttp.ClientSession(connector=conn, trust_env=True) as s:
        tasks = [asyncio.create_task(one(s, u)) for u in todo]
        for i in range(0, len(tasks), 150):
            await asyncio.gather(*tasks[i:i + 150])
    T._flush(H2H, done)
    print(f"probe done {len(done)} urls ok={sum(1 for v in done.values() if v.get('ok'))} "
          f"in {time.time()-t0:.0f}s", flush=True)


def analyse():
    items = json.load(open(os.path.join(WORK, "h2h-items.json"), encoding="utf-8"))
    res = json.load(open(H2H, encoding="utf-8"))
    by_canon = defaultdict(lambda: {"current": [], "wnhhh": []})
    for u, it in items.items():
        r = res.get(u)
        if r is None:
            continue
        row = dict(it, **{k: r.get(k) for k in ("ok", "ttfb_ms", "ttl_ms", "err",
                                                "kind", "code", "skipped")})
        by_canon[it["canon"]][it["origin"]].append(row)
    return by_canon


def latency(row):
    return row.get("ttl_ms") or row.get("ttfb_ms") or 99999


def decide(by_canon, margin=0.75, min_gain=80):
    """per canon: keep 2 lines; a wnhhh line may displace a current line only if
    it measured OK and is clear-cut faster, or the current line is not OK."""
    verdicts = {}
    for canon, groups in by_canon.items():
        cur = [r for r in groups["current"]]
        wh = [r for r in groups["wnhhh"] if r.get("ok") and not r.get("volatile")]
        cur_ok = sorted([r for r in cur if r.get("ok")], key=latency)
        cur_bad = [r for r in cur if not r.get("ok")]
        best_cur = latency(cur_ok[0]) if cur_ok else None
        chosen, action, notes = [], "keep", []
        # start from current working lines, best first
        pool = list(cur_ok)
        for r in sorted(wh, key=latency):
            pool.append(r)
        pool.sort(key=latency)
        # displacement rule
        for r in pool:
            if len(chosen) >= 2:
                break
            if r in cur_ok:
                chosen.append(r)
                continue
            # wnhhh candidate: accept if it beats the current primary clearly or
            # the current set is short of two working lines
            if not cur_ok:
                chosen.append(r)
                continue
            if best_cur is None:
                continue
            if latency(r) <= best_cur * margin and best_cur - latency(r) >= min_gain:
                chosen.append(r)
            elif any(not c.get("ok") for c in cur) and len(chosen) < 2 and latency(r) < latency(chosen[-1]) * 1.2:
                chosen.append(r)
        urls_before = [r["url"] for r in cur_ok]
        urls_after = [r["url"] for r in chosen]
        dropped = [u for u in urls_before if u not in urls_after]
        added = [u for u in urls_after if u not in urls_before]
        if dropped or added:
            action = "switch"
        verdicts[canon] = {"cur": cur, "wh": groups["wnhhh"], "chosen": chosen,
                           "action": action, "dropped": dropped, "added": added,
                           "best_cur": best_cur,
                           "best_wh": latency(sorted(groups["wnhhh"],
                                                     key=latency)[0]) if groups["wnhhh"] else None}
    return verdicts


def stats3(urls, rounds):
    """aggregate every raw variant of the same cleaned URL, per probe round"""
    agg = {}
    for u in urls:
        agg.setdefault(norm(u), set()).add(u)
    st = {}
    for key, raws in agg.items():
        oks, lats = [], []
        for R in rounds:
            hit = [R[u] for u in raws if u in R]
            if not hit:
                continue
            oks.append(any(r.get("ok") for r in hit))
            ok = [latency(r) for r in hit if r.get("ok")]
            if ok:
                lats.append(min(ok))
        st[key] = {"n": len(oks), "ok": sum(oks),
                   "med": statistics.median(lats) if lats else None}
    return st


def norm(u):
    """strip trailing #alt / ;alt duplicates that upstream concatenated"""
    u = u.split("#")[0]
    return re.split(r";(?=https?://)", u)[0].strip()


def stream_key(u):
    p = urlparse(u)
    return (p.hostname or "").lower(), p.path


def plan(rounds=None, ratio=0.75, min_gain=150):
    """per canon: what to publish now.  Current lines hold their place unless a
    wnhhh line is verified 3/3 and clearly faster, or the current one is dead and
    the wnhhh line can take its slot.  A dead current line with no replacement is
    left in place (other jobs own that cleanup)."""
    rounds = rounds or [json.load(open(f)) for f in
                        (os.path.join(WORK, "h2h.json"), os.path.join(WORK, "h2h-r2.json"),
                         os.path.join(WORK, "h2h-r3.json"))]
    v = analyse()
    allu = [r["url"] for g in v.values() for r in g["current"] + g["wnhhh"]]
    st = stats3(allu, rounds)
    out = {}
    for canon, g in v.items():
        alive, dead = [], []
        for r in g["current"]:
            s = st[norm(r["url"])]
            (alive if (s["med"] and s["ok"] >= 2) else dead).append(r)
        alive.sort(key=lambda r: st[norm(r["url"])]["med"])
        sel = [(st[norm(r["url"])]["med"], norm(r["url"]), r) for r in alive[:2]]
        wh = []
        for r in g["wnhhh"]:
            s = st[norm(r["url"])]
            if r.get("volatile") or not s["med"] or s["ok"] < 3:
                continue
            wh.append((s["med"], norm(r["url"]), r))
        wh.sort(key=lambda x: (x[0], x[1]))
        added, dropped = [], []
        for med, u, r in wh:
            if any(stream_key(u) == stream_key(x[1]) for x in sel):
                continue
            if len(sel) < 2:
                sel.append((med, u, r)); added.append(u)
                continue
            worst = max(sel, key=lambda x: x[0])
            if med <= worst[0] * ratio and worst[0] - med >= min_gain:
                sel.remove(worst); dropped.append(worst[1])
                sel.append((med, u, r)); added.append(u)
                sel.sort(key=lambda x: (x[0], x[1]))
        if not sel:
            sel = [(r.get("ttl_ms") or 99999, norm(r["url"]), r) for r in g["current"]]
        sel.sort(key=lambda x: (x[0], x[1]))
        # keep dead-but-unreplaced current lines so an untouched count is preserved
        if len(sel) < min(2, len(g["current"])):
            for r in dead:
                if len(sel) >= min(2, len(g["current"])):
                    break
                if any(stream_key(norm(r["url"])) == stream_key(x[1]) for x in sel):
                    continue
                sel.append((r.get("ttl_ms") or 99999, norm(r["url"]), r))
        out[canon] = {"sel": sel, "added": added, "dropped": dropped,
                      "old": [r["url"] for r in g["current"]]}
    return v, st, out


def apply(rounds=None, dry=True):
    """Rebuild picked.json: every URL cleaned (#alt / ;alt tails dropped, per-channel
    duplicates collapsed), and the wnhhh verdicts applied where a channel really gained
    a line.  Channels with no wnhhh gain keep their order and just get cleaned."""
    v, st, out = plan(rounds)
    picked = json.load(open(os.path.join(WORK, "picked.json"), encoding="utf-8"))
    changed, new_picked, done = [], [], set()
    for p in picked:
        canon = p["canon"]
        if canon in done:
            continue
        done.add(canon)
        old = [q for q in picked if q["canon"] == canon]
        cleaned, seen = [], set()
        for q in old:
            u = norm(q["url"])
            if u in seen:
                continue
            seen.add(u)
            qq = dict(q); qq["url"] = u
            cleaned.append(qq)
        info = out.get(canon)
        if not info or not info["added"]:
            new = cleaned
        else:
            new, seen = [], set()
            for med, u, r in info["sel"]:
                if u in seen:
                    continue
                seen.add(u)
                src = None
                for q in cleaned:
                    if q["url"] == u:
                        src = q; break
                if src is None:
                    for q in old:                      # also match pre-clean variants
                        if norm(q["url"]) == u:
                            src = q; break
                q = dict(src or cleaned[0] if cleaned else old[0])
                q["url"] = u
                q["ttl"] = med
                q["ttfb"] = r.get("ttfb_ms") or med
                q["cn_friendly"] = T.cn_friendly(u)
                if src is None:
                    q["repo"] = "wnhhh/iptv-list"
                new.append(q)
        if [q["url"] for q in new] != [q["url"] for q in old] or len(new) != len(old):
            changed.append((canon, old, new))
        new_picked.extend(new)
    print(f"channels changed: {len(changed)}  lines {len(picked)} -> {len(new_picked)}")
    for canon, old, new in changed:
        print(f"  {canon}")
        for q in old:
            m = st.get(norm(q["url"]), {}).get("med")
            print(f"    - {str(m):>7}ms {q['url'][:100]}")
        for q in new:
            print(f"    + {str(q['ttl']):>7}ms {q['url'][:100]}")
    if dry:
        return changed
    json.dump(new_picked, open(os.path.join(WORK, "picked.json"), "w",
                               encoding="utf-8"), ensure_ascii=False, indent=1)
    return changed


def report(top=40):
    v = decide(analyse())
    n_cur_urls = sum(len(x["cur"]) for x in v.values())
    n_wh_urls = sum(len(x["wh"]) for x in v.values())
    print(f"canons={len(v)}  current urls={n_cur_urls}  wnhhh urls={n_wh_urls}")
    switch = {k: x for k, x in v.items() if x["action"] == "switch"}
    print(f"channels switched={len(switch)}")
    for k, x in switch.items():
        for u in x["dropped"]:
            row = [r for r in x["cur"] if r["url"] == u][0]
            print(f"  - {k:20s} DROP {row.get('ttl_ms') or 'dead'}ms {u[:110]}")
        for u in x["added"]:
            row = [r for r in x["chosen"] if r["url"] == u][0]
            print(f"  + {k:20s} ADD  {row.get('ttl_ms')}ms {u[:110]}")
    json.dump({k: {"action": x["action"], "dropped": x["dropped"], "added": x["added"],
                   "chosen": x["chosen"], "best_cur": x["best_cur"],
                   "best_wh": x["best_wh"]} for k, x in v.items()},
              open(os.path.join(WORK, "h2h-verdicts.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["probe", "round", "report", "apply"])
    ap.add_argument("--conc", type=int, default=60)
    ap.add_argument("--list", default=None)
    ap.add_argument("--cache", default=None)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.cmd == "probe":
        asyncio.run(run_probe(a.conc))
    elif a.cmd == "round":
        asyncio.run(run_probe(a.conc, a.list, a.cache))
    elif a.cmd == "report":
        report()
    elif a.cmd == "apply":
        apply(dry=not a.write)
