# PhishGuard – Phishing Email Analyzer

**Professional phishing email analysis tool built for real SOC Analyst workflows.**

PhishGuard helps Tier 1 SOC analysts quickly triage suspicious emails by extracting headers, evaluating authentication results, identifying suspicious URLs and attachments, checking reputation, and producing a clear, ticket-ready investigation report.

> Portfolio project demonstrating practical understanding of phishing investigation techniques used in Security Operations Centers.

---

## Key Features

| Feature | Description |
|---------|-------------|
| **Email Header Analysis** | Full header parsing with focus on routing, authentication, and spoofing indicators |
| **Sender / Reply-To Mismatch** | Detects common phishing technique where Reply-To differs from From |
| **SPF / DKIM / DMARC** | Evaluates authentication results *only when evidence is present* in headers |
| **Suspicious URL Extraction** | Finds and scores embedded links with heuristic and reputation checks |
| **Domain & IP Reputation** | Integrates with VirusTotal and AbuseIPDB (optional, API-key based) |
| **Attachment Risk Analysis** | Filename, extension, and Content-Type analysis — **never executes files** |
| **Risk Scoring** | Conservative Low / Medium / High / Critical scoring with clear reasoning |
| **SOC-Style Report** | Investigation summary written the way analysts document findings in tickets |

### Detection Philosophy

- **Conservative by design** — reduces false positives
- Clear distinction between **Confirmed**, **Suspicious**, and **Unknown / Insufficient Data**
- Never automatically opens URLs or executes attachments
- Every finding includes an explanation usable in a real incident ticket

---

## Tech Stack

- **Backend**: Python 3.11+ / FastAPI
- **Frontend**: Clean, responsive HTML + CSS + Vanilla JS (SOC-tool aesthetic)
- **Parsing**: Python standard library `email` + careful header handling
- **Threat Intel**: VirusTotal + AbuseIPDB (optional)
- **Testing**: pytest
- **Config**: pydantic-settings + `.env`

---

## Project Structure

```
phishguard/
├── app/
│   ├── main.py                 # FastAPI application entrypoint
│   ├── config.py               # Settings management
│   ├── models/                 # Pydantic models
│   ├── services/               # Core analysis logic (modular)
│   ├── api/                    # API routes
│   └── utils/                  # Logging, security helpers
├── frontend/                   # Static frontend
├── tests/                      # Unit tests + fixtures
├── samples/
│   ├── phishing/               # Sample phishing .eml files
│   └── legitimate/             # Sample legitimate .eml files
├── docs/                       # Architecture & investigation walkthrough
├── .env.example
├── requirements.txt
└── README.md
```

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/phishguard.git
cd phishguard
```

### 2. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment

```bash
cp .env.example .env
# Edit .env and add your VirusTotal / AbuseIPDB keys if desired
```

### 5. Run the application

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open http://localhost:8000 in your browser.

---

## Usage

1. Upload a `.eml` file **or** paste raw email content / headers.
2. Click **Analyze**.
3. Review the structured investigation report:
   - Overall risk level
   - Confirmed findings
   - Suspicious indicators
   - Unknown / missing data
   - Recommended next steps (Tier 1 perspective)

---

## Sample Emails

The `samples/` directory contains both phishing and legitimate emails for testing and demonstration.

---

## Security Notes

- Attachments are **never executed** or opened.
- Suspicious URLs are extracted and checked via APIs only — they are never visited by the application.
- API keys are loaded exclusively from environment variables.
- Upload size is limited and file types are restricted.

---

## Known Limitations

- SPF/DKIM/DMARC results are only reported when the corresponding authentication headers are present. Absence of headers is treated as **Unknown**, never as a pass or fail.
- Reputation checks depend on third-party API availability and free-tier rate limits.
- This tool is an **aid** for analysts, not a replacement for full sandbox detonation or deep forensic analysis.
- Detection accuracy depends on the quality of the submitted email and available threat intelligence.

---

## Development Roadmap (Completed / Planned)

- [x] Professional repository foundation
- [ ] Secure email parsing
- [ ] Header & authentication analysis
- [ ] URL extraction & heuristics
- [ ] Threat intelligence integration
- [ ] Attachment analysis
- [ ] Risk scoring engine
- [ ] SOC-style report generation
- [ ] Frontend
- [ ] Unit tests + sample corpus
- [ ] Final documentation & public release review

---

## License

MIT License — free for personal, educational, and portfolio use.

---

**Built as a portfolio project to demonstrate real SOC investigation thinking.**
