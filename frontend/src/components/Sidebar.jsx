import React from 'react';
import {
  LayoutDashboard,
  TrendingUp,
  Image as ImageIcon,
  Pill,
  BellRing,
  SlidersHorizontal,
  FileSpreadsheet
} from 'lucide-react';

export const Sidebar = ({ activeTab, setActiveTab, pendingAlertsCount = 0 }) => {
  const navItems = [
    { id: 'dashboard', label: 'Command Center', icon: LayoutDashboard },
    { id: 'outbreak', label: 'Outbreak Predictor', icon: TrendingUp, tag: 'ML' },
    { id: 'xray', label: 'X-Ray Model Slot', icon: ImageIcon, tag: 'PENDING' },
    { id: 'adverse', label: 'Pharmacovigilance NLP', icon: Pill, tag: 'ACTIVE' },
    { id: 'alerts', label: 'Review Queue', icon: BellRing, count: pendingAlertsCount },
    { id: 'governance', label: 'Model Governance', icon: SlidersHorizontal }
  ];

  return (
    <aside className="w-64 border-r border-slate-800 bg-[#0c121e] flex flex-col justify-between p-4 shrink-0 min-h-[calc(100vh-4rem)]">
      <div className="space-y-6">
        <div className="px-3">
          <p className="text-[11px] font-bold text-slate-500 uppercase tracking-widest">Surveillance Modules</p>
        </div>

        <nav className="space-y-1.5">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = activeTab === item.id;
            return (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-sm font-medium transition-all duration-150 ${isActive
                    ? 'bg-gradient-to-r from-brand-600/20 to-brand-500/10 text-brand-400 border border-brand-500/30 shadow-sm'
                    : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 border border-transparent'
                  }`}
              >
                <div className="flex items-center gap-3">
                  <Icon className={`h-4 w-4 ${isActive ? 'text-brand-400' : 'text-slate-400'}`} />
                  <span>{item.label}</span>
                </div>

                {item.tag && (
                  <span className={`text-[10px] font-mono px-1.5 py-0.5 rounded ${isActive ? 'bg-brand-500/30 text-brand-300 font-bold' : 'bg-slate-800 text-slate-500'
                    }`}>
                    {item.tag}
                  </span>
                )}

                {item.count > 0 && (
                  <span className="h-5 min-w-[20px] px-1.5 rounded-full bg-rose-500 text-[11px] font-bold text-white flex items-center justify-center shadow-sm">
                    {item.count}
                  </span>
                )}
              </button>
            );
          })}
        </nav>
      </div>

      {/* Safety / Compliance Card */}
      <div className="p-3.5 rounded-xl bg-slate-900/80 border border-slate-800 text-xs text-slate-400 space-y-2">
        <div className="flex items-center gap-1.5 text-amber-400 font-semibold">
          <span>⚠️ Clinical Support Only</span>
        </div>
        <p className="text-[11px] leading-relaxed text-slate-400">
          AI-assisted screening prototype. All critical triage alerts require human verification.
        </p>
      </div>
    </aside>
  );
};
