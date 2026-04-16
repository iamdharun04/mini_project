# Emergency Department Priority Dashboard

This repository contains a Streamlit-based ED priority dashboard (`app.py`), a small Flask AI endpoint (`server.py`), and a FastAPI static server (`uvicorn_server.py`) to serve `app.html`.

This README explains how to push the project to GitHub and deploy the frontend on Vercel and the backend on Render (or similar).

## 1) Push to GitHub

From the project root run:

```bash
git init
git remote remove origin 2>/dev/null || true
git remote add origin https://github.com/iamdharun04/mini_project.git
git add .
git commit -m "Initial commit" || true
git branch -M main
git push -u origin main --force
```

If your GitHub repository requires authentication, follow Git instructions to set up an access token or SSH key.

## 2) Deploy static frontend to Vercel (recommended)

- The repository contains `app.html` (static). To deploy on Vercel:

1. Sign in to https://vercel.com and click "New Project" → "Import Git Repository" → select `mini_project`.
2. For a simple static site, Vercel will detect and publish the root. No build command needed.
3. Set environment variables (optional) under Project Settings → Environment Variables (e.g., `API_URL` pointing to your backend).
4. Deploy — the site will be available at `https://<project>.vercel.app/`.

If you want the frontend to call your Python backend, set `API_URL` to the externally hosted backend URL (see next section).

## 3) Host the backend (model) off-Vercel (Render / Railway / Fly)

Vercel is not suitable for heavy or long-running Python model servers. Recommended: Render or Railway.

Example (Render):

1. Create a new Web Service on Render.
2. Connect your GitHub repo `mini_project`.
3. Set the build command:

```
pip install -r requirements.txt
```

4. Set the start command:

```
uvicorn uvicorn_server:app --host 0.0.0.0 --port $PORT
```

5. Add required environment variables in Render (e.g., `GEMINI_API_KEY`, `GROQ_API_KEY`).

6. Deploy. Copy the service URL and set `API_URL` in the Vercel project to that URL.

## 4) Quick local run

Install dependencies in a virtualenv:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

- Run frontend HTML server:
```bash
uvicorn uvicorn_server:app --reload --port 8000
```

- Run Streamlit UI (if you want the Streamlit app):
```bash
streamlit run app.py
```

## 5) Notes
- Do NOT commit large model pickles (`ed_dss_model.pkl`) to public GitHub. Use private storage or host them on the backend host and load them from disk there.
- Keep API keys out of the repository — use environment variables.
