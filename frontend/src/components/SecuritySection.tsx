import { Reveal } from './Reveal';
import securityImage from '../assets/production/images/security-shield.svg';

export function SecuritySection() {
  return (
    <section className="section soft-section" id="security">
      <div className="container split-grid reverse">
        <Reveal className="security-art">
          <img src={securityImage} alt="Security shield illustration" />
        </Reveal>

        <Reveal className="split-content">
          <span className="pill">Enterprise-grade security</span>
          <h2>Your data security is our priority</h2>
          <p>
            Keep customer email data protected with secure processing, privacy-first workflows,
            and compliance-ready controls.
          </p>

          <ul className="check-list">
            <li>256-bit encryption ready</li>
            <li>Privacy-first data processing</li>
            <li>GDPR and CCPA-friendly workflows</li>
            <li>Secure API access</li>
          </ul>
        </Reveal>
      </div>
    </section>
  );
}
