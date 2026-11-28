"""Newsletter sorter: reads a folder of incoming newsletters, scores them, keeps the best, and syncs the mailing list.

Run:  python3 run.py            (reads sample/, writes out/digest.md and out/list-changes.csv)
"""
import csv, os, re
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
S, OUT = os.path.join(HERE, "sample"), os.path.join(HERE, "out")
TODAY = date(2026, 11, 29)                                   # fixed so the sample always gives the same result
TOPICS = {"pricing": 3, "retainer": 3, "hiring": 3, "assistant": 3, "support": 2, "founder": 2, "startup": 2, "checklist": 2, "numbers": 2, "cost": 1}
KEEP = 4


def score(subject, body, sent):
    text = (subject + " " + body).lower()
    topic = sum(wt for word, wt in TOPICS.items() if word in text)
    fresh = max(0, 14 - (TODAY - sent).days) / 14 * 5        # newer is better, nothing after two weeks
    depth = min(len(body.split()) / 20, 3)                   # one-liners score low
    return round(topic + fresh + depth, 1)


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for name in sorted(os.listdir(os.path.join(S, "inbox"))):
        head, body = open(os.path.join(S, "inbox", name), encoding="utf-8").read().split("\n\n", 1)
        meta = dict(line.split(": ", 1) for line in head.splitlines())
        rows.append((score(meta["Subject"], body, date.fromisoformat(meta["Date"])), meta["Subject"], body.strip(), meta["Date"]))
    rows.sort(reverse=True)
    with open(os.path.join(OUT, "digest.md"), "w", encoding="utf-8") as f:
        f.write(f"# This week's picks ({TODAY})\n\n")
        for sc, subject, body, sent in rows[:KEEP]:
            first = re.split(r"(?<=[.!?]) ", body)[0]
            f.write(f"## {subject}\n{first}\n\n_Score {sc}, received {sent}_\n\n")
        f.write("## Left out\n" + "".join(f"- {subject} (score {sc})\n" for sc, subject, _, _ in rows[KEEP:]))

    # list sync: customers in the CRM should be on the list, unsubscribes and strangers should not
    crm = {r["email"]: r for r in csv.DictReader(open(os.path.join(S, "crm.csv")))}
    on_list = {r["email"] for r in csv.DictReader(open(os.path.join(S, "mailing-list.csv")))}
    unsub = set(re.findall(r"[\w.+-]+@[\w.-]+", open(os.path.join(S, "unsubscribes.txt")).read()))
    changes = [(e, "add", "customer not on the list") for e, r in crm.items() if r["status"] == "customer" and e not in on_list and e not in unsub]
    changes += [(e, "remove", "asked to unsubscribe") for e in on_list & unsub]
    changes += [(e, "remove", "not in the CRM any more") for e in on_list - set(crm) - unsub]
    with open(os.path.join(OUT, "list-changes.csv"), "w", newline="") as f:
        csv.writer(f).writerows([("email", "action", "why")] + sorted(changes))
    print(f"Read {len(rows)} newsletters, kept {min(KEEP, len(rows))}. {len(changes)} mailing-list changes. See {OUT}")


if __name__ == "__main__":
    main()
