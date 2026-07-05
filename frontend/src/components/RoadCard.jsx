import { AlertTriangle, Ambulance, Circle } from "lucide-react";
import { congestionLevel } from "../utils/traffic";

export default function RoadCard({ roadId, traffic, activeRoad }) {
  const score = Number(traffic?.congestion_score ?? 0);
  const level = congestionLevel(score);

  const normalizedRoadId = String(roadId).trim().toUpperCase();
  const normalizedActiveRoad = String(activeRoad ?? "").trim().toUpperCase();

  const isActive = normalizedActiveRoad === normalizedRoadId;

  return (
    <article className={`glass-card road-card ${level.toLowerCase()} ${isActive ? "active" : ""}`}>
      <div className="road-topline">
        <h3>{roadId}</h3>

        <span className={`signal-chip ${isActive ? "green" : "red"}`}>
          <Circle size={10} fill={isActive ? "currentColor" : "transparent"} />
          {isActive ? "Green" : "Red"}
        </span>
      </div>

      <div className="road-grid">
        <Metric label="Vehicles" value={traffic?.vehicle_count ?? 0} />
        <Metric label="Queue" value={traffic?.queue_length ?? 0} />
        <Metric label="Waiting" value={`${traffic?.waiting_time ?? 0}s`} />
        <Metric label="Score" value={score.toFixed(3)} />
      </div>

      <div className="road-flags">
        <span className={traffic?.accident_flag ? "flag danger" : "flag"}>
          <AlertTriangle size={14} /> Accident {traffic?.accident_flag ? "Yes" : "No"}
        </span>

        <span className={traffic?.emergency_vehicle ? "flag danger" : "flag"}>
          <Ambulance size={14} /> Emergency {traffic?.emergency_vehicle ? "Yes" : "No"}
        </span>
      </div>
    </article>
  );
}

function Metric({ label, value }) {
  return (
    <div className="metric">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}
