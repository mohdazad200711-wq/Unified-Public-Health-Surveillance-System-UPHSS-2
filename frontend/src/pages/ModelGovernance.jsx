import React, { useEffect, useState } from 'react';
import { 
  SlidersHorizontal, 
  ShieldCheck, 
  Cpu, 
  History, 
  CheckCircle2, 
  Database,
  BarChart3,
  RefreshCw
} from 'lucide-react';
import { api } from '../services/api';

export const ModelGovernance = () => {
  const [models, setModels] = useState([]);
  const [auditLogs, setAuditLogs] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadGovernanceData();
  }, []);

  const loadGovernanceData = async () => {
    try {
      setLoading(true);
      const [mRes, aRes] = await Promise.all([
        api.getRegisteredModels(),
        api.getAuditLogs(30)
      ]);
      setModels(mRes || []);
      setAuditLogs(aRes || []);
    } catch (err) {
      console.error("Governance load error:", err);
    } finally {
      setLoading(false);
    }
  };

  const statusStyle = (status) => {
    if (status === 'MODEL_UNAVAILABLE') return 'text-rose-400 bg-rose-500/10 border-rose-500/20';
    if (status === 'MODEL_PENDING_INTEGRATION') return 'text-amber-300 bg-amber-500/10 border-amber-500/20';
    if (status?.startsWith('DEMO')) return 'text-amber-300 bg-amber-500/10 border-amber-500/20';
    return 'text-emerald-400 bg-emerald-500/10 border-emerald-500/20';
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="p-6 rounded-2xl bg-gradient-to-r from-slate-900 to-slate-800 border border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-2">
            <h2 className="text-xl font-bold text-white tracking-tight">AI Model Registry & Audit Governance</h2>
            <span className="text-[10px] uppercase font-bold tracking-wider px-2 py-0.5 rounded-full bg-cyan-500/10 text-cyan-400 border border-cyan-500/20">
              Responsible AI Standard
            </span>
          </div>
          <p className="text-xs text-slate-400 mt-1 max-w-xl">
            Version control, model cards, clinical validation metrics, and immutable audit tracking for all algorithmic decision-support operations.
          </p>
        </div>

        <button
          onClick={loadGovernanceData}
          className="px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-semibold flex items-center gap-2 border border-slate-700 transition-colors"
        >
          <RefreshCw className={`h-3.5 w-3.5 ${loading ? 'animate-spin' : ''}`} />
          <span>Refresh Governance Logs</span>
        </button>
      </div>

      {/* Model Cards Grid */}
      <div className="space-y-4">
        <h3 className="text-sm font-bold text-white flex items-center gap-2">
          <Cpu className="h-4 w-4 text-brand-400" />
          Demo Model Registry & Validation Status
        </h3>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {models.map((m, idx) => (
            <div key={idx} className="glass-panel p-5 rounded-2xl border border-slate-800/80 space-y-3">
              <div className="flex items-center justify-between">
                <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-brand-500/20 text-brand-300 font-bold border border-brand-500/30">
                  {m.version}
                </span>
                <span className={`text-[10px] font-semibold px-2 py-0.5 rounded-full border ${statusStyle(m.status)}`}>
                  {m.status}
                </span>
              </div>

              <div>
                <h4 className="text-sm font-bold text-white">{m.name}</h4>
                <p className="text-[11px] text-slate-400 font-mono mt-0.5">{m.algorithm}</p>
              </div>

              <div className="p-3 rounded-xl bg-slate-900/90 border border-slate-800 space-y-1 text-xs">
                <span className="font-bold text-slate-300 block mb-1">Clinical Evaluation Metrics:</span>
                {Object.entries(m.metrics || {}).map(([metricKey, val]) => (
                  <div key={metricKey} className="flex justify-between text-slate-400">
                    <span className="capitalize">{metricKey.replace('_', ' ')}:</span>
                    <span className="font-mono text-slate-200 font-bold">
                      {typeof val === 'number' ? (val > 1 ? val : (val * 100).toFixed(1) + '%') : String(val)}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Audit Logs Trail */}
      <div className="glass-panel p-6 rounded-2xl border border-slate-800/80 space-y-4">
        <h3 className="text-sm font-bold text-white flex items-center gap-2">
          <History className="h-4 w-4 text-cyan-400" />
          System Operational Audit Trail (Last 30 Events)
        </h3>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead>
              <tr className="border-b border-slate-800 text-slate-500 font-semibold uppercase tracking-wider text-[10px]">
                <th className="pb-3">Timestamp</th>
                <th className="pb-3">User / Actor</th>
                <th className="pb-3">Action</th>
                <th className="pb-3">Resource</th>
                <th className="pb-3">Details</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60 text-slate-300">
              {auditLogs.length === 0 ? (
                <tr>
                  <td colSpan={5} className="py-6 text-center text-slate-500">
                    No audit records recorded yet.
                  </td>
                </tr>
              ) : (
                auditLogs.map((log) => (
                  <tr key={log.id} className="hover:bg-slate-900/40">
                    <td className="py-3 font-mono text-slate-400">{log.created_at}</td>
                    <td className="py-3 font-semibold text-slate-200">{log.user_email}</td>
                    <td className="py-3">
                      <span className="px-2 py-0.5 rounded bg-slate-800 font-mono text-[10px] text-brand-300 border border-slate-700">
                        {log.action}
                      </span>
                    </td>
                    <td className="py-3 text-slate-400 font-mono text-[11px]">{log.resource}</td>
                    <td className="py-3 text-slate-300">{log.details}</td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
