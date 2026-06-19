import { useState, useEffect } from 'react';
import logo from '../assets/mailmerit-logo.png';

interface ContactModalProps {
  isOpen: boolean;
  onClose: () => void;
  defaultSubject?: string;
  defaultMessage?: string;
}

export function ContactModal({
  isOpen,
  onClose,
  defaultSubject = '',
  defaultMessage = '',
}: ContactModalProps) {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    subject: defaultSubject,
    message: defaultMessage,
  });
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  useEffect(() => {
    if (isOpen) {
      setError(null);
      setSuccess(null);
      setSubmitting(false);
      setFormData({
        name: '',
        email: '',
        subject: defaultSubject,
        message: defaultMessage,
      });
    } else {
      setFormData({ name: '', email: '', subject: '', message: '' });
    }
  }, [isOpen, defaultSubject, defaultMessage]);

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

  const handleChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>,
  ) => {
    setFormData((prev) => ({
      ...prev,
      [e.target.name]: e.target.value,
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSuccess(null);
    setSubmitting(true);

    try {
      const apiBase = import.meta.env.VITE_API_BASE_URL || '';
      const res = await fetch(`${apiBase}/contact`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData),
      });

      const data = await res.json();

      if (!res.ok || !data.success) {
        setError(data.detail || data.message || 'Could not send your message.');
        setSubmitting(false);
        return;
      }

      setSuccess(data.message || 'Message sent successfully.');
      setFormData({ name: '', email: '', subject: '', message: '' });
      setSubmitting(false);
    } catch {
      setError('Network error. Please try again.');
      setSubmitting(false);
    }
  };

  if (!isOpen) return null;

  return (
    <div className="auth-overlay" onClick={onClose} role="presentation">
      <div
        className="auth-modal auth-modal--contact"
        onClick={(e) => e.stopPropagation()}
        role="dialog"
        aria-modal="true"
        aria-labelledby="contact-modal-title"
      >
        <button type="button" className="auth-modal__close" onClick={onClose} aria-label="Close">
          ×
        </button>

        <div className="auth-modal__brand">
          <img src={logo} alt="MailMerit" />
        </div>

        <form onSubmit={handleSubmit} className="auth-modal__form">
          <h2 id="contact-modal-title" className="auth-modal__title">
            Contact us
          </h2>
          <p className="auth-modal__subtitle">
            Send us a message and we will get back to you as soon as we can.
          </p>

          {success ? (
            <div className="auth-modal__success">{success}</div>
          ) : (
            <>
              <div className="auth-field">
                <label htmlFor="contact-name">Full name</label>
                <input
                  id="contact-name"
                  type="text"
                  name="name"
                  value={formData.name}
                  onChange={handleChange}
                  placeholder="Jane Doe"
                  required
                  autoComplete="name"
                />
              </div>

              <div className="auth-field">
                <label htmlFor="contact-email">Email address</label>
                <input
                  id="contact-email"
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
                <label htmlFor="contact-subject">Subject (optional)</label>
                <input
                  id="contact-subject"
                  type="text"
                  name="subject"
                  value={formData.subject}
                  onChange={handleChange}
                  placeholder="How can we help?"
                  autoComplete="off"
                />
              </div>

              <div className="auth-field">
                <label htmlFor="contact-message">Message</label>
                <textarea
                  id="contact-message"
                  name="message"
                  value={formData.message}
                  onChange={handleChange}
                  placeholder="Tell us what you need..."
                  required
                  rows={5}
                />
              </div>

              {error && <div className="auth-modal__error">{error}</div>}

              <button type="submit" className="auth-modal__submit" disabled={submitting}>
                {submitting ? 'Sending…' : 'Send message'}
              </button>
            </>
          )}
        </form>
      </div>
    </div>
  );
}
