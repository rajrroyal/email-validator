import { useState } from 'react';
import { Mail, CheckCircle, XCircle, AlertCircle } from 'lucide-react';

type ValidationResult = {
  syntax_valid: boolean;
  mx_records: string[];
  smtp_connect: boolean;
  inbox_exists: boolean;
  catch_all_detected: boolean;
  disposable: boolean;
  domain_age_days: number;
  smtp_logs: string;
  deliverability_score: number;
  final_status: 'valid' | 'risky' | 'invalid' | string;
};

type ValidationResponse = {
  success: boolean;
  result: ValidationResult | null;
  remaining: number;
  error?: string;
};

export function HeroSection() {
  const [email, setEmail] = useState('');
  const [validationResult, setValidationResult] = useState<ValidationResult | null>(null);
  const [isValidating, setIsValidating] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [remaining, setRemaining] = useState<number | null>(null);

  const handleValidate = async () => {
    if (!email) return;
    
    setIsValidating(true);
    setError(null);
    setValidationResult(null);
    
    try {
      const apiBase = import.meta.env.VITE_API_BASE_URL || '';
      const res = await fetch(`${apiBase}/validate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: email.trim() }),
      });

      const data: ValidationResponse = await res.json();

      if (!data.success) {
        setError(data.error || 'Validation failed');
        setIsValidating(false);
        return;
      }

      if (data.result) {
        setValidationResult(data.result);
        setRemaining(data.remaining);
      } else {
        setError('No validation result received');
      }
    } catch (err) {
      setError('Network error. Please try again.');
    } finally {
      setIsValidating(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      handleValidate();
    }
  };

  return (
    <section className="py-20 px-6 bg-gradient-to-br from-cyan-50 via-white to-lime-50">
      <div className="max-w-4xl mx-auto text-center">
        <div className="inline-block mb-4 px-4 py-2 bg-[#17a2b8]/10 text-[#17a2b8] rounded-full">
          🚀 Try our email validator for free
        </div>
        
        <h1 className="mb-6 bg-gradient-to-r from-[#17a2b8] to-[#a4d233] bg-clip-text text-transparent">
          Validate Emails Instantly
        </h1>
        
        <p className="text-slate-600 mb-12 max-w-2xl mx-auto">
          Protect your sender reputation and improve deliverability. Detect invalid emails, 
          spam traps, and disposable addresses before they hurt your campaigns.
        </p>

        {/* Email Input */}
        <div className="max-w-2xl mx-auto mb-8">
          <div className="bg-white rounded-2xl shadow-xl p-3 flex flex-col sm:flex-row gap-3 border border-slate-100">
            <div className="flex-1 flex items-center gap-3 px-4 py-3 bg-slate-50 rounded-lg">
              <Mail className="w-5 h-5 text-slate-400" />
              <input
                type="email"
                placeholder="Enter email address to validate..."
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                onKeyPress={handleKeyPress}
                className="flex-1 bg-transparent outline-none text-slate-700 placeholder-slate-400"
              />
            </div>
            <button 
              onClick={handleValidate}
              disabled={isValidating || !email}
              className="px-8 py-3 bg-gradient-to-r from-[#17a2b8] to-[#a4d233] text-white rounded-lg hover:shadow-lg transition-all disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {isValidating ? 'Validating...' : 'Validate Email'}
            </button>
          </div>

          {/* Error Message */}
          {error && !isValidating && (
            <div className="mt-6 p-4 rounded-xl bg-red-50 border border-red-200">
              <div className="flex items-center gap-3">
                <XCircle className="w-6 h-6 text-red-600" />
                <p className="text-red-800">{error}</p>
              </div>
            </div>
          )}

          {/* Remaining Count */}
          {remaining !== null && (
            <p className="mt-3 text-sm text-slate-600">
              Remaining validations today: <strong>{remaining}</strong>
            </p>
          )}

          {/* Validation Result */}
          {validationResult && !isValidating && (
            <div className="mt-6 space-y-4">
              {/* Summary Card */}
              <div className={`p-4 rounded-xl ${
                validationResult.final_status === 'valid' ? 'bg-green-50 border border-green-200' :
                validationResult.final_status === 'risky' ? 'bg-yellow-50 border border-yellow-200' :
                'bg-red-50 border border-red-200'
              }`}>
                <div className="flex items-center gap-3">
                  {validationResult.final_status === 'valid' && <CheckCircle className="w-6 h-6 text-green-600" />}
                  {validationResult.final_status === 'risky' && <AlertCircle className="w-6 h-6 text-yellow-600" />}
                  {validationResult.final_status === 'invalid' && <XCircle className="w-6 h-6 text-red-600" />}
                  
                  <div className="text-left flex-1">
                    <p className={`font-semibold ${
                      validationResult.final_status === 'valid' ? 'text-green-800' :
                      validationResult.final_status === 'risky' ? 'text-yellow-800' :
                      'text-red-800'
                    }`}>
                      {validationResult.final_status === 'valid' && 'Valid Email Address ✓'}
                      {validationResult.final_status === 'risky' && 'Risky Email Detected'}
                      {validationResult.final_status === 'invalid' && 'Invalid Email Address'}
                    </p>
                    <p className="text-sm text-slate-600 mt-1">
                      Deliverability Score: {validationResult.deliverability_score}/100
                    </p>
                  </div>
                </div>
              </div>

              {/* Detailed Results Table */}
              <div className="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden">
                <table className="w-full">
                  <tbody className="divide-y divide-slate-200">
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-medium text-slate-700 bg-slate-50 w-1/2">Syntax Valid</th>
                      <td className="px-4 py-3 text-sm text-slate-900">
                        <span className={`badge ${validationResult.syntax_valid ? 'badge-success' : 'badge-danger'}`}>
                          {validationResult.syntax_valid ? 'Yes' : 'No'}
                        </span>
                      </td>
                    </tr>
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-medium text-slate-700 bg-slate-50">Deliverability Score</th>
                      <td className="px-4 py-3 text-sm text-slate-900">
                        <span className={`badge ${
                          validationResult.deliverability_score >= 80 ? 'badge-success' :
                          validationResult.deliverability_score >= 50 ? 'badge-warning' :
                          'badge-danger'
                        }`}>
                          {validationResult.deliverability_score}/100
                        </span>
                      </td>
                    </tr>
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-medium text-slate-700 bg-slate-50">MX Records</th>
                      <td className="px-4 py-3 text-sm text-slate-900">
                        {validationResult.mx_records.length > 0 ? (
                          <span className="badge badge-success">{validationResult.mx_records.join(', ')}</span>
                        ) : (
                          <span className="badge badge-danger">None</span>
                        )}
                      </td>
                    </tr>
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-medium text-slate-700 bg-slate-50">SMTP Connect</th>
                      <td className="px-4 py-3 text-sm text-slate-900">
                        <span className={`badge ${validationResult.smtp_connect ? 'badge-success' : 'badge-danger'}`}>
                          {validationResult.smtp_connect ? 'Yes' : 'No'}
                        </span>
                      </td>
                    </tr>
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-medium text-slate-700 bg-slate-50">Inbox Exists</th>
                      <td className="px-4 py-3 text-sm text-slate-900">
                        <span className={`badge ${validationResult.inbox_exists ? 'badge-success' : 'badge-danger'}`}>
                          {validationResult.inbox_exists ? 'Yes' : 'No'}
                        </span>
                      </td>
                    </tr>
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-medium text-slate-700 bg-slate-50">Catch-All Detected</th>
                      <td className="px-4 py-3 text-sm text-slate-900">
                        <span className={`badge ${validationResult.catch_all_detected ? 'badge-warning' : 'badge-success'}`}>
                          {validationResult.catch_all_detected ? 'Yes' : 'No'}
                        </span>
                      </td>
                    </tr>
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-medium text-slate-700 bg-slate-50">Disposable Email</th>
                      <td className="px-4 py-3 text-sm text-slate-900">
                        <span className={`badge ${validationResult.disposable ? 'badge-danger' : 'badge-success'}`}>
                          {validationResult.disposable ? 'Yes' : 'No'}
                        </span>
                      </td>
                    </tr>
                    <tr>
                      <th className="px-4 py-3 text-left text-sm font-medium text-slate-700 bg-slate-50">Domain Age (days)</th>
                      <td className="px-4 py-3 text-sm text-slate-900">
                        <span className={`badge ${
                          validationResult.domain_age_days >= 365 ? 'badge-success' :
                          validationResult.domain_age_days >= 30 ? 'badge-warning' :
                          'badge-danger'
                        }`}>
                          {validationResult.domain_age_days}
                        </span>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </div>

        {/* Trust Indicators */}
        <div className="flex flex-wrap justify-center gap-8 text-slate-600">
          <div className="flex items-center gap-2">
            <CheckCircle className="w-5 h-5 text-green-600" />
            <span>No Credit Card Required</span>
          </div>
          <div className="flex items-center gap-2">
            <CheckCircle className="w-5 h-5 text-green-600" />
            <span>100% GDPR Compliant</span>
          </div>
          <div className="flex items-center gap-2">
            <CheckCircle className="w-5 h-5 text-green-600" />
            <span>Instant Results</span>
          </div>
        </div>
      </div>
    </section>
  );
}