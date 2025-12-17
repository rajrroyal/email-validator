import { Mail, Twitter, Github, Linkedin } from 'lucide-react';
import logoImage from 'figma:asset/42972e1b5a42ae877a6eb599b20f13f90f73a1f0.png';

export function Footer() {
  return (
    <footer className="bg-slate-900 text-slate-300 py-6 px-6">
      <div className="max-w-7xl mx-auto">
        <div className="flex flex-col md:flex-row justify-between items-center gap-4">
          {/* Brand and Copyright */}
          <div className="flex items-center gap-6">
            <div className="flex items-center gap-2">
              <img 
                src={logoImage} 
                alt="SpamSlap Logo" 
                className="h-8 w-auto brightness-0 invert"
              />
            </div>
            <p className="text-slate-400 text-sm">
              © 2025 SpamSlap. All rights reserved.
            </p>
          </div>

          {/* Social Links */}
          <div className="flex items-center gap-4">
            <div className="flex gap-3">
              <a href="#" className="w-8 h-8 bg-slate-800 rounded-lg flex items-center justify-center hover:bg-[#17a2b8] transition-colors">
                <Twitter className="w-4 h-4" />
              </a>
              <a href="#" className="w-8 h-8 bg-slate-800 rounded-lg flex items-center justify-center hover:bg-[#17a2b8] transition-colors">
                <Github className="w-4 h-4" />
              </a>
              <a href="#" className="w-8 h-8 bg-slate-800 rounded-lg flex items-center justify-center hover:bg-[#17a2b8] transition-colors">
                <Linkedin className="w-4 h-4" />
              </a>
            </div>
            
            <div className="flex items-center gap-2 text-slate-400 text-sm border-l border-slate-700 pl-4">
              <Mail className="w-4 h-4" />
              <a href="mailto:support@spamslap.com" className="hover:text-[#17a2b8] transition-colors">
                support@spamslap.com
              </a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
}