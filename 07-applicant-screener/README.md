# Applicant screener

Asks every applicant the same opening questions by text, scores the answers, and hands the recruiter two names with the reasons.

## The problem it solves

A staffing company whose recruiters screened over 1,500 applicants a week and made about 50 calls for each hire.

## Run it

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/shortlist.md`: the two people to call first, and the reason for everyone else
- `out/conversations/`: the text conversation with each applicant

## To use it for real

Send the questions through a real text-message service. The score only orders people for a first call; a recruiter makes every decision, and the reasons are written down for each person.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: GoJob (built in-house with Make). [Read their story](https://www.make.com/success-stories/gojob-increases-yearly-revenue-with-make).

I did not build their system and have not worked with them. The sample data here is made up.
