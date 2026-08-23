import React, { useState } from 'react';
import { MapPin, AlertTriangle, ShieldCheck, Activity, Info } from 'lucide-react';

export const OutbreakMap = ({ onSelectZone }) => {
  const [selectedZoneId, setSelectedZoneId] = useState('Zone-A');

  const zones = [
    {
      id: 'Zone-A',
      name: 'Zone-A (North)',
      riskLevel: 'HIGH',
      riskScore: 0.82,
      admissions: 74,
      fever: 62,
      wastewater: 38.5,
      trend: '+45% Weekly Spike',
      coords: { top: '25%', left: '30%' }
    },
    {
      id: 'Zone-B',
      name: 'Zone-B (Central)',
      riskLevel: 'MEDIUM',
      riskScore: 0.44,
      admissions: 32,
      fever: 28,
      wastewater: 14.2,
      trend: '+12% Steady',
      coords: { top: '48%', left: '50%' }
    },
    {
      id: 'Zone-C',
      name: 'Zone-C (East)',
      riskLevel: 'CRITICAL',
      riskScore: 0.94,
      admissions: 92,
      fever: 85,
      wastewater: 48.0,
      trend: '+88% Severe Outbreak',
      coords: { top: '40%', left: '78%' }
    },
    {
      id: 'Zone-D',
      name: 'Zone-D (South)',
      riskLevel: 'LOW',
      riskScore: 0.12,
      admissions: 18,
      fever: 14,
      wastewater: 6.8,
      trend: '-5% Baseline',
      coords: { top: '75%', left: '42%' }
    },
    {
      id: 'Zone-E',
      name: 'Zone-E (West)',
      riskLevel: 'LOW',
      riskScore: 0.18,
      admissions: 22,
      fever: 19,
      wastewater: 9.1,
      trend: '+2% Baseline',
      coords: { top: '55%', left: '18%' }
    }
  ];

  const getRiskBadge = (level) => {
    switch (level) {
      case 'CRITICAL':
        return 'bg-rose-500/20 text-rose-400 border-rose-500/40';
      case 'HIGH':
        return 'bg-amber-500/20 text-amber-400 border-amber-500/40';
      case 'MEDIUM':
        return 'bg-yellow-500/20 text-yellow-400 border-yellow-500/40';
      default:
        return 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40';
    }
  };

  const getDotPulse = (level) => {
    switch (level) {
      case 'CRITICAL': return 'bg-rose-500 animate-ping';
      case 'HIGH': return 'bg-amber-500 animate-ping';
      case 'MEDIUM': return 'bg-yellow-500';
      default: return 'bg-emerald-500';
    }
  };

  const getDotColor = (level) => {
    switch (level) {
      case 'CRITICAL': return 'bg-rose-500 shadow-rose-500/80';
      case 'HIGH': return 'bg-amber-500 shadow-amber-500/80';
      case 'MEDIUM': return 'bg-yellow-500 shadow-yellow-500/80';
      default: return 'bg-emerald-500 shadow-emerald-500/80';
    }
  };

  const currentZone = zones.find(z => z.id === selectedZoneId) || zones[0];

  return (
    <div className="glass-panel p-5 rounded-2xl border border-slate-800/80 space-y-4">
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-sm font-bold text-white flex items-center gap-2">
            <MapPin className="h-4 w-4 text-brand-400" />
            Geospatial Outbreak Sentinel Grid
          </h3>
          <p className="text-xs text-slate-400">Area-level early risk telemetry and environmental indicators</p>
        </div>
        <span className="text-[11px] px-2.5 py-0.5 rounded-full bg-brand-500/10 text-brand-400 border border-brand-500/20 font-mono">
          5 Monitored Sectors
        </span>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4">
        {/* Visual Map Canvas */}
        <div className="lg:col-span-8 relative h-72 rounded-xl bg-slate-950 border border-slate-800/80 overflow-hidden flex items-center justify-center p-4">
          {/* Subtle Grid Lines */}
          <div className="absolute inset-0 bg-[linear-gradient(to_right,#1e293b_1px,transparent_1px),linear-gradient(to_bottom,#1e293b_1px,transparent_1px)] bg-[size:2rem_2rem] opacity-30"></div>

          {/* Regional Territory Contour Overlay */}
          <div className="absolute inset-8 rounded-full border border-dashed border-slate-700/40 pointer-events-none"></div>

          {/* Hotspot Markers */}
          {zones.map((zone) => {
            const isSelected = selectedZoneId === zone.id;
            return (
              <button
                key={zone.id}
                onClick={() => {
                  setSelectedZoneId(zone.id);
                  if (onSelectZone) onSelectZone(zone);
                }}
                style={{ top: zone.coords.top, left: zone.coords.left }}
                className={`absolute -translate-x-1/2 -translate-y-1/2 group flex flex-col items-center focus:outline-none transition-transform ${
                  isSelected ? 'scale-125 z-30' : 'hover:scale-110 z-20'
                }`}
              >
                <div className="relative flex items-center justify-center">
                  <span className={`absolute h-6 w-6 rounded-full opacity-60 ${getDotPulse(zone.riskLevel)}`}></span>
                  <div className={`h-4 w-4 rounded-full border-2 border-slate-900 shadow-md ${getDotColor(zone.riskLevel)}`}></div>
                </div>

                <div className={`mt-1.5 px-2 py-0.5 rounded-md text-[10px] font-bold border transition-all ${
                  isSelected 
                    ? 'bg-slate-900 text-white border-brand-500 shadow-lg' 
                    : 'bg-slate-950/80 text-slate-400 border-slate-800 group-hover:text-slate-200'
                }`}>
                  {zone.id}
                </div>
              </button>
            );
          })}
        </div>

        {/* Selected Sector Details Box */}
        <div className="lg:col-span-4 rounded-xl bg-slate-900/90 border border-slate-800 p-4 flex flex-col justify-between space-y-3">
          <div>
            <div className="flex items-center justify-between">
              <h4 className="font-bold text-white text-sm">{currentZone.name}</h4>
              <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full border ${getRiskBadge(currentZone.riskLevel)}`}>
                {currentZone.riskLevel} RISK
              </span>
            </div>
            <p className="text-xs text-slate-400 mt-1">{currentZone.trend}</p>
          </div>

          <div className="space-y-2 text-xs">
            <div className="flex justify-between py-1.5 border-b border-slate-800">
              <span className="text-slate-400">Outbreak Probability:</span>
              <span className="font-mono font-bold text-brand-400">{(currentZone.riskScore * 100).toFixed(1)}%</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-slate-800">
              <span className="text-slate-400">Hospital Admissions:</span>
              <span className="font-mono font-bold text-white">{currentZone.admissions}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-slate-800">
              <span className="text-slate-400">Fever Case Reports:</span>
              <span className="font-mono font-bold text-amber-400">{currentZone.fever}</span>
            </div>
            <div className="flex justify-between py-1.5">
              <span className="text-slate-400">Wastewater Signal:</span>
              <span className="font-mono font-bold text-rose-400">{currentZone.wastewater} units</span>
            </div>
          </div>

          <button
            onClick={() => onSelectZone && onSelectZone(currentZone)}
            className="w-full py-2 px-3 rounded-lg bg-brand-600 hover:bg-brand-500 text-white font-semibold text-xs transition-colors shadow-sm"
          >
            Run Detailed Outbreak Model
          </button>
        </div>
      </div>
    </div>
  );
};
