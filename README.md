# AFK automations

Eight small automations you can run in one command. Each takes a job people do by hand and does it for them.

Why sit at the keyboard for work that can run without you?

| Automation | What it does |
|---|---|
| [Booking follow-up](01-booking-follow-up/) | Every new booking gets a ticket, a calendar invite and a reminder. Duplicates are skipped. |
| [One-click invoice](02-one-click-invoice/) | One treatment record in; a finished invoice, an email draft and a text message out. |
| [Newsletter sorter](03-newsletter-sorter/) | Reads a folder of incoming newsletters, scores them, keeps the best, and works out who to add to or remove from the mailing list. |
| [Brief generator](04-brief-generator/) | A prospect fills in a short form, gets a requirements document back, and is saved as a lead. |
| [Publish everywhere](05-publish-everywhere/) | One article in; a page per language, a sitemap, a search-engine notice and social posts out. |
| [Draft from a sheet](06-draft-from-a-sheet/) | Every row marked ready becomes a structured first draft, and a finished post becomes social posts. |
| [Applicant screener](07-applicant-screener/) | Asks every applicant the same opening questions by text, scores the answers, and hands the recruiter two names with the reasons. |
| [Live report](08-live-report/) | Pulls projects, timesheets and invoices into one page, so nobody builds the weekly report by hand. |

## Run any of them

```bash
git clone https://github.com/FardeenAFK/afk-automations.git
cd afk-automations/01-booking-follow-up
python3 run.py
```

Each folder has its own sample data and a README that says what it reads, what it writes and what to change to use it for real. They need Python 3.9 or newer and no other installs, accounts or keys.

## What these are

These are demo builds. I studied eight published case studies of small businesses that automated a manual job, then built my own small working version of each idea. Each README links the original story.

I did not build those businesses' systems and have not worked with them. All sample data is made up. Nothing here sends an email, a text or a web request: every output is written to a file so you can read it first.

## Want one for your business?

Tell me what eats your team's time. I'll study it, show you what can run without a person, and build it.

Fardeen (FardeenAFK)
