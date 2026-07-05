export default function StatisticsPanel({ traffic, status }) {
  const totalVehicles = traffic.reduce((sum, road) => sum + Number(road.vehicle_count || 0), 0);
  const avgCongestion = traffic.length
    ? traffic.reduce((sum, road) => sum + Number(road.congestion_score || 0), 0) / traffic.length
    : 0;

  return (
    <section className="stats-grid">
      <Stat label="Total Vehicles" value={totalVehicles} />
      <Stat label="Average Congestion" value={avgCongestion.toFixed(3)} />
      <Stat label="Active Road" value={status?.active_road || "None"} />
      <Stat label="Controller Status" value={status?.is_running ? "Running" : "Stopped"} />
    </section>
  );
}

function Stat({ label, value }) {
  return (
    <div className="glass-card stat-card">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}
