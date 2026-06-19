export type LegalDocument = {
  title: string;
  metaDescription: string;
  lastUpdated: string;
  sections: { heading: string; paragraphs: string[] }[];
};

export const TERMS_OF_SERVICE: LegalDocument = {
  title: 'Terms of Service',
  metaDescription: 'MailMerit Terms of Service — rules and conditions for using our email validation platform and API.',
  lastUpdated: 'June 18, 2026',
  sections: [
    {
      heading: '1. Agreement',
      paragraphs: [
        'These Terms of Service ("Terms") govern your access to and use of the MailMerit website, email validation tools, and related services (collectively, the "Service") operated by MailMerit ("we", "us", or "our").',
        'By creating an account, using the free validator, or accessing our API, you agree to these Terms. If you do not agree, do not use the Service.',
      ],
    },
    {
      heading: '2. The Service',
      paragraphs: [
        'MailMerit provides email address validation, verification, and deliverability analysis. Results are provided for informational purposes and are not a guarantee that an email will be delivered, opened, or remain valid over time.',
        'We may update, suspend, or discontinue any part of the Service at any time, including free usage limits, API endpoints, and features.',
      ],
    },
    {
      heading: '3. Accounts',
      paragraphs: [
        'You must provide accurate registration information and keep your account credentials secure. You are responsible for all activity under your account.',
        'You must be at least 18 years old, or the age of majority in your jurisdiction, to create an account.',
      ],
    },
    {
      heading: '4. Acceptable use',
      paragraphs: [
        'You agree not to misuse the Service. Prohibited activities include, without limitation:',
        '• Using the Service to violate any law or third-party rights',
        '• Attempting to probe, scan, or test vulnerabilities of our systems without authorization',
        '• Submitting excessive automated requests that degrade Service performance',
        '• Using validation results to harass, spam, or send unsolicited messages in violation of applicable anti-spam laws',
        '• Reselling or redistributing the Service without our written permission, except as expressly allowed by your plan',
      ],
    },
    {
      heading: '5. Email data you submit',
      paragraphs: [
        'You represent that you have a lawful basis to submit email addresses for validation, including consent or legitimate interest where required by applicable privacy laws.',
        'You retain ownership of the data you submit. You grant us a limited license to process submitted addresses solely to provide and improve the Service.',
      ],
    },
    {
      heading: '6. Fees and free usage',
      paragraphs: [
        'Some features may be offered free of charge subject to daily or monthly limits. Paid plans, if offered, will be described at checkout or in a separate order form.',
        'We may change pricing or usage limits with reasonable notice where required.',
      ],
    },
    {
      heading: '7. Disclaimer of warranties',
      paragraphs: [
        'THE SERVICE IS PROVIDED "AS IS" AND "AS AVAILABLE" WITHOUT WARRANTIES OF ANY KIND, WHETHER EXPRESS OR IMPLIED, INCLUDING IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NON-INFRINGEMENT.',
        'We do not warrant that validation results will be error-free, uninterrupted, or suitable for every use case.',
      ],
    },
    {
      heading: '8. Limitation of liability',
      paragraphs: [
        'TO THE MAXIMUM EXTENT PERMITTED BY LAW, MAILMERIT WILL NOT BE LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES, OR ANY LOSS OF PROFITS, DATA, OR GOODWILL, ARISING FROM YOUR USE OF THE SERVICE.',
        'Our total liability for any claim relating to the Service will not exceed the greater of (a) the amount you paid us in the twelve months before the claim or (b) one hundred U.S. dollars (USD $100).',
      ],
    },
    {
      heading: '9. Termination',
      paragraphs: [
        'You may stop using the Service at any time. We may suspend or terminate access if you violate these Terms or if necessary to protect the Service or other users.',
        'Sections that by their nature should survive termination will survive, including disclaimers, limitations of liability, and governing law.',
      ],
    },
    {
      heading: '10. Governing law',
      paragraphs: [
        'These Terms are governed by the laws applicable in our principal place of business, without regard to conflict-of-law principles.',
        'If you have questions about these Terms, contact us through the website.',
      ],
    },
  ],
};

export const PRIVACY_POLICY: LegalDocument = {
  title: 'Privacy Policy',
  metaDescription: 'MailMerit Privacy Policy — how we collect, use, and protect information when you use our email validation service.',
  lastUpdated: 'June 18, 2026',
  sections: [
    {
      heading: '1. Overview',
      paragraphs: [
        'This Privacy Policy explains how MailMerit ("we", "us", or "our") collects, uses, and shares information when you use our website, validator, and API (the "Service").',
        'By using the Service, you agree to the practices described here.',
      ],
    },
    {
      heading: '2. Information we collect',
      paragraphs: [
        'Account information: name, email address, and password when you register.',
        'Validation data: email addresses and related metadata you submit for verification, plus validation results, timestamps, and usage counts.',
        'Technical data: IP address, browser type, device information, pages visited, and similar analytics data collected through cookies and similar technologies.',
        'Communications: messages you send us, such as support requests.',
      ],
    },
    {
      heading: '3. How we use information',
      paragraphs: [
        'We use information to:',
        '• Provide, maintain, and improve the Service',
        '• Process email validation requests and return results',
        '• Authenticate users and prevent abuse',
        '• Monitor usage limits and service performance',
        '• Analyze trends and improve accuracy and reliability',
        '• Comply with legal obligations and enforce our Terms',
      ],
    },
    {
      heading: '4. Email addresses you submit',
      paragraphs: [
        'Submitted email addresses are processed to perform validation checks such as syntax analysis, DNS/MX lookup, and mailbox verification.',
        'We do not sell email addresses you submit for validation. We retain validation data only as long as needed to operate the Service, meet legal requirements, resolve disputes, and enforce agreements.',
      ],
    },
    {
      heading: '5. Cookies and analytics',
      paragraphs: [
        'We use cookies and similar technologies to remember preferences, measure traffic, and understand how the Service is used.',
        'We may use third-party analytics providers such as Google Analytics. These providers may collect information about your visits according to their own privacy policies.',
        'You can control cookies through your browser settings. Disabling cookies may affect some features.',
      ],
    },
    {
      heading: '6. How we share information',
      paragraphs: [
        'We may share information with:',
        '• Service providers who help us host, secure, and operate the Service',
        '• Professional advisers where required by law',
        '• Law enforcement or regulators when required by law or to protect rights and safety',
        'We do not sell your personal information.',
      ],
    },
    {
      heading: '7. Data retention',
      paragraphs: [
        'We retain personal information for as long as your account is active or as needed to provide the Service, unless a longer retention period is required by law.',
        'Validation logs may be retained for a limited period for abuse prevention, billing, and service improvement.',
      ],
    },
    {
      heading: '8. Security',
      paragraphs: [
        'We implement administrative, technical, and organizational measures designed to protect information against unauthorized access, loss, or misuse.',
        'No method of transmission or storage is completely secure, and we cannot guarantee absolute security.',
      ],
    },
    {
      heading: '9. Your rights',
      paragraphs: [
        'Depending on your location, you may have rights to access, correct, delete, or restrict processing of your personal information, or to object to certain processing.',
        'To exercise these rights, contact us through the website. We may need to verify your identity before responding.',
      ],
    },
    {
      heading: '10. International users',
      paragraphs: [
        'If you access the Service from outside our operating country, your information may be processed in countries with different data protection laws.',
        'Where required, we rely on appropriate safeguards for international transfers.',
      ],
    },
    {
      heading: '11. Children',
      paragraphs: [
        'The Service is not directed to children under 16, and we do not knowingly collect personal information from children.',
      ],
    },
    {
      heading: '12. Changes to this policy',
      paragraphs: [
        'We may update this Privacy Policy from time to time. We will post the updated version on this page and update the "Last updated" date.',
        'Continued use of the Service after changes become effective constitutes acceptance of the revised policy.',
      ],
    },
  ],
};
