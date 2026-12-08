type ResearchSection = { title: string; keywords: string[]; text: string };

export const offlineResearchSections: ResearchSection[] = [
  { title: 'Abstract and objectives', keywords: ['graphformer', 'objective', 'fraud', 'research'], text: 'GraphFormer-XAI+ combines graph structure, temporal context, causal attention, and an Adaptive Risk Fusion Module for explainable illicit-transaction detection research. The reported scope is 203,769 transactions, 234,355 relationships, 165 features, and 49 temporal steps.' },
  { title: 'Graph Neural Networks', keywords: ['gnn', 'gcn', 'graph', 'relationship', 'neighbour'], text: 'The graph component aggregates information from connected transactions so relational patterns can contribute to risk estimation. Aggregate graph evidence must not be confused with an individual transaction feature attribution.' },
  { title: 'Causal Transformer', keywords: ['transformer', 'causal', 'temporal', 'sequence'], text: 'The Causal Transformer models ordered transaction history while preserving chronological direction. Causal masking prevents later observations from explaining an earlier decision.' },
  { title: 'Adaptive Risk Fusion Module', keywords: ['arfm', 'fusion', 'weight', 'adaptive'], text: 'ARFM combines graph and temporal representations into a risk signal. The reported validation-set average weights are Graph 83.791% and Temporal 16.209%; these are aggregate statistics, not per-transaction attributions.' },
  { title: 'Elliptic dataset and evaluation', keywords: ['elliptic', 'dataset', 'bitcoin', 'chronological', 'train', 'validation', 'test'], text: 'The Elliptic dataset is a labelled Bitcoin transaction graph. Evaluation follows chronological partitions: training time steps 1–34, validation 35–41, and testing 42–49.' },
  { title: 'Model comparisons', keywords: ['random forest', 'xgboost', 'baseline', 'comparison', 'roc', 'precision'], text: 'Reported benchmark values include Random Forest precision 0.941, recall 0.468, F1 0.625, ROC-AUC 0.865, AP 0.549; XGBoost precision 0.874, recall 0.475, F1 0.616, ROC-AUC 0.864, AP 0.558; GraphFormer-XAI+ precision 0.1226, recall 0.3015, F1 0.1743, ROC-AUC 0.7721, AP 0.1068. Tree baselines may fit engineered tabular signals more directly, while GraphFormer-XAI+ prioritises relational, temporal, and explainable representation.' },
  { title: 'Confusion matrix', keywords: ['confusion', 'matrix', 'positive', 'negative'], text: 'The reported test confusion matrix is TN 7,553, FP 880, FN 285, and TP 123. False positives are licit cases flagged by the thresholded classifier; false negatives are illicit cases missed.' },
  { title: 'Explainable AI and Integrated Gradients', keywords: ['explainability', 'xai', 'integrated', 'gradients', 'attribution'], text: 'Integrated Gradients is a path-based attribution method that compares an input with a baseline and accumulates gradients along that path. The validation summary reports 50 samples, 128 integration steps, and a mean absolute completeness gap of 0.0000651. Individual attribution vectors are not available in this frontend.' },
  { title: 'Limitations and transaction investigations', keywords: ['limitation', 'future', 'transaction', 'selected', 'investigation'], text: 'The local repository has no camera-ready PDF, compatible checkpoint, preprocessing pipeline, or individual explanation artifacts. Transaction Lab and Graph Explorer therefore label deterministic records as illustrative_demo and never present them as trained-model inference.' },
];

const tokens = (value: string) => new Set(value.toLowerCase().match(/[a-z0-9]+/g) ?? []);

export function offlineResearchAnswer(question: string, context?: Record<string, unknown>) {
  const query = tokens(question);
  const ranked = offlineResearchSections.map((section, index) => {
    const sectionTokens = tokens(`${section.title} ${section.keywords.join(' ')} ${section.text}`);
    const keywordBoost = section.keywords.filter(keyword => query.has(keyword)).length * 2;
    const overlap = [...query].filter(token => sectionTokens.has(token)).length;
    return { section, score: keywordBoost + overlap, index };
  }).sort((a, b) => b.score - a.score || a.index - b.index).slice(0, 4);
  const selected = ranked.filter(item => item.score > 0);
  const sections = (selected.length ? selected : ranked).map(item => item.section);
  const answer = `**Offline research Q&A mode**\n\n${sections.map(section => `- ${section.text}`).join('\n')}\n\n${context?.selected_transaction ? `_Selected transaction context: ${String(context.selected_transaction)}. The available record is illustrative unless genuine artifacts are connected._` : ''}`;
  return { answer, mode: 'offline_retrieval' as const, provider_status: { configured: false, provider: null, model: null }, retrieved_sections: sections.map(section => section.title), note: 'Answered locally from the frontend research knowledge base; this is not live generative AI.' };
}
