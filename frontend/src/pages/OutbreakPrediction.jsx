import React, { useState } from 'react';
import { 
  TrendingUp, 
  AlertTriangle, 
  CheckCircle, 
  RefreshCw, 
  Zap, 
  Sliders, 
  FileText,
  ShieldAlert
} from 'lucide-react';
import { api } from '../services/api';

export const OutbreakPrediction = ({ initialZone }) => {
  const [formData, setFormData] = useState({
    area: initialZone?.name || "Zone-A (North)",
    disease: "Respiratory Infection (ILI)",
    hospital_admissions: initialZone?.admissions || 74,
    fever_count: initialZone?.fever || 62,
    cough_count: 50,
    wastewater_signal: initialZone?.wastewater || 38.5,
    temperature: 23.5,
    previous_cases: 35
  });

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const presets = [
    {
      label: "Critical Spike Scenario",
      data: {
        area: "Zone-C (East)",
        disease: "Respiratory Infection (ILI)",
        hospital_admissions: 95,
        fever_count: 88,
        cough_count: 75,
        wastewater_signal: 48.0,
        temperature: 20.0,
        previous_cases: 25
      }
    },
    {
      label: "Early Wastewater Warning",
      data: {
        area: "Zone-A (North)",
        disease: "Respiratory Infection (ILI)",
        hospital_admissions: 45,
        fever_count: 38,
        cough_count: 32,
        wastewater_signal: 42.0,
        temperature: 22.0,
        previous_cases: 20
      }
    },
    {
      label: "Baseline Normalcy",
      data: {
        area: "Zone-D (South)",
        disease: "Respiratory Infection (ILI)",
        hospital_admissions: 16,
        fever_count: 14,
        cough_count: 10,
        wastewater_signal: 6.5,
        temperature: 27.0,
        previous_cases: 18
      }
    }
  ];

  const handlePredict = async (e) => {
    if (e) e.preventDefault();
    try {
      setLoading(true);
      setError(null);
      const res = await api.predictOutbreak(formData);
      setResult(res);
    } catch (err) {
      setError(err.response?.data?.detail || "Inference failed. Check backend connection.");
    } finally {
      setLoading(false);
    }
  };

  const getRiskColor = (level) => {
    switch (level) {
      case 'CRITICAL': return 'text-rose-400 bg-rose-500/10 border-rose-500/30';
      case 'HIGH': return 'text-amber-400 bg-amber-500/10 border-amber-500/30';
      case 'MEDIUM': return 'text-yellow-400 bg-yellow-500/10 border-yellow-500/30';
      default: return 'text-emerald-400 bg-emerald-500/10 border-emerald-500/30';
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="p-6 rounded-2xl bg-gradient-to-r from-slate-900 to-brand-950/30 border border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div className="flex items-center gap-2">
            <h2 className="text-xl font-bold text-white tracking-tight">Module A: Disease Outbreak Predictor</h2>
            <span className="text-[10px] font-mono font-bold px-2 py-0.5 rounded-full bg-brand-500/10 text-brand-400 border border-brand-500/20">
              Random Forest v1.0
            </span>
          </div>
          <p className="text-xs text-slate-400 mt-1 max-w-xl">
            Time-aware epidemiological risk estimation utilizing hospital trends, symptom velocity, and environmental wastewater signals.
          </p>
        </div>

        {/* Quick Presets */}
        <div className="flex flex-wrap items-center gap-2">
          <span className="text-xs text-slate-500 font-semibold mr-1">Presets:</span>
          {presets.map((p, idx) => (
            <button
              key={idx}
              onClick={() => setFormData(p.data)}
              className="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-[11px] font-medium text-slate-300 border border-slate-700 transition-colors"
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Form Inputs */}
        <div className="lg:col-span-6 glass-panel p-6 rounded-2xl border border-slate-800/80 space-y-4">
          <h3 className="text-sm font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-3">
            <Sliders className="h-4 w-4 text-brand-400" />
            Epidemiological Surveillance Input Parameters
          </h3>

          <form onSubmit={handlePredict} className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="text-xs font-semibold text-slate-400">Target Area / Sector</label>
                <select
                  value={formData.area}
                  onChange={(e) => setFormData({ ...formData, area: e.target.value })}
                  className="mt-1 w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-white text-xs focus:border-brand-500 focus:outline-none"
                >
                  <option value="Zone-A (North)">Zone-A (North)</option>
                  <option value="Zone-B (Central)">Zone-B (Central)</option>
                  <option value="Zone-C (East)">Zone-C (East)</option>
                  <option value="Zone-D (South)">Zone-D (South)</option>
                  <option value="Zone-E (West)">Zone-E (West)</option>
                </select>
              </div>

              <div>
                <label className="text-xs font-semibold text-slate-400">Disease Category</label>
                <input
                  type="text"
                  value={formData.disease}
                  onChange={(e) => setFormData({ ...formData, disease: e.target.value })}
                  className="mt-1 w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-white text-xs focus:border-brand-500 focus:outline-none"
                />
              </div>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-3 gap-4">
              <div>
                <label className="text-xs font-semibold text-slate-400">Hospital Admissions</label>
                <input
                  type="number"
                  min="0"
                  value={formData.hospital_admissions}
                  onChange={(e) => setFormData({ ...formData, hospital_admissions: parseInt(e.target.value) || 0 })}
                  className="mt-1 w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-white text-xs focus:border-brand-500 focus:outline-none"
                />
              </div>

              <div>
                <label className="text-xs font-semibold text-slate-400">Fever Case Logs</label>
                <input
                  type="number"
                  min="0"
                  value={formData.fever_count}
                  onChange={(e) => setFormData({ ...formData, fever_count: parseInt(e.target.value) || 0 })}
                  className="mt-1 w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-white text-xs focus:border-brand-500 focus:outline-none"
                />
              </div>

              <div>
                <label className="text-xs font-semibold text-slate-400">Cough Case Logs</label>
                <input
                  type="number"
                  min="0"
                  value={formData.cough_count}
                  onChange={(e) => setFormData({ ...formData, cough_count: parseInt(e.target.value) || 0 })}
                  className="mt-1 w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-white text-xs focus:border-brand-500 focus:outline-none"
                />
              </div>

              <div>
                <label className="text-xs font-semibold text-slate-400">Wastewater Viral Load</label>
                <input
                  type="number"
                  step="0.1"
                  min="0"
                  value={formData.wastewater_signal}
                  onChange={(e) => setFormData({ ...formData, wastewater_signal: parseFloat(e.target.value) || 0 })}
                  className="mt-1 w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-white text-xs focus:border-brand-500 focus:outline-none"
                />
              </div>

              <div>
                <label className="text-xs font-semibold text-slate-400">Temperature (°C)</label>
                <input
                  type="number"
                  step="0.1"
                  value={formData.temperature}
                  onChange={(e) => setFormData({ ...formData, temperature: parseFloat(e.target.value) || 0 })}
                  className="mt-1 w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-white text-xs focus:border-brand-500 focus:outline-none"
                />
              </div>

              <div>
                <label className="text-xs font-semibold text-slate-400">Prior Week Cases</label>
                <input
                  type="number"
                  min="0"
                  value={formData.previous_cases}
                  onChange={(e) => setFormData({ ...formData, previous_cases: parseInt(e.target.value) || 0 })}
                  className="mt-1 w-full px-3 py-2 rounded-xl bg-slate-900 border border-slate-700 text-white text-xs focus:border-brand-500 focus:outline-none"
                />
              </div>
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full py-3 rounded-xl bg-gradient-to-r from-brand-600 to-cyan-500 hover:from-brand-500 hover:to-cyan-400 text-white text-xs font-bold transition-all shadow-lg shadow-brand-600/20 flex items-center justify-center gap-2"
            >
              {loading ? (
                <>
                  <RefreshCw className="h-4 w-4 animate-spin" />
                  <span>Executing AI Inference Pipeline...</span>
                </>
              ) : (
                <>
                  <Zap className="h-4 w-4" />
                  <span>Execute Outbreak Prediction</span>
                </>
              )}
            </button>
          </form>
        </div>

        {/* Prediction Results & Explainability */}
        <div className="lg:col-span-6 glass-panel p-6 rounded-2xl border border-slate-800/80 space-y-4">
          <h3 className="text-sm font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-3">
            <TrendingUp className="h-4 w-4 text-cyan-400" />
            Model Decision Output & Explainability
          </h3>

          {error && (
            <div className="p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 text-xs text-rose-400">
              {error}
            </div>
          )}

          {!result && !error && (
            <div className="h-72 flex flex-col items-center justify-center text-slate-500 text-xs text-center p-6 space-y-2">
              <Zap className="h-8 w-8 text-slate-600" />
              <p>Configure the parameters and execute the model to inspect calibrated outbreak risk probability and explainable driving factors.</p>
            </div>
          )}

          {result && (
            <div className="space-y-5 animate-in fade-in duration-300">
              {/* Risk Header Card */}
              <div className={`p-4 rounded-xl border flex items-center justify-between ${getRiskColor(result.risk_level)}`}>
                <div>
                  <span className="text-[10px] uppercase font-bold tracking-wider">Outbreak Assessment</span>
                  <h4 className="text-2xl font-black">{result.risk_level} RISK</h4>
                  <p className="text-xs opacity-80 mt-0.5">{result.area} • {result.disease}</p>
                </div>

                <div className="text-right">
                  <span className="text-3xl font-black">{result.risk_percentage}%</span>
                  <p className="text-[10px] opacity-80 uppercase tracking-wider font-mono">Calibrated Probability</p>
                </div>
              </div>

              {/* Contributing Factors Breakdown */}
              <div className="space-y-2">
                <h4 className="text-xs font-bold text-slate-300 flex items-center gap-1.5">
                  <FileText className="h-3.5 w-3.5 text-brand-400" />
                  Top Contributing Sentinel Signals (SHAP / Feature Attribution):
                </h4>

                <div className="space-y-1.5">
                  {result.top_contributing_signals?.map((signal, i) => (
                    <div key={i} className="px-3 py-2 rounded-lg bg-slate-900 border border-slate-800 text-xs text-slate-300 flex items-start gap-2">
                      <span className="h-1.5 w-1.5 rounded-full bg-brand-400 mt-1.5 shrink-0"></span>
                      <span>{signal}</span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Review Queue Status */}
              <div className="p-3 rounded-xl bg-slate-900/80 border border-slate-800 text-xs flex items-center justify-between">
                <div>
                  <p className="font-semibold text-slate-300">Human Verification Protocol</p>
                  <p className="text-[11px] text-slate-500">
                    {result.requires_human_review ? "Dispatched to Priority Review Queue" : "Logged for Baseline Surveillance Tracking"}
                  </p>
                </div>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${
                  result.requires_human_review ? 'bg-amber-500/20 text-amber-300 border border-amber-500/30' : 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30'
                }`}>
                  {result.requires_human_review ? "REVIEW REQUIRED" : "ROUTINE LOG"}
                </span>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
