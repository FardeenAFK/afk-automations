# Booking follow-up

Every new booking gets a ticket, a calendar invite and a reminder. Duplicates are skipped.

## The problem it solves

A pet resort whose staff phoned customers, sent reminders and typed each booking into two systems, several times a day.

## Run it

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/<booking>/ticket.json`: the support ticket with a checklist
- `out/<booking>/invite.ics`: a calendar invite you can open
- `out/<booking>/reminder.txt`: the reminder text and when to send it
- Run it twice: the second run handles 0 bookings, because it remembers what it already did

## To use it for real

Connect the three outputs to the real booking system, help desk and text-message service.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: Waggles Pet Resort (built for them by Ridgeline Agency with Zapier). [Read their story](https://zapier.com/blog/automation-helped-a-pet-resort-save-and-scale/).

I did not build their system and have not worked with them. The sample data here is made up.
