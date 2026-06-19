import { LandingPage } from './pages/LandingPage';
import { LegalPage } from './components/LegalPage';
import { PRIVACY_POLICY, TERMS_OF_SERVICE } from './content/legal';

function getRoute() {
  const path = window.location.pathname.replace(/\/$/, '') || '/';
  if (path === '/terms') return 'terms';
  if (path === '/privacy') return 'privacy';
  return 'home';
}

export default function App() {
  const route = getRoute();

  if (route === 'terms') {
    return <LegalPage legal={TERMS_OF_SERVICE} />;
  }

  if (route === 'privacy') {
    return <LegalPage legal={PRIVACY_POLICY} />;
  }

  return <LandingPage />;
}
