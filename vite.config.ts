import { defineConfig, loadEnv } from 'vite';
import react from '@vitejs/plugin-react';
export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, '.', '');
  const repositoryBase = env.VITE_BASE_PATH ?? (env.GITHUB_ACTIONS ? '/GraphFormer-XAI-Website/' : '/');
  return { base: repositoryBase, plugins: [react()] };
});
