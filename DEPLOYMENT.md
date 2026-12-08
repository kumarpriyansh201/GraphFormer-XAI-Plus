# GitHub Pages deployment

## Repository setup

1. Create a GitHub repository. The workflow derives the repository name automatically for the Vite base path.
2. Keep the repository public if the site should be publicly accessible.
3. Do not commit `.env`, credentials, datasets, checkpoints, virtual environments, `node_modules`, or generated `dist` output. The repository `.gitignore` excludes these items.
4. Add the camera-ready PDF at `public/research/graphformer-xai-camera-ready.pdf` only if you have permission to publish it.

## Git commands

```powershell
git init
git add .
git commit -m "Prepare GraphFormer-XAI+ for GitHub Pages"
git branch -M main
git remote add origin https://github.com/<OWNER>/<REPOSITORY>.git
git push -u origin main
```

## GitHub Pages configuration

1. Open **Settings → Pages** in the repository.
2. Under **Build and deployment**, choose **GitHub Actions**.
3. Push to `main` or manually run the deployment workflow in the Actions tab.
4. Wait for the `deploy` job to publish the Pages URL.

## Local production verification

Set `VITE_BASE_PATH=/GraphFormer-XAI-Website/`, then run `npm run build` and `npm run preview -- --host 127.0.0.1`. Open `http://127.0.0.1:4173/GraphFormer-XAI-Website/#/console/assistant`.

The site uses `HashRouter`, so refreshes and direct internal links do not require server-side rewrites.

## Optional backend integration

GitHub Pages only hosts the static frontend. The frontend works without FastAPI when `VITE_API_BASE_URL` is blank. To connect a separately hosted backend, configure a GitHub Actions repository variable named `VITE_API_BASE_URL` with a public HTTPS API base such as `https://api.example.com/api`. Never place provider keys in `VITE_*` variables or frontend source; Vite embeds frontend environment values into the public bundle.

## Troubleshooting

- **Blank page or missing assets:** verify `VITE_BASE_PATH=/<repository-name>/` and rerun the workflow.
- **Refresh gives a route error:** use the hash URL form `/#/console/overview`.
- **Assistant cannot reach FastAPI:** expected on a static-only deployment unless `VITE_API_BASE_URL` points to a reachable HTTPS backend. Offline research Q&A should still work.
- **Paper viewer says unavailable:** add the permitted PDF under `public/research/` and rebuild.
- **Workflow cannot deploy:** confirm Pages is set to **GitHub Actions** and workflow permissions include `pages: write` and `id-token: write`.

## No false deployment claim

This file prepares deployment; it does not claim that a public GitHub Pages URL is live. Deployment is complete only after the GitHub Actions job succeeds and the generated Pages URL is opened and smoke-tested.
