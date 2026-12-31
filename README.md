# Traceera — Digital Compass

Traceera is a hackathon prototype for digital privacy awareness. It brings selected public-profile signals into a visual dashboard to help users understand their own online footprint and think about privacy risks.

**Status:** Experimental prototype, in development. Not a verified breach detector or a production security service.

## What the current code does

- Accepts a username, with optional name and email input.
- Requests an analysis from a Python/FastAPI backend.
- Checks selected public-profile endpoints and GitHub public profile information; the backend also attempts to invoke Sherlock when available.
- Returns a graph of profile and identity signals, an estimated risk score, and exposure indicators.
- Displays the results using a React and TypeScript interface.

The exposure indicators are **simulated heuristics**. A flag for a leaked password, location, or phone number is not proof that any of those were exposed. Identically named accounts may belong to different people, and HTTP responses alone are not reliable confirmation of account ownership. The interface labels the score and exposure flags as illustrative rather than verified findings.

## Technology stack

| Layer | Technologies |
| --- | --- |
| Frontend | React, TypeScript, Vite, Tailwind CSS, shadcn/ui |
| Backend | Python, FastAPI, Requests |
| Data sources | Public GitHub profile API, selected website responses; optional Sherlock integration |
| Tooling | ESLint, Vitest |

## Architecture

```mermaid
flowchart LR
  A[React interface] -->|POST /analyze| B[FastAPI backend]
  B --> C[Public profile signals]
  B --> D[Heuristic risk scoring]
  C --> D
  D --> E[Graph and risk indicators]
  E --> A
```

## Repository structure

```text
traceera-digital-compass/
├── Backend/
│   └── main.py        # FastAPI analysis endpoint
├── public/
├── src/
│   ├── components/    # Results, graph and interface components
│   ├── pages/         # Main analysis view
│   └── test/          # Frontend test files
├── package.json
└── vitest.config.ts
```

## Run locally

Prerequisites: Node.js and npm, Python 3, and an internet connection for public-source checks.

```bash
git clone https://github.com/IndiraKeerthana/traceera-digital-compass.git
cd traceera-digital-compass
npm ci
npm run dev
```

In another terminal, from the repository root:

```bash
cd Backend
python -m venv .venv
```

Activate the environment (`.venv\Scripts\activate.bat` on Windows CMD, `source .venv/bin/activate` on Linux/macOS), then:

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

The frontend calls `http://localhost:8000/analyze`. Sherlock is optional for the current flow; the integration expects a compatible `python -m sherlock` invocation and may need additional setup. These commands are based on source inspection rather than a fresh end-to-end run.

### Frontend checks

```bash
npm run build
npm run lint
npm test
```

Vitest includes a smoke test and regression checks for the illustrative exposure and score labels. Run the backend tests from `Backend/` with `python -m unittest discover -s . -p 'test_*.py' -v`. They mock public-source requests rather than querying live accounts.

## Privacy and responsible use

Only analyze accounts you own or have permission to assess. Use synthetic inputs for development and demonstrations. Do not treat a heuristic risk score as a diagnosis of someone's security or identity. Do not store or commit real user records, scan output, or credentials.

The development backend is not hardened for public deployment. Restrict CORS, validate inputs, review data retention and third-party requests, and review data retention before deployment. Local analysis databases and generated Python bytecode are excluded from the default branch and ignored going forward. Historical commits may still contain old local data.

## Next steps

- Replace simulated exposure indicators with verified, evidence-specific results.
- Improve account matching and error handling; the backend validates the username format before external checks.
- Expand backend coverage and make API URLs configurable.
- Explore optional, consent-based breach awareness and privacy reporting.

## Team

Built by Indira Keerthana and team as a hackathon project to explore practical digital privacy awareness.
