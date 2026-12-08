# GraphFormer-XAI+ Phase 5 Final Audit

## Completed features

- React/Vite/TypeScript research console with eight routed views.
- Dark/light theme toggle, responsive navigation, Cytoscape graph explorer, Recharts research charts, CSV/report exports, and research paper viewer state.
- Transaction Lab with backend/fallback states, local history, analysis progress, exportable report, and explicit `illustrative_demo` labelling.
- GraphFormer AI — Research Copilot with floating launcher, expandable drawer, dedicated page, local history, suggested questions, typing state, copy/clear controls, and offline retrieval mode.
- FastAPI research, transaction, graph, analysis, model-status, and chat endpoints.
- Homepage-accessible Guided Demo covering eight presentation steps with Next, Previous, progress, Finish, and Exit controls.
- README, Windows startup script, and this audit report.

## Test evidence

- `npm run build`: passed after Phase 5 UI changes; TypeScript compilation and Vite production bundling completed.
- VS Code diagnostics: no errors reported for `src/App.tsx`, `src/api.ts`, `backend/main.py`, or `backend/knowledge_base.py`.
- Backend syntax validation: `python -m py_compile backend/knowledge_base.py` passed; backend endpoint validation was previously run with FastAPI/Uvicorn.
- Chat validation: 15 research questions were exercised against offline retrieval, including ARFM, Elliptic, Transformer, confusion matrix, limitations, model comparison, metrics, and transaction context topics.
- Browser smoke evidence: the shared browser loaded `/console/assistant` and displayed the dedicated copilot page, offline mode label, suggested questions, chat input, copy action, clear action, navigation, and floating launcher.
- `npm run lint`: not available because the repository has no lint script or ESLint configuration; this is recorded as a tooling limitation rather than claimed as a pass.
- Copilot scroll regression fixed: constrained full/compact chat panel heights, added `min-height: 0` to the flex message area, and enabled contained touch scrolling. Mobile browser verification measured a 620px full panel with an independently scrollable message area and a 430px compact drawer.

## Verified routes

- `/`
- `/console/overview`
- `/console/analyzer`
- `/console/graph`
- `/console/explain`
- `/console/performance`
- `/console/dataset`
- `/console/research`
- `/console/assistant`

## Actual working functionality

- Client-side routing and navigation.
- Responsive console layout and mobile navigation controls.
- Research charts and interactive architecture panels.
- Local CSV/report downloads implemented by the existing Phase 2/3 views.
- Cytoscape node selection, filtering, fit/reset, fullscreen state, and graph fallback.
- Offline copilot retrieval and local conversation persistence.
- Optional backend provider status without exposing credentials in the frontend.
- Guided presentation flow and route changes.

## Demo-only functionality

- Transaction records, neighbourhood edges, risk scores, and analysis results when genuine artifacts are absent are deterministic illustrative demonstrations.
- No individual feature attribution is shown as a research result.
- No trained-model inference or recorded prediction mode is active in the supplied repository.

## Pending limitations

- The camera-ready PDF and original evaluation artifacts are not present in the repository; the paper viewer remains in its honest missing-artifact state.
- No compatible checkpoint, preprocessing pipeline, dataset export, graph edge artifact, or individual Integrated Gradients output was found.
- The optional provider path requires a backend environment variable and network access; offline retrieval is the default.
- No automated Playwright test suite or ESLint configuration existed in the project, so browser and static diagnostics were used for the available validation surface.

## Startup commands

```powershell
npm install
python -m pip install -r requirements.txt
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
npm run dev
```

Or run [start.bat](./start.bat) on Windows.

## ETP demonstration checklist

1. Start frontend and backend; confirm `/api/health` is reachable.
2. Open the homepage and click **Start Guided Demo**.
3. Explain the dataset counts and chronological split.
4. Click architecture stages and explain ARFM aggregate weights.
5. Open Transaction Lab and point out the `illustrative_demo` label.
6. Explore the directed graph, node selection, filter, reset, and fullscreen controls.
7. Show model comparison, confusion matrix, and explainability panels.
8. Ask the copilot a research question and show the offline mode label plus grounded sections.
9. Demonstrate theme switching and mobile navigation.
10. State clearly that genuine inference requires the missing dataset/checkpoint artifacts.

## Phase 6 deployment readiness evidence

- HashRouter verified on local preview with hash routes such as `#/console/assistant`.
- GitHub Pages build verified with `VITE_BASE_PATH=/GraphFormer-XAI-Website/`; generated `dist/index.html` references `/GraphFormer-XAI-Website/assets/...`.
- Static root preview verified with the backend unavailable: the offline assistant answered a research question and displayed grounded section metadata.
- Optional backend setting is now `VITE_API_BASE_URL`; blank configuration immediately selects client-side offline mode.
- Added `.github/workflows/deploy.yml`, `.env.example`, `.gitignore`, and `DEPLOYMENT.md`.
- No public deployment is claimed because no GitHub repository or Pages URL was supplied for external verification.
