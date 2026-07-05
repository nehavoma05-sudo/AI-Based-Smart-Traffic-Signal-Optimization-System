import { Activity, Clock3, RadioTower } from "lucide-react";
import { formatDateTime } from "../utils/traffic";

export default function Header({ status, currentTime, lastUpdated }) {
  const running = Boolean(status?.is_running);

  return (
    <header className="top-header">
      <div>
        <div className="eyebrow"><RadioTower size={16} /> Traffic Management Center</div>
        <h1>AI Smart Traffic Signal Optimization</h1>
      </div>

      <div className="header-metrics">
        <div className={`status-pill ${running ? "running" : "stopped"}`}>
          <Activity size={16} />
          {running ? "Running" : "Stopped"}
        </div>
        <div className="time-pill">
          <Clock3 size={16} />
          {currentTime.toLocaleTimeString()}
        </div>
        <div className="last-updated">
          <span>Last Updated</span>
          <strong>{formatDateTime(lastUpdated || status?.updated_at)}</strong>
        </div>
      </div>
    </header>
  );
}
