# Security and provenance

This repository is a cleaned mirror of **TraceAc / DaProfiler** from the provided
working folder. Upstream project: <https://github.com/TheRealDalunacrobate/DaProfiler>.
The upstream code is distributed under **GNU GPL v3** (see `LICENSE`).

## Changes made for publication

- Removed a hard-coded third-party `isitarealemail.com` token from
  `modules/mail/mail_check.py`. Set it via the `ISITAREALEMAIL_KEY`
  environment variable if you need this check.
- Removed unused `update_check`, `statistics` and `python-socketio`
  requirements, and the unused `socketio` import.
- No other logic was changed.

## What this tool does

It performs public-source searches (search engines, public directories, social
networks) for a name and surname, and may check public breach data. It is a
scraper and can break when sites change. Use it only for lawful purposes and
with consent of the person concerned.

## Binary

`geckodriver.exe` is the Mozilla geckodriver used by Selenium. The copy in this
repository has a valid Mozilla Authenticode signature.

SHA-256: `F89D52EF096E3C987323F9202759F8496BB5EBB5212B364FD232A5EC00F1D509`

## Not found in the audit

- No telemetry, webhooks, Discord/Telegram exfiltration or hidden payloads.
- No appended data in images, no NTFS alternate data streams, no symlinks.
- No API keys in `modules/config/config.json` or `modules/report.json`.
