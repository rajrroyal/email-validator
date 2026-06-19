import { useState } from 'react';
import { Reveal } from './Reveal';
import { ContactModal } from './ContactModal';

export function FAQContactCTA() {
  const [contactOpen, setContactOpen] = useState(false);

  return (
    <>
      <Reveal>
        <article className="faq-item faq-item--contact">
          <h3>Need API access or higher limits?</h3>
          <p>
            Get in touch for API keys, bulk validation, custom volume, and integration support for
            your product or marketing stack.
          </p>
          <button type="button" className="faq-item__contact-link" onClick={() => setContactOpen(true)}>
            Contact us →
          </button>
        </article>
      </Reveal>

      <ContactModal
        isOpen={contactOpen}
        onClose={() => setContactOpen(false)}
        defaultSubject="API access request"
        defaultMessage="Hi MailMerit team, I would like to get API access for email validation."
      />
    </>
  );
}
