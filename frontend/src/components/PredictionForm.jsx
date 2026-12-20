function PredictionForm({
  values,
  options,
  onChange,
  onSubmit,
  onReset,
  onApplyPreset,
  isSubmitting,
  error,
}) {
  const handleNumber = (field, parseFn = Number) => (event) => {
    onChange(field, parseFn(event.target.value));
  };

  const handleSelect = (field) => (event) => {
    onChange(field, event.target.value);
  };

  return (
    <form className="card" onSubmit={onSubmit}>
      <h2 className="card-title">Student Profile &amp; Daily Habits</h2>
      <p className="card-subtitle">
        Adjust lifestyle and social media indicators to estimate a mental health
        score on a 1–10 scale.
      </p>

      <div className="section">
        <p className="section-label">Student Profile</p>
        <div className="grid-2">
          <div className="field">
            <label htmlFor="age">Age</label>
            <input
              id="age"
              type="number"
              min="15"
              max="35"
              step="1"
              value={values.age}
              onChange={handleNumber("age", (v) => parseInt(v, 10) || 15)}
              required
            />
          </div>

          <div className="field">
            <label htmlFor="gender">Gender</label>
            <select
              id="gender"
              value={values.gender}
              onChange={handleSelect("gender")}
            >
              {options.genders.map((g) => (
                <option key={g} value={g}>
                  {g}
                </option>
              ))}
            </select>
          </div>

          <div className="field">
            <label htmlFor="country">Country</label>
            <select
              id="country"
              value={values.country}
              onChange={handleSelect("country")}
            >
              {options.countries.map((c) => (
                <option key={c} value={c}>
                  {c}
                </option>
              ))}
            </select>
          </div>

          <div className="field">
            <label htmlFor="academic_level">Academic Level</label>
            <select
              id="academic_level"
              value={values.academic_level}
              onChange={handleSelect("academic_level")}
            >
              {options.academic_levels.map((level) => (
                <option key={level} value={level}>
                  {level}
                </option>
              ))}
            </select>
          </div>
        </div>
      </div>

      <div className="section">
        <p className="section-label">Social Media Habits</p>
        <div className="grid-2">
          <div className="field">
            <label htmlFor="most_used_platform">Most Used Platform</label>
            <select
              id="most_used_platform"
              value={values.most_used_platform}
              onChange={handleSelect("most_used_platform")}
            >
              {options.platforms.map((platform) => (
                <option key={platform} value={platform}>
                  {platform}
                </option>
              ))}
            </select>
          </div>

          <div className="field">
            <label htmlFor="purpose_of_use">Primary Purpose</label>
            <select
              id="purpose_of_use"
              value={values.purpose_of_use}
              onChange={handleSelect("purpose_of_use")}
            >
              {options.purposes.map((purpose) => (
                <option key={purpose} value={purpose}>
                  {purpose}
                </option>
              ))}
            </select>
          </div>

          <div className="field">
            <div className="field-header">
              <label htmlFor="avg_daily_usage_hours">Daily Usage</label>
              <span className="field-value">
                {Number(values.avg_daily_usage_hours).toFixed(1)} hrs
              </span>
            </div>
            <input
              id="avg_daily_usage_hours"
              type="range"
              min="0"
              max="24"
              step="0.1"
              value={values.avg_daily_usage_hours}
              onChange={handleNumber("avg_daily_usage_hours", parseFloat)}
            />
          </div>

          <div className="field">
            <div className="field-header">
              <label htmlFor="daily_unlocks">Daily Phone Unlocks</label>
              <span className="field-value">{values.daily_unlocks}x</span>
            </div>
            <input
              id="daily_unlocks"
              type="range"
              min="0"
              max="350"
              step="1"
              value={values.daily_unlocks}
              onChange={handleNumber("daily_unlocks", (v) => parseInt(v, 10))}
            />
          </div>
        </div>
      </div>

      <div className="section">
        <p className="section-label">Daily Routine &amp; Stress</p>
        <div className="grid-2">
          <div className="field">
            <div className="field-header">
              <label htmlFor="study_hours">Study Hours / Day</label>
              <span className="field-value">
                {Number(values.study_hours).toFixed(1)} hrs
              </span>
            </div>
            <input
              id="study_hours"
              type="range"
              min="0"
              max="24"
              step="0.1"
              value={values.study_hours}
              onChange={handleNumber("study_hours", parseFloat)}
            />
          </div>

          <div className="field">
            <div className="field-header">
              <label htmlFor="physical_activity_hours">
                Physical Activity / Day
              </label>
              <span className="field-value">
                {Number(values.physical_activity_hours).toFixed(1)} hrs
              </span>
            </div>
            <input
              id="physical_activity_hours"
              type="range"
              min="0"
              max="24"
              step="0.1"
              value={values.physical_activity_hours}
              onChange={handleNumber("physical_activity_hours", parseFloat)}
            />
          </div>

          <div className="field">
            <div className="field-header">
              <label htmlFor="sleep_hours_per_night">Sleep / Night</label>
              <span className="field-value">
                {Number(values.sleep_hours_per_night).toFixed(1)} hrs
              </span>
            </div>
            <input
              id="sleep_hours_per_night"
              type="range"
              min="0"
              max="24"
              step="0.1"
              value={values.sleep_hours_per_night}
              onChange={handleNumber("sleep_hours_per_night", parseFloat)}
            />
          </div>

          <div className="field">
            <label htmlFor="stress_level">Stress Level</label>
            <select
              id="stress_level"
              value={values.stress_level}
              onChange={handleSelect("stress_level")}
            >
              {options.stress_levels.map((level) => (
                <option key={level} value={level}>
                  {level}
                </option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {error && (
        <div className="alert" role="alert">
          {error}
        </div>
      )}

      <div className="form-actions">
        <button type="submit" className="btn btn-primary" disabled={isSubmitting}>
          {isSubmitting ? "Predicting..." : "Predict Mental Health Score"}
        </button>
        <button
          type="button"
          className="btn btn-secondary"
          onClick={() => onApplyPreset("balanced")}
          disabled={isSubmitting}
        >
          Balanced Sample
        </button>
        <button
          type="button"
          className="btn btn-secondary"
          onClick={() => onApplyPreset("highRisk")}
          disabled={isSubmitting}
        >
          High-Risk Sample
        </button>
        <button
          type="button"
          className="btn btn-secondary"
          onClick={onReset}
          disabled={isSubmitting}
        >
          Reset
        </button>
      </div>
    </form>
  );
}

export default PredictionForm;
