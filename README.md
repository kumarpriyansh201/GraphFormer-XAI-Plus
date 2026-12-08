# GraphFormer-XAI+ Intelligence Console

GraphFormer-XAI+ is a public research application for presenting graph-temporal fraud detection research, benchmark results, explainability evidence, transaction investigation workflows, and a grounded research copilot.

## Technology stack

- React 18, Vite, TypeScript, React Router
- Tailwind CSS, Framer Motion, Lucide React
- Recharts for research charts and Cytoscape.js for graph exploration
- FastAPI, Pydantic, Pandas, and NumPy for the lightweight backend

## Architecture

The frontend is a Vite single-page application. `src/data.ts` centralizes research constants; `src/api.ts` contains the backend client; `src/App.tsx` contains the routed public console and interaction views. `backend/main.py` exposes research, transaction, graph, analysis, model-status, and chat routes. `backend/knowledge_base.py` provides local keyword-ranked research retrieval.

## Installation and startup

```powershell
npm install
python -m pip install -r requirements.txt
```

Start the frontend:

```powershell
npm run dev
```

Start the backend in a second terminal:

```powershell
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

On Windows, [start.bat](./start.bat) launches both processes in separate command windows. The frontend defaults to `http://127.0.0.1:8000/api`; set `VITE_API_BASE` to override it.

## Backend API

- `GET /api/health`
- `GET /api/research/metrics`
- `GET /api/transactions?search=...`
- `GET /api/transactions/{id}`
- `GET /api/graph/{id}`
- `POST /api/analyze` with `{ "transaction_id": "TX-136295" }`
- `GET /api/model/status`
- `POST /api/chat` with `{ "message": "How does ARFM work?", "context": {} }`

## Data and model requirements

The backend scans for compatible dataset, checkpoint, preprocessing, prediction, and graph artifacts. The current repository does not include those genuine artifacts, so transaction and graph records are explicitly deterministic `illustrative_demo` records. They are never described as trained-model inference.

## AI assistant configuration

Without credentials, GraphFormer AI runs in clearly labelled offline research Q&A mode using local keyword-ranked extractive retrieval. An optional OpenAI-compatible provider can be enabled only on the backend:

```powershell
$env:OPENAI_API_KEY="your-key"
$env:OPENAI_MODEL="gpt-4o-mini"
```

The key is never sent to or bundled into frontend code. Provider answers remain grounded by retrieved local research sections.

## Demonstration

Open the homepage and use **Start Guided Demo**. The flow covers introduction, dataset, architecture, transaction investigation, graph exploration, explainability, performance, and the research copilot. The floating copilot button is available throughout the application.

## Current limitations

The camera-ready PDF, compatible trained checkpoint, preprocessing pipeline, original graph files, and individual attribution artifacts were not present in the supplied repository. The paper viewer therefore reports a missing artifact state until the PDF is added at `public/research/graphformer-xai-camera-ready.pdf`. No unsupported individual feature attributions or live transaction predictions are fabricated.

## GitHub Pages deployment

The frontend uses `HashRouter`, so direct navigation and refreshes work on GitHub Pages. Vite uses `/GraphFormer-XAI-Website/` automatically in GitHub Actions; set `VITE_BASE_PATH` if the repository has a different name. GitHub Actions deploys on pushes to `main` using `.github/workflows/deploy.yml`.

The static deployment does not require FastAPI. When `VITE_API_BASE_URL` is blank or unreachable, the app uses offline research retrieval and clearly labelled illustrative transaction/graph data. See [DEPLOYMENT.md](./DEPLOYMENT.md) for the exact repository and Pages setup steps.
