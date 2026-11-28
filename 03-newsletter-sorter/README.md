# Newsletter sorter

Reads a folder of incoming newsletters, scores them, keeps the best, and works out who to add to or remove from the mailing list.

## The problem it solves

A virtual-assistant company whose marketer spent up to four days reading newsletters to pick stories, and synced the customer list by hand.

## Run it

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/digest.md`: the top picks with a one-line summary, and what was left out and why
- `out/list-changes.csv`: who to add, who to remove, and the reason for each

## To use it for real

Read from a real mailbox and apply the list changes to the email tool. The scoring words are a short list at the top of the script.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: Wing Assistant (built in-house with Make). [Read their story](https://www.make.com/success-stories/wing-assistant-automates-newsletter-data-sync).

I did not build their system and have not worked with them. The sample data here is made up.
