# Draft from a sheet

Every row marked ready becomes a structured first draft, and a finished post becomes social posts.

## The problem it solves

A small marketing firm where a technical blog post took about 16 hours and social posts were rewritten from each blog by hand.

## Run it

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/drafts/`: one outline per ready topic, with prompts for the writer and a pre-publish checklist
- `out/social/linkedin.txt` and `x.txt`: posts pulled from the finished blog's own sentences

## To use it for real

The draft is an outline, not finished copy: a person still writes and approves every post. Point it at a real spreadsheet to go live.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: Basilica (built by a consultant with Make). [Read their story](https://www.make.com/success-stories/make-helped-basilica-nearly-triple-blog-output).

I did not build their system and have not worked with them. The sample data here is made up.
