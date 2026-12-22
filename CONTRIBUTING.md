# Contributing

Corrections and pull requests are welcome: typos, awkward Persian, outdated advice or broken links.

The files in `docs/` are generated. Edit the sources in `build/` and rebuild:

```bash
python3 build/build.py docs
```

Commit the changes in both `build/` and `docs/`. CI fails if they do not match.

- Role content is in `build/data_c*.py`, its translation in `build/tr_c*.py`.
- Page templates and shared text are in `build/tpl.py`.
- Keep every person, company and number clearly fictional.
- Cite a source for any research claim.
