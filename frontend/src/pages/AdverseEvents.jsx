import React, { useState, useCallback } from 'react';
import { FileText, FolderPlus, Pill, ShieldAlert, Wrench, Search, AlertTriangle, CheckCircle, XCircle, Clock, Activity, Send, Loader2, ChevronDown, ChevronUp, Info } from 'lucide-react';
import { api } from '../services/api';

const SEVERITY_CONFIG = {
  CRITICAL: { color: 'text-red-400', bg: 'bg-red-500/10', border: 'border-red-500/30', dot: 'bg-red-500' },
  SEVERE: { color: 'text-orange-400', bg: 'bg-orange-500/10', border: 'border-orange-500/30', dot: 'bg-orange-500' },
  MODERATE: { color: 'text-yellow-400', bg: 'bg-yellow-500/10', border: 'border-yellow-500/30', dot: 'bg-yellow-500' },
  MILD: { color: 'text-green-400', bg: 'bg-green-500/10', border: 'border-green-500/30', dot: 'bg-green-500' },
  NONE: { color: 'text-slate-400', bg: 'bg-slate-500/10', border: 'border-slate-500/30', dot: 'bg-slate-500' },
};

const SeverityBadge = ({ severity }) => {
  const cfg = SEVERITY_CONFIG[severity] || SEVERITY_CONFIG.NONE;
  return (
    <span className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-bold ${cfg.bg} ${cfg.color} ${cfg.border} border`}>
      <span className={`w-1.5 h-1.5 rounded-full ${cfg.dot}`} />
      {severity}
    </span>
  );
};

const StatCard = ({ icon: Icon, label, value, color = 'text-indigo-400' }) => (
  <div className="flex items-center gap-3 p-3 rounded-xl bg-slate-900/50 border border-slate-800/60">
    <div className={`p-2 rounded-lg bg-slate-800/80 ${color}`}>
      <Icon className="h-4 w-4" />
    </div>
    <div>
      <p className="text-[11px] text-slate-500 uppercase tracking-wider">{label}</p>
      <p className="text-sm font-bold text-white">{value}</p>
    </div>
  </div>
);

const SAMPLE_NOTES = [
  {
    label: "Amoxicillin — Rash & Swelling",
    text: "Patient was prescribed Amoxicillin 500 mg for respiratory infection. After two days, patient developed rash and facial swelling. Vital signs stable. Doctor suspects possible allergic reaction.",
  },
  {
    label: "Metformin — Nausea (Negated)",
    text: "Patient started Metformin 500 mg for type 2 diabetes. Patient denies nausea or vomiting. Blood sugar levels improving. No adverse effects reported.",
  },
  {
    label: "Multi-Drug Complex Case",
    text: "65-year-old male patient with hypertension was started on Lisinopril 10 mg. Aspirin 75 mg was added two days later. Persistent dry cough began three days after starting Lisinopril. Patient also reported dizziness and headache. Patient denies chest pain. Past history of rash last year unrelated to current medications.",
  },
  {
    label: "Ciprofloxacin — Severe Events",
    text: "Patient received Ciprofloxacin 500 mg for urinary tract infection. Within 48 hours, patient experienced seizure and confusion. Medication immediately discontinued. Neurological assessment ordered. Expert review required.",
  },
];

export const AdverseEvents = () => {
  const [text, setText] = useState('');
  const [source, setSource] = useState('Clinical Note');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [showSamples, setShowSamples] = useState(false);
  const [showDetails, setShowDetails] = useState(false);

  const handleAnalyze = useCallback(async () => {
    if (!text.trim() || text.trim().length < 5) {
      setError('Please enter at least 5 characters of clinical text.');
      return;
    }
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const data = await api.analyzeAdverseEvent(text, source);
      setResult(data);
    } catch (err) {
      setError(err?.response?.data?.detail || err.message || 'Analysis failed. Please try again.');
    } finally {
      setLoading(false);
    }
  }, [text, source]);

  const handleSampleClick = (sample) => {
    setText(sample.text);
    setShowSamples(false);
    setResult(null);
    setError(null);
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/30 to-purple-950/20 border border-slate-800">
        <div className="flex items-center gap-3">
          <div className="p-2.5 rounded-xl bg-indigo-500/10 border border-indigo-500/20">
            <Pill className="h-6 w-6 text-indigo-400" />
          </div>
          <div>
            <h2 className="text-xl font-bold text-white tracking-tight">Module C: Pharmacovigilance NLP</h2>
            <p className="text-xs text-slate-400 mt-0.5">Drug Adverse-Event Detection from De-identified Clinical Notes</p>
          </div>
          <span className="ml-auto text-[10px] font-mono font-bold px-3 py-1 rounded-full bg-emerald-500/10 text-emerald-300 border border-emerald-500/20">
            ACTIVE
          </span>
        </div>
      </div>

      {/* Input Section */}
      <div className="glass-panel p-6 rounded-2xl border border-slate-800/80 space-y-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2 text-white">
            <FileText className="h-5 w-5 text-indigo-400" />
            <h3 className="font-bold">Clinical Text Analysis</h3>
          </div>
          <button
            onClick={() => setShowSamples(!showSamples)}
            className="flex items-center gap-1 text-xs text-indigo-400 hover:text-indigo-300 transition-colors"
          >
            <Info className="h-3.5 w-3.5" />
            Sample Notes
            {showSamples ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />}
          </button>
        </div>

        {/* Sample notes dropdown */}
        {showSamples && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
            {SAMPLE_NOTES.map((sample, idx) => (
              <button
                key={idx}
                onClick={() => handleSampleClick(sample)}
                className="text-left p-3 rounded-xl border border-slate-800 bg-slate-900/50 hover:bg-slate-800/50 hover:border-indigo-500/30 transition-all duration-200"
              >
                <p className="text-xs font-bold text-indigo-300 mb-1">{sample.label}</p>
                <p className="text-[11px] text-slate-500 line-clamp-2">{sample.text}</p>
              </button>
            ))}
          </div>
        )}

        {/* Text input */}
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Paste de-identified clinical note here... (e.g., Patient was prescribed Metformin 500 mg. After three days, patient developed nausea and dizziness.)"
          rows={5}
          className="w-full p-4 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white placeholder:text-slate-600 focus:outline-none focus:border-indigo-500/50 focus:ring-1 focus:ring-indigo-500/20 resize-none transition-all"
        />

        {/* Controls row */}
        <div className="flex items-center gap-3">
          <select
            value={source}
            onChange={(e) => setSource(e.target.value)}
            className="px-4 py-2.5 rounded-xl bg-slate-950 border border-slate-800 text-sm text-white focus:outline-none focus:border-indigo-500/50 cursor-pointer"
          >
            <option value="Clinical Note">Clinical Note</option>
            <option value="Patient Feedback">Patient Feedback</option>
            <option value="Discharge Summary">Discharge Summary</option>
            <option value="Pharmacist Report">Pharmacist Report</option>
            <option value="Post-Market Report">Post-Market Report</option>
          </select>

          <button
            onClick={handleAnalyze}
            disabled={loading || !text.trim()}
            className="ml-auto flex items-center gap-2 px-6 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 disabled:bg-slate-800 disabled:text-slate-600 text-white text-sm font-bold transition-all duration-200 disabled:cursor-not-allowed"
          >
            {loading ? (
              <>
                <Loader2 className="h-4 w-4 animate-spin" />
                Analysing...
              </>
            ) : (
              <>
                <Send className="h-4 w-4" />
                Analyse
              </>
            )}
          </button>
        </div>

        {/* Safety notice */}
        <div className="flex items-start gap-2 p-3 rounded-lg bg-amber-500/5 border border-amber-500/10">
          <ShieldAlert className="h-4 w-4 text-amber-400 mt-0.5 shrink-0" />
          <p className="text-[11px] text-amber-300/70 leading-relaxed">
            This tool extracts possible medicine–side-effect signals from de-identified text. It does not provide medical diagnosis. All flagged signals require expert pharmacovigilance review before any clinical action.
          </p>
        </div>
      </div>

      {/* Error */}
      {error && (
        <div className="p-4 rounded-2xl border border-red-500/20 bg-red-500/5 flex items-center gap-3">
          <XCircle className="h-5 w-5 text-red-400 shrink-0" />
          <p className="text-sm text-red-300">{error}</p>
        </div>
      )}

      {/* Results */}
      {result && (
        <div className="space-y-4 animate-in fade-in slide-in-from-bottom-4 duration-500">
          {/* Stats row */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-3">
            <StatCard icon={Pill} label="Drugs Found" value={result.identified_drugs?.length || 0} color="text-indigo-400" />
            <StatCard icon={AlertTriangle} label="Adverse Events" value={result.total_adverse_events_count || 0} color="text-amber-400" />
            <StatCard icon={Activity} label="Confidence" value={`${Math.round((result.confidence_score || 0) * 100)}%`} color="text-emerald-400" />
            <StatCard icon={ShieldAlert} label="Signal" value={result.signal_flag ? '🚨 FLAGGED' : '✅ None'} color={result.signal_flag ? 'text-red-400' : 'text-green-400'} />
          </div>

          {/* Severity + drugs + events */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
            {/* Left: Drugs & Severity */}
            <div className="glass-panel p-5 rounded-2xl border border-slate-800/80 space-y-4">
              <div className="flex items-center justify-between">
                <h4 className="text-sm font-bold text-white">Identified Drugs</h4>
                <SeverityBadge severity={result.overall_severity || 'NONE'} />
              </div>
              {result.identified_drugs?.length > 0 ? (
                <div className="flex flex-wrap gap-2">
                  {result.identified_drugs.map((drug, idx) => (
                    <span key={idx} className="px-3 py-1.5 rounded-lg bg-indigo-500/10 text-indigo-300 text-xs font-mono border border-indigo-500/20">
                      💊 {drug}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-xs text-slate-500">No drugs identified in text.</p>
              )}

              {/* Expert review badge */}
              {result.expert_review_required && (
                <div className="flex items-center gap-2 p-3 rounded-lg bg-red-500/5 border border-red-500/20">
                  <ShieldAlert className="h-4 w-4 text-red-400" />
                  <span className="text-xs text-red-300 font-bold">Expert Pharmacovigilance Review Required</span>
                </div>
              )}
            </div>

            {/* Right: Adverse Events */}
            <div className="glass-panel p-5 rounded-2xl border border-slate-800/80 space-y-3">
              <h4 className="text-sm font-bold text-white">Detected Adverse Events</h4>
              {result.adverse_events?.length > 0 ? (
                <div className="space-y-2">
                  {result.adverse_events.map((ev, idx) => (
                    <div key={idx} className="flex items-center justify-between p-3 rounded-xl bg-slate-900/50 border border-slate-800/60">
                      <div className="flex items-center gap-2">
                        <AlertTriangle className={`h-3.5 w-3.5 ${(SEVERITY_CONFIG[ev.severity] || SEVERITY_CONFIG.MILD).color}`} />
                        <span className="text-sm text-white capitalize">{ev.reaction}</span>
                      </div>
                      <SeverityBadge severity={ev.severity} />
                    </div>
                  ))}
                </div>
              ) : (
                <div className="flex items-center gap-2 p-4 rounded-xl bg-emerald-500/5 border border-emerald-500/20">
                  <CheckCircle className="h-4 w-4 text-emerald-400" />
                  <span className="text-xs text-emerald-300">No adverse events detected. Medication appears well tolerated.</span>
                </div>
              )}
            </div>
          </div>

          {/* Summary */}
          <div className="glass-panel p-5 rounded-2xl border border-slate-800/80">
            <div className="flex items-center justify-between mb-3">
              <h4 className="text-sm font-bold text-white flex items-center gap-2">
                <FileText className="h-4 w-4 text-indigo-400" />
                Analysis Summary
              </h4>
              <button
                onClick={() => setShowDetails(!showDetails)}
                className="text-xs text-indigo-400 hover:text-indigo-300 flex items-center gap-1 transition-colors"
              >
                {showDetails ? 'Hide' : 'Show'} Details
                {showDetails ? <ChevronUp className="h-3 w-3" /> : <ChevronDown className="h-3 w-3" />}
              </button>
            </div>
            <p className="text-sm text-slate-300 leading-relaxed">{result.summary}</p>

            {showDetails && (
              <div className="mt-4 p-4 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-slate-400 overflow-x-auto">
                <pre>{JSON.stringify(result, null, 2)}</pre>
              </div>
            )}
          </div>

          {/* Doctor Review Actions */}
          <div className="glass-panel p-5 rounded-2xl border border-slate-800/80">
            <h4 className="text-sm font-bold text-white mb-3 flex items-center gap-2">
              <Wrench className="h-4 w-4 text-indigo-400" />
              Doctor Review Actions
            </h4>
            <p className="text-xs text-slate-500 mb-4">
              Review the AI-extracted information above and provide your clinical judgement. The model does not diagnose — your decision is final.
            </p>
            <div className="flex flex-wrap gap-2">
              <button className="flex items-center gap-2 px-4 py-2 rounded-xl bg-emerald-600/20 hover:bg-emerald-600/30 border border-emerald-500/30 text-emerald-300 text-xs font-bold transition-all">
                <CheckCircle className="h-3.5 w-3.5" /> Confirmed
              </button>
              <button className="flex items-center gap-2 px-4 py-2 rounded-xl bg-red-600/20 hover:bg-red-600/30 border border-red-500/30 text-red-300 text-xs font-bold transition-all">
                <XCircle className="h-3.5 w-3.5" /> Rejected
              </button>
              <button className="flex items-center gap-2 px-4 py-2 rounded-xl bg-amber-600/20 hover:bg-amber-600/30 border border-amber-500/30 text-amber-300 text-xs font-bold transition-all">
                <Clock className="h-3.5 w-3.5" /> Needs More Info
              </button>
              <button className="flex items-center gap-2 px-4 py-2 rounded-xl bg-indigo-600/20 hover:bg-indigo-600/30 border border-indigo-500/30 text-indigo-300 text-xs font-bold transition-all">
                <ShieldAlert className="h-3.5 w-3.5" /> Escalate to Pharmacovigilance
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
