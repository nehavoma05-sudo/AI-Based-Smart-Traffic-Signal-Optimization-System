export const ROADS = ["ROAD_A", "ROAD_B", "ROAD_C", "ROAD_D"];

export function congestionLevel(score = 0) {
  if (score >= 0.6) return "HIGH";
  if (score >= 0.3) return "MEDIUM";
  return "LOW";
}

export function formatDateTime(value) {
  if (!value) return "Never";
  return new Intl.DateTimeFormat(undefined, {
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    day: "2-digit",
    month: "short",
  }).format(new Date(value));
}

export function imagePathToSrc(path) {
  if (!path) return null;

  if (/^https?:\/\//i.test(path)) return path;

  const normalized = path.replaceAll("\\", "/");
  const fileName = normalized.split("/").pop();

  return `http://127.0.0.1:8000/snapshots/${fileName}`;
}

export function sortNewestFirst(items) {
  return [...items].sort((a, b) => new Date(b.created_at || b.time) - new Date(a.created_at || a.time));
}
