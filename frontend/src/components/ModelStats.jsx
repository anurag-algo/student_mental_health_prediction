function ModelStats({ model }) {
  if (!model) {
    return null;
  }

  return (
    <div className="card">
      <h3 className="card-title">Model Performance</h3>
      <p className="card-subtitle" style={{ marginBottom: 0 }}>
        {model.algorithm} evaluated on held-out test data.
      </p>
      <div className="stats-grid">
        <div className="stat-item">
          <div className="stat-label">R² Score</div>
          <div className="stat-val">{Number(model.r2_score).toFixed(3)}</div>
        </div>
        <div className="stat-item">
          <div className="stat-label">MAE</div>
          <div className="stat-val">{Number(model.mae).toFixed(3)}</div>
        </div>
        <div className="stat-item">
          <div className="stat-label">RMSE</div>
          <div className="stat-val">{Number(model.rmse).toFixed(3)}</div>
        </div>
        <div className="stat-item">
          <div className="stat-label">Samples</div>
          <div className="stat-val">
            {Number(model.training_samples).toLocaleString()}
          </div>
        </div>
      </div>
    </div>
  );
}

export default ModelStats;
