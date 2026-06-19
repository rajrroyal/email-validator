import { Reveal } from './Reveal';
import { FAQ_ITEMS } from '../config/seo';
import { FAQContactCTA } from './FAQContactCTA';

const API_FAQ_INDEX =
  FAQ_ITEMS.findIndex((item) => item.question.toLowerCase().includes('api for developers')) ?? 7;

export function FAQSection() {
  return (
    <section className="section soft-section" id="faq" aria-labelledby="faq-heading">
      <div className="container">
        <Reveal className="section-head">
          <span>FAQ</span>
          <h2 id="faq-heading">Email validation questions answered</h2>
          <p>
            Everything you need to know about verifying email addresses, reducing bounces, and
            keeping your sender reputation healthy with MailMerit.
          </p>
        </Reveal>

        <div className="faq-list">
          {FAQ_ITEMS.map((item, index) => (
            <div key={item.question} className="faq-list__group">
              <Reveal>
                <article className="faq-item">
                  <h3>{item.question}</h3>
                  <p>{item.answer}</p>
                </article>
              </Reveal>
              {index === API_FAQ_INDEX && <FAQContactCTA />}
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
