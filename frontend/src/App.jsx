import React, { useState, useEffect } from 'react';
import { AuthProvider } from './context/AuthContext';
import { Navbar } from './components/Navbar';
import { Sidebar } from './components/Sidebar';
import { Dashboard } from './pages/Dashboard';
import { OutbreakPrediction } from './pages/OutbreakPrediction';
import { XrayScreening } from './pages/XrayScreening';
import { AdverseEvents } from './pages/AdverseEvents';
import { AlertsQueue } from './pages/AlertsQueue';
import { ModelGovernance } from './pages/ModelGovernance';
import { LoginPage } from './pages/LoginPage';
import { api } from './services/api';
import { useAuth } from './context/AuthContext';

function MainApp() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [selectedZoneForPrediction, setSelectedZoneForPrediction] = useState(null);
  const [pendingAlertsCount, setPendingAlertsCount] = useState(2);

  const fetchPendingCount = async () => {
    try {
      const alerts = await api.getAlerts('PENDING_REVIEW', 'ALL');
      setPendingAlertsCount(alerts.length);
    } catch (err) {
      // ignore
    }
  };

  useEffect(() => {
    fetchPendingCount();
    const interval = setInterval(fetchPendingCount, 15000);
    return () => clearInterval(interval);
  }, []);

  const handleNavigateToOutbreakWithZone = (zone) => {
    setSelectedZoneForPrediction(zone);
    setActiveTab('outbreak');
  };

  return (
    <div className="min-h-screen bg-[#080d1a] text-slate-100 flex flex-col">
      <Navbar pendingAlertsCount={pendingAlertsCount} />

      <div className="flex-1 flex overflow-hidden">
        <Sidebar
          activeTab={activeTab}
          setActiveTab={(tab) => {
            setSelectedZoneForPrediction(null);
            setActiveTab(tab);
          }}
          pendingAlertsCount={pendingAlertsCount}
        />

        <main className="flex-1 p-6 md:p-8 overflow-y-auto max-w-7xl mx-auto w-full">
          {activeTab === 'dashboard' && (
            <Dashboard
              onNavigateToOutbreak={handleNavigateToOutbreakWithZone}
              onNavigateToXray={() => setActiveTab('xray')}
              onNavigateToNLP={() => setActiveTab('adverse')}
              onNavigateToAlerts={() => setActiveTab('alerts')}
            />
          )}

          {activeTab === 'outbreak' && (
            <OutbreakPrediction initialZone={selectedZoneForPrediction} />
          )}

          {activeTab === 'xray' && <XrayScreening />}

          {activeTab === 'adverse' && <AdverseEvents />}

          {activeTab === 'alerts' && (
            <AlertsQueue onAlertUpdated={fetchPendingCount} />
          )}

          {activeTab === 'governance' && <ModelGovernance />}
        </main>
      </div>
    </div>
  );
}

function AuthenticatedApp() {
  const { user, loading } = useAuth();

  if (loading) {
    return <div className="min-h-screen bg-[#080d1a] text-slate-400 flex items-center justify-center text-sm">Loading secure session…</div>;
  }
  if (!user) return <LoginPage />;
  return <MainApp />;
}

export default function App() {
  return (
    <AuthProvider>
      <AuthenticatedApp />
    </AuthProvider>
  );
}
