# MiniData — Intelligent Data Labeling Framework

A lightweight framework for manual labeling, model-assisted labeling and active learning.

## Goal

Understand how training datasets are created, validated and improved while minimizing human annotation effort.

## Layout

- `data/` — samples, datasets, loading, validation
- `annotation/` — labels, annotator, storage
- `preprocessing/` — transforms, normalization, augmentation
- `inference/` — model, predictor, confidence
- `active_learning/` — samplers and the learning loop
- `evaluation/` — metrics and benchmarks
- `examples/`, `tests/`

## Roadmap

1. Dataset management
2. Manual labeling
3. Preprocessing
4. Model-assisted labeling
5. Active learning strategies
6. Active learning pipeline
7. Evaluation (random vs. model-assisted vs. active learning)

## Conventions

Two-space indentation. Run tests with `pytest`.
