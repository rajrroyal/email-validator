import { Reveal } from './Reveal';
import iconMail from '../assets/production/images/icon-mail.svg';
import iconFilter from '../assets/production/images/icon-filter.svg';
import iconDatabase from '../assets/production/images/icon-database.svg';
import iconCode from '../assets/production/images/icon-code.svg';

const features = [
  {
    title: 'Syntax validation',
    description: 'Check email format and common typing mistakes instantly.',
    icon: iconMail,
  },
  {
    title: 'Spam trap detection',
    description: 'Detect risky addresses that can damage campaign performance.',
    icon: iconFilter,
  },
  {
    title: 'Bulk validation',
    description: 'Upload and process thousands of emails from your list.',
    icon: iconDatabase,
  },
  {
    title: 'API integration',
    description: 'Add validation directly into your signup forms and apps.',
    icon: iconCode,
  },
];

export function FeaturesGrid() {
  return (
    <section className="section" id="api">
      <div className="container">
        <Reveal className="section-head">
          <span>Built for every need</span>
          <h2>Everything you need to validate emails</h2>
        </Reveal>

        <div className="feature-grid">
          {features.map((feature) => (
            <Reveal key={feature.title}>
              <article className="feature-card">
                <img src={feature.icon} alt="" role="presentation" />
                <h3>{feature.title}</h3>
                <p>{feature.description}</p>
              </article>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}
