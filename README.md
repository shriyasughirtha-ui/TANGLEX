
# TANGLEX
### Tamil-English Code-Mixed Language Intelligence Platform

TANGLEX is an NLP research and application project focused on understanding Tamil-English code-mixed communication (Tanglish), especially informal messages written using Romanized Tamil and English.

The project explores sentiment classification, linguistic variation, class imbalance, and the challenges of applying traditional machine learning and multilingual transformer models to code-mixed text. It also provides an interactive web application for analyzing Tanglish text.

## 1. Project Objectives

- Develop sentiment classification for Tanglish text.
- Study informal Romanized Tamil spelling variations.
- Compare traditional machine learning and transformer-based models.
- Explore emotion and aspect-based text analysis.
- Investigate model performance, robustness, and limitations.
- Build an interactive Tanglish analysis platform.

## 2. Dataset

The project uses the **TamilSentiMix** dataset.

- **Dataset source:** [UCI Machine Learning Repository – TamilSentiMix](https://archive.ics.uci.edu/dataset/845/tamilsentimix)
- **DOI:** 10.24432/C5TW4T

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
| Mixed_feelings | 1,776 |
| **Total** | **14,223** |

The cleaned dataset contains three sentiment classes. Duplicate text entries were removed during preprocessing.

### Dataset splits

| Split | Samples |
|---|---:|
| Training | 9,955 |
| Validation | 2,132 |
| Testing | 2,136 |
| **Total** | **14,223** |

The original processed dataset splits are preserved. Experimental label-review datasets are maintained separately and do not replace the original splits.

## 3. Machine Learning Experiments

TANGLEX evaluates traditional machine learning approaches and multilingual transformer models for three-class sentiment classification.

### Models evaluated

- TF-IDF Logistic Regression
- TF-IDF SVM
- Character-level TF-IDF
- Combined TF-IDF
- Weighted TF-IDF
- Auto-weighted TF-IDF
- MuRIL (`google/muril-base-cased`)

### Existing test-set comparison

| Model | Accuracy | Macro-F1 |
|---|---:|---:|
| Character TF-IDF | 62.87% | **47.66%** |
| Weighted TF-IDF | **71.72%** | 46.61% |
| Auto-weighted TF-IDF | 64.14% | 46.29% |
| Combined TF-IDF | 64.14% | 46.29% |
| SVM TF-IDF | 69.71% | 45.66% |
| Logistic Regression TF-IDF | 60.53% | 45.08% |
| MuRIL | 63.48% | 37.21% |

**Observation:** Character-level TF-IDF achieved the highest Macro-F1 in this comparison, while Weighted TF-IDF achieved the highest accuracy. MuRIL showed difficulty identifying the minority `Mixed_feelings` class.

These results describe the recorded model comparison and should not be interpreted as universal model superiority.

### Additional validation experiments

Further experiments compared the production Character TF-IDF model with a weighted model and probability-based combinations.

| Model configuration | Accuracy | Macro-F1 |
|---|---:|---:|
| Production Character TF-IDF | 63.13% | 0.4766 |
| Weight Experiment 3 | **69.14%** | 0.4692 |
| Probability Hybrid A (25:75) | 68.48% | 0.4733 |
| Probability Hybrid B (50:50) | 67.64% | 0.4770 |
| Probability Hybrid C (75:25) | 66.28% | **0.4892** |

The 75:25 probability-based hybrid achieved the highest Macro-F1 among these tested validation configurations, but its accuracy was lower than Weight Experiment 3.

These are validation-set experimental results, not independent test-set results. Repeated model comparisons on the same validation set limit conclusions about generalization. The production model has not been replaced by the experimental hybrid.

## 4. Dataset Label Review

The project includes label-review and adjudication experiments to examine potential annotation inconsistencies.

- A 61-sample training-label review was independently verified.
- A separate 39-sample validation review was adjudicated.
- Experimental versions of the reviewed data were saved separately.
- The original training and validation datasets were preserved.

These reviews provide additional analysis of selected samples. They do not establish that every label in the complete dataset is error-free.

## 5. Interactive Application

TANGLEX includes a web-based interface connected to a backend API.

Implemented analysis features include:

- **Sentiment analysis:** Predicts Positive, Negative, or Mixed_feelings.
- **MuRIL analysis:** Provides a separate transformer-based prediction option.
- **Emotion analysis:** Identifies emotion-related characteristics in text.
- **Keyword extraction:** Highlights important words.
- **Aspect analysis:** Examines sentiment associated with text aspects.
- **Text normalization:** Handles selected informal spelling variations.
- **Language ratio:** Examines Tamil-English language composition.
- **Sarcasm analysis:** Provides an additional sarcasm-related prediction.
- **Readability analysis:** Estimates text readability.
- **Sentence-language analysis:** Examines language usage at sentence level.
- **Analysis history:** Keeps recent results in the browser.

Predictions are model outputs and may be incorrect, particularly for ambiguous, sarcastic, or highly informal code-mixed messages.

## 6. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Frontend | React, Tailwind CSS, Vite |
| Backend | FastAPI |
| Data processing | Pandas, NumPy |
| Machine learning | Scikit-learn |
| Deep learning | PyTorch |
| NLP | Hugging Face Transformers |
| Transformer model | MuRIL |
| Deployment | Netlify, Render |
## Installation and Local Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git

### 1. Clone the repository

```bash
git clone https://github.com/shriyasughirtha-ui/TANGLEX.git
cd TANGLEX
```

### 2. Set up the backend

Create and activate a Python virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install the backend dependencies:

```bash
pip install -r requirements.txt
```

Start the backend API:

```bash
uvicorn backend.main:app --reload --port 8004
```

The API will be available at `http://127.0.0.1:8004`.

Interactive API documentation: `http://127.0.0.1:8004/docs`.

### 3. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env.local` file inside the `frontend` directory with:

```env
VITE_API_URL=http://127.0.0.1:8004
VITE_MURIL_API_URL=http://127.0.0.1:8004
```

Start the frontend:

```bash
npm run dev
```

Open the local URL displayed by Vite, usually `http://localhost:5173`.

### 4. Build the frontend

To verify the production frontend build:

```bash
npm run build
```

The generated production files are placed in `frontend/dist`.
## 7. Deployment

- **Frontend:** [TANGLEX Web Application](https://tanglex.netlify.app)
- **Backend API:** [TANGLEX API](https://tanglex.onrender.com)
- **API documentation:** [Interactive API Documentation](https://tanglex.onrender.com/docs)

The frontend communicates with the backend API for text analysis. Availability of individual model endpoints may depend on deployment configuration and server resources.

## 8. Project Structure

```text
TANGLEX/
├── backend/
├── frontend/
│   ├── src/
│   └── ...
├── dataset/
│   ├── raw/
│   └── processed/
├── evaluation/
│   └── results/
├── models/
├── notebooks/
├── research/
│   ├── documentation/
│   └── literature/
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

Additional experiment scripts, model artifacts, and reports are maintained in their respective project directories.

## 9. Responsible AI and Limitations

TANGLEX follows these principles:

- Respect the original dataset license and usage conditions.
- Protect personal information in text data.
- Document dataset limitations and potential biases.
- Report model uncertainty and failure cases.
- Avoid presenting predictions as objective facts.

Current limitations include:

- Imbalanced sentiment classes, particularly the minority `Mixed_feelings` class.
- Informal spelling variations and inconsistent Romanized Tamil usage.
- Ambiguous context, sarcasm, and mixed sentiment.
- Limited evidence for generalization beyond the available dataset.
- Experimental model comparisons that require independent evaluation before stronger conclusions can be made.

## 10. Future Improvements

Potential future work includes:

1. Independent evaluation on newly collected data.
2. Improving minority-class sentiment recognition.
3. Further robustness testing for spelling variations.
4. Improving contextual and sarcasm understanding.
5. Exploring explainability for model predictions.
6. Further evaluation of multilingual transformer models.

These are future research directions and should not be interpreted as completed features.
## 11. Current Project Status

**Completed:**
- Dataset cleaning and preprocessing.
- Training, validation, and test split preparation.
- Traditional machine learning model experiments.
- MuRIL experimentation in local development.
- Selected training and validation label reviews.
- Independent verification and adjudication documentation.
- Probability-based hybrid model experiments.
- Exploratory production-model error analysis.
- Interactive frontend and backend development.
- Deployment of the application using Netlify and Render.
- Production API health and frontend functional verification.
- Research and experiment documentation.

**Current production approach:** Character-level TF-IDF with Logistic Regression.

**Deployment status:** The Render backend and Netlify frontend have been checked successfully.

**Observed limitation:** Selected production tests identified a positive Tanglish sentence that was incorrectly classified as Negative. Negative and mixed examples were classified correctly in the same three-example check.

**Research status:** Initial experiments and selected label reviews are documented. Further independent evaluation, robustness testing, and improvements to contextual sentiment recognition remain future research directions.

The three-example production check is a functional verification and does not represent overall model accuracy..