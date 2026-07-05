import { ROADS } from "../utils/traffic";

const SNAPSHOT_BASE_URL = "http://127.0.0.1:8000/snapshots";

export default function SnapshotGallery({ trafficByRoad, snapshotVersion }) {
  return (
    <section className="glass-card snapshot-card">
      <div className="table-header">
        <p className="section-kicker">Traffic Snapshots</p>
      </div>

      <div className="snapshot-grid">
        {ROADS.map((roadId) => {
          const src = `${SNAPSHOT_BASE_URL}/${roadId}.jpg?v=${snapshotVersion}`;

          return (
            <div className="snapshot-tile" key={roadId}>
              <img src={src} alt={`${roadId} snapshot`} className="snapshot-img" />

              <div className="snapshot-meta">
                <strong>{roadId}</strong>
                <span>{trafficByRoad[roadId]?.vehicle_count ?? 0} vehicles</span>
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}
