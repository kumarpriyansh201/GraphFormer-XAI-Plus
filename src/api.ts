import { offlineResearchAnswer } from './offlineResearch';

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? import.meta.env.VITE_API_BASE ?? '';

export type BackendMode = { mode: string; inference_available: boolean; note?: string; artifacts_found?: number };
export type Transaction = { transaction_id: string; class: string; timestep: number; degree: number; risk_score: number; prediction?: string | null; probability?: number | null; connected_transactions: string[]; mode: string };
export type ChatResponse = { answer: string; mode: 'offline_retrieval' | 'provider'; provider_status: { configured: boolean; provider: string | null; model: string | null }; retrieved_sections: string[]; note: string };

async function request<T>(path: string, init?: RequestInit, timeoutMs = 5000): Promise<T> {
  if (!API_BASE) throw new Error('Backend is not configured; using offline mode.');
  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), timeoutMs);
  try {
    const response = await fetch(`${API_BASE}${path}`, { ...init, signal: controller.signal, headers: { 'Content-Type': 'application/json', ...(init?.headers ?? {}) } });
    if (!response.ok) throw new Error(`Backend returned ${response.status}`);
    return await response.json() as T;
  } finally { window.clearTimeout(timer); }
}

export const backendApi = {
  health: () => request<{ status: string; data: BackendMode }>('/health'),
  transactions: (search?: string) => request<{ items: Transaction[]; data: BackendMode }>(`/transactions${search ? `?search=${encodeURIComponent(search)}` : ''}`),
  transaction: (id: string) => request<{ transaction: Transaction; data: BackendMode }>(`/transactions/${encodeURIComponent(id)}`),
  graph: (id: string) => request<{ elements: { nodes: unknown[]; edges: unknown[] }; data: BackendMode; note: string }>(`/graph/${encodeURIComponent(id)}`),
  analyze: (id: string) => request<{ analysis: Transaction & { interpretation: string }; data: BackendMode }>('/analyze', { method: 'POST', body: JSON.stringify({ transaction_id: id }) }, 8000),
  modelStatus: () => request<{ status: string; data: BackendMode }>('/model/status'),
  chat: async (message: string, context?: Record<string, unknown>) => { try { return await request<ChatResponse>('/chat', { method: 'POST', body: JSON.stringify({ message, context }) }, 15000); } catch { return offlineResearchAnswer(message, context); } },
};

export const backendBase = API_BASE;
