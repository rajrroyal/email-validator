import { Mail, Send, User, ShieldCheck } from 'lucide-react';
import { motion } from 'motion/react';

const floatingItems = [
  { icon: User, className: 'top-8 left-4', delay: 0 },
  { icon: Send, className: 'top-16 right-6', delay: 0.4 },
  { icon: Mail, className: 'bottom-20 left-8', delay: 0.8 },
];

export function HeroIllustration() {
  return (
    <div className="relative mx-auto h-[420px] w-full max-w-md">
      <motion.div
        className="absolute inset-0 rounded-full bg-gradient-to-br from-[#17a2b8]/15 to-[#a4d233]/10 blur-3xl"
        animate={{ scale: [1, 1.05, 1], opacity: [0.6, 0.85, 0.6] }}
        transition={{ duration: 4, repeat: Infinity, ease: 'easeInOut' }}
      />

      <motion.div
        className="absolute left-1/2 top-1/2 z-10 -translate-x-1/2 -translate-y-1/2"
        animate={{ y: [0, -10, 0] }}
        transition={{ duration: 3.5, repeat: Infinity, ease: 'easeInOut' }}
      >
        <div className="relative">
          <div className="flex h-44 w-56 items-center justify-center rounded-3xl bg-white shadow-2xl shadow-[#17a2b8]/20">
            <Mail className="h-20 w-20 text-[#17a2b8]" strokeWidth={1.5} />
          </div>

          <motion.div
            className="absolute -right-8 -top-6 flex h-24 w-24 items-center justify-center rounded-2xl bg-gradient-to-br from-[#17a2b8] to-[#0d8fa3] shadow-xl"
            animate={{ scale: [1, 1.06, 1] }}
            transition={{ duration: 2.5, repeat: Infinity, ease: 'easeInOut' }}
          >
            <ShieldCheck className="h-12 w-12 text-white" strokeWidth={1.75} />
            <motion.div
              className="absolute inset-0 rounded-2xl border-2 border-white/40"
              animate={{ scale: [1, 1.2, 1], opacity: [0.8, 0, 0.8] }}
              transition={{ duration: 2.5, repeat: Infinity, ease: 'easeInOut' }}
            />
          </motion.div>
        </div>
      </motion.div>

      {floatingItems.map(({ icon: Icon, className, delay }) => (
        <motion.div
          key={className}
          className={`absolute ${className} z-20 flex h-12 w-12 items-center justify-center rounded-xl bg-white shadow-lg`}
          animate={{ y: [0, -12, 0] }}
          transition={{ duration: 3, repeat: Infinity, ease: 'easeInOut', delay }}
        >
          <Icon className="h-5 w-5 text-[#17a2b8]" />
        </motion.div>
      ))}
    </div>
  );
}
