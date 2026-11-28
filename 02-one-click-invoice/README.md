# One-click invoice

One treatment record in; a finished invoice, an email draft and a text message out.

## The problem it solves

A mobile dental anesthesia practice whose staff wrote each invoice by hand, saved a PDF, emailed it and texted the patient, across six invoice versions.

## Run it

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/<id>/invoice.html`: the invoice, with the right provider and payment option
- `out/<id>/email.eml`: an email draft with the invoice attached (opens in any mail app)
- `out/<id>/sms.txt`: the text for the patient
- `python3 run.py T-501` does one record, like pressing the button on one row

## To use it for real

Read records from the practice's database and send through its real email and text services.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: An unnamed dental anesthesia provider (built by SmartSuite Consulting with Make). [Read their story](https://community.make.com/t/how-to-fully-automate-your-invoicing-process-with-smartsuite-and-make/27896).

I did not build their system and have not worked with them. The sample data here is made up.
