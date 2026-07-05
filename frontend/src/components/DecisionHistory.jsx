import { formatDateTime, sortNewestFirst } from "../utils/traffic";

export default function DecisionHistory({ decisions }) {
  const rows = sortNewestFirst(decisions).slice(0, 10);

  return (
    <section className="glass-card table-card">
      <div className="table-header">
        <p className="section-kicker">Signal Decision History</p>
        <span>Session history from latest observed decisions</span>
      </div>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Time</th>
              <th>Selected Road</th>
              <th>Green Time</th>
              <th>Congestion Score</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {rows.length === 0 ? (
              <tr><td colSpan="5" className="empty-cell">No decisions observed yet.</td></tr>
            ) : rows.map((decision) => (
              <tr key={`${decision.id || decision.created_at}-${decision.selected_road}`}>
                <td>{formatDateTime(decision.created_at || decision.time)}</td>
                <td>{decision.selected_road}</td>
                <td>{decision.green_time}s</td>
                <td>{Number(decision.congestion_score || 0).toFixed(3)}</td>
                <td><span className="status-tag">{decision.status || "GREEN_ASSIGNED"}</span></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
