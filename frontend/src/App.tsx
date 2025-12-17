import { useState, useEffect } from 'react';
import { Header } from './components/Header';
import { HeroSection } from './components/HeroSection';
import { InfoSection } from './components/InfoSection';
import { HowItWorksAnimation } from './components/HowItWorksAnimation';
import { Footer } from './components/Footer';
import { Shield, CheckCircle, Zap, BarChart3 } from 'lucide-react';

export default function App() {
  const [userEmail, setUserEmail] = useState<string | null>(null);

  // Load user email from localStorage on mount
  useEffect(() => {
    const savedEmail = localStorage.getItem('userEmail');
    if (savedEmail) {
      setUserEmail(savedEmail);
    }
  }, []);

  // Save user email to localStorage when it changes
  useEffect(() => {
    if (userEmail) {
      localStorage.setItem('userEmail', userEmail);
    } else {
      localStorage.removeItem('userEmail');
    }
  }, [userEmail]);

  const handleAuthSuccess = (email: string) => {
    setUserEmail(email);
  };

  const handleLogout = () => {
    setUserEmail(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-b from-cyan-50 to-white">
      <Header 
        userEmail={userEmail}
        onLogout={handleLogout}
        onAuthSuccess={handleAuthSuccess}
      />
      <HeroSection />
      
      {/* How It Works Animation */}
      <HowItWorksAnimation />
      
      {/* Info Sections */}
      <InfoSection
        title="Real-Time Email Validation"
        description="Validate email addresses instantly with our advanced algorithms. Detect spam traps, disposable emails, and invalid formats before they affect your campaigns."
        image="https://images.unsplash.com/photo-1762330469123-ce98036eff16?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxlbWFpbCUyMHNlY3VyaXR5JTIwdGVjaG5vbG9neXxlbnwxfHx8fDE3NjQzMzQ0MjV8MA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral"
        icon={Zap}
        imagePosition="right"
        stats={[
          { value: "99.9%", label: "Accuracy" },
          { value: "< 100ms", label: "Response Time" },
          { value: "50M+", label: "Emails Validated" }
        ]}
      />

      <InfoSection
        title="Comprehensive Analytics Dashboard"
        description="Get detailed insights into your email validation results. Track metrics, identify patterns, and make data-driven decisions to improve your email deliverability rates."
        image="https://images.unsplash.com/photo-1763718528755-4bca23f82ac3?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxkYXRhJTIwdmVyaWZpY2F0aW9uJTIwZGFzaGJvYXJkfGVufDF8fHx8MTc2NDMzNDQyNXww&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral"
        icon={BarChart3}
        imagePosition="left"
        stats={[
          { value: "15+", label: "Validation Checks" },
          { value: "24/7", label: "Monitoring" },
          { value: "100%", label: "Privacy Protected" }
        ]}
      />

      <InfoSection
        title="Enterprise-Grade Security"
        description="Your data security is our top priority. We use military-grade encryption and comply with GDPR, CCPA, and other international data protection regulations."
        image="https://images.unsplash.com/photo-1652148555073-4b1d2ecd664c?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&ixid=M3w3Nzg4Nzd8MHwxfHNlYXJjaHwxfHxzaGllbGQlMjBwcm90ZWN0aW9uJTIwc2VjdXJpdHl8ZW58MXx8fHwxNzY0MjY1MDk2fDA&ixlib=rb-4.1.0&q=80&w=1080&utm_source=figma&utm_medium=referral"
        icon={Shield}
        imagePosition="right"
        stats={[
          { value: "256-bit", label: "Encryption" },
          { value: "ISO 27001", label: "Certified" },
          { value: "GDPR", label: "Compliant" }
        ]}
      />

      {/* Features Grid */}
      <section className="py-20 px-6 bg-cyan-50">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-center mb-4 text-[#17a2b8]">Why Choose Us</h2>
          <p className="text-center text-slate-600 mb-12 max-w-2xl mx-auto">
            Powerful features designed to protect your email campaigns and improve deliverability
          </p>
          
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
            {[
              {
                icon: CheckCircle,
                title: "Syntax Validation",
                description: "Check email format and structure"
              },
              {
                icon: Shield,
                title: "Spam Trap Detection",
                description: "Identify and remove spam traps"
              },
              {
                icon: Zap,
                title: "Bulk Validation",
                description: "Process thousands of emails at once"
              },
              {
                icon: BarChart3,
                title: "API Integration",
                description: "Easy integration with your systems"
              }
            ].map((feature, index) => (
              <div key={index} className="bg-white p-6 rounded-xl shadow-sm hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-[#17a2b8]/10 rounded-lg flex items-center justify-center mb-4">
                  <feature.icon className="w-6 h-6 text-[#17a2b8]" />
                </div>
                <h3 className="mb-2">{feature.title}</h3>
                <p className="text-slate-600">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <Footer />
    </div>
  );
}