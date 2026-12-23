
import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState("");

  const handleScan = async () => {
    if (!file) {
      setError("Please select a project file first.");
      return;
    }

    setLoading(true);
    setError("");
    setResults(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:8001/upload", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Scan failed");
      }

      setResults(data);
    } catch (err) {
      setError(err.message || "Unable to connect to backend.");
    } finally {
      setLoading(false);
    }
  };

  const vulnerabilities = results?.results?.flatMap(
    (item) => item.vulnerabilities || []
  ) || [];

  const countBySeverity = (severity) =>
    vulnerabilities.filter(
      (v) => (v.severity || "").toLowerCase() === severity.toLowerCase()
    ).length;

  return (
    <div className="app">
      <aside className="sidebar">
        <h2>🛡️ Night Watch</h2>
        <p className="side-label">SECURITY PLATFORM</p>
        <div className="nav-item active">▦ Dashboard</div>
        <div className="nav-item">⌕ Dependency Scanner</div>
        <div className="nav-item">⚠ Vulnerabilities</div>
        <div className="nav-item">✦ AI Analysis</div>
        <div className="sidebar-bottom">Dependency Night Watch<br />Security made smarter.</div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div>
            <p className="eyebrow">SECURITY OVERVIEW</p>
            <h1>Dashboard</h1>
          </div>
          <span className="status">● Local AI enabled</span>
        </header>

        <section className="welcome">
          <div>
            <p className="eyebrow">DEPENDENCY NIGHT WATCH</p>
            <h2>Stay ahead of dependency risks.</h2>
            <p>Scan your project, detect vulnerabilities and get AI-powered security recommendations.</p>
          </div>
          <div className="shield">🛡️</div>
        </section>

        <section className="stats">
          {[
            ["Dependencies scanned", results?.dependencies_scanned ?? "—"],
            ["Total vulnerabilities", results ? vulnerabilities.length : "—"],
            ["Critical", results ? countBySeverity("critical") : "—"],
            ["High", results ? countBySeverity("high") : "—"],
          ].map(([label, value]) => (
            <div className="stat-card" key={label}>
              <p>{label}</p>
              <h2>{value}</h2>
            </div>
          ))}
        </section>

        <section className="panel">
          <h2>Scan your project</h2>
          <p className="muted">Upload a ZIP, requirements.txt or package.json file.</p>

          <label className="upload-area">
            <span className="upload-icon">↑</span>
            <strong>{file ? file.name : "Choose a project file"}</strong>
            <span>Click to browse your computer</span>
            <input
              type="file"
              accept=".zip,.txt,.json"
              onChange={(e) => setFile(e.target.files[0])}
            />
          </label>

          <button onClick={handleScan} disabled={loading}>
            {loading ? "Scanning project..." : "Start Security Scan →"}
          </button>

          {error && <p className="error">{error}</p>}
        </section>

        {results && (
          <>
            <section className="panel">
              <h2>Scan results</h2>
              <p className="muted">{results.filename} · {results.dependencies_scanned} dependencies scanned</p>

              {vulnerabilities.length === 0 ? (
                <p>No vulnerabilities were reported by the scanner.</p>
              ) : (
                vulnerabilities.map((v, index) => (
                  <div className="result-row" key={index}>
                    <strong>{v.id || v.vulnerability_id || "Vulnerability"}</strong>
                    <span className="severity">{v.severity || "Unknown"}</span>
                    <p>{v.summary || v.description || "No description provided."}</p>
                  </div>
                ))
              )}
            </section>

            <section className="panel">
              <h2>✦ AI Security Analysis</h2>
              {results.ai_analysis?.success ? (
                <pre className="ai-text">{results.ai_analysis.analysis}</pre>
              ) : (
                <p className="muted">
                  {results.ai_analysis?.error || "AI analysis is not available for this scan."}
                </p>
              )}
            </section>
          </>
        )}

        <footer>Dependency Night Watch · Intelligent Dependency Security</footer>
      </main>
    </div>
  );
}

export default App;