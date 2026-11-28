"""Applicant screener: asks every applicant the same opening questions by text, scores the answers, hands the recruiter two names.

Run:  python3 run.py            (reads sample/, writes out/shortlist.md and one text conversation per applicant)

The demo plays the conversation from saved answers. In production the same questions go out through a text-message service.
The score only orders people for a first call. A recruiter makes every decision, and the reasons are written down for each person.
"""
import json, os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
S, OUT = os.path.join(HERE, "sample"), os.path.join(HERE, "out")
NEARBY = {"Lyon": ["Villeurbanne", "Vénissieux", "Bron"]}


def questions(job):
    return [("city", f"Hi {{name}}, thanks for applying for {job['title']} in {job['city']}. Which town do you live in?"),
            ("shift", "Can you work day, night or both?"), ("license", "Do you have a forklift licence? (yes/no)"),
            ("experience_months", "How many months of warehouse work have you done?"), ("available_from", "From which date can you start? (YYYY-MM-DD)")]


def score(job, a):
    pts, why = 0, []
    if a["city"] == job["city"]:
        pts += 3; why.append("lives in the city")
    elif a["city"] in NEARBY.get(job["city"], []):
        pts += 2; why.append("lives nearby")
    else:
        why.append("lives further away")
    if a["shift"] in (job["shift"], "both"):
        pts += 3; why.append(f"can work {job['shift']}s")
    else:
        why.append(f"cannot work {job['shift']}s")
    if job["needs_license"]:
        if a["license"] == "yes":
            pts += 2; why.append("has the licence")
        else:
            why.append("no licence")
    if int(a["experience_months"]) >= job["min_experience_months"]:
        pts += 2; why.append(f"{a['experience_months']} months of experience")
    else:
        why.append("less experience than asked")
    if date.fromisoformat(a["available_from"]) <= date.fromisoformat(job["start_by"]):
        pts += 2; why.append("can start in time")
    else:
        why.append("cannot start in time")
    return pts, why


def main():
    job = json.load(open(os.path.join(S, "job.json")))
    people = json.load(open(os.path.join(S, "applicants.json"), encoding="utf-8"))
    os.makedirs(os.path.join(OUT, "conversations"), exist_ok=True)
    ranked = []
    for p in people:
        talk = []
        for key, q in questions(job):
            talk += [f"BOT: {q.format(name=p['name'].split()[0])}", f"{p['name'].split()[0].upper()}: {p['answers'][key]}"]
        open(os.path.join(OUT, "conversations", p["name"].lower().replace(" ", "-") + ".txt"), "w", encoding="utf-8").write("\n".join(talk) + "\n")
        pts, why = score(job, p["answers"])
        ranked.append((pts, p["name"], p["phone"], why))
    ranked.sort(key=lambda r: -r[0])
    with open(os.path.join(OUT, "shortlist.md"), "w", encoding="utf-8") as f:
        f.write(f"# {job['title']}, {job['city']}: call these two first\n\n")
        for pts, name, phone, why in ranked[:2]:
            f.write(f"## {name} ({phone}) - {pts}/12\n" + "".join(f"- {w}\n" for w in why) + "\n")
        f.write("## Everyone else, with the reason\n" + "".join(f"- {name}: {pts}/12 ({', '.join(why)})\n" for pts, name, _, why in ranked[2:]))
    print(f"{len(people)} applicants screened by text, 2 handed to the recruiter. See {OUT}")


if __name__ == "__main__":
    main()
