import { Reveal } from './Reveal';

export function CTASection() {
  return (
    <section className="cta-section">
      <div className="container">
        <Reveal className="cta-box">
          <div>
            <h2>Start validating today and boost your email success.</h2>
            <p>Clean your list, reduce bounces, and protect sender reputation.</p>
          </div>
          <a href="#validator">Validate Email Now</a>
        </Reveal>
      </div>
    </section>
  );
}
