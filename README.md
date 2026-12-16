# TANGLEX

### Tamil-English Code-Mixed Language Intelligence Platform



TANGLEX is an NLP research project focused on understanding Tamil-English code-mixed communication (Tanglish), particularly informal messages written using Romanized Tamil and English.



The project investigates sentiment classification, linguistic variation, and the challenges faced by traditional machine learning and multilingual transformer models when processing code-mixed text.



## 1. Project Objectives



- Develop sentiment classification for Tanglish text.

- Study informal Romanized Tamil spelling variations.

- Compare traditional machine learning and transformer-based models.

- Investigate intent and emotion classification.

- Explore model robustness and explainability.

- Develop an interactive Tanglish analysis platform.



## 2. Dataset



The project currently uses the TamilSentiMix dataset.



**Dataset source:** \[UCI Machine Learning Repository – TamilSentiMix](https://archive.ics.uci.edu/dataset/845/tamilsentimix)



**DOI:** 10.24432/C5TW4T



### Dataset preprocessing



| Description | Samples |

|---|---:|

| Original dataset | 15,744 |

| Excluded sentiment categories | 1,347 |

| Conflicting-label rows removed | 61 |

| Additional duplicate rows removed | 113 |

| Final cleaned dataset | 14,223 |



### Final sentiment distribution



| Sentiment | Samples |

|---|---:|

| Positive | 10,422 |

| Negative | 2,025 |

| Mixed\_feelings | 1,776 |

| **Total** | **14,223** |



The cleaned dataset contains three sentiment classes and no duplicate text entries.



### Dataset splits



| Split | Samples |

|---|---:|

| Training | 9,955 |

| Validation | 2,132 |

| Testing | 2,136 |

| **Total** | **14,223** |



## 3. Machine Learning Experiments



The project evaluates traditional machine learning approaches and multilingual transformer models.



### Models evaluated



- TF-IDF Logistic Regression

- TF-IDF SVM

- Character-level TF-IDF

- Combined TF-IDF

- Weighted TF-IDF

- MuRIL (`google/muril-base-cased`)



### Test-set model comparison



| Model | Accuracy | Macro-F1 |

|---|---:|---:|

| Character TF-IDF | 62.87% | **47.66%** |

| Weighted TF-IDF | **71.72%** | 46.61% |

| Auto-weighted TF-IDF | 64.14% | 46.29% |

| Combined TF-IDF | 64.14% | 46.29% |

| SVM TF-IDF | 69.71% | 45.66% |

| Logistic Regression TF-IDF | 60.53% | 45.08% |

| MuRIL | 63.48% | 37.21% |



**Key observation:**



Character-level TF-IDF achieved the highest Macro-F1 among the evaluated models, while weighted TF-IDF achieved the highest accuracy.



MuRIL struggled to identify the Mixed\_feelings class in the current experiment. This highlights the challenges of class imbalance and contextual ambiguity in Tanglish sentiment classification.



These results represent the current experiments and are not claims of universal model superiority.



## 4. Technology Stack



- **Programming Language:** Python

- **Data Processing:** Pandas, NumPy

- **Machine Learning:** Scikit-learn

- **Deep Learning:** PyTorch

- **NLP:** Hugging Face Transformers

- **Pretrained Model:** MuRIL

- **Development Environment:** Python Virtual Environment



## 5. Project Structure



```text

TANGLEX/

│

├── backend/

├── frontend/

│

├── dataset/

│   ├── raw/

│   ├── processed/

│   ├── annotated/

│   ├── clean\_dataset.py

│   ├── explore\_dataset.py

│   └── split\_dataset.py

│

├── evaluation/

│   └── results/

│

├── models/

│

├── notebooks/

│

├── research/

│   ├── documentation/

│   └── literature/

│

├── tests/

├── requirements.txt

├── README.md

└── .gitignore

```



## 6. Research Directions



Planned extensions include:



1. Intent classification.

2. Emotion classification.

3. Multi-task learning.

4. Romanized Tamil spelling variation experiments.

5. Text normalization and robustness evaluation.

6. Explainability of model predictions.

7. Interactive Tanglish analysis application.



These are ongoing research directions, not completed features.



## 7. Research Documentation



- `research/documentation/PROJECT\_PROPOSAL.md` – Project objectives, methodology and status.

- `research/literature/LITERATURE\_REVIEW.md` – Research background, existing datasets, research questions and experimental findings.



## 8. Responsible AI



TANGLEX follows these principles:



- Respect original dataset licenses and usage conditions.

- Protect personal information.

- Document dataset limitations and potential biases.

- Report model uncertainty and failure cases.

- Avoid presenting predictions as objective facts.



## 9. Current Project Status



**Phase:** Dataset preparation, baseline experimentation and initial model evaluation completed; research development in progress.



Further research, robustness experiments, additional classification tasks and application development are planned.



---



**Project:** TANGLEX  

**Domain:** Artificial Intelligence and Natural Language Processing  

**Focus:** Tamil-English Code-Mixed Language Understanding

