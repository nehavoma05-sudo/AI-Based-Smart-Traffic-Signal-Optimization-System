import { Zap } from "lucide-react";

export default function SignalCard({ status, activeRoad, activeTraffic, latestDecision }) {
  const displayRoad = activeRoad || status?.active_road || latestDecision?.selected_road || "WAITING";
  const remaining = Math.max(0, status?.time_remaining ?? 0);
  const greenTime = status?.green_time || latestDecision?.green_time || 0;
  const score = activeTraffic?.congestion_score ?? latestDecision?.congestion_score ?? 0;
  const progress = greenTime > 0 ? Math.max(0, Math.min(100, (remaining / greenTime) * 100)) : 0;

  return (
    <section className="glass-card signal-card">
      <div className="signal-glow" />
      <div className="signal-content">
        <div className="signal-header">
          <span className="section-kicker"><Zap size={16} /> Current Signal</span>
          <span className="signal-state">{status?.is_running ? "Live Cycle" : "Controller Idle"}</span>
        </div>

        <div className="active-road" key={displayRoad}>{displayRoad}</div>
        <div className="countdown" key={remaining}>{remaining}<span>seconds</span></div>

        <div className="signal-stats">
          <div><span>Congestion Score</span><strong>{Number(score).toFixed(3)}</strong></div>
          <div><span>Assigned Green Time</span><strong>{greenTime}s</strong></div>
          <div><span>Vehicle Count</span><strong>{activeTraffic?.vehicle_count ?? 0}</strong></div>
        </div>

        <div className="progress-track">
          <div className="progress-fill" style={{ width: `${progress}%` }} />
        </div>
      </div>
    </section>
  );
}
