import { Reveal } from './Reveal';
import iconUser from '../assets/production/images/icon-user.svg';
import iconShield from '../assets/production/images/icon-shield.svg';
import iconCheck from '../assets/production/images/icon-check.svg';
import iconAlert from '../assets/production/images/icon-alert.svg';
import iconBan from '../assets/production/images/icon-ban.svg';
import iconSend from '../assets/production/images/icon-send.svg';
import iconChart from '../assets/production/images/icon-chart.svg';

const steps = [
  {
    num: '01',
    title: 'User enters email',
    description: 'Capture an address from a form, upload, CRM, or API request.',
    icon: iconUser,
  },
  {
    num: '02',
    title: 'MailMerit validates',
    description: 'Syntax, domain, mailbox, disposable, and risk checks are performed.',
    icon: iconShield,
  },
  {
    num: '03',
    title: 'Email verified',
    description: 'Valid addresses are marked safe for campaigns and automations.',
    icon: iconCheck,
  },
  {
    num: '04',
    title: 'Risk detected',
    description: 'Invalid, temporary, and risky emails are blocked before damage is done.',
    icon: iconAlert,
  },
];

const benefits = [
  {
    title: 'Prevent spam signups',
    description: 'Stop disposable and fake emails from entering your product.',
    icon: iconBan,
  },
  {
    title: 'Improve deliverability',
    description: 'Send campaigns to clean, reachable, high-quality addresses.',
    icon: iconSend,
  },
  {
    title: 'Protect reputation',
    description: 'Reduce bounce rates and keep your sender reputation healthy.',
    icon: iconChart,
  },
];

export function HowItWorksAnimation() {
  return (
    <>
      <section className="section" id="how">
        <div className="container">
          <Reveal className="section-head">
            <span>How it works</span>
            <h2>Validate emails in seconds</h2>
            <p>MailMerit uses a clean multi-step process to keep your lists healthy.</p>
          </Reveal>

          <div className="steps-grid">
            {steps.map((step) => (
              <Reveal key={step.num}>
                <article className="step-card">
                  <img src={step.icon} alt="" />
                  <small>{step.num}</small>
                  <h3>{step.title}</h3>
                  <p>{step.description}</p>
                </article>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <section className="section soft-section">
        <div className="container benefits-grid">
          {benefits.map((benefit) => (
            <Reveal key={benefit.title}>
              <article className="benefit-card">
                <img src={benefit.icon} alt="" />
                <div>
                  <h3>{benefit.title}</h3>
                  <p>{benefit.description}</p>
                </div>
              </article>
            </Reveal>
          ))}
        </div>
      </section>
    </>
  );
}
