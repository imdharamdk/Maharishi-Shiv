# School Commerce + Dashboard (Phase 1)

This repository now contains the first implementation milestone for a combined:
- Android parent app (storefront + fee payment entry points)
- Staff dashboard (attendance + grades)
- Backend APIs for commerce, fee payments, attendance, and grades
- Netlify-compatible deployment for the web dashboard + API functions

## Project Structure

- `android-app/` — Kotlin + Jetpack Compose Android application shell
- `admin-web/` — Staff dashboard web UI (attendance/grades forms)
- `backend/` — Python backend service for local/API development
- `netlify/functions/` — Netlify serverless API implementation
- `docs/` — Delivery plan, deployment guide, and user manuals

## Features Implemented in this Phase

### Parent-facing
- Product listing endpoint for uniforms, books, tickets
- Checkout API with payment methods:
  - credit/debit card (`card`)
  - mobile wallet (`wallet`)
  - bank transfer (`bank_transfer`)
- Fee ledger endpoint + fee payment endpoint

### Staff-facing
- Attendance entry + review API and web form
- Grades entry + review API and web form

## Quick Start

### Netlify mode (requested)
```bash
npm install
npm run dev:netlify
```
Then open the local Netlify URL (typically `http://localhost:8888`).

### Python backend mode
```bash
cd backend
python -m app.server
```
Open `admin-web/index.html` after backend is running.

### Tests
```bash
cd backend
pytest
```

## Documentation
- Implementation plan: `docs/android-school-commerce-plan.md`
- Deployment guide: `docs/deployment-guide.md`
- Parent manual: `docs/user-manual-parent.md`
- Staff manual: `docs/user-manual-staff.md`
