# Automated Data Redaction Tool

A Bash and GNU sed coursework project that masks selected identifiers in text using regular expressions.

## Run
From this directory, run:
```sh
bash assign2.bash sample.txt
```
The script edits input files in place; use copies of your files.

## Verification
Tested with synthetic Visa, Mastercard, Amex, Discover and driver's license examples, plus date and municipality placeholders. Pattern coverage is limited; this is not a production privacy or compliance tool.
