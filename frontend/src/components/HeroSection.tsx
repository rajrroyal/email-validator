import { useState } from 'react';
import { Reveal } from './Reveal';
import { ValidationResultCard } from './ValidationResultCard';
import type { ValidationResponse } from '../types/validation';
import heroImage from '../assets/production/images/hero-email-security.svg';

export function HeroSection() {
  const [email, setEmail] = useState('');
  const [validationResult, setValidationResult] = useState<ValidationResponse['result']>(null);
  const [isValidating, setIsValidating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [remaining, setRemaining] = useState<number | null>(null);

  const handleValidate = async () => {
    if (!email.trim()) return;

    setIsValidating(true);
    setError(null);
    setValidationResult(null);

    try {
      const apiBase = import.meta.env.VITE_API_BASE_URL || '';
      const res = await fetch(`${apiBase}/validate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: email.trim() }),
      });

      const data: ValidationResponse = await res.json();

      if (!data.success) {
        setError(data.error || 'Validation failed');
        return;
      }

      if (data.result) {
        setValidationResult(data.result);
        setRemaining(data.remaining);
      } else {
        setError('No validation result received');
      }
    } catch {
      setError('Network error. Please try again.');
    } finally {
      setIsValidating(false);
    }
  };

  return (
    <section className={`hero ${validationResult ? 'hero--with-result' : ''}`}>
      <div className="container hero-grid">
        <div className="hero-content">
          <Reveal>
            <div className="eyebrow">⚡ Try our email validator for free</div>
            <h1>
              Accurate Email Validation. <span>Better Deliverability.</span>
            </h1>
            <p>
              Protect your sender reputation and improve campaign results by detecting invalid,
              disposable, risky, and spam-trap email addresses before you send.
            </p>

            <form
              className="validator-card"
              id="validator"
              onSubmit={(e) => {
                e.preventDefault();
                handleValidate();
              }}
            >
              <div className="input-wrap">
                <span>@</span>
                <input
                  type="email"
                  placeholder="Enter email address to validate..."
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                />
              </div>
              <button type="submit" disabled={isValidating || !email.trim()}>
                {isValidating ? 'Validating...' : 'Validate Email'}
              </button>
            </form>

            {error && <div className="form-error">{error}</div>}
            {remaining !== null && (
              <p className="remaining-note">Remaining validations today: {remaining}</p>
            )}

            <div className="trust-row">
              <span>✓ No credit card required</span>
              <span>✓ GDPR-ready</span>
              <span>✓ Instant results</span>
            </div>
          </Reveal>
        </div>

        <Reveal className="hero-visual">
          <img src={heroImage} alt="Email validation illustration" />
        </Reveal>
      </div>

      {validationResult && (
        <div className="container hero-result-wrap">
          <ValidationResultCard result={validationResult} />
        </div>
      )}
    </section>
  );
}
