export const researchMetrics = {
  transactions: 203769,
  relationships: 234355,
  features: 165,
  temporalSteps: 49,
  rocAuc: 0.7721,
  averagePrecision: 0.1068,
  precision: 0.1226,
  recall: 0.3015,
  f1: 0.1743,
  arfm: { graph: 83.791, temporal: 16.209 },
  integratedGradients: { samples: 50, steps: 128, meanAbsoluteCompletenessGap: 0.0000651 },
} as const;

export const modelBenchmarks = [
  { model: 'Random Forest', precision: 0.941, recall: 0.468, f1: 0.625, rocAuc: 0.865, averagePrecision: 0.549 },
  { model: 'XGBoost', precision: 0.874, recall: 0.475, f1: 0.616, rocAuc: 0.864, averagePrecision: 0.558 },
  { model: 'Logistic Regression', precision: 0.177, recall: 0.539, f1: 0.266, rocAuc: 0.837, averagePrecision: 0.182 },
  { model: 'GCN', precision: 0.138, recall: 0.287, f1: 0.187, rocAuc: 0.755, averagePrecision: 0.146 },
  { model: 'GraphFormer-XAI+', precision: 0.1226, recall: 0.3015, f1: 0.1743, rocAuc: 0.7721, averagePrecision: 0.1068 },
] as const;

export const classDistribution = [
  { name: 'Unknown', value: 157205, color: '#6d8bff' },
  { name: 'Licit', value: 42019, color: '#59dfd1' },
  { name: 'Illicit', value: 4545, color: '#ff7188' },
] as const;

export const partitions = [
  { split: 'Training', steps: '1–34', labelled: 29894, illicit: 3462, width: 72 },
  { split: 'Validation', steps: '35–41', labelled: 7829, illicit: 675, width: 16 },
  { split: 'Test', steps: '42–49', labelled: 8841, illicit: 408, width: 21 },
] as const;

export const confusionMatrix = [
  { actual: 'Licit', predicted: 'Licit', value: 7553, kind: 'tn' },
  { actual: 'Licit', predicted: 'Illicit', value: 880, kind: 'fp' },
  { actual: 'Illicit', predicted: 'Licit', value: 285, kind: 'fn' },
  { actual: 'Illicit', predicted: 'Illicit', value: 123, kind: 'tp' },
] as const;

export const architectureStages = [
  { id: 'features', title: 'Transaction Features', description: 'Encode 165 numerical transaction signals into a structured input representation.' },
  { id: 'gnn', title: 'Graph Neural Network', description: 'Aggregate information from connected transactions with graph representation learning.' },
  { id: 'transformer', title: 'Causal Transformer', description: 'Model chronological context while respecting the temporal direction of the data.' },
  { id: 'arfm', title: 'Adaptive Risk Fusion Module', description: 'Learn how graph and temporal evidence should be weighted for the decision.' },
  { id: 'prediction', title: 'Fraud Prediction', description: 'Produce a class score for the labelled fraud-detection task.' },
  { id: 'explainability', title: 'Explainability', description: 'Use Integrated Gradients to inspect attribution evidence for a prediction.' },
] as const;

export const metricDefinitions: Record<string, string> = {
  'ROC-AUC': 'Area under the receiver operating characteristic curve; measures ranking quality across thresholds.',
  'Average Precision': 'Area under the precision-recall curve; useful when the positive class is rare.',
  Precision: 'The proportion of predicted illicit transactions that are illicit.',
  Recall: 'The proportion of illicit transactions recovered by the model.',
  'F1-score': 'The harmonic mean of precision and recall.',
};
