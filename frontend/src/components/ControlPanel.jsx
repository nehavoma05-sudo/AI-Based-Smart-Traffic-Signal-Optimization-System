import { Play, RefreshCcw, RotateCw, Square } from "lucide-react";

export default function ControlPanel({ loading, onStart, onStop, onCycle, onRefresh, message }) {
  return (
    <section className="glass-card control-panel">
      <div>
        <p className="section-kicker">Controller</p>
        <h2>Signal Operations</h2>
      </div>
      <div className="control-buttons">
        <button onClick={onStart} disabled={loading}><Play size={17} /> Start Controller</button>
        <button onClick={onStop} disabled={loading} className="danger"><Square size={17} /> Stop Controller</button>
        <button onClick={onCycle} disabled={loading}><RotateCw size={17} /> Run One Cycle</button>
        <button onClick={onRefresh} disabled={loading} className="ghost"><RefreshCcw size={17} /> Refresh Dashboard</button>
      </div>
      {message && <div className={`notice ${message.type}`}>{message.text}</div>}
    </section>
  );
}
