# AFK automations

Small automations that take a job people do by hand and do it for them. Each one is its own repository with a screen you can open, sample data and tests.

Why sit at the keyboard for work that can run without you?

| # | Automation | What it does |
|---|---|---|
| 00 | TF Studio OS (private) | The review and feedback loop for a video team. Built by me for Total Frame Studio. |
| 01 | [Booking follow-up](https://github.com/FardeenAFK/automation-booking-follow-up) | Every new booking gets a ticket, a calendar invite and a reminder. Duplicates are skipped. |
| 02 | [One-click invoice](https://github.com/FardeenAFK/automation-one-click-invoice) | One treatment record in; a finished invoice, an email draft and a text message out. |
| 03 | [Newsletter sorter](https://github.com/FardeenAFK/automation-newsletter-sorter) | Reads incoming newsletters, keeps the best, and works out who to add to or remove from the mailing list. |
| 04 | [Brief generator](https://github.com/FardeenAFK/automation-brief-generator) | A prospect fills in a short form, gets a requirements brief back, and is saved as a lead. |
| 05 | [Publish everywhere](https://github.com/FardeenAFK/automation-publish-everywhere) | One article in; a page per language, a sitemap, a search-engine notice and social posts out. |
| 06 | [Draft from a sheet](https://github.com/FardeenAFK/automation-draft-from-a-sheet) | Every row marked ready becomes a structured first draft, and a finished post becomes social posts. |
| 07 | [Applicant screener](https://github.com/FardeenAFK/automation-applicant-screener) | Asks every applicant the same opening questions, scores the answers, and hands over two names with the reasons. |
| 08 | [Live report](https://github.com/FardeenAFK/automation-live-report) | Pulls projects, timesheets and invoices into one page, so nobody builds the weekly report by hand. |
| 09 | [Route planner](https://github.com/FardeenAFK/automation-route-planner) | Shares stops between drivers, puts each route in the shortest order and gives every stop an arrival time. |
| 10 | [Invoice matcher](https://github.com/FardeenAFK/automation-invoice-matcher) | Checks every supplier invoice against the order and the delivery; holds duplicates, overbilling and changed bank details. |
| 11 | [Contract reader](https://github.com/FardeenAFK/automation-contract-reader) | Reads contracts, pulls out the terms that cost money, flags risks and puts notice deadlines in the calendar. |
| 12 | [Meeting debrief](https://github.com/FardeenAFK/automation-meeting-debrief) | Turns a client-meeting transcript into notes, tasks with owners and dates, a follow-up email and a client record. |
| 13 | [Support inbox](https://github.com/FardeenAFK/automation-support-inbox) | Sorts customer emails by topic and urgency, drafts replies from your help articles, and sends hard cases to a person. |
| 14 | [Supplier negotiator](https://github.com/FardeenAFK/automation-supplier-negotiator) | Negotiates small supplier contracts inside limits you set and hands the hard ones to a person. |

All of them are tagged [`business-automation`](https://github.com/topics/business-automation).

## Try one

```bash
git clone https://github.com/FardeenAFK/automation-one-click-invoice.git
cd automation-one-click-invoice
python3 app.py
```

Your browser opens a page with sample data on the left. Change anything, press **Run the automation**, and the results appear on the right. Each tool needs Python 3.9 or newer and no other installs, accounts or keys.

## What these are

00 is a system I built and run with a real team; its code is private.

01 to 08 are my own working builds of ideas from published case studies of small businesses. 09 to 14 are bigger: my own builds of the kind of automation large companies have described publicly (route planning, contract reading, supplier negotiation and more). Each repository links the original story. I did not build those businesses' systems and have not worked with them, and all sample data is made up. Nothing is sent anywhere unless you set up your own mail account.

## Want one for your business?

Tell me what eats your team's time. I'll study it, show you what can run without a person, and build it.

Fardeen (FardeenAFK)
