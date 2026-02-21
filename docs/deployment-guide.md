# Deployment Guide (Phase 1)

## Option A: Run locally with Python backend
1. `cd backend`
2. Run: `python -m app.server`
3. API will start on `http://localhost:8000`.
4. Open `admin-web/index.html` in your browser.

## Option B: Run via Netlify (requested)
This repo now supports running the web dashboard + API through Netlify Functions.

1. Install dependencies:
   - `npm install`
2. Start local Netlify dev server:
   - `npm run dev:netlify`
3. Open the local URL printed by Netlify CLI (usually `http://localhost:8888`).
4. API is served at `/.netlify/functions/api/*` and used automatically by `admin-web/script.js`.

## Deploy to Netlify cloud
1. Push this repository to GitHub.
2. In Netlify, create a new site from that repo.
3. Build settings are auto-detected from `netlify.toml`:
   - Publish directory: `admin-web`
   - Functions directory: `netlify/functions`
4. Deploy and verify:
   - `/.netlify/functions/api/health`
   - attendance/grades submissions from the dashboard.

## Android App
1. Open `android-app` in Android Studio (Giraffe+).
2. Sync Gradle and run on emulator/device.
3. Current build includes storefront, fee payment options, and staff module shell.

## Test Credentials / Sandbox Notes
- Payment processing is mocked in this phase.
- Supported methods in API: `card`, `wallet`, `bank_transfer`.
- Next milestone will plug in real payment gateway keys via environment variables.
