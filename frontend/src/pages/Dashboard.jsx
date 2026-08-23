import React, { useEffect, useState } from 'react';
import { 
  AlertTriangle, 
  Activity, 
  Users, 
  ShieldAlert, 
  CheckCircle2, 
  ArrowRight,
  TrendingUp,
  FileCheck
} from 'lucide-react';
import { RiskCard } from '../components/RiskCard';
import { TrendChart } from '../components/TrendChart';
import { OutbreakMap } from '../components/OutbreakMap';
import { api } from '../services/api';

export const Dashboard = ({ onNavigateToOutbreak, onNavigateToXray, onNavigateToNLP, onNavigateToAlerts }) => {
  const [summary, setSummary] = useState(null);
  const [trends, setTrends] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      setLoading(true);
      const [sumRes, trendRes] = await Promise.all([
        api.getDashboardSummary(),
        api.getSurveillanceTrends('All')
      ]);
      setSummary(sumRes);
      setTrends(trendRes.data || []);
    } catch (err) {
      console.error("Dashboard data load error:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Top Banner / Welcome */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-slate-900 to-brand-950/40 border border-slate-800">
        <div>
          <div className="flex items-center gap-2">
            <h2 className="text-xl font-bold text-white tracking-tight">Public Health Surveillance Cockpit</h2>
            <span className="text-[10px] uppercase font-bold tracking-wider px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
              Live Ingestion
            </span>
          </div>
          <p className="text-xs text-slate-400 mt-1 max-w-2xl">
            Unified surveillance with live outbreak forecasting and reserved X-ray and NLP model integration slots.
          </p>
        </div>

        <div className="flex items-center gap-3">
          <button
            onClick={onNavigateToOutbreak}
            className="px-4 py-2 rounded-xl bg-brand-600 hover:bg-brand-500 text-white text-xs font-semibold flex items-center gap-2 transition-all shadow-md shadow-brand-600/20"
          >
            <TrendingUp className="h-4 w-4" />
            <span>Run Outbreak ML</span>
          </button>
          <button
            onClick={onNavigateToXray}
            className="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 text-xs font-semibold flex items-center gap-2 border border-slate-700 transition-all"
          >
            <span>View X-Ray Slot</span>
          </button>
        </div>
      </div>

      {/* KPI Cards Row */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <RiskCard
          title="Monitored Zones"
          value={summary?.kpi?.monitored_zones_count ?? '—'}
          subtitle="Regional telemetry & environmental feeds"
          severity="info"
          icon={Activity}
        />
        <RiskCard
          title="Critical Alerts"
          value={summary?.kpi?.critical_risk_count ?? '—'}
          subtitle="Severe outbreak surge flags"
          severity="danger"
          icon={ShieldAlert}
        />
        <RiskCard
          title="Pending Review"
          value={summary?.kpi?.pending_alerts_count ?? '—'}
          subtitle="Awaiting human confirmation"
          severity="warning"
          icon={AlertTriangle}
        />
        <RiskCard
          title="AI Pipeline Status"
          value={summary?.kpi ? `${summary.kpi.active_ai_models}/3 Ready` : '—'}
          subtitle={summary?.kpi?.xray_model_status === 'PENDING_INTEGRATION' && summary?.kpi?.nlp_model_status === 'PENDING_INTEGRATION' ? 'X-Ray and NLP model integrations pending' : 'Outbreak ML • X-Ray CV • Drug NLP'}
          severity={summary?.kpi?.system_status === 'OPERATIONAL' ? 'success' : 'warning'}
          icon={CheckCircle2}
        />
      </div>

      {/* Geospatial Map Section */}
      <OutbreakMap onSelectZone={(zone) => onNavigateToOutbreak(zone)} />

      {/* Multi-Signal Trend Timeline */}
      <TrendChart data={trends} title="Integrated Multi-Source Surveillance Stream" />

      {/* Bottom 2 Columns: Recent Alerts & Quick Workflow Cards */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Active Outbreak Alerts Queue */}
        <div className="glass-panel p-5 rounded-2xl border border-slate-800/80 space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <AlertTriangle className="h-4 w-4 text-amber-400" />
              <h3 className="text-sm font-bold text-white">Active Human-in-the-Loop Review Queue</h3>
            </div>
            <button
              onClick={onNavigateToAlerts}
              className="text-xs text-brand-400 hover:text-brand-300 font-semibold flex items-center gap-1"
            >
              <span>View All</span>
              <ArrowRight className="h-3.5 w-3.5" />
            </button>
          </div>

          <div className="space-y-3">
            {(summary?.recent_alerts || []).length === 0 ? (
              <p className="text-xs text-slate-500 py-4 text-center">No review alerts have been generated yet.</p>
            ) : (
              (summary?.recent_alerts || []).map((alert) => (
                <div
                  key={alert.id}
                  className="p-3.5 rounded-xl bg-slate-900/90 border border-slate-800 hover:border-slate-700 transition-colors space-y-2"
                >
                  <div className="flex items-center justify-between">
                    <span className="font-semibold text-xs text-white">{alert.area}</span>
                    <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full border ${
                      alert.severity === 'CRITICAL' ? 'bg-rose-500/20 text-rose-400 border-rose-500/30' :
                      alert.severity === 'HIGH' ? 'bg-amber-500/20 text-amber-400 border-amber-500/30' :
                      'bg-slate-800 text-slate-300 border-slate-700'
                    }`}>
                      {alert.severity}
                    </span>
                  </div>
                  <p className="text-xs text-slate-400 leading-relaxed">{alert.message}</p>
                  <div className="flex items-center justify-between pt-1 text-[11px] text-slate-500">
                    <span>{alert.created_at}</span>
                    <span className="font-mono text-brand-400">{alert.status}</span>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>

        {/* AI Modules Quick Diagnostic Launchpad */}
        <div className="glass-panel p-5 rounded-2xl border border-slate-800/80 space-y-4">
          <h3 className="text-sm font-bold text-white flex items-center gap-2">
            <FileCheck className="h-4 w-4 text-brand-400" />
            Specialized Analytical Modules
          </h3>

          <div className="space-y-3">
            {/* Module A */}
            <div 
              onClick={onNavigateToOutbreak}
              className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 hover:border-brand-500/40 hover:bg-slate-900 transition-all cursor-pointer group"
            >
              <div className="flex items-center justify-between">
                <div>
                  <h4 className="text-xs font-bold text-white group-hover:text-brand-400 transition-colors">
                    Module A: Outbreak Early-Warning ML
                  </h4>
                  <p className="text-[11px] text-slate-400 mt-0.5">
                    Random Forest classifier with time-aware lag & growth feature extraction.
                  </p>
                </div>
                <ArrowRight className="h-4 w-4 text-slate-500 group-hover:text-brand-400 group-hover:translate-x-1 transition-all" />
              </div>
            </div>

            {/* Module B */}
            <div 
              onClick={onNavigateToXray}
              className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 hover:border-cyan-500/40 hover:bg-slate-900 transition-all cursor-pointer group"
            >
              <div className="flex items-center justify-between">
                <div>
                  <h4 className="text-xs font-bold text-white group-hover:text-cyan-400 transition-colors">
                    Module B: Chest X-Ray Integration Slot
                  </h4>
                  <p className="text-[11px] text-slate-400 mt-0.5">
                    Awaiting an approved friend model; no X-ray inference is active.
                  </p>
                </div>
                <ArrowRight className="h-4 w-4 text-slate-500 group-hover:text-cyan-400 group-hover:translate-x-1 transition-all" />
              </div>
            </div>

            {/* Module C */}
            <div 
              onClick={onNavigateToNLP}
              className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 hover:border-indigo-500/40 hover:bg-slate-900 transition-all cursor-pointer group"
            >
              <div className="flex items-center justify-between">
                <div>
                  <h4 className="text-xs font-bold text-white group-hover:text-indigo-400 transition-colors">
                    Module C: Pharmacovigilance NLP Integration Slot
                  </h4>
                  <p className="text-[11px] text-slate-400 mt-0.5">
                    Awaiting an approved friend model; no clinical-text inference is active.
                  </p>
                </div>
                <ArrowRight className="h-4 w-4 text-slate-500 group-hover:text-indigo-400 group-hover:translate-x-1 transition-all" />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
