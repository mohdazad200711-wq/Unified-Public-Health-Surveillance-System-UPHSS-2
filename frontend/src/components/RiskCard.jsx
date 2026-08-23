import React from 'react';
import { ArrowUpRight, ArrowDownRight, Minus } from 'lucide-react';

export const RiskCard = ({
  title,
  value,
  subtitle,
  trend,
  trendDirection = 'neutral',
  severity = 'info',
  icon: Icon
}) => {
  const severityStyles = {
    info: 'border-slate-800 text-brand-400 bg-brand-500/10',
    success: 'border-emerald-500/30 text-emerald-400 bg-emerald-500/10',
    warning: 'border-amber-500/30 text-amber-400 bg-amber-500/10',
    danger: 'border-rose-500/30 text-rose-400 bg-rose-500/10'
  };

  return (
    <div className="glass-panel p-5 rounded-2xl border border-slate-800/80 hover:border-slate-700 transition-all duration-200">
      <div className="flex items-center justify-between">
        <span className="text-xs font-semibold text-slate-400 uppercase tracking-wider">{title}</span>
        {Icon && (
          <div className={`p-2 rounded-xl ${severityStyles[severity]}`}>
            <Icon className="h-5 w-5" />
          </div>
        )}
      </div>

      <div className="mt-3 flex items-baseline justify-between">
        <h3 className="text-2xl font-bold text-white tracking-tight">{value}</h3>
        {trend && (
          <div className={`flex items-center text-xs font-semibold px-2 py-0.5 rounded-full ${
            trendDirection === 'up' ? 'bg-rose-500/10 text-rose-400' :
            trendDirection === 'down' ? 'bg-emerald-500/10 text-emerald-400' :
            'bg-slate-800 text-slate-400'
          }`}>
            {trendDirection === 'up' && <ArrowUpRight className="h-3.5 w-3.5 mr-0.5" />}
            {trendDirection === 'down' && <ArrowDownRight className="h-3.5 w-3.5 mr-0.5" />}
            {trendDirection === 'neutral' && <Minus className="h-3.5 w-3.5 mr-0.5" />}
            <span>{trend}</span>
          </div>
        )}
      </div>

      {subtitle && (
        <p className="mt-2 text-xs text-slate-400">{subtitle}</p>
      )}
    </div>
  );
};
