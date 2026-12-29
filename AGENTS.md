# TokenTrim (Codex / Agent Instructions)

Reduce context size before analysis:
- Logs: `python tokentrim.py trim app.log --strip-timestamps -o clean.log`
- Folder pack: `python tokentrim.py pack . --ext py,ts,md -o context.md`
- Tests: `python -m unittest discover -v`
