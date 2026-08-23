import React from 'react';
import { FolderPlus, Image as ImageIcon, ShieldAlert, Wrench } from 'lucide-react';

export const XrayScreening = () => (
  <div className="space-y-6">
    <div className="p-6 rounded-2xl bg-gradient-to-r from-slate-900 to-cyan-950/30 border border-slate-800">
      <div className="flex items-center gap-2">
        <h2 className="text-xl font-bold text-white tracking-tight">Module B: Chest X-Ray Model Integration</h2>
        <span className="text-[10px] font-mono font-bold px-2 py-0.5 rounded-full bg-amber-500/10 text-amber-300 border border-amber-500/20">
          PENDING INTEGRATION
        </span>
      </div>
      <p className="text-xs text-slate-400 mt-2 max-w-2xl">
        The previous demo X-ray model has been removed from the active runtime. Upload and screening are intentionally disabled until the approved replacement model is integrated and validated.
      </p>
    </div>

    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <section className="glass-panel p-6 rounded-2xl border border-slate-800/80 space-y-4">
        <div className="flex items-center gap-2 text-white">
          <FolderPlus className="h-5 w-5 text-cyan-400" />
          <h3 className="font-bold">Reserved model folder</h3>
        </div>
        <div className="rounded-xl border border-slate-800 bg-slate-950 p-4 font-mono text-xs text-cyan-300 break-all">
          backend/ml_models/friend_xray_model/
        </div>
        <p className="text-sm text-slate-400 leading-relaxed">
          Add the friend&apos;s approved model artifact and metadata to this folder. Then update the X-ray adapter to use that model&apos;s expected image preprocessing and output classes.
        </p>
      </section>

      <section className="glass-panel p-6 rounded-2xl border border-slate-800/80 space-y-4">
        <div className="flex items-center gap-2 text-white">
          <Wrench className="h-5 w-5 text-cyan-400" />
          <h3 className="font-bold">Before enabling screening</h3>
        </div>
        <ol className="space-y-3 text-sm text-slate-400 list-decimal list-inside">
          <li>Load the incoming model successfully in the X-ray adapter.</li>
          <li>Match its required image format, size, and normalization.</li>
          <li>Validate outputs with representative approved test images.</li>
          <li>Keep clinician review mandatory for every screening result.</li>
        </ol>
      </section>
    </div>

    <div className="rounded-2xl border border-amber-500/20 bg-amber-500/5 p-6 flex gap-4">
      <ShieldAlert className="h-6 w-6 shrink-0 text-amber-300" />
      <div>
        <h3 className="font-bold text-amber-100">No active diagnostic inference</h3>
        <p className="text-sm text-amber-100/70 mt-1 leading-relaxed">
          This screen will not accept or analyse radiographs until a replacement model has been integrated, tested, and approved. The archived legacy model is not used by this application.
        </p>
      </div>
      <ImageIcon className="h-8 w-8 ml-auto shrink-0 text-amber-300/30" />
    </div>
  </div>
);
