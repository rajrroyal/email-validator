import React, { useState } from "react";

const DAILY_LIMIT = 10;

export default function App() {
  const [email, setEmail] = useState("");
  const [remaining, setRemaining] = useState(DAILY_LIMIT);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setResult(null);

    const trimmed = email.trim();
    if (!trimmed) {
      setError("Please enter an email address.");
      return;
    }

    setLoading(true);
    try {
      // Call FastAPI public endpoint: POST /validate
      // This endpoint validates email, enforces daily limit (10/day), and returns result
      // Use VITE_API_BASE_URL from .env or default to FastAPI port
      const apiBaseUrl = import.meta.env.VITE_API_BASE_URL || "http://localhost:8001";
      const response = await fetch(`${apiBaseUrl}/validate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ email: trimmed }),
        credentials: "include",
      });

      const data = await response.json();

      if (response.ok && data.success) {
        setResult(data.result);
        if (typeof data.remaining === "number") {
          setRemaining(data.remaining);
        }
      } else {
        setError(data.error || "Validation failed. Please try again.");
        if (typeof data.remaining === "number") {
          setRemaining(data.remaining);
        }
      }
    } catch (err) {
      setError("Network error. Please check your connection and try again.");
    } finally {
      setLoading(false);
    }
  };

  const badgeClass =
    result?.final_status === "valid"
      ? "bg-success"
      : result?.final_status === "risky"
      ? "bg-warning"
      : "bg-danger";

  return (
    <div className="container py-5">
      <header className="text-center mb-5">
        <h1 className="display-4">Verify Emails Instantly</h1>
        <p className="lead">
          Free tier: <strong>10 validations per day</strong> per user or guest.
        </p>
      </header>

      <form
        className="row justify-content-center mb-3"
        onSubmit={handleSubmit}
        noValidate
      >
        <div className="col-md-4">
          <input
            type="email"
            className="form-control form-control-lg"
            placeholder="Enter email address"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
        </div>
        <div className="col-md-2 mt-3 mt-md-0">
          <button
            type="submit"
            className="btn btn-primary btn-lg w-100"
            disabled={loading}
          >
            {loading ? "Validating..." : "Validate"}
          </button>
        </div>
      </form>

      <p className="text-center text-muted mb-3">
        Remaining today: {remaining} / {DAILY_LIMIT}
      </p>

      {error && (
        <div className="alert alert-danger text-center">{error}</div>
      )}

      {result && (
        <div className="card mx-auto mt-4" style={{ maxWidth: 600 }}>
          <div className="card-header">
            Result for <strong>{email}</strong>
          </div>
          <div className="card-body">
            <p>
              <strong>Final status:</strong>{" "}
              <span className={`badge ${badgeClass}`}>{result.final_status}</span>
            </p>
            <p>
              <strong>Deliverability score:</strong>{" "}
              {result.deliverability_score}/100
            </p>
            <p>
              <strong>Syntax valid:</strong>{" "}
              {result.syntax_valid ? "✓ Yes" : "✗ No"}
            </p>
            <p>
              <strong>MX records found:</strong>{" "}
              {result.mx_records?.length
                ? result.mx_records.join(", ")
                : "None"}
            </p>
            <p>
              <strong>SMTP connect:</strong>{" "}
              {result.smtp_connect ? "✓ Yes" : "✗ No"}
            </p>
            <p>
              <strong>Inbox exists:</strong>{" "}
              {result.inbox_exists ? "✓ Yes" : "✗ No"}
            </p>
            <p>
              <strong>Catch-all detected:</strong>{" "}
              {result.catch_all_detected ? "⚠ Yes" : "No"}
            </p>
            <p>
              <strong>Disposable domain:</strong>{" "}
              {result.disposable ? "⚠ Yes" : "No"}
            </p>
            <p>
              <strong>Domain age:</strong> {result.domain_age_days} days
            </p>
          </div>
        </div>
      )}

      <section className="mt-5">
        <div className="row">
          <div className="col-md-4">
            <h3>Real-time checks</h3>
            <p>
              Syntax, MX, SMTP and catch-all detection to keep your lists clean.
            </p>
          </div>
          <div className="col-md-4">
            <h3>Developer friendly</h3>
            <p>REST API ready when you are. Start with the free tier.</p>
          </div>
          <div className="col-md-4">
            <h3>Privacy first</h3>
            <p>No email content stored, only validation metadata.</p>
          </div>
        </div>
      </section>
    </div>
  );
}


