import { useState, useEffect } from 'react';
import { Header } from '../components/Header';
import { HeroSection } from '../components/HeroSection';
import { HowItWorksAnimation } from '../components/HowItWorksAnimation';
import { DashboardPreview } from '../components/DashboardPreview';
import { SecuritySection } from '../components/SecuritySection';
import { FeaturesGrid } from '../components/FeaturesGrid';
import { FAQSection } from '../components/FAQSection';
import { CTASection } from '../components/CTASection';
import { Footer } from '../components/Footer';
import { SEO } from '../components/SEO';

export function LandingPage() {
  const [userEmail, setUserEmail] = useState<string | null>(null);

  useEffect(() => {
    const savedEmail = localStorage.getItem('userEmail');
    if (savedEmail) setUserEmail(savedEmail);
  }, []);

  useEffect(() => {
    if (userEmail) localStorage.setItem('userEmail', userEmail);
    else localStorage.removeItem('userEmail');
  }, [userEmail]);

  return (
    <>
      <SEO />
      <Header
        userEmail={userEmail}
        onLogout={() => setUserEmail(null)}
        onAuthSuccess={setUserEmail}
      />
      <main id="main-content">
        <HeroSection />
        <HowItWorksAnimation />
        <DashboardPreview />
        <SecuritySection />
        <FeaturesGrid />
        <FAQSection />
        <CTASection />
      </main>
      <Footer />
    </>
  );
}
