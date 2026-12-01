# ML Mini Projects — 10 Basic to Intermediate Python/ML Projects

A collection of 10 self-contained Python/Machine Learning mini
projects spanning classification, regression, clustering, NLP, and
API-based data automation. Each project is independently runnable
with its own dataset, code, and documentation.

## Projects

| # | Project | Type | Dataset |
|---|---|---|---|
| 01 | [Iris Flower Classification](project-01-iris-classification/) | Classification | sklearn built-in |
| 02 | [Breast Cancer Diagnosis](project-02-breast-cancer-diagnosis/) | Classification | sklearn built-in |
| 03 | [Diabetes Progression Prediction](project-03-diabetes-prediction/) | Regression | sklearn built-in |
| 04 | [Handwritten Digit Recognition](project-04-digit-recognition/) | Classification | sklearn built-in |
| 05 | [Titanic Survival Prediction](project-05-titanic-survival/) | Classification + EDA | seaborn |
| 06 | [Restaurant Tips Prediction](project-06-tips-prediction/) | Regression | seaborn |
| 07 | [Penguin Species Classification](project-07-penguin-classification/) | Classification | seaborn |
| 08 | [Customer Segmentation](project-08-customer-segmentation/) | Clustering (Unsupervised) | synthetic |
| 09 | [Sentiment Analysis](project-09-sentiment-analysis/) | NLP / Text Classification | self-curated |
| 10 | [GitHub Repository Analyzer](project-10-github-analyzer/) | API / Data Automation | GitHub REST API |

## Repository Structure

```
ml-mini-projects/
├── project-01-iris-classification/
│   ├── main.py
│   ├── README.md
│   └── requirements.txt
├── project-02-breast-cancer-diagnosis/
│   ├── main.py
│   ├── README.md
│   └── requirements.txt
...
├── project-10-github-analyzer/
│   ├── main.py
│   ├── README.md
│   └── requirements.txt
└── README.md   (this file)
```

## How to Run Any Project

```bash
cd project-XX-name
pip install -r requirements.txt
python main.py
```

## Design Principles

- **Diversity:** Covers 5 classification, 2 regression, 1
  clustering, 1 NLP, and 1 API-automation project — representing
  the core problem types in applied ML
- **Zero manual dataset downloads:** All datasets are either
  bundled with scikit-learn, fetched automatically via seaborn, or
  self-curated within the script
- **Standalone & reproducible:** Every project runs independently
  with `python main.py` after installing its own requirements
- **Documented:** Each project includes a README with problem
  statement, dataset source, approach, and result

## Author
Kartikey Tiwari — M.Sc. Informatics, IIC, University of Delhi
