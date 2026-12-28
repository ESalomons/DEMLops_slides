---
deck: DEM · Week 5 — MLflow & Experiment Tracking
agenda: org=Organization | p1=Part 1 · Experiment tracking | p2=Part 2 · Evaluation metrics | p3=Part 3 · Tools & MLflow | as=Next weeks
---

<!-- =====================================================================
  Week 5 slides. Build: python deck/build.py week5 --watch
  Format cheat sheet: deck/README.md
  ===================================================================== -->

---
style: green
---
::: cover
bg: pipes
kicker: Week 5
logo: bottom-left
image: assets/logo-mlflow.png

# Data Engineering<br>& MLOps

Experiment tracking with MLflow {.lead}
:::

Notes:
[Draft] Welcome to the final lecture week! Today we cover experiment tracking with MLflow, evaluation metrics, and what comes next for the final assignment.

---
section: org
---
## Today

::: row
::: col 3
After this lesson you can… {.kicker}

::: steps
explain why **code and data versioning** aren't enough for ML reproducibility
describe what **experiment tracking** logs: parameters, metrics, metadata, artifacts
read a **confusion matrix** and compute **accuracy, precision, recall and F1**
compare **MLflow**, **TensorBoard** and **Weights & Biases**
:::
:::
::: col 2 card flat
Agenda {.kicker}

::: agenda
:::
:::
:::

Notes:
[Draft] Read the goals out loud; we revisit them on the takeaways slide near the end.

---
---
## Machine learning pipeline

![[diagrams/ml-pipeline.svg]]

Notes:
(Original notes)
Ingestion: data is processed into a format that the following components can digest
Validation focuses on checking that the statistics of the new data are as expected (e.g., the range, number of categories, and distribution of categories). If not, it should alert the data scientist in case of anomalies
Preprocessing: conversion of inputs

[Draft] Today we focus on model training, tuning and analysis — tracking every run so you can compare and reproduce results.

---
section: p1
style: green
---
::: cover
kicker: Part 1
logo: below

# Experiment tracking

Why logging runs matters for reproducibility {.lead}
:::

Notes:
[Draft] Part 1: the problem of forgotten experiments, and how tracking ties code, data and models together.

---
---
## The problem

::: row middle
::: col 2
- A model was trained — the results **looked great**
- Weeks later, someone asks: *"which hyperparameters did you use?"*
- You search… but **cannot remember**
- No notes, no log, **no reproducibility**
:::
::: col 3
![[diagrams/repro-gap.svg]]
:::
:::

Notes:
[Draft] A saved `.pkl` file without its parameters, data version, git commit and metrics cannot be trusted or reproduced.

---
---
## Hyperparameter example: SVM

**Support Vector Machine (SVM)** — a single model already has many knobs: {.lead}

```python
sklearn.svm.SVC(C=1.0, kernel='rbf', degree=3, gamma='scale',
                coef0=0.0, class_weight=None, max_iter=-1, ...)
```

- **`kernel`** (`rbf`, `linear`, `poly`) · **`C`** (regularisation) · **`gamma`** (influence) · **`degree`** (`poly`)

![[diagrams/svm-kernels.svg|mt-s]]

Notes:
(Original notes) C: Regularization: prevent overfitting.
[Draft] Changing just one parameter completely shifts the decision boundary — that's why manual notes quickly fall apart.

---
---
## Traceability across code, data & model

::: row middle
::: col 2
Experiment tracking gives you **traceability**, just like data versioning does. {.lead}

- Every experiment links an exact **code** commit, **data** version and **model** artifact
- Click 1: **Experiment 1** (`1.1 · 2.0 · 1.0`)
- Click 2: **Experiment 2** (`3.0 · 3.0 · 2.0`)
:::
::: col 3
![[diagrams/versioning-pillars.svg]]
:::
:::

Notes:
[Draft] Click 1: Experiment 1 links code 1.1, data 2.0 and model 1.0. Click 2: Experiment 2 links code 3.0, data 3.0 and model 2.0.

---
---
## Git vs DVC vs experiment tracking

::: cards 3 big mt-l
- kicker: Git
  ### Code versioning
  Scripts, notebooks, pipeline code and configuration
- kicker: DVC
  ### Data versioning
  Datasets, preprocessed files and output files
- kicker: Experiment tracking
  ### Runs & results
  Hyperparameters, metrics, metadata and artifacts
:::

Together they enable **full reproducibility**. {.lead .mt-l}

Notes:
[Draft] Each tool owns one piece of the puzzle — you need all three to reproduce an ML experiment reliably.

---
---
## What is ML experiment tracking?

::: steps
Log the **parameters** used to create each model
Log the **metrics** of each model
Log additional **metadata** for each model (notes, tags, environment)
Log the **artifacts** generated (model weights, PNG plots, confusion matrix, data files)
**Search and filter** runs by metric, parameters or metadata
:::

Notes:
[Draft] Think of experiment tracking as a searchable lab notebook that fills itself in automatically during training.

---
section: p2
style: green
---
::: cover
kicker: Part 2
logo: below

# Evaluation metrics

Measuring predictive performance properly {.lead}
:::

Notes:
[Draft] Part 2: once you log metrics, which metrics should you actually trust?

---
---
## Metrics for performance evaluation

::: row middle
::: col 2
- Focus on the **predictive capability** of a model
- Rather than training speed, scalability, etc.
- Start with the **confusion matrix**:
  - `a`: **TP** (true positive)
  - `b`: **FN** (false negative) — *Type II error*
  - `c`: **FP** (false positive) — *Type I error*
  - `d`: **TN** (true negative)
:::
::: col 3
![[diagrams/confusion-matrix.svg]]
:::
:::

Notes:
[Draft] FP and FN are also called Type I error (false alarm) and Type II error (missed detection).

---
---
## Accuracy — and its limitation

::: box card flat mt-s
Most widely-used metric {.kicker}

`Accuracy  =  (TP + TN) / (TP + TN + FP + FN)` {.lead}
:::

::: box card mt-m
Example: 2-class imbalanced problem {.kicker}

- Class 0 examples: **9,990**
- Class 1 examples: **10**
- A dummy model that predicts **always class 0** gets `9990 / 10000` = **99.9% accuracy**!
- Completely misleading: it detects **zero** class 1 examples.
:::

Notes:
[Draft] Ask students for real-world imbalanced problems: fraud detection, rare disease screening, equipment failure prediction.

---
---
## Cost-sensitive measures

::: cards 3 big mt-l
- kicker: Precision (column)
  ### How many predicted positives are right?
  `TP / (TP + FP)` {.mt-s}

  Fraction of the **predicted class** that is correct. {.small}
- kicker: Recall (row)
  ### How many actual positives are found?
  `TP / (TP + FN)` {.mt-s}

  Fraction of the **actual class** predicted correctly. {.small}
- kicker: F1 score
  ### Harmonic mean
  `2 × (P × R) / (P + R)` {.mt-s}

  Balances precision and recall in one number. {.small}
:::

Multi-class extension: compute per-class precision / recall / F1, then average (**Macro F1 score**). {.lead .mt-l}

Notes:
[Draft] Precision penalises false positives; recall penalises false negatives. Macro F1 treats every class equally regardless of size.

---
section: p3
style: green
---
::: cover
kicker: Part 3
logo: below
image: assets/logo-mlflow.png

# Tools & MLflow

Experiment tracking frameworks & integrations {.lead}
:::

Notes:
[Draft] Part 3: popular experiment tracking tools and how ML libraries connect to them.

---
---
## Experiment tracking frameworks

::: cards 3 big mt-l
- kicker: TensorFlow toolkit
  ### TensorBoard
  Visualisation and tracking toolkit built for TensorFlow — loss curves, graphs and histograms.
- kicker: Open source · this course
  logo: assets/logo-mlflow.png
  class: outline
  ### MLflow
  Open-source platform for logging runs, comparing metrics, storing artifacts and managing models.
- kicker: Hosted collaboration
  ### Weights & Biases
  Cloud-first experiment tracking (W&B) with rich dashboards, sweeps and team collaboration.
:::

Notes:
[Draft] We use MLflow in DEM because it is open source, self-hostable alongside RustFS/DVC, and works with any ML library.

---
---
## Built-in library integrations

Many ML libraries log directly to experiment trackers with minimal code: {.lead}

::: cards 2 mt-l
- kicker: PyTorch Lightning
  ### Loggers built in
  Logs directly to **TensorBoard**, **MLflow**, **Weights & Biases** and **Neptune**.
- kicker: Keras
  ### Callbacks
  Easy coupling to **TensorBoard**, **MLflow** and **W&B** through training callbacks.
- kicker: Catalyst
  ### PyTorch framework
  Experiment-tracking callbacks for structured deep learning runs.
- kicker: fast.ai
  ### High-level PyTorch
  Integrates with W&B, TensorBoard and MLflow callbacks out of the box.
:::

Notes:
[Draft] You rarely need to reinvent logging from scratch — check your training framework's built-in MLflow logger or callback first.

---
style: tint
---
Quick check {.kicker}

## Test yourself

::: cards 3 quiz
- num: 1
  answer: → Parameters, metrics, metadata, artifacts
  Besides code (Git) and data (DVC), what does **experiment tracking** record for each run?
- num: 2
  answer: → Precision / Recall / F1
  Your dataset has **99.9%** class 0 and **0.1%** class 1. Which metrics should you log instead of relying on accuracy?
- num: 3
  answer: → Macro F1
  How do you average per-class F1 scores so that **small classes** count just as much as large ones?
:::

Notes:
[Draft] One minute in pairs, then reveal one answer per click.
1: Parameters (hyperparameters), metrics, metadata (tags/notes), and artifacts (model weights, plots).
2: Precision, recall and F1 (or per-class metrics), since accuracy rewards predicting the majority class.
3: Macro F1 — the unweighted mean across all classes.

---
---
## Key takeaways

::: steps 2
**Git** versions code, **DVC** versions data, **MLflow** tracks experiments
Log **parameters, metrics, metadata and artifacts** for every training run
Start evaluation with the **confusion matrix** (TP, FN, FP, TN)
**Accuracy** can mislead badly on imbalanced datasets
Use **precision, recall and F1** (and **Macro F1** for multi-class)
Frameworks like **PyTorch Lightning** and **Keras** integrate natively with MLflow
:::

Notes:
[Draft] Go back to slide 2's learning goals and wrap up the lecture series.

---
---
## Further reading

::: cards 2 mt-l
- kicker: Comparison
  ### [Comparison of MLOps tools](https://www.zenml.io/blog/neptune-ai-alternatives)
  Overview of tracking platforms & alternatives {.small}
- kicker: Docs
  ### [Learn MLflow](https://mlflow.org/docs/latest/ml/)
  Official MLflow ML documentation {.small}
- kicker: Tutorial
  ### [MLflow quickstart](https://mlflow.org/docs/latest/ml/tracking/quickstart/)
  Log your first parameters, metrics and models {.small}
- kicker: Guide
  ### [Micro, macro & weighted F1](https://towardsdatascience.com/micro-macro-weighted-averages-of-f1-score-clearly-explained-b603420b292f/)
  Averaging precision, recall and F1 clearly explained {.small}
:::

Notes:
[Draft] All four links come from the original Week 5 Further reading slide.

---
section: as
---
## Next weeks

::: cards 2 big mt-l
- kicker: Weeks 1.6 & 1.7
  ### Scheduled classes
  - **No new presentations**
  - Signing off homework assignments
  - Guidance & working on the **final assignment**
- kicker: End of week 1.8
  class: outline
  ### Final assignment
  - Deadline: **end of week 1.8**
  - Only groups that submit in time are invited to demonstrate / explain their solution for a final grade
  - Demonstrations / assessments: **15 min** (week 2.1?)
:::

Full instructions on **Brightspace**. {.lead .mt-l}

Notes:
[Draft] Keep the question mark on week 2.1 until the assessment schedule is confirmed.

---
style: green
---
::: cover
logo: top-right

# Questions? {.huge}

::: box next-week
End of lectures {.kicker}

Good luck with the final assignment!
:::
:::

Notes:
[Draft] Questions! Thank students for the course and remind them where to get help during weeks 1.6 and 1.7.
