# Publish everywhere

One article in; a page per language, a sitemap, a search-engine notice and social posts out.

## The problem it solves

A small news site whose translations came from a slow plugin, with titles and sitemaps left untranslated and new pages submitted by hand.

## Run it

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/site/<language>/<slug>/index.html`: eight pages, each pointing to the other seven so search engines know they are the same article
- `out/site/sitemap.xml` and `out/indexnow.json`: what search engines are sent
- `out/social/`: posts for three platforms

## To use it for real

Translation is a plug-in point. The demo only labels each paragraph with its language code, so it runs with no account. Swap in a real translation service to go live.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: SpazioCrypto (built by the agency GhostFlow with Make). [Read their story](https://www.make.com/success-stories/automated-content-locatiozation-with-ai-ghostflow).

I did not build their system and have not worked with them. The sample data here is made up.
