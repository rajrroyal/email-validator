import { LogIn, LogOut } from 'lucide-react';
import { useState } from 'react';
import { LoginModal } from './LoginModal';
import logoImage from 'figma:asset/42972e1b5a42ae877a6eb599b20f13f90f73a1f0.png';

interface HeaderProps {
  userEmail?: string | null;
  onLogout?: () => void;
  onAuthSuccess?: (email: string) => void;
}

export function Header({ userEmail, onLogout, onAuthSuccess }: HeaderProps) {
  const [isLoginModalOpen, setIsLoginModalOpen] = useState(false);

  const handleAuthSuccess = (email: string) => {
    setIsLoginModalOpen(false);
    if (onAuthSuccess) {
      onAuthSuccess(email);
    }
  };

  return (
    <>
      <header className="bg-white shadow-sm sticky top-0 z-50 border-b border-slate-100">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <img 
              src={logoImage} 
              alt="SpamSlap Logo" 
              className="h-12 w-auto"
            />
          </div>
          
          <div className="flex items-center gap-3">
            {userEmail ? (
              <>
                <span className="text-slate-700 text-sm hidden md:block">
                  Logged in as <strong>{userEmail}</strong>
                </span>
                <button 
                  onClick={onLogout}
                  className="flex items-center gap-2 border border-red-600 text-red-600 px-5 py-2 rounded-lg hover:bg-red-50 transition-colors"
                >
                  <LogOut className="w-4 h-4" />
                  Logout
                </button>
              </>
            ) : (
              <button 
                onClick={() => setIsLoginModalOpen(true)}
                className="flex items-center gap-2 bg-[#17a2b8] text-white px-6 py-2 rounded-lg hover:bg-[#138496] transition-colors shadow-sm"
              >
                <LogIn className="w-4 h-4" />
                Login
              </button>
            )}
          </div>
        </div>
      </header>

      <LoginModal 
        isOpen={isLoginModalOpen} 
        onClose={() => setIsLoginModalOpen(false)}
        onSuccess={handleAuthSuccess}
      />
    </>
  );
}