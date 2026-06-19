import { useState } from 'react';
import { LoginModal } from './LoginModal';
import logo from '../assets/mailmerit-logo.png';

interface HeaderProps {
  userEmail?: string | null;
  onLogout?: () => void;
  onAuthSuccess?: (email: string) => void;
}

export function Header({ userEmail, onLogout, onAuthSuccess }: HeaderProps) {
  const [loginOpen, setLoginOpen] = useState(false);

  return (
    <>
      <header className="site-header">
        <div className="container header-inner header-inner--simple">
          <a href="/" className="brand" aria-label="MailMerit home">
            <img src={logo} alt="MailMerit logo" />
          </a>

          {userEmail ? (
            <button type="button" className="header-btn" onClick={onLogout}>
              Logout
            </button>
          ) : (
            <button type="button" className="header-btn" onClick={() => setLoginOpen(true)}>
              Login
            </button>
          )}
        </div>
      </header>

      <LoginModal
        isOpen={loginOpen}
        onClose={() => setLoginOpen(false)}
        onSuccess={(email) => {
          setLoginOpen(false);
          onAuthSuccess?.(email);
        }}
      />
    </>
  );
}
