# PhishGuard Architecture

## Overview

PhishGuard follows a modular, service-oriented design so that each detection capability can be developed, tested, and improved independently.

## High-Level Flow

1. User uploads `.eml` or pastes raw email content.
2. FastAPI receives the request and passes content to the parser.
3. Parser produces a structured email object + extracted headers, body, URLs, attachments.
4. Individual analysis services run (header, auth, URL, reputation, attachment).
5. Scorer aggregates findings into a risk level + numeric score.
6. Report generator produces a human-readable SOC-style investigation summary.
7. Results are returned as JSON (API) and rendered in the frontend.

## Design Principles

- **Never execute** attachments or automatically visit URLs.
- **Conservative scoring** — prefer false negatives over false positives for portfolio credibility.
- **Evidence-based** — only claim SPF/DKIM/DMARC results when the corresponding headers exist.
- **Clear language** — every finding explains *why* it matters to an analyst.
- **Modular** — each service has a single responsibility and can be unit-tested in isolation.

## Future Extensions

- Additional threat intel sources
- YARA or simple content rules
- Export to PDF / Markdown for ticket attachment
- Local caching of reputation results
