import { useState, useEffect } from 'react';
import { Mail, Shield, CheckCircle, XCircle, AlertTriangle } from 'lucide-react';
import { motion, AnimatePresence } from 'motion/react';

export function HowItWorksAnimation() {
  const [step, setStep] = useState(0);
  const [isPlaying, setIsPlaying] = useState(true);

  const steps = [
    {
      title: 'User Enters Email',
      description: 'You input an email address you want to validate',
      icon: Mail,
      color: 'blue'
    },
    {
      title: 'SpamSlap Validates',
      description: 'Our system checks the email against multiple validation criteria',
      icon: Shield,
      color: 'purple'
    },
    {
      title: 'Email Verified',
      description: 'Valid emails are approved and safe to use',
      icon: CheckCircle,
      color: 'green'
    },
    {
      title: 'Spam Detected',
      description: 'Invalid, disposable, or spam emails are blocked',
      icon: XCircle,
      color: 'red'
    }
  ];

  useEffect(() => {
    if (!isPlaying) return;
    
    const timer = setInterval(() => {
      setStep((prevStep) => (prevStep + 1) % steps.length);
    }, 3000);

    return () => clearInterval(timer);
  }, [isPlaying, steps.length]);

  const getColorClasses = (color: string) => {
    const colors = {
      blue: {
        bg: 'bg-[#17a2b8]/10',
        text: 'text-[#17a2b8]',
        border: 'border-[#17a2b8]/30',
        glow: 'shadow-[#17a2b8]/50'
      },
      purple: {
        bg: 'bg-purple-100',
        text: 'text-purple-600',
        border: 'border-purple-300',
        glow: 'shadow-purple-500/50'
      },
      green: {
        bg: 'bg-[#a4d233]/10',
        text: 'text-[#a4d233]',
        border: 'border-[#a4d233]/30',
        glow: 'shadow-[#a4d233]/50'
      },
      red: {
        bg: 'bg-rose-100',
        text: 'text-rose-600',
        border: 'border-rose-300',
        glow: 'shadow-rose-500/50'
      }
    };
    return colors[color as keyof typeof colors];
  };

  return (
    <section className="py-20 px-6 bg-white">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-12">
          <h2 className="text-[#17a2b8] mb-3">How SpamSlap Protects You</h2>
          <p className="text-slate-600 max-w-2xl mx-auto">
            Validating email addresses before you send prevents spam and protects your sender reputation
          </p>
        </div>

        {/* Animation Container */}
        <div className="max-w-5xl mx-auto">
          <div className="grid md:grid-cols-2 gap-12 items-center">
            {/* Visual Animation */}
            <div className="relative h-96 flex items-center justify-center">
              <AnimatePresence mode="wait">
                <motion.div
                  key={step}
                  initial={{ scale: 0.8, opacity: 0 }}
                  animate={{ scale: 1, opacity: 1 }}
                  exit={{ scale: 0.8, opacity: 0 }}
                  transition={{ duration: 0.5 }}
                  className="relative"
                >
                  {/* Center Icon */}
                  <div className={`w-32 h-32 ${getColorClasses(steps[step].color).bg} rounded-3xl flex items-center justify-center border-4 ${getColorClasses(steps[step].color).border} shadow-2xl ${getColorClasses(steps[step].color).glow}`}>
                    {step === 0 && <Mail className={`w-16 h-16 ${getColorClasses(steps[step].color).text}`} />}
                    {step === 1 && <Shield className={`w-16 h-16 ${getColorClasses(steps[step].color).text}`} />}
                    {step === 2 && <CheckCircle className={`w-16 h-16 ${getColorClasses(steps[step].color).text}`} />}
                    {step === 3 && <XCircle className={`w-16 h-16 ${getColorClasses(steps[step].color).text}`} />}
                  </div>

                  {/* Pulse Effect */}
                  <motion.div
                    className={`absolute inset-0 rounded-3xl ${getColorClasses(steps[step].color).bg} opacity-40`}
                    animate={{
                      scale: [1, 1.3, 1],
                      opacity: [0.4, 0, 0.4]
                    }}
                    transition={{
                      duration: 2,
                      repeat: Infinity,
                      ease: "easeInOut"
                    }}
                  />

                  {/* Orbiting Particles */}
                  {[0, 1, 2, 3].map((i) => (
                    <motion.div
                      key={i}
                      className={`absolute w-3 h-3 rounded-full ${getColorClasses(steps[step].color).bg} ${getColorClasses(steps[step].color).border} border-2`}
                      style={{
                        top: '50%',
                        left: '50%',
                      }}
                      animate={{
                        x: [0, Math.cos((i * Math.PI) / 2) * 100, 0],
                        y: [0, Math.sin((i * Math.PI) / 2) * 100, 0],
                      }}
                      transition={{
                        duration: 2,
                        repeat: Infinity,
                        ease: "linear",
                        delay: i * 0.5
                      }}
                    />
                  ))}
                </motion.div>
              </AnimatePresence>
            </div>

            {/* Steps Description */}
            <div className="space-y-6">
              {steps.map((s, index) => (
                <motion.div
                  key={index}
                  initial={false}
                  animate={{
                    scale: step === index ? 1.05 : 1,
                    opacity: step === index ? 1 : 0.5
                  }}
                  transition={{ duration: 0.3 }}
                  className={`p-6 rounded-xl border-2 transition-all ${
                    step === index 
                      ? `${getColorClasses(s.color).border} bg-white shadow-lg` 
                      : 'border-gray-200 bg-gray-50'
                  }`}
                >
                  <div className="flex items-start gap-4">
                    <div className={`w-12 h-12 ${getColorClasses(s.color).bg} rounded-lg flex items-center justify-center flex-shrink-0`}>
                      <s.icon className={`w-6 h-6 ${getColorClasses(s.color).text}`} />
                    </div>
                    <div className="flex-1">
                      <div className="flex items-center gap-2 mb-2">
                        <span className={`text-xs px-2 py-1 rounded ${getColorClasses(s.color).bg} ${getColorClasses(s.color).text}`}>
                          Step {index + 1}
                        </span>
                        <h3 className={step === index ? getColorClasses(s.color).text : ''}>{s.title}</h3>
                      </div>
                      <p className="text-gray-600">{s.description}</p>
                    </div>
                  </div>
                </motion.div>
              ))}
            </div>
          </div>

          {/* Key Benefits */}
          <div className="mt-16 grid md:grid-cols-3 gap-6">
            {[
              {
                icon: Shield,
                title: 'Prevent Spam',
                description: 'Stop invalid and disposable emails from entering your system'
              },
              {
                icon: CheckCircle,
                title: 'Improve Deliverability',
                description: 'Only send to valid, verified email addresses'
              },
              {
                icon: AlertTriangle,
                title: 'Protect Reputation',
                description: 'Avoid spam complaints and maintain sender reputation'
              }
            ].map((benefit, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.2 }}
                className="text-center p-6 bg-cyan-50 rounded-xl"
              >
                <div className="w-12 h-12 bg-[#17a2b8]/10 rounded-lg flex items-center justify-center mx-auto mb-4">
                  <benefit.icon className="w-6 h-6 text-[#17a2b8]" />
                </div>
                <h4 className="mb-2">{benefit.title}</h4>
                <p className="text-slate-600 text-sm">{benefit.description}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}