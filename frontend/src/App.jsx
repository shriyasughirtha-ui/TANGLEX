
import { useState, useEffect } from "react";
import "./App.css";

function App() {

  const [result, setResult] = useState(null);
const [aspectResult, setAspectResult] = useState(null);
const [aspectLoading, setAspectLoading] = useState(false);
const [aspectError, setAspectError] = useState("");
  const [loading, setLoading] = useState(false);
const [emotionResult, setEmotionResult] = useState(null);
const [emotionLoading, setEmotionLoading] = useState(false);
const [emotionError, setEmotionError] = useState("");
const [normalizeResult, setNormalizeResult] = useState(null);
const [normalizeLoading, setNormalizeLoading] = useState(false);
const [normalizeError, setNormalizeError] = useState("");
const [inputText, setInputText] = useState("");
  const [error, setError] = useState("");
  const [keywordResult, setKeywordResult] = useState(null);
const [keywordLoading, setKeywordLoading] = useState(false);
const [keywordError, setKeywordError] = useState("");
  const [history, setHistory] = useState(() => {
  return JSON.parse(localStorage.getItem("tanglexHistory") || "[]");
});

useEffect(() => {
  localStorage.setItem("tanglexHistory", JSON.stringify(history));
}, [history]);
  const samples = [
    "Intha movie romba super ah irukku",
    "Indha padam romba mokka ah irukku",
    "Story nalla irukku but climax konjam bore ah irundhuchu"
  ];

  const analyzeText = async () => {
    if (!inputText.trim()) {
      setError("Please enter a sentence to analyze.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
     const response = await fetch("http://localhost:8002/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ text: inputText }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Prediction failed.");
      }

      setResult(data);
      setHistory((previous) => [
  {
    ...data,
    id: Date.now(),
    createdAt: new Date().toLocaleString()
  },
  ...previous
].slice(0, 5));
    } catch (err) {
      setError(err.message || "Unable to connect to the backend.");
    } finally {
      setLoading(false);
    }
  };
const extractKeywords = async () => {
  if (!inputText.trim()) {
    setKeywordError("Please enter text to extract keywords.");
    return;
  }

  setKeywordLoading(true);
  setKeywordError("");
  setKeywordResult(null);

  try {
    const response = await fetch("http://localhost:8002/keywords", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text: inputText }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Keyword extraction failed.");
    }

    setKeywordResult(data);
  } catch (err) {
    setKeywordError(err.message || "Unable to connect to the backend.");
  } finally {
    setKeywordLoading(false);
  }
};

const analyzeAspects = async () => {
  if (!inputText.trim()) {
    setAspectError("Please enter text for aspect analysis.");
    return;
  }

  setAspectLoading(true);
  setAspectError("");
  setAspectResult(null);

  try {
    const response = await fetch("http://127.0.0.1:8003/aspects", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text: inputText }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Aspect analysis failed.");
    }

    setAspectResult(data);
  } catch (err) {
    setAspectError(err.message || "Unable to connect to the backend.");
  } finally {
    setAspectLoading(false);
  }
};
const normalizeText = async () => {
  console.log("Normalize button clicked");
  console.log("Input text:", inputText);
  if (!inputText.trim()) {
    setNormalizeError("Please enter text to normalize.");
    return;
  }

  setNormalizeLoading(true);
  setNormalizeError("");
  setNormalizeResult(null);

  try {
    const response = await fetch("http://127.0.0.1:8004/normalize", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text: inputText }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Text normalization failed.");
    }

    setNormalizeResult(data);
  } catch (err) {
    setNormalizeError(err.message || "Unable to connect to the backend.");
  } finally {
    setNormalizeLoading(false);
  }
};
const analyzeEmotion = async () => {
  if (!inputText.trim()) {
    setEmotionError("Please enter text to detect emotions.");
    return;
  }

  setEmotionLoading(true);
  setEmotionError("");
  setEmotionResult(null);

  try {
    const response = await fetch("http://127.0.0.1:8003/emotion", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ text: inputText }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Emotion detection failed.");
    }

    setEmotionResult(data);
  } catch (err) {
    setEmotionError(err.message || "Unable to connect to the backend.");
  } finally {
    setEmotionLoading(false);
  }
};

const copyResult = async () => {
  if (!result) return;

  const text = `
TANGLEX Sentiment Analysis

Input: ${result.input_text}
Sentiment: ${result.predicted_sentiment.replace("_", " ")}

Confidence Scores:
${Object.entries(result.confidence)
  .map(([label, score]) => `${label}: ${score}%`)
  .join("\n")}
`;

  try {
    await navigator.clipboard.writeText(text);
    alert("Analysis result copied successfully!");
  } catch {
    alert("Unable to copy the result.");
  }
};

const downloadReport = () => {
  if (!result) return;

  const report = `
TANGLEX - SENTIMENT ANALYSIS REPORT

Input Text:
${result.input_text}

Predicted Sentiment:
${result.predicted_sentiment.replace("_", " ")}

Model Confidence Scores:
${Object.entries(result.confidence)
  .map(([label, score]) => `${label}: ${score}%`)
  .join("\n")}

Analysis Date:
${new Date().toLocaleString()}

Generated by TANGLEX
`;

  const blob = new Blob([report], {
    type: "text/plain"
  });

  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");

  link.href = url;
  link.download = "TANGLEX_Analysis_Report.txt";
  link.click();

  URL.revokeObjectURL(url);
};

  const clearAll = () => {
    setInputText("");
    setResult(null);
    setError("");
  };

  const selectSample = (sample) => {
    setInputText(sample);
    setResult(null);
    setError("");
  };

  const sentimentClass = result
    ? result.predicted_sentiment.toLowerCase()
    : "";
const wordCount = inputText.trim()
  ? inputText.trim().split(/\s+/).length
  : 0;

const sentenceCount = inputText.trim()
  ? inputText.split(/[.!?]+/).filter((sentence) => sentence.trim()).length
  : 0;
  return (
    <div className="app">
      <header className="navbar">
        <h2>TANGLEX</h2>
        <span>Tamil-English NLP Analyzer</span>
      </header>

      <main className="container">
        <section className="hero">
          <p className="tagline">AI-POWERED LANGUAGE UNDERSTANDING</p>
          <h1>Understand the emotion behind every word.</h1>
          <p>
            Analyze Tamil-English code-mixed text using Natural Language
            Processing.
          </p>

{history.length > 0 && (
  <div className="history">
    <div className="history-header">
      <h3>Recent Analyses</h3>
      <button
        className="history-clear"
        onClick={() => setHistory([])}
      >
        Clear History
      </button>
    </div>

    {history.map((item) => (
      <div className="history-item" key={item.id}>
        <div>
          <strong>
            {item.predicted_sentiment.replace("_", " ")}
          </strong>
          <p>{item.input_text}</p>
          <small>{item.createdAt}</small>
        </div>
      </div>
    ))}
  </div>
)}

        </section>

        <section className="analyzer">
          <h2>Sentiment Analyzer</h2>
          <p>Enter your Tamil-English sentence below.</p>

          <textarea
            value={inputText}
            onChange={(e) => {
              setInputText(e.target.value);
              setResult(null);
              setError("");
            }}
            placeholder="Example: Intha movie romba super ah irukku..."
            maxLength={2000}
          />

          <div className="input-footer">
            <div className="text-statistics">
  <div className="stat-card">
    <span>{wordCount}</span>
    <p>Words</p>
  </div>

  <div className="stat-card">
    <span>{inputText.length}</span>
    <p>Characters</p>
  </div>

  <div className="stat-card">
    <span>{sentenceCount}</span>
    <p>Sentences</p>
  </div>
</div>
            <span>{inputText.length}/2000 characters</span>

            <div className="action-buttons">
              <button
                className="clear-button"
                onClick={clearAll}
                disabled={!inputText && !result && !error}
              >
                Clear
              </button>

              <button onClick={analyzeText} disabled={loading}>
                {loading ? "Analyzing..." : "Analyze Sentiment"}
              </button>
              <button
  className="emotion-button"
  onClick={analyzeEmotion}
  disabled={emotionLoading}
>
  {emotionLoading ? "Detecting Emotion..." : "Detect Emotion"}
</button>
              <button
  onClick={extractKeywords}
  disabled={keywordLoading}
>
  {keywordLoading ? "Extracting..." : "Extract Keywords"}
</button>
<button
  className="aspect-button"
  onClick={analyzeAspects}
  disabled={aspectLoading}
>
  {aspectLoading ? "Analyzing Aspects..." : "Analyze Aspects"}
</button>
<button
  className="normalize-button"
  onClick={normalizeText}
  disabled={normalizeLoading}
>
  {normalizeLoading ? "Normalizing..." : "Normalize Tanglish"}
</button>
            </div>
          </div>

          <div className="samples">
            <h3>Try sample sentences</h3>

            <div className="sample-list">
              {samples.map((sample, index) => (
                <button
                  className="sample-button"
                  key={index}
                  onClick={() => selectSample(sample)}
                >
                  {sample}
                </button>
              ))}
            </div>
          </div>

          {error && <p className="error">{error}</p>}

          {result && (
            <div className={`result ${sentimentClass}`}>
              <h3>Analysis Result</h3>

              <h2>
                {result.predicted_sentiment.replace("_", " ")}
              </h2>

<button
  className="download-button"
  onClick={downloadReport}
>
  Download Analysis Report
</button>

<button
  className="copy-button"
  onClick={copyResult}
>
  Copy Analysis Result
</button>


              <p>Model confidence scores</p>

              {Object.entries(result.confidence).map(([label, score]) => (
                <div className="confidence" key={label}>
                  <div className="confidence-label">
                    <span>{label.replace("_", " ")}</span>
                    <span>{score}%</span>
                  </div>

                  <div className="progress">
                    <div
                      className={`progress-fill ${label.toLowerCase()}`}
                      style={{ width: `${score}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>
          )}
                    {keywordError && <p className="error">{keywordError}</p>}

          {keywordResult && (
            <div className="result">
              <h3>Keyword Extraction Results</h3>

              <p>
                Total Keywords: {keywordResult.total_keywords}
              </p>

              {keywordResult.keywords.length > 0 ? (
                <div className="keyword-list">
                  {keywordResult.keywords.map((item) => (
                    <div className="keyword-item" key={item.keyword}>
                      <strong>{item.keyword}</strong>
                      <span>Frequency: {item.frequency}</span>
                    </div>
                  ))}
                </div>
              ) : (
                <p>No important keywords found.</p>
              )}
            </div>
          )}

{emotionError && <p className="error">{emotionError}</p>}

{emotionResult && (
  <div className="result emotion-result">
    <h3>Emotion Detection Result</h3>

    <h2>
      {emotionResult.predicted_emotion === "Happiness" && "😊"}
      {emotionResult.predicted_emotion === "Sadness" && "😢"}
      {emotionResult.predicted_emotion === "Anger" && "😠"}
      {emotionResult.predicted_emotion === "Fear" && "😨"}
      {emotionResult.predicted_emotion === "Surprise" && "😲"}
      {emotionResult.predicted_emotion === "Neutral" && "😐"}
      {" "}
      {emotionResult.predicted_emotion}
    </h2>

    <p>
      Keyword-based confidence: {emotionResult.confidence}%
    </p>

    <p>Emotion keyword scores</p>

    {Object.entries(emotionResult.emotion_scores).map(
      ([emotion, score]) => (
        <div className="confidence" key={emotion}>
          <div className="confidence-label">
            <span>{emotion}</span>
            <span>{score}</span>
          </div>

          <div className="progress">
            <div
              className="progress-fill"
              style={{
                width: `${
                  Math.max(...Object.values(emotionResult.emotion_scores)) > 0
                    ? (score / Math.max(...Object.values(emotionResult.emotion_scores))) * 100
                    : 0
                }%`
              }}
            />
          </div>
        </div>
      )
    )}
  </div>
)}

{aspectError && <p className="error">{aspectError}</p>}

{aspectResult && (
  <div className="result aspect-result">
    <h3>Aspect-Based Sentiment Analysis</h3>

    {aspectResult.aspects.length === 0 ? (
      <p>No known aspects detected. Try mentioning story, acting, music, or climax.</p>
    ) : (
      aspectResult.aspects.map((item) => (
        <div className="confidence" key={item.aspect}>
          <div className="confidence-label">
            <span>{item.aspect}</span>
            <span>{item.sentiment}</span>
          </div>
        </div>
      ))
    )}

    <p>Total aspects detected: {aspectResult.total_aspects}</p>
  </div>
)}


        </section>
        {normalizeError && <p className="error">{normalizeError}</p>}

{normalizeResult && (
  <div className="result normalize-result">
    <h3>Tanglish Text Normalization</h3>

    <div className="confidence">
      <div className="confidence-label">
        <span>Original Text</span>
      </div>
      <p>{normalizeResult.original_text}</p>
    </div>

    <div className="confidence">
      <div className="confidence-label">
        <span>Normalized Text</span>
      </div>
      <p>{normalizeResult.normalized_text}</p>
    </div>
  </div>
)}
      </main>

      <section className="about">
        <h2>About TANGLEX</h2>

        <p>
          TANGLEX is an AI-powered Tamil-English code-mixed
          language analysis platform. It uses Natural Language
          Processing and Machine Learning to identify sentiment
          in mixed Tamil-English text.
        </p>

        <div className="about-features">
          <div>
            <h3>Natural Language Processing</h3>
            <p>Analyzes Tamil-English code-mixed sentences.</p>
          </div>

          <div>
            <h3>Machine Learning</h3>
            <p>Uses a Character TF-IDF and Logistic Regression baseline.</p>
          </div>

          <div>
            <h3>Sentiment Analysis</h3>
            <p>Classifies text as Positive, Negative, or Mixed feelings.</p>
          </div>
        </div>
      </section>

      <footer>
        TANGLEX | Tamil-English Code-Mixed Language Understanding
      </footer>
    </div>
  );
}

export default App;
