import { Reveal } from './Reveal';
import dashboardImage from '../assets/production/images/dashboard-validation.svg';

export function DashboardPreview() {
  return (
    <section className="section" id="features">
      <div className="container split-grid">
        <Reveal className="split-content">
          <span className="pill">Powerful &amp; fast</span>
          <h2>Real-time validation dashboard</h2>
          <p>
            Monitor validation results, detect risky patterns, and understand list quality with a
            clean dashboard made for email teams.
          </p>

          <div className="stats-row">
            <div>
              <strong>99.9%</strong>
              <span>Accuracy</span>
            </div>
            <div>
              <strong>&lt;100ms</strong>
              <span>Response</span>
            </div>
            <div>
              <strong>50M+</strong>
              <span>Validated</span>
            </div>
          </div>

          <a href="#validator" className="primary-link">
            Start validating →
          </a>
        </Reveal>

        <Reveal className="dashboard-card">
          <img src={dashboardImage} alt="MailMerit validation dashboard" />
        </Reveal>
      </div>
    </section>
  );
}
