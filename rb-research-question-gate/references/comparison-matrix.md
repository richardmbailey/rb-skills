# Comparing a proposed method with prior work

Use the same columns for the proposal and its nearest priors. Add timing, granularity, scale, overlap, and confidence only when they change the decision. Base the novelty judgment on the actual combination of dimensions.

| Source | Signal and timing | Actuator and granularity | Regime and scale | Evaluation target and baselines | Relation and consequence |
| --- | --- | --- | --- | --- | --- |
| Illustrative proposal | Per-example training loss before an update | Reweight samples in the next batch | Fine-tuning | Held-out accuracy against uniform weighting and an established reweighting method | Claimed contribution to evaluate |
| Hypothetical prior | Batch-average loss after an update | Change the global learning rate | Pretraining | Training stability against a fixed schedule | Adjacent. Its mechanism and evaluation differ. Search for work matching the proposal's actual combination. |

For machine-learning research, possible signals include loss, confidence, entropy, internal state, gradients, optimizer state, metadata, labels, or environment feedback. Actuators include reweighting samples, tokens, or loss terms, changing a schedule or per-group multiplier, modifying the architecture or regularizer, and selecting or filtering data.

Regimes include pretraining, continued training, fine-tuning, reinforcement learning and post-training, inference, test-time adaptation, offline analysis, and deployment. Suitable comparisons can include a simple heuristic, established algorithm, learned controller, recent benchmark leader, ablation, or matched control. Pick baselines that could actually falsify the claim.
