# TANGLEX

## Tamil-English Code-Mixed Language Intelligence Platform



### 1. Project Overview



TANGLEX is an NLP and machine learning research project focused on understanding Tamil-English code-mixed text, commonly known as Tanglish.



The platform aims to identify sentiment, communication intent and emotional expression in informal Romanized Tamil-English messages.



It will investigate how spelling variation, language mixing, informal expressions and sarcasm affect model performance.



### 2. Problem Statement



Many people in Tamil-speaking communities communicate using a combination of Tamil and English, frequently written in Roman script.



For example:

- Intha product romba nalla iruku.

- Order innum varala.

- Idhu epdi work aagum?

- Super ah iruku nu nenachen, waste.



Traditional English-focused NLP systems may misunderstand these expressions because of transliteration, spelling variation and code-switching.



TANGLEX aims to investigate and develop NLP methods that better understand these communication patterns.



### 3. Project Objectives



1. Study existing Tamil-English code-mixed datasets and research.

2. Develop a carefully annotated Tanglish dataset.

3. Investigate sentiment, intent and emotion classification.

4. Compare traditional machine learning and multilingual transformer models.

5. Evaluate robustness against spelling variations and code-switching.

6. Explore interpretable predictions.

7. Develop an application for analysing individual messages and bulk customer feedback.



### 4. Proposed Classification Tasks



**Sentiment**

- Positive

- Negative

- Neutral

- Mixed



**Intent**

- Complaint

- Query

- Request

- Praise

- Information sharing

- Other



**Emotion**

- Happiness

- Frustration

- Sadness

- Anger

- Excitement

- Neutral

- Other



**Additional attributes**

- Sarcasm indicator

- Tamil-English language composition

- Romanized Tamil spelling variation



These are proposed annotation categories. They will be refined after literature review and pilot annotation.



### 5. Dataset Development



Working dataset name: TANGLEX-1.



Initial target: 5,000 reviewed text samples.



Dataset development will include:

- Licensed existing resources and original consent-based contributions.

- Data cleaning and duplicate detection.

- Removal of personal identifiers.

- Annotation guidelines.

- Independent annotation by multiple annotators.

- Inter-annotator agreement measurement.

- Train, validation and test separation.



Dataset size and label distribution will be reported using actual collected data.



### 6. Machine Learning Experiments



Traditional baselines:

- TF-IDF + Logistic Regression

- TF-IDF + Support Vector Machine



Transformer candidates:

- MuRIL

- XLM-RoBERTa

- IndicBERT



Experiments will investigate:

- Individual classification tasks.

- Multi-task learning.

- Text normalization.

- Spelling robustness.

- Sarcasm-related errors.



### 7. Evaluation Methodology



Models will be evaluated using:

- Accuracy

- Precision

- Recall

- Macro-F1

- Confusion matrices

- Inference time

- Robustness tests

- Error analysis



Cohen's kappa will be used to assess agreement between annotators on suitable categorical labels.



No performance claims will be made without experimental evidence.



### 8. Proposed Application



The application will support:

- Individual Tanglish text analysis.

- Sentiment, intent and emotion predictions.

- Prediction confidence.

- Important-word explanations.

- CSV-based bulk feedback analysis.

- Visual analytics and classification summaries.



### 9. Technology Stack



- Python

- Pandas and NumPy

- Scikit-learn

- PyTorch

- Hugging Face Transformers

- FastAPI

- React

- Plotly

- Hugging Face Hub

- Git and GitHub



### 10. Expected Contributions



1. A documented and responsibly released Tanglish dataset or supplementary benchmark.

2. Comparative evaluation of traditional and transformer-based models.

3. Investigation of spelling variation and code-mixed language robustness.

4. A multi-task NLP research prototype.

5. An interactive application for Tanglish feedback analysis.

6. Reproducible code, evaluation results and documentation.



### 11. Responsible AI Considerations



- Respect dataset licenses and source terms.

- Obtain consent for original contributions.

- Remove personal identifiers.

- Document dataset limitations and potential biases.

- Avoid presenting model predictions as objective facts.

- Document uncertainty and failure cases.

### 12. Project Status



Current phase: Dataset preparation, baseline experimentation and model evaluation completed; research development in progress.



Completed activities:



- Prepared a cleaned TamilSentiMix dataset containing 14,223 samples across three sentiment classes.

- Identified and documented conflicting sentiment-labelled text entries.

- Created training, validation and test dataset splits.

- Trained and evaluated traditional TF-IDF-based machine learning models.

- Fine-tuned and evaluated the MuRIL transformer model.

- Compared model performance using accuracy, precision, recall and Macro-F1.

- Conducted preliminary prediction error analysis.



Ongoing and planned activities:



- Further literature review and verification of dataset licensing.

- Investigation of spelling variation and normalization robustness.

- Exploration of intent and emotion classification.

- Investigation of explainability methods.

- Development of the interactive TANGLEX application.



All reported results represent the experiments completed so far. Further experiments and validation are required before finalizing the research contributions.

