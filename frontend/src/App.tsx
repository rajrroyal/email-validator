import { LandingPage } from './pages/LandingPage';
import { LegalPage } from './components/LegalPage';
import { TERMS_OF_SERVICE } from './content/legal';

function getRoute() {
  const path = window.location.pathname.replace(/\/$/, '') || '/';
  if (path === '/terms') return 'terms';
  return 'home';
}

export default function App() {
  const route = getRoute();

  if (route === 'terms') {
    return <LegalPage legal={TERMS_OF_SERVICE} />;
  }

  return <LandingPage />;
}
