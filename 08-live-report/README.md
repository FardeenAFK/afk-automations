# Live report

Pulls projects, timesheets and invoices into one page, so nobody builds the weekly report by hand.

## The problem it solves

An agency whose numbers sat in separate tools, where managers waited for end-of-week reports.

## Run it

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/report.html`: one page with hours against budget, billed, unpaid and margin per project
- A "needs attention" list: projects over budget, unpaid invoices, and duplicate entries it merged
- `python3 run.py --watch` rebuilds the page whenever a file changes

## To use it for real

Replace the three sample files with exports from the real project, time and finance tools.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: Greyt (built with Make and Airtable). [Read their story](https://www.make.com/success-stories/how-make-helped-greyt-save-back-office-costs).

I did not build their system and have not worked with them. The sample data here is made up.
