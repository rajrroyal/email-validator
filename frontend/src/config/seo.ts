export const SITE_URL = (import.meta.env.VITE_SITE_URL || 'https://mailmerit.com').replace(/\/$/, '');
export const SITE_NAME = 'MailMerit';
export const SITE_TAGLINE = 'Accurate Email Validation. Better Deliverability.';
export const SITE_DESCRIPTION =
  'MailMerit is a free email validator and verification API that checks syntax, MX records, SMTP inbox status, disposable addresses, spam traps, and deliverability risk. Clean your list, reduce bounces, and protect sender reputation.';
export const SITE_KEYWORDS = [
  'email validation',
  'email verifier',
  'email verification',
  'verify email address',
  'check if email is valid',
  'disposable email detection',
  'email deliverability',
  'bounce rate reduction',
  'spam trap detection',
  'email list cleaning',
  'SMTP email check',
  'MX record validation',
  'bulk email validation',
  'email validation API',
  'real-time email validation',
].join(', ');

export const OG_IMAGE = `${SITE_URL}/social.png`;
export const TWITTER_HANDLE = '@mailmerit';
export const SUPPORT_EMAIL = 'support@mailmerit.com';

export const FAQ_ITEMS = [
  {
    question: 'What is MailMerit?',
    answer:
      'MailMerit is an email validation platform that helps marketers, SaaS teams, and developers verify whether an email address is real, deliverable, and safe to use before sending campaigns or creating accounts.',
  },
  {
    question: 'How does MailMerit validate an email address?',
    answer:
      'MailMerit runs a multi-step verification pipeline: syntax and format checks, disposable domain detection, DNS and MX lookup, SMTP mailbox probing, catch-all detection, role-account identification, and a deliverability score with a clear valid, risky, invalid, or disposable result.',
  },
  {
    question: 'Is the MailMerit email validator free to try?',
    answer:
      'Yes. You can validate email addresses for free on the MailMerit website without a credit card. Paid API plans are available for higher volume, bulk validation, and production integrations.',
  },
  {
    question: 'Can MailMerit detect disposable or temporary email addresses?',
    answer:
      'Yes. MailMerit maintains a large disposable-domain database and flags throwaway inboxes from providers such as Mailinator, Guerrilla Mail, and similar temporary email services.',
  },
  {
    question: 'Does MailMerit check if an inbox actually exists?',
    answer:
      'MailMerit attempts SMTP-level mailbox verification without sending an email. Some mail providers block automated checks, in which case MailMerit returns an unverified or risky result instead of a false invalid verdict.',
  },
  {
    question: 'Who should use MailMerit?',
    answer:
      'MailMerit is built for email marketers, growth teams, CRM administrators, SaaS signup flows, e-commerce stores, and developers who need accurate email verification through a web tool or API.',
  },
  {
    question: 'Will MailMerit help reduce email bounces?',
    answer:
      'Yes. Removing invalid, disposable, and high-risk addresses before you send is one of the most effective ways to lower bounce rates, protect domain reputation, and improve inbox placement.',
  },
  {
    question: 'Does MailMerit offer an API for developers?',
    answer:
      'Yes. MailMerit provides a REST API for real-time email validation so you can verify addresses during signup, checkout, lead capture, and data imports.',
  },
  {
    question: 'Is MailMerit GDPR-friendly?',
    answer:
      'MailMerit is designed with privacy-first workflows and compliance-ready controls. Teams can use it to improve data quality while following their own GDPR, CCPA, and internal privacy policies.',
  },
  {
    question: 'What is the difference between valid, risky, invalid, and disposable?',
    answer:
      'Valid means the address looks deliverable. Risky means the address may work but has warning signs such as a shared inbox or inconclusive verification. Invalid means the address is unlikely to work. Disposable means the address uses a temporary email provider.',
  },
] as const;
