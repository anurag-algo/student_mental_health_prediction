import { useEffect, useState } from "react";
import { fetchHealth, fetchMetadata, predictMentalHealth } from "./api/client.js";
import ModelStats from "./components/ModelStats.jsx";
import PredictionForm from "./components/PredictionForm.jsx";
import ScoreCard from "./components/ScoreCard.jsx";
import {
  DEFAULT_FORM_VALUES,
  FALLBACK_OPTIONS,
  PRESET_PROFILES,
} from "./data/defaults.js";

function App() {
  const [formValues, setFormValues] = useState(DEFAULT_FORM_VALUES);
  const [options, setOptions] = useState(FALLBACK_OPTIONS);
  const [modelInfo, setModelInfo] = useState(null);
  const [apiStatus, setApiStatus] = useState("checking");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    let active = true;

    async function loadInitialData() {
      try {
        const [health, metadata] = await Promise.all([
          fetchHealth(),
          fetchMetadata(),
        ]);
        if (!active) return;

        setApiStatus(health.status === "healthy" ? "online" : "offline");
        setOptions({
          genders: metadata.genders,
          countries: metadata.countries,
          academic_levels: metadata.academic_levels,
          platforms: metadata.platforms,
          purposes: metadata.purposes,
          stress_levels: metadata.stress_levels,
        });
        setModelInfo(metadata.model);
      } catch {
        if (!active) return;
        setApiStatus("offline");
      }
    }

    loadInitialData();
    return () => {
      active = false;
    };
  }, []);

  const handleFieldChange = (field, value) => {
    setFormValues((prev) => ({ ...prev, [field]: value }));
  };

  const handleReset = () => {
    setFormValues(DEFAULT_FORM_VALUES);
    setResult(null);
    setError("");
  };

  const handleApplyPreset = (presetKey) => {
    const preset = PRESET_PROFILES[presetKey];
    if (preset) {
      setFormValues(preset);
      setError("");
    }
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError("");
    setIsSubmitting(true);

    try {
      const prediction = await predictMentalHealth(formValues);
      setResult(prediction);
      setApiStatus("online");
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to reach the prediction API. Please try again."
      );
    } finally {
      setIsSubmitting(false);
    }
  };

  const statusLabel =
    apiStatus === "online"
      ? "API Online"
      : apiStatus === "offline"
      ? "API Offline"
      : "Connecting...";

  return (
    <div className="page">
      <header className="header">
        <div className="header-inner">
          <div className="brand">
            <div className="brand-badge">MH</div>
            <div>
              <h1>Student Mental Health Predictor</h1>
              <p>
                Estimate student well-being from social media and daily routines
              </p>
            </div>
          </div>
          <span
            className={`status-pill ${apiStatus === "online" || apiStatus === "offline" ? apiStatus : ""}`}
          >
            <span className="status-dot" />
            {statusLabel}
          </span>
        </div>
      </header>

      <main className="main">
        <PredictionForm
          values={formValues}
          options={options}
          onChange={handleFieldChange}
          onSubmit={handleSubmit}
          onReset={handleReset}
          onApplyPreset={handleApplyPreset}
          isSubmitting={isSubmitting}
          error={error}
        />

        <div className="side-stack">
          <ScoreCard result={result} />
          <ModelStats model={modelInfo} />
        </div>
      </main>

      <footer className="footer">
        <p className="footer-note">
          Educational ML demo — predictions are informational estimates and not
          a medical diagnosis.
        </p>
        <p className="footer-credit">
          &copy; {new Date().getFullYear()} Created by{" "}
          <a
            href="https://www.linkedin.com/in/anurag-prajapati--"
            target="_blank"
            rel="noopener noreferrer"
          >
            Anurag Prajapati
          </a>
        </p>
      </footer>
    </div>
  );
}

export default App;
