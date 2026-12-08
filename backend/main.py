from __future__ import annotations

import hashlib
import json
import os
import urllib.request
from functools import lru_cache
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .knowledge_base import extractive_answer, retrieve

ROOT = Path(__file__).resolve().parents[1]
PAPER_METRICS = {
    "transactions": 203_769,
    "relationships": 234_355,
    "features": 165,
    "temporal_steps": 49,
    "roc_auc": 0.7721,
    "average_precision": 0.1068,
    "precision": 0.1226,
    "recall": 0.3015,
    "f1": 0.1743,
}
MODEL_BENCHMARKS = [
    {"model": "Random Forest", "precision": 0.941, "recall": 0.468, "f1": 0.625, "roc_auc": 0.865, "average_precision": 0.549},
    {"model": "XGBoost", "precision": 0.874, "recall": 0.475, "f1": 0.616, "roc_auc": 0.864, "average_precision": 0.558},
    {"model": "Logistic Regression", "precision": 0.177, "recall": 0.539, "f1": 0.266, "roc_auc": 0.837, "average_precision": 0.182},
    {"model": "GCN", "precision": 0.138, "recall": 0.287, "f1": 0.187, "roc_auc": 0.755, "average_precision": 0.146},
    {"model": "GraphFormer-XAI+", "precision": 0.1226, "recall": 0.3015, "f1": 0.1743, "roc_auc": 0.7721, "average_precision": 0.1068},
]
CONFUSION = {"tn": 7553, "fp": 880, "fn": 285, "tp": 123}


class AnalyzeRequest(BaseModel):
    transaction_id: str = Field(min_length=1, max_length=120)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    context: dict[str, Any] | None = None


@lru_cache(maxsize=1)
def discover_artifacts() -> dict[str, Any]:
    """Detect real artifacts without loading or retraining anything."""
    suffixes = {".pt", ".pth", ".ckpt", ".csv", ".parquet", ".npz", ".npy", ".pkl", ".pickle", ".json"}
    files: list[Path] = []
    for directory, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [name for name in dirnames if name not in {"node_modules", "dist", ".git", "__pycache__"}]
        files.extend(Path(directory) / name for name in filenames)
    ignored = {"package.json", "package-lock.json", "tsconfig.json", "tsconfig.app.json", "tsconfig.node.json"}
    artifacts = [p for p in files if p.suffix.lower() in suffixes and p.name.lower() not in ignored]
    checkpoints = [p for p in artifacts if p.suffix.lower() in {".pt", ".pth", ".ckpt"}]
    return {
        "mode": "recorded_research" if any("prediction" in p.stem.lower() for p in artifacts) else "illustrative_demo",
        "source": "repository artifact scan",
        "artifacts_found": len(artifacts),
        "checkpoints_found": len(checkpoints),
        "checkpoint_paths": [str(p.relative_to(ROOT)) for p in checkpoints],
        "inference_available": False,
        "note": "No dataset, checkpoint, preprocessing, or recorded prediction artifacts were found in the repository." if not artifacts else "Artifacts detected but no compatible inference adapter is configured.",
    }


def mode_info() -> dict[str, Any]:
    return discover_artifacts()


def stable_demo(transaction_id: str) -> dict[str, Any]:
    digest = hashlib.sha256(transaction_id.encode("utf-8")).digest()
    degree = 3 + digest[0] % 14
    timestep = 1 + digest[1] % PAPER_METRICS["temporal_steps"]
    risk = round(0.18 + (digest[2] / 255) * 0.58, 4)
    label = "illustrative illicit-like" if risk >= 0.5 else "illustrative licit-like"
    return {"transaction_id": transaction_id, "class": label, "timestep": timestep, "degree": degree, "risk_score": risk, "probability_supported": False}


def transaction_record(transaction_id: str) -> dict[str, Any]:
    result = stable_demo(transaction_id)
    neighbours = [f"TX-{(int.from_bytes(hashlib.sha1(f'{transaction_id}-{i}'.encode()).digest()[:4], 'big') % 900000) + 100000}" for i in range(1, 5)]
    return {**result, "mode": mode_info()["mode"], "prediction": None, "probability": None, "connected_transactions": neighbours, "available_features": ["class", "timestep", "degree"], "feature_note": "No transaction-level dataset is present; values are deterministic illustrative placeholders."}


app = FastAPI(title="GraphFormer-XAI+ API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {"status": "ok", "service": "graphformer-xai-backend", "data": mode_info()}


@app.get("/api/research/metrics")
def research_metrics() -> dict[str, Any]:
    return {"metrics": PAPER_METRICS, "benchmarks": MODEL_BENCHMARKS, "confusion_matrix": CONFUSION, "arfm": {"graph": 83.791, "temporal": 16.209}, "integrated_gradients": {"samples": 50, "steps": 128, "mean_absolute_completeness_gap": 0.0000651}, "data": mode_info()}


@app.get("/api/transactions")
def transactions(limit: int = Query(20, ge=1, le=100), search: str | None = None) -> dict[str, Any]:
    ids = ["TX-136295", "TX-731042", "TX-204911", "TX-882104", "TX-518230", "TX-441907", "TX-609218", "TX-790144"]
    if search:
        ids = [item for item in ids if search.lower() in item.lower()]
    rows = pd.DataFrame([transaction_record(item) for item in ids[:limit]])
    return {"items": rows.to_dict(orient="records"), "total": len(rows), "data": mode_info()}


@app.get("/api/transactions/{transaction_id}")
def transaction(transaction_id: str) -> dict[str, Any]:
    if not transaction_id.strip():
        raise HTTPException(status_code=400, detail="Transaction ID cannot be empty")
    return {"transaction": transaction_record(transaction_id.strip()), "data": mode_info()}


@app.get("/api/graph/{transaction_id}")
def graph(transaction_id: str) -> dict[str, Any]:
    root = transaction_record(transaction_id)["transaction_id"]
    ids = [root] + transaction_record(root)["connected_transactions"]
    nodes = [{"data": {"id": node, "label": node, "class": "selected" if node == root else ("illicit" if i == 2 else "licit"), "timestep": stable_demo(node)["timestep"]}} for i, node in enumerate(ids)]
    edges = [{"data": {"id": f"edge-{i}", "source": root, "target": node, "direction": "outbound"}} for i, node in enumerate(ids[1:], start=1)]
    return {"elements": {"nodes": nodes, "edges": edges}, "transaction_id": root, "data": mode_info(), "note": "Illustrative directed neighbourhood; no graph edge artifact is present in the repository."}


@app.post("/api/analyze")
def analyze(payload: AnalyzeRequest) -> dict[str, Any]:
    record = transaction_record(payload.transaction_id.strip())
    return {"analysis": {**record, "status": "demo_complete", "interpretation": "Deterministic illustrative demonstration; not trained-model inference.", "explanation": {"graph_weight": 83.791, "temporal_weight": 16.209}}, "data": mode_info()}


@app.get("/api/model/status")
def model_status() -> dict[str, Any]:
    info = mode_info()
    return {"status": "demo_ready", "model": "GraphFormer-XAI+", "inference_available": info["inference_available"], "data": info}


def provider_status() -> dict[str, Any]:
    return {"configured": bool(os.getenv("OPENAI_API_KEY")), "provider": "OpenAI-compatible" if os.getenv("OPENAI_API_KEY") else None, "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini") if os.getenv("OPENAI_API_KEY") else None}


def provider_answer(message: str, context_text: str, sections: list[str]) -> str | None:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    grounding = "\n\n".join(section.text for section in retrieve(message, 4))
    body = {"model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"), "temperature": 0.1, "messages": [{"role": "system", "content": "Answer only from the supplied GraphFormer-XAI+ research context. Do not invent citations, individual attributions, or unavailable transaction facts. If context is insufficient, say so.\n\n" + grounding + ("\n\nSelected application context:\n" + context_text if context_text else "")}, {"role": "user", "content": message}]}
    request = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=json.dumps(body).encode(), headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            payload = json.loads(response.read().decode())
        return payload["choices"][0]["message"]["content"]
    except Exception:
        return None


@app.post("/api/chat")
def chat(payload: ChatRequest) -> dict[str, Any]:
    message = payload.message.strip()
    context = payload.context or {}
    context_text = json.dumps(context, ensure_ascii=False) if context else ""
    sections = retrieve(message, 4)
    section_names = [section.title for section in sections]
    answer = provider_answer(message, context_text, section_names)
    mode = "provider" if answer else "offline_retrieval"
    if not answer:
        answer, extracted_names = extractive_answer(message, context_text)
        section_names = extracted_names or section_names
    return {"answer": answer, "mode": mode, "provider_status": provider_status(), "retrieved_sections": section_names, "context": context, "note": "Offline research Q&A mode; answers are grounded in the local research knowledge base." if mode == "offline_retrieval" else "Provider answer grounded with retrieved local research sections."}
