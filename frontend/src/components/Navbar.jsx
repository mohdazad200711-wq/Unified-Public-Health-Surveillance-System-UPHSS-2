import React from 'react';
import { Activity, Bell, User, LogOut } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export const Navbar = ({ pendingAlertsCount = 0 }) => {
  const { user, logout } = useAuth();

  return (
    <header className="h-16 border-b border-slate-800/80 bg-slate-900/90 backdrop-blur-md px-6 flex items-center justify-between sticky top-0 z-40">
      {/* Brand & Badge */}
      <div className="flex items-center gap-3">
        <div className="h-10 w-10 rounded-xl bg-gradient-to-tr from-brand-600 to-cyan-400 flex items-center justify-center shadow-lg shadow-brand-500/20">
          <Activity className="h-6 w-6 text-white" />
        </div>
        <div>
          <div className="flex items-center gap-2">
            <h1 className="text-base font-bold text-white tracking-tight">UPHSS</h1>
            <span className="text-[10px] uppercase font-bold tracking-wider px-2 py-0.5 rounded-full bg-brand-500/10 text-brand-400 border border-brand-500/30">
              National Sentinel v1.0
            </span>
          </div>
          <p className="text-xs text-slate-400">Unified Public Health Surveillance System</p>
        </div>
      </div>

      {/* Right items: System status, alerts, profile */}
      <div className="flex items-center gap-4">
        {/* Live Sentinel Feed */}
        <div className="hidden md:flex items-center gap-2 px-3 py-1.5 rounded-lg bg-slate-800/60 border border-slate-700/50 text-xs text-slate-300">
          <span className="relative flex h-2 w-2">
            <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
            <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
          </span>
          <span>Sentinel Telemetry Active</span>
        </div>

        {/* Alerts count badge */}
        <div className="relative">
          <div className="h-9 w-9 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 flex items-center justify-center text-slate-300 transition-colors cursor-pointer">
            <Bell className="h-4 w-4" />
            {pendingAlertsCount > 0 && (
              <span className="absolute -top-1 -right-1 h-5 min-w-[20px] px-1 rounded-full bg-rose-500 text-[10px] font-bold text-white flex items-center justify-center animate-soft-pulse shadow-md shadow-rose-500/50">
                {pendingAlertsCount}
              </span>
            )}
          </div>
        </div>

        {/* User profile capsule */}
        <div className="flex items-center gap-3 pl-3 border-l border-slate-800">
          <div className="h-9 w-9 rounded-full bg-slate-800 border border-brand-500/40 flex items-center justify-center text-brand-400 font-bold text-sm">
            <User className="h-4 w-4" />
          </div>
          <div className="hidden sm:block text-left">
            <p className="text-xs font-semibold text-white">{user?.name || "Dr. Epidemiologist"}</p>
            <span className="text-[10px] px-1.5 py-0.2 rounded bg-slate-800 text-slate-400 uppercase tracking-wider font-mono">
              {user?.role || "ANALYST"}
            </span>
          </div>
          <button
            type="button"
            onClick={logout}
            title="Sign out"
            aria-label="Sign out"
            className="rounded-lg p-2 text-slate-400 hover:bg-slate-800 hover:text-white"
          >
            <LogOut className="h-4 w-4" />
          </button>
        </div>
      </div>
    </header>
  );
};
