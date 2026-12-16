# TANGLEX – Literature Review



## 1. Research Background



Tamil-English code-mixing is common in informal digital communication. Tamil speakers frequently combine English vocabulary with Romanized Tamil expressions.



This creates challenges for NLP systems because of:

- Non-standard spelling.

- Transliteration variation.

- Language switching within sentences.

- Informal grammar.

- Context-dependent expressions.

- Sarcasm and mixed emotions.



## 2. Existing Research and Datasets



### 2.1 TamilSentiMix



- Dataset: TamilSentiMix

- Samples: 15,744

- Source: YouTube comments

- Task: Tamil-English sentiment classification

- Repository: UCI Machine Learning Repository

- DOI: 10.24432/C5TW4T

- License: CC BY 4.0, according to UCI.



Research relevance:

Provides an established Tamil-English sentiment benchmark for TANGLEX experiments.



Source: https://archive.ics.uci.edu/dataset/845/tamilsentimix



### 2.2 DravidianCodeMix



- Languages: Tamil-English, Kannada-English and Malayalam-English.

- Source: YouTube comments.

- Tasks: Sentiment analysis and offensive language identification.

- Annotation: Human-annotated data.

- Research publication: Language Resources and Evaluation.



Research relevance:

Provides an established multilingual code-mixed NLP benchmark.



DOI: 10.1007/s10579-022-09583-7



Dataset: https://zenodo.org/records/4750858



Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC9388449/



Note: Verify the applicable license and redistribution conditions before reusing or republishing its data.



### 2.3 Dravidian-CodeMix Shared Task



This research benchmark provides Tamil-English sentiment classification data with training, validation and test splits.



Research relevance:

Useful for reproducible experiments and baseline comparison.



Source: https://github.com/sridarah/Dravidian-CodeMix-FIRE-2020



## 3. Preliminary Research Gap



The existing resources establish that Tamil-English sentiment classification has already received substantial research attention.



TANGLEX will investigate additional dimensions of language understanding:



1. Intent classification.

2. Emotion classification.

3. Multi-task learning.

4. Robustness against Romanized Tamil spelling variations.

5. Explainability of classification predictions.

6. Performance differences between conventional ML and multilingual transformers.



These are proposed investigation areas. Their novelty must be established through further literature review.



## 4. Proposed Research Questions



RQ1: How effectively can traditional ML and multilingual transformer models classify Tanglish sentiment?



RQ2: Can multi-task learning improve intent and emotion classification?



RQ3: How much does spelling variation affect classification performance?



RQ4: Does text normalization improve model robustness?



RQ5: Can word-level explanations make predictions easier to interpret?



## 5. Proposed Experimental Approach



- Establish traditional ML baselines.

- Evaluate multilingual transformer models.

- Compare separate and multi-task classifiers.

- Create controlled spelling-variation test cases.

- Measure macro-F1, precision and recall.

- Conduct error analysis.

- Investigate explainability methods.



## 6. Research Contribution



TANGLEX aims to develop a reproducible framework for Tamil-English code-mixed language understanding, combining multiple classification tasks with robustness evaluation and interpretable predictions.

## 7. Research Status



Status: Preliminary literature review completed; dataset preparation, baseline experimentation and initial model evaluation completed.



Further literature verification, dataset licensing review and additional experiments are required before finalizing the research contribution.



## 8. Dataset Preprocessing



The raw TamilSentiMix dataset contained 15,744 samples.



The dataset was processed using Python and Pandas through the following steps:



- Removed leading and trailing whitespace from labels and text.

- Removed records with missing values or empty text.

- Retained Positive, Negative and Mixed\_feelings sentiment categories.

- Identified 61 rows belonging to texts with conflicting sentiment labels and saved them separately for review.

- Removed conflicting texts from the cleaned dataset.

- Removed 113 additional duplicate rows.



The final cleaned dataset contained 14,223 unique text samples.



Final sentiment distribution:



| Sentiment | Samples |

|---|---:|

| Positive | 10,422 |

| Negative | 2,025 |

| Mixed\_feelings | 1,776 |

| Total | 14,223 |



The cleaned dataset contained no duplicate text entries.



## 9. Experimental Results



Traditional machine learning models and a multilingual transformer model were evaluated using the same test dataset containing 2,136 samples.



Selected model comparison results:



| Model | Accuracy | Macro-F1 |

|---|---:|---:|

| Character TF-IDF | 62.87% | 47.66% |

| Weighted TF-IDF | 71.72% | 46.61% |

| MuRIL | 63.48% | 37.21% |



The character TF-IDF model achieved the highest Macro-F1 among the evaluated models, while the weighted TF-IDF model achieved the highest accuracy.



MuRIL showed weaker performance on the minority sentiment categories, particularly Mixed\_feelings.



These findings indicate that traditional character-level text representations can provide competitive baseline performance for Tamil-English code-mixed sentiment classification.



Further experiments are required to investigate class imbalance, contextual ambiguity and model robustness.



## 10. Updated Research Contribution



TANGLEX aims to develop a reproducible framework for Tamil-English code-mixed language understanding.



The completed work establishes a sentiment classification baseline using traditional machine learning and multilingual transformer approaches.



Planned extensions include:



1. Intent and emotion classification.

2. Multi-task learning.

3. Robustness evaluation under Romanized Tamil spelling variations.

4. Text normalization experiments.

5. Explainability of model predictions.

6. An interactive Tanglish analysis application.



The novelty of these proposed extensions must be established through further literature review and experimental validation.

