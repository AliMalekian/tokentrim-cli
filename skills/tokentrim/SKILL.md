---
name: tokentrim
description: Context packer and token reducer that strips ANSI/timestamps, collapses duplicate log lines, ignores junk folders, and estimates token savings.
---

# TokenTrim

Use this skill to compress large logs or pack source folders into a clean, token-efficient Markdown context before analysis.

## Commands

- Trim a log file (strips ANSI codes, timestamps, repeated lines, blank runs):
  ``bash
  python e:/tokentrim-cli/tokentrim.py trim "<app.log>" --strip-timestamps -o "<clean.log>"
  ``
- Pack a project folder into Markdown:
  ``bash
  python e:/tokentrim-cli/tokentrim.py pack "<folder>" --ext py,ts,js,md -o context.md
  ``
