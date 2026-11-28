# Brief generator

A prospect fills in a short form, gets a requirements document back, and is saved as a lead.

## The problem it solves

A small app studio that wrote a requirements document for every prospect and had no free channel bringing in leads.

## Run it

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/brief-<company>.md`: the requirements brief, including the questions to settle before a quote
- `out/leads.csv`: the lead, added as a new row on every run

## To use it for real

Put the form on a website and email the brief to the prospect.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: Sommo (built in-house with Make). [Read their story](https://www.make.com/success-stories/sommo-make-powers-extra-leads).

I did not build their system and have not worked with them. The sample data here is made up.
