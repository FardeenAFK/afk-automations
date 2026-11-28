"""Booking follow-up: every new booking gets a ticket, a calendar invite and a reminder, with duplicates skipped.

Run:  python3 run.py            (reads sample/bookings.csv, writes out/)
"""
import csv, json, os, sys
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "sample", "bookings.csv")
OUT = os.path.join(HERE, "out")
SEEN = os.path.join(OUT, "seen.json")          # remembers bookings already handled, so a re-run never double-books


def invite(b, start):
    end = start + timedelta(minutes=45)
    f = "%Y%m%dT%H%M%S"
    return "\r\n".join([
        "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//afk-automations//booking//EN", "BEGIN:VEVENT",
        f"UID:{b['booking_id']}@afk-automations", f"DTSTART:{start.strftime(f)}", f"DTEND:{end.strftime(f)}",
        f"SUMMARY:{b['service']} for {b['dog']}", f"DESCRIPTION:Booked by {b['customer']} ({b['phone']})",
        "END:VEVENT", "END:VCALENDAR", ""])


def main():
    os.makedirs(OUT, exist_ok=True)
    seen = set(json.load(open(SEEN))) if os.path.exists(SEEN) else set()
    made = skipped = 0
    for b in csv.DictReader(open(SRC, newline="", encoding="utf-8")):
        if b["booking_id"] in seen:
            skipped += 1
            continue
        seen.add(b["booking_id"])
        start = datetime.strptime(b["start"], "%Y-%m-%d %H:%M")
        folder = os.path.join(OUT, b["booking_id"])
        os.makedirs(folder, exist_ok=True)
        ticket = {"id": b["booking_id"], "subject": f"{b['service']}: {b['dog']} ({b['customer']})",
                  "requester": b["email"], "status": "open", "due": b["start"],
                  "checklist": ["Vaccination record received", "Evaluation notes added", "Follow-up sent"]}
        json.dump(ticket, open(os.path.join(folder, "ticket.json"), "w"), indent=2)
        open(os.path.join(folder, "invite.ics"), "w", newline="").write(invite(b, start))
        remind_at = start - timedelta(hours=24)
        open(os.path.join(folder, "reminder.txt"), "w").write(
            f"SEND AT {remind_at:%Y-%m-%d %H:%M} TO {b['phone']}\n"
            f"Hi {b['customer'].split()[0]}, a reminder that {b['dog']}'s {b['service'].lower()} is tomorrow at "
            f"{start:%H:%M}. Reply C to confirm or R to reschedule.\n")
        made += 1
    json.dump(sorted(seen), open(SEEN, "w"))
    print(f"{made} bookings handled, {skipped} duplicates skipped. See {OUT}")


if __name__ == "__main__":
    main()
