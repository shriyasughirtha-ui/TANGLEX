# TANGLEX Annotation and Experiment Report

**Report date:** 21 December 2026\
**Project:** TANGLEX --- Tamil-English code-mixed sentiment analysis\
**Purpose:** Document the provisional training-label experiment,
targeted validation adjudication, saved-prediction comparison, and
data-integrity checks.

------------------------------------------------------------------------

## 1. Executive summary

This report documents two separate annotation activities and their use
in TANGLEX experiments:

1.  **Training experiment:** 61 sentiment labels were provisionally
    revised in a separate training file. The 9,955 training sentences
    were retained in the same order. A completed independent verification of all 61 training-label revisions was subsequently documented. Agreement depends on the reference label set.
2.  **Validation audit:** 39 targeted validation disagreements were
    independently reviewed and assigned final adjudicated labels. A
    separate experimental validation copy was created; the original
    validation file was preserved.
3.  **Evaluation:** Saved predictions from TANGLEX Experiment 3 (Exp3)
    and Experiment 5 (Exp5 Provisional) were evaluated against both the
    original and experimental adjudicated validation labels.
4.  **Separation:** The 61 training-revision sentences and 39
    validation-adjudication sentences have zero text overlap.

The 39 validation examples were selected as disagreements/errors for
review. They are a targeted audit sample, not a random or representative
sample of the entire validation set. Therefore, their results must not
be generalized to the full dataset.

## 2. Dataset and split context

The cleaned dataset and original split sizes recorded during the audit
were:

  --------------------------------------------------------------------------------------------------
  Dataset file                                                         Records Columns
  ----------------------------------------------- ---------------------------- ---------------------
  `dataset/processed/TamilSentiMix_cleaned.csv`                         14,223 `sentiment`, `text`

  `dataset/processed/train.csv`                                          9,955 `sentiment`, `text`

  `dataset/processed/validation.csv`                                     2,132 `sentiment`, `text`

  `dataset/processed/test.csv`                                           2,136 `sentiment`, `text`
  --------------------------------------------------------------------------------------------------

Original split label counts:

  Split               Positive   Negative   Mixed_feelings    Total
  ----------------- ---------- ---------- ---------------- --------
  Cleaned dataset       10,422      2,025            1,776   14,223
  Training               7,295      1,417            1,243    9,955
  Validation             1,563        303              266    2,132
  Test                   1,564        305              267    2,136

## 3. Experiment 5: provisional training-label revisions

### 3.1 Training file

Experiment 5 used:

-   Training file: `dataset/processed/train_provisional_experiment.csv`
-   Validation file used by the training script:
    `dataset/processed/validation.csv`
-   New model output: `models/tfidf_provisional_experiment.joblib`
-   Saved validation predictions:
    `models/provisional_experiment_validation_predictions.csv`
-   Existing comparison model: `models/weight_experiment_3.joblib`

The training file was inspected and found to contain 9,955 rows, two
columns (`sentiment`, `text`), and zero missing values.

Provisional training-label distribution:

  Label                Records    Percentage
  ---------------- ----------- -------------
  Positive               7,325        73.58%
  Negative               1,399        14.06%
  Mixed_feelings         1,231        12.37%
  **Total**          **9,955**   **100.00%**

### 3.2 Comparison with original training labels

A row-by-row comparison between `train.csv` and
`train_provisional_experiment.csv` established:

-   Both files contain 9,955 rows.
-   Sentence order is identical.
-   The set of sentences is identical.
-   Exactly 61 sentiment labels differ.
-   No training sentences were added or removed.

Label transition matrix (rows = original label; columns = provisional
label):

  Original Ã‚Â Provisional     Mixed_feelings   Negative   Positive
  ----------------------- ---------------- ---------- ----------
  Mixed_feelings                     1,215          5         23
  Negative                              12      1,391         14
  Positive                               4          3      7,288

### 3.3 Provisional revision distribution and subsequent verification

The 61 provisional labels are distributed as follows:

  Provisional label     Records
  ------------------- ---------
  Positive                   37
  Mixed_feelings             16
  Negative                    8
  **Total**              **61**

The audit files inspected were:

-   `models/independent_adjudication_61.csv`
-   `models/provisional_changed_labels_61.csv`
-   `models/provisional_label_comparison_61.csv`
-   `models/verbal_agreement_provisional_61.csv`

**Historical verification status:** At the time of the initial audit,
the independent adjudication file contained 61 blank `independent_label`
entries and 61 `Pending` statuses. The verbal-agreement file stated that
verbal agreement was reported but individual labels were not recorded.
The provisional comparison file consequently marked all 61 rows as
`NOT_INDEPENDENTLY_DOCUMENTED`.

**Subsequent verification:** A completed independent verification file
was later documented and matched to all 61 training examples using audit
IDs and exact text checks. Agreement was 57/61 (93.44%) against the
provisional labels and 3/61 (4.92%) against the original training labels.
Four differences from the blind review remain unresolved. These results
do not establish either label set as definitive ground truth.

**Interpretation:** The 61 records remain *provisional training-label
revisions* with completed independent verification. Preserve the original,
provisional, and independent labels separately; do not silently treat
the revisions as definitive ground truth.

## 4. Experiment 5 model configuration

The inspected script `models/train_provisional_experiment.py` specifies:

-   Word TF-IDF: unigram and bigram features; `max_features=30000`;
    `min_df=2`; `sublinear_tf=True`.
-   Character TF-IDF: character n-grams of lengths 2--5;
    `max_features=50000`; `min_df=2`; `sublinear_tf=True`.
-   Classifier: Logistic Regression.
-   `max_iter=1500`.
-   `random_state=42`.
-   Class weights: Positive 1.0, Negative 3.0, Mixed_feelings 4.0.

The script loads the existing Exp3 model from
`models/weight_experiment_3.joblib`, generates predictions from both
models on the same original validation sentences, and saves the two
prediction columns. It checks whether the new model output already
exists and stops rather than overwriting it.

## 5. Validation adjudication: 39 targeted disagreements

A separate file, `models/adjudicated_disagreements_39.csv`, contains 39
final adjudication records. The user's final labels were applied to a
separate experimental copy:

`dataset/processed/validation_adjudicated_experiment_39.csv`

The original file `dataset/processed/validation.csv` was not modified.

Verification of the experimental copy established:

-   Original and experimental validation shapes: both `(2132, 2)`.
-   Sentence order: identical.
-   Changed labels: exactly 39.
-   Missing values: zero.
-   Final adjudicated labels correctly applied.
-   Original and experimental files are separate.

The 39 examples were a targeted disagreement/error sample, not a random
sample. They should not be used to estimate the annotation error rate of
the complete validation dataset.

### 5.1 Validation label distribution

  Label              Original validation   Experimental validation
  ---------------- --------------------- -------------------------
  Positive                         1,563                     1,571
  Negative                           303                       301
  Mixed_feelings                     266                       260
  **Total**                    **2,132**                 **2,132**

The 39 targeted adjudications comprise 18 Positive, 11 Negative, and 10
Mixed_feelings final labels.

## 6. Saved-prediction evaluation

The saved file
`models/provisional_experiment_validation_predictions.csv` contains
2,132 rows and these columns:

-   `text`
-   `actual_sentiment`
-   `exp3_prediction`
-   `provisional_prediction`

Its text and original-label columns were verified to align with
`validation.csv`. The script inspected for its creation is
`models/train_provisional_experiment.py`.

The predictions were evaluated without retraining against two
reference-label sets:

-   Original validation labels.
-   Experimental validation labels, where the 39 targeted adjudicated
    labels were substituted and the other 2,093 labels remained
    unchanged.

### 6.1 Overall validation comparison

  ----------------------------------------------------------------------------------------
  Model prediction column            Original Original Macro   Experimental   Experimental
                                     accuracy             F1       accuracy       Macro F1
  ---------------------------- -------------- -------------- -------------- --------------
  Exp3 (`exp3_prediction`)             69.14%         0.4692         70.31%         0.4832

  Exp5                                 69.00%         0.4679         70.17%         0.4821
  (`provisional_prediction`)
  ----------------------------------------------------------------------------------------

These changes reflect a change in the evaluation reference labels, not a
change or improvement in model predictions. The saved predictions
remained fixed.

### 6.2 Results by audit group

  Group                      Model     Accuracy   Macro F1
  -------------------------- ------- ---------- ----------
  39 adjudicated examples    Exp3        64.10%     0.5642
  39 adjudicated examples    Exp5        64.10%     0.5642
  2,093 unaudited examples   Exp3        70.43%     0.4803
  2,093 unaudited examples   Exp5        70.28%     0.4791

The 2,093 unaudited examples retain their original validation labels.
Their metrics are therefore measured against the existing labels, not
against newly adjudicated ground truth.

The 39-example subset was selected for disagreement/error review. Its
metrics are descriptive of that selected subset only and are not
representative estimates of full validation performance.

### 6.3 Prediction agreement between Exp3 and Exp5

Across the 2,132 validation examples:

-   Identical predictions: 2,067.
-   Different predictions: 65.
-   Agreement: 96.95%.
-   None of the 65 differing-prediction examples overlapped the 39
    adjudicated examples.

The models are highly consistent but not identical.

## 7. Separation of training and validation annotation activities

The text-overlap check between `provisional_changed_labels_61.csv` and
`adjudicated_disagreements_39.csv` returned:

-   Training revision records: 61.
-   Validation adjudication records: 39.
-   Overlapping sentences: 0.

This confirms that the two reviewed groups contain separate sentences.

## 8. Data preservation and limitations

The workflow created separate experimental files rather than replacing
the original training and validation files. The user verified that the
original validation file remained separate from its adjudicated
experimental copy. The original test split was not modified in this
workflow.

Important limitations:

1.  The 61 training-label revisions were independently checked. Agreement
    was 57/61 (93.44%) against the provisional labels and 3/61 (4.92%)
    against the original training labels. Four differences from the blind
    review remain documented.
2.  The 39 validation examples were selected because of
    disagreements/errors. They are not a representative random sample.
3.  The remaining 2,093 validation labels have not been adjudicated in
    this audit.
4.  Metrics against the experimental validation copy are a sensitivity
    analysis using revised reference labels, not a new independent
    test-set result.
5.  No new test-set evaluation is reported here.
6.  The saved-prediction comparison does not show that model predictions
    improved after adjudication; only the reference labels used for
    scoring changed.
7.  The report does not claim that all dataset labels are error-free.

## 8.1 Independent verification of 61 training-label revisions

All 61 completed independent labels were matched to their corresponding
training examples using audit IDs and exact text checks. No independent
labels were missing.

Independent label distribution:

- Positive: 36.
- Negative: 7.
- Mixed_feelings: 18.

Comparison with provisional labels:

- Matching labels: 57 of 61.
- Disagreements: 4.
- Agreement: 93.44%.
- Class-wise agreement: Positive 35/36, Negative 7/7,
  Mixed_feelings 15/18.

Comparison with the blind-review labels:

- Matching labels: 57 of 61.
- Disagreements: 4.
- Agreement: 93.44%.
- The four differing examples are adjudication IDs 24, 35, 38 and 48.

Comparison with the original training labels:

- Matching labels: 3 of 61.
- Disagreements: 58.
- Agreement: 4.92%.
- All three matching examples originally had the Mixed_feelings label.
- Class-wise agreement: Positive 0/7, Negative 0/26,
  Mixed_feelings 3/28.

These comparisons use different reference label sets and must not be
combined into a single agreement figure. The four differences between
the independent and blind-review labels remain unresolved. Neither
label set was silently overwritten, and neither should automatically
be treated as ground truth.

This is a targeted verification of 61 revised training examples. It is
not a dataset-wide annotation agreement estimate.

Saved comparison:
`models/independent_verification_61_comparison.csv`

Completed independent labels:
`models/independent_verification_61_completed.csv`

## 9. Recommended next steps

1.  Preserve this report and all original files.
2.  Preserve the independent verification results and keep the four
    disagreements documented without silently changing either label set.
3.  If estimating dataset-wide annotation quality, draw a representative
    random sample from the remaining validation data and review it
    independently, using a documented protocol.
4.  Keep model development, validation-based model selection, and final
    test evaluation clearly separated.
5.  Once the annotation protocol is finalized, decide whether a new
    training experiment is warranted. Do not overwrite the existing Exp3
    or Exp5 artifacts.
6.  For any future final performance claim, evaluate the selected model
    once on the untouched test set with a clearly documented label
    reference.

------------------------------------------------------------------------

**Report status:** Evidence summary prepared from the files and command
outputs inspected on 21 December 2026. This report documents the
observed workflow and its limitations; it does not certify the dataset
as fully adjudicated.


## Probability-Based Hybrid Model Experiment

### Objective
Evaluate whether combining the production Character TF-IDF model and Weight Experiment 3 using probability averaging improves sentiment classification.

### Experimental setup
- Dataset: Original validation set
- Validation samples: 2,132
- Production model: tfidf_char_baseline.joblib
- Experimental model: weight_experiment_3.joblib
- Method: Weighted average of predicted class probabilities.
- Class order aligned before probability combination.
- Original datasets and trained models were not modified.

### Results

| Model | Production Weight | Experiment 3 Weight | Accuracy | Macro F1 |
|---|---:|---:|---:|---:|
| Production | 100% | 0% | 0.6313 | 0.4766 |
| Experiment 3 | 0% | 100% | 0.6914 | 0.4692 |
| Hybrid A | 25% | 75% | 0.6848 | 0.4733 |
| Hybrid B | 50% | 50% | 0.6764 | 0.4770 |
| Hybrid C | 75% | 25% | 0.6628 | 0.4892 |

### Best hybrid: 75% Production + 25% Experiment 3

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Mixed_feelings | 0.24 | 0.30 | 0.27 |
| Negative | 0.38 | 0.44 | 0.40 |
| Positive | 0.83 | 0.77 | 0.80 |

### Observations
- The 75:25 hybrid achieved the highest macro F1 among the tested configurations.
- Its macro F1 was 0.4892, compared with 0.4766 for Production and 0.4692 for Experiment 3.
- Experiment 3 achieved the highest validation accuracy at 69.14%.
- The 75:25 hybrid achieved 66.28% accuracy.
- Mixed sentiment classification remains a challenge.

### Conclusion and limitations
The 75:25 probability-based hybrid is a promising experimental candidate because of its improved macro F1. However, its lower accuracy and the repeated use of the validation set for model comparisons mean that the result does not establish generalization to unseen data.

The existing production model remains unchanged. No experimental model has been deployed or substituted.

A fresh independently labelled evaluation set is required before making a final model-selection decision.

---

## 10. Exploratory Error Analysis of the Production Model

**Analysis date:** 24 December 2026

### 10.1 Objective

Investigate selected production-model misclassifications and examine whether context-sensitive vocabulary and character-level feature interactions may contribute to errors in Tamil-English code-mixed sentiment classification. This is exploratory error analysis, not a new model evaluation or annotation audit.

### 10.2 Vocabulary pattern inspection

The original train, validation and test splits were inspected for rows containing at least one of the terms `bad`, `poor`, `worst` or `waste`.

| Original split | Matching rows | Positive | Negative | Mixed_feelings |
|---|---:|---:|---:|---:|
| Train | 90 | 46 | 26 | 18 |
| Validation | 17 | 7 | 7 | 3 |
| Test | 18 | 12 | 5 | 1 |
| **Total** | **125** | **65** | **38** | **22** |

These counts represent rows containing one or more of the searched terms. They do not represent 125 independently verified annotation errors. The same word may occur in different contexts, including negation, sarcasm, comparisons, criticism of different entities and expressions defending a film.

Examples of apparently conflicting positive-labelled texts include `Worst movie in vikram sir list i ever seen` and `Vfx very very poor, worst to see in screen...waste`. Other positive-labelled examples use negative-sounding terms to criticize people who dislike a film or to contrast different films. Context is therefore essential when interpreting these labels.

### 10.3 Production-model prediction examples

The saved production pipeline was inspected locally. It uses character-level TF-IDF with character n-grams of length 2 to 5, up to 50,000 features, and Logistic Regression with balanced class weights.

The following examples were tested against the local saved pipeline. The first example was also checked against the deployed prediction API, which returned the same prediction and probabilities.

| Input text | Predicted label | Mixed_feelings | Negative | Positive |
|---|---|---:|---:|---:|
| Intha movie romba super ah irukku | Negative | 12.57% | 45.15% | 42.28% |
| This movie is very very super sankar sir | Negative | 9.01% | 47.21% | 43.79% |
| Thala ajith super movie 2019 ini vereoru level ayirikum thala ajith | Positive | 17.10% | 8.63% | 74.27% |

The first two examples demonstrate errors on sentences that appear positive in context. The third demonstrates that the model can correctly predict a positive sentence containing the words `super` and `movie`. These selected examples illustrate specific behaviour and must not be interpreted as an estimate of overall model accuracy.

### 10.4 Character-feature inspection

The character-level TF-IDF features and Logistic Regression coefficients were inspected for the two incorrectly classified examples. Positive evidence included character sequences associated with `super`, while some other character sequences contributed to the Negative decision score. For the second example, sequences from `very` also contributed to the Negative score despite the positive context.

This inspection illustrates how character n-gram contributions can interact in a sentence. Individual fragments are not necessarily meaningful sentiment indicators, and their contributions do not establish a causal explanation for the prediction. The model does not explicitly understand sentence meaning, negation, praise, sarcasm or the target of criticism.

### 10.5 Interpretation and limitations

1. Negative-sounding vocabulary does not reliably indicate negative sentiment in code-mixed film-related comments.
2. The same word can be used to praise, criticize, defend or compare different films and people.
3. Character n-gram models can learn useful spelling patterns but may struggle with sentence-level context and unfamiliar constructions.
4. The inspected examples suggest possible label inconsistencies, but the searched rows have not undergone a new independent annotation review.
5. Validation and test vocabulary counts are descriptive exploratory observations. They are not new performance metrics.
6. The inspected test examples must not be used to tune the production model and then presented as an untouched final test evaluation.
7. No original dataset, saved model, production API or deployed application was modified during this analysis.

### 10.6 Recommended future improvements

- Preserve the original datasets and the completed annotation-verification records.
- Use a documented annotation guideline that explicitly addresses negation, sarcasm, target-dependent sentiment and code-mixed expressions.
- Consider word-level and subword/contextual representations alongside character n-grams in separately tracked experiments.
- Evaluate error categories using a newly collected, independently labelled evaluation set.
- Keep model selection on validation data separate from one-time final evaluation on an untouched test set.
- Report per-class precision, recall and F1, confusion matrices and representative error examples rather than relying on accuracy alone.

### 10.7 Conclusion

The exploratory analysis identifies context-sensitive expressions, possible annotation inconsistencies and character-feature interactions as areas that may contribute to production-model errors. The findings motivate further research but do not establish that any single factor caused the observed misclassifications. The existing production model and original datasets remain unchanged.
## 11. Production Deployment Verification

**Verification date:** 24 December 2026

### 11.1 Backend health check

The deployed Render backend was checked using its health endpoint.

| Check | Observed result |
|---|---|
| Backend status | healthy |
| Loaded production model | Character TF-IDF |
| Health endpoint | Successful response |

### 11.2 Frontend verification

The deployed Netlify application was opened and tested using three representative Tamil-English code-mixed sentences.

| Test input | Expected sentiment | Actual prediction | Result |
|---|---|---|---|
| Intha movie romba super ah irukku | Positive | Negative | Incorrect |
| Indha padam romba mokka ah irukku | Negative | Negative | Correct |
| Story nalla irukku but climax konjam bore ah irundhuchu | Mixed_feelings | Mixed_feelings | Correct |

### 11.3 Additional feature verification

The following frontend features were exercised during the production checks:

- Keyword extraction
- Emotion detection
- Aspect-based sentiment analysis
- Tanglish text normalization
- Tamil-English language ratio
- Sarcasm detection
- Readability analysis
- Sentence-level language analysis
- Analysis report download
- Copy analysis result
- Clear input and analysis results

The observed outputs were returned successfully for the tested examples. These checks establish basic functional behaviour, not independently measured accuracy for every feature.

### 11.4 Limitations observed

The positive test sentence was incorrectly classified as Negative, with confidence scores of 45.15% Negative, 42.28% Positive and 12.57% Mixed_feelings.

The negative and mixed examples were classified correctly.

These results are consistent with the previously documented exploratory error analysis. They indicate that the production model still has difficulty with some positive Tanglish expressions.

The emotion detector uses keyword-based confidence, which should not be interpreted as a calibrated probability. The MuRIL option also indicates that it is available only in local development.

### 11.5 Conclusion

The production backend health check and frontend functional checks were successful. The deployed application returned sentiment predictions and outputs from its additional analysis features.

However, the three-example sentiment check identified one positive-sentiment misclassification. These observations are limited to the selected examples and do not replace evaluation on the original held-out test set.

The production Character TF-IDF model, original datasets and completed annotation records were not modified during this verification.
