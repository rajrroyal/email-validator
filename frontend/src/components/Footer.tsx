import { useState } from 'react';
import logo from '../assets/mailmerit-logo.png';
import { ContactModal } from './ContactModal';

export function Footer() {
  const [contactOpen, setContactOpen] = useState(false);

  return (
    <>
      <footer className="site-footer">
        <div className="container footer-compact">
          <div className="footer-compact__row">
            <a className="brand footer-brand" href="/" aria-label="MailMerit home">
              <img src={logo} alt="MailMerit — email validation platform" />
            </a>
            <button type="button" className="footer-contact-btn" onClick={() => setContactOpen(true)}>
              Contact
            </button>
          </div>
          <p className="footer-compact__copyright">
            © 2026 MailMerit. Accurate email validation for better deliverability.
          </p>
        </div>
      </footer>

      <ContactModal isOpen={contactOpen} onClose={() => setContactOpen(false)} />
    </>
  );
}
