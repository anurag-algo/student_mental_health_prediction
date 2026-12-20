import { useState } from "react";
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
  const [options] = useState(FALLBACK_OPTIONS);
  const [result] = useState(null);
  const [modelInfo] = useState(null);
  const [error, setError] = useState("");
  const [isSubmitting] = useState(false);

  const handleFieldChange = (field, value) => {
    setFormValues((prev) => ({ ...prev, [field]: value }));
  };

  const handleReset = () => {
    setFormValues(DEFAULT_FORM_VALUES);
    setError("");
  };

  const handleApplyPreset = (presetKey) => {
    const preset = PRESET_PROFILES[presetKey];
    if (preset) {
      setFormValues(preset);
      setError("");
    }
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    setError("API integration pending.");
  };

  return (
    <div className="page">
      <header className="header">
        <div className="header-inner">
          <div className="brand">
            <div className="brand-badge">MH</div>
            <div>
              <h1>Student Mental Health Predictor</h1>
              <p>Estimate student well-being from social media and daily routines</p>
            </div>
          </div>
          <span className="status-pill">
            <span className="status-dot" />
            Connecting...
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
        Educational ML demo — predictions are informational estimates and not a
        medical diagnosis.
      </footer>
    </div>
  );
}

export default App;
