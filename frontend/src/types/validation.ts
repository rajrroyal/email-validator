export type ValidationResult = {
  email: string;
  syntax_valid: boolean;
  mx_records: string[];
  smtp_connect: boolean;
  inbox_exists: boolean;
  catch_all_detected: boolean;
  disposable: boolean;
  is_role_account?: boolean;
  is_free_provider?: boolean;
  domain_age_days: number;
  smtp_logs: string;
  deliverability_score: number;
  final_status: 'valid' | 'risky' | 'invalid' | 'disposable' | string;
  warnings?: string[];
  typo_suggestion?: string | null;
  verification_inconclusive?: boolean;
};

export type ValidationResponse = {
  success: boolean;
  result: ValidationResult | null;
  remaining: number;
  error?: string;
};
