import type { ValidationResult } from '../types/validation';

function statusCopy(result: ValidationResult) {
  const { email, final_status, is_role_account, deliverability_score } = result;
  const isPassing = final_status === 'valid' || (final_status === 'risky' && deliverability_score > 50);

  if (isPassing) {
    return {
      headline: `${email} is valid`,
      subtitle: 'This address appears safe to use in your campaigns.',
      tone: 'valid' as const,
      badge: 'Valid' as const,
    };
  }

  if (final_status === 'disposable') {
    return {
      headline: `${email} is invalid`,
      subtitle: 'Disposable emails are often low quality and best avoided for outreach.',
      tone: 'invalid' as const,
      badge: 'Invalid' as const,
    };
  }

  if (final_status === 'risky' && is_role_account) {
    return {
      headline: `${email} is valid`,
      subtitle:
        'This shared company inbox should receive mail, but it may not belong to one person.',
      tone: 'valid' as const,
      badge: 'Valid' as const,
    };
  }

  if (final_status === 'risky') {
    return {
      headline: `${email} is invalid`,
      subtitle: 'We found signs this address may not perform well. Review before you send.',
      tone: 'invalid' as const,
      badge: 'Invalid' as const,
    };
  }

  return {
    headline: `${email} is invalid`,
    subtitle: 'This address is unlikely to work and could hurt your sender reputation.',
    tone: 'invalid' as const,
    badge: 'Invalid' as const,
  };
}

function emailInitial(email: string) {
  const local = email.split('@')[0] || '?';
  return local.charAt(0).toUpperCase();
}

function scoreLabel(score: number, status: string) {
  if (status === 'valid' || (status === 'risky' && score > 50)) return 'High confidence';
  if (status === 'risky') return 'Medium confidence';
  if (status === 'disposable') return 'Low confidence';
  return score >= 50 ? 'Low confidence' : 'Very low confidence';
}

type DetailItem = {
  title: string;
  status: 'Valid' | 'Invalid';
  tone: 'ok' | 'bad';
  description: string;
};

function badge(isOk: boolean): Pick<DetailItem, 'status' | 'tone'> {
  return isOk ? { status: 'Valid', tone: 'ok' } : { status: 'Invalid', tone: 'bad' };
}

function buildInboxCheck(result: ValidationResult): DetailItem {
  const isOk =
    !result.disposable &&
    (result.deliverability_score > 50 ||
      (result.inbox_exists && !result.catch_all_detected));

  return {
    title: 'Inbox check',
    ...badge(isOk),
    description: isOk
      ? result.is_role_account
        ? 'This shared inbox passed our checks and should be able to receive messages.'
        : 'This address passed our checks and should be able to receive email.'
      : result.disposable
        ? 'Temporary addresses are not reliable for long-term contact.'
        : result.catch_all_detected
          ? 'This domain accepts many address patterns, so we could not confirm this specific inbox.'
          : 'This inbox does not appear to exist or is not accepting mail.',
  };
}

function buildChecks(result: ValidationResult): DetailItem[] {
  const formatOk = result.syntax_valid;
  const typeOk = !result.disposable;
  const deliveryOk = result.mx_records.length > 0;

  const format: DetailItem = {
    title: 'Email format',
    ...badge(formatOk),
    description: formatOk
      ? 'The address is written in a proper email format.'
      : 'The address is missing required parts or uses an invalid structure.',
  };

  const type: DetailItem = {
    title: 'Address type',
    ...badge(typeOk),
    description: !typeOk
      ? 'This looks like a throwaway address that may stop working soon.'
      : result.is_free_provider
        ? 'This is a personal inbox from a common email provider like Gmail or Yahoo.'
        : result.is_role_account
          ? 'This is a general company mailbox (for example info@ or support@), not a named person.'
          : 'This appears to be a company-owned email address.',
  };

  const delivery: DetailItem = {
    title: 'Can receive mail',
    ...badge(deliveryOk),
    description: deliveryOk
      ? 'This domain is configured with mail servers and can accept email.'
      : 'We could not find mail servers for this domain.',
  };

  return [format, type, delivery, buildInboxCheck(result)];
}

function buildTips(result: ValidationResult): string[] {
  const tips: string[] = [];

  if (result.typo_suggestion) {
    tips.push(`Did you mean an address ending in @${result.typo_suggestion}?`);
  }

  if (result.is_role_account && result.final_status === 'risky') {
    tips.push('For sales outreach, a named contact at the same company often performs better than info@.');
  }

  if (result.final_status === 'risky' && result.is_free_provider) {
    tips.push('Personal email addresses can still be valid, but business contacts often prefer company inboxes.');
  }

  return tips;
}

type ValidationResultCardProps = {
  result: ValidationResult;
};

export function ValidationResultCard({ result }: ValidationResultCardProps) {
  const copy = statusCopy(result);
  const checks = buildChecks(result);
  const tips = buildTips(result);
  const headerTone = copy.badge === 'Valid' ? 'valid' : 'invalid';

  return (
    <div className="validation-result-panel">
      <div className={`verifier-result verifier-result--${headerTone}`}>
        <div className="verifier-result__header">
          <div className="verifier-result__identity">
            <div className="verifier-result__avatar" aria-hidden="true">
              {emailInitial(result.email)}
            </div>
            <div>
              <h3 className="verifier-result__headline">{copy.headline}</h3>
              <p className="verifier-result__subtitle">{copy.subtitle}</p>
              <div className="verifier-result__meta">
                <span className={`verifier-detail__badge is-${copy.badge === 'Valid' ? 'ok' : 'bad'}`}>
                  {copy.badge}
                </span>
                <span className={`verifier-score verifier-score--${headerTone}`}>
                  {result.deliverability_score}% · {scoreLabel(result.deliverability_score, result.final_status)}
                </span>
              </div>
            </div>
          </div>
        </div>

        {tips.length > 0 && (
          <div className="verifier-result__tips">
            {tips.map((tip) => (
              <p key={tip}>{tip}</p>
            ))}
          </div>
        )}

        <div className="verifier-result__grid">
          {checks.map((item) => (
            <article key={item.title} className="verifier-detail">
              <div className="verifier-detail__top">
                <h4>{item.title}</h4>
                <span className={`verifier-detail__badge is-${item.tone}`}>{item.status}</span>
              </div>
              <p>{item.description}</p>
            </article>
          ))}
        </div>

        <div className="verifier-result__footer">
          <p>
            {copy.badge === 'Valid'
              ? 'You can use this result to keep your list clean and protect deliverability.'
              : 'Removing addresses like this helps protect your sender reputation.'}
          </p>
        </div>
      </div>
    </div>
  );
}
