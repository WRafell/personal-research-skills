---
name: federated-learning
description: Implement and verify federated algorithms, client partitions, sampling, aggregation, evaluation, and communication accounting.
---

# Federated learning

Use the reference method, project trainer, and approved partition and evaluation
settings. Apply `research-engineering` and `experiment-management` for shared behavior.
Keep data client-local and communicate only the authorized method payload.

1. Trace client optimization, sampling, aggregation, and server updates. Reuse
   the round lifecycle and keep local computation and aggregation as distinct
   operations. Pass method settings explicitly. Preserve payload and state
   ownership. Weight by sample count for FedAvg; follow the selected algorithm
   for other methods and record deviations.
2. Record partition settings, per-client sizes, participation, seeds, client
   steps, and rounds. Keep held-out data separate. Isolate sampling and training
   RNG from evaluation, logging, and visualization. Distinguish independent,
   federated, and central training by actual communication and updates.
3. Preserve published consumer fields and metric semantics. For the existing
   classification contract, `f1` denotes macro-F1 and `auc` denotes macro
   one-vs-rest ROC-AUC from probabilities. Preserve required round and final
   fields; use the record schema's undefined value when a metric cannot be
   computed. Retrieval and other tasks use their designated metrics.
4. For payload, synchronization, or byte-count changes, check the project's
   logging contract, including `md_docs/fl_logging_checklist.md` and
   `scripts/analysis/check_logging_contract.py` where used. Record actual
   recipients and bytes. Version incompatible schema changes and keep older
   records readable.
5. Check a small multi-client round, weighting, payloads, global updates, RNG
   neutrality, and affected record consumers. Return the code, verified method
   behavior, and any unresolved deviation before changing scientific settings.
