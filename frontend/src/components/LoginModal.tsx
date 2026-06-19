import { useState, useEffect } from 'react';
import logo from '../assets/mailmerit-logo.png';

interface LoginModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSuccess?: (email: string) => void;
}

export function LoginModal({ isOpen, onClose, onSuccess }: LoginModalProps) {
  const [activeTab, setActiveTab] = useState<'login' | 'signup'>('login');
  const [formData, setFormData] = useState({
    email: '',
    password: '',
    name: '',
  });
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (isOpen) {
      setError(null);
      setSubmitting(false);
    } else {
      setFormData({ email: '', password: '', name: '' });
      setActiveTab('login');
    }
  }, [isOpen]);

  useEffect(() => {
    if (!isOpen) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    document.addEventListener('keydown', onKey);
    document.body.style.overflow = 'hidden';
    return () => {
      document.removeEventListener('keydown', onKey);
      document.body.style.overflow = '';
    };
  }, [isOpen, onClose]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSubmitting(true);

    try {
      const apiBase = import.meta.env.VITE_API_BASE_URL || '';
      const endpoint = activeTab === 'login' ? '/auth/login' : '/auth/signup';

      const payload: Record<string, string> = {
        email: formData.email,
        password: formData.password,
      };

      if (activeTab === 'signup' && formData.name) {
        payload.name = formData.name;
      }

      const res = await fetch(`${apiBase}${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });

      const data = await res.json();

      if (!res.ok || !data.success) {
        const errorMsg =
          data.detail || data.message || `${activeTab === 'login' ? 'Login' : 'Signup'} failed.`;
        setError(errorMsg);
        setSubmitting(false);
        return;
      }

      onSuccess?.(formData.email);
      onClose();
    } catch {
      setError('Network error. Please try again.');
      setSubmitting(false);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData((prev) => ({
      ...prev,
      [e.target.name]: e.target.value,
    }));
  };

  if (!isOpen) return null;

  return (
    <div className="auth-overlay" onClick={onClose} role="presentation">
      <div
        className="auth-modal"
        onClick={(e) => e.stopPropagation()}
        role="dialog"
        aria-modal="true"
        aria-labelledby="auth-modal-title"
      >
        <button type="button" className="auth-modal__close" onClick={onClose} aria-label="Close">
          ×
        </button>

        <div className="auth-modal__brand">
          <img src={logo} alt="MailMerit" />
        </div>

        <div className="auth-modal__tabs">
          <button
            type="button"
            className={activeTab === 'login' ? 'active' : ''}
            onClick={() => {
              setActiveTab('login');
              setError(null);
            }}
          >
            Login
          </button>
          <button
            type="button"
            className={activeTab === 'signup' ? 'active' : ''}
            onClick={() => {
              setActiveTab('signup');
              setError(null);
            }}
          >
            Sign Up
          </button>
        </div>

        <form onSubmit={handleSubmit} className="auth-modal__form">
          <h2 id="auth-modal-title" className="auth-modal__title">
            {activeTab === 'login' ? 'Welcome back' : 'Create your account'}
          </h2>
          <p className="auth-modal__subtitle">
            {activeTab === 'login'
              ? 'Sign in to access your MailMerit dashboard.'
              : 'Start validating emails with confidence.'}
          </p>

          {activeTab === 'signup' && (
            <div className="auth-field">
              <label htmlFor="auth-name">Full name</label>
              <input
                id="auth-name"
                type="text"
                name="name"
                value={formData.name}
                onChange={handleChange}
                placeholder="Jane Doe"
                required
                autoComplete="name"
              />
            </div>
          )}

          <div className="auth-field">
            <label htmlFor="auth-email">Email address</label>
            <input
              id="auth-email"
              type="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              placeholder="you@company.com"
              required
              autoComplete="email"
            />
          </div>

          <div className="auth-field">
            <label htmlFor="auth-password">Password</label>
            <input
              id="auth-password"
              type="password"
              name="password"
              value={formData.password}
              onChange={handleChange}
              placeholder="••••••••"
              required
              autoComplete={activeTab === 'login' ? 'current-password' : 'new-password'}
            />
          </div>

          {activeTab === 'login' && (
            <div className="auth-modal__forgot">
              <button type="button">Forgot password?</button>
            </div>
          )}

          {error && <div className="auth-modal__error">{error}</div>}

          <button type="submit" className="auth-modal__submit" disabled={submitting}>
            {submitting
              ? activeTab === 'login'
                ? 'Signing in…'
                : 'Creating account…'
              : activeTab === 'login'
                ? 'Sign in'
                : 'Create account'}
          </button>

          {activeTab === 'signup' && (
            <p className="auth-modal__terms">
              By signing up, you agree to our{' '}
              <a href="/terms" target="_blank" rel="noopener noreferrer">
                Terms of Service
              </a>{' '}
              and{' '}
              <a href="/privacy" target="_blank" rel="noopener noreferrer">
                Privacy Policy
              </a>
              .
            </p>
          )}
        </form>
      </div>
    </div>
  );
}
