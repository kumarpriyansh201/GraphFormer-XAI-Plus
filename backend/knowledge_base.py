from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ResearchSection:
    title: str
    keywords: tuple[str, ...]
    text: str


SECTIONS = (
    ResearchSection("Abstract and objectives", ("graphformer", "objective", "fraud", "research"), "GraphFormer-XAI+ is a research prototype for explainable illicit-transaction detection on the Elliptic Bitcoin transaction graph. The work combines graph structure, temporal context, causal attention, and an Adaptive Risk Fusion Module (ARFM), with explanations intended to make model decisions auditable. The supplied research metrics report 203,769 transactions, 234,355 relationships, 165 features, and 49 temporal steps."),
    ResearchSection("Graph Neural Network", ("gnn", "gcn", "graph", "neighbour", "relationship"), "The graph component aggregates information from connected transactions. A transaction is represented together with its neighbourhood so that relational patterns can contribute to risk estimation. The dashboard distinguishes this aggregate graph-level evidence from any individual transaction feature attribution."),
    ResearchSection("Causal Transformer", ("transformer", "causal", "temporal", "sequence"), "The Causal Transformer models ordered transaction history while preserving chronological direction. Causal masking prevents later observations from being used to explain an earlier decision. Its role is to add temporal context to the graph representation."),
    ResearchSection("Adaptive Risk Fusion Module", ("arfm", "fusion", "weight", "adaptive"), "ARFM combines graph and temporal representations into a risk signal. The reported validation-set average weights are Graph 83.791% and Temporal 16.209%. These are aggregate validation statistics; they are not per-transaction feature attributions."),
    ResearchSection("Mathematical methodology", ("equation", "loss", "probability", "methodology", "formula"), "At a high level, the model encodes transaction features, aggregates graph context, encodes a causally ordered temporal sequence, and fuses the two risk representations. A binary fraud objective is evaluated with thresholded predictions and ranking metrics. The implementation must not infer unavailable per-feature coefficients from these aggregate results."),
    ResearchSection("Elliptic dataset", ("elliptic", "dataset", "bitcoin", "class", "feature"), "The Elliptic dataset is a labelled Bitcoin transaction graph used for illicit-transaction research. The supplied research summary reports 203,769 transactions, 234,355 relationships, 165 features, and 49 time steps. Labels are commonly discussed as illicit, licit, and unknown; this application does not claim unobserved fields are available in the local repository."),
    ResearchSection("Chronological evaluation", ("chronological", "train", "validation", "test", "split", "timestep"), "Evaluation follows time order rather than a random split. The documented partitions are training time steps 1–34, validation 35–41, and testing 42–49. Chronological evaluation is important because it reduces leakage from future graph activity."),
    ResearchSection("Model comparisons", ("random forest", "xgboost", "baseline", "comparison", "roc", "precision"), "The supplied benchmark values are: Random Forest precision 0.941, recall 0.468, F1 0.625, ROC-AUC 0.865, average precision 0.549; XGBoost precision 0.874, recall 0.475, F1 0.616, ROC-AUC 0.864, average precision 0.558; Logistic Regression precision 0.177, recall 0.539, F1 0.266, ROC-AUC 0.837, average precision 0.182; GCN precision 0.138, recall 0.287, F1 0.187, ROC-AUC 0.755, average precision 0.146; GraphFormer-XAI+ precision 0.1226, recall 0.3015, F1 0.1743, ROC-AUC 0.7721, average precision 0.1068. Tree baselines can be stronger here because tabular feature splits may fit the available engineered signals more directly, while the graph-temporal model prioritises relational and temporal representation plus explainability."),
    ResearchSection("Confusion matrix", ("confusion", "matrix", "true", "false", "positive", "negative"), "The reported test confusion matrix is TN 7,553, FP 880, FN 285, and TP 123. True negatives and true positives are correct classifications; false positives are licit cases flagged by the classifier; false negatives are illicit cases missed by the thresholded classifier."),
    ResearchSection("Explainable AI and Integrated Gradients", ("explainability", "xai", "integrated", "gradients", "attribution"), "The research uses explainability to expose model evidence. Integrated Gradients is a path-based attribution method that compares an input with a baseline and accumulates gradients along that path. The supplied validation summary reports 50 samples, 128 integration steps, and a mean absolute completeness gap of 0.0000651. No individual attribution vector is available in this repository, so the copilot must not invent one."),
    ResearchSection("Limitations and future work", ("limitation", "future", "work", "weakness"), "Important limitations are the absence of the camera-ready paper and original evaluation artifacts in this repository, the lack of a compatible checkpoint and preprocessing pipeline, and the resulting inability to provide genuine per-transaction inference locally. Future work should package reproducible preprocessing, checkpoints, calibrated probabilities, graph artifacts, and individual explanation outputs, then validate on later or external temporal periods."),
    ResearchSection("Transaction investigations", ("transaction", "investigation", "selected", "risk", "connected"), "Transaction Lab and Graph Explorer can inspect identifiers, class or timestep fields, connected nodes, and the current data mode. When no genuine dataset or checkpoint is present, the backend labels its deterministic records as illustrative_demo. Those records are useful for demonstrating interaction only and must not be described as trained-model predictions or real transaction observations."),
)


def _tokens(value: str) -> set[str]:
    return {token for token in re.findall(r"[a-z0-9]+", value.lower()) if len(token) > 2}


def retrieve(query: str, limit: int = 4) -> list[ResearchSection]:
    query_tokens = _tokens(query)
    ranked = []
    for index, section in enumerate(SECTIONS):
        section_tokens = _tokens(section.title + " " + " ".join(section.keywords) + " " + section.text)
        score = len(query_tokens & section_tokens) + 2 * len(query_tokens & set(section.keywords))
        ranked.append((score, -index, section))
    ranked.sort(reverse=True, key=lambda item: (item[0], item[1]))
    return [item[2] for item in ranked[:limit] if item[0] > 0] or list(SECTIONS[:limit])


def extractive_answer(query: str, context: str = "") -> tuple[str, list[str]]:
    sections = retrieve(query, 4)
    query_tokens = _tokens(query + " " + context)
    sentences = []
    for section in sections:
        for sentence in re.split(r"(?<=[.!?])\s+", section.text):
            score = len(query_tokens & _tokens(sentence))
            sentences.append((score, sentence, section.title))
    sentences.sort(key=lambda item: item[0], reverse=True)
    selected = []
    seen = set()
    for score, sentence, title in sentences:
        if sentence in seen:
            continue
        seen.add(sentence)
        selected.append((sentence, title))
        if len(selected) == 4:
            break
    answer = "**Offline research Q&A mode**\n\n" + "\n".join(f"- {sentence}" for sentence, _ in selected)
    if context:
        answer += "\n\n_Context is limited to the selected transaction fields supplied by the application; no individual feature attribution is available._"
    return answer, [title for _, title in selected]
