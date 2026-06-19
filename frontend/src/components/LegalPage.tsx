import { useEffect } from 'react';
import logo from '../assets/mailmerit-logo.png';
import { Footer } from './Footer';
import type { LegalDocument } from '../content/legal';

type LegalPageProps = {
  legal: LegalDocument;
};

export function LegalPage({ legal }: LegalPageProps) {
  useEffect(() => {
    window.document.title = `${legal.title} — MailMerit`;
    const meta = window.document.querySelector('meta[name="description"]');
    if (meta) meta.setAttribute('content', legal.metaDescription);
    window.scrollTo(0, 0);
  }, [legal]);

  return (
    <>
      <header className="site-header">
        <div className="container header-inner header-inner--simple">
          <a href="/" className="brand" aria-label="MailMerit home">
            <img src={logo} alt="MailMerit logo" />
          </a>
          <a href="/" className="header-btn">
            Back to home
          </a>
        </div>
      </header>

      <main className="legal-page">
        <div className="container">
          <article className="legal-card">
            <header className="legal-card__header">
              <h1>{legal.title}</h1>
              <p className="legal-card__updated">Last updated: {legal.lastUpdated}</p>
            </header>

            {legal.sections.map((section) => (
              <section key={section.heading} className="legal-section">
                <h2>{section.heading}</h2>
                {section.paragraphs.map((paragraph) => (
                  <p key={paragraph.slice(0, 40)}>{paragraph}</p>
                ))}
              </section>
            ))}
          </article>
        </div>
      </main>

      <Footer />
    </>
  );
}
