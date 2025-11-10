# Part 1 — Theoretical Understanding (40%)

## 1. Short Answer Questions

### Q1: Explain the primary differences between TensorFlow and PyTorch. When would you choose one over the other?

**Answer:**  
TensorFlow and PyTorch are two leading deep-learning frameworks. They differ mainly in execution model, usability, and deployment ecosystem.

- **Execution model & debugging**
  - *PyTorch*: dynamic (define-by-run) computation graph; very pythonic and easy to debug using standard Python tools.
  - *TensorFlow*: historically static (define-then-run) graphs; TensorFlow 2 uses eager execution by default and offers 	f.function to compile graphs.
- **Deployment & ecosystem**
  - *TensorFlow*: strong production tooling (TensorFlow Serving, TFLite, TF.js), good for cross-platform deployment.
  - *PyTorch*: research-first; deployment options (TorchScript, TorchServe, ONNX) have matured but TF still has broader production tooling.
- **Community & use cases**
  - *PyTorch* is preferred in research and rapid prototyping.
  - *TensorFlow* is widely used in industry and production workflows.

**When to choose:**  
- Choose **PyTorch** for research, experiments, quick prototyping, and when you want very transparent Python control.  
- Choose **TensorFlow** when you need robust production deployment, cross-platform models (mobile/web), or want to use the TensorFlow ecosystem.

---

### Q2: Describe two use cases for Jupyter Notebooks in AI development.

**Answer:**  
1. **Exploratory Data Analysis (EDA)** — interactive data inspection, plotting distributions, testing preprocessing steps, and iterating quickly while seeing inline plots and tables.  
2. **Prototyping & Documentation** — combine runnable code, explanations, and visualizations in one document for reproducible experiments and team sharing (teaching, code review, demos).

---

### Q3: How does spaCy enhance NLP tasks compared to basic Python string operations?

**Answer:**  
spaCy provides a production-grade NLP pipeline (tokenization, POS tagging, lemmatization, dependency parsing, pretrained NER) implemented in optimized Cython. Compared to raw string ops or regex:

- Accurate and context-aware tokenization (handles punctuation, contractions).
- Pretrained NER models extract entities (PERSON, ORG, PRODUCT) without manual regex.
- Fast processing for large corpora and easy extensibility (EntityRuler, custom components).
- Provides linguistic features (lemmas, POS, deps) for downstream tasks like classification and feature engineering.

---

## 2. Comparative Analysis: Scikit-learn vs TensorFlow

| Aspect | Scikit-learn | TensorFlow |
|---|---|---|
| **Target applications** | Classical ML (SVM, tree-based models, clustering) for structured/tabular data. | Deep learning (CNNs, RNNs, transformers) for images, text, and unstructured data. |
| **Ease for beginners** | Very beginner-friendly: consistent it()/predict() API and simple pipelines. | 	f.keras is accessible; raw TensorFlow has a steeper learning curve. |
| **Community support** | Mature, stable, excellent resources for classical ML and statistical models. | Massive ecosystem for deep learning, lots of pretrained models, deployment tools, and active community. |

**Summary:**  
Use **Scikit-learn** for classical machine learning and quick baselines on tabular data.  
Use **TensorFlow** for deep learning and when you plan to deploy at scale or to mobile/web.

---

*End of Part 1 — Theoretical Understanding.* 
