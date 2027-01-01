"""The team's technical discussion on GitHub: Part 2 of the companion file.

Every issue or pull-request description, issue comment, review comment and
review whose author is a person (sessions.is_human) is an entry, in date order
within its thread, except:

  (a) empty posts: no text once whitespace is trimmed (an issue or pull
      request counts its title, so a description with a title is never empty);
  (b) purely automatic posts from a person's account: text that GitHub or a
      tool generated with nothing written by the person, decided one by one
      from the record and listed in AUTOMATIC with the reason.

An entry whose text quotes feedback from someone outside the team, or is notes
of a meeting with someone outside the team, is shown as a short paraphrase with
its GitHub link instead of the full text; data/paraphrased.tsv lists them. All
other entries, prompts included, are given word for word: the record's latest
captured copy, after the same redactions as the prompts (sessions.Records
applies them).

A prompt among the paraphrased entries is also a prompt of Section 3 and Part 1.
There, its author's own words are given word for word and each block it quotes
from outside the team (a run of consecutive lines that start with ">") is
replaced by the bracketed paraphrase listed for it in data/paraphrased-prompts.tsv
(paraphrase_quotes). Only the records listed in that file are changed, and
check_history.py allows no other.

So that a thread reads as a conversation, each post by an AI tool in the thread
gets a one-line placeholder in date order, pointing to its session in Part 1.
The only bot records that belong to no session are empty review records of the
Copilot coding agent; they are left out of the conversation.
"""

import csv
import os
import re
from collections import Counter, defaultdict

import sessions as S

HERE = os.path.dirname(os.path.abspath(__file__))
PARAPHRASED = os.path.join(HERE, "data", "paraphrased.tsv")
PARA_FIELDS = ["record_id", "kind", "thread", "date", "author", "outside_person", "reason", "paraphrase"]

KINDS = ["issue", "pull_request", "issue_comment", "review_comment", "review"]
KIND_LABEL = {"issue": "issue description", "pull_request": "pull request description",
              "issue_comment": "comment", "review_comment": "review comment", "review": "review"}
KIND_PLURAL = {"issue": "Issue descriptions", "pull_request": "Pull request descriptions",
               "issue_comment": "Comments", "review_comment": "Review comments", "review": "Reviews"}
REVIEW_STATE = {"APPROVED": "approved", "COMMENTED": "commented",
                "CHANGES_REQUESTED": "changes requested", "DISMISSED": "dismissed"}

# (b) Purely automatic posts from a person's account, by record id. Each was
# decided from the record itself.
AUTOMATIC = {
    4771829173: "the standard description that the Claude Code GitHub app's installer writes for "
                "the pull request that adds its workflow (it opens with \"Installing Claude Code "
                "GitHub App\"); nothing in it was written by a person",
}

# Posts that say they were written by Claude Code (a footer such as "Generated
# with Claude Code", or a note "Written by Claude Code from Sterling's prompt").
TOOL_WRITTEN = re.compile(r"Generated with \[Claude Code\]|Written by Claude Code from")


def entry_text(r):
    """The text an entry gives word for word: title and body for an issue or pull
    request (as for an issue given as a prompt), the body otherwise."""
    if r["kind"] in ("issue", "pull_request"):
        return f"{r.get('title') or ''}\n\n{r.get('body') or ''}"
    return r.get("body") or ""


def is_empty(r):
    if r["kind"] in ("issue", "pull_request"):
        return not (r.get("title") or "").strip() and not (r.get("body") or "").strip()
    return not (r.get("body") or "").strip()


def human_items(rec):
    return [r for (k, _), r in rec.items.items() if k in KINDS and S.is_human(r.get("user"))]


def read_paraphrased(path=PARAPHRASED):
    rows = {}
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            rows[int(row["record_id"])] = row
    return rows


def write_paraphrased(rows, path=PARAPHRASED):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=PARA_FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


PARA_PROMPTS = os.path.join(HERE, "data", "paraphrased-prompts.tsv")
PARA_PROMPT_FIELDS = ["record_id", "row", "block", "replacement"]


def read_para_prompts(path=PARA_PROMPTS):
    """{record id: [the replacement of quoted block 1, of block 2, ...]}"""
    rows = defaultdict(dict)
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            rows[int(row["record_id"])][int(row["block"])] = row["replacement"]
    out = {}
    for rid, by_block in rows.items():
        if sorted(by_block) != list(range(1, len(by_block) + 1)):
            raise ValueError(f"{PARA_PROMPTS}: record {rid} must list blocks 1 to {len(by_block)}")
        out[rid] = [by_block[i] for i in sorted(by_block)]
    return out


def quoted_blocks(text):
    """(first line, last line + 1) of each run of consecutive lines that start with '>'."""
    lines = (text or "").split("\n")
    blocks, start = [], None
    for i in range(len(lines) + 1):
        quoted = i < len(lines) and lines[i].startswith(">")
        if quoted and start is None:
            start = i
        elif not quoted and start is not None:
            blocks.append((start, i))
            start = None
    return blocks


def paraphrase_quotes(text, replacements):
    """The text with quoted block i replaced by replacements[i] (one line, which keeps the
    line ending of the block's last line) and every other line kept as it is."""
    lines = text.split("\n")
    blocks = quoted_blocks(text)
    if len(blocks) != len(replacements):
        raise ValueError(f"{len(blocks)} quoted blocks, {len(replacements)} replacements")
    out, pos = [], 0
    for (a, b), rep in zip(blocks, replacements):
        out += lines[pos:a] + [rep + ("\r" if lines[b - 1].endswith("\r") else "")]
        pos = b
    out += lines[pos:]
    return "\n".join(out)


def quoted_text(text):
    """The quoted lines alone: what paraphrase_quotes takes out."""
    lines = (text or "").split("\n")
    return "\n".join(x for a, b in quoted_blocks(text) for x in lines[a:b])


def status_of(r, para):
    """('left out', reason code, reason) or ('entry', 'full' or 'paraphrase', '')."""
    if is_empty(r):
        return "left out", "empty", "no text once whitespace is trimmed"
    if r["id"] in AUTOMATIC:
        return "left out", "automatic", AUTOMATIC[r["id"]]
    if r["id"] in para:
        return "entry", "paraphrase", ""
    return "entry", "full", ""


def person_label(login):
    name = S.PERSON.get(login)
    return f"{name} ({login})" if name else login


def ai_label(r):
    u, k = r.get("user"), r["kind"]
    if u == "claude[bot]":
        return "Claude Code pull request description" if k == "pull_request" else "Claude Code reply"
    if u == "Copilot":
        if k == "pull_request":
            return "Copilot coding agent's pull request description"
        if k == "review_comment":
            return ("Copilot coding agent's reply in a review thread" if r.get("in_reply_to")
                    else "Copilot code review comment")
        return "Copilot coding agent's reply"
    if u == "copilot-pull-request-reviewer[bot]":
        return "Copilot code review"
    return f"post by {u}"


def build(rec, sessions):
    """Everything Part 2 and the PDF's Section 4 need, computed from the records."""
    para = read_paraphrased()
    prompt_sids = defaultdict(list)     # (kind, id) -> rows whose request includes the item
    output_sid = {}                     # (kind, id) -> row whose output (or request) it is
    for s in sessions:
        for it in s["prompt_items"]:
            if it.get("kind") in KINDS:
                key = (it["kind"], it["id"])
                if s["sid"] not in prompt_sids[key]:
                    prompt_sids[key].append(s["sid"])
        for o in s["outputs"]:
            if o.get("kind") in KINDS:
                output_sid.setdefault((o["kind"], o["id"]), s["sid"])
    for key, sids in prompt_sids.items():
        output_sid.setdefault(key, sids[0])

    entries, left_out = {}, []
    for r in sorted(human_items(rec), key=lambda r: (r["number"], S.item_time(r), r["id"])):
        st, code, why = status_of(r, para)
        key = (r["kind"], r["id"])
        if st == "left out":
            left_out.append({"item": r, "code": code, "reason": why})
            continue
        revs = rec.revisions(r)
        entries[key] = {
            "item": r, "mode": code, "para": para.get(r["id"]),
            "prompt_sids": prompt_sids.get(key, []),
            "tool_written": bool(TOOL_WRITTEN.search(entry_text(r))),
            # the archive holds no edit record for a post never edited, and two or more
            # (the first is the text as posted) for one that was
            "edited": len(revs) > 1,
            "pending": r.get("source") == "github-pending",
        }

    threads = {}
    skipped_bot = []
    for n in sorted({e["item"]["number"] for e in entries.values()}):
        t = rec.threads.get(n)
        items = ([t] if t else []) + rec.by_thread.get(n, [])
        items.sort(key=lambda r: (S.item_time(r), r["id"]))
        rows = []
        for r in items:
            key = (r["kind"], r["id"])
            if key in entries:
                rows.append({"type": "entry", "entry": entries[key]})
            elif S.is_human(r.get("user")):
                continue                     # a post by a person that is left out
            else:
                sid = output_sid.get(key)
                if sid is None:
                    skipped_bot.append(r)
                    continue
                last = rows[-1] if rows else None
                if last and last["type"] == "ai" and last["sid"] == sid:
                    last["items"].append(r)
                else:
                    rows.append({"type": "ai", "sid": sid, "items": [r]})
        es = [x["entry"] for x in rows if x["type"] == "entry"]
        people = Counter(S.PERSON.get(e["item"]["user"]) or e["item"]["user"] for e in es)
        threads[n] = {
            "number": n, "kind": (t or {}).get("kind", "issue"), "title": (t or {}).get("title") or "",
            "url": S.thread_url(rec, n), "rows": rows, "entries": es,
            "n_prompts": sum(1 for e in es if e["prompt_sids"]),
            "n_para": sum(1 for e in es if e["mode"] == "paraphrase"),
            "people": [p for p, _ in people.most_common()],
            "first": min(S.item_time(e["item"]) for e in es)[:10],
            "last": max(S.item_time(e["item"]) for e in es)[:10],
        }
    # bot records outside the threads that have entries are not shown either
    return {"entries": entries, "left_out": left_out, "threads": threads, "para": para,
            "skipped_bot": skipped_bot}


def counts(d, rec):
    """The numbers Section 4 and the README quote."""
    hum = human_items(rec)
    by_kind = {k: Counter() for k in KINDS}
    for r in hum:
        by_kind[r["kind"]]["records"] += 1
    for e in d["entries"].values():
        k = e["item"]["kind"]
        by_kind[k]["entries"] += 1
        by_kind[k]["prompts"] += bool(e["prompt_sids"])
        by_kind[k]["paraphrased"] += e["mode"] == "paraphrase"
        by_kind[k]["tool_written"] += e["tool_written"]
    for x in d["left_out"]:
        by_kind[x["item"]["kind"]]["left_" + x["code"]] += 1
    tot = Counter()
    for k in KINDS:
        tot.update(by_kind[k])
    ents = list(d["entries"].values())
    bot_skipped = Counter(r.get("user") for r in d["skipped_bot"])
    return {
        "by_kind": {k: dict(v) for k, v in by_kind.items()},
        "n_disc_records": tot["records"], "n_disc_entries": tot["entries"],
        "n_disc_prompts": tot["prompts"], "n_disc_other": tot["entries"] - tot["prompts"],
        "n_disc_para": tot["paraphrased"], "n_disc_full": tot["entries"] - tot["paraphrased"],
        "n_disc_left": tot["left_empty"] + tot["left_automatic"],
        "n_disc_left_empty": tot["left_empty"], "n_disc_left_automatic": tot["left_automatic"],
        "n_disc_tool_written": tot["tool_written"],
        "n_disc_threads": len(d["threads"]),
        "n_disc_issues": sum(1 for t in d["threads"].values() if t["kind"] == "issue"),
        "n_disc_prs": sum(1 for t in d["threads"].values() if t["kind"] == "pull_request"),
        "n_disc_pending": sum(1 for e in ents if e["pending"]),
        "n_disc_edited": sum(1 for e in ents if e["edited"]),
        "n_disc_chars": sum(len(entry_text(e["item"])) for e in ents if e["mode"] == "full"),
        "n_disc_people": len({S.PERSON.get(e["item"]["user"]) or e["item"]["user"] for e in ents}),
        "n_disc_ai_lines": sum(1 for t in d["threads"].values() for x in t["rows"] if x["type"] == "ai"),
        "n_disc_bot_skipped": sum(bot_skipped.values()),
        "disc_first": min(S.item_time(e["item"]) for e in ents)[:10],
        "disc_last": max(S.item_time(e["item"]) for e in ents)[:10],
    }
