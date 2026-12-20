const CATEGORY_CLASS = {
  "At Risk": "at-risk",
  Moderate: "moderate",
  Good: "good",
  Excellent: "excellent",
};

function ScoreCard({ result }) {
  if (!result) {
    return (
      <div className="card">
        <div className="score-empty">
          <div className="score-empty-icon">?</div>
          <h3 className="card-title">Your Prediction Will Appear Here</h3>
          <p className="card-subtitle" style={{ marginBottom: 0 }}>
            Fill out the profile and habit controls, then click{" "}
            <strong>Predict Mental Health Score</strong>.
          </p>
        </div>
      </div>
    );
  }

  const slug = CATEGORY_CLASS[result.category] || "moderate";
  const pct = Math.min(100, Math.max(0, (result.predicted_score / 10) * 100));

  return (
    <div className="card" aria-live="polite">
      <div className="score-header">
        <h2 className="card-title" style={{ margin: 0 }}>
          Predicted Score
        </h2>
        <span className={`badge badge-${slug}`}>{result.category}</span>
      </div>

      <div className="score-display">
        <span className="score-number">{result.predicted_score.toFixed(2)}</span>
        <span className="score-max">/ 10</span>
      </div>

      <div className="meter" role="progressbar" aria-valuenow={result.predicted_score} aria-valuemin={1} aria-valuemax={10}>
        <div
          className={`meter-fill meter-${slug}`}
          style={{ width: `${pct}%` }}
        />
      </div>

      <p className="summary-text">{result.summary}</p>

      <h3 className="tips-title">Suggested Focus Areas</h3>
      <ul className="tips-list">
        {result.recommendations.map((tip, index) => (
          <li key={index}>{tip}</li>
        ))}
      </ul>

      <div className="meta-foot">
        <span>Model: {result.model_algorithm}</span>
        <span>Region group: {result.grouped_country}</span>
      </div>
    </div>
  );
}

export default ScoreCard;
